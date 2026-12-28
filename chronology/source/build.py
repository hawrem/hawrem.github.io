#!/usr/bin/env python3
"""Build index.html for the Kurdish translation chronology timeline."""
import json, html, pathlib, re

HERE = pathlib.Path(__file__).parent
data = json.loads((HERE / "data.json").read_text())
by_n = {e["n"]: e for e in data}

def esc(s):
    return html.escape(s or "", quote=True)

def clean(v):
    v = (v or "").strip()
    low = v.lower()
    if v in ("-", "\u2014") or low in ("unknown", "not named", "unknown / not stated", "n/a", "various"):
        return ""
    if low.startswith(("not stated", "not identified", "not named")):
        return ""
    return v

def conf_class(c):
    c = (c or "").lower()
    if c.startswith("firm"):
        return "firm"
    if "weak" in c or "inferred" in c or "approx" in c:
        return "weak"
    if "disput" in c:
        return "disputed"
    return "other"

def route_class(r):
    r = (r or "").lower()
    if r.startswith("direct"):
        return "direct"
    if r.startswith("indirect"):
        return "indirect"
    if r.startswith("not interlingual"):
        return "noninter"
    return "unknown"

DIALECT_FIX = {"Kurmanji": "Kurmanji (Northern)", "Sorani": "Sorani (Central)",
               "Gorani": "Gorani-Hawrami", "Hawrami": "Gorani-Hawrami"}

def dialect_of(e):
    d = (e.get("dialect") or "").strip()
    return DIALECT_FIX.get(d, d)

MS = re.compile(r"(^|\b)(MS\b|MSS\b|manuscript|autograph)", re.I)
PERIOD = re.compile(r"\b(periodical|magazine|newspaper|rojname|gazete)\b", re.I)
JOURNAL = re.compile(r"\b(JAOS|BSOS|BSOAS|Journal of|Bulletin of|Zeitschrift|Revue|"
                     r"Archiv f|Annals of|Oriens|Iranica|Studia)\b", re.I)
XREF = re.compile(r"^as entry (\d+)", re.I)

def resolve(e, seen=()):
    """Follow 'As entry N' back to the row that names the venue."""
    f = (e.get("form") or "").strip()
    m = XREF.match(f)
    if not m:
        return e
    target = ("O" + m.group(1)) if e["dir"] == "out" else m.group(1)
    if target in seen or target not in by_n:
        return e
    return resolve(by_n[target], seen + (target,))

def pubtype(e):
    if e.get("pub"):
        return e["pub"]
    r = resolve(e)
    f = (r.get("form") or "").strip()
    if not f or f.lower().startswith("unknown"):
        return "Unknown"
    if MS.search(f.split(";")[0]):
        return "Manuscript"
    if PERIOD.search(f) or JOURNAL.search(f):
        return "Journal or magazine"
    if re.match(r"^in\b", f, re.I):
        return "In a collection"
    if re.match(r"^(print|book)", f, re.I):
        return "Book"
    return "Unknown"

# --- venue of a periodical entry, so pieces in one run collapse to a single stop ---
VENUE_FIX = {
    "bsos": "Bulletin of the School of Oriental Studies",
    "bsoas": "Bulletin of the School of Oriental and African Studies",
    "jaos": "Journal of the American Oriental Society",
    "jras": "Journal of the Royal Asiatic Society",
}
CUT = re.compile(r"\s+(nos?\.?\b|issues?\b|vol\.?\b|pp\.?\b|part\b|\d{4}\b|\d+\s*\()", re.I)

def venue_of(e):
    f = (resolve(e).get("form") or "").strip()
    f = re.sub(r"^(periodical|print)\s*[:,]\s*", "", f, flags=re.I)
    f = re.sub(r"^in\s+", "", f, flags=re.I)
    f = f.split(";")[0]
    f = CUT.split(f)[0]
    f = re.sub(r"\s*\([^)]*\)", "", f)          # drop "(Istanbul)"
    f = f.split(",")[0].strip(" .,:-")
    key = f.lower()
    return VENUE_FIX.get(key, f), (VENUE_FIX.get(key, f) or "").lower()

