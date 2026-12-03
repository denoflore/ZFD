# Frozen-key language comparison: expanded null and uncertainty controls

**3 December 2026.** Computation completed 09:55:45 Eastern. Source revision `44730e61a7649a237a8d38b7108869508d899eed`. Separate computational diagnostic, independently reviewed within scope. Not an unseen decipherment or a historical-language/provenance admission; all existing canonical gates remain unchanged. Supplements [the 29 November audit](REPORT.md) and [seven-language comparison](../decoy_language_test/DECOY_TEST_REPORT.md).

<!-- zfd-evidence-status
evidence_status: legacy_eva_derived_hypothesis
primary_input: inherited_transcription
image_native_confirmed: false
translation_confirmed: false
provenance_confirmed: false
-->

## Findings

The new fixed-key comparison favours Croatian over the supplied modern Czech and Slovak dictionary resources under the predeclared conditional statistic. It does not establish Croatian superiority over the full seven-resource comparison set, a decipherment, or a probability of Ragusan provenance.

Czech had already been included in the existing seven-language comparison. That earlier November audit used three character-shuffle draws per word type and did not resolve any Croatian-versus-control contrast in its preferred-source analysis. This separate run uses the same input, key, dictionaries and scoring rules, with 64 new shuffle draws per word type and 4,000 paired resamples. The real match counts are unchanged; the new null estimates change the lifts. Both earlier and present results remain recorded with their exact settings.

The earlier **82% Ragusan** figure comes from a historical analyst-assigned confidence table, increasing a prior 75% figure. The inspected source does not give a calibrated probability model or derivation. Its 29 November corrigendum withdraws the historical language/provenance conclusions as current validated measurements. The current evidence dossier does not replace it with another geographic probability.

Historical controls also matter: Old Czech was genuinely written in angular Glagolitic near the relevant period. Moreover, Croatian Church Slavonic liturgical material was copied in Prague. A Croatian-looking linguistic result therefore does not locate the place where a manuscript was produced.

## 1. Source and method frozen before execution

A separate protocol fixed the comparison before execution. Repository revision:

`44730e61a7649a237a8d38b7108869508d899eed`

The comparison used a clean checkout and a standalone driver outside the repository. The checkout was clean before and after computation. No repository writes or permission changes were attempted during the original diagnostic run. Publication was separately authorized afterwards.

The source adapter selects one preferred transcription per exact LSI record. This yields **37,892 tokens, 8,079 distinct word types, 5,221 selected records and 226 source identifiers**. These are transcription/source counts, not independently adjudicated physical manuscript tokens or leaves.

The existing candidate key, gallows alternatives, optional prefix/suffix stripping, ASCII folding and dictionary-matching rules are unchanged. The ZFD semantic lexicon is not used in this dictionary comparison. The seven resources are Croatian, Slovenian, Czech, Slovak, Polish, Italian and Latin. The first six are unexpanded Hunspell entries; Latin is a stem resource.

The primary `prefix4` rule accepts a complete candidate of at least three characters if it exactly matches an entry, or a complete candidate of at least four characters if it is a prefix of an entry. It does not reduce every candidate to four characters.

For language l, the statistic is:

`lift_l = weighted real match rate_l / weighted character-shuffled match rate_l`

The same **64 shuffled EVA forms per type**, totaling **517,056 Monte Carlo draws**, are evaluated against every dictionary. These draws are simulation controls, not that many independent historical observations. Null seed: `2026120301`.

Two separate uncertainty descriptions are saved:

- **Primary:** 4,000 shared word-type bootstrap resamples, with each sampled type retaining its original token frequency; seed `2026120302`.
- **Sensitivity:** 4,000 shared source-identifier bootstrap resamples, preserving all words within each selected identifier; seed `2026120303`.

Both condition on the key, dictionaries and generated nulls. They answer different sampling questions. Independent review found that the 226 identifiers collapse to 102 numbered-leaf prefixes and 202 recto-verso prefixes, with foldout panels represented separately. The source-identifier intervals are much narrower but do not establish independent physical leaves or independent scribal hands, and must not be promoted into general confidence about the manuscript's language. Monte Carlo standard errors and split-half null estimates are saved separately, not silently incorporated into those intervals.

Czech is the principal predeclared contrast. All six Croatian contrasts are reported. Alongside ordinary 95% paired intervals, the record gives exploratory Bonferroni-percentile intervals at alpha=0.05/6 for each contrast. They are bootstrap approximations conditional on this design, not posterior probabilities or a fully calibrated identification procedure. The six-contrast adjustment applies within each tier, not across all tiers, uncertainty schemes or past analyses.

## 2. Executed results

