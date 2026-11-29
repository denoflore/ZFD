"""Regressions for the retained EVA-derived edition's integration defects."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

import pytest


ROOT = Path(__file__).resolve().parents[2]
LEGACY = ROOT / '06_Pipelines' / 'glagolitic_ocr'


def load_module(name, path, monkeypatch):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, name, module)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def legacy(monkeypatch):
    # Restore import paths and private/simple script module names after each
    # case, so root collection can safely include the other decoder suites.
    monkeypatch.syspath_prepend(str(ROOT))
    monkeypatch.syspath_prepend(str(LEGACY))
    reference = load_module('character_reference', LEGACY / 'character_reference.py', monkeypatch)
    engine = load_module('transliteration_engine', LEGACY / 'transliteration_engine.py', monkeypatch)
    corpus = load_module('legacy_corpus_integration', LEGACY / 'run_corpus.py', monkeypatch)
    site = load_module('legacy_edition_site', ROOT / 'voynich-edition' / 'scripts' / 'build_site.py', monkeypatch)
    data = load_module('legacy_edition_data', ROOT / 'voynich-edition' / 'scripts' / 'build_data.py', monkeypatch)
    return SimpleNamespace(corpus=corpus, site=site, data=data, reference=reference, engine=engine)


def test_glagolitic_letters_follow_unicode_identity_in_every_reference(legacy):
    # Letter identities come from the Unicode Glagolitic chart, independently
    # of the proposed EVA correspondence. A self-consistent wrong map fails.
    import unicodedata
    expected = {
        'Az': 'AZU', 'Est': 'YESTU', 'Izhe': 'IZHE', 'On': 'ONU',
        'Uk': 'UKU', 'Yat': 'YATI', 'Yer': 'YERU', 'Buky': 'BUKY',
        'Glagoli': 'GLAGOLI', 'Dobro': 'DOBRO', 'Kako': 'KAKO',
        'Pokoj': 'POKOJI', 'Tvrdo': 'TVRIDO', 'Vede': 'VEDE',
        'Zhivete': 'ZHIVETE', 'Zemlja': 'ZEMLJA', 'Slovo': 'SLOVO',
        'Frt': 'FRITU', 'Xer': 'HERU', 'Sha': 'SHA', 'Dzelo': 'DZELO',
        'Tsi': 'TSI', 'Chrv': 'CHRIVI', 'Shta': 'SHTA',
        'Ljudie': 'LJUDIJE', 'Myslete': 'MYSLITE', 'Nash': 'NASHI',
        'Rtsi': 'RITSI', 'I': 'I', 'Djerv': 'DJERVI', 'Yeri': 'YERI',
        'Yu': 'YU',
    }
    saved = json.loads((LEGACY / 'data' / 'glagolitic_alphabet.json').read_text(encoding='utf-8'))
    reference = legacy.reference.GLAGOLITIC_ALPHABET
    assert set(saved['characters']) == set(reference)
    for char, data in reference.items():
        actual = unicodedata.name(char)
        assert actual == 'GLAGOLITIC CAPITAL LETTER ' + expected[data['name']]
        assert data['unicode'] == f'U+{ord(char):04X}'
        assert data['unicode_name'] == actual
        assert saved['characters'][char] == dict(data, codepoint=ord(char))
    assert saved['eva_mapping'] == legacy.reference.EVA_TO_GLAGOLITIC
    assert saved['statistics']['total_characters'] == len(reference)


def test_glagolitic_renderer_uses_named_letters_without_alias_collisions(legacy):
    import unicodedata
    expected = {
        'k': 'KAKO', 'l': 'LJUDIJE', 'm': 'MYSLITE', 'n': 'NASHI',
        'o': 'ONU', 'r': 'RITSI', 's': 'SLOVO', 't': 'TVRIDO',
        'c': 'TSI', 'sh': 'SHA', 'y': 'YERU', 'i': 'IZHE',
    }
    engine = legacy.engine.TransliterationEngine()
    for eva, name in expected.items():
        rendered, unknown, score = engine.eva_to_glagolitic(eva)
        assert unknown == [] and score == 1.0
        assert unicodedata.name(rendered) == 'GLAGOLITIC CAPITAL LETTER ' + name
        assert legacy.reference.get_char_by_eva(eva) == rendered
    selected = [data['eva'] for data in legacy.reference.GLAGOLITIC_ALPHABET.values()
                if data['eva'] is not None]
    assert len(selected) == len(set(selected))


def test_glagolitic_round_trip_preserves_intended_named_letter_values(legacy):
    engine = legacy.engine.TransliterationEngine()
    # In particular, actual Kako must never reverse to l and Sha to y.
    assert engine.glagolitic_to_latin('ⰍⰎⰏⰐⰜⰝⰞⰛⰟⰡⰣ') == 'klmncčšštyěju'
    assert engine.glagolitic_to_latin('ⰽⰾⰿⱀⱌⱍⱎⱋⱏⱑⱓ') == 'klmncčšštyěju'
    for eva, latin in [('kosti', 'kosti'), ('shol', 'šol'), ('cth', 'kth'),
                       ('cph', 'kph'), ('ckh', 'kkh'), ('cfh', 'kfh')]:
        word = engine.transliterate_word(eva)
        assert word.latin == latin
        assert word.unmapped == []


def run_cli(script, *args):
    return subprocess.run(
        [sys.executable, str(LEGACY / script), *map(str, args)],
        text=True, capture_output=True, check=False,
    )


def test_engine_accepts_its_canonical_uppercase_mapping():
    result = run_cli('transliteration_engine.py', '--validate')
    assert result.returncode == 0, result.stdout + result.stderr
    assert '[FAIL]' not in result.stdout


def test_engine_validation_failure_reaches_process_exit_status():
    # Simulate a damaged mapping and execute the actual CLI validation path.
    script = LEGACY / 'transliteration_engine.py'
    driver = (
        'import pathlib, runpy, sys; '
        'sys.path.insert(0, str(pathlib.Path(sys.argv[1]).parent)); '
        'ns = runpy.run_path(sys.argv[1]); '
        'ns["main"].__globals__["SINGLE_MAP"]["d"] = "?"; '
        'sys.argv = [sys.argv[1], "--validate"]; '
        'raise SystemExit(ns["main"]())'
    )
    result = subprocess.run(
        [sys.executable, '-c', driver, str(script)],
        text=True, capture_output=True, check=False,
    )
    assert result.returncode == 1, result.stdout + result.stderr
    assert '[FAIL]' in result.stdout


def test_parser_validation_failure_reaches_process_exit_status(tmp_path):
    source = tmp_path / 'invalid.ivtff'
    source.write_text('# No transcribed records\n', encoding='utf-8')
    result = run_cli(
        'ivtff_parser.py', '--input', source, '--output', tmp_path / 'parsed.json', '--validate',
    )
    assert result.returncode == 1, result.stdout + result.stderr
    assert '[FAIL]' in result.stdout


def test_corpus_validation_failure_reaches_process_exit_status(tmp_path):
    data = tmp_path / 'data'
    data.mkdir()
    (data / 'ivtff_parsed.json').write_text('{}', encoding='utf-8')
    result = run_cli(
        'run_corpus.py', '--data-dir', data, '--output-dir', tmp_path / 'output', '--validate',
    )
    assert result.returncode == 1, result.stdout + result.stderr
    assert '[FAIL] f13v.json not found' in result.stdout


def test_all_legacy_identifiers_survive_with_labelled_yale_references(tmp_path, legacy):
    runner = legacy.corpus.CorpusRunner(LEGACY / 'data', tmp_path)
    results = {
        folio: runner.process_folio(folio, data)
        for folio, data in runner.ivtff_data.items()
    }
    assert len(results) == 225
    assert sum(len(result['lines']) for result in results.values()) == 5216
    assert runner.stats['total_words'] == 37026
    assert all(result['folio'] == folio for folio, result in results.items())
    assert all(result['image_reference']['available'] for result in results.values())
    assert all(
        ref['image_url'].startswith('https://collections.library.yale.edu/iiif/2/')
        for result in results.values() for ref in result['image_reference']['references']
    )
    panel = results['f102r1']['image_reference']
    assert panel['folio'] == 'f102r1'
    assert panel['base_folio'] == 'f102r'
    assert panel['label'] == '101v (part) and 102r'
    assert 'no panel crop or word coordinates are inferred' in panel['note']


def test_unknown_image_is_explicit_and_does_not_invent_a_scan(tmp_path, legacy):
    runner = legacy.corpus.CorpusRunner(LEGACY / 'data', tmp_path)
    result = runner.process_folio('f999r', {'lines': [{'line_num': 1, 'eva_words': ['o']}]})
    assert result['iiif_url'] is None
    assert result['image_reference']['available'] is False
    assert result['image_reference']['references'] == []
    assert result['folio'] == 'f999r'
    runner.save_markdown('f999r', result)
    rendered = (tmp_path / 'md' / 'f999r.md').read_text(encoding='utf-8')
    assert 'No labelled image reference is available' in rendered
    assert 'placeholder.com' not in rendered
    assert '(None)' not in rendered


def test_corpus_mean_uses_actual_word_fractions_not_confidence_bins(tmp_path, legacy):
    runner = legacy.corpus.CorpusRunner(LEGACY / 'data', tmp_path)
    runner.process_folio('f13v', {'lines': [
        {'line_num': 1, 'eva_words': ['o', 'o', 'z']},
        {'line_num': 2, 'eva_words': ['o']},
    ]})
    # Three fully mapped words and one unknown word; unequal line lengths.
    assert runner.stats['per_folio']['f13v']['avg_confidence'] == 0.75
    legacy.corpus.CorpusStatistics(runner.stats, tmp_path).save_json()
    saved = json.loads((tmp_path / 'CORPUS_STATISTICS.json').read_text(encoding='utf-8'))
    assert saved['summary']['average_confidence'] == 0.75
    assert 'not accuracy estimates' in saved['confidence_definition']


def test_expanded_croatian_is_not_labelled_english_in_either_reader(tmp_path, legacy):
    runner = legacy.corpus.CorpusRunner(LEGACY / 'data', tmp_path)
    result = runner.process_folio('f13v', {'lines': [{'line_num': 1, 'eva_words': ['daiin']}]})
    rendered = legacy.site.render_glagolitic_section(result)
    assert 'Expanded Croatian' in rendered
    assert '>English</span>' not in rendered
    assert 'Mean mapped-character fraction: 100%' in rendered
    assert 'not accuracy estimates' in rendered
    runner.save_markdown('f13v', result)
    markdown = (tmp_path / 'md' / 'f13v.md').read_text(encoding='utf-8')
    assert '| Expanded Croatian |' in markdown
    assert '| English |' not in markdown


def test_static_viewer_preserves_composite_and_alternative_labels(legacy):
    reference = legacy.site.image_for_folio('f101v')
    assert len(reference['references']) > 1
    rendered = legacy.site.render_scan_viewer(reference)
    for alternative in reference['references']:
        assert alternative['label'] in rendered
        assert alternative['full_url'] in rendered
    assert '101v (part) and 102r' in rendered
    assert 'no panel crop or word coordinates are inferred' in rendered
    assert 'archive.org' not in rendered
    unknown = legacy.site.render_scan_viewer(legacy.site.image_for_folio('f999r'))
    assert 'No labelled image reference is available' in unknown
    assert '<img' not in unknown


def test_static_metadata_resolves_real_yale_ids_and_retains_unknowns(legacy):
    url = legacy.data.get_beinecke_iiif_url('f102r1')
    assert url.startswith('https://collections.library.yale.edu/iiif/2/100')
    assert 'beinecke:voynich_' not in url
    assert legacy.data.get_beinecke_iiif_url('f999r') is None


def test_static_folio_preserves_all_interlinear_blocks_and_score_definition(legacy):
    folio = {
        'folio_id': 'f13v', 'section': 'Herbal', 'confidence': 70,
        'interlinear_blocks': [{'eva': f'block-{index}'} for index in range(12)],
    }
    rendered = legacy.site.render_folio_page(folio, [folio], {}, {})
    assert 'block-11' in rendered
    assert rendered.count('class="interlinear-block"') == 12
    assert 'Parser score: 70%' in rendered
    assert 'mean of rounded line-average' in rendered
    assert 'tokens counted as resolved' in rendered
    assert '% confidence' not in rendered


def test_index_counts_full_decoder_output_beyond_truncated_tables(legacy):
    words = [
        {'stem': {'form': f'stem{index:02d}', 'meaning_en': f'candidate {index}',
                  'latin': '', 'category': 'ingredient'}}
        for index in range(22)
    ]
    class Decoder:
        def decode_folio(self, text, folio_id):
            return {'stats': {'total_words': len(words)}, 'lines': [{'words': words}]}

    # A recipe page shows only the first20; the full decoder emits22 forms.
    folios = [{'folio_id': 'f1r', 'section': 'Herbal', 'confidence': 70,
               'ingredients': [{'stem': word['stem']['form'], 'occurrences': 1}
                               for word in words[:20]]}]
    index = legacy.data.build_ingredient_index(folios, {'f1r': 'source text'}, Decoder())
    assert index['summary']['unique_emitted_stems'] == 22
    assert index['summary']['emitted_stem_occurrences'] == 22
    assert index['summary']['source_tokens'] == 22
    assert index['ingredient_concordance']['stem21']['by_source'] == {'f1r': 1}
    rendered = legacy.site.render_index_page(folios, {}, index)
    assert rendered.count('class="ingredient-row"') == 22
    assert 'stem21' in rendered
    assert 'data-search=' in rendered
    assert '.folio-row, .ingredient-row' in rendered
    assert 'Source Concordance' in rendered
    assert 'overlapping whole-page and panel readings' in rendered


def test_index_rejects_a_recipe_source_set_mismatch(legacy):
    with pytest.raises(ValueError, match='Recipe/source identifiers differ'):
        legacy.data.build_ingredient_index([{'folio_id': 'f1r'}], {'f2r': 'text'}, object())


def test_current_canonical_index_has_complete_counts_and_source_concordance(legacy):
    folios = [legacy.data.parse_recipe_file(path)
              for path in sorted((ROOT / 'translations' / 'recipes').glob('*_recipe.md'))]
    index = legacy.data.build_ingredient_index(folios)
    assert index['summary']['source_identifiers'] == 244
    assert index['summary']['source_tokens'] == 48379
    assert len(index['source_text_sha256']) == 244
    rows = {row['stem']: row for row in index['ingredients']}
    # Independently audited emitted-form counts, not recipe top-table sums.
    assert rows['ol']['total_mentions'] == 3421
    assert rows['ros']['total_mentions'] == 5
    assert set(rows['ros']['by_source']) == {'f9v', 'f105v', 'f115v'}
    assert all(row['total_mentions'] == sum(row['by_source'].values()) for row in rows.values())
    assert index['summary']['emitted_stem_occurrences'] == sum(row['total_mentions'] for row in rows.values())
    summary = json.loads((ROOT / 'translations' / 'PIPELINE_SUMMARY_v3.json').read_text(encoding='utf-8'))
    corpus_index = legacy.data.render_recipe_corpus_index(summary, [folio['folio_id'] for folio in folios])
    import re
    links = re.findall(r'\]\(recipes/(f\d+[rv]\d*)_recipe\.md\)', corpus_index)
    assert len(links) == 244
    assert set(links) == set(summary['loci'])
    assert all((ROOT / 'translations' / 'recipes' / f'{source_id}_recipe.md').is_file() for source_id in links)
    assert '48,379' in corpus_index and '46,578' in corpus_index
    with pytest.raises(ValueError, match='source identifiers differ'):
        legacy.data.render_recipe_corpus_index(summary, ['f1r'])
