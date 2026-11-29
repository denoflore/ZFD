# ZFD branch integration: 28 November 2026

This receipt records the complete consolidation of four retained research branches
with the audited November compiler, recipe corpus and source-linked reader.
All original branch tips remain ancestors of the integration.

## Source revisions

| Branch | Preserved revision |
|---|---|
| `main` | `da6f48156209eceb8834219219b78f30c3a5029b` |
| `codex/zfd-image-native-decipherment` | `391baf2d4370a824988ab6ced41aaaa22abcd689` |
| `claude/voynich-paleographic-transcription-KVAPO` | `bbc1ba325b560bd54f8ea3d5292f746968fb8a57` |
| `claude/voynich-edition-architecture-Wu0dr` | `211c812487fc15b7574764f997aeb380331f06f8` |
| `claude/lgn-eye-temporal-attention-ZTIBa` | `6eb7ae023b6aed6b69f820300910ca6016b55ff4` |

## What was integrated

- Image-native source registration, segmentation, visual review, comparative evidence, receipt validation and translation-parity tools.
- The later palaeographic hand-sheet observations and JP2 image references, retaining their original observational status.
- The full 225-identifier EVA-derived Glagolitic transliteration route and its JSON/Markdown corpus.
- A regenerated digital edition covering all 244 recipe-source identifiers, with 225 exact-identifier Glagolitic overlays and labelled Yale scan references.
- The complete current recipe index and a searchable index of 68 emitted stems, 29,181 emitted occurrences and 18 operators over 48,379 selected source tokens.
- The LGN experiment as a standalone package under `experiments/lgn_eye`, including its original source, documentation, demos and tests.

## Merge decisions and repairs

The November compiler fixes, match provenance, unchanged canonical recipes, both CSV lexicons and current Yale map take precedence over older snapshots. The obsolete Internet Archive index remains at `06_Pipelines/glagolitic_ocr/data/folio_ia_page_index_legacy.json`. Source identifiers retain their exact spelling; panel references identify parent-side scans without inventing crops.

The edition now renders all available interlinear blocks, labels expanded Croatian correctly, distinguishes parser scores from mapped-character fractions, and uses complete decoder output for its searchable stem index. It no longer silently emits an empty ingredient index or relies on truncated per-folio ingredient tables. Failed parser, engine and corpus validations return nonzero process status. Its content licence now follows the repository LICENSE.

The primary test configuration includes image-native, decoder, recipe, transcription and mapper tests. The LGN dependency environment is separate. Its default motion threshold, first-frame history, device-buffer placement and video writer dimensions were corrected; the pixel-work ratio is labelled separately from measured runtime speed.

## Executed verification

| Gate | Observed result |
|---|---|
| Integrated primary suite | 402 passed; 4 explicitly skipped |
| Final documentation/index subset | 35 passed; included in the primary surface, not an additional count |
| Relocated standalone LGN suite | 46 passed; 1 CUDA-dependent test skipped |
| Pinned primary dependency check | No broken requirements |
| Canonical recipe check | All 244 files and complete summary reproduce; 48,379 words / 46,578 full-or-partial matches |
| Reader audit | 244 exact identifiers; 49,359 CSV-pipeline tokens; 244 image references; zero failures |
| Legacy corpus generation and validation | 225 JSON + 225 Markdown outputs; 5,216 lines; 37,026 words |
| Edition build | 244 folio pages + index; 225 optional Glagolitic overlays |
| Current recipe navigation | 244 exact links, equal to the verified canonical source set |
| Complete stem index | 68 forms; 29,181 emissions; `ol` 3,421 and `ros` 5, matching the independent audit |
| Local-link review | No missing local links across the edition and current entry documents |
| Publication-boundary gate | Passed |
| Source history | All four original branch tips and prior main retained in merge ancestry |

The four primary skips are two Windows-specific junction checks and two checks requiring acquired Yale images. The LGN skip requires CUDA hardware. These are explicit environment-dependent skips; they do not supply evidence for the omitted executions.

## Reproduce

```bash
python -m pip install -r requirements-image-native.txt
python -m pip install -e .
python -m pytest -q -p no:cacheprovider
python 06_Pipelines/regenerate_corpus.py --check
python validation/folio_reader/audit_reader.py --output /tmp/zfd-reader-audit.json
python 06_Pipelines/glagolitic_ocr/run_corpus.py --validate
python voynich-edition/scripts/build_data.py
python voynich-edition/scripts/build_site.py
python -m zfd_image_native validate-publication-boundary --repository-root .
```

The LGN guide supplies its separate installation and test commands. The primary suite is verified with Python 3.12 and the committed dependency pins. The local-link check includes the generated HTML, README, research overview, edition guide and current recipe index.

## Research completion status

Repository consolidation and reproducibility do not complete the image-native decipherment programme. Its committed authorities still record zero confirmed translated pages or regions, unmeasured OCR accuracy, unresolved gold/recognition and translation-adjudication work. The external pixel/OCR bundle was not revalidated here. The v2b freshness results belong to the preserved July validation; current implementation changes require a new freeze before those receipts can assert current freshness.

The candidate decipherment, complete source-selected outputs, mappings, unresolved text, historical observations and adverse validation results remain inspectable. Recipe, reader, Glagolitic and image-native counts keep their separate source definitions.

[Machine-readable integration results](RESULTS_2026-11-28.json)
