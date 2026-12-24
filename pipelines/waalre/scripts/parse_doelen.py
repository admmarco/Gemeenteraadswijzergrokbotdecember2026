# Leest uit de jaarstukken (pdftohtml -xml) per programma en thema:
#   doelen  ("Wat willen we bereiken?": vetgedrukte zin + toelichting)
#   acties  ("Wat gaan we daarvoor doen? En wat hebben we gerealiseerd?": vetgedrukt voornemen + realisatie)
# Vet = CIDFont+F2 corps 14, gewone tekst = CIDFont+F1 (of F8/F13) corps 14, kopjes = groter corps of oranje.
import html, json, re, sys
P = sys.argv[1]
src = sys.argv[2] if len(sys.argv) > 2 else P + "/raw/jaarstukken/jaarstukken2025.xml"
x = open(src, encoding="utf8", errors="ignore").read()
fs = {m.group(1): (m.group(3), int(m.group(2)), m.group(4)) for m in re.finditer(r'<fontspec id="(\d+)" size="(\d+)" family="([^"]+)" color="([^"]+)"', x)}
NOISE = re.compile(r"^(KSG Audit|Behorende bij onze verklaring|Paraaf:|PBO|\d{1,3})\s*$")

lines = []
for pm in re.finditer(r'<page number="(\d+)"[^>]*>(.*?)</page>', x, re.S):
    pg = int(pm.group(1))
    for m in re.finditer(r'<text top="(\d+)" left="(\d+)" width="\d+" height="\d+" font="(\d+)">(.*?)</text>', pm.group(2)):
        t = html.unescape(re.sub(r"<[^>]+>", "", m.group(4))).strip()
        if not t or NOISE.match(t): continue
        fam, size, col = fs[m.group(3)]
        if col.lower() == "#ee7c31": cls = "sec"
        elif "F2" in fam and size >= 23: cls = "prog"
        elif "F2" in fam and size >= 20: cls = "taakveld"
        elif "F2" in fam and size >= 16: cls = "thema"
        elif "F2" in fam and size == 14: cls = "bold"
        elif size == 14 and fam.startswith("CIDFont"): cls = "text"
        else: cls = "other"
        lines.append((pg, int(m.group(1)), int(m.group(2)), cls, t))
lines.sort(key=lambda l: (l[0], l[1], l[2]))

out = []; prog = taakveld = None; thema = None; mode = None; cur = None; last = None
def new_thema(name):
    global thema
    thema = {"programma": prog, "taakveld": taakveld, "thema": name, "doelen": [], "acties": [], "pagina": None}
    out.append(thema)
prev = None
for pg, top, left, cls, t in lines:
    if pg < 6 or pg > 175: continue
    cont = prev is not None and prev[0] == cls and prev[1] == pg and 0 < top - prev[2] <= 40
    prev = (cls, pg, top)
    if cls == "prog":
        prog = (prog + " " + t.strip()) if cont else re.sub(r"^\d{1,2}\s+", "", t).strip(); taakveld = None; thema = None; mode = None; continue
    if cls == "taakveld":
        taakveld = (taakveld + " " + t.strip()) if cont else t.strip(); thema = None; mode = None; continue
    if cls == "thema": new_thema(t.strip()); mode = None; continue
    if cls == "sec":
        if re.match(r"Wat willen we bereiken", t): mode = "doel"
        elif re.match(r"Wat gaan we daarvoor doen", t): mode = "actie"
        elif mode and re.match(r"(?i)en wat hebben we gerealiseerd", t): pass
        else: mode = None
        if mode and thema is None: new_thema(taakveld or prog)
        if mode and thema["pagina"] is None: thema["pagina"] = pg
        cur = None; last = None; continue
    if mode is None or cls not in ("bold", "text"): continue
    same_para = last is not None and last[0] == cls and last[1] == pg and 0 < top - last[2] <= 24
    if cls == "bold":
        if same_para and cur is not None:
            cur["kop"] += " " + t
        else:
            cur = {"kop": t, "tekst": ""}
            (thema["doelen"] if mode == "doel" else thema["acties"]).append(cur)
    else:
        if cur is None:
            cur = {"kop": "", "tekst": ""}; (thema["doelen"] if mode == "doel" else thema["acties"]).append(cur)
        cur["tekst"] += ("" if same_para or not cur["tekst"] else "\n") + (" " if same_para else "") + t
    last = (cls, pg, top)

def tidy(s): return re.sub(r"[ \t]+", " ", s).replace(" \n", "\n").strip()
for th in out:
    for k in ("doelen", "acties"):
        th[k] = [{"kop": tidy(i["kop"]), "tekst": tidy(i["tekst"])} for i in th[k] if (i["kop"] or i["tekst"]).strip()]
# "Omschrijving (toelichting)" is een sjabloonkop: de tekst eronder hoort bij het doel erboven.
for th in out:
    for i in range(len(th["doelen"]) - 1, 0, -1):
        if th["doelen"][i]["kop"].startswith("Omschrijving (toelichting)"):
            g = th["doelen"].pop(i); th["doelen"][i-1]["tekst"] = (th["doelen"][i-1]["tekst"] + "\n" + g["tekst"]).strip()
out = [th for th in out if th["doelen"] or th["acties"]]
json.dump(out, open(P + "/raw/jaarstukken/doelen2025.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("thema's:", len(out), "doelen:", sum(len(t["doelen"]) for t in out), "acties:", sum(len(t["acties"]) for t in out))
for th in out: print(f'{(th["programma"] or "")[:24]:24} | {(th["taakveld"] or "")[:30]:30} | {th["thema"][:32]:32} | p{th["pagina"]} | d{len(th["doelen"])} a{len(th["acties"])}')
