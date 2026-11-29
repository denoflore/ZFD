#!/usr/bin/env python3
"""Reaudit language specificity without refitting the proposed ZFD key.

The primary source is one preferred reading per exact LSI record, selected by
the existing reader adapter. A separate sensitivity run cleans all 201 legacy
raw-EVA files. This script never edits the June decoy or November v3 receipts.
It does not adjudicate translation, assign a language, or fit a new mapping.
"""

from __future__ import annotations

import argparse
from bisect import bisect_left
from collections import Counter
import datetime as dt
import hashlib
import importlib.util
import json
from pathlib import Path
import random
import subprocess
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "zfd_decoder" / "src"))
from folio_sources import load_folio_source, lsi_records  # noqa: E402
from tokenizer import words_from_eva_line  # noqa: E402


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LEGACY_PATH = ROOT / "validation/decoy_language_test/run_decoy_test.py"
legacy = load_module("zfd_legacy_decoy_audit", LEGACY_PATH)
DICTIONARIES = {
    "croatian": "hr_HR.dic",
    "slovenian": "sl_SI.dic",
    "czech": "cs_CZ.dic",
    "slovak": "sk_SK.dic",
    "polish": "pl_PL.dic",
    "italian": "it_IT.dic",
    "latin": "la_words.txt",
}
NULL_SEED = 20260609
BOOTSTRAP_SEED = 424242


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def portable(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def cleaned_counts(text: str) -> Counter:
    return Counter(word for line in text.splitlines()
                   for word in words_from_eva_line(line))


def load_sources(selection: str) -> tuple[Counter, dict]:
    """Keep the selected source ID and line-record provenance inspectable."""
    if selection == "preferred_lsi":
        pages, _ = lsi_records()
        ids = sorted(pages)
        source_option = "lsi"
        definition = (
            "One preferred transcriber per exact LSI locus/line record through "
            "load_folio_source(selection='lsi'); no raw-EVA whole-page aliases. "
            "Drawing interruptions remain word boundaries. Distinct record IDs "
            "are retained even if their text repeats."
        )
    elif selection == "raw_201":
        ids = sorted(path.stem for path in legacy.EVA_DIR.glob("f*.txt"))
        source_option = "raw"
        definition = (
            "All exact raw_eva filenames, with all recorded readings and "
            "whole-page/panel overlap retained. Same shared cleaned tokenizer "
            "as the primary run. This is a source-sensitivity comparison."
        )
    else:
        raise ValueError(f"Unknown source selection: {selection}")
    counts = Counter()
    manifest = {}
    input_hashes = {}
    for folio in ids:
        text, source = load_folio_source(folio, selection=source_option)
        local_counts = cleaned_counts(text)
        counts.update(local_counts)
        input_hashes[source["path"]] = source["sha256"]
        manifest[folio] = {
            "text_sha256": source["text_sha256"],
            "tokens": sum(local_counts.values()),
            "types": len(local_counts),
            "selected_records": source["line_ids"],
        }
    summary = {
        "definition": definition,
        "source_identifiers": len(ids),
        "selected_lsi_records": sum(len(row["selected_records"])
                                    for row in manifest.values()),
        "tokens": sum(counts.values()),
        "types": len(counts),
        "input_sha256": input_hashes,
        "source_manifest": manifest,
    }
    if selection == "preferred_lsi":
        summary["transcriber_preference"] = source["transcriber_preference"]
    if selection == "raw_201":
        old = legacy.corpus_word_types()
        summary["legacy_tokenizer_comparison"] = {
            "legacy_tokens": sum(old.values()),
            "legacy_types": len(old),
            "newly_included_occurrences": sum((counts - old).values()),
            "newly_included_types": len(counts.keys() - old.keys()),
            "legacy_only_occurrences": dict(old - counts),
            "explanation": (
                "The June splitter discarded dot-separated chunks containing "
                "filler/markup, comma or drawing boundaries; it also admitted "
                "one 'opal' occurrence inside an angle-bracket comment."
            ),
        }
    return counts, summary


class AuditedDictionary:
    """Preserve legacy matching, retaining headerless first entries."""

    def __init__(self, name: str, path: Path):
        raw = path.read_bytes()
        for encoding in ("utf-8", "iso-8859-2", "latin-1"):
            try:
                text = raw.decode(encoding)
                break
            except UnicodeDecodeError:
                continue
        lines = text.splitlines()
        has_count_header = bool(lines and lines[0].strip().isdigit())
        entries = lines[1:] if has_count_header else lines
        words = set()
        for line in entries:
            word = legacy.fold(line.split("/")[0].split("\t")[0].strip())
            if len(word) >= legacy.MIN_CORE:
                words.add(word)
        self.words = words
        self.sorted = sorted(words)
        self.metadata = {
            "path": portable(path), "sha256": hashlib.sha256(raw).hexdigest(),
            "encoding": encoding, "count_header_skipped": has_count_header,
            "folded_distinct_entries": len(words),
            "representation": ("Whitaker Latin stems" if name == "latin"
                               else "Hunspell entries without affix expansion"),
        }

    def match(self, candidate: str) -> tuple[bool, bool]:
        exact = candidate in self.words
        prefix = False
        if not exact and len(candidate) >= 4:
            index = bisect_left(self.sorted, candidate)
            prefix = (index < len(self.sorted)
                      and self.sorted[index].startswith(candidate))
        return exact, exact or prefix


def match_any(candidates: set, dictionary: AuditedDictionary) -> tuple[bool, bool]:
    exact = prefix = False
    for candidate in candidates:
        candidate_exact, candidate_prefix = dictionary.match(candidate)
        exact |= candidate_exact
        prefix |= candidate_prefix
    return exact, prefix


def percentile_interval(values: np.ndarray) -> list[float] | None:
    finite = values[np.isfinite(values)]
    if not len(finite):
        return None
    return [float(v) for v in np.quantile(finite, [.025, .975], method="linear")]


def ratio(numerator, denominator):
    result = np.full(np.shape(numerator), np.nan, dtype=float)
    return np.divide(numerator, denominator, out=result, where=denominator != 0)


def evaluate(counts: Counter, dictionaries: dict, null_shuffles: int,
             bootstraps: int) -> dict:
    types = sorted(counts)
    weights = np.array([counts[word] for word in types], dtype=float)
    total = float(weights.sum())
    rng = random.Random(NULL_SEED)
    real_candidates = [legacy.candidates(word) for word in types]
    null_candidates = []
    for word in types:
        variants = []
        for _ in range(null_shuffles):
            characters = list(word)
            rng.shuffle(characters)
            variants.append(legacy.candidates("".join(characters)))
        null_candidates.append(variants)

    # Use the same word-type resamples for every language, permitting paired
    # Croatian-minus-control comparisons. Occurrence weights stay attached to
    # sampled types. Null draws are fixed, so these are conditional intervals.
    bootstrap_rng = random.Random(BOOTSTRAP_SEED)
    indices = np.array([
        [int(bootstrap_rng.random() * len(types)) for _ in types]
        for _ in range(bootstraps)
    ], dtype=np.int32)
    results, boot_lifts = {}, {}
    for language, dictionary in dictionaries.items():
        real = np.array([match_any(c, dictionary) for c in real_candidates],
                        dtype=float)
        null = np.array([
            np.mean([match_any(c, dictionary) for c in variants], axis=0)
            for variants in null_candidates
        ], dtype=float)
        language_result = {}
        for column, tier in enumerate(("exact", "prefix4")):
            weighted_real = real[:, column] * weights
            weighted_null = null[:, column] * weights
            real_rate = float(weighted_real.sum() / total)
            null_rate = float(weighted_null.sum() / total)
            lifts = ratio(weighted_real[indices].sum(axis=1),
                          weighted_null[indices].sum(axis=1))
            if tier == "prefix4":
                boot_lifts[language] = lifts
            language_result[tier] = {
                "matched_token_occurrences": int(weighted_real.sum()),
                "matched_types": int(real[:, column].sum()),
                "real_token_rate": real_rate,
                "null_token_rate": null_rate,
                "token_lift": real_rate / null_rate if null_rate else None,
                "real_type_rate": float(real[:, column].mean()),
                "null_type_rate": float(null[:, column].mean()),
                "token_lift_ci95_conditional_word_type_bootstrap":
                    percentile_interval(lifts),
                "finite_bootstrap_replicates": int(np.isfinite(lifts).sum()),
            }
        results[language] = language_result
    hr_lift = results["croatian"]["prefix4"]["token_lift"]
    differences = {}
    for language in dictionaries:
        if language == "croatian":
            continue
        differences[language] = {
            "croatian_minus_control_lift": hr_lift - results[language]["prefix4"]["token_lift"],
            "unadjusted_paired_ci95_conditional_word_type_bootstrap":
                percentile_interval(boot_lifts["croatian"] - boot_lifts[language]),
        }
    best = max(results, key=lambda name: results[name]["prefix4"]["token_lift"])
    return {
        "languages": results,
        "paired_prefix4_lift_differences": differences,
        "description": {
            "primary_tier": "prefix4, token weighted",
            "secondary_tier": "exact stored-entry match, token weighted",
            "largest_primary_point_estimate": best,
            "croatian_has_largest_primary_point_estimate": best == "croatian",
            "identity_verdict": "not_established_by_dictionary_matching",
        },
    }


def holm_diagnostic(p_values: list[float], alpha: float = .05) -> dict:
    ordered = sorted(p_values)
    rejected = 0
    for index, p in enumerate(ordered):
        if p > alpha / (len(ordered) - index):
            break
        rejected += 1
    return {
        "family_size": len(ordered), "alpha": alpha,
        "first_holm_threshold": alpha / len(ordered),
        "holm_rejections": rejected,
    }


def coherence_diagnostics() -> dict:
    v3_path = ROOT / "validation/blind_decode_test/run_test_v3.py"
    v3 = load_module("zfd_v3_evidence_audit", v3_path)
    rows = []
    for name, config in v3.CONFIGS.items():
        pipeline = v3.build_pipeline(config)
        for folio in v3.FOLIOS:
            text = (v3.EVA_DIR / f"{folio}.txt").read_text(encoding="utf-8")
            real = v3.decode_eva_text(text, folio, pipeline=pipeline)
            words = [w for line in text.splitlines() for w in words_from_eva_line(line)]
            random.Random(20261129).shuffle(words)
            shuffled = v3.decode_eva_text(".".join(words), folio, pipeline=pipeline)
            rows.append({
                "configuration": name, "folio": folio, "tokens": len(words),
                "input_sha256": sha256_file(v3.EVA_DIR / f"{folio}.txt"),
                "original_coherence": real["coherence"],
                "permuted_word_order_coherence": shuffled["coherence"],
                "equal_operator_counts": real["operator_counts"] == shuffled["operator_counts"],
                "equal_category_counts": real["category_counts"] == shuffled["category_counts"],
                "equal_known_ratio": real["known_ratio"] == shuffled["known_ratio"],
            })
    receipt_path = ROOT / "validation/blind_decode_test/results_v3/v3_dual_config_results.json"
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    families, all_p = {}, []
    for name, config in receipt["configs"].items():
        p_values = [b["empirical_p"] for folio in config["folios"].values()
                    for b in folio["baselines"].values()]
        all_p.extend(p_values)
        families[name] = {
            **holm_diagnostic(p_values),
            "stored_p_values": p_values,
            "iterations_per_baseline": config["iterations_per_baseline"],
            "minimum_resolvable_empirical_p": 1 / (config["iterations_per_baseline"] + 1),
            "legacy_discriminating_folios": config["discriminating_folios"],
        }
    return {
        "word_order_permutation": rows,
        "permutation_seed": 20261129,
        "score_definition": (
            "0.30 known-stem ratio + 0.25 capped operator-type diversity + "
            "0.25 capped model-gloss-category diversity + 0.20 mean assigned "
            "confidence; no token-order term or independent semantic judgement."
        ),
        "archived_receipt_path": portable(receipt_path),
        "archived_receipt_sha256": sha256_file(receipt_path),
        "archived_empirical_p_families": families,
        "both_configurations_family": holm_diagnostic(all_p),
        "interpretation": (
            "The original per-comparison labels are retained. Holm here is a "
            "post hoc multiplicity diagnostic, not a changed historical gate. "
            "Thirty null iterations cannot resolve the first Holm threshold "
            "for 15 comparisons; non-rejection does not establish equality. "
            "Word-order invariance limits coherence to a bag-of-token score."
        ),
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "LANGUAGE_AUDIT_2026-11-29.json")
    parser.add_argument("--source", choices=("both", "preferred_lsi", "raw_201"), default="both")
    parser.add_argument("--null-shuffles", type=int, default=3)
    parser.add_argument("--bootstraps", type=int, default=500)
    args = parser.parse_args(argv)
    if args.null_shuffles < 1 or args.bootstraps < 2:
        parser.error("Use at least one null shuffle and two bootstrap replicates.")
    dictionaries = {
        language: AuditedDictionary(language, legacy.DICT_DIR / filename)
        for language, filename in DICTIONARIES.items()
    }
    code_paths = [Path(__file__), LEGACY_PATH,
                  ROOT / "zfd_decoder/src/tokenizer.py",
                  ROOT / "zfd_decoder/src/folio_sources.py",
                  ROOT / "06_Pipelines/complete_missing_folios.py",
                  ROOT / "zfd_decoder/data/operators.json",
                  ROOT / "validation/blind_decode_test/run_test_v3.py",
                  ROOT / "validation/blind_decode_test/decoder.py"]
    code_paths += sorted((ROOT / "zfd_decoder/src").glob("*.py"))
    code_paths += sorted((ROOT / "zfd_decoder/data").glob("*.csv"))
    code_paths += sorted((ROOT / "zfd_decoder/data").glob("*.json"))
    result = {
        "audit_version": "2026-11-29-source-clean-language-specificity-v1",
        "run_time_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "base_commit": subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "code_and_model_sha256": {portable(path): sha256_file(path)
                                  for path in sorted(set(code_paths))},
        "dictionary_manifest": {name: dictionary.metadata
                                for name, dictionary in dictionaries.items()},
        "method": {
            "key": {"char_key": legacy.CHAR_KEY, "gallows": legacy.GALLOWS_EXPANSION,
                    "suffix_codebook": legacy.SUFFIX_CODEBOOK,
                    "operator_prefixes": sorted(legacy.OPERATOR_PREFIXES,
                                                key=lambda prefix: (-len(prefix), prefix))},
            "key_refitted": False, "zfd_lexicon_used_for_dictionary_test": False,
            "matching": (
                "Existing optional operator/suffix stripping and literal/expanded "
                "gallows candidates. Exact tier matches a stored dictionary entry; "
                "prefix4 also accepts a whole candidate of length >=4 as a prefix "
                "of a stored entry. Minimum exact core length is 3."
            ),
            "null": "Within-word EVA character shuffles, preserving characters and length; candidate rules reapplied.",
            "null_shuffles_per_type": args.null_shuffles, "null_seed": NULL_SEED,
            "bootstrap_replicates": args.bootstraps, "bootstrap_seed": BOOTSTRAP_SEED,
            "bootstrap": (
                "Uniform resampling of word types with replacement; original "
                "token frequencies stay attached. Shared resamples across all "
                "languages yield paired differences. 2.5/97.5 percentile intervals "
                "use numpy.quantile(method='linear'). Null draws are held fixed."
            ),
            "numpy_version": np.__version__,
            "python_version": sys.version,
            "interval_scope": (
                "Conditional, unadjusted exploratory intervals over word types, "
                "not confidence of language identity; no page/hand-cluster "
                "resampling, null-generation uncertainty or multiplicity correction."
            ),
        },
        "limitations": [
            "Source selection is deduplicated by exact LSI record, not by independent physical token adjudication.",
            "The inherited key was developed for the Croatian hypothesis; no equal-budget refit or held-out semantic validation is performed.",
            "Per-language null lift calibrates this matching procedure; it does not make historical vocabulary, morphology or dictionary representation equivalent.",
            "The legacy ASCII fold is retained: accents collapse and undecomposed characters such as Polish ł are dropped. Latin stems and unexpanded Hunspell entries are different representations.",
            "Character shuffling disrupts EVA digraphs as well as ordering; the null is not a matched language model or a test of every constructed-text alternative.",
            "No Old Croatian, dialect-specific or Serbian dictionary control is supplied by this seven-dictionary test.",
        ],
        "sources": {},
    }
    selections = ("preferred_lsi", "raw_201") if args.source == "both" else (args.source,)
    for selection in selections:
        counts, source = load_sources(selection)
        source.update(evaluate(counts, dictionaries, args.null_shuffles, args.bootstraps))
        result["sources"][selection] = source
        print(f"{selection}: {source['source_identifiers']} IDs, {source['tokens']} tokens, {source['types']} types", flush=True)
        for language, values in source["languages"].items():
            row = values["prefix4"]
            print(f"  {language:10} lift={row['token_lift']:.4f} CI={row['token_lift_ci95_conditional_word_type_bootstrap']}", flush=True)
    result["coherence_diagnostics"] = coherence_diagnostics()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
