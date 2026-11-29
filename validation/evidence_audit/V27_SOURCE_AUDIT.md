# V27 source audit: verified contexts and rejected commodity counts

**Review date:** 29 November 2026. **Scope:** the exact Internet Archive OCR file cited in the February V27 reports, with selected readings checked against its scanned book. This audit concerns documentary evidence, not the validity of a Voynich reading.

## Result

The reported V27 aggregates cannot be used as verified commodity counts. Several numbers reproduce literal substring searches that include unrelated words, OCR errors, personal names and modern front matter. Salt and silver additionally double-count nested searches. The purported rare aloe and rose attestations are false positives in the cited source.

There is still useful positive evidence: the volume contains named apothecaries, physician recruitment, commodity regulations and an explicit pepper reference. These are now identified by printed page and scan. They establish a real medical and commercial setting; they do not connect MS 408 to a specific pharmacy or establish its language.

## Source identity and edition

- [Exact OCR download](https://archive.org/download/monumentaspecta09unkngoog/monumentaspecta09unkngoog_djvu.txt): **1,031,397 bytes**, SHA-256 `084c15ad7cb411ca0ddd5d56c67f9c2a2c58cd821f90781d78de32cd2e157bf9`.
- [Scanned PDF](https://archive.org/download/monumentaspecta09unkngoog/monumentaspecta09unkngoog.pdf): **383 scan pages**, SHA-256 `2870cb6702a60aa04b4b44e6d3cab0319334c128f026b19188fe473c7e4bd4a9`.
- [Series title page, scan n6](https://archive.org/details/monumentaspecta09unkngoog/page/n6/mode/1up): *Monumenta spectantia historiam Slavorum meridionalium*, volume XXVII, Zagreb, **1895**.
- [Volume title page, scan n7](https://archive.org/details/monumentaspecta09unkngoog/page/n7/mode/1up): *Monumenta Ragusina: Libri Reformationum*, tomus III, **1359–1364**, Zagreb, **1895**.
- [Preface, scan n9](https://archive.org/details/monumentaspecta09unkngoog/page/n9/mode/1up): dated **10 December 1895**. The Academy's board says it asked **Josip Gelcich** to proofread against the original and supplement passages. The three names collected for the wider series should not be silently presented as three joint editors of this particular volume.

The OCR misreads the series-title year as `1896` and the volume-title year as `1805`. The scanned title pages both read **1895**. This is why the scan, rather than an unreviewed OCR numeral, controls the bibliographic statement.

The complete raw OCR has **159,950 whitespace-separated tokens**. This is a mechanically defined inventory including Google front matter, title matter, notes and the index. It is not a replacement historical-corpus denominator for the earlier 156,914 or 158,612 figures, whose preprocessing was not supplied.

## Reproduced failures in the aggregate search

All counts below use the complete pinned OCR with case-insensitive literal matching. “Whole token” uses regex word boundaries and is also vulnerable to OCR errors. No row substitutes a mechanically counted result for a screened historical total.

| Earlier claim | Exact reproduction or diagnostic | Consequence |
|---|---|---|
| Salt: 523 | `sal` 403 + `sale` 75 + `salis` 45 = **523**. The union has **403 distinct start positions**. The `sal` hits include `salario`, `salarium`, `salvo` and `salutem`. | The same salt-like string is counted repeatedly, alongside non-salt words. |
| Honey: 72 | `mel` gives **72** substrings; `melle` gives **0**. Frequent containing tokens include `melius`, `meliori`, `meliorem`, `Melita` and `Melite`. Exact `mel` and `melle` both have **0** whole-token matches. | The reported total does not establish 72 honey references. This diagnostic does not prove honey absent under every spelling or inflection. |
| Wax: 20 | `cera` gives **20** substrings, including `fecerat`, `invicera` and prison-related OCR forms. Only **1** whole `cera` occurs. | A real `cera` reference can survive without validating the aggregate 20. |
| Silver: 28 | `argentum` 6 + `argent` 22 = **28**, but only **22 distinct start positions**. | Nested searches count the six `argentum` occurrences twice. |
| Oil: 11 | `oleum` 8 + `oleo` 3 = **11**, including `coleum`, `tjoleoter` and `voleoiio`. Exact displayed forms yield **8** combined whole-token matches. | Oil is present, but the published root count contains unrelated strings. |
| Wine: 63 | `vinum` 42 + `vino` 21 = **63**, including personal names such as `Savinum` and `Savino`. | Presence of wine does not validate the aggregate as a commodity total. |
| Iron: 22 | The displayed forms `ferrum` and `ferro` give **1 + 4 = 5** literal matches. | The published 22 cannot be reproduced from its stated two forms. |
| Ounces: 6 | `uncia` gives **6** substrings, all contained in OCR tokens such as `denunciare`, `deuunciandum`, `nunciandum` and `renunciaus`; **0** whole `uncia`. | These six hits do not attest ounces. |
| Pounds: 20 | `libra` gives **20** substrings, including **4** modern English `library`/`libraries` occurrences in front matter. | The aggregate mixes historical units with modern digitization text. |
| Tin: 58 | `stagnum` gives **58** matches; inspected contexts refer to the place **Stagnum/Ston**, including travel and provisioning. | The place-name count cannot be used as a tin-trade total. |
| Franciscans: 17 | `francisc` gives **17** substrings, including the personal names `Francisco`, `Franciscus` and `Francisci`. | A personal-name search does not count Franciscan institutions. |
| Eastern/western trade routes: 53/83 | `levante` 53 and `ponente` 83 reproduce the substring totals. The apothecary property entry on p. 328 uses these words for local boundary directions. | Every route claim requires its own context; the aggregates do not measure Mediterranean trade. |

The [machine receipt](v27_source_audit.json) retains all containing whitespace tokens, exact search definitions, representative contexts and offsets. Distinct start positions diagnose overlapping searches; they are not independently adjudicated mentions.

## All rare aloe, rose and pepper-root hits

| OCR search and hit | Printed page / scan | Scan-verified interpretation |
|---|---|---|
| `aloe` inside OCR `galoe` | [p. 46 / n56](https://archive.org/details/monumentaspecta09unkngoog/page/n56/mode/1up) | **1 October 1360:** the print reads `pro laborerio galee`, in a monthly payment to officials for galley work. It is not aloe. |
| `rosa` in OCR personal-name corruption | [p. 14 / n24](https://archive.org/details/monumentaspecta09unkngoog/page/n24/mode/1up) | The printed financial record names `Çive de Çereva`. It is not a rose commodity. |
| `rosa` inside OCR `grosa.` | [p. 19 / n29](https://archive.org/details/monumentaspecta09unkngoog/page/n29/mode/1up) | **28 December 1359:** the print reads `novo plus gross. tribus`, within a rule fixing a blacksmith's charges. It is monetary wording, not rose. |
| `piper` inside `piperata` | [p. 54 / n64](https://archive.org/details/monumentaspecta09unkngoog/page/n64/mode/1up) | `Libras xx de piperata` appears in a list of gifts/provisions. Preserve the actual term; do not silently turn it into a second plain-pepper transaction. |
| `piper` inside `pipere` | [p. 261 / n271](https://archive.org/details/monumentaspecta09unkngoog/page/n271/mode/1up) | **4 May 1363:** pepper and saffron occur in a proposal for a gift to Count Vojslav. That proposal is marked **cassum**; subsequent gift decisions must be read separately. This verifies a pepper reference, not an import or completed delivery. |

All five raw matches are included in the JSON, including original OCR snippets, character offsets, manually read print, review classifications and scan locations. No further aloe or rose substring hits occur in this exact OCR file. Poor OCR still prevents inferring complete historical absence from a failed search.

## Positive records worth retaining

| Record | Direct evidence | What it supports |
|---|---|---|
| [p. 4 / n14](https://archive.org/details/monumentaspecta09unkngoog/page/n14/mode/1up), **7 August 1359** | Council authorizes sending for `uno medico cirogico` and negotiating salary and terms through merchants outside Ragusa. | Concrete municipal medical recruitment and its connection with merchants. |
| [p. 328 / n338](https://archive.org/details/monumentaspecta09unkngoog/page/n338/mode/1up), 1363 section | `Possessio Francisci speciarii` and its boundary decision. | A named apothecary/spice dealer represented in property records. The heading and body repeat the same person. |
| [p. 332 / n342](https://archive.org/details/monumentaspecta09unkngoog/page/n342/mode/1up), 1363 section | `Paulucius speciarius` in a list of property shares. | A second named practitioner in the documentary environment. |
| [p. 333 / n343](https://archive.org/details/monumentaspecta09unkngoog/page/n343/mode/1up) | `Blasius Francisci speciarii` in another property-share list. | A related name-bearing entry, not proof of a fourth independent pharmacy. |

The [official Mala braća museum account](https://malabraca.com/muzej/) independently describes approximately **2,000 recipes**, medicine-making instructions and pharmacists' notes. It says recipes came from pharmacopoeias, travellers, Ragusan captains and physicians, and that drugs were obtained substantially from **Venice**. It also reports the loss of much early documentation in the 1667 fire and uses the monastery's **1317** foundation as the pharmacy's founding date. This is useful institutional testimony, but it does not date every surviving recipe to the fourteenth or fifteenth century, establish an exclusive Ragusan ingredient profile, or identify MS 408.

## Reproduce

From the repository root, with Python's standard library:

```bash
python validation/evidence_audit/v27_source_audit.py \
  --fetch --output /tmp/v27-source-audit.json
```

For an already downloaded source, replace `--fetch` with `--source /absolute/path/to/monumentaspecta09unkngoog_djvu.txt`. Compare the output with the committed JSON. The script refuses bytes whose SHA-256 differs from the recorded source and does not save the full OCR in the repository. It reproduces counts and retrieval, while keeping manual scan interpretations explicitly labelled as such.

The February reports remain historical research records. Their three-source confirmation percentages, rare-commodity “locks” and assertions of statistically impossible coincidence should not be reused as current results. A future commodity concordance needs a deduplicated record-level hit table, page-verified senses and comparable alternative-port corpora before geographical specificity can be estimated.
