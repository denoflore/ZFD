# Legacy EVA-to-Glagolitic Transliteration Pipeline

Automated transliteration of Voynich Manuscript EVA transcription into Angular Glagolitic Unicode, supporting the ZFD hypothesis. This retained route starts from IVTFF text; the current image-native programme is documented in [IMAGE_NATIVE_OCR.md](../../docs/IMAGE_NATIVE_OCR.md).

## Overview

This pipeline transforms the IVTFF consensus transcription (Takahashi) through a five-layer interlinear format:

1. **EVA** - Extended Voynich Alphabet (input)
2. **Glagolitic** - Angular Glagolitic Unicode (U+2C00-2C5F)
3. **Latin** - Standard Latin phonetic transliteration
4. **Croatian** - Abbreviated/shorthand Croatian
5. **Expanded Croatian** - Model-derived shorthand expansion with morpheme analysis

The single-word CLI also prints an English gloss. The committed five-layer corpus contains expanded Croatian in its fifth layer, not that English gloss.

The JSON `confidence` fields retain their historical names for compatibility. They measure each word's fraction of EVA characters covered by the mapping. Line, folio and corpus averages are means of word scores; these are not recognition or translation accuracy estimates.

## Quick Start

```bash
# Parse IVTFF transcription
python3 ivtff_parser.py

# Run transliteration on full corpus
python3 run_corpus.py --validate

# Transliterate single word
python3 transliteration_engine.py --word "daiin"
```

## Directory Structure

```
glagolitic_ocr/
├── ivtff_parser.py           # Phase 2: IVTFF parser
├── transliteration_engine.py # Phase 3: 5-layer transliteration
├── run_corpus.py             # Phase 4: Full corpus processing
├── character_reference.py    # Glagolitic alphabet data
├── image_processor.py        # Image preprocessing (requires OpenCV)
├── glyph_extractor.py        # Character segmentation (requires OpenCV)
├── glagolitic_ocr.py         # Main OCR pipeline (requires OpenCV)
├── data/
│   ├── ivtff_parsed.json     # Parsed IVTFF transcription
│   ├── glagolitic_alphabet.json
│   └── folio_iiif_map.json   # Official Yale labels and IIIF service URLs
├── transcriptions/
│   ├── json/                 # Per-folio JSON transcriptions
│   ├── md/                   # Per-folio Markdown transcriptions
│   ├── CORPUS_STATISTICS.json
│   └── CORPUS_STATISTICS.md
└── reports/
    ├── GLAGOLITIC_TRANSCRIPTION_REPORT.md
    ├── confidence_matrix.csv
    └── unmapped_glyphs.csv
```

## Pipeline Phases

### Phase 1: Character Reference (Complete)
- 33 Glagolitic character mappings
- EVA-to-Glagolitic lookup tables
- Template matching infrastructure

### Phase 2: IVTFF Parser
```bash
python3 ivtff_parser.py --validate --sample f13v
```
- Parses IVTFF consensus transcription
- Extracts `;H` (Takahashi) lines as primary
- Outputs: `data/ivtff_parsed.json`

### Phase 3: Transliteration Engine
```bash
python3 transliteration_engine.py --validate
```
- Digraph-priority processing (ch, sh before c+h, s+h)
- Five-layer output for every word
- Morpheme recognition for pharmaceutical terms

### Phase 4: Corpus Run
```bash
python3 run_corpus.py --validate
```
- Processes all 225 retained IVTFF source identifiers (including panel identifiers)
- Generates JSON + Markdown per folio
- Produces corpus statistics
- Reuses the audited reader's labelled Yale references. Panel identifiers retain their exact source ID while referring to the parent side's labelled scans; no panel crop or word coordinates are inferred. Missing image references are explicit, with no invented URL.

### Phase 5: Voynich Edition Integration
The transcriptions integrate with `voynich-edition/` static site:
- Glagolitic CSS for Unicode display
- Toggle between EVA/Glagolitic views
- Mapping-fraction highlighting, separate from recipe-decoder parser scores

### Phase 6: Validation Report
- `reports/GLAGOLITIC_TRANSCRIPTION_REPORT.md` - Scholarly documentation
- `reports/confidence_matrix.csv` - Per-folio metrics
- `reports/unmapped_glyphs.csv` - Unmapped character instances

## Usage Examples

### Transliterate a single word
```bash
$ python3 transliteration_engine.py --word "qokol"

EVA:        qokol
Glagolitic: ⰼⱁⰼⱁⰾ
Latin:      kokol
Croatian:   qokol
English:    which/that [k] -ol (oil/liquid)
Mapped-character fraction: 1.00
```

### Process a single folio
```bash
python3 run_corpus.py --sample f13v
```

### View corpus statistics
```bash
cat transcriptions/CORPUS_STATISTICS.md
```

## Dependencies

**Core (no external deps):**
- Python 3.8+
- Standard library only

**Image Processing (optional):**
- OpenCV (`pip install opencv-python`)
- NumPy (`pip install numpy`)

Image processing is only needed for the OCR components (`glagolitic_ocr.py`, `image_processor.py`, `glyph_extractor.py`). The transliteration pipeline works without them.

## Output Formats

### JSON (per folio)
```json
{
  "folio": "f13v",
  "iiif_url": "https://...",
  "lines": [
    {
      "line_num": 1,
      "layers": {
        "eva": "koair chtoiin otchy kchod",
        "glagolitic": "ⰼⱁⰰⰹⱃ Ⱈⱅⱁⰹⰹⱀ ...",
        "latin": "koair htoiin ...",
        "croatian_short": "...",
        "croatian_expanded": "..."
      },
      "confidence_avg": 0.98
    }
  ],
  "statistics": {...}
}
```

### Markdown (per folio)
```markdown
# Folio F13V - Glagolitic Transcription

## Line 1
| Layer | Text |
|-------|------|
| EVA | koair chtoiin otchy kchod |
| Glagolitic | ⰼⱁⰰⰹⱃ Ⱈⱅⱁⰹⰹⱀ ... |
...
```

## Validation

Run validation on all phases:
```bash
python3 ivtff_parser.py --validate
python3 transliteration_engine.py --validate
python3 run_corpus.py --validate
```

Expected output:
- All checks should show `[PASS]`
- f13v should have exactly 10 lines
- f1r line 1 should start with "fachys"
- No zero-word folios

## Known Limitations

1. **Source Dependency**: Output accuracy depends on IVTFF transcription accuracy. This route does not recognize glyphs directly from manuscript pixels.
2. **Morpheme Coverage**: The legacy model uses a small candidate pharmaceutical vocabulary; unknown morphemes are marked with `[?]`.
3. **Font Requirements**: Requires Glagolitic Unicode font for proper display
4. **Counting**: Its 225 source identifiers, 5,216 selected lines and 37,026 words belong to this selector, not the canonical recipe decoder's 244 identifiers or the image-native programme's 210 surfaces.

Validation failures return a nonzero process status. The corpus contains full source-selection output; mapping coverage alone does not establish the linguistic reading.

## Integration with Voynich Edition

The transcriptions are automatically loaded into the digital edition:
```bash
cd voynich-edition/scripts
python3 build_data.py  # Loads Glagolitic transcriptions
python3 build_site.py  # Generates HTML with 5-layer display
```

## License

CC BY-SA 4.0 - Part of the ZFD Project

## References

- [IVTFF Transcription](http://www.voynich.nu/)
- [EVA Encoding](http://www.voynich.nu/extra/eva.html)
- [Glagolitic Unicode](https://www.unicode.org/charts/PDF/U2C00.pdf)