| Resource | Real token match rate | Mean shuffled rate | Real/null lift | Conditional 95% word-type interval |
|---|---:|---:|---:|---|
| Croatian | 22.575% | 5.539% | 4.075881 | [3.351202, 4.914566] |
| Slovenian | 26.306% | 7.420% | 3.545458 | [2.899622, 4.284403] |
| Czech | 34.604% | 11.356% | 3.047199 | [2.555033, 3.615052] |
| Slovak | 31.711% | 9.495% | 3.339691 | [2.795572, 3.984412] |
| Polish | 38.615% | 11.440% | 3.375439 | [2.887235, 3.952801] |
| Italian | 24.897% | 6.332% | 3.932216 | [3.233710, 4.679746] |
| Latin | 21.099% | 4.950% | 4.262366 | [3.280424, 5.477568] |

Croatian has the largest point estimate among the five supplied modern Slavic wordlists. Latin has the largest point estimate across all seven resources. Neither ranking alone identifies the manuscript language.

### Paired contrasts

| Contrast | Lift difference | Conditional paired 95% interval | Exploratory six-contrast adjusted interval |
|---|---:|---|---|
| Croatian minus Slovenian | +0.530423 | [-0.194156, +1.298435] | [-0.443807, +1.551223] |
| Croatian minus Czech | +1.028682 | [+0.398457, +1.788328] | [+0.184653, +2.065276] |
| Croatian minus Slovak | +0.736190 | [+0.198504, +1.279263] | [+0.026234, +1.491035] |
| Croatian minus Polish | +0.700442 | [-0.005529, +1.383782] | [-0.204763, +1.643020] |
| Croatian minus Italian | +0.143665 | [-0.668804, +0.962728] | [-0.994506, +1.266972] |
| Croatian minus Latin | -0.186485 | [-1.419318, +0.873750] | [-1.919474, +1.163876] |

The Czech and Slovak contrasts remain positive under both displayed interval choices. The Slovak adjusted lower endpoint is small and should not be advertised as a robust historical exclusion. Slovenian, Polish, Italian and Latin are not separated from Croatian by the primary word-type adjusted intervals. Overlap of separate language intervals is not the test; the paired difference intervals above are the relevant comparison.

The [public reproducibility package](../language_comparison_2026_12_03/README.md) contains the complete exact-entry tier, source-identifier sensitivity, null Monte Carlo diagnostics, per-source totals and resampling arrays. The reproduction below regenerates the principal numerical comparisons. The exact-entry tier also favours Croatian over Czech and Slovak under the stated conditional resampling, but does not establish a Croatian advantage over all controls.

### Scope of the positive result

This is a positive Croatian-versus-modern-Czech diagnostic under the inherited Croatian-developed key. It is not a new blinded text sample or an equal-budget contest between independently fitted language models. It cannot exclude fifteenth-century Old Czech, Croatian Church Slavonic, Serbian or Bulgarian historical varieties, or locate a workshop in Ragusa.

The randomisation breaks EVA digraphs as well as order. Per-dictionary null normalisation helps describe the procedure's background match rate, but does not equalise historical vocabulary, affix representation, dictionary coverage or flexibility. More shuffles improve simulation precision without resolving those model limitations.

## 3. Which alternatives were actually covered?

| Alternative | Inspected current coverage | What remains |
|---|---|---|
| Modern Czech | Included in November seven-resource test and this separate run | Matched medieval Old Czech material and an image-grounded reading |
| Modern Slovak, Slovenian, Polish | Included in both runs | Historically appropriate comparative corpora; broader linguistic discrimination |
| Serbian | An older exploratory Monumenta Serbica comparison exists; no Serbian dictionary in the current seven-resource experiment | Equivalent validated historical-language comparison |
| Bulgarian | Legacy mentions of Old Bulgarian/Old Russian material; no current scored equivalent found in the inspected record | Comparable dated text and explicit scoring |
| Church Slavonic | Historical comparanda and older assertions exist; no equivalent current seven-resource test | Distinguish historical recensions rather than treat Church Slavonic as one uniform language |
| Old Czech | Concrete Glagolitic witnesses identified in published scholarship | Complete aligned diplomatic text, date/genre matching and frozen evaluation protocol |
| Ragusa versus other production locations | Documentary context and a historical analyst confidence table | A discriminating provenance model and manuscript-specific observations |

This is an inspection-bounded statement, not a claim that no additional unpublished experiment exists anywhere on uninspected private archives.

## 4. Historically discriminating Czech and Croatian controls

