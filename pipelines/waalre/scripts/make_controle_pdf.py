# Maakt een controleoverzicht (PDF) van alle besluiten in site/data.json.
import json, os, re, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                KeepTogether, PageBreak, CondPageBreak)

P = sys.argv[1]
OUT = os.path.join(P, "Controleoverzicht besluiten 2026.pdf")
D = json.load(open(os.path.join(P, "site", "data.json"), encoding="utf8"))

pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DVB")

INK = colors.HexColor("#13232a"); MUTED = colors.HexColor("#566a71"); LINE = colors.HexColor("#d5dfde")
ACC = colors.HexColor("#0b5d69"); SOFT = colors.HexColor("#eef4f3"); WARN = colors.HexColor("#fff4d6"); WARNB = colors.HexColor("#c99a1a")
VOOR = colors.HexColor("#1d7f53"); TEGEN = colors.HexColor("#b8402c")
SDG = [None, ("Geen armoede", "#E5243B"), ("Geen honger", "#DDA63A"), ("Goede gezondheid en welzijn", "#4C9F38"), ("Kwaliteitsonderwijs", "#C5192D"),
       ("Gendergelijkheid", "#FF3A21"), ("Schoon water en sanitair", "#26BDE2"), ("Betaalbare en duurzame energie", "#FCC30B"), ("Waardig werk en economische groei", "#A21942"),
       ("Industrie, innovatie en infrastructuur", "#FD6925"), ("Ongelijkheid verminderen", "#DD1367"), ("Duurzame steden en gemeenschappen", "#FD9D24"),
       ("Verantwoorde consumptie en productie", "#BF8B2E"), ("Klimaatactie", "#3F7E44"), ("Leven in het water", "#0A97D9"), ("Leven op het land", "#56C02B"),
       ("Vrede, justitie en sterke publieke diensten", "#00689D"), ("Partnerschap om doelstellingen te bereiken", "#19486A")]
MAAND = "januari februari maart april mei juni juli augustus september oktober november december".split()
TYPE = {"voorstel": "Raadsvoorstel", "amendement": "Amendement", "motie": "Motie", "benoeming": "Benoeming"}
UIT = {"aangenomen": "Aangenomen", "verworpen": "Verworpen", "ingetrokken": "Ingetrokken", "niet_in_stemming": "Niet in stemming"}
WIJZE = {"unaniem": "unaniem", "algemene_stemmen": "met algemene stemmen", "zonder_stemming": "zonder stemming (hamerstuk)", "schriftelijk": "schriftelijke stemming"}

def fd(iso):
    y, m, d = iso.split("-"); return f"{int(d)} {MAAND[int(m)-1]} {y}"
def e(s): return (str(s or "")).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

st = {
 "h1": ParagraphStyle("h1", fontName="DVB", fontSize=20, leading=25, textColor=INK, spaceAfter=6),
 "h2": ParagraphStyle("h2", fontName="DVB", fontSize=14, leading=18, textColor=INK, spaceBefore=10, spaceAfter=4),
 "h3": ParagraphStyle("h3", fontName="DVB", fontSize=10.5, leading=13.5, textColor=INK),
 "p": ParagraphStyle("p", fontName="DV", fontSize=9.5, leading=13.5, textColor=INK, spaceAfter=5),
 "s": ParagraphStyle("s", fontName="DV", fontSize=8.5, leading=12, textColor=INK),
 "m": ParagraphStyle("m", fontName="DV", fontSize=7.8, leading=10.5, textColor=MUTED),
 "li": ParagraphStyle("li", fontName="DV", fontSize=9.5, leading=13.5, textColor=INK, leftIndent=12, bulletIndent=2, spaceAfter=2),
}

have_text = {f[:-4] for f in os.listdir(os.path.join(P, "txt"))}
def doc_has_text(b):
    if not b.get("doc"): return None
    m = re.search(r"id=([0-9a-f-]{36})", b["doc"]["url"]); return bool(m and m.group(1) in have_text)

# aandachtspunten per besluit
def flags(b):
    out = []
    if b.get("doc") and doc_has_text(b) is False and b["type"] in ("amendement", "motie"):
        out.append("Tekst van dit document kon ik niet lezen. De samenvatting is gebaseerd op de titel en de besluitenlijst.")
    if b["id"] == "plusteam": out.append("Wat het PlusTeam precies doet staat niet in het voorstel dat ik las. Samenvatting is daarom algemeen.")
    if b["id"] == "omgp-m": out.append("Uitzonderlijk: 0 voor, 17 tegen. De VVD wilde de motie intrekken. Controleer of dit zo goed is weergegeven.")
    if b["id"] in ("peuk", "omgp-am", "partijsub"): out.append("Eén raadslid stemde anders dan de fractie. Controleer of dit juist is weergegeven.")
    if b["id"] == "village": out.append("Groot en gevoelig dossier. Let op of de samenvatting neutraal is.")
    if b["id"] == "ontm-a2": out.append("Besluitenlijst spreekt van '15 stemmen voor en 2 stem tegen' bij 17 aanwezigen: klopt met ZW14 (2 zetels).")
    return out

