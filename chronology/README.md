# A Chronology of Kurdish Translation, 1430–2026

Live page: https://hawrem.github.io/chronology/

A vertical timeline of translations into and out of Kurdish. Central Kurdish
(Sorani) is followed to the present; the other varieties to 1990. Compiled by
Harem Abdalla Majeed.

- `index.html` — the whole site in one file (data embedded).
- `data.json` — the same entries as data.
- `source/` — what the page is built from:
  - `sheet_into.json`, `sheet_out.json` — exports of the two chronology tabs
  - `research_rows.py` → `research.json` — rows added from the December 2026
    research pass on Central Kurdish
  - `bwar_rows.py`, `bwar_parsed.json` — 202 rows from Bwar Nureddin's bibliography of
    Kurdish books, vol. 1 (history and geography, 1925–2010); `bwar_decode.py` is the
    glyph map used to read that PDF's legacy-font text layer
  - `overrides.json` — corrections applied on top of the sheet (e.g. the
    Gelawêj entry, rebuilt from the Gelawêj Corpus, DOI 10.5281/zenodo.25643282)
  - `make_data.py` — merges the above into `data.json`
  - `build.py` — writes `index.html`

To rebuild: in `source/`, run `python3 research_rows.py`, `python3 make_data.py`,
`python3 build.py`, then copy `index.html` and `data.json` up one level.

Post-1990 coverage is uneven: history and geography books are listed in full to
2010 (from Bwar Nureddin's bibliography); for other subjects the bulk of the
post-1991 Sulaimani and Erbil output is not yet in.
