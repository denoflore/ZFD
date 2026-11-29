# Current measurements and what they establish

**Reviewed 29 November 2026.** Each result below names its source and scoring rule. The [earlier statistics page](https://github.com/denoflore/ZFD/blob/d69d806ea50a4c164c2597b5d4a6ccf22a0c5a5f/STATISTICS.md) remains in history; its 92.1% headline is not the current recipe measurement.

## Reproduced corpus measurements

| Measurement | Numerator / denominator | Meaning |
|---|---:|---|
| Compiler agreement with project hand anchors | 621 / 735 = 84.4898% | Agreement with five anchors that informed the rules |
| Recipe score ≥0.30, canonical union | 46,578 / 48,379 = 96.2773% | Full-or-partial parser matches; overlapping sources retained |
| Recipe score ≥0.30, preferred LSI | 35,568 / 36,959 = 96.2364% | Same parser on the declared comparison selection |
| Recipe tokens with no unmatched residue, canonical union | 12,707 / 48,379 = 26.2655% | All characters accounted for by the parser, without a correctness claim |
| Recipe tokens with no unmatched residue, preferred LSI | 9,897 / 36,959 = 26.7783% | Same stricter accounting on preferred LSI |
| Reproducible recipe files | 244 / 244 | Exact generated output, not 244 independently translated pages |

[Definitions and original receipt](validation/compiler_audit/RESULTS_2026-11-23.json) · [29 November recheck](validation/evidence_audit/REPORT.md).

The older claim that subtracting a random match rate from coverage yields a percentage of “definite structural signal” is withdrawn. A difference in rates does not classify individual observed matches as true or false, nor does it identify a language. The reported 92.1−25.3 difference is 66.8 percentage points; it was also previously printed as 66.9.

## Fixed-parser controls

| Configuration | Mean real score | Mean character-shuffled score | Folios meeting the original per-comparison gates |
|---|---:|---:|---:|
| Frozen CSV lexicon, no compounds | 0.716 | 0.529 | 5/5 |
| Shipping CSV lexicon, compounds enabled | 0.904 | 0.815 | 4/5 |

These are unweighted means over five reused folios. The “coherence” score counts parser properties and was exactly unchanged by a seeded word-order permutation in all ten folio/configuration cases. It does not measure sentence coherence. All 30 stored empirical p-values are at the simulation floor `1/31 ≈ 0.0323`; none survives Holm adjustment within the 15 comparisons per configuration. Thirty null simulations cannot resolve the first Holm threshold of `0.05/15`, so this diagnostic does not establish equality with the null. The original unadjusted labels remain reproducible and are reported as such. [Control receipt](validation/blind_decode_test/results_v3/v3_dual_config_results.json) · [new diagnostics](validation/evidence_audit/LANGUAGE_AUDIT_2026-11-29.json).

## Corrected language comparison

The primary comparison uses 226 preferred-LSI identifiers, 5,221 selected records, 37,892 cleaned tokens and 8,079 types. It retains the existing candidate key and dictionary matching rules. The token count differs from the recipe pipeline because its source/word-boundary handling differs.

The primary `prefix4` tier accepts either an exact stored-entry match for a complete candidate of at least three characters, or a complete candidate of at least four characters that is a prefix of a stored entry. It does not compare only the first four characters of every candidate.

| Dictionary | Primary `prefix4` lift over its shuffled null | Conditional 95% interval |
|---|---:|---:|
| Croatian | 3.754 | [2.710, 5.514] |
| Slovenian | 3.243 | [2.447, 4.329] |
| Czech | 3.163 | [2.513, 4.006] |
| Slovak | 3.209 | [2.494, 4.099] |
| Polish | 3.750 | [2.958, 4.853] |
| Italian | 3.849 | [2.861, 5.393] |
| Latin | 5.678 | [3.816, 8.153] |

All six paired 95% intervals for Croatian-minus-control lift include zero. The 500 paired resamples draw word types, retaining their occurrence weights, conditional on three fixed null shuffles per type. These are unadjusted exploratory intervals, not probabilities of language identity.

The clean-raw sensitivity contains 43,246 tokens and 8,386 types across 201 files; its Croatian lift is 4.154 and Latin lift is 4.409. Primary exact-entry lifts are 3.534 for Croatian and 8.951 for Latin. These checks do not establish a general Croatian advantage, and a larger dictionary-match lift does not identify Latin as the manuscript language. See the complete [language audit](validation/evidence_audit/REPORT.md) for uncertainty, dictionary limitations and reproducible inputs.

## Findings that must remain negative or unresolved

- **Noise robustness:** the null decoder also retains coverage while stem identity degrades. The fingerprint is non-discriminating.
- **Layer perturbation:** the operator effect is stronger on shuffled text, so the test does not validate manuscript semantics.
- **Preparation markers:** correcting the f75–f102 source range gives 908 `al` and 939 `ar` substring occurrences, a ratio of 0.966986. The legacy directional heuristic remains unmet; the unbalanced equipment sample does not supply a semantic association test. [Selection receipt](validation/evidence_audit/PHASE5_SELECTION_2026-11-29.json).
- **Phonotactics:** the historical vowel/consonant-run filter is not a Croatian phonotactic validator; it accepts invented strings and rejects legitimate syllabic-r forms.
- **V27 commodity counts:** raw substrings, nested counts, unrelated words and OCR errors invalidate the earlier aggregate corroboration. Use [verified source contexts](validation/evidence_audit/V27_SOURCE_AUDIT.md).
- **AI or native-speaker agreement:** reported review does not constitute a calibrated statistical test of the complete decipherment.

The most useful external addition is the [dated Croatian medical comparison class](docs/CROATIAN_MEDICAL_COMPARANDA.md). It supplies appropriate material for a future discriminating grammatical test; it has not been scored as a successful Voynich identification.
