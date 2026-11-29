"""Prevent face conflation and three-digit leaf loss in the legacy analysis."""

import hashlib
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('phase5_selection_test_target', ROOT / 'validation' / 'phase5_pharma.py')
phase5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(phase5)


class OccurrenceLoader:
    def find_stem_occurrences(self, stem, section):
        assert section == 'all'
        return [{'folio': name, 'token': stem} for name in
                ['f74v', 'f75v', 'f99r', 'f100r', 'f101v', 'f102v2', 'f103r', 'f1029v', 'pharma100r']]


def test_full_folio_number_and_combined_range(capsys):
    occurrences = phase5.get_al_ar_in_pharma(OccurrenceLoader())
    expected = ['f75v', 'f99r', 'f100r', 'f101v', 'f102v2']
    assert [row['folio'] for row in occurrences['al']] == expected
    assert [row['folio'] for row in occurrences['ar']] == expected


def test_exact_face_join_cannot_include_reverse_or_panels():
    rows = [{'folio': name} for name in ['f75r', 'f75v', 'f75v1', 'f75v2', 'f750v']]
    assert phase5.occurrences_for_annotation(rows, 'f75v_est') == [{'folio': 'f75v'}]


def test_explicit_panel_annotation_has_no_whole_page_fallback():
    rows = [{'folio': name} for name in ['f102v', 'f102v1', 'f102v2', 'f102r2']]
    assert phase5.occurrences_for_annotation(rows, 'f102v2') == [{'folio': 'f102v2'}]
    assert phase5.occurrences_for_annotation([{'folio': 'f102v'}], 'f102v2') == []


def test_unknown_annotation_suffix_is_not_silently_dropped():
    with pytest.raises(ValueError):
        phase5.annotation_source_id('f75v_unreviewed')


def test_historical_receipt_cannot_be_overwritten():
    before = hashlib.sha256(phase5.ARCHIVED_RESULTS.read_bytes()).hexdigest()
    with pytest.raises(SystemExit) as error:
        phase5.main(['--output', str(phase5.ARCHIVED_RESULTS)])
    assert error.value.code == 2
    assert hashlib.sha256(phase5.ARCHIVED_RESULTS.read_bytes()).hexdigest() == before
