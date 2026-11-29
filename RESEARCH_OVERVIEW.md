# ZFD: Zuger Functional Decipherment of the Voynich Manuscript

> [!NOTE]
> Preserved inherited-transcription research. The candidate readings and measured
> parser results remain reproducible; image-native recognition, translation
> adjudication and manuscript provenance remain unresolved.

<!-- zfd-evidence-status
 evidence_status: legacy_eva_derived_hypothesis
 primary_input: inherited_transcription
 image_native_confirmed: false
 translation_confirmed: false
 provenance_confirmed: false
-->

[Repository guide](README.md) | [Current recipe index](translations/RECIPE_CORPUS_INDEX.md) | [Digital edition](voynich-edition/README.md) | [Integrated verification receipt](validation/integration/INTEGRATION_2026-11-28.md).

The 28 November branch integration preserves the current candidate edition and separates it from independent pixel-based recognition. The prior research overview is preserved in Git history at [the integration revision](https://github.com/denoflore/ZFD/blob/f2c04b265bfd10c79d2c952c3c405cc4d2b2eb0f/RESEARCH_OVERVIEW.md).

**Christopher G. Zuger · Independent research · Ottawa, Canada**

Computational linguistics, statistical text analysis, geometric palaeography, historical corpus comparison and economic-documentary research on Beinecke MS 408.

**Research status:** Implemented, reproducible candidate decipherment with ongoing linguistic, palaeographic and historical validation. Initial pre-release: August 2025. Recipe/compiler audit: 23 November 2026. Latest language, source and rendering audit: **29 November 2026**.

## Abstract

ZFD investigates whether Voynichese can be represented as a position-sensitive shorthand system derived from the Croatian Glagolitic scribal tradition, with Slavic grammatical structures and Latin pharmaceutical vocabulary. The proposed functional reading is an apothecary and procedural register. The repository makes this hypothesis testable through explicit character mappings, morphological parsers, aligned readings, comparison corpora, negative controls and inspectable folio-level outputs.

A complementary investigation compares the proposed readings against the historical economy of the Adriatic, especially Ragusan government, customs and trade records. These sources offer a materially different test from internal word statistics: whether candidate substances, technical vocabulary, professional roles and supply infrastructure are attested in the historical setting proposed for the manuscript. The 29 November source check rejects the earlier aggregate commodity counts, including the supposed aloe and rose attestations. Page-verified medical records remain useful historical context. A separate, directly relevant comparison is now identified in dated Croatian Glagolitic medical-recipe manuscripts.

The [extended materials and botanical dossier](docs/RAGUSAN_MATERIAL_AND_BOTANICAL_CONTEXT.md)
adds the 1367 herbalist requirement, dated Ragusan pigment transactions, chemical
studies of actual Croatian and Venetian manuscripts, local plant terminology,
and pharmacy-to-chancellery and book-circulation links. Its comparison panel
includes the Zadar/Venice illustrated herbal and northern-Adriatic medical
witnesses. Exact dates, source access, conflicting published counts and missing
connections to MS 408 are retained in the [evidence ledger](validation/ragusan_context/EVIDENCE.json).

The [applied Deep Research follow-up](validation/deep_research_followup/REPORT.md)
checks the completed 18-question report against original publications, adds
specific contract and manuscript details, corrects witness/date errors, and
records prior processing of every available text ID before a new independent
reading evaluation.

The research distinguishes transcription, morphological coverage, linguistic identity, semantic interpretation, material availability and geographical attribution. Each requires its own evidence. The present results establish a reproducible research programme and motivate further testing of the proposed interpretation.

[Historical research paper, with superseded claims](papers/ZFD_COMPLETE_PAPER.pdf) · [Methodology](METHODOLOGY.md) · [Integrated audit](validation/compiler_audit/INTEGRATION_2026-11-23.md) · [Machine-readable results](validation/compiler_audit/RESULTS_2026-11-23.json) · [Current evidence audit](validation/evidence_audit/REPORT.md) · [Source-checked historical records](validation/evidence_audit/V27_SOURCE_AUDIT.md)

## Contents

- [Research questions and methodology](#research-questions-and-methodology)
- [Dated Croatian medical comparanda](#dated-croatian-medical-comparanda)
- [Geometric and behavioural palaeography](#geometric-and-behavioural-palaeography)
- [Functional transcription model](#functional-transcription-model)
- [Validation results](#validation-results)
- [Comparative corpus analysis](#corpus-comparison-analysis)
- [Historical comparison: trade, customs and imports](#historical-comparison-method)
- [Pharmacy product and folio concordance](#the-ingredient-match)
- [Reproducibility](#reproducibility)
- [Folio reader](#folio-reader)
- [Research documents](#documentation)
- [Historical provenance](#historical-provenance-from-ragusa-to-yale)
- [Publication and version history](#publication-and-version-history)
- [License and credits](#license)

## Research questions and methodology

The central question is whether a consistent, constrained functional mapping explains the manuscript's observable organization better than plausible alternative models. The research separates the following propositions.

| Research question | Evidence and test |
|---|---|
| Does the script exhibit systematic internal structure? | Glyph position, word-boundary behaviour, character and morpheme distributions, entropy, controlled perturbation and shuffled baselines |
| Is a Glagolitic-derived writing system compatible with the visible evidence? | Geometric stroke construction, ligature structure, positional behaviour, comparison with historical script exemplars and documented ambiguous readings |
| Does the proposed morphological model produce reproducible readings? | Explicit mapping and lexicons, deterministic transcription and decoding, source selection, residue accounting and folio-level exports |
| Is the proposed Croatian/Latin pharmaceutical register preferable to competing explanations? | Comparative language and genre corpora, frozen and shipping configurations, alternative-language controls, contextual and linguistic review |
| Are the proposed materials and procedures historically plausible? | Dated archival commodity references, statutory terminology, historical pharmaceutical texts and independently documented pharmacy preparations |
| Can the manuscript be attributed to a particular place or institution? | Separately established linguistic specificity, dated material concordance, codicology and documentary provenance |

The project documents falsification criteria, successive mapping revisions, positive and adverse results, and reproducible software outputs. The [methodology](METHODOLOGY.md) and [original paper](papers/ZFD_COMPLETE_PAPER.md) preserve the original hypothesis and protocols; the November audit supersedes earlier numerical headlines where definitions or source handling changed.

A stronger test than isolated word recognition is whether a fixed model yields previously unseen, contextually coherent and independently assessable readings, while competing language, genre and geographical explanations are given comparable opportunities to succeed. This is the basis for the remaining validation work.

<a id="why-glagolitic-the-evidence"></a>
## Dated Croatian medical comparanda

An independently published 2024 study by Marija-Ana Dürrigl and Stella Fatović-Ferenčić identifies medical recipes in Croatian Glagolitic miscellanies. Its manuscript descriptions on pp. 22–23 provide unusually direct comparison targets for the proposed genre:

| Witness | Reported date and language/script features | Comparison value |
|---|---|---|
| HAZU IV d 56 | Fourteenth century; Čakavian Croatian with occasional Church Slavonic features; semi-uncial | A dated Croatian medical-recipe witness in a semi-uncial hand |
| HAZU IV d 55 | Fifteenth century; varied formal and cursive writing, with Latin-script additions | A comparison for practical recipes across script and language layers |
| Žgombićev zbornik, HAZU VII 30 | Mid-sixteenth century, with medical additions | A later control for persistence and change of the recipe tradition |

The first two witnesses are associated with the Novi Vinodolski area. They establish that the relevant Croatian medical genre exists, while also showing why Croatian language and Ragusan provenance require separate tests. They have **not** yet been acquired as an adjudicated training set or compared blindly with MS 408. Similar genre alone cannot identify a language or a manuscript's origin.

The study also supplies a specific bilingual medical locus: **IV d 56, f. 10r–v**, reproduced on printed p. 27 and note 29, explicitly contrasts Latin `cilidonie` with Croatian `rosopastь` and includes preparation instructions. This is an independently published comparison passage for a mixed medical register. No corresponding Voynich reading is established by this audit.

Sources and an explicit comparison protocol: [medical comparanda dossier](docs/CROATIAN_MEDICAL_COMPARANDA.md); [original article](https://hrcak.srce.hr/325727), *Slovo* 74 (2024), 17–43, [DOI 10.31745/s.74.5](https://doi.org/10.31745/s.74.5).

## Geometric and behavioural palaeography

<p align="center">
<img src="images/f33v_herbal.jpg" width="400" alt="Beinecke MS 408 folio 33v, showing handwritten text and a plant illustration.">
<br><em>Folio 33v. Manuscript composition, glyph structure and botanical imagery provide distinct observations. Image: Yale Beinecke Library, public domain.</em>
</p>

The palaeographic investigation starts from the construction of the written mark rather than assuming a one-glyph/one-letter substitution. It examines entry and exit strokes, load-bearing strokes, baseline position, ascenders, loop formation, ligature compression, pen-lift indicators, word-boundary ambiguity and changes across hands and manuscript sections. Geometric and visual-design analysis also addresses the placement of labels, diagrams, illustrations and repeated elements relative to textual units.

The comparative exemplars include Hrvoje's Missal (c. 1404), the Vinodol Code (1288, with later manuscript witnesses), the Missal of Prince Novak (1368), and Petris's Collection (15th century). The original study compares these with Latin Gothic and Humanistic writing and Church Slavonic/Cyrillic comparators. Its proposed affinities with angular Glagolitic are research findings to be evaluated, not a demonstrated identity of every glyph.

The February physical hand study reports inspection of more than 40 gallows instances, 15 `aiin` tokens and over 70 baseline-character samples across five sections. It records internal structure in `aiin`, neighbouring stroke fusion, and ambiguity between i/n/r/l forms at the available resolution. No standard abbreviation marks were observed on the sampled gallows; the specific cluster-abbreviation hypothesis remained physically ambiguous. Stroke fusion can be consistent with practiced writing without independently proving author identity, linguistic identity or intent.

The 29 November audit also corrects the legacy renderer's Unicode assignments: Kako, Sha, Tsi, Chrivi, Shta, Yat and Yu had several wrong code points or reverse mappings. Correct display characters are necessary for inspectable output, but cannot validate a Voynich-to-Glagolitic correspondence. The prior eight-test proof and unsupported attribution of a specialist's opinion are withdrawn in the current [script review](WHY_GLAGOLITIC.md).

Sources: [physical gallows study](transcription/hand_sheet/01_GALLOWS_STUDY.md), [behavioural palaeographic study](papers/VOYNICH_GLAGOLITIC_PALEOGRAPHIC_ANALYSIS.md), [script comparison](WHY_GLAGOLITIC.md), [glyph correspondence map](mapping/GLYPH_MAPPING_GLAGOLITIC_VOYNICH.md), [palaeographic transcription specification](09_CC_Instructions/PALEOGRAPHIC_TRANSCRIPTION_SPEC.md), [geometric test implementation](validation/phase4_geometric.py) and [geometric results](validation/results/phase4_geometric_results.json).

<a id="the-key-three-layer-shorthand-system"></a>
## Functional transcription model

The model distinguishes a word-initial operator, a medial stem and possible abbreviation or ligature, and a terminal grammatical or functional marker.

```text
Yale scan → EVA source → ZFD orthography → morphological decomposition
                                         → proposed Croatian / English reading
                         [operator] + [stem / abbreviation] + [suffix]
```

The [working character map](mapping/FINAL_CHARACTER_MAP_v1.md) records candidate correspondences, medial gallows expansions and lexical targets including the bone-related `kost` interpretation. The [current methodology](METHODOLOGY.md) defines the processing and evaluation boundaries. The mappings are model assignments, not independent confirmations of the corresponding phonemes.

The repository maintains three distinct processing implementations:

| Implementation | Function |
|---|---|
| `transcription/scripts/batch_transcribe.py` | EVA-to-ZFD orthographic transcription with retained project hand anchors |
| `06_Pipelines/zfd_decoder_v2.py::ZFDDecoder` | Recipe extraction using unified lexicon v3, with score and unmatched-residue accounting |
| `zfd_decoder/src/pipeline.py::ZFDPipeline` | CSV-lexicon reader and blind-decode pipeline, with explicit compound and match provenance |

The outputs distinguish exact, stem/suffix, partial, compound and unresolved readings, according to the implementation. The [folio reader](#folio-reader) provides inspectable token records rather than requiring a reader to trust an uninterrupted English rendering.

## Validation results

### Current reproducible measurements

| Measurement | Result | Interpretation |
|---|---:|---|
| Transcription compiler versus project hand anchors | 621 / 735 = **84.4898%** | Five anchors, all 129 rows, no skipped rows; the anchors informed the rules and are not independent held-out translations |
| Recipe decoder, canonical source union | 46,578 / 48,379 = **96.2773%** | Combined full/partial parser-score coverage, including overlapping sources |
| Recipe decoder, preferred-LSI comparison | 35,568 / 36,959 = **96.2364%** | One preferred transcription per line, across 226 LSI identifiers |
| Blind-decode, frozen CSV configuration | **5/5** folios | Pass original per-comparison gates against the three baselines; not familywise significance |
| Blind-decode, shipping CSV configuration | **4/5** folios | f23v fails the original z-score gate; not a semantic-accuracy measure |
| Committed recipe output | **244 / 244** files | Byte-identical regeneration, including whole-page aliases and panels |
| Reader completion tests (23 November audit) | **97 passed** | Software regression and output checks, not independent semantic validation |

The transcription corpus contains 203 packages (196 automated, five hand anchors, two retained stubs), 5,194 JSONL rows and 37,785 EVA/ZFD tokens. All 201 selected source page IDs are represented; f102v retains only 38 anchor rows compared with 62 selected source lines. Representation of a page is therefore not equivalent to complete transcription of its source text.

### Recipe parser score accounting

| Measure | Canonical source union | Preferred LSI |
|---|---:|---:|
| Source identifiers | 244 | 226 |
| Tokens | 48,379 | 36,959 |
| Score ≥0.70 (`fully_resolved`) | 30,954 | 23,686 |
| Score ≥0.30 and below 0.70 (`partially_resolved`) | 15,624 | 11,882 |
| Score below 0.30 (`unknown`) | 1,801 | 1,391 |
| No unmatched residue | 12,707 (26.2655%) | 9,897 (26.7783%) |

The score measures predominantly matched-character fraction; it is not a probability of correct translation. In the canonical extraction, 18,247 tokens labelled fully resolved still contain unmatched residue. The unified lexicon has 362 family entries (336 distinct keys): 22 operators, 304 stems, 22 suffixes, four state markers and ten Latin entries. Thirty-six botanical reference entries are not loaded into the recipe stem dictionary. The earlier 92.1% substring-coverage analysis uses a different denominator and method.

The 18 whole-page aliases and retained parallel readings explain the need for separate canonical and preferred-LSI counts. Full source accounting, hashes, parser definitions and per-identifier statistics are provided in the [recipe audit](validation/compiler_audit/COMPILER_AUDIT_2026-11-23.md) and [JSON receipt](validation/compiler_audit/RESULTS_2026-11-23.json).

### Blind-decode and negative controls

Early v1 runs were inconclusive because of tokenization and test-design errors. The February v2 and June v3 results are historical snapshots. The 23 November rerun supersedes their headline numbers after fixing metadata and annotation leakage into the decoder and matching real/null word boundaries. The full history remains in the [blind-decode log](validation/blind_decode_test/BLIND_DECODE_TEST_LOG.md).

The v3 test pins each CSV lexicon by SHA-256 and explicitly enables or disables compound decomposition. Both configurations use the same five folios and 30 iterations for each of three baselines. Real inputs contain 92, 89, 79, 387 and 213 tokens, respectively; every null sample matches its corresponding real-input token count. The receipt records code and data hashes and the seed schedule.

| Configuration | Real coherence | Character-shuffled | Synthetic EVA | Random Latin | Discriminating folios |
|---|---:|---:|---:|---:|---:|
| Frozen February lexicon; no compound decomposition | 0.716 | 0.529 | 0.439 | 0.365 | **5/5** |
| Shipping lexicon; compound decomposition | 0.904 | 0.815 | 0.770 | 0.574 | **4/5** |

These are unweighted means across five folios. The ordering real > character-shuffled > synthetic EVA > random Latin holds on every folio under both configurations. Under the shipping configuration, f23v versus character shuffling has z = 1.53 and empirical p = 0.0323. The declared rule requires both z ≥1.645 and p <0.05, so that folio is labelled WEAK. The permissive shipping configuration also matches many null tokens; absolute coverage alone is insufficient evidence.

The quantity called “coherence” is a weighted combination of recognised stems, operator-type diversity, model-assigned gloss categories and assigned confidence. It is a **bag-of-token score**: the new diagnostic permutes token order and reproduces the original score exactly in all ten folio/configuration cases. It therefore does not measure sentence syntax or ordered procedural meaning.

Each baseline has only 30 null draws, so the minimum plus-one empirical p-value is 1/31 = 0.032258, stored as 0.0323. A subsequent Holm diagnostic rejects none of the 15 comparisons within either configuration, or the combined 30. This is a post hoc multiplicity check, not a change to the archived decision rule. The coarse p-value resolution and absence of adjusted rejection do not establish equivalence with the controls. See the [new audit and diagnostic receipt](validation/evidence_audit/REPORT.md).

[Current report and per-folio tables](validation/blind_decode_test/results_v3/V3_DUAL_CONFIG_REPORT.md) · [Machine-readable receipt](validation/blind_decode_test/results_v3/v3_dual_config_results.json)

### Transcription robustness: non-discriminating

The corrected test uses deterministic seeds and cleaned glyph inputs. It compares responses to i/n/r/l perturbations with a simple null decoder under the same perturbations. The 23 November rerun reproduces the corrected November results:

| Noise rate | Real coverage | Real stem identity | Null coverage | Null stem identity |
|---|---:|---:|---:|---:|
| 5% | 0.9999 | 0.9512 | 1.0000 | 0.9446 |
| 10% | 0.9996 | 0.9092 | 1.0000 | 0.8957 |
| 20% | 0.9997 | 0.8321 | 1.0000 | 0.8101 |

Both decoders satisfy the old flat-coverage/declining-identity fingerprint. The verdict is **NON-DISCRIMINATING**. The earlier positive fingerprint claim is superseded. [Robustness receipt](validation/transcription_robustness/robustness_results.json)

### Layer-stratified perturbation: parser effect

The corrected test aligns each original word with its perturbed counterpart and compares real text with glyph-shuffled controls. The earlier comparison used misaligned word positions.

| Edited layer | Edits | Stem change | Operator-class change | Suffix change |
|---|---:|---:|---:|---:|
| Gallows | 310 | 0.8387 | 0.2419 | 0.2516 |
| Operator initial | 490 | 0.8980 | 0.7327 | 0.1816 |
| Suffix zone | 510 | 0.8961 | 0.1275 | 0.1804 |

The operator diagonal ratio is 3.03 on real text versus 12.92 on shuffled glyphs. The stronger control effect shows that this pattern follows the parser's positional rules. None of the three layers passes the script's comparison with its shuffled control. The previous claim of confirmed positional operator encoding is retracted as manuscript evidence. [Layer-perturbation receipt](validation/transcription_robustness/layer_stratified_results.json)

### Decoy-language comparison

The 29 November audit corrects the June input omissions without refitting the phoneme key or candidate-specific preprocessing. Its primary selection uses the shared reader adapter: **37,892 tokens, 8,079 types and 5,221 selected records across 226 preferred-LSI identifiers**. Its raw-source sensitivity selection has **43,246 tokens and 8,386 types across 201 files**. The old raw tokenizer omitted 7,435 retained occurrences and 2,001 types; one old-only `opal` occurrence came from an angle-bracket comment. The Latin loader also skipped a genuine first entry in its headerless input.

The `prefix4` rule matches an exact stored entry, or the **entire decoded candidate**, at least four characters long, as a prefix of a stored entry. It does not simply compare the first four letters. Each language uses the same decoded candidates and is calibrated against its own character-shuffled matches.

| Dictionary | Real token-weighted match rate | Shuffled match rate | Real/null lift | Conditional 95% interval |
|---|---:|---:|---:|---|
| Croatian | 22.5747% | 6.0136% | 3.7539 | 2.7104–5.5138 |
| Slovenian | 26.3063% | 8.1125% | 3.2427 | 2.4469–4.3291 |
| Czech | 34.6036% | 10.9390% | 3.1633 | 2.5133–4.0064 |
| Slovak | 31.7112% | 9.8825% | 3.2088 | 2.4942–4.0992 |
| Polish | 38.6150% | 10.2977% | 3.7499 | 2.9580–4.8528 |
| Italian | 24.8971% | 6.4684% | 3.8490 | 2.8612–5.3926 |
| Latin | 21.0994% | 3.7158% | 5.6783 | 3.8165–8.1527 |

**No Croatian advantage is established.** All six paired Croatian-minus-control lift intervals include zero in the primary selection. Exact-entry matching and the raw-source sensitivity do not establish Croatian superiority over the full comparison set either.

These exploratory intervals use 500 paired word-type bootstrap resamples with the original token frequencies attached. They hold three null shuffles per type fixed, use the same resampled types across languages and do not measure variation across manuscript hands or pages. Dictionary size and form coverage differ: the comparison uses unexpanded Hunspell entries for six languages and a Latin stem list, with legacy ASCII folding. There is no matched Old Croatian dialect corpus or equally refitted competitor model. The intervals are conditional on these inputs; they are not probabilities of language identity.

[Audit and limitations](validation/evidence_audit/REPORT.md) · [Exact results and input hashes](validation/evidence_audit/LANGUAGE_AUDIT_2026-11-29.json) · [June historical comparison](validation/decoy_language_test/DECOY_TEST_REPORT.md)

### Semantic falsification and the bone-related reading

The historical protocol asks whether the proposed Croatian `kost` (bone) reading clusters in the pharmaceutical sections. The November decoder emits `kost` 20 times in the canonical extraction and 15 in preferred LSI; the separate `ost` form is emitted 3,599 and 2,618 times respectively. Latin-field detections, substring matches and stem emissions are distinct measurements. The November count audit does not recompute the historical clustering test. The separate Phase 5 audit corrects the f100–f102 range selection and exact folio-side joins; its old al/ar semantic heuristic still fails and lacks balanced, adjudicated image controls. A new test should freeze its exact forms, section assignments, denominator and null comparison before calculating significance.

The [Latin pharmaceutical vocabulary study](analysis/LATIN_PHARMACEUTICAL_VOCABULARY.md) and [worked folio cases](05_Case_Studies/CASE_STUDIES.md) retain the candidate semantic readings. For current exact output, use the folio records rather than historical counts from a different parser.

## Corpus comparison analysis

The February 2026 [comparative corpus report](validation/corpus_comparison/CORPUS_COMPARISON_REPORT_v1.md) documents an exploratory eight-corpus analysis against a separately reported 122,619-token ZFD layer. These are historical experiment counts and must not be conflated with the November compiler's token inventory.

| Comparative corpus | Date | Reported words | Control purpose |
|---|---|---:|---|
| Marin Držić, Dundo Maroje | 1551 | 53,670 | Ragusan dramatic prose |
| Mavro Vetranović, poetry | 1540s | 138,519 | Ragusan verse |
| Bunić/Mažibradić | 16th century | 59,338 | Ragusan verse |
| Palmotić | 1606 | 85,189 | Later literary comparison |
| Monumenta Ragusina V27 | 1359–1364 | 156,914 | Latin administrative and trade vocabulary |
| Liber Statutorum | 1272 onward | 213,009 | Latin statutory and regulatory vocabulary |
| Monumenta Serbica | Mixed historical material | 203,963 | Regional linguistic contrast |
| Vinodol Code | 1288 | 14,554 | Non-Ragusan Croatian legal comparison |

The listed comparison rows sum to 925,156 words; the report's stated approximately 961,000 aggregate is not reconciled by those rows. We retain the individually reported corpus counts pending a source-manifest audit.

| Feature | Historical ZFD layer | Literary Croatian comparator |
|---|---:|---:|
| Type/token ratio | 0.121 | 0.190–0.220 |
| Five most frequent suffixes, combined | 58.4% | 14.8–16.1% |
| Ending in -i | 38.5% | 14.9% |
| Prefix coverage | 55.7% | 11.1% |
| Average word length | 5.80 | 3.94–4.45 |

The suffix concentration is consistent with a restricted technical register, but differences in genre, transcription and tokenization are important alternative explanations. The report's raw Jensen–Shannon divergence (0.59–0.88) decreases to 0.43–0.57 after its y-to-i mapping; the literary Croatian corpora themselves show much smaller reported divergences (0.007–0.044). The gap must remain visible when evaluating language identity.

Additional comparisons include Beinecke MS 650 (15th-century Latin pharmaceutical miscellany), Antidotarium Nicolai (c. 1150), Liber de Coquina (14th century), Apicius, the CATMuS medieval dataset, Old Slavic texts and Croatian botanical/Glagolitic reference material. These play different roles: recipe structure, abbreviation conventions, genre, technical vocabulary and regional linguistic comparison.

The [temporal and register study](validation/corpus_comparison/REMAINING_ANALYSES_REPORT_v1.md) reports zero detected Italian loanwords under its ZFD selection and also zero in the 1540s Vetranović comparator. Absence under this test is therefore not a sufficient chronological cutoff. The same report identifies limitations in direct jat diagnosis, including EVA ambiguities and contaminated matches. The radiocarbon date of the parchment is separate evidence.

See also [statistics](STATISTICS.md), [current Croatian evidence dossier](validation/PROOF_KIT_RAGUSAN_CROATIAN_v1.md) and [CATMuS comparison](validation/catmus_report.md).

## Historical comparison method

### Comparative trade, customs and import records

The documentary question is whether proposed materials and practices occur in a plausible historical setting, and whether a properly controlled comparison could distinguish Ragusa from other settings. The present evidence does not establish that geographical distinction.

The principal source is *Monumenta spectantia historiam Slavorum meridionalium*, vol. XXVII, *Monumenta Ragusina: Libri Reformationum*, tomus III, **1359–1364**, Zagreb, **1895**. Both scanned title pages read 1895; OCR corrupts their dates. The preface, dated 10 December 1895, credits Josip Gelcich with proofreading against the original and supplementing passages. Names associated with the wider series should not be presented as three joint editors of this particular volume.

The audit pins the [exact OCR](https://archive.org/download/monumentaspecta09unkngoog/monumentaspecta09unkngoog_djvu.txt) at 1,031,397 bytes, SHA-256 `084c15ad7cb411ca0ddd5d56c67f9c2a2c58cd821f90781d78de32cd2e157bf9`. Its **159,950 raw whitespace tokens** include modern front matter and the index. That inventory does not validate either earlier historical-corpus denominator, 156,914 or 158,612, without the missing preprocessing.

### Direct commodity concordance

The earlier V27 aggregate table is **withdrawn as commodity evidence**. Reproducing a substring search does not verify the historical sense of its matches. The source audit finds:

| Previous interpretation | What the pinned source actually shows |
|---|---|
| 523 salt mentions | `sal` 403 + `sale` 75 + `salis` 45 double-count nested matches; the strings also occur in salaries, greetings and other unrelated words |
| 72 honey mentions | `mel` substrings include `melius`, `meliorem` and `Melita`; no whole `mel` or `melle` token is found by this particular diagnostic |
| 28 silver mentions | Six `argentum` matches are counted again in the 22 `argent` matches |
| One aloe attestation | OCR `galoe`; the print reads `galee` in galley-work payments, p. 46 / scan n56 |
| Two rose attestations | A personal-name corruption, p. 14 / n24, and `gross.` monetary wording, p. 19 / n29 |
| Two pepper-root mentions used as commodity matches | One `piperata` entry; one `pipere` reference in a gift proposal marked `cassum`, p. 261 / n271 |
| Route and weight counts | Direction words also mark local property boundaries; `uncia` occurs inside unrelated words; `libra` includes modern “library” front matter |

Oil, wine and wax have real references, but their earlier aggregate searches also contain unrelated matches. Failed OCR searches cannot establish complete historical absence. The [source audit](validation/evidence_audit/V27_SOURCE_AUDIT.md) supplies all rare hits, printed pages, scans, exact search rules, classification notes and a reproducible JSON receipt.

The recipe decoder's emitted candidates remain a separate, reproducible inventory:

| Assigned candidate | Preferred-LSI form(s) | Emissions |
|---|---|---:|
| Salt | sal | 9 |
| Water | ar; aq | 997; 0 |
| Oil | ol | 2,726 |
| Bone-related forms | kost; ost | 15; 2,618 |
| Resin candidate | stor | 108 |
| Rose candidate | ros | 4 |
| Aloe candidate | aloe; aloin | 3; 0 |
| Honey, wine, wax, pepper and iron candidates | mel; vin; cer/cera; pip/piper; fer | 0 for each listed form |
| Silver candidate | arg | 2 |

These are assigned model outputs, not independently translated words. Their counts come from the [recipe audit](validation/compiler_audit/RESULTS_2026-11-23.json). The failed aloe/rose archival searches cannot be paired with those outputs to create an independent concordance. Statutory totals from the earlier *Liber Statutorum* extraction also remain unvalidated until the same contextual audit is performed.

### Supply routes, professional infrastructure and regulation

Specific records supply firmer historical evidence than the withdrawn aggregate counts:

| Source record | Verified content | Scope |
|---|---|---|
| [7 August 1359, p. 4 / n14](https://archive.org/details/monumentaspecta09unkngoog/page/n14/mode/1up) | Council authorizes recruitment of `uno medico cirogico` and negotiation of salary and terms through merchants outside Ragusa | Municipal medical recruitment decision |
| [1363 section, p. 328 / n338](https://archive.org/details/monumentaspecta09unkngoog/page/n338/mode/1up) | Property decision headed `Possessio Francisci speciarii` | A named apothecary/spice dealer; heading and body repeat the same person |
| [p. 332 / n342](https://archive.org/details/monumentaspecta09unkngoog/page/n342/mode/1up) | `Paulucius speciarius` in property shares | A second named practitioner |
| [p. 333 / n343](https://archive.org/details/monumentaspecta09unkngoog/page/n343/mode/1up) | `Blasius Francisci speciarii` | A related personal-name entry, not a fourth independent pharmacy |

The [official Mala braća museum account](https://malabraca.com/muzej/) describes approximately 2,000 recipes, pharmaceutical instructions and notes. It identifies pharmacopoeias, travellers, Ragusan captains and physicians as recipe sources, and Venice as a substantial source of drugs. It also reports the loss of much early documentation in the 1667 fire. These are independently inspectable statements about the institution. They do not date every extant recipe, establish exclusive Ragusan ingredients or connect MS 408 with the pharmacy.

### Three-source comparison: documentary, institutional and manuscript evidence

The February “Triple Provenance Lock” combined substring counts, an assembled pharmacy ingredient list and the proposed decoder lexicon. Its rare aloe/rose matches fail source review; the pharmacy list is not a dated, page-level archival inventory; and the decoder's ingredient meanings are assignments within the model. The old 11-match and 32/34 confirmation claims therefore do not provide an independent provenance test.

A defensible future comparison would record each source date, page, original text, commodity sense and transaction type; deduplicate repeated references; sample equivalent alternative-port sources; and freeze the decoder before evaluating held-out readings. It would test complete combinations and procedures, including missing or contradictory matches. Those requirements are proposed work, not a completed source-specificity result.

The historical reports remain explicitly labelled records of earlier work: [V27 report](validation/corpus_comparison/V27_TRIPLE_PROVENANCE_LOCK_REPORT.md), [ingredient cross-match](validation/corpus_comparison/V27_INGREDIENT_CROSSMATCH.md), [statutory study](validation/corpus_comparison/REMAINING_ANALYSES_REPORT_v1.md). The current authority is the [29 November source audit](validation/evidence_audit/V27_SOURCE_AUDIT.md).

### The Ingredient Match

The pharmacy's documented product range provides a concrete comparison with the proposed ZFD readings. The table is complete for the preparations named in the two product sources below. It is not a verified current stock list or a collection of complete recipes: the sources disclose selected ingredients, not full proportions and procedures. Some generic product categories may overlap (P1, P2).

**Audited folio concordance (23 November 2026):** The preferred-LSI run emits `ros` (rose/rosewater) on **f9v (1), f105v (1), and f115v (2)**. These folios also contain emitted oil and water stems. The published recipe-file extraction counts f105v twice, giving five `ros` emissions in total. All figures below refer to the preferred-LSI comparison unless stated otherwise. No complete modern-product recipe identity has been established by this audit.

| Documented preparation | Disclosed ingredient or type | ZFD folio correspondence | Source |
|---|---|---|---|
| Aqua Rosae | Rosewater | `ros` candidates: [f9v](translations/recipes/f9v_recipe.md), [f105v](translations/recipes/f105v_recipe.md), [f115v](translations/recipes/f115v_recipe.md); exact formula unestablished | P1, P3 |
| Rose cream | Rose oil | Same three ingredient-level candidates; no established cream formula | P1, P2, P3 |
| Aqua Rosmarini | Rosemary water | No active rosemary-stem match; rosemary reference entries are excluded from the decoder | P1 |
| Aqua Lavandulae | Lavender water | No specific folio match established | P1 |
| Gold Cream | Beeswax and almond oil | `cer`/`cera` have zero emitted matches; generic oil does not identify almond oil | P1, P2 |
| Rosemary cream | Rosemary preparation | No active rosemary-stem match | P1, P2 |
| Moisturizing cream | Almond-based lotion | No almond-specific folio match established | P1 |
| Anti-wrinkle cream | Cocoa butter and bergamot oil | No ingredient-specific folio match established | P1, P2 |
| Lip balm | Wax and vanilla | No wax/vanilla formula match established | P1 |
| Lavender cream | Named cream; full formula undisclosed | No specific folio match established | P2 |
| Orange cream | Named cream; full formula undisclosed | No specific folio match established | P2 |
| Hand cream | Product category; full formula undisclosed | No specific folio match established; may overlap scented creams | P2 |
| Haemorrhoid ointment | Indication given; formula undisclosed | No specific folio match established | P2 |
| Damaged-skin ointment | Indication given; formula undisclosed | No specific folio match established | P2 |
| Burn ointment | Indication given; formula undisclosed | No specific folio match established | P2 |
| Antifungal liquid | Indication given; formula undisclosed | No specific folio match established | P2 |
| Herpes liquid | Indication given; formula undisclosed | No specific folio match established | P2 |
| Herpes ointment | Indication given; formula undisclosed | No specific folio match established | P2 |

**f13v correction:** The current decoder emits no `ros`, `rosar` or `rosol` on f13v. Its `octrros` token is parsed using `ctrr` (compound mixture), with suffix `s` and residue `oo`. The former rose-cream caption cannot be reproduced from that parse. A raw substring containing `ros` is a different measurement.

<p align="center">
<img src="images/f13v_rose_recipe.jpg" width="400" alt="Voynich Manuscript folio 13v, shown for comparison with the current decoder output.">
<br><em>Folio 13v. The current compiler does not identify a rose-cream recipe on this page. Image: Yale Beinecke Library, public domain.</em>
</p>

**Changes in preparations:** In a 31 March 2024 interview, pharmacist Maja Putica explicitly described changes to ingredients and recipes over the years. She did not identify the individual substitutions, their dates or their causes (P3). A 2015 interview also describes adapting preparation methods to contemporary conditions; it says the recipes had been found about 200 years earlier and their actual dates were unknown (P4).

The documented dates answer different questions. **1667** marks the loss of much early pharmacy documentation in the monastery fire (P5). **1901** marks opening the newly equipped ground-floor pharmacy and a shift toward dispensing mostly industrially prepared medicines (P6). Neither source dates a specific ingredient substitution. The earlier claims that bone oil was replaced by beeswax and that storax was removed after a 1667 supply collapse are withdrawn pending documentary evidence.

The current `stor` output is 108 matches across 72 LSI identifiers, or 132 across 82 identifiers in the published overlapping extraction. Historical theriac is documented by the museum; that does not establish current sale or identify a ZFD theriac recipe (P5). Cold-pressed soaps in the tourism source belong to its general souvenir paragraph and are not attributed to this pharmacy.

**Sources for the product register and chronology**

- **P1:** Dubrovnik Tourist Board, [Natural Cosmetics](https://tzdubrovnik.hr/lang/en/get/suveniri/1384/mediji.html), undated indexed page; the same nine-product list appears in its [2019 visitor guide, p. 43](https://tzdubrovnik.hr/lang/es/get/multimedia/62652/user_files/admin/TZ%20Grad_riviera%20info_informator_ENG.PDF).
- **P2:** Fra Stipe Nosić, [Kreme koje šire slavu ljekarne Male braće](https://dulist.hr/uz-700-obljetnicu-kreme-koje-sire-slavu-ljekarne-male-brace/403184/), 30 April 2017.
- **P3:** Ana Kanazir interviewing pharmacist Maja Putica, [Ljekarna Male braće](https://www.mirovina.hr/price/vijesti/75501/ljekarna-male-brace-bili-smo-u-jednoj-od-najstarijih-ljekarni-u-europi-koja-je-i-zasticeno-kulturno-dobro/vijest), 31 March 2024.
- **P4:** Renata Debeljak, [Samostanska kozmetika](https://sensa.story.hr/Ljepota-i-vitalnost/Ljepota/a6654/Samostanska-kozmetika-rajska-njega-prirodnim-sastojcima.html), 10 November 2015, updated 16 November 2015.
- **P5:** Franciscan Monastery Mala braća, [official museum account](https://malabraca.com/muzej/), consulted in the repository's 23 November 2026 audit.
- **P6:** Fra Stipe Nosić, [Prva muzejska postava 1938. godine](https://dulist.hr/obljetnica-ljekarne-male-brace-prva-muzejska-postava-1938-godine/390564/), 26 February 2017.

The operator's [price-list page](https://ljekarna-dubrovnik.hr/cjenici/) lists a branch file dated 23 November 2026. Its download returned a verification page during the original review, so its contents and current stock were not verified. The dated register above is the available product evidence.

## Reproducibility

```bash
git clone https://github.com/denoflore/ZFD
cd ZFD
python -m pytest
python 06_Pipelines/lexicon_audit.py
python 06_Pipelines/regenerate_corpus.py --check
python validation/compiler_audit/audit_current_corpus.py --output /tmp/zfd-audit.json
python validation/folio_reader/audit_reader.py --output /tmp/zfd-reader-audit.json
```

The saved reader-completion receipt records 97 passing tests. The strengthened recipe check decodes all 244 identifiers twice, verifies the exact committed pages and summary, and rejects missing, changed or unexpected files. The audit separately reports source overlap, hashes, parse-score thresholds and emitted-form counts. The November audit is historical; see the linked integration receipt for the consolidation tests.

For the distinct CSV-pipeline control experiments:

```bash
python validation/blind_decode_test/run_test_v3.py
python validation/transcription_robustness/run_robustness.py
python validation/transcription_robustness/run_layer_stratified.py
python validation/evidence_audit/audit_language_specificity.py --output /tmp/zfd-language-audit.json
python validation/evidence_audit/v27_source_audit.py --fetch --output /tmp/zfd-v27-audit.json
```

[Integration receipts](validation/compiler_audit/INTEGRATION_2026-11-23.md) · [Reader completion and test receipts](validation/folio_reader/COMPLETION_2026-11-23.md) · [Transcription methodology](transcription/METHODOLOGY.md) · [Version history](CHANGELOG.md)

## Folio reader

Generate a browser reader for any of the 244 exact text-source identifiers:

```bash
python zfd_decoder/main.py f88r --out /tmp/zfd-reader
```

Open the generated `f88r_reader.html`. It places the labelled Yale scan beside four aligned reading layers: EVA, ZFD, proposed Croatian forms and English glosses. Search by text or token ID, filter by match type, and select a word to inspect its dictionary row, parser operations and remaining unmatched text. JSON, CSV and Markdown exports accompany the reader.

The source adapter covers 201 exact raw files and 43 additional LSI identifiers. These include 18 whole-page aliases alongside their component panels. All 244 identifiers resolve to labelled scan references; panel IDs retain the parent scan's actual label and do not imply a panel crop. Drawing interruptions remain word boundaries. The reader's auto selection yields 49,359 CSV-pipeline tokens, a separate input/processing measurement from the recipe counts above.

The shipping CSV remains 212 rows / 208 distinct forms. The older folio branch's 185-row / 182-form lexicon is preserved as an explicit `--profile branch-candidates` option, including its 89 forms absent from the shipping CSV. The current parser labels exact matches, partial matches, compound proposals and unresolved tokens separately, preserving unmatched pieces in brackets in the reading layers.

[Reader guide and examples](zfd_decoder/README.md) · [Completion and verification](validation/folio_reader/COMPLETION_2026-11-23.md) · [Candidate reconciliation](zfd_decoder/data/candidates/README.md)

## Documentation

| Research material | Source |
|---|---|
| Historical paper and supplementary material; see current audit for superseded claims | [Paper PDF](papers/ZFD_COMPLETE_PAPER.pdf) · [Markdown](papers/ZFD_COMPLETE_PAPER.md) · [Supplement PDF](papers/ZFD_SUPPLEMENTARY_MATERIALS.pdf) · [Supplement Markdown](papers/ZFD_SUPPLEMENTARY_MATERIALS.md) |
| Method and controls | [Methodology](METHODOLOGY.md) · [January validation](VALIDATION_RESULTS_JAN2026.md) · [November integration](validation/compiler_audit/INTEGRATION_2026-11-23.md) |
| Mapping and palaeography | [Final character map](mapping/FINAL_CHARACTER_MAP_v1.md) · [Glyph correspondences](mapping/GLYPH_MAPPING_GLAGOLITIC_VOYNICH.md) · [Palaeographic paper](papers/VOYNICH_GLAGOLITIC_PALEOGRAPHIC_ANALYSIS.pdf) |
| Comparison corpora | [Corpus study](validation/corpus_comparison/CORPUS_COMPARISON_REPORT_v1.md) · [Historical commodity extraction](validation/corpus_comparison/V27_TRIPLE_PROVENANCE_LOCK_REPORT.md) · [Remaining analyses](validation/corpus_comparison/REMAINING_ANALYSES_REPORT_v1.md) |
| Readings and translations | [Interlinear edition](translations/INTERLINEAR_QUADRILINGUAL.md) · [Croatian rendering](papers/voynich_croatian_complete.pdf) · [Linguistic review](papers/VOYNICH_CROATIAN_REVIEW.pdf) · [Pharmaceutical readings](translations/pharmaceutical/PHARMACEUTICAL_TRANSLATIONS.md) |
| Recipe evidence | [Current recipe index](translations/RECIPE_CORPUS_INDEX.md) · [Historical index](translations/RECIPE_INDEX.md) · [Generated files](translations/recipes/) · [Folio index](FOLIO_INDEX.md) |
| Getting started | [Guide](GETTING_STARTED.md) · [FAQ](FAQ.md) · [Reader](zfd_decoder/README.md) |
| Historical and bibliographic context | [Franciscan pharmacy monograph](10_Supplementary/Ljekarna_Male_Brace_Monograph.md) · [Bibliography](BIBLIOGRAPHY.md) · [Changelog](CHANGELOG.md) |

<a id="historical-provenance-from-ragusa-to-yale"></a>
## Historical provenance and the Ragusan hypothesis

<p align="center">
<img src="images/f1r_title_page.jpg" width="400" alt="Beinecke MS 408 folio 1r.">
<br><em>Folio 1r, bearing the inscription associated with Jacobus Hořčický de Tepenec. Image: Yale Beinecke Library, public domain.</em>
</p>

The proposed origin is an early fifteenth-century Ragusan pharmaceutical setting. Ragusa (modern Dubrovnik) linked the Adriatic, Italian peninsula and wider Mediterranean through commerce. The Franciscan Pharmacy, Ljekarna Male Braće, traces its establishment to 1317. V27 documents independent apothecaries and medical professionals as well, so institutional attribution is not limited to the monastery.

The proposed connection to Croatian Glagolitic shorthand, the reported pharmaceutical readings and the documentary comparisons motivate the hypothesis of a Ragusan production setting. They do not yet establish the place where the parchment was prepared, the author, the exact pharmacy or the manuscript's departure route.

The early provenance reconstruction considers the movement of manuscripts through Franciscan scholarly networks, merchant connections and Central European collections. It also considers competing scenarios for how the manuscript reached Rudolf II's circle. These are candidate routes, not a demonstrated continuous chain. The later inscription associated with Hořčický, a court pharmacist and physician, is a relevant ownership clue; it does not establish the book's genre or the direction of any transfer between him and Rudolf.

The later history includes the correspondence of Georg Baresch and Johannes Marcus Marci with Athanasius Kircher, the manuscript's presence in Jesuit collections, its acquisition by Wilfrid Voynich in 1912 and its eventual donation to Yale in 1969. The [Yale catalogue](https://collections.library.yale.edu/catalog/2002046) is the entry point for the physical manuscript and digitized images.

The 1667 Dubrovnik earthquake and subsequent monastery fire destroyed much of the Franciscan library and early pharmacy documentation, according to the [official museum account](https://malabraca.com/muzej/). The archive loss limits reconstruction of individual formula histories; it does not prove that MS 408 belonged to that archive. The earlier narrative, including alternative ownership scenarios, remains recoverable in the [pre-reorganization README](https://github.com/denoflore/ZFD/blob/da6f48156209eceb8834219219b78f30c3a5029b/README.md). See the [pharmacy monograph](10_Supplementary/Ljekarna_Male_Brace_Monograph.md) and [bibliography](BIBLIOGRAPHY.md) for the extended historical context.

<p align="center">
<img src="images/f85v_86r_rosette_foldout.jpg" width="600" alt="The Voynich manuscript rosette foldout, folios 85v and 86r.">
<br><em>Folios 85v–86r. The rosette foldout is an example of the manuscript's complex visual organization. Its functional interpretation remains a research question. Image: Yale Beinecke Library, public domain.</em>
</p>

## Publication and version history

| Date | Event |
|---|---|
| August 2025 | Initial pre-release of the decipherment hypothesis |
| September 2025 | Changelog and versioned record begin (v1.0 shape-based mapping, superseded) |
| January 31, 2026 | Public GitHub repository opens: Master Key v1.1, README, frozen lexicon |
| February 4, 2026 | 15th-century Ragusan Croatian Proof Kit v1.0 |
| February 6, 2026 | Honesty audit (92.1% corrected coverage), unified lexicon, V27 Triple Provenance Lock |
| February 7, 2026 | Complete paper v2.0; Nature submission (tracking #2026-02-03422) |
| June 9, 2026 | Validation audit v4.3: config pinning, dual-config blind decode, robustness, decoy tests |
| August 25, 2026 | Canonical lexicon v3 regeneration of 244 recipe files, including whole-page and panel representations; verification suite |
| November 21, 2026 | Transcription compiler audit and corpus regeneration proposed in PR #8 |
| November 23, 2026 | Integrated the compiler fixes; corrected report denominators; repaired shared EVA tokenization; reran controls; added recipe source accounting and pharmacy product concordance |
| November 29, 2026 | Corrected Glagolitic Unicode output and language-test input omissions; withdrew false V27 commodity attestations; documented dated Croatian medical comparanda and statistical limitations |

The chronology records the development and dissemination of the hypothesis, not independent peer-review acceptance. Earlier documents retain their original measurements and interpretations under explicit historical labels; consult the [29 November evidence audit](validation/evidence_audit/REPORT.md) and linked compiler audit for current results. Exact version-by-version history with preserved corrections and negative results: [CHANGELOG.md](CHANGELOG.md).

## License

Code, methodology, and statistical data are released under the **MIT License**.

The Latin-script Croatian transliterations and English translations of the Voynich Manuscript are **copyright (c) 2026 Christopher G. Zuger. All rights reserved.** The original Voynich Manuscript is public domain. The methodology and code are MIT. The transliterations and translations are original creative works and may not be reproduced or used commercially without written permission. See [LICENSE](LICENSE) for details.

## Credits

**Research & Decipherment:** Christopher G. Zuger<br>
**Croatian Validation:** Georgie Zuger (professional translator-interpreter, 40+ years)<br>
**Contact:** info@denoflore.com<br>
**Grammatical Framework:** Friday (GPT-5.2)<br>
**Implementation & Analysis:** Claudette (Claude Opus 4.5)<br>
**Validation & Grounding:** Curio (Gemini Pro 3)

### Image Sources

All folio images are from the **Yale University Beinecke Rare Book & Manuscript Library** digital collection of MS 408 ("Voynich Manuscript"), accessed via IIIF. The manuscript is pre-1500 and in the public domain. High-resolution scans are available at [collections.library.yale.edu/catalog/2002046](https://collections.library.yale.edu/catalog/2002046).

For photographs of the Franciscan Pharmacy museum and interior, see [Wikimedia Commons: Franciscan Church and Monastery in Dubrovnik](https://commons.wikimedia.org/wiki/Category:Franciscan_Church_and_Monastery_in_Dubrovnik_-_Museum).
