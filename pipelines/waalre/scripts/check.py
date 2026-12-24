# Controle na elke update. Schrijft controle.md en stopt met foutcode 1 als er iets moet worden opgelost.
#   python3 -I scripts/check.py .
#
# Wat wordt gecontroleerd:
# A. Te verwerken: besluitenlijsten van raadsvergaderingen waarvan nog geen besluiten in besluiten.py staan.
# B. Stemaantallen: voor + tegen klopt met de aanwezigheid (zelfde rekenregel als build.py).
# C. Stemverklaringen staan letterlijk in de besluitenlijst van die vergadering.
# D. Elk besluit heeft een link naar een onderliggend stuk (spelregel: altijd een link als er stukken zijn).
# E. Ingekomen stukken die over een onderwerp van een besluit lijken te gaan maar nog nergens gekoppeld zijn.
# F. Wat fetch.py meldde: fouten en uitgestelde downloads.
import datetime as dt, json, os, re, sys, unicodedata

S = sys.argv[1]
sys.path.insert(0, os.path.join(S, "scripts"))
from besluiten import B, AANWEZIG
from traject_extra import EXTRA_DOCS, INGEKOMEN, NIET_KOPPELEN

P = lambda *a: os.path.join(S, *a)
M = json.load(open(P("meetings.json"), encoding="utf8"))
site = json.load(open(P("site", "data.json"), encoding="utf8"))
alldocs = {}
for r in M:
    for d in r["docs"] + [x for i in r["items"] for x in i["docs"]]:
        alldocs.setdefault(d["id"], d)


def norm(t):
    t = unicodedata.normalize("NFKC", t).replace("\u00ad", "")
    t = re.sub(r"-\s*\n\s*", "", t)  # afbreekstreepjes aan regeleinden
    return re.sub(r"[^\w]+", " ", t.lower()).strip()


def tekst(doc_id):
    f = P("txt", doc_id + ".txt")
    return open(f, encoding="utf8").read() if os.path.exists(f) else None


def besluitenlijst(date):
    """Beste besluitenlijst van een raadsvergadering: definitief boven concept."""
    c = [d for d in alldocs.values() if re.match(date + r"-Besluitenlijst-besluitvormende", d["name"].strip())]
    c.sort(key=lambda d: ("definitief" not in d["name"], d["name"]))
    return c[0] if c else None


# Teksten van besluitenlijsten: txt/<id>.txt, anders het verzamelbestand besluitenlijsten.txt (secties "######## datum | id | naam").
BL = {}
if os.path.exists(P("besluitenlijsten.txt")):
    for blok in open(P("besluitenlijsten.txt"), encoding="utf8").read().split("######## ")[1:]:
        BL[blok[:10]] = blok


def bl_tekst(date):
    bl = besluitenlijst(date)
    return (tekst(bl["id"]) if bl else None) or BL.get(date)


R = {k: [] for k in "ABCDEF"}
datums = {b["date"] for b in B}

# A
for d in sorted({re.match(r"(\d{4}-\d\d-\d\d)", x["name"]).group(1) for x in alldocs.values() if re.match(r"\d{4}-\d\d-\d\d-Besluitenlijst-besluitvormende", x["name"].strip())}):
    if d >= "2026-01-01" and d not in datums:
        bl = besluitenlijst(d)
        R["A"].append(f"Raadsvergadering {d}: besluitenlijst `{bl['name'].strip()}` ({'tekst aanwezig' if bl_tekst(d) else 'tekst nog niet opgehaald'}) is nog niet verwerkt in scripts/besluiten.py")
for d in sorted(datums):
    if d not in AANWEZIG:
        R["A"].append(f"{d}: geen aanwezigheid in AANWEZIG (besluiten.py)")

