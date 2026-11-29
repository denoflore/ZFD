# ZFD fixed-parser controls

## Current interpretation

Use the [29 November evidence audit](../evidence_audit/REPORT.md#3-what-the-old-coherence-score-measures) for the current interpretation. Historical v1/v2/v3 outputs remain linked below.

The score called coherence measures assigned stem matches, operator and gloss-category diversity, and model-assigned confidence. It contains no independent judgement of sentence grammar, procedural order or meaning. Word-order permutation leaves it unchanged. The results therefore cannot settle the degrees-of-freedom criticism or establish a successful decipherment.

The clean-input v3 controls retain **5/5 folios for the frozen CSV lexicon** and **4/5 for the shipping CSV lexicon** under their original per-comparison rules. These are historical within-experiment labels. The later audit records that none survives its post hoc Holm multiplicity diagnostic, and that 30 null draws per comparison limit the smallest plus-one empirical p-value to 1/31. Non-rejection does not establish equivalence. The separate noise test remains NON-DISCRIMINATING.

The tests compare decoder behaviour under specified perturbations. They do not establish Croatian language, pharmaceutical meaning, geographic origin, or general specificity against all alternative inputs. Freezing the code at execution does not establish an independently held-out evaluation.

## Reproduce and inspect

Run from the repository root:

    python validation/blind_decode_test/run_test_v3.py --help
    python validation/deep_research_followup/audit_reading_readiness.py --output /tmp/zfd-reading-readiness.json

The historical v3 command writes to its fixed results_v3 directory and has no output-path option. Reproduce it in a disposable checkout, then compare the outputs with the committed historical receipts.

The [readiness audit](../deep_research_followup/REPORT.md#executed-readiness-audit) inventories 244 current source IDs with prior processing records and records both active parser families separately. It does not run a new semantic experiment or certify an unseen split.

## Historical results

| Version | Archived purpose | Current qualification |
|---|---|---|
| [v1.1](results/BLIND_DECODE_REPORT.md) | Word-position permutation | Demonstrates score order invariance, not meaningful syntax |
| [v2](results_v2/V2_VOCABULARY_SPECIFICITY_REPORT.md) | Synthetic-EVA, character-shuffle and random-Latin comparisons | Original exploratory report; superseded as a current interpretation |
| [v3](results_v3/V3_DUAL_CONFIG_REPORT.md) | Clean input and separate frozen/shipping configurations | Preserve original gates and apply the later audit's limits |

[Experiment history](BLIND_DECODE_TEST_LOG.md) records the original tokenizer and protocol changes. Original reports remain identifiable historical artifacts.

## Stronger evaluation

Separate independent image readings and linguistic/semantic adjudication from candidate rules. Declare source exposure, manuscript units, controls and success criteria in advance. Score complete procedures and grammatical relations, retain unresolved tokens, and distinguish observed text from a phrase assembled by adding unstated words. Freeze later revisions as new models before their next independent evaluations.

The recipe JSON decoder is separate from this CSV pipeline. Its coverage percentages cannot be substituted for this experiment's scores or for independently established translation accuracy.