# group periodical entries that share a venue
venue_members = {}
for e in data:
    if e.get("group"):                      # an explicit group (e.g. the school textbooks) is one stop on the line
        venue_members.setdefault("grp:" + e["group"].lower(), {"name": e["group"], "items": [], "unit": "titles"})["items"].append(e)
    elif pubtype(e) == "Journal or magazine":
        name, key = venue_of(e)
        if key:
            venue_members.setdefault(key, {"name": name, "items": []})["items"].append(e)

groups = {k: v for k, v in venue_members.items() if len(v["items"]) > 1}
grouped_ns = {e["n"] for g in groups.values() for e in g["items"]}

# --- build the timeline rows: singles, plus one row per multi-piece venue ---
rows = []
for e in data:
    if e["n"] in grouped_ns:
        continue
    rows.append({"kind": "single", "year": int(e["year"]), "items": [e]})
for key, g in groups.items():
    items = sorted(g["items"], key=lambda x: int(x["year"]))
    rows.append({"kind": "venue", "year": int(items[0]["year"]), "name": g["name"], "items": items, "unit": g.get("unit", "pieces")})
rows.sort(key=lambda r: (r["year"], r["kind"] == "venue", r["items"][0]["n"]))

def line_for(e):
    title = clean(e["en"]) or clean(e["ku"]).strip("[]") or clean(e["src"]) or "Untitled"
    tail = clean(e["translator"])
    if len(tail) > 45:
        tail = tail.split(";")[0].split(", with ")[0].split(" with ")[0].strip()
    if len(tail) > 58:
        tail = tail[:55].rstrip(" ,;(") + "\u2026"
    tail = clean(tail)
    if len(title) > 88:
        cut = title[:85]
        if "(" in cut:
            cut = cut[:cut.rindex("(")]
        title = cut.rstrip(" ,;(") + "\u2026"
    return title, tail

cards, years_seen = [], []
side = 0
last_year = None
for r in rows:
    if r["year"] != last_year:
        ylabel = "Undated" if r["year"] == 9999 else str(r["year"])
        cards.append(f'<div class="year-marker" data-y="{r["year"]}"><span>{ylabel}</span></div>')
        years_seen.append(r["year"])
        last_year = r["year"]
    side ^= 1
    cls = "left" if side else "right"
    e0 = r["items"][0]
    if r["kind"] == "venue":
        ys = [int(x["year"]) for x in r["items"]]
        ys = [y for y in ys if y != 9999] or ys
        span = f'{min(ys)}&#8211;{max(ys)}' if min(ys) != max(ys) else str(min(ys))
        label = (f'<strong>{esc(r["name"])}</strong> &#8212; {len(r["items"])} {r["unit"]}, {span}')
        dial = sorted({dialect_of(x) for x in r["items"] if dialect_of(x)})
        dirs = sorted({x["dir"] for x in r["items"]})
        confs = sorted({conf_class(x["conf"]) for x in r["items"]})
        routes = sorted({route_class(x["route"]) for x in r["items"]})
        blob = " ".join(
            " ".join(filter(None, [x["en"], x["ku"], x["translator"], x["srclang"], x["type"],
                                   dialect_of(x), x["date"], x["form"]])) for x in r["items"])
        blob = r["name"] + " " + blob
    else:
        t, tail = line_for(e0)
        label = f'<strong>{esc(t)}</strong>' + (f' &#8212; {esc(tail)}' if tail else "")
        dial = [dialect_of(e0)] if dialect_of(e0) else []
        dirs = [e0["dir"]]
        confs = [conf_class(e0["conf"])]
        routes = [route_class(e0["route"])]
        blob = " ".join(filter(None, [e0["ku"], e0["en"], e0["translator"], e0["srclang"],
                                      e0["src"], e0["type"], dialect_of(e0), e0["date"], e0["form"]]))
    ids = ",".join(x["n"] for x in r["items"])
    cards.append(f'''<article class="card {cls}" data-ids="{esc(ids)}"
 data-dialect="{esc("|".join(dial))}" data-dir="{esc("|".join(dirs))}"
 data-pub="{esc(pubtype(e0))}" data-route="{esc("|".join(routes))}"
 data-conf="{esc("|".join(confs))}" data-year="{r["year"]}" data-search="{esc(blob).lower()}">
  <button class="line" type="button">{label}</button>
</article>''')

