# Leest de BBV-indicatoren uit de jaarstukken (pdftotext -layout): per indicator de waarden van Waalre
# en de vergelijkingsgroepen voor 2023-2025, plus de ambitie (streefwaarde) als die is ingevuld.
import json, re, sys
P = sys.argv[1]
src = sys.argv[2] if len(sys.argv) > 2 else P + "/raw/jaarstukken/jaarstukken2025.txt"
L = open(src, encoding="utf8").read().split("\n")
NOISE = re.compile(r"^\s*(KSG Audit|Behorende bij onze verklaring|\d{1,3}\s*$)")
GROEP = re.compile(r"^(Waalre|Amigo|Gemeenten|Nederland)")
VAL = re.compile(r"-?\d[\d.]*(?:,\d+)?%?|-")

rows = []; section = None; hdr = None; cur = None
for i, l in enumerate(L):
    if l.startswith("BBV indicatoren"): section = l.replace("BBV indicatoren", "").strip(); hdr = None; cur = None; continue
    if section is None: continue
    if re.match(r"^\S", l) and not l.startswith("Indicator") and not l.startswith("BBV") and not NOISE.match(l) and hdr and not GROEP.match(l.strip()) and len(l.strip()) > 0 and l.strip()[0].isupper() and "  " not in l.strip()[:40] and len(l) < 60:
        # nieuwe kop buiten de tabel: einde van de indicatoren in deze sectie
        section = None; hdr = None; cur = None; continue
    m = re.match(r"^(\s*)Indicator\s+Omschrijving\s+Gemeente", l)
    if m:
        hdr = {k: l.index(k) for k in ("Indicator", "Omschrijving", "Gemeente") if k in l}
        yrs = [(mm.group(), mm.start()) for mm in re.finditer(r"\b20\d\d\b", l)]
        if [y for y, _ in yrs].count("2025") > 1 or "2023" not in [y for y, _ in yrs]: hdr = None; continue
        for y, p in yrs: hdr[y] = p
        hdr["eerste"] = yrs[0][1]
        if "Ambitie" in l: hdr["Ambitie"] = l.index("Ambitie")
        continue
    if not hdr or NOISE.match(l) or not l.strip(): continue
    if "/ referentie" in l and l.strip() == "/ referentie": continue
    o, g, y = hdr["Omschrijving"], hdr["Gemeente"], hdr["eerste"]
    groep = l[g - 2:y - 3].strip() if len(l) > g else ""
    left = l[:g - 2]
    rest = l[y - 3:] if len(l) > y - 3 else ""
    if GROEP.match(groep):
        vals = [(mm.start() + y - 3, mm.group()) for mm in VAL.finditer(rest)]
        slots = {}
        for pos, v in vals:
            k = min([k for k in ("2022", "2023", "2024", "2025", "Ambitie") if k in hdr], key=lambda k: abs(hdr[k] + 3 - (pos + len(v))))
            slots.setdefault(k, v)
        cur = {"programma": section, "regel": i, "ind": [left[:o - 1].strip()], "oms": [left[o - 1:].strip()], "groep": [groep], **{k: slots.get(k) for k in ("2023", "2024", "2025", "Ambitie")}}
        rows.append(cur)
    elif cur and i - cur["regel"] < 5:
        cur["ind"].append(left[:o - 1].strip()); cur["oms"].append(left[o - 1:].strip()); cur["groep"].append(groep)

def num(v):
    if v in (None, "-", ""): return None
    s = v.replace("%", "").replace(".", "").replace(",", ".") if v.count(",") or v.count(".") > 1 else v.replace("%", "")
    try: return float(s)
    except ValueError: return None
def j(parts): return re.sub(r"\s+", " ", " ".join(p for p in parts if p)).replace("- ", "").replace("-kering", "kering").strip()
ind = {}
for r in rows:
    name = j(r["ind"]); g = j(r["groep"])
    key = (r["programma"], name)
    gl = "Waalre" if g.startswith("Waalre") else "Vergelijkbare gemeenten (Amigo)" if g.startswith("Amigo") else "Gemeenten < 25.000 inwoners" if g.startswith("Gemeenten") else g
    e = ind.setdefault(key, {"programma": r["programma"], "indicator": name, "omschrijving": j(r["oms"]), "eenheid": "", "reeksen": {}})
    e["reeksen"][gl] = {y: num(r[y]) for y in ("2023", "2024", "2025")}
    if any("%" in (r[y] or "") for y in ("2023", "2024", "2025")): e["eenheid"] = "%"
    if gl == "Waalre" and r["Ambitie"] not in (None, "-"): e["ambitie"] = r["Ambitie"]
res = [e for e in ind.values() if e["indicator"] and "Waalre" in e["reeksen"]]
json.dump(res, open(P + "/raw/jaarstukken/indicatoren2025.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("indicatoren:", len(res), "met ambitie:", sum(1 for r in res if r.get("ambitie")))
for r in res: print(f'{r["programma"][:14]:14} | {r["indicator"][:40]:40} | W {[r["reeksen"]["Waalre"][y] for y in ("2023","2024","2025")]} | amb {r.get("ambitie")} | n{len(r["reeksen"])}')
