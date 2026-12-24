# Handmatig samengestelde besluitenset 2026, op basis van de besluitenlijsten.
# Velden: id, date, punt, type (voorstel|amendement|motie|benoeming), titel, indieners,
# uitkomst (aangenomen|verworpen|ingetrokken|niet_in_stemming), stemwijze
# (hoofdelijk|unaniem|algemene_stemmen|zonder_stemming|schriftelijk),
# voor/tegen (aantallen), fr_voor / fr_tegen (fracties zoals in de besluitenlijst genoemd),
# afwijkers [(naam, fractie, 'voor'|'tegen')], hoort_bij (id van voorstel),
# samenvatting, doc (regex op documentnaam), verklaringen [(fractie, wie, tekst)]

OUD = {"AWB": 3, "CDA": 3, "D66": 3, "VVD": 3, "GL": 2, "ZW14": 2, "PvdA": 1}
NIEUW = {"D66": 3, "VVD": 3, "PRO": 3, "AWB": 3, "CDA": 3, "ZW14": 2}

AANWEZIG = {
    "2026-02-03": {"AWB": 3, "CDA": 3, "D66": 3, "VVD": 2, "GL": 1, "ZW14": 2, "PvdA": 1},
    "2026-03-10": {"AWB": 3, "CDA": 3, "D66": 2, "VVD": 3, "GL": 2, "ZW14": 1, "PvdA": 1},
    "2026-03-31": {"AWB": 3, "CDA": 3, "D66": 2, "VVD": 3, "GL": 1, "ZW14": 1, "PvdA": 1},
    "2026-04-01": {"D66": 3, "VVD": 3, "PRO": 3, "AWB": 3, "CDA": 3, "ZW14": 2},
    "2026-05-07": {"D66": 2, "VVD": 3, "PRO": 2, "AWB": 3, "CDA": 2, "ZW14": 2},
    "2026-06-09": {"D66": 3, "VVD": 3, "PRO": 3, "AWB": 2, "CDA": 3, "ZW14": 2},
    "2026-07-07": {"D66": 3, "VVD": 2, "PRO": 3, "AWB": 3, "CDA": 3, "ZW14": 2},
    "2026-09-15": {"D66": 2, "VVD": 3, "PRO": 3, "AWB": 3, "CDA": 2, "ZW14": 2},
    "2026-10-13": {"D66": 3, "VVD": 3, "PRO": 3, "AWB": 3, "CDA": 3, "ZW14": 2},
    "2026-11-05": {"D66": 2, "VVD": 3, "PRO": 3, "AWB": 3, "CDA": 3, "ZW14": 2},
}

B = []
def b(**k):
    k.setdefault("indieners", []); k.setdefault("fr_voor", []); k.setdefault("fr_tegen", [])
    k.setdefault("afwijkers", []); k.setdefault("verklaringen", []); k.setdefault("hoort_bij", None)
    k.setdefault("doc", None); k.setdefault("sdgs", []); k.setdefault("voor", None); k.setdefault("tegen", None)
    B.append(k)

# ───────────── 3 februari 2026 ─────────────
d = "2026-02-03"
b(id="ekz-am1", date=d, punt="7", type="amendement", titel="Verkeersontsluiting Ekenrooi-Zuid",
  indieners=["VVD", "ZW14"], uitkomst="verworpen", stemwijze="hoofdelijk", voor=7, tegen=8,
  fr_voor=["AWB", "VVD", "ZW14"], hoort_bij="ekz",
  samenvatting="VVD en ZW14 wilden de mogelijkheid openhouden om later een extra weg aan te leggen om de nieuwe wijk Ekenrooi-Zuid te ontsluiten. Tegenstanders wilden geen nieuwe weg door het Aalsterbos.",
  doc=r"^2026-02-03-Bijlage-1-Amendement",
  verklaringen=[("GL", "mevrouw Schmidt", "GL stemt tegen dit amendement omdat we nu en ook in de toekomst niet zullen instemmen met een nieuwe weg door een natuurgebied."),
                ("D66", "de heer Schoots", "Een onnodige weg dwars door een natuurgebied het Aalsterbos is voor ons onbespreekbaar."),
                ("CDA", "mevrouw Rigterink", "Wij blijven de effecten van deze nieuwe wijk op het verkeer en de veiligheid in Ekenrooi in de gaten houden. Indien in de toekomst blijkt dat de nieuwe weg nodig is kan de raad dit altijd nog mogelijk maken."),
                ("AWB", "de heer Claessen", "De fractie AWB stemt voor het amendement omdat we de mogelijkheid willen openhouden voor de aanleg van een dan gewenste alternatieve ontsluiting.")])
b(id="ekz", date=d, punt="7", type="voorstel", titel="Stedenbouwkundige visie Ekenrooi-Zuid",
  uitkomst="aangenomen", stemwijze="hoofdelijk", voor=8, tegen=7, fr_tegen=["AWB", "VVD", "ZW14"],
  samenvatting="De raad legt vast hoe de nieuwe woonwijk Ekenrooi-Zuid eruit moet komen te zien. Het college werkt dit verder uit in een stedenbouwkundig plan, samen met inwoners in een ontwikkelwerkgroep.",
  doc=r"Raadsvoorstel-gebiedsvisie-Ekenrooi-Zuid",
  verklaringen=[("VVD", "de heer Damen", "Ekenrooi Zuid is een mooi bouwplan maar het heeft een omissie met betrekking tot de verkeersontsluiting die voor de VVD zwaarwegend is."),
                ("D66", "de heer Schoots", "De fractie D66 gaat akkoord met de stedenbouwkundige visie alhoewel wij onvoldoende inzicht hebben in de grondexploitatie."),
                ("CDA", "mevrouw Rigterink", "CDA Waalre kan instemmen met de stedenbouwkundige visie maar blijft aandacht houden voor de leefbaarheid en veiligheid van heel Ekenrooi."),
                ("ZW14", "mevrouw Zevenhek", "Door niet in dit voorstel te borgen dat er een mogelijke ontsluiting buitenom aangelegd kan worden ontneem je inwoner een mogelijkheid om in de toekomst als het verkeer veel meer toeneemt, een leefbaar Ekenrooi te houden."),
                ("AWB", "de heer Claessen", "De fractie AWB stemt, ondanks het feit dat zij zich geheel kunnen vinden in de bouwplannen in Ekenrooi-Zuid, tegen het voorstel. Een adequate ontsluiting voor deze nieuwbouwwijk ontbreekt.")])
b(id="hoev", date=d, punt="8", type="voorstel", titel="Woningbouw Hoevenakkers: coördinatieregeling en overeenkomst met Wooninc.",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De raad geeft positief advies om de procedures voor het omgevingsplan en de vergunning voor de Hoevenakkers te bundelen, en neemt kennis van de afspraken met woningcorporatie Wooninc.",
  doc=r"Raadsvoorstel-De-Hoevenakkers")
