# Frozen-key language comparison, 3 December 2026

This directory preserves the completed independent diagnostic requested on 3 December 2026. It tests the existing Croatian-developed key against seven existing dictionary resources. The measured advantage over the supplied modern Czech and Slovak resources is conditional on that design. It does not identify the Voynich language, exclude medieval alternatives, or quantify Ragusan provenance. See [the published report](../evidence_audit/FROZEN_LANGUAGE_COMPARISON_2026-12-03.md) for all contrasts, adverse controls and historical comparison sources.

The computation used repository commit `44730e61a7649a237a8d38b7108869508d899eed`. All five scientific source files below are unchanged from the independently verified diagnostic package. [PROTOCOL.md](PROTOCOL.md) is the original pre-execution record, including its original instruction to keep the run separate and unpublished. Publication was explicitly authorized later on 3 December 2026; the protocol and scientific results have not been rewritten to reflect that administrative change. Access troubleshooting records are outside this public scientific bundle.

## Evidence

- [Published report](../evidence_audit/FROZEN_LANGUAGE_COMPARISON_2026-12-03.md): methods, results, limitations and source links. The existing report is linked rather than duplicated.
- [PROTOCOL.md](PROTOCOL.md): frozen design recorded before execution.
- [run_comparison.py](run_comparison.py): original standalone driver.
- [results.json](results.json): complete measurements, seeds, input hashes and source manifests.
- [numeric_evidence.npz](numeric_evidence.npz): all per-type/source evidence and bootstrap arrays.
- [verification_receipt.json](verification_receipt.json): independent agent reconstruction and targeted implementation checks; accepted within the stated conditional scope.
- [MANIFEST.sha256](MANIFEST.sha256): hashes of this published package.

## Later audit supplement

[AUDIT_FOLLOWUP.md](AUDIT_FOLLOWUP.md), [audit_sensitivities.py](audit_sensitivities.py) and [audit_sensitivities.json](audit_sensitivities.json) record separately labelled retrospective controls and publication checks. They do not change the original protocol, data or primary results.

## Reproduce

Use two directories: a checkout containing this published package, and a separate clean source checkout at the pinned commit. The run was performed with Python 3.12.16 and NumPy 2.3.5.

From a checkout containing this directory, run:

```bash
python -m venv /tmp/zfd-language-env
/tmp/zfd-language-env/bin/python -m pip install numpy==2.3.5

git clone https://github.com/denoflore/ZFD.git /tmp/zfd-language-source
git -C /tmp/zfd-language-source checkout --detach 44730e61a7649a237a8d38b7108869508d899eed

mkdir -p /tmp/zfd-language-reproduction
cp validation/language_comparison_2026_12_03/PROTOCOL.md /tmp/zfd-language-reproduction/
/tmp/zfd-language-env/bin/python validation/language_comparison_2026_12_03/run_comparison.py \
  --repo /tmp/zfd-language-source \
  --output /tmp/zfd-language-reproduction
```

Choose unused directory names if these paths already contain work. Keep outputs outside the pinned source checkout: the driver asserts its source revision and clean status before and after execution. The exact numeric arrays and reported statistics can be reconstructed; timestamps and elapsed time in a new results file will differ. The publication manifest verifies the original recorded bytes, not the bytes of a new run.

To verify the published files, run `sha256sum -c MANIFEST.sha256` inside this directory. NumPy is needed to open the numeric evidence. This package does not add or redistribute dictionaries or full historical source texts; those inputs remain in the pinned repository or at the cited source locations.
