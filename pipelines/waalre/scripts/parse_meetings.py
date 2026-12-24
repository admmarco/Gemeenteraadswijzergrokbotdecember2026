# Leest vergaderpagina's uit raw/m en schrijft meetings.json.
# Ondersteunt twee bronnen:
# - www.waalre.nl (oorspronkelijke HTML met iBabs-downloadlinks)
# - waalre.bestuurlijkeinformatie.nl (iBabs-agendapagina, als waalre.nl HTTP 500 geeft)
import re, html, json, sys, os, glob

S = sys.argv[1]
MONTHS = {m: i + 1 for i, m in enumerate("januari februari maart april mei juni juli augustus september oktober november december".split())}
GUID = r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
IBABS = "https://api1.ibabs.eu/publicdownload.aspx?site=Waalre&id="


def clean(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", s))).strip()


def docs_waalre(chunk):
    out = []
    for m in re.finditer(r'<a href="(https://api1\.ibabs\.eu/publicdownload\.aspx\?site=Waalre&amp;id=(' + GUID + r'))" title="([^"]*)"[^>]*>.*?</a>\s*\(([^)]*)\)', chunk):
        out.append({"id": m.group(2), "url": html.unescape(m.group(1)), "name": html.unescape(m.group(3)), "size": m.group(4)})
    return out


def docs_ibabs(chunk):
    out = []
    for m in re.finditer(r'<a href="/Agenda/Document/[^"]*documentId=(' + GUID + r')[^"]*"[^>]*>(.*?)</a>', chunk, re.S):
        naam = clean(m.group(2))
        size = ""
        sm = re.search(r"(\d+(?:[.,]\d+)?\s*(?:KB|MB))$", naam)
        if sm:
            size = sm.group(1)
            naam = naam[: sm.start()].strip()
        out.append({"id": m.group(1), "url": IBABS + m.group(1), "name": naam, "size": size})
    return out


def parse_waalre(mid, t):
    h1 = clean(re.search(r"<h1>(.*?)</h1>", t, re.S).group(1))
    dm = re.search(r"(\d{1,2}) (\w+) (\d{4})$", h1)
    date = "%s-%02d-%02d" % (dm.group(3), MONTHS[dm.group(2)], int(dm.group(1)))
    info = {clean(a): clean(b) for a, b in re.findall(r"<tr><th>(.*?)</th><td>(.*?)</td></tr>", t, re.S)}
    body = t[t.find("<h1>"): t.find("<!--content_end-->") if "<!--content_end-->" in t else len(t)]
    ai = body.find("<h2>Agenda</h2>")
    mdocs = docs_waalre(body[:ai]) if ai > 0 else docs_waalre(body)
    items = []
    if ai > 0:
        parts = re.split(r"<h3>(.*?)</h3>", body[ai:])
        for i in range(1, len(parts), 2):
            title = clean(parts[i])
            num, _, tt = title.partition(" - ")
            items.append({"num": num.strip(), "title": tt.strip() or title, "docs": docs_waalre(parts[i + 1])})
    return {
        "id": mid,
        "name": re.sub(r"\s*\d{1,2} \w+ \d{4}$", "", h1),
        "date": date,
        "time": info.get("Tijd", ""),
        "place": info.get("Plaats", ""),
        "chair": info.get("Voorzitter", ""),
        "docs": mdocs,
        "items": items,
        "url": "https://www.waalre.nl/bestuur-en-organisatie/gemeenteraad/vergadering/" + mid,
        "bron": "waalre.nl",
    }


def parse_ibabs(mid, t):
    titel = clean(re.search(r"<title>(.*?)</title>", t, re.S).group(1)) if re.search(r"<title>", t) else ""
    h1 = clean(re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S).group(1)) if re.search(r"<h1", t) else titel
    dm = re.search(r"(\d{1,2}) (\w+) (\d{4})", titel) or re.search(r"(\d{1,2}) (\w+) (\d{4})", t)
    if not dm or dm.group(2) not in MONTHS:
        raise ValueError(f"geen datum in iBabs-pagina {mid}")
    date = "%s-%02d-%02d" % (dm.group(3), MONTHS[dm.group(2)], int(dm.group(1)))
    tijd = ""
    tm = re.search(r"(\d{1,2}:\d{2})\s*-\s*(\d{1,2}:\d{2})", titel) or re.search(r"(\d{1,2}:\d{2})", titel)
    if tm:
        tijd = tm.group(1) + " uur"
    items = []
    parts = re.split(r'<div class="panel-id">([\d.]+)</div>.*?<span class="panel-title-label"\s*>(.*?)</span>', t, flags=re.S)
    # split geeft: voor, num, titel, body, num, titel, body...
    if len(parts) > 3:
        for i in range(1, len(parts) - 1, 3):
            items.append({"num": parts[i].strip(), "title": clean(parts[i + 1]), "docs": docs_ibabs(parts[i + 2])})
    alle = docs_ibabs(t)
    item_ids = {d["id"] for item in items for d in item["docs"]}
    mdocs = [d for d in alle if d["id"] not in item_ids]
    return {
        "id": mid,
        "name": h1 or "Vergadering",
        "date": date,
        "time": tijd,
        "place": "",
        "chair": "",
        "docs": mdocs,
        "items": items,
        "url": "https://waalre.bestuurlijkeinformatie.nl/Agenda/Index/" + mid,
        "bron": "waalre.bestuurlijkeinformatie.nl",
    }


res = []
for f in glob.glob(S + "/raw/m/*.html"):
    t = open(f, encoding="utf8").read()
    mid = os.path.basename(f)[:-5]
    try:
        if "data-document-id=" in t or "/Agenda/Index/" in t:
            res.append(parse_ibabs(mid, t))
        else:
            res.append(parse_waalre(mid, t))
    except Exception as e:
        print("OVERSLAAN", mid, e)

res.sort(key=lambda r: r["date"])
json.dump([r for r in res if r["date"] < "2026-01-01"], open(S + "/meetings_oud.json", "w"), ensure_ascii=False, indent=1)
res = [r for r in res if r["date"] >= "2026-01-01"]
json.dump(res, open(S + "/meetings.json", "w"), ensure_ascii=False, indent=1)
for r in res:
    print(r["date"], r["name"][:40], "docs", len(r["docs"]), "items", len(r["items"]), "itemdocs", sum(len(i["docs"]) for i in r["items"]), r.get("bron", ""))
