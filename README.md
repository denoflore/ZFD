# ZFD: Zuger Functional Decipherment of the Voynich Manuscript

**Christopher G. Zuger · Independent research · Ottawa, Canada**

`main` brings together the reproducible candidate decipherment, the manuscript
reader, palaeographic and comparative research, and the image-native evidence
tools. The project investigates a Croatian Glagolitic-derived pharmaceutical
shorthand with Slavic grammar and Latin technical vocabulary.

## Read the decipherment and reproduce it

| Entry point | What it contains |
|---|---|
| [Folio reader and exports](zfd_decoder/README.md) | Yale scans, inherited EVA, ZFD forms, proposed Croatian readings and English glosses, with token-level evidence |
| [Recipe corpus](translations/recipes/) and [current index](translations/RECIPE_CORPUS_INDEX.md) | All 244 generated recipe files, including explicitly retained whole-page/panel overlaps |
| [Character mapping](mapping/FINAL_CHARACTER_MAP_v1.md) | The proposed operator, stem and suffix rules |
| [Research overview](RESEARCH_OVERVIEW.md) | Scientific methods, current controls, palaeographic questions and source-checked historical comparisons |
| [Evidence audit, 29 November](validation/evidence_audit/REPORT.md) | Corrected language comparison, Unicode repairs, historical-source errata and the evidence that survives |
| [Ragusan materials and botanical context](docs/RAGUSAN_MATERIAL_AND_BOTANICAL_CONTEXT.md) | Source-checked ink, pigment supply, flora, pharmacy and manuscript networks, with dated comparison objects |
| [Applied Deep Research follow-up](validation/deep_research_followup/REPORT.md) | Checked additions, source corrections, all 18 question statuses and executed reading-readiness audit |
| [Audited measurements](validation/compiler_audit/INTEGRATION_2026-11-23.md) | Corrected compiler, recipe and control results with separate denominators |
| [Image-native guide](docs/IMAGE_NATIVE_OCR.md) | Pixel registration, segmentation, visual review, source authorities and unresolved translation gates |
| [Palaeographic transcription](transcription/PROGRESS.md) | Hand readings, compiler outputs and remaining source-text gaps |
| [Digital edition](voynich-edition/README.md) | Browsable candidate readings and related-folio navigation |
| [LGN motion experiment](experiments/lgn_eye/README.md) | Standalone temporal-attention package with its own environment, demos and tests |
| [Branch integration receipt](validation/integration/INTEGRATION_2026-11-28.md) | Preserved histories, merge decisions and verification of this consolidation |

For a source-linked reading and all four export formats:

```bash
python zfd_decoder/main.py f88r --out /tmp/zfd-reader
python 06_Pipelines/regenerate_corpus.py --check
python validation/folio_reader/audit_reader.py --output /tmp/zfd-reader-audit.json
```

Open the generated `f88r_reader.html`. Unmatched source text remains visible;
partial matches and compound proposals have explicit provenance. The shipping
CSV has 212 rows and 208 distinct forms. The separately selectable
`branch-candidates` profile preserves 185 rows and 182 forms.

The November audit measures **621/735 (84.4898%)** transcription agreement,
**46,578/48,379 (96.2773%)** full-or-partial recipe matches, and
**35,568/36,959 (96.2364%)** on the preferred-LSI comparison. These measure
specified parsers and sources; they are not independently adjudicated semantic
accuracy. All 244 recipe outputs reproduce byte for byte. The clean-input
blind-decode controls retain **5/5** folios for the frozen lexicon and **4/5** for
the shipping configuration under their original per-comparison gates. The score
is unchanged by word-order permutation; no comparison survives the subsequent
Holm diagnostic. Noise robustness remains **NON-DISCRIMINATING**. The corrected
seven-language comparison **does not establish a Croatian advantage**. See the
[evidence audit](validation/evidence_audit/REPORT.md) for definitions and limits.

## Image-native research

ZFD is rebuilding its Voynich Manuscript work from registered manuscript
pixels. The primary lane inventories source images, candidate text regions,
lines, grapheme components, unknown states, comparative manuscripts, and exact
evidence joins. Inherited Voynich transliterations, transcriptions, decoder
outputs, and translations stay outside that lane.

## Current evidence status

Committed image-native research state, integrated with the November compiler audit on 28 November 2026:

- OCR accuracy is not measured. No leakage resistant, image aligned,
  adjudicated gold set exists yet.
- Translation remains unresolved. Zero pages and zero candidate regions meet
  the confirmed translation parity gate.
- Ragusan provenance is unproven. Croatian Glagolitic remains a hypothesis to
  test against dated positive and negative controls.
