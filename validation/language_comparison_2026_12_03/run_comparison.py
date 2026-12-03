#!/usr/bin/env python3
"""One frozen-key diagnostic; original repository is read-only."""
from pathlib import Path
import argparse, collections, datetime, functools, hashlib, importlib.util, json
import random, subprocess, sys, time
import numpy as np

SHUFFLES = 64
BOOTSTRAPS = 4000
NULL_SEED = 2026120301
TYPE_SEED = 2026120302
PAGE_SEED = 2026120303

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def interval(x, alpha=.05):
    return np.quantile(x, [alpha/2, 1-alpha/2], method='linear').tolist()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    repo, out = args.repo.resolve(), args.output.resolve()
    out.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    code = repo / 'validation/evidence_audit/audit_language_specificity.py'
    spec = importlib.util.spec_from_file_location('original_audit', code)
    audit = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(audit)
    receipt = json.loads((code.parent/'LANGUAGE_AUDIT_2026-11-29.json').read_text())
    current_sha = subprocess.check_output(['git','rev-parse','HEAD'], cwd=repo, text=True).strip()
    assert current_sha == '44730e61a7649a237a8d38b7108869508d899eed'
    assert not subprocess.check_output(['git','status','--porcelain'], cwd=repo, text=True).strip()

    langs = list(audit.DICTIONARIES)
    dictionaries = [audit.AuditedDictionary(n, audit.legacy.DICT_DIR/audit.DICTIONARIES[n]) for n in langs]
    for n, d in zip(langs, dictionaries):
        assert d.metadata['sha256'] == receipt['dictionary_manifest'][n]['sha256']
    counts, source = audit.load_sources('preferred_lsi')
    previous = receipt['sources']['preferred_lsi']
    assert source['source_manifest'] == previous['source_manifest']
    assert source['input_sha256'] == previous['input_sha256']
    types = sorted(counts)
    weights = np.array([counts[t] for t in types], dtype=np.int64)
    assert (len(types), int(weights.sum())) == (8079, 37892)
    ids = sorted(source['source_manifest'])
    index = {t:i for i,t in enumerate(types)}
    source_counts = np.zeros((len(ids),len(types)), dtype=np.int32)
    for pi, sid in enumerate(ids):
        txt, _ = audit.load_folio_source(sid, selection='lsi')
        for t,n in audit.cleaned_counts(txt).items():
            source_counts[pi,index[t]] = n
    assert np.array_equal(source_counts.sum(axis=0), weights)

    @functools.lru_cache(maxsize=500000)
    def candidate_matches(candidate):
        return np.array([d.match(candidate) for d in dictionaries], dtype=bool)

    def matches(word):
        result = np.zeros((len(langs),2), dtype=bool)
        for c in audit.legacy.candidates(word):
            result |= candidate_matches(c)
        return result

    real = np.zeros((len(types),len(langs),2), dtype=np.uint8)
    null_hits = np.zeros((len(types),len(langs),2), dtype=np.uint8)
    per_draw = np.zeros((SHUFFLES,len(langs),2), dtype=np.int64)
    rng = random.Random(NULL_SEED)
    for ti,t in enumerate(types):
        real[ti] = matches(t)
        for ri in range(SHUFFLES):
            letters = list(t)
            rng.shuffle(letters)
            hit = matches(''.join(letters))
            null_hits[ti] += hit
            per_draw[ri] += hit * weights[ti]
        if (ti+1) % 1000 == 0:
            print(f'Processed {ti+1}/{len(types)} word types; {time.monotonic()-started:.1f}s', flush=True)
    null = null_hits.astype(float)/SHUFFLES
    weighted_real = real * weights[:,None,None]
    weighted_null = null * weights[:,None,None]
    real_total = weighted_real.sum(axis=0)
    null_total = weighted_null.sum(axis=0)
    assert np.allclose(per_draw.mean(axis=0),null_total)
    for li,lang in enumerate(langs):
        for ki,tier in enumerate(['exact','prefix4']):
            assert int(real_total[li,ki]) == previous['languages'][lang][tier]['matched_token_occurrences']

    def bootstrap_rows(numerator, denominator, seed):
        generator = np.random.default_rng(seed)
        samples = np.empty((BOOTSTRAPS,len(langs),2))
        nr = len(numerator)
        for first in range(0,BOOTSTRAPS,100):
            last = min(first+100,BOOTSTRAPS)
            selection = generator.integers(0,nr,size=(last-first,nr))
            num = numerator[selection].sum(axis=1)
            den = denominator[selection].sum(axis=1)
            assert np.all(den > 0)
            samples[first:last] = num/den
        return samples

    type_boot = bootstrap_rows(weighted_real, weighted_null, TYPE_SEED)
    page_real = (source_counts.astype(float) @ real.reshape(len(types),-1)).reshape(len(ids),len(langs),2)
    page_null = (source_counts.astype(float) @ null.reshape(len(types),-1)).reshape(len(ids),len(langs),2)
    page_boot = bootstrap_rows(page_real,page_null,PAGE_SEED)
    lift = real_total/null_total
    statistics = {}
    for li,lang in enumerate(langs):
        statistics[lang] = {}
        for ki,tier in enumerate(['exact','prefix4']):
            statistics[lang][tier] = {
                'real_matched_tokens':int(real_total[li,ki]),
                'real_match_rate':float(real_total[li,ki]/weights.sum()),
                'mean_null_matched_tokens':float(null_total[li,ki]),
                'null_match_rate':float(null_total[li,ki]/weights.sum()),
                'lift':float(lift[li,ki]),
                'type_bootstrap_ci95':interval(type_boot[:,li,ki]),
                'source_bootstrap_ci95':interval(page_boot[:,li,ki]),
                'null_mean_mc_standard_error_matched_tokens':float(per_draw[:,li,ki].std(ddof=1)/np.sqrt(SHUFFLES)),
                'null_split_half_lifts':[float(real_total[li,ki]/x[:,li,ki].mean()) for x in np.array_split(per_draw,2)],
            }
    contrasts = {}
    for li,lang in enumerate(langs[1:],start=1):
        contrasts[lang] = {}
        for ki,tier in enumerate(['exact','prefix4']):
            td, pd = type_boot[:,0,ki]-type_boot[:,li,ki], page_boot[:,0,ki]-page_boot[:,li,ki]
            contrasts[lang][tier] = {
                'croatian_minus_control_lift':float(lift[0,ki]-lift[li,ki]),
                'type_paired_ci95':interval(td),'source_paired_ci95':interval(pd),
                'type_paired_bonferroni_percentile_interval':interval(td,.05/6),
                'source_paired_bonferroni_percentile_interval':interval(pd,.05/6),
            }
    numeric = out/'numeric_evidence.npz'
    np.savez_compressed(numeric, types=np.array(types),source_ids=np.array(ids),languages=np.array(langs),
                        weights=weights,source_counts=source_counts,real=real,null_hits=null_hits,
                        per_draw=per_draw,page_real=page_real,page_null=page_null,
                        type_bootstrap=type_boot,page_bootstrap=page_boot)
    inputs = [code,repo/'validation/decoy_language_test/run_decoy_test.py',
              repo/'zfd_decoder/src/folio_sources.py',repo/'zfd_decoder/src/tokenizer.py',
              repo/'06_Pipelines/complete_missing_folios.py',repo/'zfd_decoder/data/operators.json',
              repo/'02_Transcriptions/LSI_ivtff_0d.txt',code.parent/'LANGUAGE_AUDIT_2026-11-29.json']
    result = {
        'completed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'repository_commit':current_sha,'source_identifiers':len(ids),
        'selected_lsi_records':source['selected_lsi_records'],'tokens':int(weights.sum()),'types':len(types),
        'shuffles_per_type':SHUFFLES,'total_shuffled_word_draws':SHUFFLES*len(types),
        'bootstrap_replicates':BOOTSTRAPS,'seeds':{'null':NULL_SEED,'type':TYPE_SEED,'source':PAGE_SEED},
        'python':sys.version,'numpy':np.__version__,'key_refitted':False,'new_unseen_text':False,
        'source_manifest':source['source_manifest'],
        'dictionary_manifest':{n:d.metadata for n,d in zip(langs,dictionaries)},
        'input_sha256':{str(p.relative_to(repo)):sha(p) for p in inputs},
        'script_sha256':sha(Path(__file__)),'protocol_sha256':sha(out/'PROTOCOL.md'),
        'numeric_evidence_sha256':sha(numeric),'languages':statistics,'contrasts':contrasts,
        'largest_prefix_lift':langs[int(np.argmax(lift[:,1]))],
        'elapsed_seconds':time.monotonic()-started,
        'limitations':[
            'Diagnostic sensitivity run on previously analysed transcriptions, not a new blind decipherment.',
            'Frozen Croatian-developed key and heterogeneous modern resources, including Latin stems, remain.',
            'Null character permutations disrupt EVA digraphs; improved simulation precision does not cure this null-model limitation.',
            'Intervals are conditional on key/dictionaries/null draws; type and source resampling describe different uncertainty assumptions.',
            'Source IDs need not be independent physical pages, and neither bootstrap is a scribal-hand model.',
            'Bonferroni percentile intervals are exploratory bootstrap approximations, not a calibrated identity test.',
            'No equivalent Serbian, Bulgarian, Old Czech, or Church Slavonic historical corpus test is added.',
            'No statistical model of Ragusan provenance is present.',
        ],
    }
    assert not subprocess.check_output(['git','status','--porcelain'],cwd=repo,text=True).strip()
    (out/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ['tokens','types','shuffles_per_type','largest_prefix_lift','elapsed_seconds','languages','contrasts']},indent=2),flush=True)

if __name__ == '__main__':
    main()
