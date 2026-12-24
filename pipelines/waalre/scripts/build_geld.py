# Maakt site/geld.json: begroot en gerealiseerd per programma en taakveld (jaarrekening 2025),
# met de toelichting van het college en één SDG-subdoel per taakveld (geen dubbeltelling).
import json, re, sys
P = sys.argv[1]
sys.path.insert(0, P + "/scripts")
from labels import KORT
TARGETS = json.load(open(P + "/scripts/sdg_targets.json", encoding="utf8"))
T = json.load(open(P + "/raw/jaarstukken/jaarrekening2025.json", encoding="utf8"))
BRON = "https://api1.ibabs.eu/publicdownload.aspx?site=Waalre&id=cce47c4e-ea01-4e8e-9c75-640fa58d082d"

# Eén hoofddoel per taakveld; None = bedrijfsvoering of algemene middelen, geen passend SDG.
# (subdoel, waarom)
from build_geld_sdg import SDG_TAAKVELD as SDG
EXTRA_KORT = {"16.9": "Registratie en identiteitsbewijzen", "8.3": "Ondernemerschap", "8.9": "Duurzaam toerisme", "4.1": "Basisonderwijs",
              "4.a": "Schoolgebouwen", "4.2": "Voorschoolse educatie", "4.7": "Cultuur en educatie", "6.3": "Waterkwaliteit"}
PROG = {"0": "Bestuur en ondersteuning", "1": "Veiligheid", "2": "Verkeer, vervoer en waterstaat", "3": "Economie", "4": "Onderwijs",
        "5": "Sport, cultuur en educatie", "6": "Sociaal domein", "7": "Volksgezondheid en milieu", "8": "Ruimtelijke ordening en stedelijke vernieuwing"}
def prog_of(code):
    if code == "0.4": return ("OH", "Overhead")
    if code == "0.10": return ("RES", "Mutaties reserves")
    if code in ("0.5", "0.61", "0.62", "0.64", "0.7", "0.8", "0.9"): return ("AD", "Algemene dekkingsmiddelen")
    return (code.split(".")[0], PROG[code.split(".")[0]])

progs = {}; errors = []
for tb in T:
    for r in tb["rijen"]:
        if not (r["begr_oorspr"] or r["begr_gewijzigd"] or r["r2025"]): continue
        if r["code"] not in SDG: errors.append(("geen SDG-keuze", r["code"])); continue
        pid, pnaam = prog_of(r["code"])
        p = progs.setdefault(pid, {"id": pid, "naam": pnaam, "rijen": [], "toel": []})
        s = SDG[r["code"]]
        tl = None
        if r.get("toelichting"):
            key = (r["kant"], r.get("toelichting_kop"))
            idx = next((i for i, x in enumerate(p["toel"]) if (x["kant"], x["kop"]) == key), None)
            if idx is None:
                p["toel"].append({"kant": r["kant"], "kop": r["toelichting_kop"], "tekst": r["toelichting"]}); idx = len(p["toel"]) - 1
            tl = idx
        if s and s[0] not in TARGETS: errors.append(("onbekend subdoel", s[0]))
        p["rijen"].append({"code": r["code"], "naam": re.sub(r"\s+", " ", r["naam"]), "kant": r["kant"], "r2024": r["r2024"],
                           "oorspr": r["begr_oorspr"], "gewijzigd": r["begr_gewijzigd"], "r2025": r["r2025"],
                           "sdg": s[0] if s else None, "sdg_waarom": s[1] if s else None, "toel": tl})
order = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "AD", "OH", "RES"]
out = [progs[k] for k in order if k in progs]
for p in out:
    for kant in ("lasten", "baten"):
        rs = [r for r in p["rijen"] if r["kant"] == kant]
        p[kant] = {k: sum(r[k] for r in rs) for k in ("oorspr", "gewijzigd", "r2025")}
used = sorted({r["sdg"] for p in out for r in p["rijen"] if r["sdg"]})
data = {"jaar": 2025, "bron": BRON, "bron_naam": "Gewaarmerkte jaarstukken 2025 (vastgesteld 7 juli 2026)", "eenheid": 1000,
        "programmas": out, "targets": {k: {"kort": KORT.get(k) or EXTRA_KORT.get(k, ""), "tekst": TARGETS[k]} for k in used}}
json.dump(data, open(P + "/site/geld.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
print("fouten:", errors)
tot = {k: sum(p["lasten"][k] for p in out if p["id"] != "RES") for k in ("oorspr", "gewijzigd", "r2025")}
print("totale lasten excl. reserves (x1000):", tot)
for p in out: print(p["id"].ljust(3), p["naam"][:34].ljust(34), "lasten", p["lasten"], "toel", len(p["toel"]))
print("zonder kort:", [k for k in used if not (KORT.get(k) or EXTRA_KORT.get(k))])
