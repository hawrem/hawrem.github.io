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
  - `zheen_rows.py`, `verify2.py` — titles added and records corrected from the Zheen Foundation index and Edmonds 1945
  - `nariman2_rows.py` — about 270 rows from the remaining sections of Nariman's bibliography
    (1787–1986), located by machine reading of the scan and then read from the page images
  - `nariman_textbooks.txt` — the 199 school textbooks that carry a translator credit in Nariman's
    textbook section (nos 2448–2677), read page by page; 186 are entered, as one grouped stop
  - `bwar_rows.py`, `bwar_parsed.json` — 206 rows from Bwar Nureddin's bibliography of
    Kurdish books, vol. 1 (history and geography, 1925–2010); `bwar_decode.py` is the
    glyph map used to read that PDF's legacy-font text layer
  - `overrides.json` — corrections applied on top of the sheet (e.g. the
    Gelawêj entry, rebuilt from the Gelawêj Corpus, DOI 10.5281/zenodo.25643282)
  - `make_data.py` — merges the above into `data.json`
  - `build.py` — writes `index.html`

To rebuild: in `source/`, run `python3 research_rows.py`, `python3 make_data.py`,
`python3 build.py`, then copy `index.html` and `data.json` up one level.

Coverage: books of every subject to 1986 come from Nariman's bibliography (entries whose
translator mark the machine reading missed are not in; state political booklets are entered as groups;
school textbooks are listed one by one behind a single stop). History and geography books are listed in full to 2010,
from Bwar Nureddin's bibliography. For other subjects after 1986 the bulk of the Sulaimani
and Erbil output is not yet in.