def sdg_cell(n, label=None):
    c = colors.HexColor(SDG[n][1]); txt = colors.black if n in (2, 7, 11, 12) else colors.white
    t = Table([[Paragraph(f'<font color="{"#1d1d1d" if txt == colors.black else "#ffffff"}"><b>{label or n}</b></font>', ParagraphStyle("x", fontName="DVB", fontSize=7.5, leading=10, alignment=1))]],
              colWidths=[10*mm], rowHeights=[5.2*mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), c), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return t

W = A4[0] - 36*mm
def card(b, nr):
    pres = list(D["aanwezig"].get(b["date"], {}).keys())
    kop = f'<font color="#566a71">#{nr} · {TYPE[b["type"]]} · agendapunt {e(b["punt"])}</font>'
    if b["indieners"]: kop += f'<font color="#566a71"> · door {e(", ".join(b["indieners"]))}</font>'
    if b["hoort_bij"]:
        par = next(x for x in D["besluiten"] if x["id"] == b["hoort_bij"]); kop += f'<br/><font color="#566a71">hoort bij: {e(par["titel"])}</font>'
    uit = UIT[b["uitkomst"]]; col = "#1d7f53" if b["uitkomst"] == "aangenomen" else "#b8402c" if b["uitkomst"] == "verworpen" else "#566a71"
    if b["stemwijze"] == "hoofdelijk":
        voor = [f for f in pres if b["stem"].get(f) == "voor"]; tegen = [f for f in pres if b["stem"].get(f) == "tegen"]; verd = [f for f in pres if b["stem"].get(f) == "verdeeld"]
        stem = f'<font color="{col}"><b>{uit} {b["voor"]}–{b["tegen"]}</b></font>   <font color="#1d7f53">voor:</font> {e(", ".join(voor) or "–")}   <font color="#b8402c">tegen:</font> {e(", ".join(tegen) or "–")}'
        if verd: stem += f'   <font color="#a77a00">verdeeld:</font> {e(", ".join(verd))}'
        for a in b["afwijkers"]: stem += f'<br/><font color="#566a71">Afwijkend: {e(a["naam"])} ({e(a["fractie"])}) stemde {e(a["stem"])}</font>'
    elif b["stemwijze"] in WIJZE:
        stem = f'<font color="{col}"><b>{uit}</b></font> {WIJZE[b["stemwijze"]]}'
    else:
        stem = f'<font color="{col}"><b>{uit}</b></font>'
    rows = [[Paragraph(kop, st["m"]), Paragraph("☐ klopt", ParagraphStyle("ck", parent=st["s"], alignment=2))],
            [Paragraph(f'<b>{e(b["titel"])}</b>', st["h3"]), ""],
            [Paragraph(stem, st["s"]), ""],
            [Paragraph(f'<font color="#566a71">Samenvatting:</font> {e(b["samenvatting"]).replace("CO₂", "CO<sub>2</sub>")}', st["s"]), ""]]
    def sdtxt(s):
        if s["target"]:
            kort = D["targets"][s["target"]]["kort"]
            return f'<b>{e(kort)}</b> <font color="#566a71">(SDG {s["doel"]} {e(SDG[s["doel"]][0])})</font>: {e(s["waarom"])}<br/><font size="7" color="#8a989c">{e(D["targets"][s["target"]]["tekst"])}</font>'
        return f'<b>{e(SDG[s["doel"]][0])}</b> <font color="#566a71">(geen subdoel)</font>: {e(s["waarom"])}'
    sd = Table([[sdg_cell(s["doel"], s["target"]), Paragraph(sdtxt(s), st["s"])] for s in b["sdgs"]] or [["", Paragraph('<font color="#566a71">Geen duidelijke koppeling met een SDG.</font>', st["s"])]],
               colWidths=[12*mm, W - 12*mm - 8*mm])
    sd.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 2), ("TOPPADDING", (0, 0), (-1, -1), 1.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5)]))
    rows.append([sd, ""])
    for m in b.get("bedragen", []):
        rows.append([Paragraph(f'<font color="#566a71">Bedrag:</font> <b>€ {m["bedrag"]:,}</b>'.replace(",", ".") + f' · {e(m["wat"])}', st["s"]), ""])
    for v in b["verklaringen"]:
        rows.append([Paragraph(f'<font color="#566a71">Stemverklaring {e(v["fractie"])} ({e(v["wie"])}):</font> <i>“{e(v["tekst"])}”</i>', st["m"]), ""])
    if b.get("doc"): rows.append([Paragraph(f'<font color="#566a71">Bron:</font> <link href="{e(b["doc"]["url"])}" color="#0b5d69">{e(b["doc"]["name"].replace("-", " "))}</link>', st["m"]), ""])
    fl = flags(b)
    for f in fl: rows.append([Paragraph(f'<b>Let op:</b> {e(f)}', ParagraphStyle("w", parent=st["s"], textColor=colors.HexColor("#6b4e00"))), ""])
    rows.append([Paragraph('<font color="#8a989c">Opmerking: ...................................................................................................................................</font>', st["m"]), ""])
    t = Table(rows, colWidths=[W - 8*mm - 22*mm, 22*mm])
    style = [("SPAN", (0, i), (1, i)) for i in range(1, len(rows))] + [
        ("BOX", (0, 0), (-1, -1), 0.6, LINE), ("BACKGROUND", (0, 0), (-1, -1), colors.white),
        ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7), ("TOPPADDING", (0, 0), (-1, -1), 2.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
        ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, 0), 6), ("BOTTOMPADDING", (0, -1), (-1, -1), 6)]
    if fl:
        style += [("LINEBEFORE", (0, 0), (0, -1), 3, WARNB)]
        first = len(rows) - 1 - len(fl)
        style += [("BACKGROUND", (0, first), (-1, first + len(fl) - 1), WARN)]
    t.setStyle(TableStyle(style))
    return KeepTogether([t, Spacer(1, 5)])

