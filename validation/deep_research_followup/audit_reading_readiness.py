#!/usr/bin/env python3
"""Audit rule identity and previous processing without claiming a held-out test.

Uses the real CSV-reader and recipe source selectors, but runs neither decoder.
All paths and hashes in the result are repository-relative. Exit 1 means an
inventory or prior-receipt integrity check failed, not that a reading is false.
"""

import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
READER_RECEIPT = "validation/folio_reader/ACCEPTANCE_2026-11-23.json"
RECIPE_RECEIPT = "validation/compiler_audit/RESULTS_2026-11-23.json"
CLAIM_LEDGER = "data/image_native/claim_ledger.json"


def sha256_bytes(value):
    return hashlib.sha256(value).hexdigest()


def audit():
    # Source selection imports are standard-library-only and must not create
    # bytecode or regenerate any repository artifact.
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(ROOT / "zfd_decoder" / "src"))
    from folio_sources import available_folios, load_folio_source, lsi_records
    sys.path.insert(0, str(ROOT / "06_Pipelines"))
    from regenerate_corpus import corpus_sources

    errors = []

    def read_json(name):
        value = json.loads((ROOT / name).read_text(encoding="utf-8"))
        if not isinstance(value, dict):
            raise ValueError(f"JSON_OBJECT_REQUIRED:{name}")
        return value

    def hashes(names):
        result = {}
        for name in sorted(set(names)):
            path = ROOT / name
            if not path.is_file():
                errors.append(f"FILE_MISSING:{name}")
            else:
                result[name] = sha256_bytes(path.read_bytes())
        return result

    def compare_prior(expected, label):
        actual = hashes(expected)
        mismatches = sorted(name for name, digest in expected.items()
                            if actual.get(name) != digest)
        errors.extend(f"PRIOR_HASH_MISMATCH:{label}:{name}" for name in mismatches)
        return {"checked_files": len(expected), "mismatched_paths": mismatches}

    reader = read_json(READER_RECEIPT)
    recipe = read_json(RECIPE_RECEIPT)
    claims = read_json(CLAIM_LEDGER)
    configuration = reader["configuration"]
    reader_expected = {
        **configuration["code_sha256"], **configuration["data_sha256"],
        **reader["image_mapping_sha256"],
        configuration["lexicon_file"]: configuration["lexicon_sha256"],
    }
    checks = {
        "reader_rules_and_image_maps": compare_prior(reader_expected, "reader"),
        "recipe_rules_and_inputs": compare_prior(recipe["input_sha256"], "recipe"),
    }
    identifiers = available_folios()
    recipe_sources = corpus_sources()
    recipe_ids = {path.stem.removesuffix("_recipe")
                  for path in (ROOT / "translations" / "recipes").glob("f*_recipe.md")}
    prior_reader = reader["by_folio"]
    prior_recipe = recipe["canonical"]["locus_stats"]
    for label, actual in (("recipe_source", set(recipe_sources)),
                          ("recipe_output", recipe_ids),
                          ("prior_reader", set(prior_reader)),
                          ("prior_recipe", set(prior_recipe))):
        for folio in sorted(set(identifiers) - actual):
            errors.append(f"IDENTIFIER_MISSING:{label}:{folio}")
        for folio in sorted(actual - set(identifiers)):
            errors.append(f"IDENTIFIER_EXTRA:{label}:{folio}")

    source_hashes = {}
    rows = []
    for folio in identifiers:
        text, provenance = load_folio_source(folio, selection="auto")
        source_hashes[provenance["path"]] = provenance["sha256"]
        prior = prior_reader.get(folio)
        exact_reader_input = bool(prior) and all((
            prior.get("source") == provenance["kind"],
            prior.get("source_sha256") == provenance["sha256"],
            prior.get("text_sha256") == provenance["text_sha256"],
        ))
        if prior and not exact_reader_input:
            errors.append(f"PRIOR_READER_INPUT_MISMATCH:{folio}")
        output = f"translations/recipes/{folio}_recipe.md"
        output_hash = hashes([output]).get(output)
        recipe_text = recipe_sources.get(folio)
        rows.append({
            "source_id": folio,
            "csv_reader_input": {
                "kind": provenance["kind"], "path": provenance["path"],
                "file_sha256": provenance["sha256"],
                "selected_text_sha256": sha256_bytes(text.encode("utf-8")),
                "prior_processing_record_present": prior is not None,
                "exact_input_matches_prior_receipt": exact_reader_input,
            },
            "recipe_input": {
                "selected_text_sha256": (sha256_bytes(recipe_text.encode("utf-8"))
                                         if recipe_text is not None else None),
                "prior_processing_record_present": folio in prior_recipe,
                "published_output_path": output,
                "published_output_sha256": output_hash,
            },
            "previously_processed": prior is not None or folio in prior_recipe,
            "training_exposure": "unknown",
            "independent_holdout_status": "not_established",
        })

    reader_paths = [str(path.relative_to(ROOT)) for path in
                    [ROOT / "zfd_decoder" / "main.py",
                     *(ROOT / "zfd_decoder" / "src").glob("*.py"),
                     *(ROOT / "zfd_decoder" / "data").glob("*.json")]]
    reader_paths += ["zfd_decoder/data/lexicon_v2.csv",
                     "06_Pipelines/complete_missing_folios.py"]
    recipe_paths = ["06_Pipelines/" + name for name in (
        "zfd_decoder_v2.py", "regenerate_corpus.py", "complete_missing_folios.py",
        "process_all_folios.py")]
    recipe_paths += ["08_Final_Proofs/Master_Key/unified_lexicon_v3.json",
                     "folio_iiif_map.json"]
    models = {
        "csv_reader_shipping": {
            "entrypoint": "zfd_decoder/main.py:decode_for_reader",
            "source_selection": "auto: exact raw file, otherwise preferred LSI",
            "lexicon": "zfd_decoder/data/lexicon_v2.csv", "compound_enabled": True,
            "code_and_rule_sha256": hashes(reader_paths),
        },
        "canonical_recipe": {
            "entrypoint": "06_Pipelines/zfd_decoder_v2.py:ZFDDecoder",
            "source_selection": "regenerate_corpus.corpus_sources; recipe-specific cleaning",
            "lexicon": "08_Final_Proofs/Master_Key/unified_lexicon_v3.json",
            "code_and_rule_sha256": hashes(recipe_paths),
        },
    }
    evidence_hashes = hashes([
        READER_RECEIPT, RECIPE_RECEIPT, CLAIM_LEDGER,
        "docs/GOLD_ANNOTATION_PROTOCOL.md", "zfd_gold/cli.py", "zfd_gold/core.py",
        "zfd_image_native/metrics.py", "zfd_image_native/split.py",
        "06_Pipelines/glagolitic_ocr/data/folio_iiif_map.json",
        str(Path(__file__).resolve().relative_to(ROOT)),
    ])
    errors = sorted(set(errors))
    return {
        "schema": "zfd.fixed_rule_readiness_audit.v1",
        "scope": "Rule/source identity and prior processing inventory; no new decoding, semantic evaluation, or image adjudication.",
        "integrity_ok": not errors, "errors": errors,
        "counts": {
            "source_identifiers": len(identifiers),
            "preferred_lsi_identifiers": len(lsi_records()[0]),
            "with_published_recipe_output": len(set(identifiers) & recipe_ids),
            "with_prior_reader_processing": len(set(identifiers) & set(prior_reader)),
            "with_prior_recipe_processing": len(set(identifiers) & set(prior_recipe)),
            "exact_reader_input_matches": sum(row["csv_reader_input"]["exact_input_matches_prior_receipt"] for row in rows),
        },
        "without_documented_prior_processing": [row["source_id"] for row in rows
                                                if not row["previously_processed"]],
        "exposure_interpretation": "Previously processed/published does not establish mapping-training exposure. Absence from these inventories would not certify an unseen passage. No retrospective held-out split is asserted.",
        "source_unit_warning": "Identifiers include whole-page aliases and component panels; they are not independent physical pages or hands.",
        "prior_receipt_checks": checks,
        "models": models, "input_file_sha256": dict(sorted(source_hashes.items())),
        "evidence_file_sha256": evidence_hashes,
        "sources": rows,
        "recorded_claim_gates": claims,
        "independent_review_prerequisite": {
            "protocol": "docs/GOLD_ANNOTATION_PROTOCOL.md",
            "existing_task_command": "zfd-review create-task",
            "requirements": ["Current frozen Stage A authority and registered pixels",
                             "Valid page-local visual index and line identity",
                             "Independent image-only observations and adjudication",
                             "Separate diplomatic/semantic authority and declared leakage-resistant evaluation"],
            "gold_status": "Not established or adjudicated by this audit",
            "semantic_test_result": "not_run",
            "prospective_preregistration": False,
        },
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write JSON here; default stdout")
    args = parser.parse_args(argv)
    try:
        result = audit()
    except (OSError, ValueError, KeyError, TypeError, ImportError) as error:
        result = {"schema": "zfd.fixed_rule_readiness_audit.v1", "integrity_ok": False,
                  "errors": [f"AUDIT_INPUT_ERROR:{type(error).__name__}:{error}"]}
    serialized = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized, encoding="utf-8")
        print(json.dumps({key: result[key] for key in ("integrity_ok", "errors")}))
    else:
        print(serialized, end="")
    return 0 if result["integrity_ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
