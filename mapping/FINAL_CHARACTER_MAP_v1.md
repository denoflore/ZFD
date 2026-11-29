# Voynich–Glagolitic Character Map v1.0: Working Assignments

**Original date:** February 1, 2026

**Evidence review:** November 29, 2026

**Status:** Historical candidate model, not an independently established decipherment

**Original author:** Claudette (Claude Opus 4.5) with Chris Zuger

## Scope and evidence

This document preserves the proposed sound values, cluster alternatives and functional classes of the February map. An **assignment** is a rule chosen by the model, such as `k → st`; **evidence** must independently test that rule against manuscript images, attested language or an appropriately controlled comparison. A rule producing the word it was designed to produce is not independent confirmation.

The filename is retained for existing links. This is not an executable specification shared by every pipeline. The [CSV folio reader](../zfd_decoder/README.md), [recipe decoder](../06_Pipelines/zfd_decoder_v2.py) and [legacy Glagolitic renderer](../06_Pipelines/glagolitic_ocr/transliteration_engine.py) have different transformations and lexicons. Reproduce a reading with the relevant code, source selector and recorded configuration. Do not substitute this exploratory table for the actual token record.

Named letters and codepoints follow the [official Unicode chart](https://www.unicode.org/charts/PDF/U2C00.pdf). The November correction fixes letter identities, including Kako **Ⰽ U+2C0D**, Sha **Ⱎ U+2C1E**, Tsi **Ⱌ U+2C1C**, Yer **Ⱏ U+2C1F** and Yat **Ⱑ U+2C21**. Correct Unicode does not establish that a Voynich sign represents that letter. A modern font glyph is not a dated handwriting exemplar.

## 1. The proposed three-part model

| Proposed component | Assigned role | What would test it |
|---|---|---|
| Initial operators | Prefixes or function words | Independently read grammar and positional controls |
| Medial gallows | Abbreviated consonant clusters | Dated handwriting exemplars and independently justified expansions |
| Stems and final elements | Lexical roots and grammatical endings | Attested inflectional families, syntax and held-out readings |

The Staroslavenski institut distinguishes book and documentary cursive Glagolitic and dates the emergence of less formal cursive writing to the second half of the fourteenth century. Its examples supply comparison targets; they do not classify MS 408. [Institutional account](https://stin.hr/tipovi-glagoljice/kurzivna-glagoljica/).

The earlier claim that gallows are conclusively Croatian “broken ligatures” is withdrawn. Shape complexity and word position do not determine a sound value or abbreviation function. The project's [gallows study](../transcription/hand_sheet/01_GALLOWS_STUDY.md) records no associated abbreviation marks in its forty sampled instances and explicitly limits what can be inferred from the image resolution. Neither that absence nor the proposed resemblance independently identifies the script. See [Why investigate Croatian Glagolitic?](../WHY_GLAGOLITIC.md) for the controlled comparison needed.

## 2. Preserved character assignments

The positional percentages below are rounded values from the historical [character-position CSV](../analysis/positional_distribution.csv). They describe that source's literal EVA-character counts, not independently identified manuscript graphemes. In particular, the CSV counts `c` and `s` separately; its figures must not be presented as measured `ch` and `sh` digraph frequencies. These historical counts are not a new run on the current 244-source recipe union.

**Legacy labels** record the original HIGH/MEDIUM assessments. These are historical model judgements, not calibrated probabilities or current findings of linguistic correctness. Meanings and grammatical functions in every table are candidate assignments requiring independent support.

### 2.1 Initial-operator proposals

| EVA | Historical position count | Proposed Glagolitic source | Proposed sound | Assigned interpretation | Legacy label |
|---|---|---|---|---|---|
| `q` | 98.50% initial | Ⰽ + Ⱁ (Kako + On) | /ko/ | Relative/interrogative “which, who” | HIGH |
| `ch` | `c`: 50.49% initial; digraph not measured here | Ⱈ (Xer) | /h/ or /x/ | Directional prefix | HIGH |
| `sh` | `s`: 58.33% initial; digraph not measured here | Ⱎ (Sha) | /š/ | Comitative “with” | HIGH |
| `o` | 32.05% initial | Ⱁ (On) | /o/ | Topic “about” | MEDIUM |
| `d` | 26.43% initial | Ⰴ (Dobro) | /d/ | Connection with `do`, “to, until” | MEDIUM |

The comitative assignment needs an attested form from the relevant period and dialect. A dialectal `š` meaning `s/sa` is documented in the [Lower Sutla dictionary](https://ikavci.ihjj.hr/?letter=%C5%A1), but that does not establish a fifteenth-century Ragusan usage. The directional meaning assigned to `ch` also remains unverified here. Similarity to a modern function word cannot supply the missing historical grammar.

### 2.2 Gallows and proposed cluster expansions

| EVA | Historical medial proportion | Historical character count | Preserved cluster alternatives | Proposed role |
|---|---:|---:|---|---|
| `k` | 89.88% | 10,596 | /st/ or /sk/ | Abbreviated cluster |
| `t` | 85.31% | 6,789 | /tr/ or /tv/ | Abbreviated cluster |
| `f` | 72.71% | 491 | /pr/ or /fr/ | Abbreviated cluster |
| `p` | 65.50% | 1,661 | /pl/ or /sp/ | Abbreviated cluster |

Position is an observation; “abbreviated cluster” is its proposed explanation. The earlier claim that `p` was the least frequent gallows conflicts with these counts and is removed. The earlier `itra` and `upra` examples supplied no independently sourced historical attestation for their assigned meanings, so they are not retained as linguistic evidence. Cluster alternatives remain available for explicitly registered comparisons; selecting whichever alternative produces an attractive word is model fitting, not a held-out test.

### 2.3 Proposed stem elements

| EVA | Historical medial proportion | Proposed Glagolitic source | Proposed sound | Assigned role | Legacy label |
|---|---:|---|---|---|---|
| `e` | 98.64% | Ⰵ (Est) | /e/ | Stem vowel | HIGH |
| `i` | 99.78% | Ⰹ (Izhe) | /i/ | Stem vowel | HIGH |
| `a` | 87.02% | Ⰰ (Az) | /a/ | Stem vowel | HIGH |
| `h` | 99.58% | Part of a proposed cluster | Unspecified here | Component of `ch`/`sh` | HIGH |

The `h` position count does not prove that standalone `h` is impossible. The legacy renderer has an explicit standalone fallback; consult its implementation for emitted output.

### 2.4 Proposed final elements

| EVA | Historical final proportion | Proposed Glagolitic source | Historical sound proposal | Assigned grammatical role | Legacy label |
|---|---:|---|---|---|---|
| `y` | 84.50% | Ⱏ (Yer) or an interpreted `-i` | /i/ or /ɨ/ | Adjectival/genitive ending | HIGH |
| `n` | 95.42% | Ⱀ (Nashi) | /n/ | Noun ending, e.g. `-an`, `-in` | HIGH |
| `r` | 73.40% | Ⱃ (Rtsi) | /r/ | Agent ending, e.g. `-ar`, `-er` | HIGH |
| `l` | 52.96% | Ⰾ (Ljudije) | /l/ | Noun ending, e.g. `-al`, `-ol` | MEDIUM |
| `m` | 91.43% | Ⰿ (Myslite) | /m/ | Instrumental ending, e.g. `-om`, `-em` | MEDIUM |

These are the historical proposals, not established sound values or demonstrated case paradigms. The legacy renderer retains `y` as its Latin placeholder for Yer. **Yer is not Yat.** An arbitrary final `-i` does not establish an ikavian reflex: a jat argument requires independently identified words with historical jat and systematic correspondences. [Jat reference](https://enciklopedija.hr/clanak/jat).

## 3. Candidate decompositions and lexical targets

The proposed decomposition is `[operator] + [stem, possibly with a cluster expansion] + [suffix]`. Components and unresolved material must be recorded explicitly. The following are illustrations of the assignments, not attested Croatian phrases:

| EVA example | Literal candidate expansion under this table | Evidential status |
|---|---|---|
| `qokedy` | `ko-o-[st/sk]-e-d-i` | No independently established word or sentence meaning |
| `chedy` | `h-e-d-i` or `x-e-d-i` | Function and lexical analysis unresolved |
| `shol` | `š-o-l` | “With oil” depends on both the comitative and oil assignments |
| `daiin` | `d-a-i-i-n` | Compressing `ii` or interpreting this as “given” requires additional rules and evidence |
| `oteey` | `o-[tr/tv]-e-e-i` | Compressing `ee` requires an additional rule; meaning unresolved |

Croatian `da` is not automatically the imperative “give”; the imperative of `dati` is `daj`. This matters when evaluating the separate decoder's dose interpretation. [Dictionary entry](https://rjecnik.hr/search/?q=dati&strict=yes).

The following vocabulary is retained as a list of **candidate comparison targets**. Each proposed EVA association is an internal assignment, not evidence of a manuscript word identification. Modern Croatian spelling alone does not establish a medieval form, a uniquely Croatian reading or Ragusan provenance.

| Croatian target | Gloss | Historical possible EVA association |
|---|---|---|
| `korijen` | root | `qor-`, `kor-`; separately proposed `ed` |
| `ulje` | oil | `-ol`, `ol-` |
| `trava` | herb/grass | `tr-`, `-av-` |
| `cvijet` | flower | `cv-`, `-et` |
| `list` | leaf | `l-st`, `-ist` |
| `sjeme` | seed | `sj-`, `-me` |
| `sok` | juice | `sok`, `-ok` |
| `prah` | powder | `pr-`, `-ah` |
| `mast` | ointment/fat | `mast`, `-st` |
| `voda` | water | `vod-`, `-da` |
| `med` | honey | `med`, `-ed` |
| `ocat` | vinegar | `oc-`, `-at` |

For language testing, independently source the relevant historical word forms and inflections before evaluating unseen passages. The [Croatian evidence dossier](../validation/PROOF_KIT_RAGUSAN_CROATIAN_v1.md) identifies a testable `kost` inflectional family and explains why the word alone does not discriminate Croatian from related Slavic languages.

## 4. Historical comparison and regional attribution

Croatian Glagolitic medical texts provide a concrete external comparison class. The [medical comparanda register](../docs/CROATIAN_MEDICAL_COMPARANDA.md) identifies HAZU IV d 56 and IV d 55 with dates, script descriptions and exact scholarly source pages. Their association with the Novi Vinodolski area requires a northern-Adriatic comparison alongside a Ragusan hypothesis.

A Dubrovnik pharmacy, multilingual trade or a possible journey through Italy cannot establish where MS 408 was written, what language it contains or how its signs function. The earlier unsourced recipe totals, trade-secret explanation and imagined Ragusa-to-Prague transmission route are removed from this map's evidential case. Regional provenance remains unresolved; see [provenance status](../docs/PROVENANCE_STATUS.md).

## 5. What has and has not been tested

| Item | Reproducible or inspectable basis | What it establishes |
|---|---|---|
| Character positions | [Historical CSV](../analysis/positional_distribution.csv) | Properties of the selected EVA strings, conditional on transcription and counting rules |
| Historical frequency correlation `r = 0.613` | [Heuristic implementation](../scripts/glagolitic_validation.py) and [retained report](../analysis/validation_summary.md) | A calculation against approximate reference frequencies without a pinned external corpus; no demonstrated language specificity |
| Basic vowel/consonant-run filter | Same implementation and report | Presence of an `aeiouə` character and no nonvowel run longer than four; not Croatian phonotactic validity |
| Correct Unicode letter identities | [Unicode chart](https://www.unicode.org/charts/PDF/U2C00.pdf) and [regression tests](../06_Pipelines/tests/test_glagolitic_legacy_integration.py) | Consistency of named letters and displayed codepoints |
| Deterministic recipe generation | [Compiler audit](../validation/compiler_audit/audit_current_corpus.py) | Reproduction of specified software outputs, not independent translation accuracy |
| Croatian language and Glagolitic script identity | [Current evidence dossier](../validation/PROOF_KIT_RAGUSAN_CROATIAN_v1.md) and [script comparison guide](../WHY_GLAGOLITIC.md) | Unresolved; assignments still require discriminating external tests |

The old “all PASS” and “validated morpheme system” conclusions are withdrawn. The string filter accepts `xxxxa` and `zxcva` while rejecting the attested Croatian words [krv](https://rjecnik.hr/mreznik/krv/) and [prst](https://hjp.znanje.hr/index.php?id=dl5vXRM%3D&show=search_by_id). Its pass rate cannot validate Croatian. The current corrected language and perturbation controls also fail to establish the claimed specificity; their results belong in the evaluation alongside favourable observations.

## 6. Reproducible application protocol

1. Select the exact source identifier, transcription and parser configuration. Record hashes and overlapping page/panel representations.
2. Freeze the assignment set and all expansion alternatives before evaluating an unseen passage. Record which rules are exploratory rather than silently adding them after seeing a desired word.
3. Preserve every unmatched character and every proposed expansion. Check the executable decoder's token records rather than inferring its behaviour from this table.
4. Compare the resulting forms, inflections and sentence relations with independently transcribed historical material and matched competing-language controls.
5. Report failures, alternatives and the whole evaluation denominator. A dictionary resemblance, a parser score and a historically supported grammatical reading are different observations.

For example, the original `qokeedy` illustration yields `ko-o-st-e-e-d-i` or `ko-o-sk-e-e-d-i` before any additional vowel-compression rule. The older strings `koostedi` and `kooskedi` implicitly compressed `ee`. No independently established Croatian identification is supplied for either. This example demonstrates the need to account for each transformation, not a successful reading.

## 7. Next evidence to obtain

The useful next steps are registered comparisons of dated hands, independently transcribed historical medical vocabulary and grammar, and held-out evaluation with matched alternatives. Obtain exact page/crop identities, preserve uncertain readings and seek specialist adjudication without presenting the desired decipherment as established. See the [comparative gold protocol](../docs/COMPARATIVE_GOLD_PROTOCOL.md) and [medical comparanda register](../docs/CROATIAN_MEDICAL_COMPARANDA.md).

The earlier claim that previous scholars universally used the wrong script, model, expertise or geography was unsupported. It supplies no evidence for this mapping and is withdrawn. The [February version](https://github.com/denoflore/ZFD/blob/d69d806ea50a4c164c2597b5d4a6ccf22a0c5a5f/mapping/FINAL_CHARACTER_MAP_v1.md) remains available in Git history.
