# Haalt nieuwe en gewijzigde raadsinformatie op voor Waalre.
#   python3 -I scripts/fetch.py .            alles ophalen wat nieuw is
#   python3 -I scripts/fetch.py . --droog    alleen laten zien wat er opgehaald zou worden
#
# Bronvolgorde:
# 1. www.waalre.nl, zoals de eerdere pijplijn.
# 2. Als die pagina HTTP 500, 403 of een andere fout geeft: het iBabs-portaal
#    https://waalre.bestuurlijkeinformatie.nl (kalender-API, agendapagina's, ingekomen stukken).
# 3. Documenten via api1.ibabs.eu. Bij 403 of 429 volgt een langere pauze en een nieuwe poging.
#
# Het script stopt niet bij één mislukte pagina. Elke fout komt in fetch_report.json,
# met bron, HTTP-status en of de reservepagina is gebruikt.
import datetime as dt, html, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

S = sys.argv[1]
DROOG = "--droog" in sys.argv
MAX = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 60
BASE = "https://www.waalre.nl"
PORTAAL = "https://waalre.bestuurlijkeinformatie.nl"
IBABS = "https://api1.ibabs.eu/publicdownload.aspx?site=Waalre&id="
INGEKOMEN_RAPPORT = "2847efe1-c5a5-481d-ad85-86ce3a802af1"
UA = {"User-Agent": "Gemeenteraadswijzer/1.0 (onafhankelijk initiatief; contact via de repository)"}
MONTHS = {m: i + 1 for i, m in enumerate("januari februari maart april mei juni juli augustus september oktober november december".split())}
GUID = r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
P = lambda *a: os.path.join(S, *a)


class HaalFout(Exception):
    def __init__(self, url, status, melding):
        super().__init__(melding)
        self.url = url
        self.status = status
        self.melding = melding


def get(url, binary=False, tries=4, data=None, headers=None):
    laatste = None
    kop = dict(UA)
    if headers:
        kop.update(headers)
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers=kop)
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read()
                return raw if binary else raw.decode("utf8", "replace")
        except urllib.error.HTTPError as e:
            laatste = HaalFout(url, e.code, f"HTTP Error {e.code}: {e.reason}")
            if e.code in (403, 429, 500, 502, 503, 504) and i < tries - 1:
                time.sleep((8 if e.code in (403, 429) else 2) * (i + 1))
                continue
            raise laatste
        except Exception as e:
            laatste = HaalFout(url, None, str(e))
            if i == tries - 1:
                raise laatste
            time.sleep(4 * (i + 1))
    raise laatste


def datum(t):
    m = re.search(r"(\d{1,2}) (\w+) (\d{4})", t or "")
    return "%s-%02d-%02d" % (m.group(3), MONTHS[m.group(2)], int(m.group(1))) if m and m.group(2) in MONTHS else None