# B
for x in B:
    if x["stemwijze"] != "hoofdelijk":
        continue
    pres = AANWEZIG.get(x["date"], {})
    if x["fr_voor"] and not x["fr_tegen"]:
        stem = {f: ("voor" if f in x["fr_voor"] else "tegen") for f in pres}
    else:
        stem = {f: ("tegen" if f in x["fr_tegen"] else "voor") for f in pres}
    n = {"voor": 0, "tegen": 0}
    for f, v in stem.items():
        n[v] += pres[f]
    for naam, fr, v in x["afwijkers"]:
        other = "tegen" if v == "voor" else "voor"
        if stem.get(fr) == other:
            n[other] -= 1; n[v] += 1
    if (n["voor"], n["tegen"]) != (x["voor"], x["tegen"]):
        R["B"].append(f"{x['id']} ({x['titel']}): uit fracties en aanwezigheid volgt {n['voor']}-{n['tegen']}, ingevoerd {x['voor']}-{x['tegen']}")

# C
cache = {}
for x in B:
    if not x["verklaringen"]:
        continue
    if x["date"] not in cache:
        t = bl_tekst(x["date"])
        cache[x["date"]] = norm(t) if t else None
    t = cache[x["date"]]
    if t is None:
        R["C"].append(f"{x['date']}: geen tekst van de besluitenlijst om stemverklaringen tegen te controleren")
        continue
    for f, wie, v in x["verklaringen"]:
        if norm(v) not in t:
            R["C"].append(f"{x['id']} ({x['titel']}): stemverklaring van {f} ({wie}) staat niet letterlijk in de besluitenlijst: \"{v[:90]}…\"")
seen = set(); R["C"] = [c for c in R["C"] if not (c in seen or seen.add(c))]

# D
for b in site["besluiten"]:
    if not b.get("doc") and not b.get("vergadering"):
        R["D"].append(f"{b['id']} ({b['titel']}): geen link naar een stuk of vergaderpagina")

