# Maakt site/doelen.json: doelen uit de jaarrekening 2025 met SMART-toets, voornemens met status, en meetcijfers.
import json, re, sys
P = sys.argv[1]
sys.path.insert(0, P + "/scripts")
from smart import SM, IND, A_DOEL, RES, MAATSTAF, GEEN_NORM
from voornemens import V, C, NAAM, R_NOOT, B27
from build_geld_sdg import SDG_TAAKVELD
D = json.load(open(P + "/raw/jaarstukken/doelen2025.json", encoding="utf8"))
TARGETS = json.load(open(P + "/scripts/sdg_targets.json", encoding="utf8"))
BRON = "https://api1.ibabs.eu/publicdownload.aspx?site=Waalre&id=cce47c4e-ea01-4e8e-9c75-640fa58d082d"

# Status van elk voornemen: scripts/voornemens.py (alle 354 nagelezen, met citaat bij deels en niet gedaan).
errors = []
ALLES = " ".join(re.sub(r"\s+", " ", a["tekst"]) for t in D for a in t["acties"])
for i, t in enumerate(D):
    if len(V.get(i, "")) != len(t["acties"]): errors.append(("aantal statussen klopt niet", i, len(V.get(i, "")), len(t["acties"])))
    for j, a in enumerate(t["acties"]):
        k = f"{i}.{j}"
        if (V[i][j] in "dv") != (k in C): errors.append(("citaat ontbreekt of is te veel", k))
        if k in C:
            bron = re.sub(r"\s+", " ", a["tekst"])
            if C[k][0] not in (bron if "Citaat uit" not in C[k][1] else ALLES): errors.append(("citaat staat niet letterlijk in de bron", k))

def sdg_for(taakveld):
    m = re.match(r"(\d\.\d+)", taakveld or "")
    if not m: return None
    code = m.group(1)
    for k in (code, code.split(".")[0] + "." + code.split(".")[1][:1]):
        if k in SDG_TAAKVELD and SDG_TAAKVELD[k]: return SDG_TAAKVELD[k][0]
    return None

def nl(x): return str(x).replace(".", ",")

def streef(inds):
    """Elke streefwaarde los, met meting, oordeel en wat de begroting 2027 erover zegt."""
    uit = []
    for k in inds:
        prog, naam, oms, eenh, richting, w, a, ambitie, sdg = IND[k]
        if not ambitie: continue
        jaar, waarde = next((y, v) for y, v in zip(("2025", "2024", "2023"), reversed(w)) if v is not None)
        av = float(ambitie.replace("%", "").replace(",", "."))
        ok = None if not richting else (waarde <= av if richting == "lager" else waarde >= av)
        uit.append({"naam": naam, "omschrijving": oms, "doel": ("hoogstens " if richting == "lager" else "minstens " if richting == "hoger" else "") + ambitie,
                    "meting": nl(waarde) + eenh, "jaar": jaar, "oordeel": "gehaald" if ok else "niet gehaald" if ok is False else "geen oordeel", "later": B27.get(k, "")})
    return uit

def resultaat(inds, i, key):
    """R = wat kwam ervan terecht: streefwaarden en de nagelezen status van de voornemens."""
    st = V[i]; n = {k: st.count(k) for k in "gdlvo"}; tot = len(st); beoord = tot - n["o"]
    delen = ([f"{n['g']} gedaan"] if n["g"] else []) + [f"{n[k]} {w}" for k, w in (("l", "loopt nog" if n["l"] == 1 else "lopen nog"), ("d", "deels gedaan"), ("v", "vertraagd of niet gedaan"), ("o", "niet te beoordelen")) if n[k]]
    tekst = (f"Van de {tot} voornemens: " if tot > 1 else "Van het ene voornemen: ") + ", ".join(delen) + "."
    if n["o"] * 2 > tot or (n["g"] == beoord and n["o"] * 3 > tot): o = "nb"  # te veel onbekend voor een oordeel
    elif n["g"] == beoord: o = "ja"
    elif n["v"] * 2 > beoord: o = "nee"
    elif n["d"] or n["v"]: o = "deels"
    else: o = "loopt"
    oo = [x["oordeel"] for x in streef(inds) if x["oordeel"] != "geen oordeel"]
    if oo:
        g = oo.count("gehaald"); tekst = f"{g} van de {len(oo)} streefwaarden gehaald. " .replace("1 van de 1 streefwaarden", "De streefwaarde is") + tekst
        so = "ja" if g == len(oo) else "nee" if g == 0 else "deels"
        o = so if so != "ja" else ("ja" if o in ("ja", "nb") else o)
    else: tekst = MAATSTAF.get(key, "Het doel heeft geen eigen maatstaf.") + " " + tekst
    return (o, tekst)

