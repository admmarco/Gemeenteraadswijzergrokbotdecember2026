# Maakt site/traject.json: per besluit de stappen waarin het tot stand kwam.
# - Raadsvoorstellen worden via hun voorstelnummer (bijv. 2026-51) gevolgd door alle vergaderingen.
# - Uit de besluitenlijsten van oordeelsvormende bijeenkomsten komen advies, toezeggingen en insprekers.
#   Namen van insprekers worden niet overgenomen, alleen het aantal en "namens ...".
# - Petities en ingekomen stukken die niet aan het voorstelnummer hangen: EXTRA_DOCS en INSPREEK_LINKS in traject_extra.py.
# - Voor besluiten zonder voorstelnummer (moties vreemd aan de orde) staan stappen in traject_extra.py.
import json, os, re, sys
P = sys.argv[1]
sys.path.insert(0, P + "/scripts")
from traject_extra import EXTRA, EXTRA_DOCS, INSPREEK_LINKS, ingekomen_stappen
M = json.load(open(P + "/meetings.json", encoding="utf8"))
D = json.load(open(P + "/site/data.json", encoding="utf8"))
STOP = set("de het een van voor tot en in op met te aan bij om over het voorstel vaststellen instemmen waalre 2026 2025 2027 oordeelsvormende bespreking besluitvorming".split())

def toks(s): return {w for w in re.findall(r"[a-zà-ÿ0-9]{3,}", s.lower()) if w not in STOP}
def clean(s): return re.sub(r"\s+", " ", s).strip()
def docname(n): return re.sub(r"^\d{4}-\d\d-\d\d-|^\d{4}-\d{1,3}-[A-Za-z]{1,4}-", "", n).replace("-", " ").strip()
def dtype(n):
    l = n.lower()
    for k, v in [("raadsvoorstel", "Raadsvoorstel"), ("raadsbesluit", "Raadsbesluit"), ("amendement", "Amendement"), ("motie", "Motie"), ("reactieformulier", "Reactieformulier"),
                 ("presentatie", "Presentatie"), ("zienswijze", "Zienswijze"), ("nota", "Nota"), ("verslag", "Verslag"), ("advies", "Advies")]:
        if k in l: return v
    return "Bijlage"

# besluitenlijsten oordeelsvormende bijeenkomsten (beste versie per datum)
ob = {}
for r in M:
    for d in r["docs"] + [d for i in r["items"] for d in i["docs"]]:
        mm = re.match(r"(2026-\d\d-\d\d)-Besluitenlijst-oordeelsvormende", d["name"])
        if mm and os.path.exists(f"{P}/txt/{d['id']}.txt"):
            if mm.group(1) not in ob or "definitief" in d["name"]: ob[mm.group(1)] = d
def ob_sections(date):
    if date not in ob: return None, []
    t = open(f"{P}/txt/{ob[date]['id']}.txt", encoding="utf8", errors="ignore").read()
    t = re.sub(r"Besluitenlijst van de openbare oordeelsvormend[^\n]*\n\s*Pag\. \d+\n", "\n", t)
    parts = re.split(r"\n\s*(\d{1,2})\.\s+(?=[A-Z])", "\n" + t)
    secs = [(parts[i], parts[i + 1]) for i in range(1, len(parts) - 1, 2)]
    insp = next((s for n, s in secs if s.lstrip().startswith("Inspreekrecht")), "")
    return insp, secs

def summarize_insprekers(insp, title_toks):
    out = []
    tekst = re.sub(r"\b([A-Z])\.\s?", r"\1§", clean(insp.replace("Inspreekrecht", "", 1)))
    for zin in [z.replace("§", ".") for z in re.split(r"(?<=[.”'])\s+(?=[A-Z])", tekst)]:
        if not re.search(r"spre(e)?k(t|en) in", zin): continue
        if len(toks(zin) & title_toks) < 2: continue
        n = len(re.findall(r"\b(?:[Dd]e heer|[Mm]evrouw)\b", zin))
        namens = re.findall(r"namens ([^,)]+)", zin)
        s = f"{n} {'inspreker' if n == 1 else 'insprekers'}" if n else "Insprekers"
        if namens: s += " (onder meer namens " + "; ".join(clean(x) for x in namens) + ")"
        out.append(s + ".")
    pet = re.search(r"(overhandigt een petitie[^.]*\.)", clean(insp))
    if pet and len(toks(pet.group(1)) | toks(insp) & title_toks) > 0 and any(len(toks(z) & title_toks) >= 2 for z in [clean(insp)]):
        out.append("Er werd een petitie " + re.sub(r"^overhandigt een petitie\s*", "", pet.group(1)).replace("aan de voorzitter ", "aangeboden aan de voorzitter "))
    return out

