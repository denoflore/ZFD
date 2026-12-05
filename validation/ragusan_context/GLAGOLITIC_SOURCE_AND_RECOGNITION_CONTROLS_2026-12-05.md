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
