# Why investigate Croatian Glagolitic?

**Evidence review: 29 November 2026.** The hypothesis has a historically relevant comparison class. Identifying the script of MS 408 still requires direct, controlled comparison of its handwriting.

## The strongest external starting point

Croatian Glagolitic medical manuscripts actually survive. Useful comparison targets include fourteenth-century HAZU IV d 56 and fifteenth-century HAZU IV d 55, studied from manuscript images by Marija-Ana Dürrigl and Stella Fatović-Ferenčić. See the [medical comparanda register](docs/CROATIAN_MEDICAL_COMPARANDA.md) for exact witnesses, dates, source pages and the comparison to perform.

The Staroslavenski institut dates the emergence of less formal, including cursive, Glagolitic writing to the second half of the fourteenth century and distinguishes book from documentary cursive. Its examples include Petrisov zbornik and Istarski razvod. That supports comparing MS 408 with dated cursive hands as well as formal liturgical books. [Institutional source](https://stin.hr/tipovi-glagoljice/kurzivna-glagoljica/).

## What the manuscript comparison currently records

The project hand study retains observations of gallows, stroke fusion, ambiguous boundaries and repeated shapes. These observations can guide an experiment:

| Observation or proposal | Current evidential use |
|---|---|
| Repeated complex signs and neighbouring stroke fusion | Compare dated hands using image crops and a declared feature rubric |
| Gallows as abbreviated clusters | Candidate interpretation; sampled gallows did not display an independently established set of standard abbreviation marks |
| Positional operator behaviour | Measurable in inherited text, but the corrected layer-perturbation test gives an even stronger operator effect on shuffled text |
| Ambiguous `i/n/r/l` readings | Transcription uncertainty to retain; noise robustness also occurs in a null decoder |
| `k→st`, `t→tr`, `f→pr`, `p→pl` | Decoder assignments whose phonological and semantic consequences need independent evaluation |
| Similarity to a Glagolitic letter | A comparison proposal until exact dated exemplars and alternatives are evaluated |

Sources: [physical gallows study](transcription/hand_sheet/01_GALLOWS_STUDY.md), [hand description](transcription/hand_sheet/HAND_DESCRIPTION.md), [disagreements](transcription/hand_sheet/DISAGREEMENTS.md), [resolution limits](transcription/hand_sheet/RESOLUTION_LIMITS.md), [corrected perturbation results](validation/transcription_robustness/layer_stratified_results.json) and [robustness results](validation/transcription_robustness/robustness_results.json).

The earlier “eight tests passed” conclusion is withdrawn. The eight descriptive comparisons were not eight independently calibrated script-identification tests. The claim that a named palaeographer had never checked Croatian manuscripts also lacked a source and has been removed. The [earlier version](https://github.com/denoflore/ZFD/blob/d69d806ea50a4c164c2597b5d4a6ccf22a0c5a5f/WHY_GLAGOLITIC.md) remains in the research history.

## Letter identity must be correct before shape comparisons

The 29 November audit found actual Unicode errors in the legacy Glagolitic renderer and references. Kako is **Ⰽ U+2C0D**, and Sha is **Ⱎ U+2C1E**. The former output used Djervi and Pe in those positions. Related reference errors involving Yat, Yer and other letters are corrected against the [official Unicode chart](https://www.unicode.org/charts/PDF/U2C00.pdf).

This repair makes displayed characters agree with the named letters. It does not validate the proposed EVA-to-letter correspondence. A Unicode glyph in a modern font is also not a dated medieval handwriting exemplar. The [working mapping](mapping/GLYPH_MAPPING_GLAGOLITIC_VOYNICH.md) keeps that distinction explicit.

## A comparison that could discriminate scripts

Use registered image crops from multiple independently identified hands. Include Croatian Glagolitic book and documentary cursive, formal Glagolitic, relevant Latin hands and Cyrillic controls. Separate a text's original date from the date of a later surviving copy. Keep author, hand, page and crop identities intact so a copy of the same image cannot appear in both training and evaluation.

Before reading target semantics, define geometric features, permissible allographs and abbreviation expansions. Have reviewers record agreements and disagreements without being shown the desired language. Evaluate unseen hands and report competing scripts' scores, error cases and uncertainty. A result must survive those alternatives before it supports script identity.

The existing comparative inventory has known duplicate and hand-boundary issues, and zero training-ready assets. Its current authority is the [image-native guide](docs/IMAGE_NATIVE_OCR.md), not the old affirmative script comparison table.

[Research overview](RESEARCH_OVERVIEW.md) · [Croatian evidence dossier](validation/PROOF_KIT_RAGUSAN_CROATIAN_v1.md) · [29 November evidence audit](validation/evidence_audit/REPORT.md)
