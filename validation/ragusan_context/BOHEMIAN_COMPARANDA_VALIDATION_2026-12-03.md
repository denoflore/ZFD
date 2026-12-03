# Bohemian comparanda: immediate scientific validation

3 December 2026. Manual immediate validation requested by the project owner. Predecessor: `ZFD-DISC-20261203-11`, completed discovery run `cdc15d4b-3840-832a-87fd-7ebc7d0997af` at 10:07:57 Eastern. The accessible recorded result is truncated. This report validates its visible manuscript, numbering and lexical claims against original sources; it does not certify unseen portions of that result. The previous scheduled validation completed before this discovery and had not consumed it.

The historical comparison objects and the conditional calculations are supported. They do not establish a new Voynich reading, identify its language, or locate its production. Existing admission gates and decipherment rules remain unchanged.

## 1. Mellon MS 9: useful comparator with source conflicts

[Yale's detailed catalogue](https://pre1600ms.beinecke.library.yale.edu/docs/pre1600.mell009.htm), physical description and items 9.17–9.20, describes a medical/alchemical compilation around 1440, perhaps Prague, with several languages, Czech prescriptions, planetary herbs and bathing material. It reports paper, no illustrations, Gothic cursive, and scant abbreviation in the Czech passages. This supports a contemporary genre control, not a direct script match. The alphabetical index combines opening numbers and marginal signs; the stated numbering covers physical ff. 13–276. The catalogue gives 329 surviving leaves from 336, with numbered leaves 13, 24 and 25 missing. Its Czech prescription span is physical ff. 81r–88r, labelled 69²–76². These are catalogue statements, not new observations of manuscript pixels.

[Černá's 2025–2026 editorial note](https://vokabular-test.ujc.cas.cz/moduly/edicnipoznamka.aspx?id=LekYale), sections on editorial policy and this text, provides consequential qualifications. It gives 324 leaves, calls the older catalogue unreliable, places the Czech text at 69v–76v, and rejects its conventional attribution to Křišťan. The [indexed edition contents](https://vokabular-test.ujc.cas.cz/moduly/edicni/edice/b27280ab-be4f-4e11-8c34-2594a9167f2d/plny-text/s-aparatem/folio/69r) instead starts at 69r; direct opening of that contents page failed during this pass. The edition normalizes orthography and can omit non-linguistic graphical detail. It is therefore promising for historical language comparison, but cannot substitute for diplomatic grapheme or abbreviation evidence. The leaf-count and side-label disagreements remain unresolved.

### Independent arithmetic

For Yale's stated convention, `A(n,r)=n-12` and `A(n,v)=n-11`. A new enumeration reproduces 528 original numbered surfaces and 265 addresses. Removing the three specified leaves leaves 522 surfaces: 259 addresses with two surfaces, four with one, and two with none. Empty addresses are 1 and 13; single-surface addresses are 2, 12, 14 and 265.

Address 69 corresponds to physical 80v/81r, and 76 to 87v/88r. This explains the numerical offset under the catalogue model. It does not reconcile the edition's recto-verso convention or its differing leaf count. Treat the enumeration as a conditional model, not as a validated inventory of the surviving object. Original manuscript images were not acquired during this pass.

**Next discriminating check:** register the incipit and explicit in the digitized manuscript against both numbering systems, record the visible red number and side independently, and adjudicate the complete leaf inventory before deriving physical reconstruction constraints.

## 2. Czech language in Croatian Glagolitic

[Manuscripta, National Museum KNM 1 D c 1/1](https://manuscripta.cz/manuscript/KNM_1_D_c_1-1/), description, history and notes, explicitly identifies Czech, parchment, Croatian Glagolitic, approximately 1416, and Prague's Emmaus monastery. Its related fragments and surviving volume belong to a common Bible tradition. This confirms the script/language distinction. Common ancestry must be respected in train/test splits; fragment records are not automatically independent witnesses.

## 3. Historical ambiguity and lexical resemblance

Kramarić, *Slovo* 75 (2025), 101–144, [DOI 10.31745/s.75.5](https://doi.org/10.31745/s.75.5), [original PDF](https://hrcak.srce.hr/en/file/493988): the original research text and rendered printed pp. 110–111 and 129–131 were inspected. The lexical relationships cited in discovery are present. The discussion draws on different witnesses and earlier scholarship; these are not four independent observations from one fixed manuscript passage. The possible expansion of `slv` as `slava` rather than `slovo` is a proposed explanation, not a directly observed copying event. Competing translation, omission and copying explanations remain explicit in the study.

The following independent calculations reproduce the reported normalized Levenshtein similarities after lowercase NFKD accent removal:

| Selected forms | Edit distance | Similarity |
|---|---:|---:|
| doličiti / dolučiti | 1 | 0.875 |
| Přísloví / proslavê | 3 | 0.625 |
| podstata / postata | 1 | 0.875 |
| podstata / postava | 2 | 0.750 |

Similarity is `1 - distance / max(lengths)`. Removing vowels maps both proposed expansions to `slv`. This proves non-uniqueness for that toy representation. It does not estimate the ambiguity of the historical script or measure a decipherer's success rate. The four selected pairs are examples, not a calibrated classifier or random evaluation sample.

**Next discriminating check:** freeze diplomatic transcription, expansion alternatives, manuscript-family splits and grammatical scoring before evaluating matched Old Czech, Croatian and Church Slavonic material. Keep editorial normalization distinct from observable writing. No historical corpus classifier was fitted or evaluated here.

## 4. Reproduction and dispositions

Run `python bohemian_comparanda_checks_2026_12_03.py` from this directory. It uses only the Python standard library and prints the measurements recorded in [the JSON receipt](bohemian_comparanda_checks_2026_12_03.json). Every assertion passed. Computation establishes internal consistency conditional on the stated inputs; it does not settle source disagreements.

| Claim | Disposition |
|---|---|
| Mellon MS 9 as a contemporary medical genre comparator | Supported at catalogue/editorial level |
| Opening-number calculation | Reproduced exactly, conditional on Yale's stated inventory |
| Agreement of Yale and the Czech edition on physical inventory and side labels | Unresolved; explicit conflicts preserved |
| Czech in Croatian Glagolitic around 1416 | Supported by institutional metadata |
| Four selected string-similarity values | Reproduced exactly |
| Actual historical copying mechanism behind the ambiguity | Interpretation remains unresolved |
| New historical-language classification or Voynich reading | Not performed or admitted |

Boot and timer instructions were already retrieved; the exact validation ledger was not found. This full report and executable receipt provide the durable handoff. The frozen seven-language diagnostic is separately documented in [the existing report](../evidence_audit/FROZEN_LANGUAGE_COMPARISON_2026-12-03.md) and [complete reproducibility bundle](../language_comparison_2026_12_03/README.md). No conclusion here supersedes its conditional scope.
