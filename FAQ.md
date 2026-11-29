# Frequently asked questions

**Updated 29 November 2026.** Current answers follow the [evidence audit](validation/evidence_audit/REPORT.md). Earlier answers remain in [Git history](https://github.com/denoflore/ZFD/blob/d69d806ea50a4c164c2597b5d4a6ccf22a0c5a5f/FAQ.md).

<!-- zfd-evidence-status
evidence_status: legacy_eva_derived_hypothesis
primary_input: inherited_transcription
image_native_confirmed: false
translation_confirmed: false
provenance_confirmed: false
-->

## The main questions

### Has ZFD identified Croatian in the Voynich Manuscript?

ZFD has an implemented Croatian-oriented interpretation with explicit rules and reproducible candidate readings. A language identification has not yet passed a discriminating independent evaluation. The corrected dictionary experiment does not demonstrate a Croatian advantage. The [evidence dossier](validation/PROOF_KIT_RAGUSAN_CROATIAN_v1.md) separates the support that survives from the tests still needed.

### Why investigate Croatian Glagolitic medical writing?

There are independently documented historical manuscripts in that comparison class. The [medical comparanda register](docs/CROATIAN_MEDICAL_COMPARANDA.md) identifies actual witnesses and their dates, rather than inferring that a compatible book must have existed. Dated cursive hands and medical vocabulary supply a concrete way to test the proposal.

### Does that establish Ragusa as the origin?

No. The new medical witnesses include material from Novi Vinodolski and its vicinity. Dated Ragusan records establish medical professionals and a pharmaceutical environment, but do not connect MS 408 to a particular pharmacy. The earlier rare-commodity argument failed source checking. [Historical source audit](validation/evidence_audit/V27_SOURCE_AUDIT.md).

### Is the manuscript now completely translated?

The edition covers 244 declared text-source IDs, including overlapping whole-page and panel records. Those are reproducible candidate outputs. Image-native recognition and independently adjudicated translation remain unresolved; zero pages meet the confirmed image-native translation gate. [Current status](README.md#current-evidence-status).

## Reading the outputs

### What does 96.2773% mean?

In the canonical recipe extraction, 46,578 of 48,379 tokens reach the parser's full-or-partial score threshold. Some retain unmatched characters. Only 12,707 have no unmatched residue, and even that is an accounting measure rather than semantic accuracy. [Statistics](STATISTICS.md).

### Why do different files report different token counts?

They use different source selectors, overlap policies, tokenizers and models. The recipe union, preferred-LSI recipe comparison, CSV reader and corrected language audit each record their own denominator. A source ID can also be a panel or an alias rather than an additional physical manuscript page. [Methodology](METHODOLOGY.md#3-corpus-accounting).

### What is the difference between EVA, ZFD and Glagolitic output?

EVA is inherited transliteration. ZFD applies proposed orthographic and morphological rules. The legacy Glagolitic layer renders candidate characters using Unicode. Changing the representation does not independently read the manuscript image or establish a historical phonetic value. The 29 November repair corrected misidentified Unicode letters in that renderer.

### Does `kost` prove the reading?

Its Croatian meaning is real, and its historical inflectional family supplies useful predictions. The form also has Slavic cognates. The current recipe decoder emits `kost` 15 times under preferred LSI, separately from 2,618 `ost` emissions. Inspect the full parse and context; do not promote every `st` or `ost` to “bone”. [Linguistic evidence](validation/PROOF_KIT_RAGUSAN_CROATIAN_v1.md#linguistic-arguments-that-must-use-actual-forms).

### Are the gallows expansions established abbreviations?

They are model assignments. The sampled physical hand study does not confirm a standard abbreviation mark on the gallows, and the corrected perturbation tests do not validate their assigned meanings. [Palaeographic evidence](WHY_GLAGOLITIC.md).

## Evaluating the tests

### What do the blind-decode controls show?

Under fixed configurations, the selected real inputs score above the chosen shuffled, synthetic-EVA and random-Latin baselines. The historical “coherence” statistic is insensitive to word order and measures parser properties. Its original per-comparison pass labels do not establish sentence meaning, language specificity or family-wise significance. [Current statistical interpretation](STATISTICS.md#fixed-parser-controls).

### Do the tests rule out constructed text or coincidence?

They test specified null generators. A character shuffle is not every possible constructed-text model. Shared patterns, source selection, model fitting and correlated evidence have to be considered. The current evidence does not justify the old statement that coincidence is “statistically impossible”.

### Do the ingredient matches identify the pharmacy?

The earlier V27 counts included false matches: aloe within a galley-work word, rose within unrelated OCR, and duplicated or nonspecific commodity substrings. Modern product descriptions are separately dated and do not establish medieval formula continuity. Verified apothecary and physician records remain useful historical evidence. [Exact corrections](validation/evidence_audit/V27_SOURCE_AUDIT.md) · [product register](RESEARCH_OVERVIEW.md#the-ingredient-match).

### Is a native speaker's or AI's agreement independent validation?

Language expertise can assess candidate readings and propose corrections. The project records such feedback, but does not yet supply a blinded, scored adjudication of complete held-out passages against competing readings. AI assistance is part of the research process, not another manuscript witness or a substitute for external review.

### What would provide stronger evidence?

A fixed, independently read mapping should recover diagnostic grammatical relationships and complete interpretable passages on unseen material. Matched historical Croatian and competing-language models should receive comparable data and complexity. Publish successful and unsuccessful cases, reader disagreement and uncertainty. The [methodology](METHODOLOGY.md) and [evidence dossier](validation/PROOF_KIT_RAGUSAN_CROATIAN_v1.md) specify this work without claiming it is finished.

## Verify or contribute

### Can I reproduce the current edition?

Yes. Follow [Getting started](GETTING_STARTED.md), generate a reader for an exact source ID, and run `python 06_Pipelines/regenerate_corpus.py --check`. The reader exposes source text, dictionary rows, parser operations and unmatched residue.

### Where should a correction go?

Open a repository issue with the exact folio/record/token, input and model version, proposed correction and source. For linguistic or historical claims, include an independently checkable entry or page. [Contribution guide](CONTRIBUTING.md).
