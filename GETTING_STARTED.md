# Getting started with ZFD

The quickest useful entry point is an inspectable folio reader. It shows exactly how the candidate reading was produced and which source characters remain unmatched.

## 1. Set up the environment

Clone the repository and follow the platform-specific environment setup in [README](README.md#clean-windows-setup). Run the commands below from the repository root with that environment's Python interpreter.

## 2. Open a candidate reading

```bash
python zfd_decoder/main.py f88r --out /tmp/zfd-reader
```

Open the generated `f88r_reader.html`. On Windows, replace `/tmp/zfd-reader` with a writable local output directory. JSON, CSV and Markdown exports accompany the HTML.

The reader aligns the labelled Yale scan, inherited EVA source, ZFD forms, proposed Croatian reading and English glosses. Select a token to inspect its lexicon row, match type and parser operations. Unmatched pieces remain visible in brackets.

## 3. Understand which model you are viewing

| Layer or program | What it does |
|---|---|
| Inherited EVA | Represents an existing reading of manuscript signs |
| ZFD orthographic transcription | Applies the project's proposed character/cluster rules |
| CSV reader | Generates token-level candidate readings with explicit match provenance |
| Recipe decoder | Uses unified lexicon v3 and a separate score-based extraction |
| Legacy Glagolitic renderer | Displays proposed letters using corrected Unicode identities |
| Image-native pipeline | Registers and processes pixels; recognition and translation remain unresolved |

The proposed functional decomposition is `[operator] + [stem] + [suffix]`, with optional components and unresolved material. It is a model to test, not a statement that every manuscript word has already been parsed correctly. Consult the [character map](mapping/FINAL_CHARACTER_MAP_v1.md) before interpreting any expansion.

## 4. Check the complete source inventory

The [current index](translations/RECIPE_CORPUS_INDEX.md) lists all 244 recipe source IDs. Some whole-page records overlap panel records, so 244 is not a count of independent manuscript pages. Preferred-LSI comparisons use a separately declared selection.

```bash
python 06_Pipelines/regenerate_corpus.py --check
python validation/compiler_audit/audit_current_corpus.py --output /tmp/zfd-recipe-audit.json
python validation/folio_reader/audit_reader.py --output /tmp/zfd-reader-audit.json
```

The recipe check regenerates the committed outputs and rejects differences. Software agreement does not adjudicate the candidate translation.

## 5. Evaluate the Croatian case

Start with the [Croatian evidence dossier](validation/PROOF_KIT_RAGUSAN_CROATIAN_v1.md), [dated medical comparanda](docs/CROATIAN_MEDICAL_COMPARANDA.md) and [29 November audit](validation/evidence_audit/REPORT.md). They distinguish external historical evidence, reproducible model behaviour and language-specific tests.

The previous ten-minute tutorial assigned meanings and frequencies that do not match the current parsers. It is preserved in [history](https://github.com/denoflore/ZFD/blob/d69d806ea50a4c164c2597b5d4a6ccf22a0c5a5f/GETTING_STARTED.md); use actual exported token records for worked examples.

[Full reader guide](zfd_decoder/README.md) · [Research overview](RESEARCH_OVERVIEW.md) · [Statistics](STATISTICS.md) · [FAQ](FAQ.md)
