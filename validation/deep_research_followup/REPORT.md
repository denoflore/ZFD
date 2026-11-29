# Applying the completed Voynich research audit

**29 November 2026.** Baseline: ae408e60a495bab56170e3cff51306a996f93d8e.

The completed Deep Research report has been checked against its sources and the existing repository. This follow-up adds specific documentary detail, corrects errors in the report, and executes a source/rule readiness audit. It establishes no new Voynich translation or city ranking.

The input was *ZFD Voynich research audit: what the outstanding questions actually resolve*, completed 29 November 2026. Its original JSON artifact has SHA-256 **aa1d5afd5bef18ee60772070edb539e63ab7b24cc3aa4d14907eb3627a01aae8**. It is a research aid. The scholarly sources below carry the historical evidence. Earlier repository findings are not counted as discoveries made by that report.

## What was applied

| Addition | Record | Research value |
|---|---|---|
| Parties, valuation and contractual terms of the 1435 pharmacy arrangement | [Ragusan dossier, section 9](../../docs/RAGUSAN_MATERIAL_AND_BOTANICAL_CONTEXT.md#9-writing-traditions-professional-networks-and-book-movement); E44 | Specific commercial setting and archival target |
| Signed statute miniature and published dating discussion | Dossier section 3; E09, E45 | Identifies and locates the proposed material comparator |
| The 1440 German-labelled azure commission | Dossier section 4; E46 | Distinguishes commercial terminology from mineral provenance |
| Corrected Vinodol/Karlobag relationship and a published paired preparation | [Medical comparanda](../../docs/CROATIAN_MEDICAL_COMPARANDA.md#an-ordered-sequence-and-a-known-recipe-parallel); E47 | Positive control for recipe comparison |
| A specific paint-over-writing observation | Dossier section 2; E48 | Local production order |
| Current rule identity and prior processing inventory | [READING_READINESS.json](READING_READINESS.json) | Tests whether existing IDs can be called newly unseen |
| Corrected current blind-test interpretation | [Blind-decode guide](../blind_decode_test/README.md) | Resolves a live contradiction with the later audit |

Published archival scholarship is not inspection of the original register. A contract valuation is not a recovered stock list. A signed miniature is not a chemical match to MS 408.

## Corrections to the research report

| Report statement | Applied correction | Source |
|---|---|---|
| The 1403 commodity was borage | Keep **борач** unresolved pending the upstream wording. The cited scholar is **Ruža Ćuk**, not Radmila. | [Pekić, pp. 301–302 and n. 14](https://www.academia.edu/29309289/) |
| Three recipes align between IV d 55 and IV d 56 | Footnote 15 compares Vinodol with the younger Latin-script Karlobag collection. | [Dürrigl and Fatović-Ferenčić, pp. 22–23](https://hrcak.srce.hr/file/470862) |
| The eye preparation specifies roots and a mortar | Those details are not established by its cited passage. | Same study, p. 27 n. 29 |
| The miniature's signature reads IONES | The printed paper reads **IOANES PINXIT**; the HTML abstract omits the A. | [Prijatelj, pp. 57 and 60](https://hrcak.srce.hr/file/219766) |
| Bonaventura supplies the 1367 recruitment outcome | Later accounts conflict. Retain the verified authorization and leave its outcome open. | [2017 review, p. 397](https://hrcak.srce.hr/file/301961); [Kaznačić 2009, p. 7](https://www.academia.edu/119062573/Brodske_apoteke_iz_fundusa_Pomorskog_muzeja_u_Dubrovniku); [Kovačić 2013, pp. 759–760](https://hrcak.srce.hr/file/153884) |
| Zaostrog ink additions can share an early date | Retain recipe 2's late-sixteenth/early-seventeenth-century date separately from the first black-ink recipe. | [Matijević, Andrić and Zelić, p. 109](https://hrcak.srce.hr/file/253335); existing E14–E15 |
| Paula Zyats proposed the quartz/sand inference | Yale attributes that discussion to **Anikó Bezur**. It remains a proposed investigation. | [Yale, 31 October 2016](https://news.yale.edu/2016/10/31/mysterious-voynich-manuscript-reborn-facsimile-edition) |

The 1435 archive pointer was already registered. The new details are the parties, valuation and terms, not discovery of the pointer or recovery of an itemized inventory.

Two proposed failure rules also needed correction. A word's earliest located attestation is not proof that it did not exist earlier. A substance's availability in another city reduces its power to distinguish places; it does not by itself falsify a reading. Attach a failure to the specific rule or prediction contradicted by independent evidence. Missing evidence remains missing evidence.

## Executed readiness audit

The [audit script](audit_reading_readiness.py) uses actual source selectors and earlier processing receipts. It keeps the CSV reader and JSON recipe decoder separate, records their code/rule hashes, and checks current inputs against those receipts.

| Measurement | Executed result |
|---|---:|
| Available text-source identifiers | 244 |
| Exact input matches to prior CSV-reader receipts | 244 |
| Prior recipe-processing records | 244 |
| Published recipe files | 244 |
| Preferred-LSI identifiers | 226 |
| IDs without documented prior processing | 0 |
| Integrity errors | 0 |

These are identifiers, including whole-page/panel overlaps, not 244 independent physical pages. Previous processing or publication does not establish whether a passage helped develop the mapping; training exposure remains unknown. Selecting random existing IDs now would not certify a historically unseen test.

This run measures provenance and readiness. It does not measure grammar, independent meaning, recognition accuracy or out-of-sample decipherment. Existing image-native claim gates remain in the receipt. Hashes bind this snapshot; they do not create a retrospective preregistration.

Independent assessment remains possible on existing material. Its design must say what is newly independent: image transcription, semantic judgement, a new source acquisition, or a demonstrably reserved passage. Reviewers should first read pixels without proposed translations, preserve uncertainty, then assess the frozen model against those observations. Evaluation groups must account for physical bifolia, scribal hand, duplicate panels and prior exposure. A later rule change creates a new model version; the same evaluation cannot then be called an untouched holdout.

## Status of all 18 research questions

Source IDs resolve in the [source register](../ragusan_context/SOURCES.json); the [evidence ledger](../ragusan_context/EVIDENCE.json) records claim-level limits.

| # | Question | Result and next discriminating evidence |
|---|---|---|
| 1 | Fixed-rule reading of unseen passages | Readiness audit executed. Independent image-first semantic evaluation remains unrun; prior processing is explicit. |
| 2 | Complete Croatian preparation match | Published positive comparison control registered. No corresponding Voynich preparation established. |
| 3 | Features specifically favouring Ragusa | No city ranking calculated. Test joint observed features against Zadar/Venice, northern-Adriatic and Italian/Central European alternatives; shared supply routes are dependent evidence. |
| 4 | Ugrinović manuscript materials | Object, decorated folio and attribution better specified. Registered images and comparable conservation measurements still needed (M11, H_prijatelj_ugrinovic). |
| 5 | Medieval Ragusan pelin meaning sage | Later local usage documented; early-fifteenth-century attestation not established (B03). |
| 6 | Plant identifications without translations | No blinded identification exercise performed. Independent morphology judgements and alternatives required. |
| 7 | Local, cultivated and imported ingredients | Existing ecological and commodity distinctions retained. No complete 1400–1450 availability reconstruction established. |
| 8 | 1403 chests and 1435 stock | Contractual detail verified in published scholarship. Original litigation and itemized stock unrecovered (H_pekic_pharmacists). |
| 9 | Ragusan and Bosnian azure | Added dated German-labelled comparator. No label establishes a mine, composition or shared Voynich batch (M6). |
| 10 | Local ink ingredients and purchasers | No new fifteenth-century purchase account linking a named scribe or painter to a pharmacy verified. |
| 11 | Text, drawings, paint and additions | One local paint-over-writing observation reported by McCrone. Full production sequence remains open (M1). |
| 12 | Parchment, binders and inclusions | Existing measurements retained. Quartz provenance unestablished; obtain full conservation data and distinguish inclusions, drying material and contamination (M1–M3). |
| 13 | Independently attested signs/abbreviations | Historical comparison witnesses exist; proposed whole-system correspondence not independently demonstrated. |
| 14 | Bifolium and hand coherence | No new grouped semantic test run. Register physical relationships and hand uncertainty; the singulion account is a published hypothesis, not a fixed original order. |
| 15 | Particular workshop or institution | Commercial setting more concrete. Recruitment outcome unresolved; no institution linked to MS 408 (E44, E49). |
| 16 | Bathing, zodiac and astronomy | Existing alternatives retained. One frozen reading system must be assessed across sections; no new complete readings here. |
| 17 | Documentary manuscript trail | No new pre-Prague ownership link to Ragusa recovered. |
| 18 | Readings failing independent checks | Prior adverse results retained; report regressions corrected above. Assign failures to the affected reading, rule or setting. |

## Concrete next inputs

The archival targets are the cited 1435 register with surrounding entries, and Ćuk's 1403 discussion and underlying litigation reference. Their purpose is to recover commodities and conditions, not supply retrospectively fitted decoder terms.

The material target is the statute's identified decorated folio and any existing conservation record, with method-compatible measurements from MS 408 and alternative manuscripts.

The text target is independent image-based assessment under frozen rules. Before recipe resemblance is used as evidence, the comparison procedure should recover the registered known parallel while distinguishing unrelated recipes. Newly located historical words are comparison data and have not been added to either decoder.

## Verification and preservation

[VERIFICATION.json](VERIFICATION.json) records executed checks, preservation against baseline and artifact hashes. The readiness audit was repeated for deterministic output and checked against isolated changed-source, missing-output and changed-rule cases. An integrity failure is a provenance failure, not a language verdict.

All 244 canonical recipes remain reproducible. Earlier language findings and archived experiments remain available through the [evidence audit](../evidence_audit/REPORT.md). No new semantic pass, decipherment confirmation or Ragusan attribution is asserted.
