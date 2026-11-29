#!/usr/bin/env python3
"""Reproduce the 2026-11-29 audit of the exact cited V27 OCR source.

This is a diagnostic of historical substring counts, not a commodity recognizer.
The source is public-domain printed material with imperfect OCR. The complete
download includes Google front matter and the book's index. It is deliberately
not normalized, silently corrected, or embedded in the repository.
"""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.request import urlopen


SOURCE_URL = (
    "https://archive.org/download/monumentaspecta09unkngoog/"
    "monumentaspecta09unkngoog_djvu.txt"
)
SOURCE_SHA256 = "084c15ad7cb411ca0ddd5d56c67f9c2a2c58cd821f90781d78de32cd2e157bf9"
PDF_URL = (
    "https://archive.org/download/monumentaspecta09unkngoog/"
    "monumentaspecta09unkngoog.pdf"
)
PDF_SHA256 = "2870cb6702a60aa04b4b44e6d3cab0319334c128f026b19188fe473c7e4bd4a9"
ITEM_URL = "https://archive.org/details/monumentaspecta09unkngoog"

# These reproduce the displayed search forms in the February report, except
# where the report explicitly gives a root, or its slash notation is ambiguous.
# Root results and exact-token results are kept separate. Neither is a screened
# historical commodity count. See the human-reviewed cases below.
SEARCHES = {
    "salt": ["sal", "sale", "salis"],
    "water": ["aqua"],
    "honey": ["mel", "melle"],
    "wine": ["vinum", "vino"],
    "wax": ["cera", "cerae"],
    "oil": ["oleum", "oleo"],
    "pepper": ["piper"],
    "iron_displayed_forms": ["ferrum", "ferro"],
    "silver": ["argentum", "argent"],
    "rose": ["rosa"],
    "aloe": ["aloe"],
    "west_direction": ["ponente"],
    "east_direction": ["levante"],
    "navigation_root": ["navig"],
    "merchant_root": ["mercat"],
    "venetian_root": ["veneti"],
    "customs": ["dohana"],
    "duty": ["gabella"],
    "pound_fragment": ["libra"],
    "ounce_fragment": ["uncia"],
    "care_fragment": ["cura"],
    "francisc_fragment": ["francisc"],
    "stagnum": ["stagnum"],
    "apothecary_root": ["speciari"],
}


def scan_url(leaf_index: int) -> str:
    """Internet Archive uses zero-based scan indexes, not printed page numbers."""
    return f"{ITEM_URL}/page/n{leaf_index}/mode/1up"


def contexts(text: str, pattern: str, radius: int = 120) -> list[dict]:
    result = []
    for match in re.finditer(pattern, text, re.IGNORECASE):
        result.append({
            "start_character": match.start(),
            "end_character": match.end(),
            "matched_ocr": match.group(),
            "context_ocr": " ".join(
                text[max(0, match.start() - radius):match.end() + radius].split()
            ),
        })
    return result


def search_counts(text: str, forms: list[str]) -> dict:
    lower = text.lower()
    words = re.findall(r"\S+", lower)
    individual = []
    positions = set()
    for form in forms:
        matches = list(re.finditer(re.escape(form), lower))
        positions.update(m.start() for m in matches)
        individual.append({
            "literal": form,
            "substring_occurrences": len(matches),
            "whole_token_regex": rf"\b{re.escape(form)}\b",
            "whole_token_occurrences": len(
                re.findall(rf"\b{re.escape(form)}\b", lower)
            ),
            "containing_whitespace_tokens": dict(
                sorted(Counter(w for w in words if form in w).items())
            ),
        })
    return {
        "forms": individual,
        "sum_of_separate_substring_counts": sum(
            row["substring_occurrences"] for row in individual
        ),
        "distinct_start_positions": len(positions),
    }


