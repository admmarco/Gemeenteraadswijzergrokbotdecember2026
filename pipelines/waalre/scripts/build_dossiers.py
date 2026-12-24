import re
# Maakt site/dossiers.json: per dossier probleem (meetcijfers), belofte (raadsprogramma, doelen),
# resultaat (streefwaarden, voornemens, moties) en geld (jaarrekening), uit de bestaande databestanden.
import json, sys
P = sys.argv[1]
sys.path.insert(0, P + "/scripts")
from dossiers import DOSSIERS, OVERZICHT, INWONERS, KORT, VOORPAGINA, VOOR_WIE
L = lambda f: json.load(open(f"{P}/site/{f}", encoding="utf8"))
DL, G, D, MV = L("doelen.json"), L("geld.json"), L("data.json"), L("moties.json")
B = {b["id"]: b for b in D["besluiten"]}
errors = []
out = {"inwoners": INWONERS, "voor_wie": {k: {"naam": n, "volgorde": v} for k, (n, v) in VOOR_WIE.items()},
       "overzicht": [{"id": i, "titel": t, "vraag": v, "klaar": i in DOSSIERS, "kompas": VOORPAGINA[i]["kompas"][0], "toon": VOORPAGINA[i]["kompas"][1],
                      "antwoord": VOORPAGINA[i]["antwoord"], "woorden": VOORPAGINA[i]["woorden"]} for i, t, v in OVERZICHT], "dossiers": {}}
for did, c in DOSSIERS.items():
    ind = []
    for k in c["indicatoren"]:
        if k not in DL["indicatoren"]: errors.append((did, "indicator", k)); continue
        ind.append(dict(DL["indicatoren"][k], id=k))
    themas = [t for t in DL["themas"] if t["thema"] in c["themas"]]
    for naam in c["themas"]:
        if not any(t["thema"] == naam for t in themas): errors.append((did, "thema", naam))
    doelen = [dict(d, thema=t["thema"], pagina=t["pagina"]) for t in themas for d in t["doelen"]]
    acties = [dict(a, thema=t["thema"]) for t in themas for a in t["acties"]]
    for naam, woorden in c.get("acties_extra", []):
        t = next((t for t in DL["themas"] if t["thema"] == naam), None)
        if not t: errors.append((did, "thema extra", naam)); continue
        acties += [dict(a, thema=t["thema"]) for a in t["acties"] if any(w in a["kop"] + " " + a["tekst"] for w in woorden)]
    rijen = []; toel = []
    for p in G["programmas"]:
        for r in p["rijen"]:
            if r["kant"] == "lasten" and (r["code"] in c["taakvelden"] or (c["taakvelden"] == "*" and p["id"] != "RES")):
                rijen.append(r)
                if r["toel"] is not None and c["taakvelden"] != "*":
                    tx = p["toel"][r["toel"]]
                    if tx not in toel: toel.append(tx)
    for code in ([] if c["taakvelden"] == "*" else c["taakvelden"]):
        if not any(r["code"] == code for r in rijen): errors.append((did, "taakveld", code))
    geld = {k: sum(r[k] for r in rijen) for k in ("oorspr", "gewijzigd", "r2025")}
    geld["per_inwoner"] = round(geld["r2025"] * 1000 / INWONERS)
    besl = []
    for i in c["besluiten"]:
        if i not in B: errors.append((did, "besluit", i)); continue
        b = B[i]; besl.append({k: b[k] for k in ("id", "titel", "date", "type", "uitkomst", "stemwijze", "voor", "tegen", "samenvatting")})
    mot = [m for m in MV["moties"] if m["id"] in c["moties"]]
    if not (c["kort"] or KORT.get(did)): errors.append((did, "geen samenvatting"))
    for v in c.get("volgen", []):
        for lid in re.findall(r"\]\(#b:([^)]+)\)", v["stand"]):
            if lid not in B: errors.append((did, "volgen: link naar onbekend besluit", lid))
    for k in (c["kort"] or KORT.get(did, [])):
        for lid in re.findall(r"\]\(#b:([^)]+)\)", k):
            if lid not in B: errors.append((did, "link naar onbekend besluit", lid))
    out["dossiers"][did] = {
        "titel": c["titel"], "vraag": c["vraag"], "antwoord": VOORPAGINA[did]["antwoord"], "kompas": VOORPAGINA[did]["kompas"][0], "toon": VOORPAGINA[did]["kompas"][1], "kort": c["kort"] or KORT.get(did, []), "probleem": c["probleem"], "indicatoren": ind,
        "belofte": c["belofte"], "belofte_bron": c["belofte_bron"], "belofte_noot": c.get("belofte_noot"), "volgen": c.get("volgen", []),
        "doelen": doelen, "acties": acties, "geld": geld, "geld_rijen": rijen, "geld_toel": toel, "geld_noot": c["geld_noot"],
        "geld_bron": G["bron"], "doelen_bron": DL["bron"], "besluiten": besl, "moties": mot}
json.dump(out, open(P + "/site/dossiers.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
print("fouten:", errors)
for did, d in out["dossiers"].items():
    import collections
    print(did, "| indicatoren", len(d["indicatoren"]), "| doelen", len(d["doelen"]), "| voornemens", len(d["acties"]), collections.Counter(a["status"] for a in d["acties"]),
          "| geld", d["geld"], "| besluiten", len(d["besluiten"]))
