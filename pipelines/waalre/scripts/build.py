import json, re, os, sys
S = sys.argv[1]
sys.path.insert(0, S + "/scripts")
from besluiten import B, AANWEZIG
from labels import L, BEDRAG, KORT
TARGETS = json.load(open(S + "/scripts/sdg_targets.json", encoding="utf8"))
M = json.load(open(S + "/meetings.json"))
alldocs = {}
for r in M:
    for d in r["docs"] + [d for i in r["items"] for d in i["docs"]]:
        alldocs.setdefault(d["id"], dict(d, date=r["date"], meeting=r["name"], mid=r["id"]))

def find_doc(pat, date):
    cands = [d for d in alldocs.values() if re.search(pat, d["name"])]
    if not cands: return None
    cands.sort(key=lambda d: (d["date"] != date, abs(int(d["date"].replace("-", "")) - int(date.replace("-", "")))))
    return {"name": cands[0]["name"], "url": cands[0]["url"]}

errors = []; out = []; used = set()
def labels(i):
    if i not in L: errors.append((i, "geen labels")); return []
    res = []
    for k, w in L[i]:
        if isinstance(k, int): res.append({"doel": k, "target": None, "waarom": w}); continue
        if k not in TARGETS: errors.append((i, "onbekend subdoel", k))
        if k not in KORT: errors.append((i, "geen korte naam", k))
        used.add(k); res.append({"doel": int(k.split(".")[0]), "target": k, "waarom": w})
    return res
for x in B:
    pres = AANWEZIG.get(x["date"], {})
    stem = {}
    sw = x["stemwijze"]
    if sw in ("unaniem", "algemene_stemmen"):
        stem = {f: "voor" for f in pres}
    elif sw == "hoofdelijk":
        if x["fr_voor"] and not x["fr_tegen"]:
            stem = {f: ("voor" if f in x["fr_voor"] else "tegen") for f in pres}
        else:
            stem = {f: ("tegen" if f in x["fr_tegen"] else "voor") for f in pres}
        n = {"voor": 0, "tegen": 0}
        for f, v in stem.items(): n[v] += pres[f]
        for naam, fr, v in x["afwijkers"]:
            other = "tegen" if v == "voor" else "voor"
            if stem.get(fr) == other:
                n[other] -= 1; n[v] += 1
            stem[fr] = "verdeeld"
        if (n["voor"], n["tegen"]) != (x["voor"], x["tegen"]):
            errors.append((x["id"], n, x["voor"], x["tegen"]))
    for f in x["fr_voor"] + x["fr_tegen"] + x["indieners"]:
        if pres and f not in pres: errors.append((x["id"], "onbekende fractie", f))
    doc = find_doc(x["doc"], x["date"]) if x["doc"] else None
    if x["doc"] and not doc: errors.append((x["id"], "geen document", x["doc"]))
    mt = next((r for r in M if r["date"] == x["date"] and "Raadsverg" in r["name"]), None)
    out.append({k: x[k] for k in ["id", "date", "punt", "type", "titel", "indieners", "uitkomst", "stemwijze", "voor", "tegen", "hoort_bij", "samenvatting"]} | {
        "stem": stem, "afwijkers": [{"naam": a, "fractie": f, "stem": v} for a, f, v in x["afwijkers"]],
        "verklaringen": [{"fractie": f, "wie": w, "tekst": t} for f, w, t in x["verklaringen"]],
        "sdgs": labels(x["id"]), "bedragen": [{"bedrag": a, "wat": w} for a, w in BEDRAG.get(x["id"], [])], "doc": doc,
        "vergadering": mt["url"] if mt else None})
print("besluiten:", len(out)); print("fouten:", *errors, sep="\n  ")

# agenda
agenda = []
for r in M:
    agenda.append({"id": r["id"], "date": r["date"], "time": r["time"], "name": r["name"], "place": r["place"], "url": r["url"],
                   "items": [{"num": i["num"], "title": i["title"], "ndocs": len(i["docs"])} for i in r["items"] if not re.match(r"^\d+(\.\d+)?$", i["title"])],
                   "ndocs": len(r["docs"]) + sum(len(i["docs"]) for i in r["items"])})