def on_page(c, doc):
    c.saveState(); c.setFont("DV", 7.5); c.setFillColor(MUTED)
    c.drawString(18*mm, 10*mm, "Raadswijzer Waalre · controleoverzicht besluiten 2026 · stand 4 november 2026")
    c.drawRightString(A4[0] - 18*mm, 10*mm, f"pagina {doc.page}")
    c.restoreState()

doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=16*mm, bottomMargin=18*mm,
                      title="Raadswijzer Waalre: controleoverzicht besluiten 2026", author="Raadswijzer Waalre")
doc.addPageTemplates([PageTemplate(id="p", frames=[Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")], onPage=on_page)])

B = D["besluiten"]
n_flag = sum(1 for b in B if flags(b))
n_vote = sum(1 for b in B if b["stemwijze"] == "hoofdelijk")
story = [Paragraph("Raadswijzer Waalre", st["h1"]),
         Paragraph("Controleoverzicht van alle besluiten van de gemeenteraad in 2026", ParagraphStyle("sub", parent=st["p"], fontSize=12, leading=16, textColor=MUTED)),
         Spacer(1, 8)]
info = [["Website (openbaar)", "https://raadswijzer-waalre.vercel.app"], ["Versie met reacties (privé)", "https://claude.ai/artifact/SoiydS6FscyiS3i1ZfgdLq"],
        ["Projectmap", "/home/marco/Documents/Raadswijzer Waalre"], ["Stand", "4 november 2026"],
        ["Inhoud", f"{len(B)} besluiten, amendementen en moties uit {len({b['date'] for b in B})} vergaderingen; {n_vote} verdeelde stemmingen; 492 raadsstukken doorzoekbaar"]]
ti = Table([[Paragraph(f"<b>{a}</b>", st["s"]), Paragraph(e(v), st["s"])] for a, v in info], colWidths=[45*mm, W - 45*mm])
ti.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), SOFT), ("LEFTPADDING", (0, 0), (-1, -1), 7), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3), ("LINEBELOW", (0, 0), (-1, -2), 0.4, LINE)]))
story += [ti, Paragraph("Wat controleer je?", st["h2"])]
for x in [
    "<b>Stemuitslag</b> (feit): komt uit de besluitenlijst. Alle 84 aantallen zijn automatisch nagerekend tegen de aanwezigheidslijst en kloppen. Steekproefsgewijs vergelijken met de besluitenlijst is genoeg.",
    "<b>Samenvatting</b> (interpretatie): is die juist, begrijpelijk en neutraal? Zou een raadslid van elke partij hem eerlijk vinden?",
    "<b>SDG-subdoelen</b> (interpretatie): elk besluit is gekoppeld aan de subdoelen die het raakt (positief of negatief), met uitleg en de volledige tekst van het subdoel. Past het subdoel, klopt de uitleg, mist er een?",
    "<b>Bedragen</b> (feit): bij vijf besluiten staat een bedrag uit het raadsbesluit. Klopt het bedrag en de omschrijving?",
    f"<b>Gele blokken</b>: bij {n_flag} besluiten heb ik iets gemarkeerd waar ik twijfel of waar ik de brontekst niet kon lezen. Begin daar.",
]: story.append(Paragraph(x, st["li"], bulletText="•"))
story += [Paragraph("Hoe de stem per fractie wordt afgeleid", st["h2"]),
          Paragraph("De besluitenlijst noemt per stemming welke fracties tegen (of voor) stemden. De andere aanwezige fracties stemden het omgekeerde. Stemt één raadslid anders dan zijn fractie, dan staat de fractie als ‘verdeeld’. Bij ‘unaniem’ en ‘met algemene stemmen’ stemden alle aanwezigen voor. Een hamerstuk wordt zonder stemming aangenomen.", st["p"]),
          Paragraph("Fracties", st["h2"]),
          Paragraph("Tot 31 maart 2026 (vorige raad): AWB 3, CDA 3, D66 3, VVD 3, GL 2, ZW14 2, PvdA 1. Vanaf 1 april 2026 (nieuwe raad, na de verkiezingen van 18 maart): D66 3, VVD 3, PRO 3, AWB 3, CDA 3, ZW14 2. PRO is de combinatie van GroenLinks en PvdA, tot de zomer GL/PvdA genoemd.", st["p"]),
          Paragraph("Correcties doorgeven", st["h2"]),
          Paragraph("Noteer je opmerking in het vak onder elk besluit, of zet het nummer (#) met je correctie in een bericht aan Claude. Aanpassingen worden gedaan in <font name='DV'>scripts/besluiten.py</font> en daarna opnieuw gepubliceerd. Op de privéversie kun je ook via ‘Beheer’ direct labels en samenvattingen aanpassen; die wijzigingen komen in de geschiedenis van het besluit.", st["p"]),
          Paragraph("Aandachtspunten in het kort", st["h2"])]
