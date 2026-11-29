# Contributing to ZFD

ZFD investigates a Croatian Glagolitic-derived pharmaceutical reading of the Voynich Manuscript. Contributions should make its sources, transformations and tests easier to inspect, including evidence that contradicts a proposed reading. The [research overview](RESEARCH_OVERVIEW.md) and [Croatian evidence dossier](validation/PROOF_KIT_RAGUSAN_CROATIAN_v1.md) distinguish current observations from language and provenance hypotheses.

## Reproduce the current software

Clone the repository and follow the environment setup in [README](README.md#clean-windows-setup). Run these commands from the repository root with the configured Python interpreter:

```bash
python -m pytest -q
python 06_Pipelines/lexicon_audit.py
python 06_Pipelines/regenerate_corpus.py --check
python validation/compiler_audit/audit_current_corpus.py --output build/compiler-audit.json
```

The integrated pytest paths are declared in [pytest.ini](pytest.ini). The lexicon audit checks entry accounting. The recipe check and compiler audit compare generated content with the committed outputs; the audit also separates the canonical recipe union from the preferred-LSI comparison. Its JSON records configuration, source hashes, denominators and differences. These commands verify software and data integrity, not independently adjudicated translation accuracy. The compiler audit writes only the requested receipt; `regenerate_corpus.py --check` does not overwrite the recipes.

For an inspectable reading with token-level provenance:

```bash
python zfd_decoder/main.py f88r --out build/f88r-reader
python validation/folio_reader/audit_reader.py --output build/reader-audit.json
```

Open `build/f88r-reader/f88r_reader.html` and inspect the accompanying JSON, CSV and Markdown. The [reader guide](zfd_decoder/README.md) documents explicit source and lexicon profiles. The [current recipe index](translations/RECIPE_CORPUS_INDEX.md) lists the separate recipe route's source identifiers and counts. Neither a reader match nor a recipe's parser score establishes that its Croatian or English interpretation is correct.

Historical experiments under `validation/` remain available for reproduction, but `validation/run_all.py` is not the current integrated verification command. Use each experiment's declared input selection, configuration and interpretation limits.

## Report an error or a competing reading

Useful issues include transcription disagreements, mapping inconsistencies, unmatched material, statistical defects, incorrect source attributions and alternative linguistic analyses. Include:

1. The commit, script, source selector, lexicon/profile and any options used.
2. The exact source identifier and line/token reference; provide the manuscript image reference when the observation concerns handwriting.
3. The original EVA or independently read text, complete emitted token record and retained residue where relevant.
4. The proposed correction, reproducible calculation or historical source with page and entry details.
5. The scope of the claim: software behaviour, a word identification, grammar, script or regional provenance.

For linguistic changes, cite independently attested historical forms and state whether the example was used to choose the mapping. Preserve unsuccessful cases and compare plausible alternatives under the same rules. Modern dictionary resemblance and project-assigned `CONFIRMED` labels are not independent evidence that a manuscript word has been identified.

## Code and documentation contributions

Work on a feature branch and submit a pull request explaining the concrete problem, changed behaviour and verification. Keep parser, lexicon and source-selection changes explicit. Update affected generated artifacts through their documented generators, and retain provenance for changed outputs. Run the integrated checks above; add focused regression tests when a behavioural defect or evidence-accounting error needs protection.

Documentation should use candidate-reading language wherever interpretation remains unresolved. Consult the [image-native guide](docs/IMAGE_NATIVE_OCR.md), [evidence dossier](validation/PROOF_KIT_RAGUSAN_CROATIAN_v1.md) and [licence](LICENSE) before adding assets or making new accuracy claims.

## Academic citation

The repository's existing citation is retained below. Include the exact commit or release and the specific dataset or experiment used, since methods and evidence status change. The historical title is a bibliographic label, not a finding that the language has been independently established.

```bibtex
@misc{zuger2026voynich,
  author = {Zuger, Christopher G. and Zuger, Georgie},
  title = {Decipherment of the Voynich Manuscript: Angular Glagolitic Cursive and 15th-Century Croatian Pharmaceutical Notation},
  year = {2026},
  publisher = {GitHub},
  url = {https://github.com/denoflore/ZFD}
}
```

## Contact

For questions about the methodology or findings, open a GitHub issue or email info@denoflore.com.
