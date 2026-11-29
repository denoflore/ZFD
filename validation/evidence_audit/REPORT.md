# Croatian evidence audit: corrections and retained evidence

**29 November 2026.** Base revision: `d69d806ea50a4c164c2597b5d4a6ccf22a0c5a5f`.

The review checks whether the repository's affirmative Croatian case follows from its sources and executable results. It corrects real rendering and selection errors, identifies directly relevant historical medical manuscripts, and withdraws claims that fail reproduction or source inspection. The result is a more inspectable hypothesis, **not a demonstrated identification of the language or provenance of MS 408**.

<!-- zfd-evidence-status
evidence_status: legacy_eva_derived_hypothesis
primary_input: inherited_transcription
image_native_confirmed: false
translation_confirmed: false
provenance_confirmed: false
-->

## What now supports investigation

| Evidence | Verified support | Limit |
|---|---|---|
| Dated Croatian Glagolitic medical manuscripts | Fourteenth-century HAZU IV d 56 and fifteenth-century HAZU IV d 55 contain medical recipes in the relevant scribal/language tradition | A historical comparison class, not a match to MS 408; their Novi Vinodolski association also prevents assuming Ragusan exclusivity |
| Ragusan documentary records | Medical recruitment on 7 August 1359 and named apothecaries in the 1363 section | An actual medical setting, not a manuscript ownership trail |
| Independent institutional account | Mala braća museum describes a recipe collection and pharmaceutical exchange, including drugs obtained from Venice | Does not date every recipe or identify the manuscript |
| Explicit decoder and source accounting | Current readings, mappings, residue and alternative source selections can be inspected and reproduced | Reproducibility does not establish the meanings assigned by the model |
| Croatian lexical candidates such as `kost` | The word and its inflectional relatives are attested in Croatian and Croatian Church Slavonic | Shared Slavic cognates prevent using a single word as Croatian-specific proof |

The [medical comparanda dossier](../../docs/CROATIAN_MEDICAL_COMPARANDA.md) gives exact witnesses, manuscript dates and source pages from Dürrigl and Fatović-Ferenčić's [2024 original research](https://hrcak.srce.hr/325727), especially pp. 22–23. These witnesses are identified comparison targets, not newly acquired or adjudicated training data. The [current Croatian evidence dossier](../PROOF_KIT_RAGUSAN_CROATIAN_v1.md) separates established language facts, proposed readings and tests still needed.

The same study prints a directly relevant bilingual medical passage from **IV d 56, f. 10r–v** on p. 27 and note 29. It explicitly distinguishes Latin `cilidonie` from Croatian `rosopastь` and records preparation instructions. This supplies an actual external language/genre comparison locus; this audit establishes no corresponding reading in MS 408.

## 1. Corrected Glagolitic letter identities

The legacy renderer and its references contained Unicode assignment errors. For example:

| Intended letter | Correct character | Former error |
|---|---|---|
| Kako | Ⰽ U+2C0D | Djervi at U+2C0C |
| Sha | Ⱎ U+2C1E | Pe at U+2C1A |
| Tsi | Ⱌ U+2C1C | Otu at U+2C19 |
| Chrivi | Ⱍ U+2C1D | Shta at U+2C1B |
| Shta | Ⱋ U+2C1B | Tsi at U+2C1C |
| Yat | Ⱑ U+2C21 | Yer at U+2C1F |
| Yu | Ⱓ U+2C23 | Yat at U+2C21 |