**Czech Glagolitic Bible tradition: Prague volume and Košice fragment.** The surviving second volume is Prague National Library XVII A 1 (1416). The Spiš Gospel fragment is a different surviving physical object, held by the Archive of the Centre of East-West Spirituality in Košice. Stankovska's 2015 study identifies that fragment as typical Old Czech second-redaction Matthew. Its comparison uses 17 Old Czech biblical manuscripts and seven lectionaries. The institutional summary confirms that the critical edition transliterates the Glagolitic text into Latin letters using the original manuscript. The full diplomatic edition was not acquired in this pass. [Study summary, pp. 117–118](https://www.ics.cas.cz/upload/__files/LFsum138_1a2_stankovska.pdf).

**Krtis and Spis versus Hlohovec and Svaty Anton/Bac.** Ivanic and Kralcak's original study distinguishes Old Czech texts from Croatian Church Slavonic texts even though all use angular Croatian Glagolitic. Krtis is placed around the turn of the fourteenth/fifteenth centuries; the Czech biblical tradition includes the 1416 volume. Hlohovec's proposed dating varies in the cited scholarship and should not be reduced to a falsely exact year. These are witnesses preserved in Slovak collections, not evidence of a Slovak language by virtue of modern location. [Slovo 66 (2016), pp. 165–184, especially pp. 174–175 and 184](https://hrcak.srce.hr/en/file/259644).

**Reims Gospel, Glagolitic section, Prague 1395.** The Czech research registry describes Veprek's study of Old Testament pericopes copied into this Prague lectionary from Croatian Glagolitic missal tradition, with the closest readings in fourteenth-century Vatican Missal no. 4. This is a concrete counterexample to inferring Croatian manuscript production from Croatian textual ancestry. [Research record](https://starfos.tacr.cz/en/vysledky-vyzkumu/RIV%2F68378017:_____%2F16:00483645).

The historical comparison set was checked separately against the cited studies. These historical controls were not silently inserted as modern dictionaries into the numerical experiment.

## 5. The historical Ragusan percentage

The original February confidence table says Ragusan-specific confidence rose from **75% to 82%** because of V27 apothecary terminology and vocabulary matches. It is labelled an updated confidence level, not accompanied by a likelihood or posterior calculation. Its current document begins with a corrigendum stating that the exploratory corpus sizes, register mappings and language/provenance conclusions are not independently validated current measurements.

The current evidence audit identifies real historical support for a medical setting: dated recruitment of medical professionals, named apothecaries and pharmaceutical exchange. It also withdraws earlier rare-commodity and provenance-lock claims after inspecting OCR contexts. These surviving records make Ragusa a legitimate historical candidate. They do not presently provide a statistically established geographical ranking.

There is no need to find a decisive Czech attribution before admitting uncertainty between locations. That uncertainty can coexist with a real Croatian advantage on a particular comparison statistic.

## 6. Reproduction and review

The original separate run's package was checked against its eight-entry SHA-256 manifest. A separate computational reviewer reported 1,472 passing checks, zero failures, and maximum numerical discrepancy 7.105427357601002e-15. The reviewer checked source/dictionary identity, 129 real types, 12 candidate strings by brute-force dictionary scan, 1,536 null draws on 24 types, and 12 bootstrap draws per scheme. This is independent computational review, not external scholarly acceptance. During consolidation, the retained numeric arrays independently reproduced all 14 language/tier point estimates and all stored ordinary and adjusted interval families; the 226 source count rows sum exactly to the 37,892-token weights. No new historical-language test is represented as completed by the scheduled scientific-validation stage. The [original protocol, driver, complete numerical arrays and independent verification receipt](../language_comparison_2026_12_03/README.md) are now published together with their checksums. Private access diagnostics remain outside the public scientific package. The compact reproduction below is retained as an additional way to regenerate the diagnostic from the pinned public inputs.

Original driver SHA-256: `03edf9de240eab01093407aef98c0691dba1cbecc1a17ec4e892d47ebdedf9fd`; original protocol SHA-256: `ccc90c8425fa254f3b825b1f0ff9f795622e9a42921fa1ffb6e9b0cadf4389c8`; original numerical evidence SHA-256: `cb751fc2dd9c4409148062f449ba064a1ba8eb0ca2ea9fba2c5e5b72dc2c858a`. The following compact reproduction is derived from the original driver, not byte-identical to it. Run it with Python 3.12 and NumPy 2.3.5 in a separate clean checkout pinned to the source commit; it does not change the canonical decoder or source data. The source adapter, candidate generator and dictionary matcher are reused exactly. The original source-specific and type-specific bootstrap samples are regenerated from the recorded seeds.

```python
import sys, json, random, subprocess, importlib.util
from pathlib import Path
from functools import lru_cache
import numpy as np

root = Path(sys.argv[1]).resolve()
assert subprocess.check_output(["git","rev-parse","HEAD"],cwd=root,text=True).strip() == "44730e61a7649a237a8d38b7108869508d899eed"
p = root / "validation/evidence_audit/audit_language_specificity.py"
spec = importlib.util.spec_from_file_location("original_audit",p)
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
old = json.loads((p.parent/"LANGUAGE_AUDIT_2026-11-29.json").read_text())
names = list(a.DICTIONARIES)
ds = [a.AuditedDictionary(n,a.legacy.DICT_DIR/a.DICTIONARIES[n]) for n in names]
for n,d in zip(names,ds):
    assert d.metadata["sha256"] == old["dictionary_manifest"][n]["sha256"]
counts,source = a.load_sources("preferred_lsi")
prev = old["sources"]["preferred_lsi"]
assert source["source_manifest"] == prev["source_manifest"]
assert source["input_sha256"] == prev["input_sha256"]
ts = sorted(counts)
w = np.array([counts[t] for t in ts],dtype=np.int64)
assert (len(ts),int(w.sum())) == (8079,37892)
ids = sorted(source["source_manifest"])
index = {t:i for i,t in enumerate(ts)}
sc = np.zeros((len(ids),len(ts)),dtype=np.int32)
for i,sid in enumerate(ids):
    txt,_ = a.load_folio_source(sid,selection="lsi")
    for t,n in a.cleaned_counts(txt).items():
        sc[i,index[t]]=n
assert np.array_equal(sc.sum(axis=0),w)
@lru_cache(maxsize=500000)
def cm(c):
    return np.array([d.match(c) for d in ds],dtype=bool)
def hit(t):
    result=np.zeros((len(names),2),dtype=bool)
    for c in a.legacy.candidates(t):
        result |= cm(c)
    return result
real=np.zeros((len(ts),len(names),2),dtype=np.uint8)
nh=np.zeros_like(real)
rng=random.Random(2026120301)
for i,t in enumerate(ts):
    real[i]=hit(t)
    for _ in range(64):
        letters=list(t)
        rng.shuffle(letters)
        nh[i]+=hit("".join(letters))
null=nh.astype(float)/64
wr=real*w[:,None,None]
wn=null*w[:,None,None]
rt,nt=wr.sum(axis=0),wn.sum(axis=0)
for i,n in enumerate(names):
    for k,tier in enumerate(("exact","prefix4")):
        assert rt[i,k]==prev["languages"][n][tier]["matched_token_occurrences"]
def boot(num,den,seed):
    rng=np.random.default_rng(seed)
    out=[]
    for _ in range(40):
        ix=rng.integers(0,len(num),size=(100,len(num)))
        d=den[ix].sum(axis=1)
        assert np.all(d>0)
        out.append(num[ix].sum(axis=1)/d)
    return np.concatenate(out)
tb=boot(wr,wn,2026120302)
sr=(sc.astype(float)@real.reshape(len(ts),-1)).reshape(len(ids),len(names),2)
sn=(sc.astype(float)@null.reshape(len(ts),-1)).reshape(len(ids),len(names),2)
sb=boot(sr,sn,2026120303)
def ci(x,alpha=.05):
    return np.quantile(x,[alpha/2,1-alpha/2],method="linear").tolist()
for i,n in enumerate(names):
    for k,tier in enumerate(("exact","prefix4")):
        print(n,tier,"real",rt[i,k]/w.sum(),"null",nt[i,k]/w.sum(),
              "lift",rt[i,k]/nt[i,k],"type",ci(tb[:,i,k]),"source",ci(sb[:,i,k]))
        if i:
            for label,b in (("type",tb),("source",sb)):
                diff=b[:,0,k]-b[:,i,k]
                print("paired",label,ci(diff),"adjusted",ci(diff,.05/6))
```

The 64 shuffles are per type, not per token or independent historical sample. Bootstrap intervals condition on these null draws. Neither the source-identifier sensitivity nor the adjusted primary intervals address uncertainty from manuscript transcription, model selection, non-comparable dictionary resources or historical language change. Retain both the earlier weaker three-draw result and the new narrower Czech/Slovak result.

## 7. Outstanding dependencies

Period-matched historical Czech, Croatian and Church Slavonic recensions; Serbian and Bulgarian historical controls; adjudicated image-native grapheme readings; a fixed grammatical and semantic evaluation on genuinely unseen material; separately controlled geographical and institutional evidence. No geographic probability is assigned. Mellon MS 9 and related Bohemian comparanda now have a [separate scoped validation](../ragusan_context/BOHEMIAN_COMPARANDA_VALIDATION_2026-12-03.md), including unresolved catalogue conflicts. That validation adds historical controls, not a new language or provenance admission.

