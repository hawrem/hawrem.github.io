#!/usr/bin/env python3
"""Merge the two chronology tabs into data.json with a direction field."""
import json, pathlib

INTO = str(pathlib.Path(__file__).parent / "sheet_into.json")
OUT = str(pathlib.Path(__file__).parent / "sheet_out.json")
HERE = pathlib.Path(__file__).parent

def rows(path):
    v = json.load(open(path))["values"]
    h = v[0]
    return [dict(zip(h, r + [""] * (len(h) - len(r)))) for r in v[1:]]

data = []

for r in rows(INTO):
    if not r["Date"] and not r["Title (Kurdish / translit.)"]:
        continue
    data.append({
        "dir": "into", "n": r["No."], "date": r["Date"], "year": r["Year (sort)"],
        "conf": r["Date confidence"], "basis": r["Date basis"],
        "subvar": r["Sub-variety / detail"], "routewhy": r["Basis for the route judgement"],
        "ku": r["Title (Kurdish / translit.)"],
        "en": r["Title (English)"], "src": r["Source text"], "srclang": r["Source language"],
        "otherlang": r["Source language"], "relay": r["Relay / intermediary"],
        "route": r["Translation route"], "translator": r["Translator"],
        "dialect": r["Dialect (main)"], "script": r["Script"],
        "form": r["Form, place, press / holding"], "type": r["Type"],
        "ev": r["Evidence"], "bestsrc": r["Best source"], "notes": r["Notes & disputes"],
    })

for r in rows(OUT):
    if (r.get("Counted?") or "").strip().upper() == "EXCLUDED":
        continue
    if not r["Date"] and not r["Kurdish source -> published title"]:
        continue
    pair = r["Kurdish source -> published title"]
    ku, _, published = pair.partition("->")
    route = (r["Route"] or "").strip()
    route = route[:1].upper() + route[1:] if route else ""
    data.append({
        "dir": "out", "n": "O" + r["No."], "date": r["Date"], "year": r["Year (sort)"],
        "conf": r["Date basis"], "basis": r["Date basis"],
        "subvar": r["Sub-variety / detail"], "routewhy": "",
        "ku": ku.strip(), "en": published.strip() or ku.strip(),
        "src": r["Source text / author"], "srclang": r["Target language"],
        "otherlang": r["Target language"], "relay": "",
        "route": route, "translator": r["Translator / editor"],
        "dialect": r["Dialect (main)"], "script": "",
        "form": r["Form and venue"], "type": r["Type"],
        "ev": r["Evidence"], "bestsrc": r["Best source"], "notes": r["Notes & disputes"],
    })

res_path = HERE / "research.json"
if res_path.exists():
    extra = json.loads(res_path.read_text())
    data.extend(extra)
    print("research rows merged:", len(extra))

ov_path = HERE / "overrides.json"
if ov_path.exists():
    ov = json.loads(ov_path.read_text())
    applied = 0
    for e in data:
        patch = ov.get(e["n"])
        if patch:
            add = patch.get("notes_append")
            e.update({k: v for k, v in patch.items() if not k.startswith("_") and k != "notes_append"})
            if add:
                e["notes"] = (e.get("notes", "").rstrip() + " " + add).strip()
            applied += 1
    print("overrides applied to", applied, "entries")

# working-note wording from the sheet, reworded for a public page
PUBLIC = [
    ("at the user's instruction", "by the compiler's decision"),
    ("the user's own", "the compiler's own"),
    ("the user's", "the compiler's"),
    ("the user", "the compiler"),
    ("Carried from baseline", "Carried over from an earlier version of this list"),
    ("Baseline called", "An earlier version of this list called"),
    ("baseline (prior round)", "earlier version of this list"),
    ("The baseline date", "The earlier date"),
]
for e in data:
    for k, v in list(e.items()):
        if isinstance(v, str):
            for a, b in PUBLIC:
                v = v.replace(a, b)
            e[k] = v

data.sort(key=lambda e: (int(e["year"]), e["dir"] == "out", e["n"]))
(HERE / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))
print(len(data), "entries;",
      sum(e["dir"] == "into" for e in data), "into Kurdish;",
      sum(e["dir"] == "out" for e in data), "out of Kurdish")
