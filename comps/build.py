import json
d=json.dumps(json.load(open("sources.json")),ensure_ascii=False).replace("</","<\\/")
open("index.html","w",encoding="utf-8").write(open("template.html",encoding="utf-8").read().replace("__DATA__",d))