b(id="hoev-m", date=d, punt="8", type="motie", titel="Meer bouwen Hoevenakkers",
  indieners=["D66", "PvdA"], uitkomst="verworpen", stemwijze="hoofdelijk", voor=7, tegen=8,
  fr_tegen=["AWB", "CDA", "ZW14"], hoort_bij="hoev",
  samenvatting="D66 en PvdA vroegen het college om op de Hoevenakkers meer woningen te bouwen dan nu gepland.",
  doc=r"^2026-02-03-Bijlage-2-Motie",
  verklaringen=[("ZW14", "mevrouw Zevenhek", "ZW14 hecht waarde aan een goed participatieproces, de verwachtingen die daar gewekt zijn en de duidelijkheid die daar gegeven is.")])
b(id="noord-am", date=d, punt="9", type="amendement", titel="Begrenzing omgevingsvisie noordrand Waalre",
  indieners=["AWB"], uitkomst="aangenomen", stemwijze="hoofdelijk", voor=11, tegen=4,
  fr_tegen=["GL", "ZW14", "PvdA"], hoort_bij="noord",
  samenvatting="AWB wilde het gebied van de omgevingsvisie voor de noordrand verkleinen, zodat het gelijk loopt met de grens van bedrijventerrein Ekenrooi-Noord.",
  doc=r"^2026-02-03-Bijlage-3-Amendement")
b(id="noord", date=d, punt="9", type="voorstel", titel="Startnotitie en participatieplan omgevingsvisie noordrand",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De raad stelt vast hoe de toekomstvisie voor de noordrand van Waalre (bij de High Tech Campus) wordt gemaakt en hoe inwoners daarbij betrokken worden.",
  doc=r"Raadsvoorstel.*[Nn]oordrand")
b(id="noord-m1", date=d, punt="9", type="motie", titel="Geen spijt van No-regret (Waalre-noord)",
  indieners=["VVD"], uitkomst="ingetrokken", stemwijze="ingetrokken", hoort_bij="noord",
  samenvatting="Ingetrokken nadat het college toezegde de raad met een informatiebrief bij te praten over het vervolg rond de HTC Village.", doc=r"^2026-02-03-Bijlage-4-Motie")
b(id="noord-m2", date=d, punt="9", type="motie", titel="Voorrang eigen inwoners bij woningen High Tech Campus",
  indieners=["AWB"], uitkomst="verworpen", stemwijze="hoofdelijk", voor=3, tegen=12, fr_voor=["AWB"], hoort_bij="noord",
  samenvatting="AWB wilde dat inwoners van Waalre voorrang krijgen op de nieuwe woningen bij de High Tech Campus.",
  doc=r"^2026-02-03-Bijlage-5-Motie",
  verklaringen=[("GL", "mevrouw Schmidt", "Wij stemmen tegen deze motie omdat we vinden dat ook bijvoorbeeld de verpleegkundige die nu in Eindhoven woont maar in Waalre komt werken of de docent een woning kan vinden op de High Tech Campus."),
                ("ZW14", "mevrouw Zevenhek", "ZW14 stemt tegen deze motie omdat er ook Waalrese jongeren zijn die elders zijn gaan wonen en herhaaldelijk is uitgelegd dat niet uitvoerbaar is.")])
b(id="noord-m3", date=d, punt="9", type="motie", titel="Tweede oost-westverbinding",
  indieners=["AWB"], uitkomst="verworpen", stemwijze="hoofdelijk", voor=3, tegen=12, fr_voor=["AWB"], hoort_bij="noord",
  samenvatting="AWB vroeg om een onderzoek naar een tweede oost-westverbinding voor verkeer.",
  doc=r"^2026-02-03-Bijlage-6-Motie",
  verklaringen=[("VVD", "de heer Damen", "Alhoewel wij van mening zijn dat de mogelijke ontwikkeling op de High Tech Campus (HTC) Village aanleiding kan zijn voor een nieuw onderzoek naar verbinden zullen wij op dit moment tegen stemmen. Dit lijkt eerder iets voor een vervolgtraject.")])
b(id="noord-m4", date=d, punt="9", type="motie", titel="Ruimte voor de fiets in de noordrand",
  indieners=["D66", "GL", "PvdA"], uitkomst="aangenomen", stemwijze="hoofdelijk", voor=12, tegen=3, fr_tegen=["AWB"], hoort_bij="noord",
  samenvatting="Het college moet in de plannen voor de noordrand goede fietsverbindingen meenemen.",
  doc=r"^2026-02-03-Bijlage-7-Motie",
  verklaringen=[("AWB", "de heer Claessen", "De fractie AWB stemt tegen deze motie omdat wij dit een overbodige motie vinden.")])
b(id="rvo-am", date=d, punt="10", type="amendement", titel="Commissie geloofsbrieven", indieners=["AWB"],
  uitkomst="aangenomen", stemwijze="unaniem", hoort_bij="rvo",
  samenvatting="Aanpassing van het nieuwe reglement van orde over de commissie die de geloofsbrieven van nieuwe raadsleden onderzoekt.", doc=r"^2026-02-03-Bijlage-8-Amendement")
b(id="rvo", date=d, punt="10", type="voorstel", titel="Nieuw Reglement van Orde gemeenteraad 2026",
  uitkomst="aangenomen", stemwijze="hoofdelijk", voor=12, tegen=3, fr_tegen=["AWB"],
  samenvatting="De raad stelt nieuwe spelregels vast voor zijn eigen vergaderingen en werkwijze. Het reglement uit 2017 vervalt.", doc=r"Raadsvoorstel.*[Rr]eglement",
  verklaringen=[("AWB", "de heer Claessen", "De fractie AWB stemt tegen dit voorstel omdat wij het instellen en bemensen van de commissie onderzoek geloofsbrieven voor de termijn van 4 jaren in strijd achten met de geest en de strekking van de Gemeentewet.")])
b(id="laden", date=d, punt="11", type="motie", titel="Betaalbaar én toekomstgericht laden in Waalre",
  indieners=["D66", "PvdA"], uitkomst="ingetrokken", stemwijze="ingetrokken",
  samenvatting="Openbaar laden kost in Waalre €0,63 per kWh, veel meer dan in bijna alle buurgemeenten. D66 en PvdA vroegen het college te onderzoeken of Waalre kan aansluiten bij de provinciale concessie voor laadpalen, met lagere tarieven en een actieve uitrol. De motie werd later ingetrokken; de besluitenlijst noemt geen reden.",
  doc=r"^2026-02-03-Bijlage-9-Motie")

# ───────────── 10 maart 2026 ─────────────
d = "2026-03-10"
b(id="wn3-am", date=d, punt="7", type="amendement", titel="Informatie over financiële risico's Waalre-noord fase 3",
  indieners=["AWB"], uitkomst="verworpen", stemwijze="hoofdelijk", voor=7, tegen=8, fr_tegen=["CDA", "VVD", "GL"], hoort_bij="wn3",
  samenvatting="AWB wilde dat het college de raad extra informeert over de financiële risico's van de grondaankopen voor Waalre-noord fase 3.", doc=r"^2026-03-10-Bijlage-1-Amendement",
  verklaringen=[("VVD", "de heer Damen", "Wat ons betreft is de rapportage over de financiële risico's afdoende geborgd binnen de reguliere planning en control cyclus.")])