# documenten voor zoeken
def doctype(n):
    l = n.lower()
    for k, v in [("besluitenlijst", "Besluitenlijst"), ("amendement", "Amendement"), ("motie", "Motie"), ("raadsvoorstel", "Raadsvoorstel"), ("raadsbesluit", "Raadsbesluit"),
                 ("raadsinformatiebrief", "Raadsinformatiebrief"), ("agenda", "Agenda"), ("presentatie", "Presentatie"), ("zienswijze", "Zienswijze")]:
        if k in l: return v
    return "Bijlage"
docs = []; withtext = 0
for d in sorted(alldocs.values(), key=lambda d: d["date"], reverse=True):
    p = S + "/txt/" + d["id"] + ".txt"; t = ""
    if os.path.exists(p):
        t = re.sub(r"\s+", " ", open(p, errors="ignore").read().replace("\ufffd", "")).strip()[:9000]; withtext += bool(t)
    nm = re.sub(r"^\d{4}-\d\d-\d\d-", "", d["name"]).replace("-", " ")
    docs.append({"n": nm, "u": d["url"], "d": d["date"], "m": d["meeting"], "t": doctype(d["name"]), "x": t})
print("documenten:", len(docs), "met tekst:", withtext)

fracties = {
 "D66": {"naam": "D66", "kleur": "#2d8a3e", "website": "https://d66.nl/waalre/"}, "VVD": {"naam": "VVD", "kleur": "#1f4fa3", "website": "https://www.vvd.nl/gemeente-waalre/"},
 "PRO": {"naam": "PRO", "kleur": "#c0392b", "website": "https://waalre.progressiefnederland.nl/", "noot": "Combinatie van GroenLinks en PvdA. Tot de zomer van 2026 heette de fractie GL/PvdA; vóór de verkiezingen waren GL en PvdA aparte fracties."},
 "AWB": {"naam": "Aalst Waalre Belang", "kleur": "#d97a00", "website": "https://www.aalstwaalrebelang.nl/"}, "CDA": {"naam": "CDA", "kleur": "#0d7a72", "website": "https://www.cda.nl/noord-brabant/waalre/"},
 "ZW14": {"naam": "Zelfstandig Waalre 14", "kleur": "#6b4fa0", "website": "https://zw14.nl/", "noot": "Lokale partij."},
 "GL": {"naam": "GroenLinks", "kleur": "#4c9a2a", "oud": True, "noot": "Aparte fractie tot de verkiezingen van maart 2026; daarna onderdeel van PRO."},
 "PvdA": {"naam": "PvdA", "kleur": "#b5121b", "oud": True, "noot": "Aparte fractie tot de verkiezingen van maart 2026; daarna onderdeel van PRO."},
}
zetels = {"oud": {"AWB": 3, "CDA": 3, "D66": 3, "VVD": 3, "GL": 2, "ZW14": 2, "PvdA": 1}, "nieuw": {"D66": 3, "VVD": 3, "PRO": 3, "AWB": 3, "CDA": 3, "ZW14": 2}}
data = {"alle_targets": TARGETS, "targets": {k: {"kort": KORT.get(k, ""), "tekst": TARGETS[k]} for k in sorted(used, key=lambda s: [int(p) if p.isdigit() else 100 + ord(p) for p in s.split(".")])},
        "besluiten": out, "agenda": agenda, "fracties": fracties, "zetels": zetels, "aanwezig": AANWEZIG, "bijgewerkt": "2026-12-05"}
json.dump(data, open(S + "/site/data.json", "w"), ensure_ascii=False, separators=(",", ":"))
json.dump(docs, open(S + "/site/docs.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("data.json", os.path.getsize(S + "/site/data.json"), "docs.json", os.path.getsize(S + "/site/docs.json"))