Reference entries and the reverse reading of Kako were corrected against the [official Unicode chart](https://www.unicode.org/charts/PDF/U2C00.pdf). The compound outputs now follow their declared Latin assignments: `cth→kth`, `cph→kph`, `ckh→kkh`, `cfh→kfh`. The invented “Yo” entry at the Yeri code point was removed. Yat uses conventional `ě`; this does not assign a dialect reflex to every word.

The 225 legacy Glagolitic JSON/Markdown pairs were regenerated: **5,216 lines and 37,026 words**. The digital edition was rebuilt from those overlays and the unchanged 244 recipe files. Canonical EVA sources, recipe lexicons and recipe outputs were preserved. Correct Unicode makes the output agree with the stated mapping; it does not prove that the manuscript sign is the corresponding Glagolitic letter. Modern font glyphs are not dated medieval exemplars.

The edition's shared-stem graph also emitted its stem lists in process-dependent set order. Those lists are now sorted for reproducible output. Its **244 nodes and 29,325 edges**, all stem sets and numerical scores remain unchanged. The graph describes shared assigned stems, not a sequence of medical procedures.

## 2. Corrected language comparison

### Input and matching

The June dictionary test discarded chunks containing some metadata, filler, comma and drawing boundaries. The corrected audit uses the shared source adapter and clean tokenizer, without refitting the proposed phoneme key or consulting the ZFD lexicon for the dictionary comparison.

| Selection | Source identifiers | Tokens | Types | Role |
|---|---:|---:|---:|---|
| Preferred LSI | 226 | 37,892 | 8,079 | Primary comparison; 5,221 exact selected records |
| Clean raw files | 201 | 43,246 | 8,386 | Source-selection sensitivity; retains recorded overlap |
| June raw splitter | 201 | 35,812 | 6,385 | Historical input only |

Relative to the June splitter, the raw sensitivity restores **7,435 occurrences and 2,001 types**, while removing one old-only `opal` occurrence drawn from an angle-bracket comment. The Latin dictionary loader also retains its genuine first entry, `abac`, which the old unconditional header skip lost.

The recipe audit's preferred-LSI denominator remains **36,959**. It uses its own older recipe boundary handling. The new language-test denominator must not be substituted into that recipe percentage.

The legacy tier named `prefix4` accepts an exact dictionary entry for a candidate of at least three characters, or the **whole candidate of at least four characters** as a prefix of a stored entry. It does not truncate both words to four letters. Optional prefix/suffix stripping and literal/expanded gallows candidates are held fixed. Six dictionaries use unexpanded Hunspell entries; Latin uses a stem list. Each language is calibrated against the same three within-word EVA character shuffles per type, each passed through the same candidate generator and matched against that language's dictionary.

### Primary results

| Dictionary | Real token-weighted matches | Null matches | Real/null lift | Conditional 95% interval |
|---|---:|---:|---:|---|
| Croatian | 22.5747% | 6.0136% | 3.7539 | 2.7104–5.5138 |
| Slovenian | 26.3063% | 8.1125% | 3.2427 | 2.4469–4.3291 |
| Czech | 34.6036% | 10.9390% | 3.1633 | 2.5133–4.0064 |
| Slovak | 31.7112% | 9.8825% | 3.2088 | 2.4942–4.0992 |
| Polish | 38.6150% | 10.2977% | 3.7499 | 2.9580–4.8528 |
| Italian | 24.8971% | 6.4684% | 3.8490 | 2.8612–5.3926 |
| Latin | 21.0994% | 3.7158% | 5.6783 | 3.8165–8.1527 |

All six **paired** Croatian-minus-control lift intervals include zero in this primary selection. This comparison does not establish a Croatian advantage. Latin's larger point estimate also does not identify Latin as the manuscript language.

The raw sensitivity gives Croatian lift 4.1544 and Latin 4.4087. It has exploratory positive Croatian contrasts against Slovenian and Czech, but these do not persist in the primary selection and do not establish superiority over Italian or Latin. Exact-entry matching gives primary Croatian lift 3.5341 and Latin 8.9507, again without establishing Croatian superiority over the comparison set.

Intervals use **500 paired word-type bootstrap resamples**, carrying original token frequencies and sharing resampled types across languages. Null draws are held fixed. They are conditional, unadjusted exploratory intervals, not language probabilities or page/hand uncertainty estimates. Legacy ASCII folding is retained, including collapse of accents and loss of undecomposed Polish `ł`. Historical vocabulary and morphology are not equivalent across these dictionaries. The inherited key was developed for the Croatian hypothesis, there is no equally refitted competitor, and there is no Old Croatian, dialect-specific or Serbian dictionary control. Character shuffles also break EVA digraphs.

Full results, source manifests, input hashes, seeds and paired contrasts: [LANGUAGE_AUDIT_2026-11-29.json](LANGUAGE_AUDIT_2026-11-29.json). The [updated decoy report](../decoy_language_test/DECOY_TEST_REPORT.md) retains the June comparison as history.

## 3. What the old “coherence” score measures

The CSV-pipeline score is:

`0.30 × known-stem ratio + 0.25 × capped operator-type diversity + 0.25 × capped model-gloss-category diversity + 0.20 × mean assigned confidence`.

It contains no term for token order or independent semantic judgement. A seeded permutation of word order leaves the score and component counts unchanged in **all ten** folio/configuration cases. Calling it sentence syntax, procedural continuity or independently measured semantic coherence is unsupported.

The archived v3 decision labels remain **5/5 frozen** and **4/5 shipping** under the original per-comparison gates. They are not familywise significance claims. Each of the three baselines has 30 null draws per folio. The minimum plus-one empirical p-value is **1/31 = 0.032258**, saved as 0.0323. A post hoc Holm check rejects **0/15** comparisons within either configuration and **0/30** jointly. This documents multiplicity and finite resolution without rewriting the historical decision rule. Non-rejection does not establish equivalence.

The corrected November perturbation findings also remain adverse: noise robustness is **NON-DISCRIMINATING**, and the operator effect is stronger on shuffled text. Their archived receipts were not refitted or overwritten.

## 4. Historical evidence: replaced aggregates with checked records

The [V27 source audit](V27_SOURCE_AUDIT.md) pins the exact OCR and scanned edition. Both title pages identify the edition as **1895**, not the corrupted OCR years. The earlier “rare ingredient” support fails:

- The alleged aloe occurrence is OCR `galoe`, printed `galee`, in a galley-work payment on p. 46.
- Both alleged rose occurrences concern unrelated personal-name or monetary text on pp. 14 and 19.
- Salt and silver totals double-count nested searches. Honey searches mostly count strings in unrelated words. Wine, oil, wax, weights, names and direction terms also require contextual screening.
- A genuine `pipere` reference occurs in a gift proposal marked `cassum`; it is not evidence of a completed import. The other pepper-root hit is `piperata` and must retain that distinct term.

The surviving positive records are specific: medical recruitment, named apothecaries and institutional pharmaceutical exchange. They support the feasibility of a medical setting, without assigning the manuscript's language or place. The old three-source confirmation percentage and “provenance lock” are withdrawn. The pharmaceutical ingredient list assembled for that comparison is a synthesis, not a dated archival inventory.

The source audit records all rare hits and keeps manual scan readings separate from automated searches. Its script verifies the exact OCR hash and reproduces search counts and offsets. Similar *Liber Statutorum* aggregates remain unvalidated pending a separate context audit.

## 5. Folio selection and linguistic wording

The Phase 5 selector truncated three-digit folio numbers, excluding f100–f102 from the intended 75–102 range. Its annotation joins could also conflate sides. The corrected code retains full leaf numbers, uses exact side/panel IDs, and strips only the known `_est` suffix from annotation names. The old archive cannot be overwritten through the current command.

This changes the raw substring totals from `al=870, ar=883` to **`al=908, ar=939`**, giving a ratio of **0.966986**. The original semantic threshold still fails. The annotations cover five presumed liquid scenes, have no balanced heat-control group and are not independently adjudicated. The measurements are substring searches, not emitted ingredient identities. [Separate selection receipt](PHASE5_SELECTION_2026-11-29.json).

The old “phonotactic validity” function is now accurately named `passes_basic_string_filter`. It only requires an `a/e/i/o/u/ə` vowel and limits consecutive consonants. It accepts `xxxxa` and `zxcva`, but rejects genuine Croatian `krv` and `prst`. Compatibility aliases remain for old callers; neither the rule nor its percentage establishes Croatian phonology.

The current dossier also corrects linguistic shortcuts: `kost` has shared Slavic cognates; `i` is not automatically an Ikavian jat reflex; the ordinary imperative of `dati` is `daj`/`dadni`, while `da` has other grammatical functions; and attested dialectal `š` cannot be assigned to medieval Ragusa without a dated example. Unsupported specialist-opinion attributions, eight-test script proof and travel narratives have been withdrawn or explicitly marked as historical proposals.

## 6. Verification and preservation

The final [verification receipt](VERIFICATION_2026-11-29.json) records executed commands, test outcomes, source/hash checks, generated-output counts and preservation checks. The current compiler audit reproduces all **244** canonical recipe files twice with **zero repeat or committed-output mismatches**. Its coverage figures remain **46,578/48,379 = 96.277310%** for the canonical union and **35,568/36,959 = 96.236370%** for preferred LSI. These remain parser measurements, not translation accuracy.

The integrated suite records **429 passed, 4 skipped**. The skips cover two Windows junction checks and two unavailable acquired-image fixtures. A further **17 edition checks passed** after the final label and graph-order refinements. All **245 generated HTML pages** passed local resource/link checks, covering **7,093 references**, with no replacement-character corruption. Graph generation under two different Python hash seeds produced identical canonical JSON.

The language audit was rerun separately and reproduced its numerical results. The documentary audit was rerun from a fresh source download. Canonical recipe data, lexicons, inherited transcriptions and archived control receipts remain unchanged from the base revision. The changes to current documentation and edition labels make these evidence boundaries visible. Historical arguments remain identifiable under explicit corrigenda, with their original versions preserved in Git. Historical PDFs have not been silently rewritten.

From the repository root, using the environment in [GETTING_STARTED](../../GETTING_STARTED.md):

```bash
python -m pytest
python 06_Pipelines/regenerate_corpus.py --check
python validation/compiler_audit/audit_current_corpus.py --output /tmp/zfd-current-audit.json
python validation/evidence_audit/audit_language_specificity.py --output /tmp/zfd-language-audit.json
python validation/evidence_audit/v27_source_audit.py --fetch --output /tmp/zfd-v27-audit.json
python validation/phase5_pharma.py --output /tmp/zfd-phase5-selection.json
python 06_Pipelines/glagolitic_ocr/run_corpus.py --validate
python voynich-edition/scripts/build_data.py
python voynich-edition/scripts/build_site.py
```

The historical medical witnesses make the Croatian hypothesis worth a direct, controlled manuscript comparison. A decisive result would require independently established glyph readings, dated linguistic sequences and superiority to matched alternatives on unseen material. Those remain open results, and the repository now states them as such.