def audit(raw: bytes) -> dict:
    digest = hashlib.sha256(raw).hexdigest()
    if digest != SOURCE_SHA256:
        raise ValueError(
            f"Source SHA-256 mismatch: expected {SOURCE_SHA256}, got {digest}. "
            "No receipt was produced; review a changed source explicitly."
        )
    text = raw.decode("utf-8")
    rare_cases = []
    # Manual classifications were checked against the actual scanned PDF pages.
    case_info = {
        "aloe": [(
            46, 56, "OCR reads galoe; printed text reads galee in a payment for galley work.",
            "rejected_as_aloe", "pro laborerio galee", "1360-10-01",
        )],
        "rosa": [
            (14, 24, "OCR corrupts a personal name in a financial record; the scan reads Çereva.",
             "rejected_as_rose", "Çive de Çereva", None),
            (19, 29, "OCR groSa/grosa is printed gross., a monetary abbreviation in a blacksmith price rule.",
             "rejected_as_rose", "novo plus gross. tribus", "1359-12-28"),
        ],
        "piper": [
            (54, 64, "Printed piperata in a gift/provision list; keep distinct from a direct plain-pepper count.",
             "piperata_context_only", "Libras xx de piperata", None),
            (261, 271, "Printed pipere with candles and saffron in a proposed gift to Count Vojslav; the named proposal is marked cassum.",
             "pepper_mentioned_in_rejected_proposal", "de candelotis, pipere et çafrano (cassum)", "1363-05-04"),
        ],
    }
    for term, annotations in case_info.items():
        hits = contexts(text, re.escape(term))
        if len(hits) != len(annotations):
            raise ValueError(f"Unexpected number of frozen-source matches for {term}")
        for hit, (page, leaf, note, classification, transcription, date) in zip(
            hits, annotations, strict=True
        ):
            rare_cases.append({
                "search": term, **hit,
                "printed_page": page,
                "scan_leaf_index": leaf,
                "scan_url": scan_url(leaf),
                "record_date_if_established": date,
                "manual_scan_transcription": transcription,
                "manual_classification": classification,
                "manual_review_note": note,
            })

    professional_hits = contexts(text, r"speciari\w*")
    professional_pages = [(328, 338), (328, 338), (332, 342), (333, 343)]
    if len(professional_hits) != len(professional_pages):
        raise ValueError("Unexpected apothecary-root matches")
    for hit, (page, leaf) in zip(professional_hits, professional_pages, strict=True):
        hit.update({"printed_page": page, "scan_leaf_index": leaf, "scan_url": scan_url(leaf)})

    medical_hits = contexts(text, r"medico\s+cirogico", radius=190)
    for hit in medical_hits:
        hit.update({
            "printed_page": 4, "scan_leaf_index": 14, "scan_url": scan_url(14),
            "manual_record_date": "1359-08-07",
            "manual_classification": "council_authorizes_recruitment_of_surgical_physician",
        })

    return {
        "audit_version": "2026-11-29.v1",
        "source": {
            "url": SOURCE_URL, "sha256": digest, "byte_count": len(raw),
            "unicode_characters": len(text),
            "whitespace_token_count": len(text.split()),
            "scope": "Complete unmodified downloaded OCR, including modern front matter and printed index.",
            "pdf_used_for_manual_review": {"url": PDF_URL, "sha256": PDF_SHA256, "page_count": 383},
        },
        "methods": {
            "substring": "Case-insensitive literal occurrences, no spelling normalization.",
            "whole_token": "Unicode regex word boundaries around the displayed form; punctuation can separate corrupt OCR, so this is not semantic validation.",
            "distinct_start_positions": "Union of character start offsets across displayed forms; identifies nested searches counted more than once.",
            "contexts": "Character offsets are zero-based Unicode-string offsets in the pinned UTF-8 source; whitespace is collapsed only in displayed snippets.",
            "classification": "Human contextual readings of listed scanned pages. The script reproduces retrieval and attaches these explicit annotations; it does not automatically classify Latin.",
            "interpretation": "No result here estimates commodity abundance, import volume, complete manuscript absence, or source-language identity.",
        },
        "bibliographic_review": {
            "volume": "Monumenta Ragusina, Libri Reformationum, tomus III, A. 1359–1364; MSHSM volume XXVII",
            "publication_place_and_year": "Zagrabiae, 1895",
            "title_scan": scan_url(7),
            "series_title_scan": scan_url(6),
            "preface_scan": scan_url(9),
            "preface_date": "1895-12-10",
            "preface_attribution": "The Academy's board says it asked Josip Gelcich to proofread against the original and supplement passages. It does not present all three series editors as this volume's joint editors.",
            "ocr_warning": "The series-title OCR says 1896 and the volume-title OCR says 1805; both scanned title pages read 1895.",
        },
        "search_counts": {name: search_counts(text, forms) for name, forms in SEARCHES.items()},
        "all_rare_root_matches": rare_cases,
        "positive_professional_records": {
            "apothecary_root_hits": professional_hits,
            "interpretation": "The four root hits include Francisci twice in one property entry, Paulucius, and a Blasius Francisci entry. They are not four independent apothecary establishments.",
            "surgical_physician_recruitment": medical_hits,
        },
        "diagnostic_contexts": {
            "non_honey_melius": contexts(text, r"\bmelius\b")[:2],
            "non_ounce_all_uncia": contexts(text, "uncia"),
            "non_weight_modern_library": contexts(text, r"librar(?:y|ies)"),
            "francisc_all_hits": contexts(text, "francisc"),
            "place_name_stagnum_examples": contexts(text, r"\bstagnum\b")[:3],
            "property_boundary_directions": contexts(text, r"a Levante ad Ponentem")[:2],
        },
        "verdict": "February aggregate searches are not verified commodity counts. Rare aloe and rose claims are false positives in the exact cited OCR. Positive professional and selected commodity references survive only with their individual contexts.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--source", type=Path, help="Local exact downloaded OCR file")
    source.add_argument("--fetch", action="store_true", help="Fetch the pinned public OCR URL into memory")
    parser.add_argument("--output", type=Path, help="Write the deterministic JSON receipt; otherwise use stdout")
    args = parser.parse_args()
    try:
        if args.fetch:
            with urlopen(SOURCE_URL, timeout=45) as response:
                raw = response.read()
        else:
            raw = args.source.read_bytes()
        output = json.dumps(audit(raw), ensure_ascii=False, indent=2) + "\n"
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(output, encoding="utf-8")
        else:
            sys.stdout.write(output)
    except (OSError, UnicodeError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
