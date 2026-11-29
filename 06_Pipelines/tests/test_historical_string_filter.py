"""Keep historical word-shape calculations from claiming language validity."""

import importlib.util
from pathlib import Path
import sys
from types import SimpleNamespace

import pytest


ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture
def historical(monkeypatch):
    monkeypatch.syspath_prepend(str(ROOT / 'validation'))
    path = ROOT / 'scripts' / 'glagolitic_validation.py'
    spec = importlib.util.spec_from_file_location('historical_glyph_heuristics', path)
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, spec.name, module)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize('word, expected', [
    ('kost', True), ('xxxxa', True), ('zxcva', True),
    ('krv', False), ('prst', False), ('xxxxxa', False), ('', False),
])
def test_filter_preserves_historical_rule_and_known_counterexamples(historical, word, expected):
    assert historical.passes_basic_string_filter(word) is expected
    assert historical.is_phonotactically_valid(word) is expected


def test_candidate_rows_keep_legacy_alias_without_a_language_verdict(historical):
    rows = {row['voynich']: row for row in historical.generate_candidate_readings(['xxxxa', 'krv'])}
    assert rows['xxxxa']['basic_string_filter_pass'] is True
    assert rows['krv']['basic_string_filter_pass'] is False
    for row in rows.values():
        assert row['phonotactic_valid'] == row['basic_string_filter_pass']


def test_generated_reports_label_the_filter_and_do_not_claim_identification(historical, monkeypatch, tmp_path, capsys):
    # Exercise the real report writer without rewriting the retained historical
    # corpus reports or loading their old corpus selection.
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(historical, 'ZFDLoader', lambda _: SimpleNamespace(
        transcription={'f1r': [{'tokens': ['kost', 'xxxxa', 'krv', 'prst', 'da', 'toto']}]},
    ))
    verdict = historical.main()
    summary = (tmp_path / 'analysis' / 'validation_summary.md').read_text(encoding='utf-8')
    readings = (tmp_path / 'analysis' / 'candidate_readings.md').read_text(encoding='utf-8')
    output = capsys.readouterr().out
    assert 'HEURISTIC THRESHOLDS MET' in verdict
    for text in (summary, readings, output):
        assert 'krv and prst' in text
        assert 'not Croatian phonotactic validity' in text
    assert '| Basic string filter |' in summary
    assert '| Basic filter pass |' in readings
    assert 'supports the Glagolitic hypothesis' not in summary