def save(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf8").write(text)


def meld(report, tekst, bron, status=None, reserve=False):
    report["fouten"].append(tekst)
    report["fout_details"].append({"melding": tekst, "bron": bron, "status": status, "reserve_gebruikt": reserve})


report = {
    "run": dt.datetime.now().isoformat(timespec="seconds"),
    "vergaderingen": [],
    "documenten": [],
    "ingekomen": [],
    "fouten": [],
    "fout_details": [],
    "bronnen": [],
    "uitgesteld": 0,
}
vandaag = dt.date.today()

# 1. overzichten: eerst waalre.nl, anders het iBabs-portaal
ids = []
OUDE_JAREN = ["2024", "2025"]
oude_ids = set()
bron_overzicht = "waalre.nl"

overzichten = [
    ("komende.html", "/bestuur-en-organisatie/gemeenteraad/vergaderingen/komende/"),
    ("a2026.html", "/bestuur-en-organisatie/gemeenteraad/vergaderingen/archief/"),
] + [(f"a{j}.html", f"/bestuur-en-organisatie/gemeenteraad/vergaderingen/archief/{j}") for j in OUDE_JAREN]

for naam, pad in overzichten:
    t = ""
    try:
        t = get(BASE + pad, tries=2)
        if not DROOG:
            save(P("raw", naam), t)
        report["bronnen"].append({"onderdeel": pad, "bron": "waalre.nl"})
    except HaalFout as e:
        meld(report, f"{pad}: {e.melding}", "waalre.nl", e.status, reserve=True)
        if os.path.exists(P("raw", naam)):
            t = open(P("raw", naam), encoding="utf8").read()
    for i in re.findall(r"/gemeenteraad/vergadering/(" + GUID + ")", t):
        if i not in ids:
            ids.append(i)
            if naam[1:5] in OUDE_JAREN:
                oude_ids.add(i)

if not ids:
    bron_overzicht = PORTAAL
    start = "2024-01-01"
    eind = f"{vandaag.year + 1}-12-31"
    url = PORTAAL + "/Calendar/GetAgendasForCalendar?" + urllib.parse.urlencode({"start": start, "end": eind})
    try:
        raw = get(url, headers={"X-Requested-With": "XMLHttpRequest", "Accept": "application/json"})
        agendas = json.loads(raw)
        if not DROOG:
            save(P("raw", "ibabs-kalender.json"), json.dumps(agendas, ensure_ascii=False, indent=1))
        report["bronnen"].append({"onderdeel": "kalender", "bron": PORTAAL, "aantal": len(agendas)})
        for item in agendas:
            i = item.get("id")
            if i and i not in ids:
                ids.append(i)
                jaar = (item.get("start") or "")[:4]
                if jaar in OUDE_JAREN:
                    oude_ids.add(i)
    except (HaalFout, json.JSONDecodeError) as e:
        status = getattr(e, "status", None)
        meld(report, f"iBabs-kalender: {e}", PORTAAL, status)

# 2. vergaderpagina's
for i in ids:
    f = P("raw", "m", i + ".html")
    if os.path.exists(f):
        bestaand = open(f, encoding="utf8").read()
        h1 = re.search(r"<h1>(.*?)</h1>", bestaand, re.S)
        titel = re.search(r"<title>(.*?)</title>", bestaand, re.S)
        d = datum(re.sub("<[^>]+>", " ", h1.group(1))) if h1 else None
        if not d and titel:
            d = datum(re.sub("<[^>]+>", " ", titel.group(1)))
        if d and (vandaag - dt.date.fromisoformat(d)).days > 60:
            continue
    t = None
    bron = "waalre.nl"
    try:
        t = get(BASE + "/bestuur-en-organisatie/gemeenteraad/vergadering/" + i, tries=2)
    except HaalFout as e:
        meld(report, f"vergadering {i} via waalre.nl: {e.melding}", "waalre.nl", e.status, reserve=True)
        try:
            t = get(PORTAAL + "/Agenda/Index/" + i)
            bron = PORTAAL
        except HaalFout as e2:
            meld(report, f"vergadering {i} via iBabs: {e2.melding}", PORTAAL, e2.status)
            continue
    nieuw = not os.path.exists(f) or open(f, encoding="utf8").read() != t
    if nieuw:
        report["vergaderingen"].append(i)
        report["bronnen"].append({"onderdeel": f"vergadering {i}", "bron": bron})
        if not DROOG:
            save(f, t)

# 3. documenten, uit beide HTML-vormen
docs = {}
if os.path.isdir(P("raw", "m")):
    for fn in sorted(os.listdir(P("raw", "m"))):
        t = open(P("raw", "m", fn), encoding="utf8").read()
        oud = fn[:-5] in oude_ids
        for m in re.finditer(r'publicdownload\.aspx\?site=Waalre&amp;id=(' + GUID + r')" title="([^"]*)"', t):
            naam = html.unescape(m.group(2))
            if oud and not re.search(r"esluitenlijst|mendement|otie|egroting", naam):
                continue
            docs.setdefault(m.group(1), naam)
        for m in re.finditer(
            r'data-document-id="(' + GUID + r')"[^>]*>.*?</a>',
            t,
            re.S,
        ):
            naam = html.unescape(re.sub(r"<[^>]+>", " ", m.group(0)))
            naam = re.sub(r"\s+", " ", naam).strip()
            naam = re.sub(r"\s+\d+([.,]\d+)?\s*(KB|MB)$", "", naam).strip()
            if oud and not re.search(r"esluitenlijst|mendement|otie|egroting", naam):
                continue
            docs.setdefault(m.group(1), naam or m.group(1))

todo = [(i, n) for i, n in docs.items() if not os.path.exists(P("txt", i + ".txt"))]
todo.sort(key=lambda x: (0 if "esluitenlijst" in x[1] else 1, x[1]))
report["uitgesteld"] = max(0, len(todo) - MAX)
for i, n in todo[:MAX]:
    report["documenten"].append({"id": i, "name": n})
    if DROOG:
        continue
    try:
        pdf = get(IBABS + i, binary=True, tries=5)
        if not pdf.startswith(b"%PDF"):
            raise HaalFout(IBABS + i, None, "antwoord is geen PDF")
        os.makedirs(P("raw", "pdf"), exist_ok=True)
        os.makedirs(P("txt"), exist_ok=True)
        open(P("raw", "pdf", i + ".pdf"), "wb").write(pdf)
        subprocess.run(["pdftotext", "-layout", P("raw", "pdf", i + ".pdf"), P("txt", i + ".txt")], check=True)
    except Exception as e:
        status = getattr(e, "status", None)
        meld(report, f"document {n} ({i}): {e}", "api1.ibabs.eu", status)
    time.sleep(3)

# 4. ingekomen stukken
def ingekomen_van_waalre(tekst):
    rows = []
    for tr in re.findall(r"<tr>(.*?)</tr>", tekst, re.S):
        a = re.search(r'href="(/bestuur-en-organisatie/gemeenteraad/documenten/ingekomen-stukken/(' + GUID + r'))"[^>]*>(.*?)</a>', tr, re.S)
        if not a:
            continue
        tds = [re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", c))).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        rows.append({
            "id": a.group(2),
            "date": datum(tds[0]) if tds else None,
            "title": html.unescape(re.sub(r"\s+", " ", a.group(3))).strip(),
            "afzender": tds[2] if len(tds) > 2 else "",
            "url": BASE + a.group(1),
        })
    return rows