dialects = sorted({dialect_of(e) for e in data if dialect_of(e)})
DEFAULT_DIALECT = "Sorani (Central)"
dialect_opts = "".join(
    f'<option value="{esc(d)}"{" selected" if d == DEFAULT_DIALECT else ""}>{esc(d)}</option>'
    for d in dialects)

# full records for the detail panel
FIELDS = [
    ("date", "Date"), ("basis", "Date basis"), ("conf", "Date confidence"),
    ("ku", "Title (Kurdish / translit.)"), ("en", "Title (English / published)"),
    ("src", "Source text / author"), ("srclang", "Source or target language"),
    ("relay", "Relay / intermediary"), ("route", "Translation route"),
    ("routewhy", "Basis for the route judgement"), ("translator", "Translator / editor"),
    ("dialect", "Dialect"), ("subvar", "Sub-variety / detail"), ("script", "Script"),
    ("form", "Form, place, press / venue"), ("type", "Type"), ("ev", "Evidence"),
    ("bestsrc", "Best source"), ("notes", "Notes & disputes"),
]
records = {}
for e in data:
    rec = {"dir": "Into Kurdish" if e["dir"] == "into" else "Out of Kurdish",
           "pub": pubtype(e), "fields": []}
    if e.get("group"):
        rec["group"] = 1
    if e.get("link"):
        rec["link"] = e["link"]
        rec["linktext"] = e.get("linktext") or e["link"]
    for k, lab in FIELDS:
        v = (e.get(k) or "").strip()
        if k == "conf" and v.lower() == (e.get("basis") or "").strip().lower():
            continue  # the out-of-Kurdish tab has one date column, not two
        if v and v != "-":
            rec["fields"].append([lab, v])
    records[e["n"]] = rec

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>A Chronology of Kurdish Translation, 1430&#8211;2026</title>
<meta name="description" content="A dated chronology of translations into and out of Kurdish, 1430-2026, with sources, translation routes and evidence grades.">
<meta name="theme-color" content="#faf7f2">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Chronology">
<link rel="apple-touch-icon" href="icon.png">
<link rel="icon" type="image/png" sizes="512x512" href="icon-512.png">
<link rel="manifest" href="manifest.webmanifest">
<style>
:root{
  --bg:#faf7f2; --ink:#1c1a17; --muted:#6b645c; --rule:#ddd5c9;
  --card:#fffdfa; --accent:#8c2f1e; --accent2:#2f5d50;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
  font:16px/1.55 "Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;}
header{max-width:900px;margin:0 auto;padding:48px 20px 4px;text-align:center}
h1{font-size:clamp(1rem,3.9vw,2.3rem);line-height:1.2;margin:0 0 .45em;white-space:nowrap}
.sub{color:var(--muted);max-width:min(78ch,94vw);margin:0 auto 1em;text-wrap:balance}
.counts{font-size:.85rem;color:var(--muted);letter-spacing:.02em}
.controls{position:sticky;top:0;z-index:5;background:rgba(250,247,242,.94);
  backdrop-filter:blur(6px);border-bottom:1px solid var(--rule);padding:10px 20px;margin-top:20px}
.controls .wrap{max-width:1120px;margin:0 auto;display:flex;gap:5px;flex-wrap:wrap;
  align-items:center;justify-content:center;font-family:system-ui,-apple-system,sans-serif;font-size:.82rem}
select,input[type=search]{font:inherit;padding:5px 7px;border:1px solid var(--rule);
  border-radius:6px;background:#fff;color:var(--ink);max-width:170px}
input[type=search]{min-width:min(150px,50vw)}
#shown{color:var(--muted);white-space:nowrap}
button.reset{font:inherit;padding:6px 10px;border:1px solid var(--rule);border-radius:6px;
  background:#fff;cursor:pointer;color:var(--muted)}
main{max-width:1060px;margin:0 auto;padding:24px 20px 90px;position:relative}
.timeline{position:relative}
.timeline::before{content:"";position:absolute;top:0;bottom:0;left:50%;width:2px;
  margin-left:-1px;background:linear-gradient(180deg,transparent,var(--rule) 3%,var(--rule) 97%,transparent)}
.year-marker{position:relative;text-align:center;margin:18px 0 6px;z-index:2}
.year-marker span{display:inline-block;background:var(--ink);color:#faf7f2;
  font-family:system-ui,-apple-system,sans-serif;font-size:.8rem;letter-spacing:.08em;
  padding:4px 12px;border-radius:999px}
.card{position:relative;width:50%;padding:0 34px 0 0;margin:0 0 3px}
.card.right{margin-left:50%;padding:0 0 0 34px}
.card::before{content:"";position:absolute;top:11px;height:1px;width:24px;background:var(--rule)}
.card.left::before{right:8px}
.card.right::before{left:8px}
.card::after{content:"";position:absolute;top:8px;width:7px;height:7px;border-radius:50%;
  background:var(--accent)}
.card.left::after{right:-3px}
.card.right::after{left:-3px}
.line{display:block;width:100%;margin:0;padding:1px 0;border:0;background:none;color:inherit;
  font:inherit;font-size:.93rem;line-height:1.4;text-align:left;cursor:pointer;border-radius:4px}
.card.left .line{text-align:right}
.line:hover,.line:focus-visible{background:rgba(140,47,30,.07);outline:none}
.line strong{font-weight:600}
.hidden{display:none !important}
.empty{text-align:center;color:var(--muted);padding:40px 0}
footer{max-width:900px;margin:0 auto;padding:0 20px 80px;color:var(--muted);font-size:.85rem}
/* detail panel */
.scrim{position:fixed;inset:0;background:rgba(28,26,23,.45);display:flex;
  align-items:flex-start;justify-content:center;padding:4vh 16px;z-index:20;overflow:auto}
.panel{background:var(--card);border:1px solid var(--rule);border-radius:12px;
  max-width:720px;width:100%;padding:20px 22px 24px;box-shadow:0 20px 50px rgba(0,0,0,.18)}
.panel h2{margin:0 0 2px;font-size:1.2rem;line-height:1.25}
.panel .kicker{font-family:system-ui,-apple-system,sans-serif;font-size:.72rem;
  letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:0 0 14px}
.panel .rec+.rec{border-top:1px solid var(--rule);margin-top:18px;padding-top:14px}
.panel dl{margin:0;display:grid;grid-template-columns:minmax(120px,30%) 1fr;gap:4px 14px;font-size:.9rem}
.panel dt{font-family:system-ui,-apple-system,sans-serif;font-size:.7rem;text-transform:uppercase;
  letter-spacing:.05em;color:var(--muted);padding-top:3px}
.panel dd{margin:0}
.panel a{color:var(--accent)}
.panel .close{float:right;border:0;background:none;font-size:1.4rem;line-height:1;cursor:pointer;
  color:var(--muted);padding:0 2px;margin:-4px -4px 0 8px}
@media (max-width:760px){
  .timeline::before{left:11px}
  .card,.card.right{width:100%;margin-left:0;padding:0 0 0 30px}
  .card.left .line{text-align:left}
  .card::before{left:5px;width:16px}
  .card.left::before{right:auto}
  .card::after,.card.left::after,.card.right::after{left:8px;right:auto}
  .year-marker{text-align:left}
  .panel dl{grid-template-columns:1fr;gap:1px}
  .panel dd{margin-bottom:8px}
}
@media (prefers-color-scheme:dark){
  :root{--bg:#15130f;--ink:#efe9e0;--muted:#a79e93;--rule:#36312a;--card:#1d1a16;
    --accent:#e0836f;--accent2:#8fc0ae}
  .controls{background:rgba(21,19,15,.94)}
  select,input[type=search],button.reset{background:#221e19;color:var(--ink)}
  .year-marker span{background:#efe9e0;color:#15130f}
  .line:hover,.line:focus-visible{background:rgba(224,131,111,.12)}
}
</style>
</head>
<body>
<header>
  <h1>A Chronology of Kurdish Translation, 1430&#8211;2026</h1>
  <p class="sub">Translations into and out of Kurdish: Central Kurdish (Sorani) to the present, the other varieties to 1990. Click any entry for the full record.</p>
  <p class="counts">__COUNT__ entries &#183; __INTO__ into Kurdish, __OUT__ out of Kurdish &#183; __YEARS__ dated years, __UNDATED__ undated &#183; compiled by Harem Abdalla Majeed</p>
</header>
<div class="controls"><div class="wrap">
  <input type="search" id="q" placeholder="Search&#8230;" aria-label="Search entries">
  <select id="dir" aria-label="Filter by direction of translation">
    <option value="">Direction</option>
    <option value="into">Into Kurdish</option>
    <option value="out">Out of Kurdish</option>
  </select>
  <select id="pub" aria-label="Filter by publication type">
    <option value="">Publication type</option>
    <option value="Book">Book</option>
    <option value="Journal or magazine">Journal or magazine</option>
    <option value="In a collection">In a collection</option>
    <option value="Manuscript">Manuscript</option>
    <option value="Online">Online</option>
    <option value="Unknown">Unknown</option>
  </select>
  <select id="dialect" aria-label="Filter by dialect"><option value="">Dialect</option>__DIALECTS__</select>
  <select id="route" aria-label="Filter by translation route">
    <option value="">Route</option>
    <option value="direct">Direct</option>
    <option value="indirect">Indirect</option>
    <option value="noninter">Not interlingual</option>
    <option value="unknown">Unknown</option>
  </select>
  <select id="conf" aria-label="Filter by date confidence">
    <option value="">Date confidence</option>
    <option value="firm">Firm</option>
    <option value="weak">Weak</option>
    <option value="disputed">Disputed</option>
  </select>
  <button class="reset" id="reset" type="button">Reset</button>
  <span id="shown" aria-live="polite"></span>
</div></div>
<main>
  <div class="timeline" id="timeline">
__CARDS__
  </div>
  <p class="empty hidden" id="empty">No entries match these filters.</p>
</main>
<footer>
  <p>Entries after 1990 cover Central Kurdish only. History and geography books are listed in full to 2010, from Bwar Nureddin&#8217;s bibliography, and books of every subject to 1986 from Nariman&#8217;s; for other subjects after 1986 the post-1991 publishing boom in Sulaimani and Erbil is far from fully listed. Entries with no attested date are gathered under &#8220;Undated&#8221; at the foot of the line rather than given a guessed year. Dates given as ranges are placed at the earliest year. Where several pieces appeared in the same magazine, newspaper or journal, the run is shown as one stop on the line; open it to see each piece. The school textbooks translated for Kurdish schools are shown the same way.</p>
</footer>
<script id="records" type="application/json">__RECORDS__</script>
<script>
(function(){
  var RECORDS=JSON.parse(document.getElementById('records').textContent);
  var DEFAULT_DIALECT='__DEFDIAL__';
  var q=document.getElementById('q'), dialect=document.getElementById('dialect'),
      route=document.getElementById('route'), conf=document.getElementById('conf'),
      dir=document.getElementById('dir'), pub=document.getElementById('pub'),
      reset=document.getElementById('reset'), shown=document.getElementById('shown'),
      empty=document.getElementById('empty'),
      cards=[].slice.call(document.querySelectorAll('.card')),
      markers=[].slice.call(document.querySelectorAll('.year-marker'));
  function has(set, v){ return !v || set.split('|').indexOf(v)>-1; }
  function apply(){
    var term=q.value.trim().toLowerCase(), n=0, liveYears={};
    cards.forEach(function(el){
      var ok = (!term || el.dataset.search.indexOf(term)>-1)
            && has(el.dataset.dialect, dialect.value)
            && has(el.dataset.route, route.value)
            && has(el.dataset.conf, conf.value)
            && has(el.dataset.dir, dir.value)
            && (!pub.value || el.dataset.pub===pub.value);
      el.classList.toggle('hidden', !ok);
      if(ok){ n++; liveYears[el.dataset.year]=true; }
    });
    var i=0;
    cards.forEach(function(el){
      if(el.classList.contains('hidden')) return;
      el.classList.toggle('left', i%2===0);
      el.classList.toggle('right', i%2===1);
      i++;
    });
    markers.forEach(function(m){ m.classList.toggle('hidden', !liveYears[m.dataset.y]); });
    shown.textContent = n + (n===1?' entry':' entries');
    empty.classList.toggle('hidden', n>0);
  }
  [q,dialect,route,conf,dir,pub].forEach(function(el){ el.addEventListener('input', apply); });
  reset.addEventListener('click', function(){
    q.value=''; dialect.value=DEFAULT_DIALECT; route.value=''; conf.value='';
    dir.value=''; pub.value=''; apply(); });
  apply();

  var scrim=null, lastFocus=null;
  function esc(s){ return String(s).replace(/[&<>"]/g, function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function close(){ if(scrim){ scrim.remove(); scrim=null; if(lastFocus) lastFocus.focus(); } }
  function open(ids, heading){
    close(); lastFocus=document.activeElement;
    var recs=ids.map(function(id){ return RECORDS[id]; }).filter(Boolean);
    var html='<div class="panel" role="dialog" aria-modal="true" aria-label="Entry details">'
      + '<button class="close" type="button" aria-label="Close">&times;</button>'
      + '<h2>'+esc(heading)+'</h2>'
      + '<p class="kicker">'+esc(recs.length>1 ? recs.length+(recs[0].group ? ' titles' : ' pieces') : (recs[0]?recs[0].dir:''))
      + (recs.length>1 ? '' : (recs[0]? ' &middot; '+esc(recs[0].pub):'')) +'</p>';
    recs.forEach(function(r){
      html += '<div class="rec"><dl>';
      if(recs.length>1){ html += '<dt>Direction</dt><dd>'+esc(r.dir)+'</dd>'; }
      r.fields.forEach(function(f){ html += '<dt>'+esc(f[0])+'</dt><dd>'+esc(f[1])+'</dd>'; });
      if(r.link){ html += '<dt>Dataset</dt><dd><a href="'+esc(r.link)+'" target="_blank" rel="noopener">'
        +esc(r.linktext)+'</a></dd>'; }
      html += '</dl></div>';
    });
    html += '</div>';
    scrim=document.createElement('div'); scrim.className='scrim'; scrim.innerHTML=html;
    scrim.addEventListener('click', function(ev){
      if(ev.target===scrim || ev.target.classList.contains('close')) close(); });
    document.body.appendChild(scrim);
    scrim.querySelector('.close').focus();
  }
  document.addEventListener('keydown', function(ev){ if(ev.key==='Escape') close(); });
  cards.forEach(function(el){
    el.querySelector('.line').addEventListener('click', function(){
      var heading = el.querySelector('.line strong');
      open(el.dataset.ids.split(','), heading ? heading.textContent : 'Entry');
    });
  });
})();
</script>
</body>
</html>
"""

out = (TEMPLATE
       .replace("__CARDS__", "\n".join(cards))
       .replace("__DIALECTS__", dialect_opts)
       .replace("__COUNT__", str(len(data)))
       .replace("__YEARS__", str(len({y for y in years_seen if y != 9999})))
       .replace("__UNDATED__", str(sum(e["year"] == "9999" for e in data)))
       .replace("__INTO__", str(sum(e["dir"] == "into" for e in data)))
       .replace("__OUT__", str(sum(e["dir"] == "out" for e in data)))
       .replace("__DEFDIAL__", DEFAULT_DIALECT)
       .replace("__RECORDS__", json.dumps(records, ensure_ascii=False).replace("</", "<\\/")))
(HERE / "index.html").write_text(out)
print("wrote index.html;", len(data), "entries ->", len(rows), "stops;",
      len(groups), "periodical runs grouped:",
      ", ".join(f'{g["name"]} ({len(g["items"])})' for g in groups.values()))
