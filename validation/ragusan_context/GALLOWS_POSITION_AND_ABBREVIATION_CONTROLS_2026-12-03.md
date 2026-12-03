# Gallows position, alphabetic suspension and adverse material controls

3 December 2026. Base revision: `37c134cb6dfdd40257f6f4d6a87cdfa183698e64`. Scoped consolidation of ZFD-DISC-20261203-14 and ZFD-VAL-20261203-14 (completed 12:59:34 and 13:17:30 Eastern respectively). This note extends [palaeographic receiver controls](PALAEOGRAPHIC_RECEIVER_CONTROLS_2026-12-03.md) with independently checked published evidence. No new decipherment, physical assay, image-native transcription or provenance determination is asserted.

## 1. Two positional effects that the candidate mapping must explain

Tavi Stafford, [Seven Habits of Highly Eccentric Paragraphs](https://ceur-ws.org/Vol-3313/paper13.pdf), Voynich Manuscript Conference 2022, Figures 1–6 (PDF pp. 2–4), reports selected uninterrupted paragraphs from the Zandbergen–Landini transcription, attributed to scribes 1–3. Scribes 4–5 and bench gallows are excluded. The figures were inspected directly during consolidation. The apparent paragraph boundaries are themselves an assumption.

Figures 1–2 give the following counts and rounded mid-line word-initial percentages:

| Scribe | Paragraphs | Initial p or t | Mid-line p or t | Enrichment |
|---|---:|---:|---:|---:|
| 1 | 106 | 65 | 4.3% | 14.26 |
| 2 | 115 | 89 | 3.8% | 20.37 |
| 3 | 265 | 201 | 4.5% | 16.86 |

Across the sample 355/486 (73.05%) paragraph initials are p or t, and 419/486 (86.21%) are one of the four gallows. Weighting the mid-line percentages by paragraph sample sizes gives 4.2907% and a descriptive ratio of about 17.0. This is a standardized reference, not the pooled mid-line rate: the actual mid-line denominators were not recovered.

Figure 4 uses mutually exclusive position bins, with paragraph and page starts excluded from the top-row bin. Derived conditional top-row shares among the two remaining bins (using the printed rounded percentages):

| EVA | Total observations | Page start % | Paragraph start % | Top row % | Elsewhere % | Top / (top + elsewhere) |
|---|---:|---:|---:|---:|---:|---:|
| p | 1089 | 4.9 | 19.4 | 58.4 | 17.3 | 77.15% |
| f | 275 | 2.9 | 7.6 | 68.4 | 21.1 | 76.42% |
| k | 7125 | 0.3 | 1.1 | 15.7 | 82.8 | 15.94% |
| t | 4052 | 0.5 | 2.9 | 20.3 | 76.3 | 21.01% |

The grouping p/t at paragraph start differs from p/f versus k/t away from starts. In Figure 5, all three scribes show the same direction: p/f top-row shares exceed k/t shares. This checks a simple between-hand aggregation explanation, not all layout, vocabulary, section or folio-level confounds.

The four p percentages under ordinary one-decimal rounding are inconsistent with the stated total: implied counts 53, 211, 636, 188 sum to 1088. Do not silently repair the source. With a tolerance of 0.1 percentage point, the feasible integer tables yield a pooled odds ratio for top row versus elsewhere (p/f relative to k/t) of **15.33805564–15.63246012**. This is rounding sensitivity, not a confidence interval or a significance test. Independent reconstruction agrees with validation.

### Executable arithmetic

Python 3, standard library. The printed percentages are encoded in tenths of a percentage point. The tolerance is expressed in the same units. No source transcription is reconstructed from these aggregated tables.

```python
from itertools import product
from fractions import Fraction

initials = [(106,37,28,13,9,43),(115,62,27,7,2,38),
            (265,138,63,21,12,45)]
assert sum(r[0] for r in initials) == 486
assert sum(r[1]+r[2] for r in initials) == 355
assert sum(sum(r[1:5]) for r in initials) == 419
weighted_mid = sum(r[0]*r[5] for r in initials)/486/10
assert round(weighted_mid,4) == 4.2907

rows = [(1089,49,194,584,173),(275,29,76,684,211),
        (7125,3,11,157,828),(4052,5,29,203,763)]
def tables(row, tol):
    n, *p = row
    choices = [[i for i in range(n+1)
                if abs(1000*i-v*n) <= tol*n] for v in p]
    return [v for v in product(*choices) if sum(v)==n]

assert not tables(rows[0], Fraction(1,2))
assert [round(1089*v/1000) for v in rows[0][1:]] == [53,211,636,188]
P,F,K,T = [tables(r,1) for r in rows]
assert [len(s) for s in (P,F,K,T)] == [7,1,1316,344]
def odds(a,b):
    return (a[2]+b[2])/(a[3]+b[3])
pf = [odds(p,f) for p,f in product(P,F)]
kt = [odds(k,t) for k,t in product(K,T)]
lo,hi = min(pf)/max(kt), max(pf)/min(kt)
assert round(lo,8)==15.33805564
assert round(hi,8)==15.63246012
```

The [working character map](../../mapping/FINAL_CHARACTER_MAP_v1.md) proposes k→st/sk, t→tr/tv, f→pr/fr and p→pl/sp. These remain hypotheses. A model limited to paragraph-initial decoration cannot explain the residual top-row association if it assumes unchanged distributions elsewhere. A broader layout model, lexical/topic effects, structural functions or a combination could still explain it. Test frozen phonetic, layout-only and combined models on unseen folios and hands, controlling text genre and paragraph geometry. Compare predictive distributions and independently adjudicated written readings; do not optimize the mapping on the test set.

## 2. Historical mechanism and independent controls

Catherine Mary MacRobert, [Alphabetic Suspension in Glagolitic and Cyrillic Manuscripts](https://hrcak.srce.hr/en/file/35190), *Slovo* 56–57 (2006–07; printed 2008), pp. 319–332, especially pp. 319–322, describes abbreviation using meaningful Slavic letter names. Examples in editorial notation include e′ (estĭ), d′ (dobro) and s′ (slovo). The practice can include endings and consecutive abbreviated words. The Oxford Missal Canon. liturg. 373 provides folio-level examples: p. 320 n. 11 identifies e′ s′ at ff. 14r col. 1, 33v col. 1, 44r col. 2 and 47r col. 1. These are specialist readings, not new image adjudications.

The 1359 Lobkowicz Breviary is a negative comparator for the examined usage. Hand F of the New York Missal lacks the practice reported for other hands (p. 321). The proposed 1310 date of Oxford Canon. lit. 172 is disputed (p. 322), and early Cyrillic occurrences make the mechanism nonexclusive. Distinctive titla are significant: the repository's [physical gallows study](../../transcription/hand_sheet/01_GALLOWS_STUDY.md) reports none visible in 40 examined cases, with limited resolution. An unmarked Voynich application is unproved.

Ivan Ferenčak, [New Insights on the Illumination Oeuvre of the Scriptorium of Bartol of Krbava](https://doi.org/10.15291/ars.2924), *Ars Adriatica* 9 (2019), 61–74, [original p. 62](https://hrcak.srce.hr/file/336300#page=2), reports Berlin SBB Ms. Ham. 444, dated 1402 in the colophon at f. 119r and naming Bartol. The Zadar/southern Krbava production attribution is specialist inference based on patron and historical context, not an explicit colophon locality. Its angular Glagolitic and Croatian Church Slavonic make it a near-contemporary, non-Ragusan comparison. The Roč, Ljubljana and Hum witnesses have differing dating/attribution certainty and must not be treated as independent identical-provenance samples.

Ferenčak's 2015 thesis, *Iluminacije glagoljskih rukopisa prve četvrtine XV. stoljeća*, Figure 171, printed p. 150, is an acquisition lead reported by discovery. The [thesis plate](https://darhiv.ffzg.unizg.hr/id/eprint/6398/1/I.%20Ferencak%2C%20Iluminacije%20glagoljskih%20rukopisa%20prve%20cetvrtine%20XV.%20stoljeca%20_DIPL.pdf#page=158) could not be retrieved here; no measured ligature similarity or new pr/tr reading is admitted.

## 3. Material adverse control

The [existing material-context review](../../docs/RAGUSAN_MATERIAL_AND_BOTANICAL_CONTEXT.md) already records Novak and MS 408 as iron-gall comparators and notes the limits of trace elements. New adverse evidence: Agostino et al., [On the Hierarchical Use of Colourants in a 15th Century Book of Hours](https://www.mdpi.com/2571-9408/4/3/100), *Heritage* 4 (2021), section 3.10, Figure 10, reports Fe/Cu-rich iron-gall ink in a Book of Hours made in Burgundy around 1446–49, now in Turin. A Cu/Zn-richer ink at f. 9r (compared with f. 42r) supports the authors' later-insertion hypothesis. The date of the inserted leaf is not established by the elemental match.

For comparison, Frühmann et al., [Three Complementary Non-invasive Methods Applied to Mediaeval Manuscripts](https://www.csmc.uni-hamburg.de/publications/mc/files/articles/mc11-fruehmann-et-al.pdf), *Manuscript Cultures* 11 (2018), p. 100 Fig. 2, Novak Missal Cod. Vind. slav. 8, f. 74v, P12: K/Fe/Cu/Zn peaks measured using XRF; Raman supports iron-gall identification. McCrone Associates [MA47613](https://library.yale.edu/sites/default/files/2026-06/voynich_analysis.pdf), 1 April 2009, p. 3, reports iron-gall writing/drawing inks and trace metals, with unknown contaminant or possible brass inkwell sources. Both original rendered pages were checked. The analyses have different sampling and matrix effects; available data do not support common quantitative Cu/Fe or Zn/Fe fingerprints. The Burgundy comparator refutes elemental-presence exclusivity, not a specific production hypothesis. A discriminating assay needs calibrated concentrations, blank support, ink-layer controls and reference distributions across regions and production periods.

## 4. Scope and dependencies

- PAL-08/09: acquire the original comparative plate and underlying folios, register image rights and hashes, annotate ligature geometry blind to ZFD readings; include unrelated look-alikes.
- PAL-10: measure historically attested suspension and marking practices across hands, genres, Croatian, Cyrillic and Czech controls; retain manuscript-dating uncertainty.
- PAL-11/12: evaluate fixed models and independently adjudicated images; compare held-out bifolia, calibration, coverage and diplomatic versus expanded readings. Preserve the adverse 40-gallows observation.
- Material: acquire original calibrated spectra and cross-method comparability; no regional chemical classifier is admitted.

This is a scoped synthesis of the accessible portions of the two completed upstream reports. Their full custody tails remain unavailable after source-conversation retrieval; only the independently rechecked items above are published, not an assertion that the complete reports were recovered or consumed. Prior publication-backlog obligations remain open. No core rule, claim status, dataset, model or compiler has been changed. Independent downstream audit remains pending.
