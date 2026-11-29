"""Regression checks for scientifically consequential audit input handling."""

import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("language_audit_test_target", HERE / "audit_language_specificity.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


def test_filler_and_drawing_boundaries_keep_glyph_words():
    text = "=== Folio f1r ===\n[Text]\nqokai!n<-><!plant>ch!ol,shol\n"
    assert audit.cleaned_counts(text) == {"qokain": 1, "chol": 1, "shol": 1}


def test_angle_bracket_comments_do_not_leak_dictionary_candidates():
    text = "<!otal.opal.okeey.lol.olol.><!pond>kol!kedy.qokedy.qoky"
    assert audit.cleaned_counts(text) == {"kolkedy": 1, "qokedy": 1, "qoky": 1}


def test_digraphs_are_not_joined_across_a_drawing_boundary():
    assert audit.cleaned_counts("c<->h.sh") == {"c": 1, "h": 1, "sh": 1}
    assert audit.legacy.transliterate("ch") == "h"


def test_headerless_latin_first_entry_is_retained():
    dictionary = audit.AuditedDictionary("latin", audit.legacy.DICT_DIR / "la_words.txt")
    assert dictionary.metadata["count_header_skipped"] is False
    assert "abac" in dictionary.words
    assert dictionary.match("abac") == (True, True)


def test_hunspell_numeric_header_is_not_an_entry():
    dictionary = audit.AuditedDictionary("croatian", audit.legacy.DICT_DIR / "hr_HR.dic")
    assert dictionary.metadata["count_header_skipped"] is True
    assert dictionary.metadata["folded_distinct_entries"] == 53167


def test_prefix_tier_keeps_whole_candidate_and_exact_three_character_match():
    dictionary = audit.AuditedDictionary.__new__(audit.AuditedDictionary)
    dictionary.words = {"abc", "abcdxyz"}
    dictionary.sorted = sorted(dictionary.words)
    assert dictionary.match("abc") == (True, True)
    assert dictionary.match("abcd") == (False, True)
    assert dictionary.match("abcde") == (False, False)


def test_preferred_source_accounts_for_every_selected_record():
    counts, summary = audit.load_sources("preferred_lsi")
    pages, _ = audit.lsi_records()
    assert set(summary["source_manifest"]) == set(pages)
    assert summary["selected_lsi_records"] == sum(len(records) for records in pages.values())
    assert summary["source_identifiers"] == 226
    assert summary["selected_lsi_records"] == 5221
    assert sum(counts.values()) == 37892


def test_raw_source_retains_previously_lost_tokens():
    _, summary = audit.load_sources("raw_201")
    assert summary["source_identifiers"] == 201
    assert summary["tokens"] == 43246
    assert summary["types"] == 8386
    assert summary["legacy_tokenizer_comparison"]["newly_included_occurrences"] == 7435
    assert summary["legacy_tokenizer_comparison"]["legacy_only_occurrences"] == {"opal": 1}


def test_thirty_iterations_cannot_clear_fifteen_test_holm_gate():
    diagnostic = audit.holm_diagnostic([1 / 31] * 15)
    assert diagnostic["holm_rejections"] == 0
    assert diagnostic["first_holm_threshold"] < 1 / 31


def test_current_coherence_has_no_word_order_signal():
    diagnostics = audit.coherence_diagnostics()
    rows = diagnostics["word_order_permutation"]
    assert len(rows) == 10
    for row in rows:
        assert row["original_coherence"] == row["permuted_word_order_coherence"]
        assert row["equal_operator_counts"]
        assert row["equal_category_counts"]
        assert row["equal_known_ratio"]
