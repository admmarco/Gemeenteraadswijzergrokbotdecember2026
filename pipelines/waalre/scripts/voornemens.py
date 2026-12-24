# Status van alle 354 voornemens uit de jaarstukken 2025, stuk voor stuk nagelezen (22 december 2026). Geen signaalwoorden meer.
# Het oordeel volgt wat het college zelf schrijft; Raadswijzer heeft niet nagegaan of dat klopt.
#   g gedaan      : volgens het college uitgevoerd, ook als het een doorlopende taak is die in 2025 is gedaan
#   l loopt       : begonnen of later gepland, geen tegenslag genoemd
#   d deels       : een deel is niet, half of later gedaan, of het resultaat bleef achter   -> citaat verplicht
#   v vertraagd   : vertraagd of niet gedaan                                                 -> citaat verplicht
#   o onduidelijk : de toelichting zegt niet of het voornemen is uitgevoerd
NAAM = {"g": "gedaan", "l": "loopt", "d": "deels", "v": "vertraagd", "o": "onduidelijk"}
V = {
 0: "gggo", 1: "ggg", 2: "ggggg", 3: "gggglgggg", 4: "gggggggglgllllggl", 5: "ggllgggll", 6: "dlggd", 7: "ggl", 8: "glg", 9: "ggg",
 10: "ggggggg", 11: "ggg", 12: "l", 13: "gggdggl", 14: "lvdl", 15: "dgggggg", 16: "ggggggg", 17: "glgo", 18: "gggggglglglg", 19: "gggggg",
 20: "ggglggg", 21: "ggggggggggg", 22: "lgvvgdgl", 23: "glgggg", 24: "gggggg", 25: "ggg", 26: "gggdggggg", 27: "gggggg", 28: "googlglogvgg",
 29: "lldggvgdldgg", 30: "ggggg", 31: "gggoogoog", 32: "ggllgg", 33: "lg", 34: "dgllggg", 35: "vglgg", 36: "llolool", 37: "gg",
 38: "llvdlddlgg", 39: "gg", 40: "glvgdlvggg", 41: "doogod", 42: "ggggggdgglggg", 43: "gglllgggg", 44: "vvgggdggdgog", 45: "glggggg",
 46: "olggvggg", 47: "ggggglvgo", 48: "ggdgdlgggggg", 49: "gggglg", 50: "lggggggl",
}
# Letterlijk citaat uit de toelichting bij elk d of v; eventueel een korte noot van Raadswijzer.
C = {
 "6.0": ("Het onderhoud aan Burgemeester Ossenpark, Sophiastraat en Ekenrooi Zuid is uitgesteld omdat de fietspaden hogere prioriteit hadden.", ""),
 "6.4": ("Het definitief ontwerp van de Gestelsestraat zuid is vastgesteld, maar de uitvoering is nog niet gestart omdat extra onderzoek nodig was naar flora, fauna en bodem.", "De andere projecten zijn afgerond of gestart."),
 "13.3": ("Een aantal afspraken blijkt in de praktijk niet haalbaar. Die afspraken passen we aan.", "De partners zijn volgens het college tevreden over de naleving."),
 "14.1": ("We hebben in 2025 geen nieuwe afspraken gemaakt.", "Er lopen gesprekken met het schoolbestuur."),
 "14.2": ("De schoolpleinen van Aalsterbos en Ekenrooi liggen tegen de bosrand en hebben we vanwege gebrek aan sociale controle niet opengesteld na schooltijd.", "Het plein van Drijfveer was tijdelijk dicht door vandalisme; dat van De Wilderen was wel open."),
 "15.0": ("Omdat we beperkte capaciteit hadden, hebben we het Jeugdbeleid Waalre 2020-2024 in 2025 voortgezet.", "Het nieuwe beleid dat voor 2025 was aangekondigd, wordt niet genoemd."),
 "22.2": ("Daardoor heeft CMD Jeugd zelf geen preventieve activiteiten uitgevoerd.", "Oorzaak volgens het college: uitval van medewerkers en oplopende wachtlijsten."),
 "22.3": ("Daardoor hadden we onvoldoende capaciteit om preventief groepsaanbod te ontwikkelen en uit te voeren.", ""),
 "22.5": ("Door onderbezetting binnen CMD Jeugd stond het werken met vaste contactpersonen bij maatschappelijke partners onder druk.", ""),
 "26.3": ("Het maatwerkfonds hebben we uitgesteld, omdat andere voorzieningen toereikend waren.", "Een keuze van het college; de rest van het geldzorgenbeleid is uitgevoerd."),
 "28.9": ("In 2025 hebben we nog geen concrete activiteiten of beleid op dit terrein uitgevoerd.", ""),
 "29.2": ("De snelle signalering van ondersteuningsvragen heeft onder druk gestaan door capaciteitsproblemen binnen CMD Jeugd.", "De wachtlijst is daarna afgenomen."),
 "29.5": ("We hebben het meldcodeprotocol huiselijk geweld en kindermishandeling nog niet ingevoerd door een tekort aan capaciteit.", ""),
 "29.7": ("We hebben besloten geen plan van aanpak op te stellen, maar aan te sluiten bij de doorontwikkelingen die al in gang zijn gezet.", "Het onderzoek is wel gedaan."),
 "29.9": ("We hebben in 2025 te maken gehad met onderbezetting en een oplopende wachtlijst, waardoor het verstrekken van passende en tijdige hulp onder druk stond.", "In het vierde kwartaal verbeterde dit."),
 "34.0": ("Geen enkele marktpartij blijkt het plan te kunnen uitvoeren binnen de afgesproken kaders.", "Citaat uit de toelichting over dezelfde zonneweide bij het thema Ontwikkeling Buitengebied."),
 "35.0": ("In 2025 hebben we van deze mogelijkheid geen gebruik gemaakt.", ""),
 "38.2": ("Het voorstel is om het nieuwe landgoederenbeleid via die lijn uit te werken en tegelijk op te nemen in het plandeel Buitengebied van het nieuwe omgevingsplan.", "Het beleid zelf is er dus nog niet; in 2025 is alleen de koers opnieuw bepaald."),
 "38.3": ("De aanleg van de overige fietspaden stellen we voorlopig uit.", "De raad vond het eerste voorstel nog niet rijp voor besluitvorming. Aan twee bestaande paden wordt wel gewerkt."),
 "38.5": ("In 2025 hebben zich geen kansen voorgedaan voor aanvullende financiële middelen.", "De raad besloot in 2024 om er in 2025 geen eigen geld voor uit te trekken."),
 "38.6": ("Geen enkele marktpartij blijkt het plan te kunnen uitvoeren binnen de afgesproken kaders.", "De marktconsultatie zelf is wel uitgevoerd."),
 "40.2": ("Omdat de locatie in het provinciaal buitengebied ligt, wordt deze voorlopig niet ontwikkeld.", ""),
 "40.4": ("In 2025 hebben we slechts 46 woningen opgeleverd, waarvan meer dan 70% in de betaalbare categorie.", ""),
 "40.6": ("Helaas is er een achterstand in de taakstelling voor huisvesting van statushouders.", ""),
 "41.0": ("we hebben niet alle werkzaamheden volledig uitgevoerd, maar hebben gestreefd naar een zo volledig mogelijke uitvoering van de basistaken", ""),
 "41.5": ("hebben druk gezet op de kwaliteit en doorlooptijd van onze dienstverlening", "Oorzaken volgens het college: krappe arbeidsmarkt, vacatures, veel aanvragen en de Omgevingswet."),
 "42.6": ("In 2026 maken we het plan.", "In 2025 zijn wel onderdelen voor het personeelsplan uitgewerkt."),
 "44.0": ("Dat heeft geleid tot een niet-sluitende begroting voor 2025, 2026 en 2027.", "De raad had gevraagd dit uitgangspunt minder dwingend toe te passen. 2028 sluit wel."),
 "44.1": ("In 2025 hebben we de budgethoudersregeling uiteindelijk niet aangeboden aan de raad ter vaststelling", "Verwacht in het voorjaar van 2027."),
 "44.5": ("hebben we de streefwaarde van 20% in de begroting 2025 net niet gehaald", ""),
 "44.8": ("Om de onderbesteding terug te dringen kiezen we ervoor om bij het opstellen van toekomstige begrotingen onzekere uitgaven zoveel mogelijk niet te ramen", "Er is in 2025 minder uitgegeven dan begroot."),
 "46.4": ("In 2025 hebben we het beleidsplan en het Uitvoeringsplan Informatisering & Automatisering niet geactualiseerd.", "Verschoven naar 2026."),
 "47.6": ("Twee cyberoefeningen volgen in 2026.", "In 2025 is wel een oefenprogramma gemaakt."),
 "48.2": ("De rollen, taken en verantwoordelijkheden op het gebied van privacy zijn niet belegd bij specifieke privacybeheerders.", "Ze zijn volgens het college ondergebracht binnen bestaande rollen in de teams."),
 "48.4": ("Ook zijn we begonnen met het uitvoeren van achterstallige DPIA's.", "Een DPIA is een verplichte toets op privacyrisico's. De nieuwe werkwijze is in 2025 ingevoerd."),
}
# Kanttekening bij het resultaat van een doel, waar de voornemens een te gunstig beeld geven.
R_NOOT = {k: "Kanttekening: volgens het college was de kwaliteit van het leerlingenvervoer begin 2025 'ver onder het gewenste niveau' en is die in de loop van het jaar op niveau gekomen." for k in ("16.0", "16.1")}
# Nieuwere cijfers en streefwaarden uit de begroting 2027 (vastgesteld november 2026).
B27 = {
 "arbeidsparticipatie": "Begroting 2027: 74,4% in 2025; streefwaarde blijft 75,2%.",
 "bijstand": "Begroting 2027: streefwaarde aangescherpt naar 133 per 10.000 inwoners van 18 jaar en ouder. Daar zit Waalre met 134,1 in 2025 net boven. De streefwaarde van 164 lag dicht bij het Amigo-gemiddelde van 2024 (163,7). Waalre had toen 133,4. In 2025 was het Amigo-gemiddelde 133,1.",
 "reintegratie": "Begroting 2027: 113,8 in 2025; nieuwe streefwaarde 113,8.",
 "jeugdhulp": "Begroting 2027: 14,8% in 2024 en 13,1% in 2025; nieuwe streefwaarde 13,6%. Met die nieuwere cijfers is de streefwaarde wel gehaald.",
 "jeugdbescherming": "Begroting 2027: 0,4% in 2025; streefwaarde blijft 0,4%.",
 "wmo": "Begroting 2027: 640 in 2025 (in de jaarstukken stond 590); nieuwe streefwaarde 674.",
}
