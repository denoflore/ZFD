# Croatian evidence dossier

**Current review: 29 November 2026.** This path is retained for existing links. It supersedes the February “Ragusan Croatian Proof Kit”; the [original version](https://github.com/denoflore/ZFD/blob/d69d806ea50a4c164c2597b5d4a6ccf22a0c5a5f/validation/PROOF_KIT_RAGUSAN_CROATIAN_v1.md) remains in Git history.

## The claim to test

ZFD proposes a Croatian Glagolitic-derived medical shorthand, with a Slavic grammatical component and Latin technical vocabulary. Croatian language, Glagolitic script, medical genre and Ragusan origin are separate propositions. Their conjunction cannot be established by repeating one dictionary match in several tables.

## Evidence that presently supports investigation

| Evidence | What is independently checkable | Scope of support |
|---|---|---|
| Historical medical comparanda | Identified Croatian Glagolitic medical witnesses, including a fifteenth-century manuscript | A real contemporary script-and-genre comparison class; see the [register](../docs/CROATIAN_MEDICAL_COMPARANDA.md) |
| Registered comparative scripts | Dated formal and cursive examples with institutional authorities | Makes controlled palaeographic comparison possible; target recognition is unfinished |
| Explicit candidate model | Character rules, versioned lexicons, source selectors and token decompositions | A reproducible interpretation that can be tested or contradicted |
| Reproducible edition | All 244 recipe records reproduce byte for byte | Software and data integrity, including declared source overlap |
| Fixed-configuration controls | Real inputs exceed the three declared shuffled/synthetic/Latin baselines in the five-folio v3 experiment | Sensitivity to the chosen input structure; no language-specific or sentence-semantic result |
| Dated Ragusan professional records | Actual references to apothecaries and a surgeon in the cited archival edition | Historical medical activity; see the [source audit](evidence_audit/V27_SOURCE_AUDIT.md) |

The dated medical comparison class supplies an independent external research target. The current dictionary evidence does not establish a Croatian advantage. The [corrected language audit](evidence_audit/REPORT.md) records selected inputs, controls and uncertainty instead of using coverage as a language verdict.

The [materials and botanical extension](../docs/RAGUSAN_MATERIAL_AND_BOTANICAL_CONTEXT.md)
adds source-checked pharmaceutical requirements, pigment procurement, analysed
manuscripts, local terminology and book networks. Its [claim ledger](ragusan_context/EVIDENCE.json)
keeps historical context, direct MS 408 measurements and untested connections
separate, without assigning a new geographical probability.

## Linguistic arguments that must use actual forms

**`kost` is a legitimate candidate word, with a testable inflectional family.** Its Croatian meaning is independently documented. The Staroslavenski institut's historical grammar gives `kostь`, `kosti`, `kostemь` and related forms. These allow predictions about related words and their syntactic positions. The HJP entry records cognates in other Slavic languages, so a single `kost` match cannot identify Croatian uniquely. [Historical paradigm](https://stin.hr/gramatika/) · [Croatian dictionary entry](https://hjp.znanje.hr/index.php?id=elliXxU&show=search_by_id).

**A jat argument needs etymology and multiple correspondences.** Jat is the historical vowel conventionally written *ě* or *ê*. An arbitrary final `-i` is not evidence of an ikavian reflex. Specify words independently known to contain jat, identify their readings without choosing the answer, and compare reflexes across relevant historical dialects. The earlier proof kit did none of this, so its ikavian and Ragusan conclusions are withdrawn. [Jat reference](https://enciklopedija.hr/clanak/jat).

**Function-word resemblance needs grammar.** Croatian `da` can be a conjunction or a verbal form; the imperative of `dati` is `daj`. A dose operator therefore cannot be verified by glossing every `da` as the imperative “give”. Likewise, a proposed `sh`/`š` comitative requires evidence from the relevant dialect and date. Modern standard `s/sa`, and a separately attested dialectal `š`, do not supply a Ragusan identification by themselves. [Dati](https://rjecnik.hr/search/?q=dati&strict=yes) · [Lower Sutla dialect dictionary](https://ikavci.ihjj.hr/?letter=%C5%A1).

**Whole paradigms and agreement matter more than short suffixes.** The earlier `-i/-di/-in/-am/-om` table mixed project assignments, Slavic morphology and Latin-looking fragments. It did not demonstrate grammatical environments, agreement or historical sound correspondences needed to exclude Latin, Slovenian or other Slavic alternatives. Those alternatives remain in the test.

## Exact current candidate counts

These are preferred-LSI emissions under the recipe decoder's unchanged lexicon, not independently translated words:

| Assigned stem | Emissions | How it may be used |
|---|---:|---|
| `kost` | 15 | Inspect every occurrence and its complete parse before a bone-related semantic test |
| `ost` | 2,618 | Keep separate from `kost`; a cluster expansion does not supply a missing consonant or a meaning |
| `ol` | 2,726 | Oil candidate, common and geographically nonspecific |
| `ar` | 997 | Assigned water stem; retain competing/historical uses of the same form |
| `stor` | 108 | Assigned resin candidate; not an attested V27 storax transaction |
| `ros` | 4 | Three source IDs; no complete rose-cream formula established |
| `aloe` | 3 | Decoder candidate; earlier V27 aloe corroboration is withdrawn |

Source: [recipe audit receipt](compiler_audit/RESULTS_2026-11-23.json), independently rerun during the [29 November review](evidence_audit/REPORT.md). The overlapping 244-source edition has different counts; its denominator must not be substituted for this comparison dataset.

## Results that do not establish Croatian

The v3 “coherence” score combines coverage, operator inventory, gloss-category inventory and assigned confidence. Reordering every word leaves it unchanged. Its per-comparison results are reproducible, but the score does not assess sentence grammar or whether a human translation is correct. Thirty simulations limit each empirical p-value to at least `1/31`; the existing comparisons do not pass a Holm family-wise correction across each configuration's 15 tests.

The corrected positional and noise experiments are non-discriminating. Earlier natural-language, phonotactic, native-speaker and AI-review headlines do not substitute for scored independent language comparisons. Reviewer comments can suggest candidate readings; an AI's agreement is not an additional manuscript observation.

The February commodity “lock” is withdrawn. Its rare aloe and rose matches come from unrelated OCR substrings, and other reported totals include nested counts, names, place names and administrative words. The [primary-source corrections](evidence_audit/V27_SOURCE_AUDIT.md) include exact contexts and reproducible search code.

## What would materially strengthen the identification

1. Freeze an image-grounded reading and its allowable alternatives before consulting held-out semantics. Preserve ambiguous and illegible signs.
2. Extract independently transcribed historical Croatian medical texts and matched Latin, regional Romance and Slavic controls. Record manuscript, hand, date, genre and source rights. Treat later and formal-register witnesses as separate comparison classes.
3. Specify diagnostic word families, case agreement, verb forms, clause relations and historical sound correspondences in advance. Generic `-i` frequency and assigned pharmaceutical nouns cannot do this alone.
4. Give competing mappings the same fitting data and complexity allowance. Test unseen passages and unseen hands, report paired comparisons and all failures, and control repeated testing.
5. Have qualified readers assess complete output without seeing the preferred label. Publish item-level decisions and adjudication, rather than an unscored endorsement.

This is a proposed evaluation, not a claim that a new blinded historical-language trial has passed. It states what evidence could turn the Croatian reading from a plausible research hypothesis into an identification.