def ingekomen_van_portaal():
    rows = []
    start = 0
    while True:
        body = urllib.parse.urlencode({"draw": 1, "start": start, "length": 100}).encode()
        raw = get(
            PORTAAL + "/Reports/GetReportData/" + INGEKOMEN_RAPPORT,
            data=body,
            headers={"Content-Type": "application/x-www-form-urlencoded", "X-Requested-With": "XMLHttpRequest"},
        )
        payload = json.loads(raw)
        blok = payload.get("data") or []
        for item in blok:
            dag = item.get("registrationdate") or ""
            iso = None
            m = re.match(r"(\d{2})-(\d{2})-(\d{4})", dag)
            if m:
                iso = f"{m.group(3)}-{m.group(2)}-{m.group(1)}"
            rows.append({
                "id": item.get("DT_RowId"),
                "date": iso,
                "title": item.get("titel") or item.get("title") or "",
                "afzender": item.get("title") or "",
                "url": PORTAAL + "/Reports/Details/" + INGEKOMEN_RAPPORT,
                "toelichting": item.get("toelichting") or "",
            })
        start += len(blok)
        if not blok or start >= int(payload.get("recordsTotal") or start):
            break
        time.sleep(1)
    return rows


try:
    t = get(BASE + "/bestuur-en-organisatie/gemeenteraad/documenten/ingekomen-stukken", tries=2)
    rows = ingekomen_van_waalre(t)
    if not DROOG:
        save(P("raw", "ingekomen.html"), t)
    report["bronnen"].append({"onderdeel": "ingekomen stukken", "bron": "waalre.nl"})
except HaalFout as e:
    meld(report, f"ingekomen stukken via waalre.nl: {e.melding}", "waalre.nl", e.status, reserve=True)
    try:
        rows = ingekomen_van_portaal()
        report["bronnen"].append({"onderdeel": "ingekomen stukken", "bron": PORTAAL, "aantal": len(rows)})
        if not DROOG:
            save(P("raw", "ingekomen-ibabs.json"), json.dumps(rows, ensure_ascii=False, indent=1))
    except (HaalFout, json.JSONDecodeError) as e2:
        meld(report, f"ingekomen stukken via iBabs: {e2}", PORTAAL, getattr(e2, "status", None))
        rows = []

oud = {x["id"] for x in json.load(open(P("ingekomen.json"), encoding="utf8"))} if os.path.exists(P("ingekomen.json")) else set()
report["ingekomen"] = [r for r in rows if r.get("id") not in oud]
if not DROOG and rows:
    json.dump(rows, open(P("ingekomen.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)

if not DROOG:
    json.dump(report, open(P("fetch_report.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(
    f"bron overzicht: {bron_overzicht}, vergaderingen nieuw/gewijzigd: {len(report['vergaderingen'])}, "
    f"documenten: {len(report['documenten'])} (uitgesteld {report['uitgesteld']}), "
    f"ingekomen stukken nieuw: {len(report['ingekomen'])}, fouten: {len(report['fouten'])}"
)
for f in report["fouten"]:
    print("FOUT", f)