# E
# Koppelvoorstellen voor ingekomen stukken, streng:
# - alleen onderscheidende woorden tellen; algemene woorden (zienswijze, wijziging, inwoners, stichting ...) niet;
# - "Ekenrooi-Zuid", "Ekenrooi Zuid" en "EkenrooiZuid" tellen als hetzelfde woord;
# - een koppeling vraagt twee onderscheidende woorden samen, of één heel zeldzaam woord (een naam als Hoevenakkers of KCR2);
# - het stuk komt binnen anderhalf jaar voor of na het besluit binnen (dossiers lopen door na een besluit);
# - per stuk alleen het beste besluit, en alleen als dat duidelijk beter scoort dan het tweede.
if os.path.exists(P("ingekomen.json")):
    import math
    ing = json.load(open(P("ingekomen.json"), encoding="utf8"))
    gekoppeld = {d["u"].rstrip("/") for v in EXTRA_DOCS.values() for ds in v.values() for d in ds}
    gekoppeld |= {x["url"].rstrip("/") for x in ing if any(x["id"].startswith(p) for ps in list(INGEKOMEN.values()) + [NIET_KOPPELEN] for p in ps)}
    stop = set("""de het een en van voor in op met aan over bij naar te tot is ter om of als door uit dat die deze wordt worden uw onze
        plan visie raad gemeente gemeenten waalre brief reactie verzoek informatie informatiebrief raadsinformatiebrief stand zaken voortgang
        nieuwe nieuw herziene versie update evaluatie vragen schriftelijke zorgen oproep aanvulling presentatie
        zienswijze zienswijzen wijziging wijzigingen begroting begrotingswijziging ontwerp ontwerpbegroting jaarstukken jaarrekening
        meerjarenraming verordening regeling regelingen gemeenschappelijke model ledenbrief beleidsplan programma programmabegroting
        kadernota financiële financieel overeenkomst anterieure intentieovereenkomst startnotitie
        zuidoost brabant regio regionaal regionale eindhoven metropoolregio provincie rijk landelijk noord oost zuid west
        sociaal domein beleid vaststellen vaststelling eerste tweede derde fase inwoners bewoners maken ruimte stichting
        woningbouw ontwikkeling project traject campus""".split())
    func = set("de het een en van voor in op met aan over bij naar te tot is ter om of als door uit dat die deze uw onze".split())
    def toks(t):
        w = [x for x in norm(t).split()]
        uit = {x for x in w if x not in stop and not re.fullmatch(r"(19|20)\d\d", x) and (len(x) > 3 or re.search(r"\d", x))}
        # samengestelde namen: ekenrooi+zuid, bebouwde+kom, fase+3; geen lidwoorden of voorzetsels, niet twee algemene woorden
        uit |= {a + b for a, b in zip(w, w[1:]) if a not in func and b not in func and not re.fullmatch(r"\d{4}", a + b)
                and (b.isdigit() or not (a in stop and b in stop)) and not a.isdigit()}
        return uit
    # Gemeenschappelijke regelingen: een stuk van of over de ene organisatie hoort niet bij een besluit over een andere (of over de gemeente zelf).
    ORGS = {"odzob": r"omgevingsdienst|odzob", "ggd": r"\bggd", "mre": r"metropoolregio|\bmre\b", "vrbzo": r"veiligheidsregio|vrbzo",
            "ergon": r"ergon|grwre|werkvoorziening", "jeugd": r"10 voor de jeugd", "kcr2": r"kcr2"}
    orgs = lambda t: {k for k, rx in ORGS.items() if re.search(rx, t.lower())}
    voorstellen = [b for b in site["besluiten"] if b["type"] == "voorstel"]
    titels = [toks(x["title"]) for x in ing] + [toks(b["titel"]) for b in voorstellen]
    df = {}
    for ws in titels:
        for w in ws:
            df[w] = df.get(w, 0) + 1
    idf = lambda w: math.log(len(titels) / df.get(w, 1))
    for s in ing:
        if s["url"].rstrip("/") in gekoppeld or not s.get("date"):
            continue
        ws = toks(s["title"])
        so = orgs(s["title"] + " " + s.get("afzender", ""))
        kand = []
        for b in voorstellen:
            if abs((dt.date.fromisoformat(b["date"]) - dt.date.fromisoformat(s["date"])).days) > 550:
                continue
            bo = orgs(b["titel"])
            if (so or bo) and not (so & bo):
                continue
            g = ws & toks(b["titel"])
            # een samengestelde naam telt niet dubbel met zijn losse delen
            g = {w for w in g if not any(w != v and w in v and v in g for v in g)}
            # een samengestelde naam (ekenrooizuid, bebouwdekom, fase3) telt als twee woorden
            samengesteld = {w for w in g if w not in norm(b["titel"]).split()}
            sterk = [w for w in g if df.get(w, 99) <= 25]
            gewicht = sum(2 if w in samengesteld else 1 for w in sterk)
            zeldzaam_woord = any(df.get(w, 99) <= 3 and (len(w) >= 7 or re.search(r"\d", w)) for w in sterk)
            if gewicht >= 2 or zeldzaam_woord:
                kand.append((sum(idf(w) for w in g), b, sorted(g)))
        kand.sort(key=lambda x: -x[0])
        if kand and (len(kand) == 1 or kand[0][0] >= 1.3 * kand[1][0]):
            sc, b, g = kand[0]
            R["E"].append(f"{s['date']} \"{s['title']}\" ({s['afzender']}) lijkt te horen bij: {b['id']} ({b['titel']}, {b['date']}); gedeelde woorden: {', '.join(g)} — {s['url']}")

# F
if os.path.exists(P("fetch_report.json")):
    fr = json.load(open(P("fetch_report.json"), encoding="utf8"))
    R["F"] += [f"Fout bij ophalen: {f}" for f in fr.get("fouten", [])]
    if fr.get("uitgesteld"):
        R["F"].append(f"{fr['uitgesteld']} documenten nog niet opgehaald (maximum per keer); volgen bij de volgende run")

KOP = {"A": "Te verwerken", "B": "Stemaantallen kloppen niet", "C": "Stemverklaringen niet letterlijk gevonden",
       "D": "Besluiten zonder link", "E": "Ingekomen stukken mogelijk te koppelen", "F": "Ophalen"}
regels = ["# Controle Raadswijzer", ""]
for k in "ABCDEF":
    regels.append(f"## {KOP[k]} ({len(R[k])})")
    regels += [f"- {r}" for r in R[k]] or ["- niets"]
    regels.append("")
open(P("controle.md"), "w", encoding="utf8").write("\n".join(regels))
print("\n".join(f"{KOP[k]}: {len(R[k])}" for k in "ABCDEF"))
sys.exit(1 if (R["A"] or R["B"] or R["D"]) else 0)
