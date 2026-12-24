# Raadswijzer Waalre

Onafhankelijk prototype dat de besluiten van de gemeenteraad van Waalre overzichtelijk maakt: stemgedrag per fractie, samenvattingen in gewone taal, koppeling aan de 17 SDG's en doorzoekbare raadsstukken. Inwoners kunnen reageren; reacties worden pas zichtbaar na goedkeuring door de beheerder.

Live: https://claude.ai/artifact/SoiydS6FscyiS3i1ZfgdLq (privé; delen via de deelknop, reageren vraagt toegang als *bijdrager*).

## Mappen

| Pad | Inhoud |
|---|---|
| `scripts/fetch.py` | Haalt nieuwe vergaderpagina's, documenten (met pauzes, maximaal 60 per keer) en ingekomen stukken op van waalre.nl en iBabs. Schrijft `fetch_report.json` en `ingekomen.json`. |
| `scripts/check.py` | Controle na elke update: nog te verwerken besluitenlijsten, stemaantallen, letterlijke stemverklaringen, links naar stukken en te koppelen ingekomen stukken. Schrijft `controle.md`. |
| `scripts/parse_meetings.py` | Leest de vergaderpagina's (`raw/m/*.html`) en maakt `meetings.json`: vergaderingen, agendapunten en documentlinks (iBabs). |
| `scripts/besluiten.py` | **Handmatig samengestelde** besluiten: uitkomst, stemmen per fractie, stemverklaringen, samenvatting, SDG-labels met uitleg. Hier pas je inhoud aan. Bevat ook de aanwezigheid per vergadering. |
| `scripts/build.py` | Leidt per besluit de stem van elke fractie af, controleert de aantallen tegen de aanwezigheid, koppelt documenten en schrijft `site/data.json` en `site/docs.json`. |
| `scripts/show.py` | Hulpje: toont de tekst van documenten waarvan de naam op een patroon past. |
| `raw/` | Gedownloade vergaderpagina's van waalre.nl (archief 2026 en komende vergaderingen). |
| `txt/` | Tekst van documenten (`<iBabs-id>.txt`), uit pdftotext of Open Raadsinformatie. |
| `besluitenlijsten.txt` | Alle besluitenlijsten van 2026 achter elkaar, de bron voor `besluiten.py`. |
| `site/` | De pagina (`index.html`) met de databestanden (`data.json`, `docs.json`, `geld.json`). |
| `scripts/labels.py` | SDG-subdoelen en genoemde bedragen per besluit. |
| `scripts/parse_jaarrekening.py` | Leest begroot/werkelijk per taakveld en de toelichting op verschillen uit `raw/jaarstukken/jaarstukken2025.txt` (pdftotext -layout). |
| `scripts/build_geld.py` | Maakt `site/geld.json` en koppelt elk taakveld aan één SDG-subdoel. |
| `scripts/build_traject.py` | Maakt `site/traject.json`: per besluit de stappen (bespreekavond, raadsvergadering) via het voorstelnummer, met advies, insprekers (alleen aantal) en toezeggingen. |
| `scripts/parse_doelen.py` | Leest doelen ("Wat willen we bereiken?") en voornemens met realisatie uit de jaarstukken (`pdftohtml -xml`; vet = doel/voornemen). |
| `scripts/smart.py` | SMART-toets per doel en de meetcijfers (BBV-indicatoren) met vergelijkbare gemeenten en streefwaarden, handmatig vastgelegd. |
| `scripts/build_doelen.py` | Maakt `site/doelen.json`; status per voornemen uit `scripts/voornemens.py` (alle 354 nagelezen, met letterlijk citaat bij deels en niet gedaan; het script controleert de citaten). |
| `scripts/build_geld_sdg.py` | Eén SDG-subdoel per taakveld, gedeeld door Geld en Doelen. |
| `scripts/moties.py` | Moties-volger: per aangenomen motie en toezegging wat er gevraagd werd, de termijn en de stand van zaken met bron (handmatig bijhouden). |
| `scripts/build_moties.py` | Maakt `site/moties.json`; meldt aangenomen moties die nog niet in de volger staan. |
| `scripts/dossiers.py` | Dossiers per uitdaging (volgorde uit het raadsprogramma 2026-2030): samenvatting, citaten, gekoppelde meetcijfers, thema's, taakvelden, besluiten en moties. |
| `scripts/build_dossiers.py` | Maakt `site/dossiers.json` uit de andere databestanden en meldt ontbrekende koppelingen. |
| `scripts/traject_extra.py` | Handmatige stappen voor besluiten zonder voorstelnummer, zoals moties vreemd aan de orde. Ook `EXTRA_DOCS` (petities en ingekomen stukken per stap) en `INSPREEK_LINKS` (links in de tekst over insprekers). |