- The image pipeline has processed all 210 registered Yale MS 408 surfaces.
  Its current native detector groups Cartesian fragments through continuity and
  ink density gates, records rejected components, and exposes layouts needing
  review. A curved or radial text lane is still absent. The pipeline does not
  yet recognize Glagolitic or Voynich graphemes.
- The Stage B visual index derives coarse binary shape descriptors from the
  registered pixels and groups them into deterministic page local exemplars.
  It assigns no letter, script, word, language, or semantic identity. Its
  uncalibrated descriptor distances are visual indexing evidence only.
- The legacy decoder reports character coverage over inherited text records.
  That number is not OCR accuracy, semantic confidence, or translation proof.

The machine authority for publication language is
[`data/image_native/claim_ledger.json`](data/image_native/claim_ledger.json).
The detailed status is in
[`docs/PROVENANCE_STATUS.md`](docs/PROVENANCE_STATUS.md).

## Scientific methodology and historical evidence

The strongest independent reason to investigate this setting is the existence
of dated Croatian Glagolitic medical recipes. A 2024 study identifies
fourteenth- and fifteenth-century witnesses, including HAZU IV d 56 and IV d 55,
with practical remedies, Croatian language, Church Slavonic features and
Latin-script additions. These provide concrete comparison targets. Their connection with the
Novi Vinodolski area also prevents silently treating Croatian evidence as
exclusive evidence for Ragusa. See the
[medical comparanda and source pages](docs/CROATIAN_MEDICAL_COMPARANDA.md) and the
[current Croatian evidence dossier](validation/PROOF_KIT_RAGUSAN_CROATIAN_v1.md).

### The Ingredient Match

The 29 November source audit withdraws the old V27 commodity totals. The claimed
aloe hit is a galley-work OCR error; both rose hits are unrelated text. Salt and
silver totals double-count nested searches. Those numbers cannot establish an
ingredient concordance or provenance.

The source does retain page-verified evidence of medical recruitment on
7 August 1359 and named apothecaries in the 1363 records. The monastery's museum
also documents a recipe collection and pharmaceutical exchange with Venice.
These support a historical medical setting. A connection to MS 408 still
requires independent manuscript evidence.

