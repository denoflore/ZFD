# Voynich Digital Edition

An open-source annotated digital edition of the Voynich Manuscript, based on the Zuger Functional Decipherment (ZFD).

## What This Is

This edition presents the ZFD model's proposed **Ragusan pharmaceutical and procedural reading** of the Voynich Manuscript (Beinecke MS 408). It retains the EVA-derived research outputs alongside the newer image-native programme. Each source identifier has:

- **Manuscript scans** from the canonical labelled Yale IIIF inventory, retaining partial and composite labels and alternative references
- **Interlinear translations** (Voynichese > Croatian > Expanded > English)
- **Ingredient analysis** with Latin pharmaceutical terms
- **SOP chain visualization** showing procedural relationships between folios
- An optional **five-layer Glagolitic transliteration**: EVA, Glagolitic, Latin, Croatian shorthand and expanded Croatian. The fifth layer is not an English translation.

The edition currently builds 244 recipe-source pages. Its separate Glagolitic input contains 225 IVTFF identifiers, including panel identifiers. Neither count is a count of independent physical manuscript surfaces.

## Reading the scores

**Parser score** is the current recipe decoder's mean of rounded line-average decomposition scores, displayed as a percentage. It is copied from the recipe's historical `Confidence` field. It differs from resolved-token coverage, which is based on a score threshold.

**Mapped-character fraction** belongs to the Glagolitic route. Each word's score is the fraction of EVA characters covered by its mapping; line scores average those word scores. Neither metric is translation accuracy.

## Quick Start

### View Locally

Simply open `index.html` in a web browser:

```bash
cd voynich-edition
open index.html  # macOS
# or
xdg-open index.html  # Linux
# or
start index.html  # Windows
```

### Regenerate the Site

If you modify the source data, regenerate the HTML:

```bash
# Generate JSON data from recipe files
python3 scripts/build_data.py

# Build static HTML pages
python3 scripts/build_site.py
```

## Directory Structure

```
voynich-edition/
├── index.html              # Landing page with section navigation
├── folios/                 # 244 recipe-source pages
│   ├── f1r.html
│   ├── f1v.html
│   └── ...
├── data/                   # JSON data files
│   ├── folio_metadata.json      # Parsed recipe data per folio
│   ├── section_data.json        # Manuscript section structure
│   ├── ingredient_index.json    # Searchable ingredient catalog
│   ├── sop_graph.json           # Cross-reference dependency graph
│   └── folio_page_mapping.json  # Historical IA page index; no longer used by the renderer
├── css/
│   └── edition.css         # Scholarly-themed stylesheet
├── scripts/
│   ├── build_data.py       # Data pipeline script
│   └── build_site.py       # Static site generator
└── docs/                   # Documentation (TBD)
```

## Data Sources

- **Recipe translations**: `../translations/recipes/` (244 source-identifier files)
- **Legacy Glagolitic transliteration**: `../06_Pipelines/glagolitic_ocr/transcriptions/json/` (225 IVTFF source identifiers)
- **Folio index**: `../FOLIO_INDEX.md`
- **Recipe index**: `../translations/RECIPE_INDEX.md`
- **Croatian readings**: `../translations/croatian_readings.json`
- **Manuscript images**: The shared [labelled Yale resolver](../zfd_decoder/src/folio_sources.py), backed by the official 210-surface inventory. Panel source IDs refer to parent-side scans; no panel crops or word coordinates are inferred. Unresolved scans remain explicit.

## Features

### Per-Folio Pages

Each folio page includes:

1. **Manuscript scan** - Labelled Yale reference with all partial/composite alternatives visible
2. **Interlinear decode** - 4-layer format:
   - EVA (Voynichese transcription)
   - CRO (Croatian reading)
   - EXP (Expanded form)
   - ENG (English translation)
3. **Ingredients table** - Identified ingredients with Latin terms
4. **Preparation methods** - Cooking/processing techniques
5. **Latin terms** - Pharmaceutical vocabulary (oral, dolor, etc.)
6. **SOP chain** - Related folios by shared ingredients
7. **Codicological notes** - Section, parser score, word count
8. **Glagolitic transliteration**, when the exact source identifier is available, with five labelled layers and mapped-character fractions

### Landing Page

- Section-based navigation (Herbal A/B, Pharmaceutical, Recipes, etc.)
- Full-text search across all folios
- Top ingredients summary
- Complete source table with parser scores

## Technology

- **Static HTML/CSS/JS** - No build tools or frameworks required
- **Yale IIIF** - Dynamic image serving from labelled source references
- **Python 3** - Data pipeline scripts (no dependencies)
- **GitHub Pages ready** - Deploy directly from repository

## License

- **Code, statistical data and methodology**: MIT License, as set out in the repository [LICENSE](../LICENSE).
- **Croatian transliterations and English translations**: Copyright (c) 2026 Christopher G. Zuger. All rights reserved, under the same [LICENSE](../LICENSE).
- **Manuscript Images**: Public domain (Yale Beinecke Library)

## Contributing

Contributions welcome. Areas of interest:

- Scholarly notes per folio (Stolfi, Currier, quire structure)
- Ljekarna Male Brace recipe mappings
- Improved interlinear translations
- UI/UX enhancements

See the main [ZFD repository](https://github.com/denoflore/ZFD) for the complete decipherment.

---

*"No one fabricates 179 pages of bone poultice instructions for a prank."*