**Regel:** staan er onderliggende stukken achter iets dat de site noemt (een petitie, een brief, een raadsstuk), dan staat de link erbij. Tekst in `insprekers` mag links bevatten in de vorm `[tekst](https://...)`.

## Bijwerken

```bash
cd "/home/marco/Documents/Raadswijzer Waalre"
python3 -I scripts/parse_meetings.py .
python3 -I scripts/build.py .
python3 -I scripts/parse_jaarrekening.py .
python3 -I scripts/build_geld.py .
python3 -I scripts/build_traject.py .
pdftohtml -xml -i -q raw/pdf/jaarstukken2025.pdf raw/jaarstukken/jaarstukken2025
python3 -I scripts/parse_doelen.py .
python3 -I scripts/build_doelen.py .
python3 -I scripts/build_moties.py .
python3 -I scripts/build_dossiers.py .
python3 -I scripts/make_controle_pdf.py .
```

`build.py` meldt onder "fouten" elke stemuitslag die niet klopt met de aanwezigheid en elk document dat niet gevonden wordt. Die lijst moet leeg zijn.

Daarna maak je de openbare versie en zet je die in git:

```bash
python3 -I scripts/make_vercel.py .
git add -A && git commit -m "..." && git push
```

Vercel is gekoppeld aan deze GitHub-repository: elke push naar `main` zet de map `vercel/` automatisch online op https://raadswijzer-waalre.vercel.app (instellingen in `vercel.json`). De privéversie op claude.ai publiceer je apart: `site/index.html` naar dezelfde artifact-URL, met de JSON-bestanden erbij.

## Hoe een stem per fractie wordt afgeleid

De besluitenlijst noemt per stemming de fracties die tegen (of voor) stemden. De overige aanwezige fracties stemden het omgekeerde. Stemt één raadslid anders dan de fractie, dan staat dat in `afwijkers` en wordt de fractie als "verdeeld" getoond. `AANWEZIG` in `besluiten.py` bevat het aantal aanwezige leden per fractie per vergadering.

## Bronnen en aandachtspunten

- Vergaderpagina's: https://www.waalre.nl/bestuur-en-organisatie/gemeenteraad/vergaderingen/archief/
- Documenten: `https://api1.ibabs.eu/publicdownload.aspx?site=Waalre&id=<GUID>`. De server blokkeert veel downloads kort achter elkaar; haal documenten dus niet in bulk op.
- Tekst van documenten: Open Raadsinformatie, index `ori_waalre_*` op https://api.openraadsinformatie.nl/v1/elastic/ (loopt een paar maanden achter, stand nov 2026: t/m juli 2026).
- Fracties: tot 31 maart 2026 AWB, CDA, D66, VVD, GL, ZW14, PvdA. Vanaf 1 april 2026 D66, VVD, PRO (GL/PvdA), AWB, CDA, ZW14.
- Reacties, goedgekeurde reacties en aangepaste labels staan in de database van de artifact (`inzendingen`, `reacties`, `labels`), niet in deze map.

## Bijwerken

Zie `UPDATE.md` voor de wekelijkse werkwijze: ophalen, verwerken, bouwen, controleren en publiceren.

## Volgende stappen

- Vergaderingen van 2025 en eerder toevoegen.
- Raadsinformatiebrieven en collegebesluiten als aparte tijdlijn.
- Een echte openbare site met eigen domein, zodat inwoners zonder Claude-account kunnen reageren.

## App op de telefoon

De Vercel-versie is installeerbaar als app (PWA) op Android en iPhone. `scripts/make_vercel.py` maakt daarvoor `manifest.webmanifest`, `sw.js` (werkt offline met de laatst geladen gegevens) en de iconen via `scripts/make_icons.py`. In de browser verschijnt een korte uitleg om de app op het beginscherm te zetten; met "Niet nu" verdwijnt die. De privéversie op claude.ai blijft ongewijzigd.
