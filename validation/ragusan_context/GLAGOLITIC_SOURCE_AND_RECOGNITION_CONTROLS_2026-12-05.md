# Glagolitic source admission and historical-image recognition controls

5 December 2026. GLAG-01, companion to [handwriting and material controls](HANDWRITING_MATERIAL_AND_SOURCE_CONTROLS_2026-12-05.md). Independently reproduced source-registration and candidate-ranking diagnostics, not a qualified reader, Voynich decipherment, writer count, training admission or provenance assignment.

## 1. The dates of legal acts are not the dates of surviving handwriting

Stjepan Ivšić, prepared by Josip Bratulić, indices by Zoran Ladić, *Hrvatske glagoljične i ćirilične isprave iz zbirke Stjepana Ivšića 1100.–1527.*, Acta Croatica I, HAZU, Zagreb 2017, ISBN 978-953-347-103-7 ([institutional edition](https://dizbi.hazu.hr/d17b118n/main/r/oe/k1i/roek1iz726ar.pdf), [accessible text copy](https://www.academia.edu/36933013/ACTA_CROATICA_HRVATSKI_SPOMENICI)). Validation 0110 and Audit 0145 checked source descriptions; Consolidation freshly inspected accessible edition text for entries 4, 5 and 10; institutional edition rendering unavailable here. Classify physical witnesses, not the dates of transactions: early c.1250–1350, bridge 1351–1400, later/copy controls separately.

| Act | Surviving witness | Disposition |
|---|---|---|
| Novi–Bribir, 15 Oct 1309 | Original parchment, 20 x 11 cm, HAZU; entry 3 pp.13–15 | Early candidate, separate image unrecovered |
| Novi–Ledenice, 1309 | Original or contemporary copy; HAZU GL I-1, entry 4 pp.16–17 | Provisional early candidate; exact writing date/native original scan unresolved |
| Dobrinj, 1100 | Original lost; 1724 translation through Latin, entry 1 | Exclude as medieval original |
| Vinodol Law, 1288 | Later manuscript NSK R 4080 | Exclude from both early strata |
| Dobrinj, 8 Nov 1321 | Fifteenth-century parchment copy; entry 5 p.18, younger graphical and linguistic traits | Exclude as 1321 hand |
| Dobrinj, 12 Mar 1379 | Eighteenth-century copies, entry 10 pp.28ff; original lost | Exclude as 1379 hand |

The [photographic catalogue](https://www.croatianhistory.net/etf/acta.html) explicitly joins GL I-1 to Ledenice/Žlemišalj, pp.16–17, listing Bribir separately. Do not attach its photo to entry 3. Keep related 1309 documents grouped conservatively until independent manuscript/hand assignments are justified. Two images of one witness are not independent handwriting evidence. Entry 3 apparatus notes 2 and 4 document a supralinear letter and competing readings of an abbreviation; preserve literal marks and diplomatic text separately from expansions, never assign unwritten expanded letters to pixels.

For R 4080 the [NSK catalogue, PDF p.9](https://nsk.hr/wp-content/uploads/2025/02/Zbirka-rukopisa-i-starih-knjiga-Nacionalne-i-sveucilisne-knjiznice-u-Zagrebu_uz-130.-obljetnicu-osnutka.pdf#page=9) says sixteenth century; [municipality](https://novi-vinodolski.hr/vinodolski-zakon/) and [Croatian Encyclopedia](https://enciklopedija.hr/clanak/vinodolski-zakon) differ on its half-century. Karbić and Karbić, ed. Rady, *The Laws and Customs of Medieval Croatia and Slavonia*, UCL SSEES 2013, §3.2 printed p.55 ([rendered source](https://discovery.ucl.ac.uk/id/eprint/1469335/1/The%20Laws%20of%20Croatia.pdf#page=55)), date the same shelfmark to the fifteenth or early sixteenth century. Consolidation inspected the rendered UCL page and indexed NSK catalogue text. Exact dating unresolved; all alternatives exclude both early strata. The wider interval proposed by Validation awaits Audit (GLAG-01-A03); no exact date assigned.

## 2. Independent prototype replay succeeds, but wrong candidates outrank correct ones

Discovery 0100, Audit 0145 and Validation 0210 used the 640 x 873 [GL I-1 derivative photograph](https://www.croatianhistory.net/glagoljica/edu/acta/acta1309novogradci640.jpg), SHA-256 c89250a4ce246a2604c9ba40195fcef239d905439b87858c9c0b8aabf15f6ab3, not a verified native archival scan. Rights unverified. Three experimental normalized-word prototype labels meju, kneza, Fedriga use investigator-proposed image regions and published textual edition. Frozen checkpoint SHA-256 f9948d1851a07e38c1e38fc7ce4dc37827c07f5e746363c6234523389c45b060, portable v0.3.1 SHA-256 f74f402bb4bf46e68892e73292e32dfc5d010aa455f57604c8c1e536104ecd61; body-only 128 and context 2308 coordinates are two modes of one encoder, not independently trained models. Native independent replays used Python 3.13.14, Torch 2.12.1 CPU, OpenCV 4.13.0, NumPy 2.5.0. No weight retraining, sequence reader or separate coordinate/Jaccard comparator test on these words.

Audit and Validation independently executed the original learning script in isolated workspaces: 8/8 original ranked lists and 2/2 restart comparisons reproduced exactly. Native source archive 2,373,899 bytes SHA-256 9e621f2e073a9bf8db4de9b1d07fdd7025fc3fff385562b9b62ba84e652795ee; 33/33 manifested payloads verified by both. This establishes computational repeatability, not label truth.

Audit then tested three complete unsupported proposed word identities. Validation independently reproduced all ten baseline rank lists and evaluation output. Coordinates XYWH on the exact source derivative; normalized identities provisional, not adjudicated diplomatic readings.

| Region | Proposed identity | XYWH | Context nearest | Body nearest | Nearest label in both |
|---|---|---|---:|---:|---|
| m2 | meju | 186,74,43,24 | .06394916108784483 | .0609354080090907 | meju |
| m3 | meju | 380,71,43,25 | .08551195393938975 | .10115323071811311 | meju |
| u1 | dvornik | 90,72,84,29 | .04265589973538966 | .03073370680082288 | Fedriga |
| u2 | Novograci | 238,72,123,27 | .05078910985771334 | .0669677128969749 | Fedriga |
| u3 | Ledinicami | 428,71,135,28 | .073271406647031 | .10290554088542714 | Fedriga |

All five complete-word queries remained review-only: 2/2 known repetitions rank correctly, 3/3 unsupported words rank incorrectly in both modes, zero explicit acceptance receipts. Exclude the training self-match and incomplete line-ending fragment from the full-word denominator; the original test had two known repetitions and zero complete unknown words. Retain fragment as a separate adverse case. No automatic false reading was accepted. Five selected regions on one physical witness, no calibrated historical accuracy, CER/WER or separate-manuscript holdout.

Reproducible distance-only counterexample:

```python
known=[(.06394916108784483,.0609354080090907),
       (.08551195393938975,.10115323071811311)]
unknown=(.04265589973538966,.03073370680082288)
assert all(all(a<b for a,b in zip(unknown,k)) for k in known)
```

Any acceptance set downward-closed in the two distances that accepts either known pair must also accept the unsupported pair. Agreement alone does not distinguish them. This refutes sufficiency of this specific monotone gate on provisional controls, not every classifier or recognition method. Do not fit and evaluate a gate on these same words and call it blind.

GLAG-01-A01/A02 are response-ready, not closed. Original manifest's published-dataset/reviewed labels overstate provenance: published textual edition is independent, image joins are investigator proposals. Preserve original and correction separately. Zero qualified pixel-label admissions. Validation independently reproduced the six-source gate, 8/8 assertions and zero admissions; the new perturbation extension and proposed wider date envelope await further Audit disposition. The 1393 bridge experiment remains outside this publication pending independent review.

Next: authenticate native source pixels and rights; independently adjudicate glyph, word and mark boundaries without seeing rankings, preserve competing readings, hold out separate manuscript/hand groups, preregister known/unsupported coverage and acceptance error, test separate geometric comparator. No inference of fatigue, intoxication, actual scribe count, geographical origin or Voynich reading. Preserve earlier PAL/SCR/PROD controls. No canonical decoder/map/model/data changes, no redistribution of images, checkpoints or private source archives.

Source receipts (completed UTC 5 December 2026): Discovery 0100 7f691fab-caf0-8321-8413-895a29870719 (06:16:21.355537); Validation 0110 b6dc990a-5a48-832b-848e-30341b2391b8 (06:23:00.252618); Audit 0145 8ec68a48-1b6c-8324-b882-662503140b0b (07:00:21.263323); Validation 0210 e7639c1e-7270-8322-9d5c-04dc55d99ee3 (07:26:51.252483). Audit companion SHA-256 6d6741ad68cd39cf88cfd40c56d347bce2cb15b551f9a743aa89289bf6f84ae3; Validation companion SHA-256 06e74873a2eec600872eaf9fad4b5f7f9e76108ce619b968a5f9a8899e2d5326. Consolidation replayed archived numerical evaluation and source-gate scripts with exact output matches, not a fresh native model execution.


## 3. Ninety repeated queries confirm the same wrong rankings; three audit corrections are accepted

5 December 2026. Validation 0210 (run e7639c1e-7270-8322-9d5c-04dc55d99ee3, completed 07:26:51.252483 UTC) and Audit 0245 (8372474c-9d40-832f-99b0-eaa770ff2f75, completed 08:00:11.703409 UTC). The latter independently executed the original native learner and perturbation script, reproducing the full 90-call result JSON byte-for-byte, SHA-256 b7abdfcf6cb5c5908db0c1f7388cda69710ab616c0128092d29377acaf78aaa1. Script SHA-256 a859d6a6b5d71942f10b8618eb9f11ee9c4548b038e91fb6bb70c856eac6e99b. Consolidation replayed the archived analyze.py against the original numeric result and obtained exact matching output. No new weight training. Source, checkpoint, native runtime and five provisional full-word regions are those in section 2.

For each of the five regions, evaluate the fixed memory at the original rectangle, translations left/right/up/down by 2 px, expansion and contraction of each edge by 2 px. Move body and context together, with 3 px context padding; two modes per condition. Four further context-only translations per region at fixed original body. Empty mark boxes are an explicit experimental convention, not evidence that no marks exist. No threshold learned from these queries.

| Mode | Known-word forced top rank correct | Unsupported-word forced top rank incorrect | Review-only |
|---|---:|---:|---:|
| Body, seven conditions | 14/14 | 21/21 | 35/35 |
| Context, seven conditions | 14/14 | 21/21 | 35/35 |
| Context-only translations | 8/8 | 12/12 | 20/20 |

All 35 paired body/context results agree; all 54 unsupported forced ranks are Fedriga. These are dependent queries of five regions of one witness, not 90 independent words or estimates of historical accuracy. The wrong u1 top candidate is closer than both correct known candidates in both modes under every one of the seven matched body/context conditions. Even replacing each region's distances by its worst observed distance leaves the following dominance:

```python
known=[(.1385320034473363,.13856503654357671),
       (.16344273276656773,.10871206301544255)]
unknown=(.05634875833000508,.07008340929167768)
assert all(all(a<b for a,b in zip(unknown,k)) for k in known)
assert 5*7*2+5*4==90
```

This rules out the sufficiency of a downward-closed gate using only those two worst-case distances on these selected provisional controls. It is not a rejection of other features or classifiers. All results require review; no automatic false reading accepted.

Audit 0245 expressly accepts GLAG-01-A01 (full-word denominator), A02 (corrected provenance overlay; no qualified admissions), and A03 (conservative 1401–1600 physical-date envelope for R 4080). These scoped dispositions supersede the earlier pending statements in sections 1–2. Neither exact palaeographic dating nor independent glyph/word-label truth is established. The composition date 1288 stays distinct; R 4080 remains excluded from both early and bridge strata. No change to canonical map or decoder.

## 4. A 1393 bridge witness exposes photographic and registration sensitivity, not physical ink change

Discovery 0200 (33dda37e-d9c8-832c-82d0-db737fd3a2ac, completed 07:21:57.275897 UTC), Audit 0245 and Validation 0310 (4085c3af-da30-832d-93f7-d265688b935c, completed 08:17:28.742114 UTC). The original Glagolitic parchment, 35 x 12 cm, dated 15 August 1393, HAZU, is described in Ivšić/Bratulić/Ladić 2017, item 13 printed pp.34ff ([institutional edition p.73](https://dizbi.hazu.hr/d17b118n/main/r/oe/k1i/roek1iz726ar.pdf#page=73)). The physical witness is in the 1351–1400 bridge stratum, not the primary 1250–1350 cohort. Validation consulted indexed edition text and identified the Lika rather than Herzegovinian Počitelj context ([Meric 1986, Filologija 14, pp.9–18](https://hrcak.srce.hr/file/271291#page=2)). Geitler's [1883 facsimile, PDF p.255](https://archive.org/download/diealbanesische00geit/diealbanesische00geit.pdf#page=255) is a photograph published long after the act, not a modern direct calibrated scan. Audit and Validation inspected archived photographic pixels and registration; fresh web PDF rendering was unavailable. No rights to redistribute raw pixels established. This is a distinct physical witness from GL I-1, not a proven distinct hand.

Native experiment archive SHA-256 8cacfdac8c3155bbf1ecb05b023ddc8a97a2512e5598ac3c36214f50aa08958b, 36,233,671 bytes; Audit and Validation independently checked 32/32 manifest payloads. The 4422 x 3309 decoded JP2 PNG hash is f5c77bd498409d50025329a1b845f581cdfc2f7e66b8ca4cef1865ccc27c0123; PDF composite hash 6447dfaa613060009fe5b40c12c954bd17b2717276ccd9bd2021cdc9544cd356. Same plate, different digital representations. The seven provisional normalized word regions below use full-page half-open XYWH. The critical edition supplies candidate text order; the pixel joins, diplomatic labels and actual marks remain unadjudicated.

| Region | Proposed identity | XYWH |
|---|---|---|
| b1 | Mi | 490,343,134,90 |
| b2 | Tomaš | 632,341,225,105 |
| b3 | i | 863,405,47,32 |
| b4 | Butko | 913,351,149,102 |
| b5 | krbavski | 1061,360,296,98 |
| b6 | lički | 1370,371,185,92 |
| b7 | buški | 1566,372,163,90 |

b2 intersects damage and b6 includes adjacent strokes. Audit independently replayed original bridge_test.py (output SHA-256 95f2105a515eb40b71e812b426b95797b2816f46832554b6b94cf83476dd3b84). Validation independently implemented native replay in isolated temporary copies: 14 frozen-memory and 42 provisional ranking lists match exactly (maximum distance discrepancy zero), 2/2 restart comparisons. Runtime Python 3.13.14, Torch 2.12.1 CPU, OpenCV 4.13.0, NumPy 2.5.0. Same checkpoint as section 2. Frozen old vocabulary forces incorrect candidates for all 14 calls; 6/7 paired agreements, review-only. New isolated provisional b1/b4/b7 stores give 12/12 correct transformed-duplicate ranks on PDF and +1 px views, plus self matches, not independent repetitions. The 24 forced ranks on unsupported regions in the new stores are wrong. The b3 candidate changes with rendering/shift. No qualified label admissions, no weights changed, no reader accuracy or person-count inference. The exact native replay is independently accepted as computational evidence in Audit 0245 and reproduced in Validation 0310; Consolidation inspected numeric receipts and verified their consistency, not a fresh native pixel/model execution.

### Threshold reversal and overlapping crops are measured limitations (GLAG-01-A04/A05 remain open)

Audit detected a misleading generalization of the threshold-100 coverage result and a crop-independence defect. Validation independently recomputed 7 rectangles x 8 thresholds x 49 shifts (dx,dy=-3..3), matching all 56 archived count/extrema rows exactly. For encoded RGB use integer luma 2126R+7152G+722B and dark iff strictly below 10000t. In b3 (1504 pixels):

| t | JP2 count | PDF count | Relative difference | Absolute difference (percentage points) | Shifted count difference range |
|---:|---:|---:|---:|---:|---:|
|100|180|258|+43.3333%|+5.18617|+41..+79|
|140|292|280|-4.1096%|-0.79787|-44..+13|
|160|356|280|-21.3483%|-5.05319|-108..-51|
|180|534|280|-47.5655%|-16.8883|-286..-229|

At t=100 all seven nominal differences are positive; six stay positive under every shift. At t=160 all seven are negative under every shift. No general sign across thresholds. Audit reported local correlation maximized at zero shift; Validation did not independently recompute that correlation. This is encoded image sensitivity, not calibrated reflectance, ink quantity or condition of a historical person. Physical registration and source quality remain unresolved.

Audit and Validation independently verify b4/b5 share 93 body pixels and 693 context pixels with 3 px padding per edge. Validation also counted respectively 3/4 and 27/37 shared dark pixels in the JP2/PDF images at threshold 100; b3/b4 share 114 context pixels with zero dark pixels in either. Geometry can be reproduced without the source images:

```python
def overlap(a,b,p=0):
    x,y,w,h=a; X,Y,W,H=b
    return max(0,min(x+w+p,X+W+p)-max(x-p,X-p))*max(0,min(y+h+p,Y+H+p)-max(y-p,Y-p))
b3=(863,405,47,32); b4=(913,351,149,102); b5=(1061,360,296,98)
assert overlap(b4,b5)==93
assert overlap(b4,b5,3)==693
assert overlap(b3,b4,3)==114
assert overlap((0,0,1,1),(1,0,1,1))==0
```

Preserve original coordinates and explicitly disallow independent-crop evidence or data leakage claims of independence; no invented replacement boxes. These source-bound negative controls were independently measured by Audit and Validation; A04/A05 corrections are response-ready, not formally closed. Audit must recheck the specific response, and independent blind boundary adjudication and disjoint source-group holdouts remain required. Additional equal-count mask and histogram-correction tests from Validation 0310 remain pending Audit review; the later Bribir experiment likewise awaits independent review. No raw images, private archives, checkpoints, training records or canonical changes are published here.


## 5. Equal dark-pixel counts do not preserve the same selected pixels; the threshold and overlap corrections are accepted

5 December 2026. The completed independent Audit 0345 (run `e5f6b9aa-cbec-8326-acdd-0a607c59ff83`, result created 09:00:35.512061 UTC, completed 09:00:36.073053 UTC) independently rechecked the original 1393 source pair in section 4, and expressly accepts GLAG-01-A04 (threshold-specific direction) and GLAG-01-A05 (overlap and dependence). This supersedes the prior pending dispositions for those two corrections, not the unresolved word-boundary, mark, historical-hand or source qualification. The recorded 2,744 comparisons and 56 count/extrema rows reproduce; original coordinate overlaps and adverse fixtures remain preserved.

Validation 0310 (run `4085c3af-da30-832d-93f7-d265688b935c`, completed 08:17:28.742114 UTC) additionally selected the same number of darkest pixels in each registered region of the two digital representations. Audit independently reproduced all seven count/intersection rows on the original decoded images. In each region let k be the number of JP2 pixels below encoded luma threshold 100. Select the k lowest-luma coordinates of each image within that rectangle, retaining its original registered coordinate frame. The cutoffs are unique in all fourteen region-image pairs. With A and B the resulting equal-cardinality sets, the fraction of original selected positions lost is (k-|A intersect B|)/k, and Jaccard overlap is |A intersect B|/(2k-|A intersect B|). This compares digital pixel selections, not verified handwriting strokes or physical ink.

| Region | k in each image | Shared positions | Original positions replaced |
|---|---:|---:|---:|
| b1 | 2020 | 1782 | 238 |
| b2 | 6576 | 6001 | 575 |
| b3 | 180 | 138 | 42 |
| b4 | 2523 | 2227 | 296 |
| b5 | 3909 | 3648 | 261 |
| b6 | 3499 | 3236 | 263 |
| b7 | 2454 | 2387 | 67 |

```python
pairs=[(2020,1782),(6576,6001),(180,138),(2523,2227),
       (3909,3648),(3499,3236),(2454,2387)]
assert max((k-s)/k for k,s in pairs)==42/180
assert 2*(180-138)==84
assert abs(138/(360-138)-0.6216216216216216)<1e-12
```

In b3, 23.3333% of the original selected positions are replaced (84 positions in the symmetric difference; Jaccard 0.621622). Strictly increasing global brightness transforms preserve this pixel ordering and cannot fix these rank-mask differences at fixed registration. This does not exclude spatially varying corrections, improved registration or improved acquisition. All seven regions derive from the same historical plate and are not independent historical samples.

The original leave-group-out histogram-matching correction likewise remains rejected: Audit 0345 accepts the qualitative negative result within this fixed image comparison. Validation 0310 fitted 101 quantiles with duplicate knots averaged and monotone linear interpolation, using groups b1, b2, (b3,b4,b5), b6, b7 so overlapping regions were withheld together. The initial fit increased unweighted mean absolute encoded luminance error from 12.335253 to 14.146585 and worsened every region; identity-image controls passed. A07 separately identifies duplicate training-coordinate weighting in four folds, not training/test leakage. Corrected set-union fitting has been independently executed by Validation 0410 (run `55217b0f-99e8-8324-a679-77ba5de63c72`, completed 09:22:57.620626 UTC); the specific corrected metric and A07 acceptance remain pending further Audit. Neither correction is installed. No general conclusion about physical ink, degradation mechanism or restoration methods.

## 6. The recovered 1309 Bribir facsimile confirms a cross-document visual-ranking failure

Discovery 0300 (run `6f219376-aa4c-8323-8a0e-76c77d284f6d`, completed 08:18:11.456698 UTC), independent Audit 0345 and Validation 0410 both inspected and replayed the native Bribir experiment. This supplies the independent Validation of the forward ranking lists requested in Audit 0345. Publish only the source recovery and reproducible forward-ranking observations; exact-form label repair A06, new reverse-direction experiment and the new rectangle-only baseline remain response-ready or pending Audit, not admitted historical readings.

The 15 October 1309 original parchment, approximately 20 x 11 cm, is described in Ivšić/Bratulić/Ladić 2017, *Acta Croatica I*, item 3 pp.13–15 ([institutional edition](https://dizbi.hazu.hr/d17b118n/main/r/oe/k1i/roek1iz726ar.pdf#page=52)). It is distinct from Novi–Ledenice GL I-1, an original or contemporary copy. Both fall within the primary 1250–1350 witness stratum subject to the stated physical-date qualification. Treat them as related-document controls; named notaries do not establish independent known-hand ground truth. The recovered image is Jagić's 1911 plate XXII no.57 (printed transcription p.247 item57), not a calibrated direct scan of the original parchment. [National Library catalogue](https://glagoljica.hr/?eizvori=i&id=577821), URN urn:nbn:hr:238:116812, shelfmark 1.975sv3 refers to the book, not the parchment. Catalogue marks the 1911 book public domain; this does not establish rights for other images. [IIIF image, 1616 x 2000](https://digitalna-iiif.nsk.hr/iiif/2/edb6zs2a%2Fpart%2Fr%2F9a%2Fjmc%2Fr9ajmcdv5b1r.jpg/full/full/0/default.jpg), SHA-256 `526fba814ed1d5d2f901d52c99f4499e13bcdea984285056e4d5795c08fa321d`; printed p.247 image SHA-256 `777b6d34630de3f6e37b8b9ebdd3fa7d796088ea89a81895286c92acd7bb4932`. Exact physical parchment shelfmark and independently adjudicated pixel-to-word boundaries remain missing. No image or private learner archive redistributed.

Frozen native v3 experiment ZIP SHA-256 `1862bd49c8a1eb9ce843c6a3200524f0f320f46c63eb34921acf30073378b1e5`, script SHA-256 `85023bf21b1e8eed4ba62cd3b4bf4925efc5ddbf3bdc5e4ed5d39533b392a31a`, original result SHA-256 `5ede843d428f8ff8f60ec0f0faa4a37ff39cb36d9065bbd0a3fdda964ea33653`. Original fixed v0.3.1 checkpoint SHA-256 `f9948d1851a07e38c1e38fc7ce4dc37827c07f5e746363c6234523389c45b060`, Python 3.13.14, Torch 2.12.1 CPU, OpenCV 4.13.0, NumPy 2.5.0. Audit independently reproduced all 18 frozen rank lists and 12 local comparison lists (maximum discrepancy 1.11e-16 body, zero context); Validation separately reproduced all 30 lists, with exact reported distances, using the unchanged v1 gallery. Consolidation verified both immutable report and numeric-companion payloads and replayed the archived numerical summary, not the private native image/model execution.

| Provisional region | Half-open XYWH | Nearest body at base | Nearest context at base |
|---|---|---|---|
| mL2, line 2, meju | 455,1174,78,38 | kneza, .11043076199405544 | kneza, .06536941659904102 |
| uL2, line 2, Bribirami | 548,1159,178,52 | Fedriga, .008545888619276631 | Fedriga, .013033103149057444 |
| mL3, line 3, vowel variant | 681,1214,100,45 | kneza, .06945310313682973 | kneza, .04530813098979288 |

Both body/context modes share the encoder. Three horizontal shifts 0,-2,+2 and two modes per region, 18 dependent queries, all review-only. In all six tests of mL2 the expected provisional meju is not first; in all six uL2 tests the unsupported name ranks incorrectly and scores closer than mL2. Count mL3 separately rather than as a confirmed exact-form match. Audit additionally varied base context padding 0,3,5 and all nine rankings remained the same. The first discovery pad3 geometry guard failed before queries (153 context overlap pixels between uL2/mL3); pad1 at base had zero pairwise body and context overlap. This does not make regions or shifted calls independent. The two local stored prototypes and held-out mL3 retrieve a related visual form, not verified exact diplomatic reading; the editions distinguish meju and mêju and the structured-label correction A06 is pending formal Audit of Validation's response. No qualified historical admissions, automatic acceptance, retraining, writer count, actual linguistic reading or geographical conclusion. Hold the new Pazin witness and reverse comparison for their own independent reviews. Obtain independently adjudicated glyph/mark/word joins and shape-matched unrelated manuscript controls with unknown refusal and coverage; compare a separate geometric representation. No change to canonical map, model or dataset.


## 7. Exact spelling and deduplicated photographic controls are accepted; the reverse charter rankings add no demonstrated value over rectangle proportions

5 December 2026. Validation 0410 (run `55217b0f-99e8-8324-a679-77ba5de63c72`, completed 09:22:57.620626 UTC) independently executed the corrective tests. Audit 0445 (run `9f100047-7054-8331-b31f-77b6eb60b6fb`, completed 09:57:52.644857 UTC) explicitly accepts GLAG-01-A06 and A07 within their measured scopes and independently reproduces the reverse-ranking adverse control. This addendum supersedes only the pending dispositions in §§5–6, retaining the original experimental records.

**A06, exact-form scoring:** retain the distinct source-edition candidates `meju` and `mêju` (Unicode NFC, including canonically equivalent decomposed accents). Do not silently strip diacritics or substitute expanded or normalized readings for diplomatic identity. On the local Bribir test, the original collapsed labels give 4/4 supported held-out ranks; the corrected exact-form score has no eligible supported held-out queries (0/0, undefined accuracy), 0/4 exact matches for the unsupported variant, and 4/4 related visual retrieval. Stored self and transformed controls remain 4/4 each. The reciprocal comparison also has 0/4 exact matches. This is an accepted scoring correction conditional on the published textual readings and proposed image joins, not independent grapheme adjudication. Keep the original source labels and the corrected overlay separately.

**A07, photographic normalization:** keep the seven regions and the five held-out groups b1, b2, (b3,b4,b5), b6, b7 from §5; use the Boolean union of training-pixel coordinates rather than concatenated overlapping rectangles to fit the 101-quantile map. Duplicate knots are averaged and monotone linear interpolation is applied. Validation and Audit independently reproduced the seven corrected regional results. Before/after encoded-luminance mean absolute errors are:

| Region | Before | After deduplicated fit |
|---|---:|---:|
| b1 | 12.0300902322 | 13.5246903877 |
| b2 | 13.9567041270 | 17.2087953618 |
| b3 | 12.4615308511 | 13.8753019819 |
| b4 | 10.6551410844 | 11.1334603966 |
| b5 | 9.7118776820 | 10.5686610971 |
| b6 | 15.2345658989 | 17.5046789391 |
| b7 | 12.2968642672 | 15.2409735862 |

The unweighted regional mean changes from 12.33525344896383 to 14.15093739291878 (+14.71947010628687%); all seven worsen. The prior 14.146585 after-value is superseded by this deduplicated calculation, not deleted. No map is installed and no general image-restoration impossibility or physical ink measurement follows. Source is the same 1393 photographic pair in §4; overlapping regions remain dependent.

**Reverse charter ranking:** using Bribir gallery prototypes mL2 (78×38, provisional meju) and uL2 (178×52, provisional Bribirami), eight provisional Ledenice regions, x shifts 0, −2, +2, body and context modes, the frozen learner gives 18/18 expected familiar candidate ranks across three regions and 30/30 incorrect forced ranks on five unsupported regions; zero automatic admissions. Define the rectangle-only prediction as the gallery ID minimizing `abs(log(((wq+2p)/(hq+2p))/((wg+2p)/(hg+2p))))`, where p=0 for body, p=1 for context. This baseline reproduces all 48 ranks without using the pixels. Every unsupported nearest distance is smaller than every familiar nearest distance in each mode (135/135 comparisons per mode): body max unsupported .11944205347267323 versus min familiar .12850734380607665; context .07129137386690187 versus .0974021055021771. A monotone lower-distance acceptance gate cannot retain a familiar call while rejecting all unsupported calls on this cohort. Modes and shifts are dependent, labels provisional, and gallery and document both change in the reverse test. No intrinsic directional asymmetry, general accuracy or universal gate-impossibility claim. Audit independently executed the native experiment and the exact archived numerical check; Consolidation separately replayed the recorded ranking and exact-form scoring scripts byte-for-byte. Source identities and rights remain as in §§2 and 6.

## 8. An early-fourteenth-century reused parchment confirms geometric sensitivity without establishing a reading or paint date

Discovery 0400 (run `0c245e93-2048-832e-a4ec-81db9f882477`, completed 09:14:02.405715 UTC), Audit 0445 above, and Validation 0510 (run `8d7d5087-e550-8331-81da-21cd3902aaf3`, completed 10:19:52.140611 UTC). The independent reviews reproduce the bounded computational and source observations; GLAG-01-A08 evaluation repair remains response-ready, not formally closed. New sequence-destruction and blank-crop controls from Validation 0510 are not admitted in this publication pending separate Audit.

Source: Anica Nazor, 2010, *Još glagoljskih Pazinskih fragmenata iz početka XIV. stoljeća*, Slovo 60, 575–608, [scholarly edition](https://hrcak.srce.hr/en/65885), [PDF](https://hrcak.srce.hr/file/98563), especially pp. 576–579, 584–585 and plates pp. 595–596. Audit and Validation inspected the printed pages and photographs. Fragment A is the upper part of the leaf associated with HAZU Fragm. glag.90g, with 90h continuation; group related codex fragments, do not count them as independent manuscript families. The source dates the formal angular book script to the early fourteenth century, not a colophon-proven exact year or an established place of writing. The front is reported red-coated; its reuse as a cover for Opus aureum printed in Venice in 1585 cannot predate that printing. This does not date the red coating or assign the medieval parchment's origin. Photographs credited to Kristijan Crnković; no permission to redistribute raw source images is asserted. The original edition distinguishes editorial expansions and supplied text from visible glyphs.

Audit independently rechecked native JPEGs fig1 (1382×876, SHA-256 `ad64d69c1e026a7490cb6806d0b8028ad5f1966bdb0b38ddb3916563dd3c483b`) and fig2 (1382×878, `1e03cb66d443077448bfd1d8ac5760be16661f43c0fa005d67951a4abed6a367`), extracted from the edition PDF SHA-256 `8900b8e4a19bd15cea9b343d98a88b7114cb4a376135e7b40b8f6696132b3cd8`. These are embedded historical photographs, not calibrated archival scans. On each half-open central box [250,200,900,560] (x,y,w,h), R−G≥40 counts are 344649 and 1139 of 504000 pixels (68.3827381% and .2259921%); encoded luminance below 100, computed as 2126R+7152G+722B < 1000000, counts 261224 and 95815 (51.8301587% and 19.0109127%). Different faces, writing, damage and photographic processing confound the difference. No inference of concentration, pigment identity, coating time or Voynich chemistry.

Provisional word-region boxes on fig2 (half-open x,y,w,h), c7 [385,378,172,47], c10 [382,518,193,47], d7 [780,387,166,43], d10 [1018,524,103,42], d5 [780,305,24,30]. Published line readings support candidate c7/c10 znameniê, d7 Pilatu, d10 Pilat, d5 i; exact visible word and mark boundaries remain investigator-proposed. Gallery c7,d7,d5. Use frozen v0.3.1 checkpoint SHA-256 `f9948d1851a07e38c1e38fc7ce4dc37827c07f5e746363c6234523389c45b060`, Python 3.13.14, Torch 2.12.1 CPU, OpenCV 4.13.0, NumPy 2.5.0. Native archive v0004 SHA-256 `608e871d045182b18a33400734c01381f706435b4ea5f5db8f5a174014d30925`, 24/24 payload hashes checked by both independent roles. Validation reproduced 10/10 frozen query lists and statuses, 30/30 local shifted lists (x shifts 0,−1,+1, two modes), two persisted-memory restart rankings, and 10/10 unchanged-size full-list controls. Audit independently reproduced the 30 local lists and exact distances. The nearest labels for the five regions respectively are c7,d7,d7,c7,d5 in both modes and all shifts. Of 30 local calls, 18 are stored-region controls and 12 held-out calls of two actual regions; the supported c10 fails 6/6 and unsupported exact form d10 fails 6/6. Zero automatic acceptances. The rectangle-only baseline in §7 agrees 30/30, including 12/12 held-out. Across this and the reverse charter test the baseline agrees 78/78 (60 held-out calls, ten distinct underlying held-out regions; 18 stored-region controls), not 78 independent words.

Audit's further horizontal bilinear resampling intervention retained the gallery, original word height and one-pixel context. Widths 193,181,172,38 at height 47 for c10 give both modes respectively Pilatu, Pilatu, znameniê, i. The 193→172 change is −10.880829%, while the source letters remain the same and their sampled shapes and spacing change. The 34 original/transformed calls agree with the fixed rectangle baseline 27/34 (15/16 held-out); seven disagreements prevent equating the encoder to a pure rectangle algorithm. The two correct held-out transformed calls also match the baseline. Independent Validation reproduced the intervention and three scorer adverse/regression controls; Consolidation replayed the archived geometry scoring output byte-identically. These are bounded diagnostic results, not evidence of reading accuracy. A08 still requires formal independent Audit disposition of the response, and prospective shape-matched contrasting letters, independently adjudicated boundaries, disjoint manuscript-family holdouts and calibrated unknown refusal with coverage. No qualified historical training labels or new decipherment are admitted; no canonical model, weights, map or dataset change.
