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


## 5. Addendum: A70 and A71 response, and direct parchment measurements

3 December 2026. Base revision `2a7f29e84a76969e0ef2d6bf25460512f9b9c74a`. Scoped evidence from ZFD-VAL-20261203-1410ET, completed 14:18:12 Eastern, following ZFD-DISC-20261203-1400ET-MAT (completed 14:09:51 Eastern). The validation package, including executable methods, was read in full; the latest discovery package is still partially accessible. The original published sources for the items below were independently inspected. This addendum supersedes the earlier custody statement for the two older reports: their readable continuations have now been recovered. No claim of raw original byte-identical export, independent downstream audit acceptance, or complete consumption of the newer discovery is made.

### A70: distinguish paragraph initial letters from all gallows in the opening word

Stafford (2022), [original PDF pp. 2, 4–5, Figures 1, 4, 7–9 and section 3.3](https://ceur-ws.org/Vol-3313/paper13.pdf), distinguishes first-character counts from within-word position in opening words. Rendered figures checked directly. The Figure 4 start bins must not be interpreted as counts of initial letters alone.

| EVA | Fig. 1 initials | Fig. 7/8 opening-word total | Initial | Middle | Final (by subtraction) | Initial residual vs Fig. 1 | Compatible Fig. 4 tables |
|---|---:|---:|---:|---:|---:|---:|---:|
| p | 237 | 264 | 254 | 10 | 0 | +17 | 1/7 |
| f | 23 | 29 | 23 | 5 | 1 | 0 | 1/1 |
| k | 41 | 104 | 42 | 62 | 0 | +1 | 10/1316 |
| t | 118 | 139 | 120 | 18 | 1 | +2 | 7/344 |

With the same ±0.1 percentage-point tolerance, each glyph has at least one feasible Figure 4 table whose sum of page-start and paragraph-start counts matches its opening-word total and whose top-row bin matches the corresponding Figure 7/8 total. This is a compatibility check, not recovery of the original sample. For k, 62 of 104 observations in opening words are medial. Figure 9's scribe-specific totals still differ from pooled Figures 7–8: p 249/239 (all/initial), k 98/41, t 138/119. Residuals remain, especially for p. The individual observation IDs, exact transcription version, folio selection and bin/exclusion definitions are required to reconcile all tables. Do not combine their marginal statistics as if they were a single matched sample. The separately computed positional effects in section 1 remain descriptive.

Comparing opening words with later top-row words, using initial versus all noninitial positions (including word-final observations retained in the denominators), yields descriptive odds ratios p 189.992, f 18.688, k 6.201, t 59.560. These quantify a published positional observation, not a new corpus survey or causal mechanism. A held-out test must retain page, paragraph, line, word and within-word coordinates, and use independently adjudicated readings and layout-only controls. No unseen-folio validation was performed.

### A71: a historical ambiguity control, not a new decoder rule

MacRobert, [Slovo 56–57, pp. 319–320](https://hrcak.srce.hr/en/file/35190), documents multiple spellings of kako (k′, kk, kko, full form) in the 1463 Fraščićev Psalter. The editorial form d′ can denote dobro or, in a rare non-alphabetic suspension, dan′ (Ps. 109:5). Both pages visually checked. The distinction between contraction and suspension, marking and hand identity matters. The historical relation may be many-to-many; the examples do not establish such a rule for MS 408.

The validation's synthetic four-token control (two of each d′ reading) permits both answers at every token. It obtains perfect candidate-set coverage but 50% constant top-1 accuracy, mean candidate set size 2 and one false alternative per token. This illustrates an evaluation failure mode, not measured historical recognition accuracy. Freeze the candidate rules and adjudication labels before testing; measure exact top-1 accuracy, coverage, false alternatives, set size, abstention and calibrated probabilities. Compare literal and frequency baselines, context shuffling within hand/genre, and mark masking. Hold out entire witnesses/hands and Voynich bifolia. Keep the original 40-gallows mark-absence observation as a resolution-limited adverse control.

### Direct carbon-isotope measurements: the preparation effect exceeds the cleaned-leaf range

Hodgins, [University of Arizona dating report, 17 February 2009, PDF pp. 1 and 9, Table 2](https://www.voynich.nu/papers/Carbon_GH_2009.pdf), reports independent stable-carbon measurements on CO2 aliquots using dual-inlet mass spectrometry, relative to PeeDee Belemnite. The table reports ±0.1‰ precision. The methods and table were visually checked. The measurements are of treated parchment carbon, not a separately isolated, quality-screened gelatin/collagen preparation.

| Leaf | Lab ID | δ13C (‰) | Fraction modern (fractionation corrected) | Radiocarbon age BP |
|---|---|---:|---:|---:|
| 8 | AA84050 | -22.6 | 0.9409 ± 0.0044 | 490 ± 37 |
| 26 | AA84049 | -23.3 | 0.9380 ± 0.0041 | 514 ± 35 |
| 47 | AA84048 | -23.0 | 0.9389 ± 0.0041 | 506 ± 35 |
| 68 | AA84047 | -22.4 | 0.9338 ± 0.0041 | 550 ± 35 |
| 68, no solvent extraction | AA84047 | -21.4 | 0.9410 ± 0.0041 | 488 ± 35 |

Four solvent-treated samples: mean -22.825‰, sample SD 0.4031‰, range 0.9‰. Leaf 68 portions differ by +1.0‰ without solvent extraction, compared with the cleaned portion. This is a comparison of different portions, not a repeated measurement of the same aliquot. The nominal fraction-modern difference is 1.242 combined SD, or 1.253 for the BP difference, assuming independent uncertainties. These two quantities describe the same radiocarbon observation, not independent confirmations. The stable-carbon shift cautions against geographical interpretation without matching preparation and tissues; it does not identify a contaminant, assign animal origin or alter the dating calibration.

The validation compared this preparation with Doherty et al. ([2021, DOI 10.1080/20548923.2020.1868132](https://doi.org/10.1080/20548923.2020.1868132)), and proposed conditional two-endmember mixing sensitivity. The full external comparison article could not be retrieved in this consolidation pass, so its specific quantitative comparisons are deferred here. The directly checked Arizona data already establish the preparation sensitivity. No new assay, geographical likelihood, species assignment, narrower date interval, or calibrated contamination estimate is admitted. Obtain matched time-, species-, tissue- and preparation-specific controls, raw reference data, and validated carbon mass balance before regional classification. Separate animal origin from writing location.

### Reproducible checks for this addendum

Python 3, standard library; inputs transcribed from the original figures and table above. Consolidation independently reran the validation code, reproducing all outputs, including the following reduced checks.

```python
from itertools import product
from statistics import mean, stdev
from math import sqrt

rows = {'p': (1089,[49,194,584,173]),
        'f': (275,[29,76,684,211]),
        'k': (7125,[3,11,157,828]),
        't': (4052,[5,29,203,763])}
# (opening-word total, initial), (later top-row total, initial)
fig78 = {'p': ((264,254),(636,75)),
         'f': ((29,23),(188,32)),
         'k': ((104,42),(1117,110)),
         't': ((139,120),(824,79))}
fig1 = {'p':237,'f':23,'k':41,'t':118}
fig9 = {'p':((42,37),(63,62),(144,140)),
        'k':((20,13),(21,7),(57,21)),
        't':((33,29),(32,27),(73,63))}
for g,(n,pct) in rows.items():
    ranges = [[i for i in range(n+1) if abs(1000*i-v*n)<=n]
              for v in pct]
    tables = [z for z in product(*ranges) if sum(z)==n]
    (a,i),(b,j) = fig78[g]
    match = [z for z in tables if z[0]+z[1]==a and z[2]==b]
    print(g,len(match),len(tables),i-fig1[g],
          round((i/(a-i))/(j/(b-j)),3))
    if g in fig9:
        print('Fig9',tuple(map(sum,zip(*fig9[g]))))
x = [-22.6,-23.3,-23.0,-22.4]
print(mean(x),stdev(x),max(x)-min(x),-21.4-(-22.4))
print((.9410-.9338)/sqrt(2*.0041**2),62/sqrt(2*35**2))
truth = ['dobro','dan','dobro','dan']
candidates = {'dobro','dan'}
print(sum(t in candidates for t in truth)/len(truth),
      sum(t=='dobro' for t in truth)/len(truth),
      len(candidates),
      sum(len(candidates-{t}) for t in truth)/len(truth))
```

A70 and A71 responses are ready for independent audit; neither issue is declared closed. A60/A61/A67, PAL-08 through PAL-12, the three older publication packages, full newer discovery source recovery, and material reference acquisition remain open. A72's previously qualified historical/material findings are retained. No mapping, dataset, core claim, code or permission has been changed.


## 6. Addendum: exact subset counterexample and signed tissue-isotope control

3 December 2026. Base revision `772a1779d5d010d97b4a32f305bc30e3e80fbae6`. Scoped response to A70 and R1-02 from ZFD-VAL-20261203-1510ET (completed 15:13:50 Eastern) and the preceding independent audit. The full validation report was read and its executable arithmetic independently replayed. Newest discovery reports remain partial; their chemical and recognition-prototype claims are not admitted here.

### A70: the residual is not explained by simple omission

Stafford (2022), [original PDF p. 5, Figures 7–9](https://ceur-ws.org/Vol-3313/paper13.pdf), was inspected as a rendered page. Figure 9 stratifies the pooled figures by scribe, excluding f. In paragraph-opening words the exact printed t counts are:

| Population | Total | Initial | Medial | Final (inferred) |
|---|---:|---:|---:|---:|
| Figure 8 | 139 | 120 | 18 | 1 |
| Figure 9 Scribe 1 | 33 | 29 | 4 | 0 |
| Figure 9 Scribe 2 | 32 | 27 | 5 | 0 |
| Figure 9 Scribe 3 | 73 | 63 | 10 | 0 |
| Figure 9 sum | 138 | 119 | 19 | 0 |
| Pooled minus stratified | 1 | 1 | -1 | 1 |

If stratification only removes observations while preserving category labels, every category count must be nonincreasing. Here the medial count increases from 18 to 19, a counterexample to that model. Eight other corresponding glyph-position populations (p, k, t across opening word, later top row, and remainder excluding line starts) satisfy the necessary nonnegative-residual condition; that does not prove subset equivalence. Final counts are inferred by subtraction. This discrepancy involves integer counts, not percentage rounding. It does not identify the correct figure, refute within-figure descriptive associations, or identify the language. Recover original observation identifiers, transcription revision, inclusion and classification rules before merging tables. The earlier counting-unit correction is independently accepted; the residual remains open for audit.

### R1-02: a signed tissue difference cannot be assumed universal

Doherty et al. (2022), [A modern baseline for the paired isotopic analysis of skin and bone in terrestrial mammals](https://doi.org/10.1098/rsos.211587), [published PDF](https://eprints.whiterose.ac.uk/id/eprint/182524/1/rsos.211587.pdf), Tables 1–2, printed pp. 5–7, gives a positive nitrogen minimum (+0.92‰) in the all-animal and sheep summary, inconsistent with the negative displayed skin-minus-bone differences for SH36 (-0.3‰) and SH37 (-0.9‰). The original extracted table text was inspected again; fresh rendered screenshots were unavailable, but the independent audit had visually checked these rows and retained a hashed 30-row extraction. The validation replay agrees. Use the displayed rounded minimum, not an invented unrounded correction.

| Sample | n | Mean carbon difference (‰) | Mean nitrogen difference (‰) | Negative nitrogen differences |
|---|---:|---:|---:|---:|
| All | 30 | -0.7233 | +1.0500 | 2 |
| Sheep | 25 | -0.8040 | +1.1000 | 2 |
| Pigs | 5 | -0.3200 | +0.8000 | 0 |
| Sheep excluding SH03 and SH12 (reported poor health) | 23 | -0.7348 | +0.9783 | 2 |
| Flock 3, SH30–39, ages 8–9 months | 10 | -0.6000 | +0.9900 | 2 |

These descriptive sensitivity calculations retain the direction of the cohort mean while demonstrating individual variability, including among similarly aged sheep in one flock. All 30 rounded differences span -1.7 to +0.2‰ (carbon) and -0.9 to +2.9‰ (nitrogen). Neither negative nitrogen sign is eliminated by a 0.05‰ display-rounding allowance. The published unrounded minimum remains unresolved. These modern sheep/pig data do not supply a cattle correction, an uncertainty distribution for medieval calf parchment, a geographical classifier or a revised date. Preparation and tissue comparability remain separate requirements.

### Reduced executable checks (Python 3 standard library)

```python
from statistics import mean
p = (139,120,18,1)
s = [(33,29,4,0),(32,27,5,0),(73,63,10,0)]
r = tuple(a-sum(b) for a,b in zip(p,zip(*s)))
assert r == (1,1,-1,1)
assert any(v < 0 for v in r)
C = [-1.1,-1.7,-.8,-1.1,-1.4,-1.2,-1.2,-.8,-.7,-1.,-1.5,0.,-.9,-.1,-.6,-.2,-.4,-.5,-.3,-.4,-.5,-.7,-1.2,-1.4,-.4,.2,-.1,-.4,-.7,-.6]
N = [1.,2.1,.6,1.,1.7,.6,1.2,.7,1.,.7,2.9,.6,1.1,1.5,.9,1.2,1.4,1.,1.1,1.2,1.1,-.3,-.9,2.5,1.6,.6,.7,.6,1.1,1.]
for ix in [range(30),range(25),range(25,30),
           [i for i in range(25) if i not in (1,10)],range(15,25)]:
    print(len(ix),round(mean(C[i] for i in ix),4),
          round(mean(N[i] for i in ix),4),sum(N[i]<0 for i in ix))
assert (min(N),max(N)) == (-.9,2.9)
```

Independent audit accepted the earlier publication, scoped historical ambiguity control (A71), and access to Ferenčak Figure 171 (PAL-08). Individual specimen tracing, geometric matching and historical recognition remain unverified. Its R1-01 finding on nine synthetic fixtures establishes loss of mark context at the isolated-base input; a proposed attachment-aware remedy requires independent validation and held-out historical controls. No recognition code or mapping is modified. A60 cap sensitivity and A61/A67 source reconciliation, the three older publication packages, and material-reference acquisition remain open. A70 and R1-02 responses are ready for audit; neither residual issue is declared closed.


## 7. Addendum: sample-size and chronology sensitivity of cattle references; R2-02 source qualification

3 December 2026. Base revision `0115f8b72c8a555e24977ceeb9fe74c4ecebfe20`. Scoped synthesis of completed ZFD-DISC-20261203-1600ET, ZFD-VAL-20261203-1610ET and ZFD-AUDIT-20261203-1609ET. The earlier A70 subset counterexample and R1-02 signed-difference response were independently accepted; the underlying source inconsistencies remain unresolved. The latest discovery and validation reports are accessible in full; the two older discovery execution archives remain partial. No decipherment, physical assay or geographical attribution is admitted.

### R2-01: finite observed range is sensitive to reference coverage

Inputs: Hodgins (2009), [Arizona report](https://www.voynich.nu/papers/Carbon_GH_2009.pdf), PDF p.9 Table 2, four solvent-treated parchment δ13C values -22.6, -23.3, -23.0, -22.4‰ (fresh rendered table checked); [CIMA database](https://doi.org/10.48493/s9nf-1q80), [Cocozza et al. 2022](https://doi.org/10.1038/s41597-022-01462-8), Animal Data workbook dated 30 June 2025 ([exact workbook](https://pandoradata.earth/dataset/cbbc35e0-af60-4224-beea-181be10f7f71/resource/2a421382-9ec8-4e56-be46-c1c1e899fafd/download/cima-animals-30.06.2025.xlsx), SHA-256 c9d602ee5aea8142334d3b0af3ffee2ab8dd1eaebb7e3ca560b8a718a95cff54). Reused archived workbook; no fresh acquisition claimed. Validation code independently replayed in consolidation, with exact stdout match. Select unflagged cattle records, bone collagen component, negative IRMS carbon, atomic C:N 2.9–3.6, one sample per collagen record and nonzero contextual interval overlap with 1300–1500. Group by modern country and stripped site name. Rows are records, not guaranteed distinct animals or random samples. Of 434 records at 95 sites, 413 have unknown age, 9 juvenile, 5 neonatal, 7 adult; 31 sites have only one observation.

For a hypothetical common bone-minus-parchment offset b, the four shifted measurements have extrema L=-23.3+b and H=-22.4+b. A site with extrema m,M covers them iff m≤L and M≥H. The common offset interval is [m+23.3,M+22.4]. The offsets below are sensitivity scenarios, not cattle-specific calibrations. At each site of n≥2 records, l values at or below L and h at or above H give exactly l*h successful unordered pairs out of n(n−1)/2 (L<H). Summing these finite pair proportions across 64 eligible sites gives the expected number of matches if drawing one uniformly selected pair per eligible site. This is a descriptive rarefaction control, not a population probability. Stability to removing any one record requires at least two low and two high records.

| Offset ‰ | Nominal matches / 95 | Expected pair matches / 64 eligible | Stable after any single-record deletion | Inward / outward target range by 0.1‰ | Dates wholly in 1300–1500 / 15 | Overlap 1400–1450 / 78 |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 0.637879 | 1 | 7 / 3 | 0 | 4 |
| 0.58 | 5 | 0.576135 | 4 | 7 / 4 | 1 | 3 |
| 1 | 7 | 1.967749 | 2 | 9 / 5 | 1 | 6 |

The precision test perturbs target extrema only; it does not assign reference uncertainties or confidence intervals. Date bounds are contextual screening metadata, not individual radiocarbon ages. At b=0.58, Dudley Castle's 105 records give 110/5460 successful pairs (2.0147%), despite the full range passing. Two-record sites have only one pair and cannot survive loss of an endpoint. Larger observed samples have more opportunity to span both tails. Do not rank countries by these counts, pair proportions or expected counts.

### Source qualification: Dalmatian and southern Italian comparators

Dreshaj (2017), [Bribirska Glavica thesis, PDF p.70, section 6.1](https://dspace.uevora.pt/rdpc/bitstream/10174/24484/1/Mestrado-Arkeologia_e_Ambiente_Erasmus_Mundus_ARCHMAT-Merita_Dreshaj-Study_of_Paleodiet_from_the_context...%20.pdf#page=70), discusses unreliable mixed burial stratigraphy. Correct the use of its contextual date labels: CIMA IDs 758/759 (BRA05/BRA09) have carbon values -19.1/-19.4‰; their observed span of 0.3‰ cannot contain the 0.9‰ parchment span under a common additive shift. The original source's faunal chronology warning was independently checked in indexed institutional text, not a rendered PDF. These two records cannot exclude Dalmatia; individual animal dates, ages, natal origin and representative local distributions are unestablished. The raw compilation date labels are not altered.

Cocozza et al. (2023), [Capitanata study](https://doi.org/10.1038/s41598-023-30706-9), Results/Faunal isotopic results, confirms that the study feeds into CIMA and discusses environmental and husbandry variation. Its published site means mix animal species. Montecorvino CIMA IDs 6163/6164 (-22.49/-20.30‰) allow b in [0.81,2.10]‰; at b=0.58 the lowest target is 0.23‰ outside the observed range. Original S1 specimen spreadsheet not independently acquired; treat these values as compilation rows, not a second independent measurement. Their broad 1000–1500 context and unknown ages prevent a matched fifteenth-century calf comparison. No regional assignment follows from either site.

### R2-02: correct the earlier flock description and preserve the source mean discrepancy

Doherty et al. (2022), [paired skin/bone study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8753148/), sections 2.1, 3.2 and Tables 1–2. The 25 displayed sheep carbon differences in section 6 average -0.804‰, consistent with the results prose (-0.8‰), not the sheep summary cell (-0.7‰). Under conventional rounding of each displayed difference to a tenth, the possible mean interval is [-0.854,-0.754]‰, which does not round to -0.7‰. This bound concerns the displayed difference column, not independently rounded skin and bone measurements or analytical error. Unrounded source data are needed to identify the correct value. The sample-selection counts 14+2+10 sum to 26, whereas the reported sheep total is 25. Flock 3 is a locally raised abattoir cohort of similar age, with additional husbandry unknown; section 6's wording suggesting a confirmed single flock should be read as a cohort designation only. The signed negative differences and their prior audit acceptance stand. Fresh PDF screenshots of the Doherty tables failed; original article text and prior image-verified extraction were checked. No universal cattle correction follows.

### Reproduction

Python 3, pandas/openpyxl and the exact workbook above; column names and screening match the validation replay. The arithmetic is conditional on the compiled records.

```python
import pandas as pd
from math import comb
x = pd.read_excel("cima-animals-30.06.2025.xlsx", sheet_name="Animal Data")
c, site, country = "IRMS δ13C Collagen", "Site Name", "Modern Country"
lo, hi = "Min. Year (95%)", "Max. Year (95%)"
z = x[(x["Common Name"].str.strip().str.lower()=="cattle")
      & x["Excluded Entry?"].isna()
      & x["Analysed Component"].str.lower().str.startswith("bone collagen",na=False)
      & x[c].lt(0) & x["Atomic C:N Ratio"].between(2.9,3.6)
      & x["Nr. of Samples (Collagen δ13C & δ15N)"].eq(1)].copy()
z[site] = z[site].str.strip()
a = z[(z[lo]<1500)&(z[hi]>1300)]
for cohort in (a, a[(a[lo]>=1300)&(a[hi]<=1500)],
               z[(z[lo]<1450)&(z[hi]>1400)]):
    groups = [g[c].to_numpy() for _,g in cohort.groupby([country,site])]
    print(len(cohort),len(groups))
    for b in (0,.58,1):
        L,H,eps = -23.3+b,-22.4+b,1e-8
        def nmatch(e):
            return sum(t.min()<=L-e+eps and t.max()>=H+e-eps for t in groups)
        tails = [(len(t),int(sum(t<=L+eps)),int(sum(t>=H-eps))) for t in groups]
        print(b,nmatch(0),round(sum(l*h/comb(n,2) for n,l,h in tails if n>=2),6),
              sum(l>=2 and h>=2 for n,l,h in tails),nmatch(-.1),nmatch(.1))
from statistics import mean
C = [-1.1,-1.7,-.8,-1.1,-1.4,-1.2,-1.2,-.8,-.7,-1.,-1.5,0.,-.9,-.1,-.6,-.2,-.4,-.5,-.3,-.4,-.5,-.7,-1.2,-1.4,-.4]
assert round(mean(C),3)==-.804
assert round(mean(C)+.05,3)==-.754
assert 14+2+10==26
```

R2-01 nominal comparison was independently accepted within scope; the additional controls and R2-02 wording/mean response remain ready for audit. Obtain actual dated calfskin, matched age/tissue/preparation data, independent animal identities and secure stratigraphy. Separate animal supply from manuscript manufacture and writing location. No new date, recognition rule, dataset edit or core claim change. R1-01, PAL-09–12 and specimen tracing, A60/A61/A67, older publication packages and incomplete older discovery execution archives remain outstanding.


## 8. Addendum: chronological metadata and reference-measurement uncertainty (R3-01, R3-02)

3 December 2026. Base revision `64fee9f804198bbe839b075797c78c65fbe8fdb4`. The independent audit of section 7 accepted the R2-01 sample-size controls and R2-02 source/wording corrections within scope. The subsequent audit identified two additional limitations. Consolidation independently reproduced the following audit controls from the exact CIMA workbook cited in section 7, SHA-256 `c9d602ee5aea8142334d3b0af3ffee2ab8dd1eaebb7e3ca560b8a718a95cff54`; the complete audit execution package was not available, so this is a new independent replay, not a claim to have rerun its original script. The latest separate scientific-validation report has not yet addressed these new controls. No new discovery-only material conclusion is admitted here.

### R3-01: chronology metadata is not direct dating of every animal

Using the identical 434-row cohort and grouping from section 7, the workbook labels 280 records Site, 144 Phase, and 10 Sample in Dating Proxy. The [CIMA data descriptor](https://doi.org/10.1038/s41597-022-01462-8) describes a compilation of archaeological measurements and chronological information. A sample-level proxy is a metadata category, not proof of an individually authenticated direct radiocarbon age. The following filters overlap and are not sequential attrition.

| Selection | Records | Sites | Nominal range matches at b=0 / 0.58 / 1‰ |
|---|---:|---:|---|
| Original | 434 | 95 | 4 / 5 / 7 |
| Dating method contains Radiocarbon (87 Radiocarbon, 5 Context and Radiocarbon) | 92 | 36 | 0 / 0 / 1 |
| Radiocarbon ID recorded | 36 | 18 | 0 / 0 / 1 |
| Sample-level dating proxy | 10 | 9 | 0 / 0 / 0 |

Individual ID is absent for 127 rows and Sample ID for 278. A nonmissing identifier also does not prove that every row represents a distinct animal. No geographical exclusion follows from the smaller selections: they quantify missing chronological and identity support, not the probability of origin.

### R3-02: reference-side uncertainty changes finite-range comparisons

352 records from 74 sites have a reported nonnegative carbon measurement uncertainty; 82 records lack it. Using only those 74 sites, let each reference value v vary independently within [v-u,v+u], where u is its recorded uncertainty; keep the target L=-23.3+b and H=-22.4+b fixed for this audit control. A possible match needs two distinct records capable of covering the two target endpoints. A match throughout the rectangular envelope needs min(v+u) <= L and max(v-u) >= H. The conditions are exact for these independent bounded perturbations, not a statistical confidence interval; reported uncertainty fields need not have identical laboratory definitions. Nine sample-proxy records at eight sites have reported uncertainty, and none of those sites matches at any of the three offsets, even under the possible criterion.

| Offset (‰) | Nominal | Possible within reference envelopes | Throughout reference envelopes |
|---:|---:|---:|---:|
| 0 | 4 | 7 | 3 |
| 0.58 | 4 | 7 | 3 |
| 1 | 5 | 8 | 2 |

The nominal denominators here differ from section 7 because records without reference uncertainty are omitted. No uncertainty was imputed. The offset remains hypothetical and is not a cattle-to-parchment calibration. The source values from Hodgins (2009), [Table 2, PDF p.9](https://www.voynich.nu/papers/Carbon_GH_2009.pdf#page=9), were checked again against the rendered original.

### Reproduction of audit controls

Use the exact workbook and cohort selection in section 7 (the variable `a` below is that selected dataframe, with stripped Site Name, and `c`, `site`, `country` as defined there). Python 3, pandas/openpyxl. The independent replay also checked that the possible endpoints come from distinct rows.

```python
from itertools import permutations
u = 'IRMS δ13C Collagen unc'
keys = [country, site]
eps = 1e-9
offsets = (0, .58, 1)
print(a['Dating Proxy'].value_counts(dropna=False))
print(a['Individual ID'].isna().sum(), a['Sample ID'].isna().sum())
for q in (a, a[a['Dating Method'].str.contains('radiocarbon',case=False,na=False)],
          a[a['Radiocarbon ID'].notna()],
          a[a['Dating Proxy'].str.lower().eq('sample')]):
    g = list(q.groupby(keys))
    print(len(q),len(g),[sum(t[c].min()<=-23.3+b+eps and
          t[c].max()>=-22.4+b-eps for _,t in g) for b in offsets])
d = a[a[u].notna() & a[u].ge(0)]
for q in (d, d[d['Dating Proxy'].str.lower().eq('sample')]):
    print(len(q),q.groupby(keys).ngroups)
    for b in offsets:
        L,H = -23.3+b,-22.4+b
        n,p,g = 0,0,0
        for _,t in q.groupby(keys):
            v,e = t[c].tolist(),t[u].tolist()
            lower = [i-j for i,j in zip(v,e)]
            upper = [i+j for i,j in zip(v,e)]
            n += min(v)<=L+eps and max(v)>=H-eps
            p += any(lower[i]<=L+eps and upper[j]>=H-eps
                     for i,j in permutations(range(len(v)),2))
            g += min(upper)<=L+eps and max(lower)>=H-eps
        print(b,n,p,g)
```

R3-01 and R3-02 remain open as scientific limitations. The reported metadata and reference-only perturbations are independently reproduced; a joint target/reference sensitivity response from discovery awaits separate validation and subsequent audit. Obtain direct dated, species-, age-, tissue- and preparation-matched calfskin comparisons and trace independent animal identities. Do not rank regions or infer writing location. R1-01, unresolved PAL controls, A60/A61/A67 and the older publication backlog remain open. No canonical rule, code or dataset change.


## 9. Allowing uncertainty on both sides weakens the isotope matches; removing two ambiguous cattle records changes none

3 December 2026. Base revision `43de8e5cbaeac815c2b2eccac48ab245b4edd6af`. Scoped results of completed ZFD-DISC-20261203-1800ET (18:06:39 Eastern), ZFD-VAL-20261203-1810ET (18:17:43 Eastern) and ZFD-AUDIT-20261203-1745ET (17:53:27 Eastern). The preceding audit accepted section 8 and independently reproduced the joint numerical envelope; subsequent Validation and this consolidation independently replayed the additional specimen-identity sensitivity. Complete report and reproducibility archive checks passed. This does not close the underlying provenance limitations.

### The reference populations still cannot identify where the parchment originated

Use the identical CIMA workbook and cohort in sections 7–8, four solvent-treated MS 408 values in section 5 and hypothetical offsets b=0, 0.58, 1 per mille. Hold the recorded reference uncertainties as independent rectangular bounds; allow each target measurement to vary independently by 0.1 per mille, the reported precision. This is bounded numerical sensitivity, not a joint confidence region. For target extrema L=-23.3+b and H=-22.4+b, a possible match requires distinct reference rows whose lower/upper bounds can cover L+0.1 and H-0.1 respectively. A match throughout the envelope requires the minimum reference upper bound <= L-0.1 and maximum reference lower bound >= H+0.1. Missing uncertainties are not imputed.

| Offset (‰) | Nominal matches among 74 sites | Possible, reference only | Throughout, reference only | Possible, joint | Throughout, joint |
|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 7 | 3 | 7 | 2 |
| 0.58 | 4 | 7 | 3 | 7 | 2 |
| 1 | 5 | 8 | 2 | 9 | 1 |

Only 9 sample-proxy records with uncertainties at 8 sites are available; the earlier independent joint control returns zero matches at all three offsets. This does not exclude any region. The target precision and reference uncertainty fields are not assumed to share a statistical interpretation.

### One excavation catalogue number is not an animal identity

[MacKinnon, Passalacqua and Bartelink (2019), Table 2](https://doi.org/10.1007/s12520-019-00819-2), [author PDF p.10](https://www.nvpfa.com/_files/ugd/c99916_7742b872a1b448fa958c2e2050ec2108.pdf#page=10), identifies cattle samples AF002 and AF005 with the same excavation catalogue label, also used for pig AF003. Original table text checked; rendered PDF unavailable. CIMA IDs 2601/2606 carry that shared label in Individual ID and separate Sample IDs, unadjusted carbon -21.9/-22.2‰ (both reported uncertainty 0.2‰). Neither independent animals nor a duplicate animal is established by this metadata. Removing each row and both together leaves all nominal counts for the 95-site full cohort (4/5/7) and all joint counts in the table above unchanged. Both excluded leaves 432 records at 95 sites, 350 uncertainty-present records at 74 sites. Do not alter the source dataset. Exact specimen inventories and independently dated, species-, age-, tissue- and preparation-matched controls remain needed.

Reproduction from the section 7 selected dataframe `a`, with its column names and grouping unchanged (Python 3, pandas, standard library):

```python
from itertools import permutations
u = "IRMS δ13C Collagen unc"
keys = [country, site]
for drop in ([], [2601], [2606], [2601,2606]):
    r = a[~a["CIMA Entry ID"].isin(drop)]
    d = r[r[u].notna() & r[u].ge(0)]
    for b in (0,.58,1):
        L,H,eps = -23.3+b,-22.4+b,1e-9
        n,p,g = 0,0,0
        for _,t in d.groupby(keys):
            v,e = t[c].tolist(),t[u].tolist()
            lo = [i-j for i,j in zip(v,e)]
            hi = [i+j for i,j in zip(v,e)]
            n += min(v)<=L+eps and max(v)>=H-eps
            p += any(lo[i]<=L+.1+eps and hi[j]>=H-.1-eps
                     for i,j in permutations(range(len(v)),2))
            g += min(hi)<=L-.1+eps and max(lo)>=H+.1-eps
        print(drop,len(d),d.groupby(keys).ngroups,b,n,p,g)
```

R3-01/R3-02 numerical joint response and deletion sensitivity independently reproduced; latest deletion response awaits downstream audit. The prior published reference-only controls were accepted. No geographical likelihood, refined date, or canonical change.

## 10. The experimental recognizer preserves all nine marks, but finite-resolution features can still erase their differences

3 December 2026. Independent Audit ZFD-AUDIT-20261203-1745ET verified the original R1-01 failure and the separate v0.2 context prototype with its unchanged trained checkpoint. Scientific Validation ZFD-VAL-20261203-1810ET and consolidation replayed the actual source fixture and checkpoint. This is an isolated research prototype, not a canonical decoder change or a historical decipherment. The archived synthetic fixture ZIP SHA-256 is `6023a3276fbe5386164dce5c5f10721ab4d3f40819bcf44a9b0eef6ca01a1619`; prototype archive SHA-256 `0fd17c676f3cdd7978ff4d773c0496845fea65b752cd6a0a5c92281fca16fa4f`; trained checkpoint SHA-256 `f9948d1851a07e38c1e38fc7ce4dc37827c07f5e746363c6234523389c45b060`. These archives are not distributed in this documentation update. Full executable replay and original witnesses retained in the research records; hashes identify inputs, not a public download.

The legacy isolated base representation made all nine marked bodies indistinguishable from the unmarked body. With supplied body and context boxes, the context prototype retains the source pixels and all nine combined vectors differ from the unmarked control. This scoped synthetic repair was independently accepted. Two horizontal marks (18 x 8 and 18 x 10 native pixels) nevertheless give identical normalized context inputs and mark features; their combined embedding aliases. A vertical pair (1 x 12 and 2 x 12) also has identical body, context and mark feature inputs; in consolidation's batched replay exact combined equality for that pair was not printed, but a separate two-item run gave zero maximum combined difference. This is a preprocessing information loss, not evidence of two historical grapheme classes. Do not infer distinctions from floating-point implementation noise or retrain an encoder to recover information its inputs lack.

Validation's bounded stress fixture used the original unmarked 42 x 86 context, body box (10,40,22,36), widths 6/12/18, heights 1–12, integer horizontal phases 0/1/2, and mark pixels at rows 32-height:32 and columns 12+phase:12+phase+width. Consolidation executed the same source on CPU PyTorch 2.10.0 and OpenCV 4.13.0: 108 distinct raw contexts, 63 distinct joint normalized-image/mark-vector inputs and 54 exact colliding pairs out of 5,778. Adding an un-normalized per-cell fractional ink density separated all 54 previously aliased pairs. It is a candidate extra measurement, not universal injectivity, a trained model improvement, or integrated recognition functionality. Within-cell arrangements can still collapse. The exact procedure uses the prototype-selected binary mark mask `a`, with its existing extraction unchanged:

```python
import numpy as np
def fractional_density(a):
    h,w = a.shape
    yy,xx = np.indices(a.shape)
    bins = (yy*32//h)*32 + xx*32//w
    cap = np.bincount(bins.ravel(), minlength=1024)
    ink = np.bincount(bins[a], minlength=1024)
    return np.divide(ink,cap,out=np.zeros(1024),where=cap>0)
```

For 36 archived MS 408 crops (12 each of f1r, f1v, f2r; Yale IIIF image IDs [1006076](https://collections.library.yale.edu/iiif/2/1006076/full/2000,/0/default.jpg), [1006077](https://collections.library.yale.edu/iiif/2/1006077/full/2000,/0/default.jpg), [1006078](https://collections.library.yale.edu/iiif/2/1006078/full/2000,/0/default.jpg)), actual source and crop hashes matched. Shifting the supplied body anchor by one pixel changed selected mark masks in 29/36; median Jaccard similarity 0.9743, minimum 0.8308. The 2,216 candidate components include 1,340 at most two pixels; these are unlabelled proposals, not known marks or measured false positives. No exact combined aliases among these 630 real-crop pairs does not establish accurate historical recognition. No automatic localization or functional annotation was evaluated. Preserve original raw witnesses, compare known diplomatic forms and independently adjudicated mark attachments on disjoint historical pages/manuscripts, measure abstention and meaningful class separation. R1-01 synthetic scope accepted; historical attachment/function open. R4-01 density and localization-sensitivity responses are ready for independent audit, not closed. No prototype checkpoint, mapping, canonical rules or dataset modified.

The Florentine comparator's treatment label was corrected by the latest Validation; its earlier internal description as acetone+ABA is not admitted here. It awaits the specific audit recheck. Native historical Latin adapter results and the retrospective agreement gate are retained separately for review, not asserted as Glagolitic or Voynich accuracy. Earlier source-package gaps, A70 source classification, A60/A61/A67, PAL historical specimen/recognition tests, original MS 408 species assay and matched material/ink comparisons remain outstanding.


## 11. Florence's collagen-conversion result is close to f68, but does not isolate a solvent effect

3 December 2026. Base revision `10a0dfa978ccbf1a48f3437a737e64ae2c975d62`. The completed ZFD-AUDIT-20261203-1845ET accepted the source-column correction and the bounded R3 joint/deletion controls in section 9; the underlying identity, chronological and provenance limitations remain open. Donahue, Olin and Harbottle (2002), [Radiocarbon 44, 45–52, Table 2 p.52](https://doi.org/10.1017/S0033822200064651), reports the following 1434 Florentine notarial document measurements. Validation and Audit independently checked the structured original table, including blank cells; fresh original PDF access failed in this consolidation, so the treatment-column identification relies on those checks. The [HTML reproduction](https://www.webexhibits.org/vinland/paper-donahue02.html) confirms the numeric values but flattens empty cells. The Arizona [Hodgins report, 17 February 2009, Tables 1–2, PDF p.9](https://www.voynich.nu/papers/Carbon_GH_2009.pdf) was freshly visually checked.

| Material | Preparation | Radiocarbon years BP |
|---|---|---:|
| Florence sample 1, dated 1434 | ABA | 405 ± 25 |
| Same document | Collagen conversion | 555 ± 52 |
| MS 408 f68, AA84047 | Solvent extraction followed by ABA | 550 ± 35 |
| MS 408 f68, AA84047 | No solvent extraction | 488 ± 35 |

The f68 solvent-treated value minus Florence collagen-conversion value is -5 ± 62.68 BP; the two within-document contrasts are 150 and 62 BP, respectively, and their difference is 88 ± 76.02 BP. These are nominal propagated uncertainties assuming independent quoted measurement errors, not a calibrated model of treatment effects. Different preparation protocols, unknown animal death dates, storage/reuse and sample heterogeneity prevent causal inference, a revised calendar range or geographical attribution. The inscription date is not a measured skin-death date. Exact Florentine archival shelfmarks and laboratory details remain acquisition targets.

## 12. Fractional density still aliases 348 position pairs; native mark coordinates separate those specific pairs

The completed 18:45 Eastern independent audit accepted section 10's bounded 54/54 rectangle result and identified R5-01: moving one ink pixel through x=10..29 and y=17..33 in the same 42 x 86 crop (body box 10,40,22,36) produces 340 distinct source images but only 144 distinct keys using normalized context, mark vector and fractional density. Summing n(n-1)/2 over equality classes yields 348 pairs. This is consistent with section 10's explicit non-injectivity qualification.

Completed ZFD-VAL-20261203-1910ET (19:20:32 Eastern) supplied an isolated runnable v0.3 candidate with native relative mark coordinates as an additional ranking view. Consolidation verified the entire supplied archive (SHA-256 `288f860fff22ba34378d290fb9bf4c948a91cadcd01ce691367d1e688931f13b`, 27 manifested files plus manifest and ZIP CRC) and executed its unmodified test_replay.py using the frozen checkpoint identified in section 10, CPU PyTorch 2.10.0+cpu, OpenCV 4.13.0, NumPy 2.3.5. All discrete outcomes match the saved output; the two continuous real-crop distance summaries differ only by less than 1.5e-8.

| Controlled population | Original input unique / colliding pairs | With density | With native positional view |
|---|---:|---:|---:|
| Nine marked originals + control | 8 / 2 | 10 / 0 | 10 / 0 |
| Rectangle sweep | 63 / 54 | 108 / 0 | 108 / 0 |
| Single-pixel sweep | 144 / 348 | 144 / 348 | 340 / 0 |

For the isolated candidate, distance is 0.5 times Jaccard dissimilarity of selected body-relative pixel sets plus 0.25 times mean absolute density difference plus 0.25 times legacy cosine dissimilarity clipped to [0,2] and divided by 2 (the implemented term is 0.25 * clip(1 - dot(a.old,b.old),0,2)/2). All 348 formerly density-aliased pairs have positive distance (minimum 0.5). All 458 controlled grayscale crops and selected masks reconstruct exactly and legacy vectors are unchanged in the matched batch. With alternating position indices as support, all 170 exact-known queries rank first and pass the strict exact controlled gate; all 170 withheld positions abstain. Labels are synthetic position identities, not independently determined graphemes.

The adverse result matters: shifting the supplied body anchor right by one pixel on the 170 known-position queries produces 80 wrong forced rankings. Strict and alternative-anchor ensemble gates reject all 170: zero wrong accepted, but zero coverage. On 36 unlabelled historical crops 29 selected masks and all 36 relative coordinate sets change, median candidate distance 0.345448 and maximum 0.426992. Therefore this candidate does not establish automatic attachment, historical reading accuracy or calibrated unseen-class rejection. It is not the canonical decoder or a deployed learner. The executable candidate and exact witnesses are retained in the research archive, not publicly redistributed here. R5-01 bounded response independently replayed by consolidation, pending subsequent independent audit. R1-01 historical and integration obligations remain open. Distinguish this exact-coordinate/Jaccard candidate from any later density-plus-centroid implementation; no transfer of its anchor-error result to another model.

## 13. Only two dated sheets have main-text ink measurements, and neither ink spot is co-located with a dated cut

Completed ZFD-DISC-20261203-1900ET (19:05:11 Eastern) and ZFD-VAL-20261203-1910ET independently joined the physical-sheet register. Consolidation freshly inspected both rendered pages of [McCrone MA47613 Table I, PDF pp.7–8](https://library.yale.edu/sites/default/files/2026-06/voynich_analysis.pdf), Hodgins Table 1/2 and [Layfield and Davis, Singulion Structure and the Voynich Manuscript (2026), Figure 1 p.3 and Table 5 pp.11–12](https://doi.org/10.4000/16k0a) ([author-paper mirror](https://ic.unicamp.br/~stolfi/EXPORT/papers/by-tag/papers/voynich/general/projects/voynich/docs/2026-layfield-davis-2331.pdf)). Independent re-transcription and arithmetic:

| Physical bifolium | McCrone Table I sample numbers | Dated leaf |
|---|---|---|
| 1/8 | 19,20 (quire mark and alphabet) | 8 |
| 26/31 | 1–5,15 | 26 |
| 42/47 | 6–8 | 47 |
| 67/68 | none | 68 |
| 69/70 | 17,18 | none |
| 78/81 | 9–12 | none |
| 85/86 | 13,14 | none |
| 103/116 | 16 | none |

20 sampling entries cover eight surface labels and seven physical sheets. Four dated sheets overlap three chemically sampled sheets; only two overlaps have main-text ink (samples 1 and 6). No McCrone Table I sample exists on either conjoint leaf 67/68. Sample 16 is text with no recorded photo; do not infer exact hand or glyph. One sheet need not be one independent animal. On f26, sample 1 is 10.2 cm from the right edge while dated material was cut along that edge, at 3.5–6.7 and 15.3–19.5 cm from top. On f47, text sample 6 is 8.4 cm from top, while the dated edge cut is 14–18.7 cm from top, at least 5.6 cm vertically apart on the common folio reference. These joins establish coverage, not co-located assays, workshop or chronology. Original spectrum scans and sample photos remain unresolved.

Figure 1 shows the crossing between conjoint f78v/81r; paragraph 7 also reports a crossing on f76v/83r, not independently image-verified here. In a fixed-orientation five-sheet nested gathering, a conjoint interior opening is accessible as facing pages only when that sheet is innermost. Under that explicit assumption, 24/120 permutations expose 78/81; the current nested arrangement does not. If both reported crossings require their sheets to be exposed in one unchanged layout, no single nested packet allows both. Separate stacked sheets, temporarily altered nesting and sequential execution remain alternatives. The following independent enumeration permits ordered packets, each internally nested, without changing sheet orientation. These are counts of compatible layouts, not probabilities or proof of a historical order.

```python
from itertools import permutations, product
from collections import Counter
from math import hypot
sheets = [(1,8),(26,31),(42,47),(67,68),(69,70),(78,81),(85,86),(103,116)]
fol = [26]*5+[47]*3+[78]*4+[86]*2+[26,116,70,70,8,1]
j = {i+1:next(s for s in sheets if f in s) for i,f in enumerate(fol)}
dated = {s for s in sheets if set(s)&{8,26,47,68}}
assert (len(j),len(set(j.values())),len(dated),len(dated&set(j.values()))) == (20,7,4,3)
assert len(dated & {j[i] for i in (1,6)}) == 2
assert (67,68) not in j.values()
assert round(14-8.4,1)==5.6
assert round(hypot(7.3-3.5,10.2-5.5),2)==6.04
assert round(hypot(35,52),2)==62.68
assert round(hypot(52,25,35,35),2)==76.02
a,b=Counter(),Counter()
# index 1 = 76/83; index 3 = 78/81; final item of packet = innermost
for p in permutations(range(5)):
    for cuts in product((0,1),repeat=4):
        ends={p[i] for i,v in enumerate(cuts) if v}|{p[-1]}
        k=sum(cuts)+1
        a[k]+=1
        b[k]+={1,3}<=ends
assert [a[k] for k in range(1,6)]==[120,480,720,480,120]
assert [b[k] for k in range(1,6)]==[0,48,216,288,120]
assert sum(b.values())==672
assert sum(p[-1]==3 for p in permutations(range(5)))==24
```

PROD-01/03: sheet/surface joins and conditional geometric counts reproduced; second crossing, localized glyph/hand assignment, original micrographs and actual manufacturing sequence remain unverified. Use physical bifolium partitions as prospective controls against adjacent-page leakage; do not reorder the canonical transcription on this evidence. No change to code, datasets, character assignments or core claims. The latest audit's numeric R3 and R4 dispositions apply only within their tested scope; new findings await downstream review.


## 14. The two positional learners fail in complementary reference frames; agreement alone accepts unsupported positions

3 December 2026. Base revision `29f2610a5fdf4218eacef1ecb16781a7e7707378`. The completed saved scientific-validation report ZFD-VAL-20261203-2010ET (20:14:39 Eastern) independently compared the isolated coordinate candidate in section 12 with Palaeography Lab v0.3.1 (density plus centroid). Consolidation retrieved and checked both exact source archives, including CRC and 295/295 and 27/27 manifest entries respectively; independently executed both of Validation's matched comparison programs and reproduced their four recorded outputs exactly after stripping outer whitespace. The separate final delivery of the Validation report requires user action; the complete saved research report was accessible. No approval was bypassed. Downstream independent audit of this new result remains pending.

Input identities: v0.3.1 archive SHA-256 `f74f402bb4bf46e68892e73292e32dfc5d010aa455f57604c8c1e536104ecd61`; isolated coordinate candidate SHA-256 `288f860fff22ba34378d290fb9bf4c948a91cadcd01ce691367d1e688931f13b`; both contain the unchanged trained checkpoint `f9948d1851a07e38c1e38fc7ce4dc37827c07f5e746363c6234523389c45b060`. The original unmarked fixture in both releases has SHA-256 `6f89a735705dbaf66fd41f895468a42df46d3b946908ff467e4ab3c56d603b5d`. CPU PyTorch 2.10.0+cpu, OpenCV 4.13.0 and NumPy 2.3.5. These hashes identify retained research artifacts, not public download links. No weights, code or dataset in the canonical repository are changed.

The test uses a fixed 42 by 86 grayscale context and body box (10,40,22,36). In row-major order, move a single black pixel through y=17..33 and x=10..29. Each of 170 even-index positions supplies one support exemplar; the other 170 positions are withheld from support. Compare the actual release's combined-vector half-squared chord distance and the candidate's native-coordinate/density/legacy distance defined in section 12. Forced nearest-support rankings use stable support order. Two separate controls hold the source image and one reference frame fixed: (i) shift only the body box by one pixel, holding the context box fixed; (ii) pad each source with three white pixels on every side, keep the body at (13,43,22,36), and shift only the context origin from (3,3) by one pixel, retaining its size. Do not interpret these synthetic position labels as historical reading labels.

| Shift of reference frame | v0.3.1 wrong forced known-position rankings / 170 | Coordinate candidate wrong / 170 |
|---|---:|---:|
| None | 0 | 0 |
| Body right | 0 | 80 |
| Body left | 0 | 80 |
| Body down | 0 | 160 |
| Body up | 0 | 160 |
| Context right | 101 | 0 |
| Context left | 98 | 0 |
| Context down | 151 | 0 |
| Context up | 160 | 0 |

The first four perturbations produce 0/680 versus 480/680 errors; the latter four 510/680 versus 0/680. These are repeated tests on the same 170 known-position fixtures, not independent trials or estimated historical accuracy. In this construction each method is robust to shifting the frame that leaves its critical positional reference fixed. Neither is generally superior. Swapping two ink pixels on opposite diagonals of the same 2 by 2 square gives different raw pixels but exact distance 0 in v0.3.1 and 0.5 in the coordinate candidate. A universal injectivity claim is false for the tested v0.3.1 feature map.

### A two-model agreement gate accepts positions absent from support

| Body shift | Correct known accepted /170 | Wrong known accepted /170 | Unsupported positions accepted /170 |
|---|---:|---:|---:|
| None | 170 | 0 | 61 |
| Right | 90 | 0 | 96 |
| Left | 90 | 0 | 70 |
| Down | 10 | 0 | 61 |
| Up | 10 | 0 | 61 |

Agreement is equality of two forced top-ranked support indices, not an independent class label or calibrated probability. It cannot identify withheld positions reliably. The coordinate candidate's own strict controlled gate accepts 170/170 unshifted known and rejects 170/170 withheld; under each body shift it rejects all 170 known as well (zero coverage). Do not confuse this gate with a shared numerical zero-distance diagnostic: the latter accepted 132/170 unshifted candidate queries due to legacy floating-point self-distance residuals. Do not transfer candidate gate outcomes to v0.3.1.

Reproduction of the agreement calculation given the two models' ranked index arrays for each shift:

```python
import numpy as np
S = np.arange(0, 340, 2)
U = np.arange(1, 340, 2)
for dx, dy in [(0,0),(1,0),(-1,0),(0,1),(0,-1)]:
    a = np.load(f"sol_{dx}_{dy}.npz")["pred"]
    b = np.load(f"candidate_{dx}_{dy}.npz")["pred"]
    agree = a == b
    correct = a == np.arange(340)
    print(dx, dy, sum(agree[S] & correct[S]),
          sum(agree[S] & ~correct[S]), sum(~agree[S]),
          sum(agree[U]), sum(~agree[U]))
```

Full executable matched.py and context_frame.py, the per-query output generation and actual stdout are preserved with the research reports. The position sweep uses the release's actual context observation/encoding and ranking methods without retraining; archives are not redistributed in this documentation change. Consolidation also reran the v0.3.1 unit suite (60/60 pass); its separate CLI restart replay exceeded the local command limit, so the earlier Validation restart result is not claimed as a fresh consolidation reproduction.

On 36 archived real crops from Yale MS 408 f1r, f1v and f2r (image identifiers in section 10), both methods retrieved the original crop first after a right body shift. The candidate's geometry filter left a median of one eligible support and 34/36 singleton queries, versus a median 36 and zero singleton queries for v0.3.1. These are not comparable recognition success rates; no independent historical mark/function labels exist for this cohort. Preserve both frames and source pixels; jointly test frame perturbations, automatic segmentation, calibrated abstention and meaningful coverage on independently annotated, manuscript-disjoint historical examples and unsupported classes. R1-01 historical function/localization, R4-01/R5-01 generalization and integration remain open; bounded experimental response ready for audit, not closed. No canonical decoder, map, dataset, core scientific claim or deployment change.


### Independent numerical recheck: an exact-zero distance threshold rejects identical known inputs inconsistently

3 December 2026, Eastern. A subsequent independent replay of the same two archived implementations, frozen checkpoint, synthetic source and Validation's unmodified matched.py and context_frame.py (CPU PyTorch 2.10.0+cpu, OpenCV 4.13.0, NumPy 2.3.5) reproduced every forced-ranking count, both actual controlled-gate outcomes, the agreement counts and the swapped-diagonal control in section 14. The v0.3.1 unit suite again passed 60/60. However, byte-exact stdout is **not** a portable guarantee: several continuous distances differ slightly, and the shared numerical zero-distance diagnostic accepted 148/170 unshifted known coordinate-candidate queries on this replay, versus 132/170 in the Validation receipt. Its own actual strict controlled gate still accepted all 170 known queries and rejected all 170 withheld positions. All known forced ranks were correct and all nearest-versus-next margins exceeded 1e-12.

| Exact known query's minimum numerical distance | Count in this replay |
|---|---:|
| 0 | 148 |
| 7.450580596923828e-9 | 14 |
| 1.4901161193847656e-8 | 8 |

All 22 rejections by the shared diagnostic are explained by positive residual distances above its 1e-12 cutoff; this is not a newly measured semantic error. The candidate's legacy cosine term is evaluated from finite-precision normalized vectors. Even for identical known inputs its self-dot need not equal one exactly. The specific cause of the difference between executions is not isolated; do not attribute it to a particular hardware, library or compiler change. Reproduce the diagnostic from the matched.py output arrays (not the historical manuscript labels):

```python
import numpy as np
q = np.load("candidate_0_0.npz")
s = np.arange(0, 340, 2)
m = q["mins"][s]
assert q["correct"][s].all()
assert (q["margin"][s] > 1e-12).all()
assert np.array_equal(q["accepted"][s], m <= 1e-12)
print(np.unique(m, return_counts=True))
```

This independent replay narrows the numerical qualification to the shared diagnostic. Preserve the source-exact witness gate and test robust numerical comparisons separately from calibrated historical acceptance, with a fixed precision policy and negative near-neighbour controls. No ranking algorithm, trained model, historical label or canonical decoder is modified. R5-01 remains response-ready for independent audit, not closed.


## 15. Source-derived registration survives synthetic shifts, but only 4 of 36 manuscript crops are stable across both perturbation families

3 December 2026. Base revision `55fef8d50a7fe831dd63a73a130e35472a767827`. The completed ZFD-AUDIT-20261203-2145ET and ZFD-VAL-20261203-2210ET reports supply separately executed controls. Consolidation independently reran the exact audit multi-component test, the exact Validation edge-uncertainty test, the ink interval and proxy tests and the dating arithmetic; all five recorded text outputs matched. Audit accepted the preceding publication within its bounded scope. The new results below remain response-ready for further independent review, not closure of historical recognition or material identification.

R6-01 / R5-01 / R4-01 / R1-01: the experimental registration overlay applies to the exact-coordinate candidate, not a new release of v0.3.1. The candidate archive SHA-256 is `288f860fff22ba34378d290fb9bf4c948a91cadcd01ce691367d1e688931f13b`, the separate audit test archive `14e69735f435f13b105c46d92675d0f03b79fa745e72c947a6fd82039da6e281`; both manifests and the unchanged checkpoint in section 14 were checked. The v0.3.1 archive was separately integrity-checked, not newly retrained or merged. CPU PyTorch 2.10.0+cpu, OpenCV 4.13.0, NumPy 2.3.5, SciPy 1.17.0.

The overlay obtains eight-connected components from a fixed source image. It selects components having strictly more than half their pixels in the proposed body box; exact half-area ties abstain. The selected group must be connected through bounding-box gaps no greater than max(1, floor(anchor height / 8)) in the Chebyshev metric, and have bounding-box intersection-over-union at least 0.5 with the proposed anchor. It derives canonical body/context boxes from the group, retaining the input context dimensions and refusing clipped groups. Group identity is not a linguistic label.

On the same 340 distinct synthetic positions as section 14, each padded source yields the same group and canonical boxes in all 25 joint combinations of reference plus four one-pixel body shifts and reference plus four context shifts. The actual unchanged gate on canonical inputs correctly identifies all 170 supported positions and accepts none of 170 withheld positions. Exact input invariance extends these outcomes to 4,250 supported and 4,250 withheld repeated conditions; these are not independent trials. The prior right-shift failure (80/170 wrong forced ranks and 170/170 controlled refusals) was reproduced. A compact synthetic two-stroke body with a 2-pixel gap registers; a 10-pixel gap does not. No semantic meaning follows.

On the same 36 archived MS 408 crops (Yale IIIF image IDs 1006076, 1006077, 1006078; source hashes checked), the single right-shift stability count rises from 3 to 9. These are OCR-proposed boundaries, not independently labelled body or attachment truth. Validation independently enlarged the uncertainty test: vary each body edge one pixel inward or outward separately (eight variants plus reference), cross with five context translations. Consolidation independently reproduced the following:

| Uncertainty test | Successful candidate conditions | Crops stable across every condition |
|---|---:|---:|
| 25 body/context translation combinations | 360/900 | 4/36 |
| 45 edge/context combinations | 655/1620 | 5/36 |
| Both families, same canonical frame | not pooled | 4/36 |

Across the union, 18 crops have no observed candidate, 7 have exactly one (3 of these have at least one refusal), and 11 have competing candidates. No stable multi-component real crop was established under all 25 translation conditions. Preserve alternative groups and unknown states; a singleton may be an artefact of rejection. Next test independently annotated manuscript-disjoint source pixels, uncertain body boundaries, attachment and function labels, with unknown classes and coverage/incorrect acceptance reported separately. No historical reading accuracy or deployed change is claimed. Executable source, source hashes, per-crop candidates and outputs are retained in the research archive; the private release is not redistributed here.

## 16. Carbon fits copper better than calcium, but neither reliably predicts omitted specimens

R6-02 / PROD-02: [McCrone MA47613, Table I, PDF pp. 7–8](https://library.yale.edu/sites/default/files/2026-06/voynich_analysis.pdf#page=7) freshly visually checked. Six archived numerical SEM-EDS spectra (1B, 6B, 6C, 9B, 9C, 13B) represent four physical text-labelled samples f26r, f47r, f78r, f86v. The external test is 16A, f116v (no photograph recorded in Table I; exact writing role unestablished). Do not combine with the earlier six-row production seed that substituted 16A for 13B as if it were independent material. McCrone reports calcium sulphate in specimens 6, 9, 13, and carbonate in 6 and 13; these identifications are not quantitative phase maps of each EDS spot. The original detailed EDS scans were not freshly accessible; computations use the previously checked archived transcription, not new laboratory measurements. Biolcati et al. (2023), [Book of Uí Mhaine, section 3.3](https://doi.org/10.3390/heritage6070284), found comparable Cu and Zn in inked and clear support measurements (150 and 81 XRF spots); this is an independent adverse specificity control, not a calibrated Voynich SEM-EDS background.

For reported weight percentages y=Cu, predictors X and component errors e,u, test nonnegative coefficients q. For a common multiplier z, a row is compatible if the predicted interval [max(X-z u,0)q,(X+z u)q] intersects [max(y-z e,0),y+z e]. Use linear feasibility at fixed z and bisection for the least feasible z. These rectangular bounds do not specify confidence, independent error distributions or composition-normalization covariance. Fit on the training specimens only, using the solver's selected point at the minimum plus 1e-6; then freeze coefficients. For leave-one-physical-specimen-out, hold all spectra of that specimen together.

| Predictors | Minimum core multiplier (6 spectra) | Selected fit passes held-out core specimens at z=2 | External 16A selected fit multiplier |
|---|---:|---:|---:|
| Fe | 2.698284 | 2/4 | 0.038652 |
| Fe+Ca | 1.925280 | 1/4 | 0.904886 |
| Fe+K | 2.698284 | 2/4 | 0.038652 |
| Fe+S | 2.407629 | 1/4 | 0.566043 |
| Fe+C | 1.655770 | 1/4 | 1.209817 |
| Fe+Na | 2.499350 | 1/4 | 0.706595 |
| Fe+O | 2.195908 | 1/4 | 0.514702 |

The minima are unchanged when 16A is added to the fitting cohort. For Fe+Ca the selected-point holdout multipliers by sample 1/6/9/13 are 1.307916, 2.648538, 3.134554, 4.241211. Each held-out sample has *some* coefficients compatible with its training subset at z=2 that also fit it at 2; only sample 1 passes for *all* such coefficients. Choosing a coefficient after examining the test specimen is not prediction. External 16A is compatible over the entire six-core z=2 coefficient polygon for Fe+Ca (required multiplier range 0.773195–0.975282); Fe+C has a worst case of 2.778490. The better core fit of carbon is therefore not evidence of a carbon-bearing copper source, nor does it establish a common recipe. The single fifth specimen does not establish model specificity. The different observed elemental compositions remain real archived measurements, but do not uniquely imply different recipes.

For independent numerical reproduction of the three principal models, the following are the selected reported weight percentages and component errors (each cell value/error) from the archived transcription:

| Spectrum | Fe | Cu | Ca | C |
|---|---|---|---|---|
| 1B | 3.34/.13 | .63/.09 | 3.78/.11 | 43.36/1.00 |
| 6B | 2.14/.10 | .61/.09 | 10.26/.22 | 49.84/.92 |
| 6C | 1.51/.08 | .36/.07 | 5.08/.12 | 47.62/.87 |
| 9B | 1.80/.10 | .64/.10 | 7.94/.19 | 37.08/1.12 |
| 9C | 1.89/.10 | .72/.10 | 5.47/.15 | 46.59/1.08 |
| 13B | 3.41/.11 | .46/.07 | 5.79/.13 | 38.67/.94 |
| 16A | 3.43/.13 | .71/.10 | 8.75/.20 | 33.19/1.10 |

```python
import numpy as np
from scipy.optimize import linprog
v=np.array([[3.34,.63,3.78,43.36],[2.14,.61,10.26,49.84],
 [1.51,.36,5.08,47.62],[1.80,.64,7.94,37.08],
 [1.89,.72,5.47,46.59],[3.41,.46,5.79,38.67],[3.43,.71,8.75,33.19]])
u=np.array([[.13,.09,.11,1.00],[.10,.09,.22,.92],
 [.08,.07,.12,.87],[.10,.10,.19,1.12],[.10,.10,.15,1.08],
 [.11,.07,.13,.94],[.13,.10,.20,1.10]])
sid=np.array([1,6,6,9,9,13,16])
core=np.arange(6)
def fit(i,j,z):
 X=v[np.ix_(i,j)]; U=u[np.ix_(i,j)]
 y=v[i,1]; e=u[i,1]
 return linprog(np.zeros(len(j)),A_ub=np.r_[np.maximum(X-z*U,0),-(X+z*U)],
 b_ub=np.r_[y+z*e,-np.maximum(y-z*e,0)],bounds=[(0,None)]*len(j),method='highs')
def minimum(i,j):
 lo,hi=0.,10.
 for _ in range(45):
  mid=(lo+hi)/2
  if fit(i,j,mid).success: hi=mid
  else: lo=mid
 return hi,fit(i,j,hi+1e-6).x
def required(i,j,q):
 X=v[np.ix_(i,j)]; U=u[np.ix_(i,j)]
 return max(abs(v[i,1]-X@q)/(u[i,1]+U@q))
for j in ([0],[0,2],[0,3]):
 z,q=minimum(core,j)
 print(round(z,6),round(required(np.array([6]),j,q),6))
 for s in (1,6,9,13):
  tr=core[sid[core]!=s]; te=core[sid[core]==s]
  print(s,round(required(te,j,minimum(tr,j)[1]),6))
```

Full alternative-proxy and coefficient-polygon controls were independently reproduced from the seven archived rows. Numerical coefficient selection may be solver-dependent. Acquire original spot-specific EDS scans, phase and background controls, matching measurement geometry, uncertainty/covariance, and independently localized writing regions. Different inks, support, transfer, manufacture and ageing remain competing explanations. No regional or workshop assignment. R6-02 remains open as a physical question; the new sulphate-capacity discovery has not yet received its separate scientific validation and is not admitted here.

## 17. The published radiocarbon mean includes all four solvent-treated leaves, despite an inconsistent exclusion sentence

[Hodgins, 17 February 2009, p. 3 and Table 2 (PDF p. 9)](https://www.voynich.nu/papers/Carbon_GH_2009.pdf) freshly inspected as rendered pages. The prose says the solvent-treated leaf 68 measurement was omitted, but its own weighted mean is 516 ± 18 BP. Enumerating every possible four-row selection using the stated inverse-variance method gives:

| Omitted row | Mean BP | Combined error BP |
|---|---:|---:|
| f68 without solvent extraction | 515.675169 | 17.734735 |
| f68 with solvent extraction | 499.756564 | 17.734735 |
| f47 | 511.053638 | 17.734735 |
| f26 | 508.999625 | 17.734735 |
| f8 | 514.500000 | 17.500000 |

Only omitting the untreated f68 row reproduces the published rounded mean. This supports a wording error rather than an arithmetic error in the published result. It does not recover actual laboratory processing logs or prove a common event for the four skins.

```python
from itertools import combinations
from math import sqrt
p=[('f8',490,37),('f26',514,35),('f47',506,35),
   ('f68 solvent',550,35),('f68 no solvent',488,35)]
for a in combinations(p,4):
 w=sum(1/s**2 for _,x,s in a)
 print([n for n,x,s in a],sum(x/s**2 for _,x,s in a)/w,sqrt(1/w))
```

The paired f68 preparation results also reproduce the earlier conditional isotope calculation: cleaned -22.4 per mille and fraction modern .9338 versus unextracted -21.4 and .9410. Under homogeneous-substrate, single-component mixing, a carbon-13-depleted added component cannot explain that direction of change even with ±0.1 per mille endpoint variation. This is not a measurement of the removed substance, and the distinct portions may not be homogeneous. No new calibrated age interval, contamination identity or inscription date is inferred. Preserve the source sentence, request existing original reduction/pretreatment records if legitimately accessible, and retain R3 material/chronology limitations. No fixed rules, model, dataset or canonical claim changes in this addendum.


## 18. Neither exclusive calcium phase explains copper within the tested bounds; a total-calcium model remains possible

3 December 2026. Base revision `935c3d5e51c25628a851169877932cf72a97bc14`. Discovery reports ZFD-DISC-20261203-2200ET and -2300ET were independently reproduced in the completed ZFD-VAL-20261203-2310ET report. Consolidation executed both exact embedded programs against the pinned archived numerical transcription (SHA-256 `c293f9f6d02deedaad19366fcc704cde90ba1212fa004b0a15be3d418b046495`); both recorded stdout streams matched. This supersedes the pending-validation statement in section 16 for the bounded calculations only; independent downstream audit and physical attribution remain open (R6-02/PROD-02).

[McCrone MA47613, Table I, PDF pp. 7–8](https://library.yale.edu/sites/default/files/2026-06/voynich_analysis.pdf#page=7), freshly inspected as two rendered pages, identifies sulphate and carbonate in specimens 6 and 13 and sulphate in specimen 9. It does not quantify phases at individual EDS spots. Sample 16 has no recorded photograph. The detailed source scans remain unavailable to this pass; the numbers are archived transcriptions, not new assays or newly verified raw spectra. Boyatzis, Velivasaki and Malea (2016), [Heritage Science 4:13](https://doi.org/10.1186/s40494-016-0083-4), experimentally observed calcium sulphate formation/migration on goat parchment during accelerated ageing (80 C/80% RH); their [erratum](https://doi.org/10.1186/s40494-016-0107-0) corrects sulphate vibration labels. This is an independently published possible mechanism, not evidence for a specific Voynich age or source.

Use the same six core spectra and four physical specimens as section 16; 16A is external. In addition to the Fe, Ca and Cu values/errors in section 16, the archived S values/errors (wt%) are 1B .58/.05, 6B 4.75/.12, 6C 4.58/.11, 9B 4.79/.13, 9C 1.62/.09, 13B 1.80/.07, 16A 3.11/.10. Define `a=32.06/40.078`, `g` as calcium mass percentage assigned to calcium sulphate, and a shared nonnegative residual sulphur/iron coefficient `q`. Under the restricted model `S=q*Fe+a*g`, `0<=g<=Ca`, each row gives an interval of compatible q from rectangular component bounds. Their intersection is empty at central values [0.341923,0.173653], narrow at z=1 [0.195164,0.196262], and wider at z=2 [0.062466,0.220779]. Minimum multiplier 0.993265727; a model with S proportional to Fe alone remains infeasible at 10. Normalized numerical witnesses with an anhydrous-sulphate oxygen budget were found at 1 and 2. Adding hypothetical K2SO4 as another possible sulphur carrier can accommodate the central values; that phase is not identified at 6C.

At the largest compatible q, the smallest required sulphate-associated Ca at 6C divided by the largest allowed Ca is 0.999580574 at z=1 and 0.937875350 at z=2. Thus a measured non-sulphate Ca fraction exceeding about 6.2125% at the same spot, with compatible uncertainty, would contradict this restricted z=2 model. This is a necessary conditional bound, not an observed phase proportion.

For joint Cu and S, assume `Cu=p*Fe+bg*g+bn*(Ca-g)` with nonnegative loadings. Elimination gives `Cu=A*Fe+B*Ca+T*S`, where `B=bn`, `T=(bg-bn)/a`, `A=p-q*T`. Relax phase capacity, normalization, and nonnegative p while retaining B>=0 and B+aT>=0. At fixed z, split signs of A and T; each sign branch is a linear feasibility problem using the interval extrema. An infeasible outer relaxation excludes the corresponding restricted model.

| Copper loading proxy | Minimum relaxed multiplier | Relaxation feasible at z=2 |
|---|---:|---|
| Sulphate-associated Ca only | 2.407629306 | No |
| Remaining Ca only | 2.100533506 | No |
| Total Ca (equal phase loadings) | 1.925279910 | Yes |
| Both phase loadings free | 1.485890440 | Yes |

These minima are numerical lower bounds on the more constrained joint fit, not confidence levels. A normalized joint witness with the reported elemental sum constrained to 100, nonnegative g, g<=Ca and the minimum oxygen requirement exists at z=2 for all six core spectra and external 16A at q=.063, p=.0856233390766, bg=bn=.0591069707677. The both-free search also selected equal phase loadings, not separately identified contributions. A selected coefficient/phase witness does not establish the actual composition. The earlier fixed-coefficient omitted-specimen failures in section 16 remain adverse.

Reduced reproducible outer-relaxation and sulphate-capacity calculation (Python 3, NumPy/SciPy; rows are Fe,S,Ca,Cu):

```python
import numpy as np
from scipy.optimize import linprog
V=np.array([[3.34,.58,3.78,.63],[2.14,4.75,10.26,.61],
 [1.51,4.58,5.08,.36],[1.80,4.79,7.94,.64],
 [1.89,1.62,5.47,.72],[3.41,1.80,5.79,.46]])
U=np.array([[.13,.05,.11,.09],[.10,.12,.22,.09],
 [.08,.11,.12,.07],[.10,.13,.19,.10],
 [.10,.09,.15,.10],[.11,.07,.13,.07]])
a=32.06/40.078
def bounds(z):
    return np.maximum(0,V-z*U), V+z*U
def qrange(z):
    l,h=bounds(z)
    return max(np.maximum(0,(l[:,1]-a*h[:,2])/h[:,0])),min(h[:,1]/l[:,0])
def outer(z,mode):
    l,h=bounds(z)
    for sa in (1,-1):
        for st in (1,-1):
            ub=[[0,-1,-a]]; rhs=[0]
            for x,y in zip(l,h):
                low=[x[0] if sa>0 else y[0],x[2],x[1] if st>0 else y[1]]
                high=[y[0] if sa>0 else x[0],y[2],y[1] if st>0 else x[1]]
                ub.extend([low,[-v for v in high]]); rhs.extend([y[3],-x[3]])
            eq={'gypsum':[[0,1,0]],'other':[[0,1,a]],'total':[[0,0,1]],'both':None}[mode]
            r=linprog([0,0,0],A_ub=ub,b_ub=rhs,A_eq=eq,
                b_eq=[0] if eq else None,
                bounds=[(0,None) if sa>0 else (None,0),(0,None),
                        (0,None) if st>0 else (None,0)],method='highs')
            if r.success: return True
    return False
for z in (0,1,2):
    lo,hi=qrange(z)
    print(z,lo,hi)
    if z:
        l,h=bounds(z)
        print('6C necessary fraction',max(0,l[2,1]-hi*h[2,0])/(a*h[2,2]))
for mode in ('gypsum','other','total','both'):
    lo,hi=0.,8.
    for _ in range(45):
        m=(lo+hi)/2
        if outer(m,mode): hi=m
        else: lo=m
    print(mode,hi,outer(2,mode))
```

The exact full normalized-witness programs and outputs are retained in the research archive. Require original spot-specific phase measurements, calibrated blanks, geometry, covariance and additional sulphur carriers before drawing chemical conclusions. No inferred recipe, supplier, date, region, or new independent sample count.

## 19. A handwriting pilot does not recover five stable groups, but the proposed within-page boundary deserves a controlled test

SCR-01. [Timm, Archetype: Voynich Palaeography, version 1, 1 March 2026](https://zenodo.org/records/18827108) is a selected annotation corpus (1,684 graphs, 203 images, eight section/hand labels, five allograph categories; project archive MD5 `9b19b4ebe0384bb78c440e64a23e90ff`, CC BY 4.0). These labels are not independent writer truth. [Davis (2020), Manuscript Studies 5(1), pp. 164–180, especially pp. 176–179 and note 16](https://doi.org/10.1353/mns.2020.0011) proposes a hand change after line 12 on f115r; the relevant article text was freshly checked in an accessible [copy](https://www.academia.edu/145376710/How_Many_Glyphs_and_How_Many_Scribes_Digital_Paleography_and_the_Voynich_Manuscript). The publisher DOI response was inaccessible in this pass. The exact image is Yale MS 408, image ID 1006274.

The original label-excluded pilot and the completed independent Validation replay retain 1,441 selected crops (1,479 mapped minus 38 rejected, 205 unmatched in the original annotations; 176 retained views). No duplicate exact crop hashes were reported in the replay. The primary two-class and three-class cohorts are 166 and 120 views. The source code forms within-view, class-conditioned feature means, retaining two deterministic disjoint crop halves; four feature families are encoder, normalized DCT/HOG geometry, morphological skeleton geometry and six nuisance measurements. PCA dimensions 3/5; fit diagonal-covariance Gaussian mixtures for k=1..8 (reg_covar=.001, five initializations), k-means with 15 initializations and seed 20261203, compare BIC and silhouette and within-view split stability. Labels excluded from fitting do not make this investigator-blind or a held-out writer experiment. Read the actual source code and saved native logs: initial 16 BIC choices are 10 one, 2 two, 3 three, 1 four, 0 five. All initial silhouette choices are two among k>=2; after nuisance residualization, 10/12 shape variants prefer one and 2/12 two by BIC. This bounded pilot does not demonstrate a five-component partition under these representations. Nor does it establish a single author, disprove rare writers, or reject a more appropriate handwriting model. Whole-view aggregates and selected samples are not people; known-writer calibration is absent. Independent Validation executed the original extraction and fits; Consolidation inspected code/logs and separately reproduced the following local test from verified frozen features rather than rerunning all image extraction.

Validation directly inspected the source f115r image (2584 x 3786, SHA-256 `6de34408de10afa401805534c691341824f0660e054d836f9be5e8620cb17668`) and reported annotation 851 (iin, originally HerbalB/H2, pixel bbox [1110,1037,1186,1082]) on line 14, beyond Davis's proposed boundary. This is a disagreement between an annotation and a published proposed boundary, not proof that either is wrong. Consolidation confirmed the published boundary in the article and reproduced the alternative comparison from the exact frozen data; fresh direct inspection of the native overlay was not available to this pass. Preserve both original labels and the location-based alternative.

Restrict to 22 selected iin/k glyphs on f115r, retaining original class counts; exclude three sh with no above-boundary comparison. In the alternate split change only annotation 851, iin counts 10/4 to 9/5, k stays 4/4. For each class centre its feature matrix, calculate squared centroid distance divided by mean centred squared norm, and sum across the two classes; standardize nuisance coordinates by within-class SD. Enumerate every fixed-size label allocation per class and count joint scores >= observed (tolerance 1e-10). This is a conditional descriptive permutation tail, not a calibrated p-value for writers.

| Feature | Original tail count / 70,070 | Line-defined tail count / 140,140 |
|---|---:|---:|
| Encoder | 29,822 (0.425603) | 30,880 (0.220351) |
| Geometry | 7,208 (0.102869) | 3,468 (0.024747) |
| Skeleton | 11,414 (0.162894) | 4,126 (0.029442) |
| Nuisance | 1,998 (0.028514) | 3,346 (0.023876) |

Denominators are choose(14,4)*choose(8,4) and choose(14,5)*choose(8,4). The independent local replay of the exact script, frozen features, witness list and label file regenerated the original JSON SHA-256 `35cd4c7d42b7fe5e71f206b6e62e7d19f81cd778716024d60e48b1de005f2dff`, Python 3.13.14, exit 0. Original feature archive SHA-256 `624c8772a1e79624d5ca150c405276fbe10b199c25c99af60011e62ef22846f2`; original script SHA-256 `7293c223fd6601f9e597ba9ca12a310d230686063673637941fdc95561e7c1b7`. The line split has stronger shape separation but nuisance separation of similar magnitude, and encoder separation remains weak. None of the four alternate descriptive tails meets .05/4; selection, spatial dependence and post-hoc comparison preclude interpreting that adjustment as a valid inferential test. One page cannot resolve writer identity. f57v is absent from this retained pilot, so its proposed differing hand remains untested. Test complete independently annotated lines and adjacent placebo boundaries, known same/different writers with matched tools/genre, rare-writer recovery, whole-leaf/bifolium-held-out evaluation and continuous-style alternatives. No language or writer-count claim, no private image/learner redistribution, no decoder, model or dataset change. SCR-01 remains open for independent audit.