b(id="wn3", date=d, punt="7", type="voorstel", titel="Grondaankoop en grondexploitatie Waalre-noord fase 3",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De gemeente koopt actief grond in Waalre-noord voor fase 3 van de woningbouw. Daarvoor is €11,5 miljoen beschikbaar; de verwachte winst aan het eind is €1,0 miljoen.", doc=r"Raadsvoorstel.*[Ww]aalre-?[Nn]oord",
  verklaringen=[("D66", "de heer Schoots", "Wij stemmen voor dit voorstel omdat wij eigenlijk geen keuze hebben als het gaat over hoe belangrijk wij bouwen en het bouwen van voorzieningen vinden. Echter vinden wij de financiële risico's binnen deze grondexploitatie niet voldoende afgedekt.")])
b(id="wn3-m", date=d, punt="7", type="motie", titel="Een gezonde buffer voor Waalre-noord fase 3",
  indieners=["D66"], uitkomst="aangenomen", stemwijze="hoofdelijk", voor=9, tegen=6, fr_tegen=["CDA", "VVD"], hoort_bij="wn3",
  samenvatting="Het college moet proberen betere financiële afspraken te maken, zodat er een grotere buffer is voor tegenvallers.", doc=r"^2026-03-10-Bijlage-2-Motie",
  verklaringen=[("VVD", "de heer Damen", "Wij begrijpen de wens voor een hoger resultaat maar we zijn niet overtuigd dat dit realistisch is binnen de gestelde kaders.")])
b(id="pw-am", date=d, punt="8", type="amendement", titel="Neutrale formulering hulpvraag (art. 2.3.3)",
  indieners=["D66", "GL", "PvdA"], uitkomst="aangenomen", stemwijze="unaniem", hoort_bij="pw",
  samenvatting="Een tekstwijziging in de verordening, zodat de manier waarop een hulpvraag wordt beschreven neutraler is.", doc=r"^2026-03-10-Bijlage-3-Amendement")
b(id="pw", date=d, punt="8", type="voorstel", titel="Wijziging verordening Participatiewet, schuldhulp en inburgering",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De regels voor bijstand, inkomensvoorzieningen voor oudere werklozen, schuldhulpverlening en inburgering worden aangepast.",
  doc=r"Raadsvoorstel.*[Pp]articipatiewet")
b(id="vrbzo-am", date=d, punt="9", type="amendement", titel="Aanscherpen zienswijze beleidsplan Veiligheidsregio",
  indieners=["CDA", "D66"], uitkomst="aangenomen", stemwijze="unaniem", hoort_bij="vrbzo",
  samenvatting="De raad maakt zijn reactie op het beleidsplan van de Veiligheidsregio scherper.", doc=r"^2026-03-10-Bijlage-4-Amendement")
