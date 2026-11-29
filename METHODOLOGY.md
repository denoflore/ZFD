# Methodology

**Current method review: 29 November 2026.** ZFD tests a proposed Croatian Glagolitic-derived medical shorthand. This document describes the implemented analyses, their evidential scope and the next discriminating tests. The [earlier methodology](https://github.com/denoflore/ZFD/blob/d69d806ea50a4c164c2597b5d4a6ccf22a0c5a5f/METHODOLOGY.md) remains available as research history.

<!-- zfd-evidence-status
evidence_status: legacy_eva_derived_hypothesis
primary_input: inherited_transcription
image_native_confirmed: false
translation_confirmed: false
provenance_confirmed: false
-->

## 1. Claims and comparisons

Each claim needs a comparison that can actually contradict it. “Meaningless or encrypted beyond recovery” is not one statistical null distribution. The implemented tests use specific perturbations, dictionaries or text generators; their conclusions apply to those comparisons.

| Claim | Appropriate evidence | Current position |
|---|---|---|
| The inherited text contains reproducible structure | Fixed rules, source accounting and suitably matched nulls | Parser and control results are reproducible |
| The handwriting is Glagolitic-derived | Dated image exemplars, declared geometric features, competing scripts and unseen hands | Comparative review and target recognition incomplete |
| The language is Croatian | Historical grammatical diagnostics and matched competing-language models on unseen material | Corrected dictionary comparison finds no demonstrated Croatian advantage |
| The text conveys medical instructions | Independently assessed complete readings, ingredient/procedure relations and order-sensitive semantics | Candidate interpretations; parser scores do not adjudicate meaning |
| The manuscript was made in Ragusa | Discriminating local evidence, codicology and documentary provenance | Unresolved; the former commodity-count argument is withdrawn |

The [Croatian evidence dossier](validation/PROOF_KIT_RAGUSAN_CROATIAN_v1.md) gives the linguistic argument and exact remaining tests. The [medical comparanda register](docs/CROATIAN_MEDICAL_COMPARANDA.md) identifies relevant historical witnesses.

## 2. Source and model separation

Image-native recognition begins with registered manuscript pixels and records unresolved signs. The inherited-transcription pipelines begin with EVA readings made elsewhere. An output from the latter is not independent confirmation of the former.

Three implementations serve different purposes:

- `transcription/scripts/batch_transcribe.py`: orthographic transcription evaluated against retained project hand anchors.
- `06_Pipelines/zfd_decoder_v2.py`: recipe extraction using unified lexicon v3, with score classes and unmatched residue.
- `zfd_decoder/src/pipeline.py`: CSV-lexicon reader and control experiments, with explicit exact, partial and compound matches.

The legacy Glagolitic renderer is an additional representation of inherited text. Its corrected Unicode letters do not make it an image recognizer. Preserve the source, model and lexicon in every reported result.

## 3. Corpus accounting

The canonical recipe edition has 244 source IDs, including whole-page aliases and panels. Its 48,379 tokens are an overlapping source union. The recipe audit's preferred-LSI comparison has 226 IDs and 36,959 tokens.

The corrected language audit uses the reader's source adapter and cleaned word-boundary tokenizer. It selects 5,221 LSI records across 226 IDs and counts 37,892 tokens and 8,079 distinct word types. Its clean-raw sensitivity has 43,246 tokens and 8,386 types across 201 files. These are different processing definitions; label each denominator rather than treating them as interchangeable manuscript word counts.

The difference between recipe-LSI and language-LSI tokenization is retained and documented, so reproducing the published edition does not silently change its evidence. See [recipe accounting](validation/compiler_audit/COMPILER_AUDIT_2026-11-23.md) and [language audit](validation/evidence_audit/REPORT.md).

## 4. What the scores measure

Recipe `fully_resolved` and `partially_resolved` are parser-score categories. They can include unmatched residue. The score is not calibrated semantic confidence. The stricter no-residue count is reported separately.

The v3 control experiment's historical “coherence” score weights the known-stem ratio (30%), capped operator-type diversity (25%), capped model-gloss-category diversity (25%) and mean assigned confidence (20%). Each diversity term is the number of distinct types divided by five, capped at one. The known-stem ratio uses tokens with a known or unknown stem as its denominator. The score is insensitive to word order: a seeded permutation left it exactly unchanged in all five folios under both configurations. It therefore measures compatibility with the assigned parser vocabulary, not sentence syntax, recipe sequence or independent translation quality.

The fixed-configuration comparison retains 5/5 frozen and 4/5 shipping folios under the original per-comparison rule. With 30 simulations, empirical p-values cannot be smaller than `1/31`. None of the stored empirical comparisons passes Holm correction over the 15 tests per configuration. Report effect sizes and both scopes, without calling the five reused folios a new blind semantic trial.

## 5. Language comparison

The new [audit script](validation/evidence_audit/audit_language_specificity.py) retains the existing candidate key and dictionary scoring. It corrects source handling and the dictionary-header reader, preserves the June snapshot and hashes the sources, key, dictionaries and code. The exact tier accepts a complete candidate of at least three characters that equals a stored dictionary entry. The primary `prefix4` tier accepts those exact matches plus complete candidates of at least four characters that are prefixes of stored entries. It does not truncate every candidate to its first four characters. Each dictionary is compared with its own shuffled null.

Dictionary entries are heterogeneous: the Hunspell lists are not expanded into all inflections, and the Latin list contains stems. The original ASCII folding is retained, including its loss of characters such as Polish `ł`; this is not a language-neutral representation of every alphabet. Character shuffling also disrupts EVA digraphs. Null calibration does not equalize historical vocabulary, morphology or dictionary representation.

The audit uses three null shuffles per type and 500 paired word-type bootstrap resamples. Each sampled type retains its occurrence weight, and all languages share the same bootstrap resamples. The 95% percentile intervals are conditional on the fixed null draws and dictionary resources; they omit uncertainty from the null-generation step, page/hand sampling and model selection. Paired language differences are exploratory and unadjusted for multiple comparisons. These are not manuscript-level confidence intervals or probabilities that a language is correct.

The primary paired comparisons do not demonstrate Croatian superiority. This does not falsify every historical Croatian model; it does remove generic dictionary matching as a positive identification result. A new historical-language trial must use comparable resources, equal model-fitting opportunities, explicit grammatical diagnostics and genuinely unseen evaluation material.

## 6. Palaeography and historical context

Compare both shapes and writing behaviour with exact dated examples. Do not infer that a glyph is an abbreviation merely because a decoder expands it. The current hand study records uncertainty, and the corrected perturbation and robustness tests are non-discriminating. [Script evidence](WHY_GLAGOLITIC.md).

For archival comparisons, bind a claim to a source edition, printed page, dated record and text span. Separate raw OCR hits, contextually verified terms, proposals and completed transactions. The [V27 source audit](validation/evidence_audit/V27_SOURCE_AUDIT.md) shows why substring totals and nested search counts cannot establish a commodity inventory. Modern pharmacy products require their own dates and cannot be treated as unchanged medieval recipes.

## 7. Human review, independence and preregistration

The project records Croatian-language feedback and AI-assisted review. Those records are useful for generating or challenging readings. They are not a substitute for published item-level adjudications with competing interpretations, reader agreement and held-out outcomes. AI output is not an independent manuscript witness.

A rule documented after data inspection is retrospective, even when it is explicit and reproducible. Reserve “preregistered” for an independently timestamped protocol fixed before its evaluation data are inspected. Record all tuning, exclusions and failed predictions. The present proposed historical-language study has not yet been completed as a preregistered blind test.

## 8. Reproduce the current checks

Use the environment setup in the [repository guide](README.md#clean-windows-setup). From the repository root:

```bash
python -m pytest -q -p no:cacheprovider
python 06_Pipelines/regenerate_corpus.py --check
python validation/compiler_audit/audit_current_corpus.py --output /tmp/zfd-recipe-audit.json
python validation/folio_reader/audit_reader.py --output /tmp/zfd-reader-audit.json
python validation/evidence_audit/audit_language_specificity.py --output /tmp/zfd-language-audit.json
python validation/evidence_audit/v27_source_audit.py --help
```

The [29 November report](validation/evidence_audit/REPORT.md) records executed commands, outcomes, input identities and corrections. The older `validation/run_all.py` and phase outputs remain historical exploratory analyses, not a combined probability that the decipherment is correct.
