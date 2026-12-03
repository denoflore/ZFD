# Palaeographic receiver controls: written signs, expansions and contributor roles

3 December 2026. Base revision: `0046eba7d9c2e45346b9a1b4b8f08df4f50e3d35`. Consolidation of ZFD-DISC-20261203-13 and ZFD-VAL-20261203-13 (completed 12:00:18 and 12:12:57 Eastern, respectively). This is a scoped evidence note, not a model release, decipherment, or provenance claim.

## 1. Expansion is not a diplomatic witness

Achim Rabus, [Handwritten Text Recognition for Croatian Glagolitic](https://doi.org/10.31745/s.72.5), *Slovo* 72 (2022), pp. 181–192, [publisher text](https://hrcak.srce.hr/en/file/391285#page=6), p. 186, fig. 2 and discussion: First Beram Breviary, f. 9r, line 1-21. The author reports a machine expansion/annotation error. The two short strings below are the published example, not an independently produced diplomatic reading of the image.

| Representation | Editorial reference | Machine output |
|---|---|---|
| Editorial | prem(i)l(o)st(i)vomu | prem(i)l(o)stivomu |
| Expanded | premilostivomu | premilostivomu |
| Outside expansion parentheses | premlstvomu | premlstivomu |

| Receiver | Reference characters | Levenshtein distance | CER |
|---|---:|---:|---:|
| Expanded | 14 | 0 | 0% |
| Editorial | 20 | 2 | 10% |
| Outside parentheses | 11 | 1 | 9.09% |

For this selected example the omission-mask precision is 2/2 and recall 2/3. Outside-parentheses strings are derived transliterations, not physical glyph counts. Ligatures, superscripts and abbreviation marks need their own image-linked annotations.

Independent validation enumerated 364 distinct strings obtained by deleting exactly three of the 14 expanded positions, and 220 when the endpoints are kept. Consolidation independently reproduced both counts and the edit distances. These are combinatorial candidates, not attested or equally plausible abbreviations. This is a counterexample to using expanded-string equality as evidence of written-sign equality. Retain the source pixels, omission mask, segmentation alternatives and editorial expansion independently.

## 2. Published recognition metrics depend on the receiver

Romein, Rabus, Leifert and Ströbel, [Assessing advanced handwritten text recognition engines for digitizing historical documents](https://doi.org/10.1007/s42803-025-00100-0), *International Journal of Digital Humanities* 7 (2025), 115–134, [open full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12202554/), Tables 9 and 10. Values below are published CER percentages, not ZFD measurements or results of new training.

| Glagolitic configuration | Base | Alnum | No spaces | Combined normalization |
|---|---:|---:|---:|---:|
| IDA + LM | 4.54 | 2.92 | 4.39 | 2.39 |
| TrOCR-f | 4.67 | 3.64 | 3.80 | 2.43 |
| IDA | 4.83 | 3.16 | 4.71 | 2.62 |
| HTR+ + LM | 5.65 | 3.92 | 5.52 | 3.41 |
| PyLaia + LM | 6.05 | 4.42 | 6.08 | 4.10 |
| PyLaia | 6.32 | 4.77 | 6.19 | 4.36 |

Combined normalization reduces reported CER relative to base by 31.01–47.97% across these configurations; no retraining is implied. IDA + LM leads base, alnum and combined, whereas TrOCR-f leads no-space evaluation. As an adverse control, Table 10 German shorthand PyLaia + LM increases from 11.18% to 11.66% (4.29% relative increase). The aggregate Tables 4 and 6 give Glagolitic IDA without LM 3.14 and 2.61 respectively, versus Table 9's 3.16 and 2.62. Use the script-specific numbers and retain the discrepancy. The article's Data availability section limits distributed data to Republic(7) owing to copyright; availability of recognition software does not confer access or rights to all training samples.

## 3. Historical controls and metadata conflicts

Peter Ivanič and Ľubomír Kralčák, [Hlaholské pamiatky v slovenských archívoch](https://hrcak.srce.hr/en/file/259644), *Slovo* 66 (2016), 165–184, especially pp. 165, 176–178, distinguish two linguistic groups in a shared angular Glagolitic tradition:

| Witness | Specialist linguistic classification |
|---|---|
| Hlohovec leaves | Croatian Church Slavonic |
| Svätoantonský fragment | Croatian Church Slavonic |
| Krtíš fragment | Old Czech |
| Spišská Nová Ves fragment | Old Czech |

Krtíš (Slovak National Library J 4118) is associated with the Old Czech Comestor translation and shows Church Slavonic influence. The [LOC item 2021668022](https://www.loc.gov/item/2021668022/) instead lists Church Slavic as the content language and records an attributed Prague Emmaus origin around 1400. Preserve both sourced assertions rather than silently relabelling. [LOC item 2021668021](https://www.loc.gov/item/2021668021/) is an acquisition target for the Hlohovec leaves. These four witnesses establish a comparison class, not a balanced classifier training set.

The same 2016 study, p. 178, discusses shared ligature conventions and less frequent abbreviation in the sampled Czech fragments, with vocabulary as a possible confound. Genre, scribal lineage and manuscript family must therefore be controlled before attributing differences to language.

The Slovenian National and University Library supplies useful contributor-role controls:

- [Ms 161, First Beram Breviary](https://www.dlib.si/details/URN:NBN:SI:IMG-RYDYCFUG), URN:NBN:SI:IMG-RYDYCFUG: catalogue citing Golob (2010), p. 195, attributes calligraphic initials to three hands, records 426 decorated initials and five saint drawings attributed stylistically to a contributor from the Czech lands. These are reported specialist attributions, not independently established scribal identities. Catalogue date 1400–1500 conflicts with the [Old Church Slavonic Institute's late-fourteenth-century dating](https://stin.hr/sadrzaj/prvi-beramski-brevijar/) and its 2022 facsimile/transliteration edition; retain both.
- [Ms 162, Glagolitic Missal](https://www.dlib.si/details/URN:NBN:SI:IMG-LHTTHYHC), URN:NBN:SI:IMG-LHTTHYHC: catalogue date 1390–1410, citing Golob (2010), p. 199, reports decorative contributions by Bartol of Krbava, a calendar artist and an Italian painter involved in the Crucifixion at f. 145r. The painter's association does not identify the text scribe, writing locality or manuscript language.

These catalogue comparisons support separate text, decorative hand, illustration, language and production metadata. They do not establish any connection to MS 408 or a specific regional origin. No original manuscript assets are promoted to training gold by this note.

## 4. Reproducible fixture

Python 3, standard library only. Source strings from the short Rabus example above; numeric rows from Romein et al., Table 9.

```python
from itertools import combinations
from math import comb
import re

a, b = "prem(i)l(o)st(i)vomu", "prem(i)l(o)stivomu"
def expanded(s):
    return s.replace("(", "").replace(")", "")
def written(s):
    return re.sub(r"\([^()]*\)", "", s)
def distance(x, y):
    r = list(range(len(y)+1))
    for i, c in enumerate(x, 1):
        n = [i]
        for j, d in enumerate(y, 1):
            n.append(min(n[-1]+1, r[j]+1, r[j-1]+(c != d)))
        r = n
    return r[-1]

assert [(len(f(a)), distance(f(a), f(b)))
        for f in (lambda s:s, expanded, written)] == [(20,2),(14,0),(11,1)]
w = expanded(a)
def forms(positions):
    return {"".join(c for i,c in enumerate(w) if i not in omitted)
            for omitted in combinations(positions, 3)}
assert len(forms(range(14))) == comb(14,3) == 364
assert len(forms(range(1,13))) == comb(12,3) == 220
assert written(a) in forms(range(1,13))

rows = {
    "IDA_LM": (4.54,2.92,4.39,2.39),
    "TrOCR": (4.67,3.64,3.80,2.43),
    "IDA": (4.83,3.16,4.71,2.62),
    "HTR_LM": (5.65,3.92,5.52,3.41),
    "PyLaia_LM": (6.05,4.42,6.08,4.10),
    "PyLaia": (6.32,4.77,6.19,4.36),
}
assert [min(rows, key=lambda k: rows[k][i]) for i in range(4)] == [
    "IDA_LM","IDA_LM","TrOCR","IDA_LM"]
gains = [100*(r[0]-r[3])/r[0] for r in rows.values()]
assert (round(min(gains),2),round(max(gains),2)) == (31.01,47.97)
assert round(100*(11.66-11.18)/11.18,2) == 4.29
```

## 5. Admission gates and next experiments

The [image-native architecture](../../docs/IMAGE_NATIVE_OCR.md), [comparative gold protocol](../../docs/COMPARATIVE_GOLD_PROTOCOL.md), [registered models](../../data/image_native/model_register.json), [claim ledger](../../data/image_native/claim_ledger.json), [evidence audit](../evidence_audit/REPORT.md) and [candidate character map](../../mapping/FINAL_CHARACTER_MAP_v1.md) remain authoritative at the pinned base. The existing Rabus CRNN-CTC registration is comparative-only, outputs transliteration/expansion, and is not approved for diplomatic labelling. Do not conflate that registered checkpoint with the 2022 Transkribus experiment.

- PAL-01: verified published example; independent image and edition adjudication outstanding.
- PAL-02: supported historical comparison and conflicting metadata; register rights, exact image hashes, folios, adjudicated hands and text.
- PAL-03: supported separate glyph, diplomatic, abbreviation and expansion metrics; report denominator, rejection and coverage per receiver.
- PAL-04/05/06: geometric representation performance, entire-script held-out learning and continual-learning tests remain outside the scope of these completed upstream reports. Use independent source/hand splits, matched baselines, open-set negative controls and regression after additions.
- PAL-07: separate scribal and decorative contributor roles. Compare Croatian, Czech, Italian and Adriatic alternatives without geographic labels leaking into visual features.

This note uses the substantive completed discovery/validation excerpts and independently re-opened sources; both upstream custody tails were truncated and not fully recoverable. Original PDF screenshot retrieval for the two Slovo papers failed during consolidation; text and catalogue checks are not independent manuscript pixel adjudication. No decoder rule, dataset, model, claim status, or original artifact changed. No new Voynich reading is claimed. Independent downstream audit remains pending.