b(id="vrbzo", date=d, punt="9", type="voorstel", titel="Zienswijze beleidsplan 2027-2030 Veiligheidsregio Brabant-Zuidoost",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De raad geeft zijn reactie op de plannen van de brandweer en de rampenbestrijding in de regio voor 2027-2030.", doc=r"Raadsvoorstel.*VRBZO|Raadsvoorstel.*[Vv]eiligheidsregio")
b(id="fractie25", date=d, punt="10", type="voorstel", titel="Afrekening fractieondersteuning 2025",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De bedragen die fracties in 2025 kregen voor ondersteuning worden definitief vastgesteld.", doc=r"Raadsvoorstel.*[Ff]ractieondersteuning")
b(id="zorg", date=d, punt="11", type="motie", titel="Zorg om de zorg in Waalre",
  indieners=["ZW14", "AWB", "D66", "CDA", "VVD", "GL", "PvdA"], uitkomst="aangenomen", stemwijze="unaniem",
  samenvatting="Alle fracties samen vragen het college om actie op de verpleeghuiszorg in Waalre, na zorgen over de plannen van zorginstelling Oktober.", doc=r"^2026-03-10-Bijlage-5-Motie")

# ───────────── 31 maart en 1 april 2026 ─────────────
b(id="toelating", date="2026-03-31", punt="5", type="benoeming", titel="Toelating nieuwe raadsleden na de verkiezingen",
  uitkomst="aangenomen", stemwijze="zonder_stemming",
  samenvatting="Na de gemeenteraadsverkiezingen van maart 2026 worden 17 gekozen raadsleden toegelaten. De raad stelt vast dat de verkiezingen goed zijn verlopen.",
  doc=r"^2026-16-WE-Raadsvoorstel",)
b(id="koers", date="2026-04-01", punt="4", type="motie", titel="Inzetten gezamenlijke koers",
  indieners=["D66", "VVD", "PRO", "AWB", "CDA", "ZW14"], uitkomst="aangenomen", stemwijze="unaniem",
  samenvatting="Alle fracties van de nieuwe raad spreken af samen een koers voor de komende vier jaar uit te werken.", doc=r"^2026-04-01-Bijlage-1-Motie")

# ───────────── 7 mei 2026 ─────────────
d = "2026-05-07"
b(id="plusteam", date=d, punt="4.1", type="voorstel", titel="Opheffen Gemeenschappelijke Regeling PlusTeam 2022",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De samenwerking PlusTeam wordt niet langer als gemeenschappelijke regeling geregeld. Waalre maakt in plaats daarvan een overeenkomst met Geldrop-Mierlo.", doc=r"Raadsvoorstel.*PlusTeam")
b(id="mre27", date=d, punt="4.2", type="voorstel", titel="Zienswijze begroting 2027 Metropoolregio Eindhoven",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De raad reageert op de begroting van de Metropoolregio Eindhoven, het samenwerkingsverband van 21 gemeenten.", doc=r"Raadsvoorstel.*(MRE|[Mm]etropoolregio)")
b(id="odzob27", date=d, punt="4.3", type="voorstel", titel="Zienswijze begroting 2027 Omgevingsdienst Zuidoost-Brabant",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De raad reageert op de begroting van de omgevingsdienst, die vergunningen en milieutoezicht uitvoert.", doc=r"^2026-29-AB-Raadsvoorstel")
b(id="vrbzo27", date=d, punt="4.4", type="voorstel", titel="Zienswijze begroting 2027 Veiligheidsregio Brabant-Zuidoost",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De raad reageert op de begroting van de Veiligheidsregio en neemt de financiële gevolgen op in de eigen meerjarenbegroting.", doc=r"^2026-19-EM-Raadsvoorstel")
b(id="ggd27", date=d, punt="4.5", type="voorstel", titel="Zienswijze begroting 2027 GGD Brabant-Zuidoost",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De raad reageert op de begroting van de GGD. Een kleine tekstwijziging van D66 werd unaniem aangenomen.", doc=r"Raadsvoorstel.*GGD")
b(id="ergon27", date=d, punt="4.6", type="voorstel", titel="Zienswijze begroting 2027 Ergon (werkvoorziening)",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De raad reageert op de begroting van Ergon, dat werk biedt aan mensen met een afstand tot de arbeidsmarkt.", doc=r"Raadsvoorstel.*(GRWRE|ERGON|Ergon)")
b(id="jeugd27", date=d, punt="4.7", type="voorstel", titel="Zienswijze begroting 2027 Een 10 voor de Jeugd",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De raad reageert op de begroting van de regionale jeugdzorgsamenwerking. De bijdrage van Waalre voor 2026 stijgt met €4.741.", doc=r"Raadsvoorstel.*[Jj]eugd")

# ───────────── 9 juni 2026 ─────────────
d = "2026-06-09"
b(id="kader27", date=d, punt="3.2", type="voorstel", titel="Financiële uitgangspunten Kaderbrief 2027",
  uitkomst="aangenomen", stemwijze="zonder_stemming",
  samenvatting="De spelregels voor de begroting 2027: sluitend, realistisch, vrije reserves minimaal 110% van de risico's, een buffer van minimaal €5,25 miljoen en wettelijke taken eerst.", doc=r"Raadsvoorstel.*[Kk]aderbrief")
b(id="ggdvisie-am1", date=d, punt="4.1", type="amendement", titel="Zienswijze meerjarenbeleidsvisie GGD",
  indieners=["PRO", "AWB"], uitkomst="aangenomen", stemwijze="unaniem", hoort_bij="ggdvisie",
  samenvatting="Een aanvulling op de reactie van de raad op de langetermijnvisie van de GGD.", doc=r"^2026-06-09-Bijlage-1-Amendement")
b(id="ggdvisie-am2", date=d, punt="4.1", type="amendement", titel="Waardering voor heldere taal",
  indieners=["D66"], uitkomst="aangenomen", stemwijze="unaniem", hoort_bij="ggdvisie",
  samenvatting="De raad laat in zijn reactie weten dat hij de heldere taal van de GGD-visie waardeert.", doc=r"^2026-06-09-Bijlage-2-Amendement")
b(id="ggdvisie", date=d, punt="4.1", type="voorstel", titel="Zienswijze meerjarenbeleidsvisie 2026-2030 GGD",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De raad geeft zijn reactie op de plannen van de GGD voor de komende jaren.", doc=r"Raadsvoorstel.*[Mm]eerjarenbeleidsvisie")
b(id="peuk", date=d, punt="4.2", type="motie", titel="Hou het leuk met je peuk",
  indieners=["D66", "PRO"], uitkomst="aangenomen", stemwijze="hoofdelijk", voor=15, tegen=1,
  afwijkers=[("de heer Van Oosterom", "CDA", "tegen")],
  samenvatting="Het college ondertekent de campagne No Plastic Filter en start in 2026 een voorlichtingscampagne om peuken niet op straat te gooien.",
  doc=r"Hou-het-leuk-met-je-p")
b(id="raadsprog", date=d, punt="4.4", type="voorstel", titel="Raadsprogramma 2026-2030 'Thuis in een groeiende regio'",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De hele raad stelt samen het programma voor de komende vier jaar vast. Het college werkt het uit in een uitvoeringsprogramma met financiële doorrekening.",
  doc=r"[Rr]aadsprogramma")
b(id="wethouders", date=d, punt="4.5", type="benoeming", titel="Benoeming wethouders",
  uitkomst="aangenomen", stemwijze="schriftelijk",
  samenvatting="S. van de Goor, B. Habraken en F. Schoots worden benoemd tot wethouder (elk 1,0 fte). Schriftelijke stemming: 16 stemmen voor Van de Goor, 16 voor Schoots, 12 voor Habraken, 4 ongeldig.",
  doc=r"^2026-38-WE-Initiatief",)

# ───────────── 7 juli 2026 ─────────────
d = "2026-07-07"
b(id="turap", date=d, punt="3.2", type="voorstel", titel="Eerste tussenrapportage 2026",
  uitkomst="aangenomen", stemwijze="zonder_stemming",
  samenvatting="Bijstelling van de begroting 2026. Er komt een voorziening van €650.000 voor onderhoud van bruggen en andere civiele kunstwerken.", doc=r"Raadsvoorstel.*([Tt]urap|[Tt]ussenrapportage)")
b(id="jr25-am", date=d, punt="4.1", type="amendement", titel="Jaarrekening 2025: overschot later bestemmen",
  indieners=["AWB"], uitkomst="verworpen", stemwijze="hoofdelijk", voor=6, tegen=10, fr_voor=["AWB", "PRO"], hoort_bij="jr25",
  samenvatting="AWB wilde het overschot van €2,8 miljoen voorlopig in de algemene reserve zetten, maar bij de begroting 2027 opnieuw bekijken waaraan het besteed kan worden.", doc=r"Amendement-AWB-Jaarrekening",
  verklaringen=[("PRO", "mevrouw Wolters", "Dit betekent echter niet dat wij instemmen met de voorgestelde maatregelen, een tweede oost-west verbinding of een structurele verlaging van de Onroerendezaakbelasting (OZB).")])
b(id="jr25", date=d, punt="4.1", type="voorstel", titel="Jaarstukken 2025",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De jaarrekening 2025 sluit met een overschot van €2.848.000, dat naar de vrij besteedbare reserve gaat. €344.697 gaat naar een reserve voor landschappelijke kwaliteit.", doc=r"Raadsvoorstel.*[Jj]aarstukken")
b(id="jr25-m", date=d, punt="4.1", type="motie", titel="Incidentele uitgaven in begroting en beleidskeuzemenu",
  indieners=["CDA", "D66"], uitkomst="ingetrokken", stemwijze="ingetrokken", hoort_bij="jr25",
  samenvatting="Ingetrokken nadat het college toezegde bij het uitvoeringsprogramma een keuzemenu met structurele en eenmalige bestedingen te leveren.",)

# ───────────── 15 september 2026 ─────────────
d = "2026-09-15"
b(id="pumptrack", date=d, punt="3.2", type="voorstel", titel="Pumptrack aan de Ericalaan",
  uitkomst="aangenomen", stemwijze="zonder_stemming",
  samenvatting="Aan de Ericalaan komt een pumptrack (een golvende baan voor fietsen, steps en skates). Het krediet van €150.000 komt uit subsidie van de Regio Deal en bijdragen van anderen.", doc=r"Raadsvoorstel.*[Pp]umptrack",
  verklaringen=[("AWB", "de heer Claessen", "Ik stem voor het voorstel maar wens daarbij aangetekend te hebben dat ik mij niet kan vinden in de gegeven onderbouwing van de financiering.")])
b(id="rekenkamer", date=d, punt="3.3", type="voorstel", titel="Rekenkamerrapport 'Ruimte maken voor inwoners'",
  uitkomst="aangenomen", stemwijze="zonder_stemming",
  samenvatting="De raad neemt de aanbevelingen van de Rekenkamer over om inwoners beter te betrekken: de ambtelijke organisatie versterken en inwoners echt een rol geven.", doc=r"Raadsvoorstel.*[Rr]ekenkamer")
b(id="weconnect", date=d, punt="3.4", type="voorstel", titel="Statutenwijziging WeConnect (Kabel Exploitatie Waalre)",
  uitkomst="aangenomen", stemwijze="zonder_stemming",
  samenvatting="De raad keurt goed dat stichting WeConnect haar statuten wijzigt.", doc=r"Raadsvoorstel.*(WeConnect|[Kk]abel)")
vlg = "village"
for x in [
  dict(id="vlg-a12", titel="A12 Passende bouwhoogte toren", indieners=["D66"], uitkomst="ingetrokken", stemwijze="ingetrokken", samenvatting="Over de maximale hoogte van de toren in The Village. Ingetrokken.", doc=r"^2026-09-15-Bijlage-1-"),
  dict(id="vlg-a13", titel="A13 Groene verbindingen en gelijktijdige natuurontwikkeling", indieners=["D66", "PRO"], uitkomst="aangenomen", stemwijze="hoofdelijk", voor=10, tegen=5, fr_tegen=["AWB", "ZW14"], samenvatting="Natuur moet tegelijk met de woningen worden aangelegd, met groene verbindingen door het gebied.", doc=r"^2026-09-15-Bijlage-2-"),
  dict(id="vlg-a14", titel="A14 Woningen duurzaam en groen", indieners=["D66", "PRO"], uitkomst="ingetrokken", stemwijze="ingetrokken", samenvatting="Ingetrokken en daarna opnieuw ingediend als motie M8.", doc=r"^2026-09-15-Bijlage-3-"),
  dict(id="vlg-a16", titel="A16 Passende bouwhoogte middelhoogbouw", indieners=["D66"], uitkomst="ingetrokken", stemwijze="ingetrokken", samenvatting="Over de bouwhoogte van de middelhoge gebouwen. Ingetrokken.", doc=r"^2026-09-15-Bijlage-4-"),
  dict(id="vlg-a1", titel="A1 Te behalen resultaten", indieners=["CDA", "D66"], uitkomst="aangenomen", stemwijze="unaniem", samenvatting="Legt vast welke resultaten de ontwikkeling van The Village moet opleveren.", doc=r"^2026-09-15-Bijlage-5-"),
  dict(id="vlg-a2a", titel="A2A Aantal woningen", indieners=["CDA", "VVD"], uitkomst="aangenomen", stemwijze="hoofdelijk", voor=8, tegen=7, fr_voor=["VVD", "AWB", "CDA"], samenvatting="Past de stedenbouwkundige uitgangspunten aan voor het aantal woningen in The Village.", doc=r"^2026-09-15-Bijlage-6-"),
  dict(id="vlg-a2b", titel="A2B Hoogteaccent", indieners=["CDA", "D66"], uitkomst="niet_in_stemming", stemwijze="niet_in_stemming", samenvatting="Niet in stemming gebracht, omdat amendement A8 al was aangenomen en dit amendement uitsluit.", doc=r"^2026-09-15-Bijlage-7-"),
  dict(id="vlg-a2c", titel="A2C Stedenbouwkundige uitgangspunten", indieners=["CDA"], uitkomst="verworpen", stemwijze="hoofdelijk", voor=5, tegen=10, fr_voor=["AWB", "CDA"], samenvatting="Een andere aanpassing van de stedenbouwkundige uitgangspunten van The Village.", doc=r"^2026-09-15-Bijlage-8-"),
  dict(id="vlg-a4", titel="A4 Duurzaam bouwen", indieners=["CDA", "AWB"], uitkomst="aangenomen", stemwijze="unaniem", samenvatting="De woningen in The Village moeten duurzaam gebouwd worden.", doc=r"^2026-09-15-Bijlage-9-"),
  dict(id="vlg-a5", titel="A5 Mobiliteit", indieners=["CDA"], uitkomst="ingetrokken", stemwijze="ingetrokken", samenvatting="Over verkeer en vervoer rond The Village. Ingetrokken.", doc=r"^2026-09-15-Bijlage-10-"),
  dict(id="vlg-a6", titel="A6 Leefbaarheid, veiligheid en gezondheid", indieners=["CDA"], uitkomst="aangenomen", stemwijze="hoofdelijk", voor=10, tegen=5, fr_tegen=["D66", "PRO"], samenvatting="Extra eisen voor leefbaarheid, veiligheid en gezondheid in de nieuwe wijk.", doc=r"^2026-09-15-Bijlage-11-"),
  dict(id="vlg-a7", titel="A7 Onderbouwing stedenbouwkundig plan", indieners=["CDA", "VVD"], uitkomst="verworpen", stemwijze="hoofdelijk", voor=7, tegen=8, fr_voor=["VVD", "CDA", "ZW14"], samenvatting="Vraagt om een betere onderbouwing van het stedenbouwkundige plan.", doc=r"^2026-09-15-Bijlage-12-"),
  dict(id="vlg-a17", titel="A17 Geen onvoorziene rekening", indieners=["VVD"], uitkomst="aangenomen", stemwijze="hoofdelijk", voor=10, tegen=5, fr_tegen=["D66", "PRO"], samenvatting="De gemeente mag niet onverwacht voor extra kosten van The Village opdraaien.", doc=r"^2026-09-15-Bijlage-13-"),
  dict(id="vlg-a8", titel="A8 Bouwhoogte woningen", indieners=["AWB"], uitkomst="aangenomen", stemwijze="hoofdelijk", voor=8, tegen=7, fr_tegen=["D66", "PRO", "CDA"], samenvatting="Beperkt de bouwhoogte van de woningen in The Village.", doc=r"^2026-09-15-Bijlage-14-",
       verklaringen=[("PRO", "mevrouw Schmidt", "De fractie PRO gaat tegen dit amendement stemmen omdat wij ons zorgen maken over de realiseerbaarheid van het plan als we teveel beperkte kaders opstellen.")]),
  dict(id="vlg-a11", titel="A11 Toewijzing woningen", indieners=["AWB"], uitkomst="verworpen", stemwijze="hoofdelijk", voor=3, tegen=12, fr_voor=["AWB"], samenvatting="Over regels voor wie de nieuwe woningen krijgt.", doc=r"^2026-09-15-Bijlage-15-"),
  dict(id="vlg-a10", titel="A10 Sociale huurwoningen", indieners=["AWB"], uitkomst="verworpen", stemwijze="hoofdelijk", voor=5, tegen=10, fr_voor=["AWB", "CDA"], samenvatting="Over het aandeel sociale huurwoningen in The Village.", doc=r"^2026-09-15-Bijlage-16-"),
  dict(id="vlg-a16a", titel="A16A Passende bouwhoogte middelhoogbouw", indieners=["AWB"], uitkomst="aangenomen", stemwijze="hoofdelijk", voor=8, tegen=7, fr_tegen=["D66", "PRO", "CDA"], samenvatting="Beperkt de bouwhoogte van de middelhoge gebouwen.", doc=r"^2026-09-15-Bijlage-17-"),
]:
    b(date=d, punt="4.1", type="amendement", hoort_bij=vlg, **x)
b(id=vlg, date=d, punt="4.1", type="voorstel", titel="Startnotitie The Village (woningbouw op de High Tech Campus)",
  uitkomst="aangenomen", stemwijze="hoofdelijk", voor=13, tegen=2, fr_tegen=["D66"],
  samenvatting="Een deel van de uitbreidingsruimte van de High Tech Campus op Waalres grondgebied wordt ingezet voor woningbouw, in afwijking van de Omgevingsvisie 2040. De raad stelt de kaders vast, met alle aangenomen amendementen.",
  doc=r"Raadsvoorstel-The-Village",
  verklaringen=[("PRO", "mevrouw Schmidt", "Wij stemmen voor het gewijzigde besluit ondanks het feit dat er flinke beperkingen zijn op de hoogte van de gebouwen wat volgens ons tot minder ruimte voor natuur en ontmoeting gaan leiden."),
                ("D66", "de heer Julicher", "Wij zijn voor woningbouw op deze plek maar stemmen tegen dit voorstel omdat we bang zijn dat de kaders te dichtgetimmerd zijn en daarmee ook te weinig ruimte laat voor een haalbaar realistisch plan.")])
for x in [
  dict(id="vlg-m7", titel="M7 Verwarring met de wijknaam voorkomen", indieners=["ZW14"], uitkomst="aangenomen", stemwijze="unaniem", samenvatting="Voorkomen dat de naam van de nieuwe wijk verward wordt met een bestaande wijknaam.", doc=r"^2026-09-15-Bijlage-18-"),
  dict(id="vlg-m5", titel="M5 Evaluatie na realisatie", indieners=["CDA"], uitkomst="ingetrokken", stemwijze="ingetrokken", samenvatting="Vroeg om een evaluatie nadat The Village is gebouwd. Ingetrokken.", doc=r"^2026-09-15-Bijlage-19-"),
  dict(id="vlg-m4", titel="M4 Maak sociale huurwoningen echt sociaal", indieners=["PRO", "D66"], uitkomst="aangenomen", stemwijze="hoofdelijk", voor=8, tegen=7, fr_tegen=["AWB", "CDA", "ZW14"], samenvatting="Sociale huurwoningen in The Village moeten echt betaalbaar zijn voor mensen met een laag inkomen.", doc=r"^2026-09-15-Bijlage-20-"),
  dict(id="vlg-m3", titel="M3 Woningbouwprogramma", indieners=["VVD"], uitkomst="verworpen", stemwijze="hoofdelijk", voor=5, tegen=10, fr_voor=["VVD", "ZW14"], samenvatting="Over de verdeling van woningtypes in The Village.", doc=r"^2026-09-15-Bijlage-21-"),
  dict(id="vlg-m2", titel="M2 Huisvestingsverordening", indieners=["AWB"], uitkomst="verworpen", stemwijze="hoofdelijk", voor=3, tegen=12, fr_voor=["AWB"], samenvatting="Vroeg om regels via een huisvestingsverordening voor de toewijzing van woningen.", doc=r"^2026-09-15-Bijlage-22-"),
  dict(id="vlg-m1", titel="M1 Sociale impact", indieners=["AWB", "D66"], uitkomst="aangenomen", stemwijze="unaniem", samenvatting="Het college moet aandacht geven aan de sociale gevolgen van The Village voor Waalre.", doc=r"^2026-09-15-Bijlage-23-"),
  dict(id="vlg-m8", titel="M8 Woningen duurzaam en groen", indieners=["D66", "PRO"], uitkomst="aangenomen", stemwijze="hoofdelijk", voor=12, tegen=3, fr_tegen=["AWB"], samenvatting="De woningen in The Village moeten duurzaam en groen worden gebouwd.", doc=r"^2026-09-15-Bijlage-24-"),
]:
    b(date=d, punt="4.1", type="motie", hoort_bij=vlg, **x)
b(id="werkgroep", date=d, punt="4.2", type="voorstel", titel="Werkgroep beeldvorming sociaal domein",
  uitkomst="aangenomen", stemwijze="schriftelijk",
  samenvatting="De raad richt een werkgroep op met één lid per fractie, om zich beter te verdiepen in zorg, jeugd en welzijn (het sociaal domein).", doc=r"Raadsvoorstel.*[Ww]erkgroep")

# ───────────── 13 oktober 2026 ─────────────
d = "2026-10-13"
b(id="sport", date=d, punt="3.2", type="voorstel", titel="Visie Sporten, Bewegen en Spelen 2026-2036",
  uitkomst="aangenomen", stemwijze="zonder_stemming",
  samenvatting="Een plan voor de komende tien jaar voor sport, bewegen en spelen in Waalre. De extra projecten en het geld daarvoor komen in het Uitvoeringsprogramma 2026-2030.", doc=r"Raadsvoorstel.*[Ss]port")
b(id="kcr2", date=d, punt="3.3", type="voorstel", titel="Deelname aan stichting Knooppunt Coördinatie Regio's-Rijk (KCR2)",
  uitkomst="aangenomen", stemwijze="zonder_stemming",
  samenvatting="De raad heeft geen bezwaar tegen deelname van de gemeente aan een stichting die de samenwerking tussen regio's en het Rijk coördineert.", doc=r"Raadsvoorstel.*KCR")
b(id="veiligplan", date=d, punt="3.4", type="voorstel", titel="Verlenging Regionaal Veiligheidsplan Oost-Brabant 2027-2028",
  uitkomst="aangenomen", stemwijze="zonder_stemming",
  samenvatting="Het regionale veiligheidsplan van politie, justitie en gemeenten wordt met twee jaar verlengd. De raad heeft geen bezwaren.", doc=r"Raadsvoorstel.*[Vv]eiligheidsplan")
b(id="ontm-a1", date=d, punt="4.1", type="amendement", titel="A1 De kracht van ontmoeten", indieners=["CDA", "D66"],
  uitkomst="aangenomen", stemwijze="unaniem", hoort_bij="ontm",
  samenvatting="Een aanvulling op de startnotitie over het belang van plekken waar inwoners elkaar ontmoeten.", doc=r"^2026-10-13-Bijlage-1-")
b(id="ontm-a2", date=d, punt="4.1", type="amendement", titel="A2 Iedereen in beeld", indieners=["CDA"],
  uitkomst="aangenomen", stemwijze="hoofdelijk", voor=15, tegen=2, fr_tegen=["ZW14"], hoort_bij="ontm",
  samenvatting="De visie op ontmoeten moet rekening houden met alle groepen inwoners.", doc=r"^2026-10-13-Bijlage-2-")
b(id="ontm-a3", date=d, punt="4.1", type="amendement", titel="A3 Een positieve kijk op het advies van inwoners", indieners=["D66", "AWB"],
  uitkomst="aangenomen", stemwijze="unaniem", hoort_bij="ontm",
  samenvatting="Het advies van inwoners moet een positieve plek krijgen in de visie.", doc=r"^2026-10-13-Bijlage-3-")
b(id="ontm", date=d, punt="4.1", type="voorstel", titel="Startnotitie Visie op Ontmoeten in Waalre",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De raad legt vast hoe de gemeente een visie gaat maken op ontmoetingsplekken zoals buurthuizen en gemeenschapsruimtes.", doc=r"Raadsvoorstel.*[Oo]ntmoet")
b(id="ontm-m1", date=d, punt="4.1", type="motie", titel="M1 Acute knelpunten vragen om actie", indieners=["CDA"],
  uitkomst="ingetrokken", stemwijze="ingetrokken", hoort_bij="ontm",
  samenvatting="Ingetrokken nadat het college toezegde noodoplossingen voor ontmoetingsplekken direct op te pakken waar dat nodig is.", doc=r"^2026-10-13-Bijlage-4-")
b(id="omgp-am", date=d, punt="4.2", type="amendement", titel="Wijziging omgevingsplan (minder regels)", indieners=["VVD"],
  uitkomst="verworpen", stemwijze="hoofdelijk", voor=4, tegen=13, fr_voor=["VVD"], afwijkers=[("de heer Van Oosterom", "CDA", "voor")], hoort_bij="omgp",
  samenvatting="De VVD wilde het nieuwe omgevingsplan aanpassen om de regeldruk te verminderen.", doc=r"^2026-10-13-Bijlage-5-",
  verklaringen=[("CDA", "de heer Van Oosterom", "Ik steun vermindering van regeldruk en ben dus voor het amendement.")])
b(id="omgp", date=d, punt="4.2", type="voorstel", titel="Omgevingsplan Waalre, deelgebied 'Bebouwde kom'",
  uitkomst="aangenomen", stemwijze="hoofdelijk", voor=14, tegen=3, fr_tegen=["VVD"],
  samenvatting="Nieuwe regels voor bouwen en gebruik van grond in de bebouwde kom, onder de Omgevingswet. Ook regels voor de afvoer van hemelwater en nieuwe beeldkwaliteitsplannen.", doc=r"Raadsvoorstel.*([Oo]mgevingsplan|[Bb]ebouwde)")
b(id="omgp-m", date=d, punt="4.2", type="motie", titel="Omgevingsplan", indieners=["VVD"],
  uitkomst="verworpen", stemwijze="hoofdelijk", voor=0, tegen=17, fr_tegen=["D66", "VVD", "PRO", "AWB", "CDA", "ZW14"], hoort_bij="omgp",
  samenvatting="Motie van de VVD over het omgevingsplan. Met 17 stemmen tegen verworpen; de VVD liet aantekenen dat zij de motie na de stemming over het amendement had willen intrekken.", doc=r"^2026-10-13-Bijlage-6-")
b(id="ggdgr", date=d, punt="4.3", type="voorstel", titel="Wijziging Gemeenschappelijke Regeling GGD Brabant-Zuidoost",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De raad heeft geen bezwaren tegen het wijzigen van de afspraken waarmee gemeenten samen de GGD besturen.", doc=r"Raadsvoorstel.*GGD")
b(id="partijsub", date=d, punt="5.1", type="motie", titel="Eerlijke verdeling partijsubsidies", indieners=["D66", "ZW14"],
  uitkomst="aangenomen", stemwijze="hoofdelijk", voor=10, tegen=7, fr_tegen=["AWB", "CDA"], afwijkers=[("de heer Brugmans", "VVD", "tegen")],
  samenvatting="Gemeenten krijgen vanaf 2026 geld van het Rijk om lokale politieke partijen te subsidiëren. Het VNG-model verdeelt dat naar zetelaantal. De motie vraagt het college het bedrag gelijk te verdelen over alle gekozen partijen, zodat kleine partijen een gelijke basis hebben.", doc=r"^2026-10-13-Bijlage-7-")

# ───────────── 5 november 2026 (concept-besluitenlijst, vaststelling 8 december) ─────────────
d = "2026-11-05"
b(id="begr27-a1", date=d, punt="4.1", type="amendement", titel="A1 Noodzakelijkheden", indieners=["AWB"],
  uitkomst="verworpen", stemwijze="hoofdelijk", voor=3, tegen=13, fr_voor=["AWB"], hoort_bij="begr27",
  samenvatting="AWB vond dat de begroting zonder nieuw beleid moest zijn, omdat het college in januari 2027 een uitvoeringsprogramma voorlegt. Het amendement wilde alle ‘noodzakelijkheden’ (samen €1,74 miljoen) uit de begroting halen en meenemen bij het uitvoeringsprogramma, zodat de raad alle wensen tegelijk kan afwegen.", doc=r"^2026-11-05-Bijlage-1-")
b(id="begr27-a2", date=d, punt="4.1", type="amendement", titel="A2 Korte Termijn Maatregelenpakket 2 (KTM2)", indieners=["AWB"],
  uitkomst="verworpen", stemwijze="hoofdelijk", voor=3, tegen=13, fr_voor=["AWB"], hoort_bij="begr27",
  samenvatting="AWB vond dat de begroting zonder nieuw beleid moest zijn, omdat het college in januari 2027 een uitvoeringsprogramma voorlegt. Het amendement wilde de bijdrage aan regionale verkeersmaatregelen (KTM2) van €615.264 uit de begroting halen en meenemen bij het uitvoeringsprogramma, zodat de raad alle wensen tegelijk kan afwegen.", doc=r"^2026-11-05-Bijlage-2-")
b(id="begr27-a3", date=d, punt="4.1", type="amendement", titel="A3 Flexbudget vergunningen, toezicht en handhaving", indieners=["AWB"],
  uitkomst="verworpen", stemwijze="hoofdelijk", voor=3, tegen=13, fr_voor=["AWB"], hoort_bij="begr27",
  samenvatting="AWB vond dat de begroting zonder nieuw beleid moest zijn, omdat het college in januari 2027 een uitvoeringsprogramma voorlegt. Het amendement wilde het flexbudget voor tijdelijke inhuur bij vergunningen, toezicht, handhaving en veiligheid van €540.000 uit de begroting halen en meenemen bij het uitvoeringsprogramma, zodat de raad alle wensen tegelijk kan afwegen.", doc=r"^2026-11-05-Bijlage-3-")
b(id="begr27-a4", date=d, punt="4.1", type="amendement", titel="A4 Flexbudget algemeen", indieners=["AWB"],
  uitkomst="verworpen", stemwijze="hoofdelijk", voor=3, tegen=13, fr_voor=["AWB"], hoort_bij="begr27",
  samenvatting="AWB vond dat de begroting zonder nieuw beleid moest zijn, omdat het college in januari 2027 een uitvoeringsprogramma voorlegt. Het amendement wilde het flexbudget voor vervanging bij ziekte van €250.000 uit de begroting halen en meenemen bij het uitvoeringsprogramma, zodat de raad alle wensen tegelijk kan afwegen.", doc=r"^2026-11-05-Bijlage-4-")
b(id="begr27-a5", date=d, punt="4.1", type="amendement", titel="A5 Kleinschalig verblijf jeugd", indieners=["AWB"],
  uitkomst="verworpen", stemwijze="hoofdelijk", voor=3, tegen=13, fr_voor=["AWB"], hoort_bij="begr27",
  samenvatting="AWB vond dat de begroting zonder nieuw beleid moest zijn, omdat het college in januari 2027 een uitvoeringsprogramma voorlegt. Het amendement wilde het geld voor kleinschalig verblijf voor jeugd van €244.000 uit de begroting halen en meenemen bij het uitvoeringsprogramma, zodat de raad alle wensen tegelijk kan afwegen.", doc=r"^2026-11-05-Bijlage-5-")
b(id="begr27-a6", date=d, punt="4.1", type="amendement", titel="A6 Toezichthouder groen", indieners=["AWB"],
  uitkomst="verworpen", stemwijze="hoofdelijk", voor=3, tegen=13, fr_voor=["AWB"], hoort_bij="begr27",
  samenvatting="AWB vond dat de begroting zonder nieuw beleid moest zijn, omdat het college in januari 2027 een uitvoeringsprogramma voorlegt. Het amendement wilde het geld voor een toezichthouder groen van €50.000 uit de begroting halen en meenemen bij het uitvoeringsprogramma, zodat de raad alle wensen tegelijk kan afwegen.", doc=r"^2026-11-05-Bijlage-6-")
b(id="begr27-a7", date=d, punt="4.1", type="amendement", titel="A7 Herijking Integraal Huisvestingsplan scholen", indieners=["AWB"],
  uitkomst="verworpen", stemwijze="hoofdelijk", voor=3, tegen=13, fr_voor=["AWB"], hoort_bij="begr27",
  samenvatting="AWB vond dat de begroting zonder nieuw beleid moest zijn, omdat het college in januari 2027 een uitvoeringsprogramma voorlegt. Het amendement wilde het geld voor het herzien van het huisvestingsplan voor scholen (IHP) van €25.000 uit de begroting halen en meenemen bij het uitvoeringsprogramma, zodat de raad alle wensen tegelijk kan afwegen.", doc=r"^2026-11-05-Bijlage-7-")
b(id="begr27-a8", date=d, punt="4.1", type="amendement", titel="A8 Begeleiding aanbesteding BAG en WOZ", indieners=["AWB"],
  uitkomst="verworpen", stemwijze="hoofdelijk", voor=3, tegen=13, fr_voor=["AWB"], hoort_bij="begr27",
  samenvatting="AWB vond dat de begroting zonder nieuw beleid moest zijn, omdat het college in januari 2027 een uitvoeringsprogramma voorlegt. Het amendement wilde het geld voor begeleiding van de aanbesteding voor de gebouwenadministratie en WOZ-waardering van €10.000 uit de begroting halen en meenemen bij het uitvoeringsprogramma, zodat de raad alle wensen tegelijk kan afwegen.", doc=r"^2026-11-05-Bijlage-8-")
b(id="begr27-a9", date=d, punt="4.1", type="amendement", titel="A9 Correspondentie via MijnOverheid", indieners=["AWB"],
  uitkomst="verworpen", stemwijze="hoofdelijk", voor=7, tegen=9, fr_voor=["D66", "AWB", "ZW14"], hoort_bij="begr27",
  samenvatting="AWB wilde het geld om post van de gemeente via MijnOverheid te versturen (€6.600) uit de begroting halen en meenemen bij het uitvoeringsprogramma. D66 en ZW14 stemden mee; het amendement haalde het net niet.", doc=r"^2026-11-05-Bijlage-9-")
b(id="begr27-a10", date=d, punt="4.1", type="amendement", titel="A10 Indexering OZB", indieners=["AWB"],
  uitkomst="aangenomen", stemwijze="unaniem", hoort_bij="begr27",
  samenvatting="Het college stelde voor de OZB vier jaar lang met 3% per jaar te verhogen. Volgens AWB mag de raad dat niet nu al voor latere jaren vastleggen. Na het amendement stelt de raad alleen de 3% voor 2027 vast; voor 2028-2030 is 3% een financieel kader.", doc=r"^2026-11-05-Bijlage-10-")
b(id="begr27-a11", date=d, punt="4.1", type="amendement", titel="A11 Meerjarenraming 2028-2030", indieners=["AWB"],
  uitkomst="aangenomen", stemwijze="unaniem", hoort_bij="begr27",
  samenvatting="De raad stelt alleen de begroting voor 2027 vast. De raming voor 2028-2030 geldt als financieel kader, zodat de raad elk jaar opnieuw kan kiezen.", doc=r"^2026-11-05-Bijlage-11-")
b(id="begr27-a12", date=d, punt="4.1", type="amendement", titel="A12 Doorfietsroute", indieners=["VVD"],
  uitkomst="verworpen", stemwijze="hoofdelijk", voor=6, tegen=10, fr_voor=["VVD", "AWB"], hoort_bij="begr27",
  samenvatting="De meerjarenraming bevat voor 2028 €900.000 voor het Waalrese deel van de snelfietsroute F2 Eindhoven-Weert. De VVD wilde die post schrappen, zodat de raad later een geïnformeerde keuze kan maken, bijvoorbeeld bij het uitvoeringsprogramma.", doc=r"^2026-11-05-Bijlage-12-",
  verklaringen=[("CDA", "mevrouw De Leeuw", "Wij stemmen tegen dit amendement omdat we het opnemen van het snelfietspad in de meerjarenraming 2028-2030 de juiste keuze vinden en dat we zo meer inzicht krijgen in de toekomstige investering.")])
b(id="begr27", date=d, punt="4.1", type="voorstel", titel="Programmabegroting 2027 en meerjarenraming 2028-2030",
  uitkomst="aangenomen", stemwijze="algemene_stemmen",
  samenvatting="De begroting voor 2027, de eerste van deze raadsperiode. Ze bevat weinig nieuw beleid; het college legt in januari 2027 een uitvoeringsprogramma voor. De OZB stijgt in 2027 met 3%. De raad stelde ook het onderhoudsplan voor bruggen en andere civiele kunstwerken vast.", doc=r"^2026-62-SvA-Raadsvoorstel",
  verklaringen=[("VVD", "de heer Damen", "Wij zullen voor het voorstel stemmen, wij onderschrijven de programmabegroting volledig maar hebben bedenkingen bij de post snelfietspad in de meerjarenraming, maar omdat we dit slechts als financieel kader meenemen en het budget niet feitelijk beschikbaar wordt gesteld maar we kunnen het voorstel toch onderschrijven."),
               ("AWB", "de heer Claessen", "De fractie AWB stemt voor de begroting 2027 ondanks het feit dat wij ons niet kunnen vinden in het opnemen daarin van de noodzakelijkheden die wij liever meegenomen zouden zien bij de behandeling van het uitvoeringsprogramma.")])
b(id="begr27-m1", date=d, punt="4.1", type="motie", titel="M1 Keuzevrijheid van de raad", indieners=["VVD", "CDA"],
  uitkomst="aangenomen", stemwijze="hoofdelijk", voor=11, tegen=5, fr_tegen=["D66", "PRO"], hoort_bij="begr27",
  samenvatting="Het college stemde in de Metropoolregio al in met regionale verkeersprojecten (KTM2) voordat de raad over het geld besliste. De motie vraagt het college om de raad bij regionale projecten waaraan Waalre meebetaalt eerst te laten besluiten, vóórdat het college instemt of iets toezegt.", doc=r"^2026-11-05-Bijlage-13-",
  verklaringen=[("PRO", "mevrouw Wolters", "De fractie PRO stemt tegen deze motie omdat wij het niet nuttig vinden om bestaand beleid als motie in te dienen."),
               ("D66", "mevrouw Verstappen", "Wij stemmen ook tegen deze motie omdat het budgetrecht al ligt vastgelegd in de Gemeentewet. Wij vinden de motie overbodig.")])
