# Raadswijzer bijwerken

Werkwijze voor het wekelijks bijwerken.

Het ophalen (stap 1) gebeurt automatisch door GitHub Actions (`.github/workflows/ophalen.yml`), elke dinsdagochtend, of met de hand via Actions > Raadsinformatie ophalen > Run workflow. Daarvoor is geen netwerktoegang bij Claude nodig: Claude haalt de nieuwe stukken uit de repository (`git pull`) en begint bij stap 2. Alleen wie zelf wil ophalen, heeft toegang tot `www.waalre.nl` en `api1.ibabs.eu` nodig.

## 1. Ophalen

```
python3 -I scripts/fetch.py .
python3 -I scripts/parse_meetings.py .
python3 -I scripts/check.py .
```

`fetch.py` haalt nieuwe vergaderpagina's, documenten (besluitenlijsten eerst, maximaal 60 per keer, met pauzes) en de ingekomen stukken op. `check.py` schrijft `controle.md`.

## 2. Verwerken (alleen wat controle.md onder "Te verwerken" noemt)

Per nieuwe besluitenlijst van een raadsvergadering, in `scripts/besluiten.py`, in dezelfde vorm als de bestaande vergaderingen:

- `AANWEZIG` voor die datum: aantal aanwezige leden per fractie, uit de presentielijst bovenaan de besluitenlijst.
- Elk besluit, amendement en elke motie met uitkomst, stemwijze, aantallen voor en tegen, de fracties zoals de besluitenlijst ze noemt, afwijkers en indieners.
- Stemverklaringen **letterlijk** overnemen, met fractie en spreker. Niets inkorten of herformuleren: `check.py` controleert dit.
- Een samenvatting in gewone taal (interpretatie) en een `doc`-patroon naar het raadsvoorstel, amendement of de motie.
- SDG-subdoelen met uitleg in `scripts/labels.py`; aangenomen moties en toezeggingen in `scripts/moties.py`.

Regels:
- Nooit een stem, aantal of uitkomst raden. Wat niet duidelijk in de besluitenlijst staat, blijft weg en komt in het verslag als open punt.
- Een concept-besluitenlijst mag gebruikt worden; vervang hem door de definitieve versie zodra die er is en controleer de verschillen.
- Namen van insprekers worden niet overgenomen.
- Ingekomen stukken die `controle.md` onder "mogelijk te koppelen" noemt: als het stuk duidelijk over dat besluit of dossier gaat, de begin-id toevoegen aan `INGEKOMEN` in `scripts/traject_extra.py` (het verschijnt dan in de tijdlijn van het besluit); anders aan `NIET_KOPPELEN`, zodat het niet terugkomt.

## 3. Bouwen en controleren

```
python3 -I scripts/build.py .
python3 -I scripts/build_traject.py .
python3 -I scripts/build_moties.py .
python3 -I scripts/build_dossiers.py .
python3 -I scripts/check.py .
python3 -I scripts/make_vercel.py .
```

`check.py` moet eindigen zonder fouten onder "Te verwerken", "Stemaantallen" en "Besluiten zonder link", en zonder nieuwe meldingen onder "Stemverklaringen". Lukt dat niet: niet publiceren, wel melden.

## 4. Publiceren

- GitHub: commit en push naar `main` (Vercel zet het automatisch online).
- De versie op claude.ai: de bestanden in `site/` (`index.html` en de JSON-bestanden) naar de Raadswijzer-artifact.

## 5. Verslag

Kort: welke vergaderingen zijn verwerkt, hoeveel besluiten, wat nog open staat (uit `controle.md`), en wat niet lukte.