themas = []
for i, t in enumerate(D):
    doelen = []
    for j, g in enumerate(t["doelen"]):
        key = f"{i}.{j}"
        if key not in SM: errors.append(("geen SMART", key)); continue
        s, m, tt, inds = SM[key]
        # Controle: "nee" bij meetbaar of tijdgebonden mag niet als er een percentage, minimum of jaartal in de doeltekst staat.
        dt = g["kop"] + " " + g["tekst"]
        if key not in GEEN_NORM:
            if m[0] == "nee" and re.search(r"\d\s*%|(minimaal|maximaal|hoogstens|minstens|niveau)\s+(\d|[A-D]\b)", dt): errors.append(("M is nee, maar er staat een norm in de tekst", key))
            if tt[0] == "nee" and re.search(r"\b20[2-5]\d\b", dt): errors.append(("T is nee, maar er staat een jaartal in de tekst", key))
        if key not in A_DOEL: errors.append(("geen A", key))
        a = A_DOEL.get(key, ("nb", "Nog niet beoordeeld."))
        r = RES.get(key) or resultaat(inds, i, key)
        bewijs = [{"kop": a2["kop"].strip(), "status": NAAM[V[i][x]], "citaat": C[f"{i}.{x}"][0], "noot": C[f"{i}.{x}"][1]} for x, a2 in enumerate(t["acties"]) if f"{i}.{x}" in C]
        doelen.append({"kop": g["kop"], "tekst": g["tekst"], "S": {"oordeel": s[0], "uitleg": s[1]}, "M": {"oordeel": m[0], "uitleg": m[1]},
                       "T": {"oordeel": tt[0], "uitleg": tt[1] or "Geen termijn genoemd."},
                       "A": {"oordeel": a[0], "uitleg": a[1]}, "R": {"oordeel": r[0], "uitleg": (r[1] + " " + R_NOOT.get(key, "")).strip(), "streef": streef(inds), "bewijs": bewijs}, "indicatoren": inds})
        for x in inds:
            if x not in IND: errors.append(("onbekende indicator", x))
    acties = []
    for j, a in enumerate(t["acties"]):
        key = f"{i}.{j}"
        x = {"kop": a["kop"], "tekst": a["tekst"], "status": NAAM[V[i][j]]}
        if key in C: x["citaat"], x["noot"] = C[key]
        acties.append(x)
    prog = t["programma"] or ""
    if prog.startswith("Paragrafen"): prog = "Bedrijfsvoering"
    themas.append({"programma": prog, "taakveld": t["taakveld"], "thema": t["thema"], "pagina": t["pagina"], "sdg": sdg_for(t["taakveld"]), "doelen": doelen, "acties": acties})

ind = {}
for k, (prog, naam, oms, eenheid, richting, w, a, amb, sdg) in IND.items():
    laatste = next(((y, v) for y, v in zip(("2025", "2024", "2023"), reversed(w)) if v is not None), None)
    oordeel = None
    if amb and laatste:
        av = float(amb.replace("%", "").replace(",", "."))
        if richting == "lager": oordeel = "gehaald" if laatste[1] <= av else "niet gehaald"
        elif richting == "hoger": oordeel = "gehaald" if laatste[1] >= av else "niet gehaald"
        else: oordeel = "boven streefwaarde" if laatste[1] > av else ("op streefwaarde" if laatste[1] == av else "onder streefwaarde")
    ind[k] = {"programma": prog, "naam": naam, "omschrijving": oms, "eenheid": eenheid, "richting": richting,
              "waalre": dict(zip(("2023", "2024", "2025"), w)), "vergelijk": dict(zip(("2023", "2024", "2025"), a)), "ambitie": amb,
              "laatste": laatste, "oordeel": oordeel, "sdg": sdg, "later": B27.get(k, "")}
used = sorted({t["sdg"] for t in themas if t["sdg"]} | {v["sdg"] for v in ind.values()})
out = {"jaar": 2025, "bron": BRON, "themas": themas, "indicatoren": ind, "targets": {k: TARGETS[k] for k in used if k in TARGETS}}
json.dump(out, open(P + "/site/doelen.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
import collections
print("fouten:", errors)
print("doelen:", sum(len(t["doelen"]) for t in themas), "voornemens:", sum(len(t["acties"]) for t in themas))
print("status:", collections.Counter(a["status"] for t in themas for a in t["acties"]))
for L in "SMART": print(L, collections.Counter(d[L]["oordeel"] for t in themas for d in t["doelen"]))
print("streefwaarden:", {k: (v["laatste"], v["ambitie"], v["oordeel"]) for k, v in ind.items() if v["ambitie"]})
