# Decoy language comparison: current audit and historical results

> [!NOTE]
> The source-clean audit of 29 November 2026 supersedes the June headline
> counts. It retains the candidate key and matching rules and still finds no
> demonstrated Croatian advantage. The June table remains below as history.

<!-- zfd-evidence-status
evidence_status: legacy_eva_derived_hypothesis
primary_input: inherited_transcription
image_native_confirmed: false
translation_confirmed: false
provenance_confirmed: false
-->

## Current design and source corrections

The audit holds the proposed EVA-to-phoneme key, operator/suffix stripping and
gallows alternatives fixed. It compares Croatian, Slovenian, Czech, Slovak,
Polish, Italian and Latin dictionary resources using the same candidate rules.
The ZFD semantic lexicon is not used in dictionary matching. The inherited key
was developed for the Croatian hypothesis; excluding that lexicon does not make
the key an independently established reading of the manuscript.

| Source selection | Identifiers | Selected LSI records | Cleaned tokens | Word types |
|---|---:|---:|---:|---:|
| Primary: one preferred reading per exact LSI record | 226 | 5,221 | 37,892 | 8,079 |
| Sensitivity: all recorded readings in the raw-EVA files | 201 | Not applicable | 43,246 | 8,386 |

The primary selection uses the existing reader source adapter, without raw-file
whole-page aliases. Distinct LSI record IDs remain distinct even when their text
repeats. The raw-file sensitivity retains its whole-page/panel and parallel-reading
overlap. Both use the shared cleaned tokenizer, preserving drawing interruptions
and commas as word boundaries. These are source-record counts, not counts of
independently adjudicated physical manuscript tokens.

The June tokenizer discarded dot-separated chunks containing filler, markup or
other boundaries. On the same 201 files, the correction restores 7,435 token
occurrences and 2,001 word types, while excluding one `opal` occurrence inside an
angle-bracket comment. The dictionary-header correction also retains `abac`, the
first entry of the headerless Latin stem list; numeric Hunspell count headers
continue to be skipped. The key and dictionaries were not refitted.

[Current machine receipt](../evidence_audit/LANGUAGE_AUDIT_2026-11-29.json) ·
[Source-clean audit implementation](../evidence_audit/audit_language_specificity.py) ·
[Integrated evidence report](../evidence_audit/REPORT.md)

## Matching and uncertainty

The exact tier accepts a complete candidate of at least three characters that
equals a stored dictionary entry. The primary tier, named `prefix4`, accepts
those exact matches plus complete candidates of at least four characters that
are prefixes of stored entries. It does not truncate candidates to their first
four characters. For example, a five-character candidate must match all five
characters at the start of an entry to qualify through the prefix rule.

Lift is the token-weighted real match rate divided by the corresponding
dictionary's token-weighted shuffled match rate. Three within-word character
shuffles are drawn per type. The audit uses 500 word-type bootstrap resamples,
retaining occurrence weights and sharing each resample across languages for
paired Croatian-minus-control differences. Intervals are 2.5th–97.5th percentile
intervals conditional on those fixed null draws. They exclude null-generation,
page/hand-clustering and model-selection uncertainty. The paired intervals are
exploratory and unadjusted for multiple comparisons.

## Current primary results

| Dictionary | Real match % | Shuffled match % | `prefix4` lift | Conditional 95% interval |
|---|---:|---:|---:|---:|
| Croatian | 22.575 | 6.014 | 3.754 | [2.710, 5.514] |
| Slovenian | 26.306 | 8.113 | 3.243 | [2.447, 4.329] |
| Czech | 34.604 | 10.939 | 3.163 | [2.513, 4.006] |
| Slovak | 31.711 | 9.882 | 3.209 | [2.494, 4.099] |
| Polish | 38.615 | 10.298 | 3.750 | [2.958, 4.853] |
| Italian | 24.897 | 6.468 | 3.849 | [2.861, 5.393] |
| Latin | 21.099 | 3.716 | 5.678 | [3.816, 8.153] |

