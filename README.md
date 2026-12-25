# Gemeenteraadswijzer

Onafhankelijke, Nederlandstalige site die raadsinformatie begrijpelijk maakt voor inwoners. De gedeelde weergave staat los van de gegevens per gemeente. **Waalre** is de eerste volledig uitgewerkte gemeente (raad 2026–2030).

- `/` is de landelijke startpagina met gemeentekiezer.
- `/waalre/...` is de verdieping voor Waalre: uitleg van de raad, dossiers, besluiten en stemgedrag, SMART-C, geld en doelen, moties en toezeggingen.
- `/begrippen` is de doorzoekbare uitleg van moeilijke woorden. Dezelfde uitleg verschijnt als tooltip bij die woorden op de site.

De site geeft geen scores, rapportcijfers of rangordes van fracties.

## Gegevens

| Pad | Inhoud |
|---|---|
| `public/data/municipalities.json` | Register van gemeenten en de twee lagen |
| `public/data/sdg_targets.json` | Officiële SDG-targets |
| `public/data/waalre/` | Bronbestanden van Waalre, ongewijzigd overgenomen uit het bronarchief. Een fractie kan een veld `website` hebben met de officiële site van die partij. |
| `pipelines/waalre/` | Ophaal- en bouwscripts, SMART-C-scripts en de eerdere controle |

Twee lagen:

1. **Automatische basislaag** — vergaderingen, documenten, BBV-geld per taakveld en basis-SDG’s. Bedoeld om later voor elke Nederlandse gemeente te vullen.
2. **Verdiepingslaag** — werkelijk stemgedrag met letterlijke stemverklaringen, SMART-C-toets, moties-volger en dossiers. Voor Waalre gevuld met de gecontroleerde bron.

Stemverklaringen, citaten en bronlinks komen uit de aangeleverde bestanden. De site kort ze niet in.

## Lokaal draaien

```bash
npm install
npm run dev
```

De ontwikkelserver staat op `http://127.0.0.1:4173`.

```bash
npm run build
npm run preview
```

## Pijplijn Waalre

De scripts staan in `pipelines/waalre/`. Draai ze vanuit die map, zodat `raw/`, `txt/`, `site/` en `scripts/` bij elkaar blijven.

```bash
cd pipelines/waalre
python3 -I scripts/fetch.py .
python3 -I scripts/parse_meetings.py .
python3 -I scripts/check.py .
```

`fetch.py` probeert eerst `www.waalre.nl`. Geeft die site HTTP 500, 403 of een andere fout, dan gebruikt het script het portaal `https://waalre.bestuurlijkeinformatie.nl`:

- vergaderingen via `/Calendar/GetAgendasForCalendar`
- agenda en document-id’s via `/Agenda/Index/<id>`
- ingekomen stukken via `/Reports/GetReportData/2847efe1-c5a5-481d-ad85-86ce3a802af1`

PDF’s komen nog steeds van `https://api1.ibabs.eu/publicdownload.aspx?site=Waalre&id=<id>`. Bij 403 of 429 wacht het script langer en probeert het opnieuw. Eén mislukte download stopt de run niet. Fouten staan in `fetch_report.json`, met bron en status.

`parse_meetings.py` leest zowel de oude HTML van waalre.nl als de agendapagina’s van het iBabs-portaal.

De overige scripts (`build.py`, `build_traject.py`, `build_moties.py`, `build_dossiers.py`, `build_geld.py`, `build_doelen.py`) zijn ongewijzigd overgenomen. Ze verwachten de ruwe teksten in `txt/` en de handmatig bijgehouden besluiten in `scripts/besluiten.py`. De SMART-C-scripts staan in `pipelines/waalre/smart-toets-voorstel/` (`smart2027.py`, `toets_pagina.py`).

Na een geslaagde bouw kopieer je de nieuwe JSON naar de site:

```bash
cp pipelines/waalre/site/*.json public/data/waalre/
cp pipelines/waalre/smart-toets-voorstel/toets.json public/data/waalre/toets.json
```

De wekelijkse ophaalrun staat in `.github/workflows/ophalen.yml`. Het bronarchief bevatte geen map `raw/` of `txt/`; die ontstaan bij het ophalen.

## Bronnen

- Besluitenlijsten en raadsstukken van Waalre, via waalre.nl, iBabs en Open Raadsinformatie
- Jaarstukken 2025 en begroting 2027
- Raadsprogramma 2026–2030
- Uitleg van het BOB-model: [Hoe vergadert de gemeenteraad?](https://www.waalre.nl/bestuur-en-organisatie/hoe-vergadert-de-gemeenteraad.html)
- Griffie: griffie@waalre.nl, 040-2282500