def ob_detail(date, title):
    insp, secs = ob_sections(date)
    if not secs: return None
    tt = toks(title)
    cands = [s for s in secs if s[1].lstrip().startswith("Oordeelsvormende bespreking")]
    best = max(cands, key=lambda s: len(toks(re.split(r"Advies:|Besluit:", s[1])[0]) & tt), default=None)
    if not best or len(toks(re.split(r"Advies:|Besluit:", best[1])[0]) & tt) < 2: return {"insprekers": summarize_insprekers(insp or "", tt)}
    body = clean(best[1])
    advies = re.search(r"Advies:\s*(.*?)(?=Toezegging|$)", body)
    toez = re.findall(r"Toezegging(?:en)?\s*(.*?)(?=Toezegging|$)", body)
    return {"advies": advies.group(1).strip() if advies else None, "toezeggingen": [x.strip() for x in toez if x.strip()],
            "insprekers": summarize_insprekers(insp or "", tt), "bron": {"n": docname(ob[date]["name"]), "u": ob[date]["url"]}}

def steps_for_number(num):
    steps = []
    for r in M:
        for it in r["items"]:
            if not any(re.match(rf"^{re.escape(num)}-[A-Za-z]{{1,4}}-", d["name"]) for d in it["docs"]): continue
            isOB = "Oordeelsvormend" in r["name"]
            docs = [{"n": docname(d["name"]), "u": d["url"], "t": dtype(d["name"])} for d in it["docs"] if not d["name"].lower().startswith("agenda")]
            st = {"date": r["date"], "soort": "oordeelsvormend" if isOB else "besluitvormend", "titel": it["title"], "vergadering": r["name"], "url": r["url"], "docs": docs}
            if isOB:
                det = ob_detail(r["date"], it["title"])
                if det: st.update({k: v for k, v in det.items() if v})
            steps.append(st)
    return sorted(steps, key=lambda s: s["date"])

out = {}; stats = {"auto": 0, "extra": 0, "met_ob": 0}
byid = {b["id"]: b for b in D["besluiten"]}
for b in D["besluiten"]:
    root = byid[b["hoort_bij"]] if b["hoort_bij"] else b
    steps = []
    mm = root.get("doc") and re.match(r"^(20\d\d-\d{1,3})-", root["doc"]["name"])
    if mm and root["type"] in ("voorstel", "benoeming"):
        steps = steps_for_number(mm.group(1)); stats["auto"] += 1
        if any(s["soort"] == "oordeelsvormend" and (s.get("advies") or s.get("insprekers")) for s in steps): stats["met_ob"] += 1
    if b["id"] in EXTRA or root["id"] in EXTRA:
        steps = sorted(steps + EXTRA.get(root["id"], []) + (EXTRA.get(b["id"], []) if b["id"] != root["id"] else []), key=lambda s: s["date"]); stats["extra"] += 1
    ing = ingekomen_stappen(root["id"], P)
    if ing:
        steps = sorted(steps + ing, key=lambda s: s["date"])
    for s in steps:
        if s.get("insprekers"): s["insprekers"] = [INSPREEK_LINKS.get(x, x) for x in s["insprekers"]]
        extra = EXTRA_DOCS.get(root["id"], {}).get((s["date"], s["soort"]), [])
        if extra:
            have = {d["u"] for d in s.get("docs") or []}
            s["docs"] = (s.get("docs") or []) + [d for d in extra if d["u"] not in have]
    if steps: out[b["id"]] = steps
json.dump(out, open(P + "/site/traject.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
print(stats, "besluiten met traject:", len(out), "bytes:", os.path.getsize(P + "/site/traject.json"))
for k in ("village", "ekz", "omgp", "jr25", "zorg"):
    for s in out.get(k, []): print(k, s["date"], s["soort"], len(s.get("docs", [])), "| advies:", (s.get("advies") or "")[:80], "| insp:", s.get("insprekers"), "| toez:", len(s.get("toezeggingen", [])))