The [V27 source audit](validation/evidence_audit/V27_SOURCE_AUDIT.md) supplies
scans, exact contexts, a source hash and reproducible search diagnostics.
The [extended context dossier](docs/RAGUSAN_MATERIAL_AND_BOTANICAL_CONTEXT.md)
adds a scan-checked 1367 herbalist requirement, 1423–1429 pigment procurement and
painting records, analysed Croatian manuscript materials, regional plant names
and comparison books from Dubrovnik, Zadar, Venice and northern-Adriatic Croatia.
Its [evidence ledger](validation/ragusan_context/EVIDENCE.json) distinguishes
historical observations from proposed connections to MS 408.
The [pharmacy product register](RESEARCH_OVERVIEW.md#the-ingredient-match)
keeps dated product descriptions separate from the decoder's emitted forms and
from medieval recipes.

## Current executable receipts

The retained Stage A v1 archive records:

| Record | Count or state |
|---|---:|
| Yale MS 408 surfaces | 210 |
| Frozen page OCR receipts | 210 |
| Candidate text regions | 337 |
| Provisional line groups | 22,516 |
| Grapheme components | 490,595 |
| Explicit unknown graphemes | 490,595 |
| Held out OCR metrics | `not_measured` |
| Confirmed translated pages | 0 |
| Confirmed translated regions | 0 |

These are execution and evidence inventory receipts. They do not establish
recognition accuracy or semantic readings. The current detector oversegments
some pages. A held out segmentation gold set is required before its geometry
can be called accurate.

The v1 receipt predates the current Cartesian fragment detector and remains
preserved as historical evidence. A separate July v2b run completed all 210
surfaces with 670 candidate regions, 30,141 provisional line groups, and
356,739 explicit unknown graphemes. The preserved July validation recorded
`archival_integrity_ok=true`, `artifact_integrity_ok=true`,
`freshness_ok=true`, and `ok=true` at that revision. The external pixel/OCR
bundle was not revalidated for this integration; later implementation changes
make the v2b receipts stale. Scientific review and held out metrics
remain absent, so recognition, script, language, translation, and provenance
claims stay blocked. The 1,415,607,859 byte local evidence set is preserved
under `F:\Dropbox\0 ZFD\06_Pipelines\image_native_runs\20260728-v2b` with
inventory SHA 256
`fb292f1449467b135b1272be1e9d7d212314bb43a0c067210de5e6ac538049d9`.
It is excluded from Git and can be regenerated with the commands below.

`validate-receipts` distinguishes receipt structure, referenced OCR artifact
integrity, and current checkout reproducibility. The frozen 210 page v1 receipt
is structurally intact and stale against the current schema, implementation,
configuration, and dependency lock. Its overall verdict is false and the
command exits nonzero.

The preserved quarantined Kraken geometry comparison is bound to the v2b run and
all 210 v2b page receipts. It covers 2,088 unreviewed regions and 7,554
unreviewed lines with zero failed pages. Seven pages required a recorded
tolerant retry after a strict Shapely topology failure. Summary ID
`sha256:3f80eddbc3844b38c96f19e077c1a2f86f30d4d080791e460ff5e528b7efcf6b`
validates with zero errors. Its `primary_lane_allowed` field is false,
recognition labels are null, and metrics remain `not_measured`.

The preserved compact v2b receipt set consists of:

- [`data/image_native/receipts-v2b/ocr_run_receipt.json`](data/image_native/receipts-v2b/ocr_run_receipt.json)
- [`data/image_native/receipts-v2b/ocr_page_receipts.jsonl`](data/image_native/receipts-v2b/ocr_page_receipts.jsonl)
- [`data/image_native/receipts-v2b/voynich_regions.jsonl`](data/image_native/receipts-v2b/voynich_regions.jsonl)
- [`data/image_native/receipts-v2b/page_parity.jsonl`](data/image_native/receipts-v2b/page_parity.jsonl)
- [`data/image_native/receipts-v2b/region_parity.jsonl`](data/image_native/receipts-v2b/region_parity.jsonl)
- [`data/image_native/receipts-v2b/corpus_stage_a_summary.json`](data/image_native/receipts-v2b/corpus_stage_a_summary.json)
- [`data/image_native/receipts-v2b/preservation_receipt.json`](data/image_native/receipts-v2b/preservation_receipt.json)

Every frozen row binds source identity, image SHA 256, OCR output SHA 256,
configuration, geometry, run identity, and its own receipt hash. Any missing
diplomatic, terminology, translation, review, or adjudication layer keeps the
record unresolved.

The `zfd-parity` command materialises the canonical page and region authority
as an exact six file bundle. Its current safe boundary emits all records
unresolved and rejects every promotion input with
`PARITY_PROMOTION_AUTHORITY_UNPINNED`. See
[`docs/CORPUS_PARITY.md`](docs/CORPUS_PARITY.md) for the command, file contract,
and authority prerequisites. The retained v2b Stage A receipts become stale
when image native implementation files change, so a current v2c freeze is the
next executable receipt before a durable parity bundle can be built.

## Comparative Glagolitic evidence

The local comparative inventory contains 2,948 registered asset records and
2,105 unique pixel payloads across 7 collections. Exactly 1,991 assets have saved
canvas mappings. Zero assets are training ready.

| Local set | Assets | Unique pixels | Current disposition |
|---|---:|---:|---|
| Petrisov zbornik, 1468 | 703 | 703 | Croatian book cursive in three unattributed hands; quarantined pending hand boundaries |
| GAMS Zrcalo, 1445, Borg. L. VII. 9 | 162 | 162 | Angular book hand; mixed Old Croatian witness of unresolved origin; study only |
| Folder labelled Misal kneza Novaka | 703 | 703 | Excluded because every image is byte identical to Petrisov |
| Istarski razvod, 1546 | 214 | 74 | Office cursive control; quarantined pending canvas mapping and exact duplicate collapse |
| Vinodolski zakon | 40 | 40 | Later control with unresolved hand; quarantined pending canvas mapping |
| Mavrov brevijar, 1460 to 1471 | 848 | 848 | Formal and calendar layers remain unmapped; quarantined pending hand boundaries and line level lineage |
| Frašćić Psalter, 1463, ÖNB Cod. slav. 77 | 278 | 278 | Croatian Church Slavonic semi-uncial longhand control; quarantined pending hand boundaries, lineage, and rights resolution |

The source authority register now contains 18 target, manuscript, terminology,
Latin, and negative control records. It includes exact dated NLR Glagolitic
cursive wills from 1460 and 1472, the 1403 to 1404 Hrvoje formal hand, and the
Bodleian fifteenth century Glagolitic book control. All four are reference only.
The two NLR exhibition images and their rights-aware receipt are preserved under
`F:\Dropbox\0 ZFD\00_GM\NLR_Bercic_cursive_wills_1460_1472_20260728`.
The receipt SHA 256 is
`14b26222ab01e09fdba6b65108389e6796809e63e9b55560e275e3d8a8cf22e2`.

There is no verified shorthand corpus. Evidence for a separately attested
fifteenth century Glagolitic shorthand system is absent, and there is no
balanced set of angular, cursive, and longhand hands yet. Those absences
directly block a defensible recognizer.

Comparative receipts are in:

- [`data/image_native/comparative_sources.json`](data/image_native/comparative_sources.json)
- [`data/image_native/comparative_assets.jsonl`](data/image_native/comparative_assets.jsonl)
- [`data/image_native/comparative_duplicate_groups.jsonl`](data/image_native/comparative_duplicate_groups.jsonl)
- [`data/image_native/comparative_asset_summary.json`](data/image_native/comparative_asset_summary.json)

The Mavrov review queue has its own command surface bound to pixels. It fixes
the official authority for 848 canvases, preserves manifest order, emits the
accepted eight adjacent page workflow seeds, and keeps every hand and split
unresolved:

```powershell
.venv\Scripts\zfd-comparanda build-queue `
  --repository-root . `
  --source-mount "F:\Dropbox\0 ZFD\00_GM" `
  --output-root 06_Pipelines\comparative_review_runs\mavrov-20260728-v1

.venv\Scripts\zfd-comparanda validate-queue `
  --repository-root . `
  --source-mount "F:\Dropbox\0 ZFD\00_GM" `
  --queue-root 06_Pipelines\comparative_review_runs\mavrov-20260728-v1
```

Queue creation leaves all 848 assets quarantined, with zero training ready
assets and null hand, line, and split authorities. See
[`docs/COMPARATIVE_GOLD_PROTOCOL.md`](docs/COMPARATIVE_GOLD_PROTOCOL.md) for the
trust anchors, allowed output roots, fixed pilot, and review limits.

## Clean Windows setup

Run from the repository root in PowerShell:

```powershell
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install pip==26.1.2
.venv\Scripts\python -m pip install -r requirements-image-native.txt
.venv\Scripts\python -m pip install -e .
.venv\Scripts\python -m pytest -q -p no:cacheprovider
```

Dependencies are pinned in
[`requirements-image-native.txt`](requirements-image-native.txt).

Provision the two quarantined comparative models and verify all five registered
files:

```powershell
.venv\Scripts\python -m zfd_image_native acquire-models `
  --register data\image_native\model_register.json `
  --repository-root . `
  --receipt build\image_native\model_acquisition_receipt.json

.venv\Scripts\python -m zfd_image_native validate-models `
  --register data\image_native\model_register.json `
  --repository-root . `
  --require-cache
```

## Reproduce the image native lane

Build the Yale page authority manifest:

```powershell
.venv\Scripts\python -m zfd_image_native build-manifest `
  --map 06_Pipelines\glagolitic_ocr\data\folio_iiif_map.json `
  --output data\image_native\voynich_pages.jsonl
```

Acquire and checksum the Yale image derivatives:

```powershell
.venv\Scripts\python -m zfd_image_native acquire `
  --manifest data\image_native\voynich_pages.jsonl `
  --output build\image_native\sources\yale-ms-408 `
  --updated-manifest build\image_native\voynich_pages.acquired.jsonl
```

Run provisional segmentation over every registered surface:

```powershell
.venv\Scripts\python -m zfd_image_native segment-corpus `
  --manifest build\image_native\voynich_pages.acquired.jsonl `
  --output build\image_native\corpus
```

Freeze compact source and parity receipts:

```powershell
.venv\Scripts\python -m zfd_image_native freeze-receipts `
  --manifest build\image_native\voynich_pages.acquired.jsonl `
  --corpus build\image_native\corpus `
  --output build\image_native\receipts-v2 `
  --repository-root .

.venv\Scripts\python -m zfd_image_native validate-receipts `
  --receipts build\image_native\receipts-v2 `
  --corpus build\image_native\corpus `
  --manifest build\image_native\voynich_pages.acquired.jsonl `
  --repository-root .
```

Page receipts store component counts and exact hashes. The full retained and
rejected component rows stay in the hash-bound page OCR artifacts under the
corpus root. This preserves exact validation without embedding millions of rows
in one receipt ledger.

The retained Stage A v1 receipt under `data\image_native` is preserved and is
expected to fail the freshness half of this gate. The preserved compact authority
is versioned under `data\image_native\receipts-v2b`; its large OCR artifacts live
under ignored `build` storage and the dated F evidence bundle.
Scientific acceptance separately requires reviewed geometry, leakage resistant
gold data, measured metrics, and qualified adjudication.

Validate the preserved v2b authority once, then build a page local visual index
for f1r:

```powershell
.venv\Scripts\zfd-visual-index validate-stage-a `
  --repository-root . `
  --manifest data\image_native\voynich_pages.jsonl `
  --stage-a-root 06_Pipelines\image_native_runs\20260728-v2b `
  --authority-root data\image_native\receipts-v2b

.venv\Scripts\zfd-visual-index index-page `
  --repository-root . `
  --manifest data\image_native\voynich_pages.jsonl `
  --stage-a-root 06_Pipelines\image_native_runs\20260728-v2b `
  --authority-root data\image_native\receipts-v2b `
  --page-id yale-ms-408:iiif:1006076 `
  --output 06_Pipelines\image_native_runs\20260728-v2b\visual_index\20260728-v1\1006076.json
```

The command rehashes the complete preservation inventory, byte compares the
seven local receipt files with the committed authority, validates Stage A, and
derives the page artifact path from its frozen receipt. Output cannot overlap
the frozen `corpus` or `receipts` directories. Every candidate keeps
`diplomatic_label`, `unknown_score`, and `recognition_confidence` null.
`semantic_class_authority_count` remains zero and
`accuracy_claim_allowed` remains false.

Create the first image aligned review task from one f1r line after the visual
receipt has been frozen:

```powershell
.venv\Scripts\zfd-review create-task `
  --repository-root . `
  --manifest data\image_native\voynich_pages.jsonl `
  --stage-a-root 06_Pipelines\image_native_runs\20260728-v2b `
  --authority-root data\image_native\receipts-v2b `
  --page-id yale-ms-408:iiif:1006076 `
  --visual-index-receipt 06_Pipelines\image_native_runs\20260728-v2b\visual_index\20260728-v1\1006076.json `
  --line-id yale-ms-408:iiif:1006076:ocr:8afd977e833d1ebc:line:0047 `
  --output 06_Pipelines\image_native_runs\20260728-v2b\review\20260728-v1\f1r-line-0047.task.json `
  --crop-output 06_Pipelines\image_native_runs\20260728-v2b\review\20260728-v1\f1r-line-0047.png
```

The task has no prefilled label or split. It binds the source image, frozen
Stage A line, every provisional component, the complete visual index receipt,
and a lossless line crop. Human observations and independent adjudication use
the same `zfd-review` command. Opaque form decisions remain ineligible for model
authority until qualified reviewers, diplomatic label authority, and a sealed
leakage resistant split are present.

Register the local comparative assets without copying their pixels:

```powershell
.venv\Scripts\python -m zfd_image_native register-comparanda `
  --config data\image_native\comparative_sources.json `
  --source-mount "F:\Dropbox\0 ZFD\00_GM" `
  --output data\image_native

.venv\Scripts\python -m zfd_image_native validate-comparanda `
  --receipts data\image_native `
  --source-register data\image_native\source_register.json
```

Check every claim bearing legacy report for its visible quarantine banner:

```powershell
.venv\Scripts\python -m zfd_image_native `
  validate-publication-boundary `
  --repository-root .
```

See [`docs/IMAGE_NATIVE_OCR.md`](docs/IMAGE_NATIVE_OCR.md) for the pipeline
contract and [`docs/EVIDENCE_BOUNDARY.md`](docs/EVIDENCE_BOUNDARY.md) for the
quarantine rules.

## Evidence layers

The repository keeps these layers separate:

1. Source pixels, checksum, and coordinates
2. Provisional region, line, and grapheme geometry
3. Diplomatic glyph transcription
4. Expanded and normalised historical reading
5. Dated Croatian and Latin terminology analysis
6. Modern Croatian
7. Literal English
8. Fluent English
9. Alternatives, confidence, reviewer state, and adjudication

A page can become confirmed translated only when every candidate region has an
adjudicated text or nontext disposition and every required record joins through
the exact parent IDs and hashes.

## Legacy ZFD material

The original decoder, reports, generated translations, and historical README
remain in the repository for audit and blinded comparison after image native
outputs are frozen. They are quarantined evidence and are not inputs to primary
recognition.

The audited November decoder narrative is available in
[`RESEARCH_OVERVIEW.md`](RESEARCH_OVERVIEW.md). The earlier historical narrative is
[`docs/legacy/README_PRE_IMAGE_NATIVE.md`](docs/legacy/README_PRE_IMAGE_NATIVE.md).

## Licence

See [`LICENSE`](LICENSE). Source images and comparative materials retain their
own institutional rights and reuse terms recorded in the source register.