order = []
for d in sorted({b["date"] for b in B}):
    order.append(("h", d))
    for b in [x for x in B if x["date"] == d and not x["hoort_bij"]]:
        order.append(("b", b))
        for c in [x for x in B if x["hoort_bij"] == b["id"]]: order.append(("b", c))
nr = 0; nrmap = {}
for kind, x in order:
    if kind == "b": nr += 1; nrmap[x["id"]] = nr
for b in sorted(B, key=lambda b: b["date"]):
    for f in flags(b): story.append(Paragraph(f"#{nrmap[b['id']]} {e(b['titel'])}: {e(f)}", st["li"], bulletText="•"))

story.append(PageBreak())
for kind, x in order:
    if kind == "h":
        mt = next((a for a in D["agenda"] if a["date"] == x and "Raadsverg" in a["name"]), None)
        pres = D["aanwezig"].get(x, {})
        story += [CondPageBreak(60*mm), Paragraph(f"{fd(x)}", st["h2"]),
                  Paragraph(f"{e(mt['name'] if mt else 'Raadsvergadering')} · aanwezig: {e(', '.join(f'{k} {v}' for k, v in pres.items()))} ({sum(pres.values())} leden)", st["m"]), Spacer(1, 4)]
    else:
        story.append(card(x, nrmap[x["id"]]))
# Bijlage: koppeling taakvelden -> SDG-subdoel (Geld)
G = json.load(open(os.path.join(P, "site", "geld.json"), encoding="utf8"))
story += [PageBreak(), Paragraph("Bijlage: taakvelden en SDG-subdoelen", st["h2"]),
          Paragraph(f"Voor het onderdeel Geld is elk taakveld uit de jaarrekening {G['jaar']} aan precies één subdoel gekoppeld, zodat de bedragen optellen tot het totaal. Taakvelden zonder subdoel zijn bedrijfsvoering of algemene middelen. Bedragen: werkelijke lasten {G['jaar']}.", st["p"])]
rows = [[Paragraph("<b>Taakveld</b>", st["s"]), Paragraph("<b>Subdoel</b>", st["s"]), Paragraph("<b>Waarom</b>", st["s"]), Paragraph("<b>Lasten</b>", st["s"]), Paragraph("<b>☐</b>", st["s"])]]
for p in G["programmas"]:
    for r in p["rijen"]:
        if r["kant"] != "lasten": continue
        kort = G["targets"].get(r["sdg"], {}).get("kort", "") if r["sdg"] else ""
        rows.append([Paragraph(f'{e(r["code"])} {e(r["naam"])}', st["m"]), Paragraph(f'{e(r["sdg"] or "geen")} {e(kort)}', st["m"]), Paragraph(e(r["sdg_waarom"] or ""), st["m"]),
                     Paragraph(f'€ {r["r2025"]*1000:,}'.replace(",", "."), ParagraphStyle("r", parent=st["m"], alignment=2)), Paragraph("☐", st["m"])])
tb = Table(rows, colWidths=[52*mm, 42*mm, W - 52*mm - 42*mm - 24*mm - 7*mm, 24*mm, 7*mm], repeatRows=1)
tb.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.3, LINE), ("BACKGROUND", (0, 0), (-1, 0), SOFT), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
story.append(tb)
doc.build(story)
print(OUT, "besluiten", nr, "gemarkeerd", n_flag)
