# ZFD validation and evidence

Run current checks from the repository root using the environment described in [README](../README.md#clean-windows-setup).

## Current entry points

| Surface | Purpose |
|---|---|
| [29 November evidence audit](evidence_audit/REPORT.md) | Corrected language comparison, source checking, Unicode repairs and verification |
| [Applied Deep Research](deep_research_followup/REPORT.md) | Verified additions, research-report corrections and current-rule/prior-processing audit |
| [Croatian evidence dossier](PROOF_KIT_RAGUSAN_CROATIAN_v1.md) | Linguistic argument and diagnostic tests still needed |
| [Compiler/recipe audit](compiler_audit/INTEGRATION_2026-11-23.md) | Source accounting, parse-score definitions and exact generated outputs |
| [Folio reader audit](folio_reader/COMPLETION_2026-11-23.md) | Reader completion and export checks |
| [V3 fixed-parser controls](blind_decode_test/results_v3/V3_DUAL_CONFIG_REPORT.md) | Historical per-comparison results; interpret with the new evidence audit |
| [Image-native status](../docs/PROVENANCE_STATUS.md) | Recognition, gold-set and translation state |
| [Integration receipt](integration/INTEGRATION_2026-11-28.md) | Branch integration and software verification |

```bash
python -m pytest -q -p no:cacheprovider
python 06_Pipelines/regenerate_corpus.py --check
python validation/compiler_audit/audit_current_corpus.py --output /tmp/zfd-recipe-audit.json
python validation/folio_reader/audit_reader.py --output /tmp/zfd-reader-audit.json
python validation/evidence_audit/audit_language_specificity.py --help
python validation/evidence_audit/v27_source_audit.py --help
```

## Historical exploratory analyses

The numbered `phase*.py` tools, `run_all.py`, CATMuS report, visual annotations and older result snapshots document earlier experiments. They use different inputs and scoring conventions. They are not a combined proof of language or semantic translation. In particular, the CATMuS comparison is not an independently established medieval Croatian corpus validation.

The current [statistics guide](../STATISTICS.md) supersedes the former coverage, phonotactic and spatial-correlation headlines. Preserved reports contain their original observations and claims; the dated evidence audit records corrections rather than silently changing historical result files.