All six primary paired intervals for Croatian-minus-control lift include zero.
Croatian-minus-Latin is −1.924, with interval [−4.340, +0.049]. The higher Latin
point estimate does not establish Latin identity: these are heterogeneous
dictionary resources evaluated through the same proposed key.

The source sensitivity and exact-entry tier are also retained:

| Dictionary | Clean raw-file `prefix4` lift | Preferred-LSI exact-entry lift |
|---|---:|---:|
| Croatian | 4.154 | 3.534 |
| Slovenian | 3.295 | 3.497 |
| Czech | 3.245 | 2.506 |
| Slovak | 3.335 | 3.104 |
| Polish | 3.254 | 3.793 |
| Italian | 4.243 | 3.566 |
| Latin | 4.409 | 8.951 |

The raw-file sensitivity yields positive unadjusted paired intervals for
Croatian against Slovenian and Czech. Those differences are not resolved in the
preferred-record primary analysis; Croatian does not lead Italian or Latin in
either source selection. This sensitivity therefore supplies no general
Croatian identification result.

## Interpretation and limits

Ordered strings obtain higher match rates than these within-word character
shuffles under the given candidate rules. Shuffling also disrupts EVA digraphs;
this control is not a matched competing-language model or a test of every
structured nonlinguistic text generator. The result does not justify the former
claim that a glyph-soup hoax is strongly disfavoured.

The Hunspell lists contain entries without affix expansion, while the Latin list
contains stems. The retained ASCII folding collapses distinctions and drops
undecomposed characters such as Polish `ł`. Per-dictionary null calibration does
not equalize historical vocabulary, morphology or dictionary representation.
This seven-resource comparison includes neither an Old Croatian/dialect-specific
dictionary nor Serbian, and cannot eliminate those untested alternatives.

The former appeal to “provenance locks”, positive layer perturbation and noise
robustness is withdrawn as a positive interpretation of this result. The
corrected structural controls are non-discriminating, the historical commodity
claims require the separate [source audit](../evidence_audit/V27_SOURCE_AUDIT.md),
and none independently resolves this dictionary comparison into a Croatian
identification. The CSV pipeline's separate historical “coherence” score is
unchanged by word-order permutation in all ten audited folio/configuration
cases; it cannot supply a sentence-semantic confirmation here.

A further language test needs historically comparable resources, declared
grammatical diagnostics, equal opportunities to fit candidate models and unseen
evaluation material. That test has not been completed by this audit.

## June 2026 historical snapshot

The original report was dated 9 June; the retained JSON records
`2026-06-10T05:34:29.879483` without a timezone. Its 35,812 tokens and 6,385 types
are the subset admitted by the old tokenizer across 201 files. They are not the
complete cleaned inventory. Its original matching table is preserved below;
the current audit above supersedes it for current quantitative claims.

| Language | Dict size | Real % | Null % | Lift | Historical 95% CI |
|---|---:|---:|---:|---:|---:|
| Croatian | 53,167 | 21.8 | 5.3 | 4.07 | [3.06, 5.56] |
| Slovenian | 242,205 | 26.2 | 7.1 | 3.70 | [2.82, 4.98] |
| Czech | 241,373 | 34.3 | 9.7 | 3.52 | [2.89, 4.43] |
| Slovak | 154,457 | 31.4 | 8.8 | 3.56 | [2.84, 4.53] |
| Polish | 297,133 | 38.0 | 10.8 | 3.52 | [2.86, 4.47] |
| Italian | 95,012 | 24.0 | 5.5 | 4.40 | [3.20, 6.28] |
| Latin | 48,370 | 21.3 | 4.3 | 4.93 | [3.44, 7.74] |

The original [JSON](decoy_results.json), [script](run_decoy_test.py) and
[dictionary files](dictionaries/) remain available for historical inspection.

## Reproduce the current audit

From the repository root:

```bash
python validation/evidence_audit/audit_language_specificity.py --output /tmp/zfd-language-audit.json
python -m pytest validation/evidence_audit -q -p no:cacheprovider
```

The current audit does not overwrite the June or November historical receipts.
