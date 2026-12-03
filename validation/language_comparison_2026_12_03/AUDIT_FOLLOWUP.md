# Immediate audit follow-up, 3 December 2026

This supplement records checks of the completed independent audit `a94a4d1a-8db0-832d-abd5-73ac42cdc5a6` (completed 10:43:48 Eastern), plus direct verification of the subsequently published bundle at commit [4bc2d1224050d8a8108c0e96ac8c021dc805c037](https://github.com/denoflore/ZFD/commit/4bc2d1224050d8a8108c0e96ac8c021dc805c037). It adds retrospective controls; the [primary protocol](PROTOCOL.md), original arrays, driver and verification receipt remain unchanged.

## A53–A54: publication and reproduction

An independent reviewer read all 12 files in the publication commit through an isolated public checkout, checked byte counts, SHA-256 and Git blob identities, and confirmed exactly 11 additions and one modified report. All five original scientific files are byte-identical to the reviewed package, all 12 NPZ members agree, and the package manifest passes. No unrelated repository files were changed.

The main researcher separately executed every Python fixture in the published physical-reference report and the compact language reproduction in the central report. All assertions passed. The compact version regenerated the complete real-hit, null-hit, token-weight, source-count, word-type-bootstrap and source-bootstrap arrays exactly. This tests the separately published compact code as well as the retained original driver. These are computational checks, not external scholarly acceptance.

## A55: frequent-word sensitivity reproduced

All 8,079 single-type exclusions leave both Croatian-minus-Czech and Croatian-minus-Slovak prefix-lift point estimates positive. Removing the 50 most frequent types excludes 11,940/37,892 tokens, or 31.51%. Both differences remain positive:

| Most frequent types removed | Croatian minus Czech | Croatian minus Slovak |
|---:|---:|---:|
| 0 | 1.028682 | 0.736190 |
| 1 | 0.946149 | 0.659227 |
| 5 | 0.849084 | 0.592865 |
| 10 | 0.678251 | 0.594584 |
| 20 | 0.744319 | 0.703629 |
| 50 | 0.442972 | 0.500788 |

These are retrospective point-estimate sensitivities, not fresh samples or significance tests. Frequency ties are ordered by lexical word type in the executable receipt.

## A56: numbered-prefix grouping reproduced

Grouping the 226 source identifiers by `^(f\d+)` yields 102 numbered-prefix groups. The audit's reported endpoints reproduce to the published precision using lexicographically sorted group IDs, NumPy seed 2026120304 and 4,000 shared bootstrap replicates. The ordering is recorded because a seed without its population ordering does not fix the sampled groups. These are computational groups; their independent physical or scribal status has not been newly established.

| Croatian compared with | Conditional six-contrast adjusted prefix-lift interval |
|---|---|
| Slovenian | [0.362145, 0.726050] |
| Czech | [0.848254, 1.227288] |
| Slovak | [0.598705, 0.880597] |
| Polish | [0.527954, 0.882437] |
| Italian | [-0.015872, 0.298023] |
| Latin | [-0.413952, 0.041031] |

This resampling changes the question from variability across weighted word types to variability across grouped source contributions. It does not supersede the primary analysis, whose Slovenian and Polish adjusted intervals include zero. Neither analysis incorporates model-selection, historical-resource or transcription uncertainty. No probability of language or geography follows.

Run `python audit_sensitivities.py` in this directory with NumPy 2.3.5. Its output reproduces [audit_sensitivities.json](audit_sensitivities.json), including every interval endpoint and the exclusion checks. The script consumes the unchanged original numeric evidence and verifies its hash first.

## A57–A58 and remaining coverage

The central report now distinguishes the surviving Prague volume XVII A 1 from the Spiš Matthew fragment held in Košice. They belong to the same Bible tradition but are different surviving objects. Sources: [Manuscripta notes](https://manuscripta.cz/manuscript/KNM_1_D_c_1-1/), [Stankovska's study summary, pp. 117–118](https://www.ics.cas.cz/upload/__files/LFsum138_1a2_stankovska.pdf), and [Ivanič and Kralčák 2016, pp. 174 and 184](https://hrcak.srce.hr/en/file/259644). The correction does not change the language statistic.

The earlier audit independently rechecked the historical recipe/reference sources. This immediate pass replayed their published fixtures and retained A46–A52, rather than claiming another physical manuscript inspection. The newer [Bohemian validation](../ragusan_context/BOHEMIAN_COMPARANDA_VALIDATION_2026-12-03.md) provides source-level checks and preserves its catalogue conflicts.

**Coverage boundary:** this pass covers the published changes and completed audit identified above, not future hourly discoveries or inaccessible older source reports. The [three unrecovered original reports](../ragusan_context/PUBLICATION_BACKLOG_2026-12-03.md) remain pending. Existing canonical claim files and decipherment rules are unchanged; their scientific admission requirements remain open. No absent ledger or truncated source result is represented as fully reviewed.
