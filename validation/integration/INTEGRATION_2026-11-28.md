# Branch integration: 28 November 2026

This working receipt records the consolidation of ZFD research into `main`.
The final verification section is populated after the integrated checks run.

## Source revisions

| Source | Revision |
|---|---|
| Audited main and folio reader | `da6f48156209eceb8834219219b78f30c3a5029b` |
| Image-native research | `391baf2d4370a824988ab6ced41aaaa22abcd689` |
| Palaeographic observations | `bbc1ba325b560bd54f8ea3d5292f746968fb8a57` |
| Legacy digital edition and transliteration | `211c812487fc15b7574764f997aeb380331f06f8` |
| LGN temporal-attention experiment | `6eb7ae023b6aed6b69f820300910ca6016b55ff4` |

## Integration decisions

- Preserve main's November compiler, tokenizer, match-provenance and reader fixes.
- Retain the current Yale image map at its existing path; preserve the older Internet Archive index under an explicit historical filename.
- Keep recipe-source, legacy transliteration and image-native surface counts separate.
- Integrate all ZFD test surfaces in the default test command. Keep the standalone LGN experiment's environment and tests independent.
- Preserve the inherited-transcription research overview and every original branch in merge ancestry.
- Keep image-native recognition, held-out gold, translation adjudication and provenance outcomes unresolved where the committed evidence remains unresolved.

## Verification

Pending completion of the integrated executable checks.
