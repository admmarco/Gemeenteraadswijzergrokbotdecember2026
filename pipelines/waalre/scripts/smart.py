# SMART-toets per doel uit de jaarrekening 2025 (interpretatie Raadswijzer) en de meetcijfers (feit, uit de jaarrekening).
# S = specifiek, M = meetbaar, T = tijdgebonden: "ja" | "deels" | "nee", met korte uitleg.
# A (acceptabel/afgesproken): alle doelen staan in de door de raad vastgestelde begroting -> ja.
# R (realistisch): zonder norm niet te beoordelen; alleen ingevuld waar de stukken er iets over zeggen.
# Sleutel = "<themanummer>.<doelnummer>" in raw/jaarstukken/doelen2025.json.

IND = {
 # id: (programma, naam, omschrijving, eenheid, richting, waalre{2023,2024,2025}, amigo{...}, ambitie, subdoel)
 "winkeldiefstal": ("Veiligheid", "Winkeldiefstallen", "per 1.000 inwoners", "", "lager", (2.8, 1.7, 1.4), (1.6, 1.4, 1.5), None, "16.1"),
 "woninginbraak": ("Veiligheid", "Diefstallen uit woningen", "per 1.000 inwoners", "", "lager", (1.1, 1.4, 2.0), (1.2, 1.5, 1.5), None, "16.1"),
 "geweld": ("Veiligheid", "Geweldsmisdrijven", "per 1.000 inwoners", "", "lager", (1.4, 1.9, 2.5), (2.4, 2.5, 2.7), None, "16.1"),
 "vernieling": ("Veiligheid", "Vernielingen en beschadigingen in de openbare ruimte", "per 1.000 inwoners", "", "lager", (4.2, 3.1, 3.1), (4.3, 3.4, 3.3), None, "16.1"),
 "halt": ("Veiligheid", "Verwijzingen naar Halt", "per 10.000 jongeren van 12-17 jaar", "", "lager", (10.0, 12.0, 13.0), (8.8, 9.8, 11.2), None, "16.2"),
 "functiemenging": ("Economie", "Functiemenging", "verhouding banen en woningen (0% = alleen wonen, 100% = alleen werken)", "%", None, (41.6, 42.3, None), (57.14, 57.36, None), None, "8.3"),
 "vestigingen": ("Economie", "Vestigingen van bedrijven (incl. zzp)", "per 1.000 inwoners van 15-64 jaar", "", "hoger", (200.8, 206.5, None), (198.22, 206.16, None), None, "8.3"),
 "absverzuim": ("Onderwijs", "Absoluut verzuim", "leerplichtigen niet ingeschreven op een school, per 1.000 leerlingen", "", "lager", (6.1, 6.7, None), (7.1, 10.34, None), None, "4.1"),
 "relverzuim": ("Onderwijs", "Relatief verzuim", "ingeschreven maar ongeoorloofd afwezig, per 1.000 leerlingen", "", "lager", (9, 9, None), (11.8, 14, None), None, "4.1"),
 "vsv": ("Onderwijs", "Voortijdige schoolverlaters (VO + MBO)", "jongeren 12-23 jaar die zonder startkwalificatie het onderwijs verlaten", "%", "lager", (1.9, 1.2, None), (1.78, 1.62, None), None, "4.1"),
 "sporters": ("Sport, cultuur en recreatie", "Niet-wekelijkse sporters", "inwoners vanaf 19 jaar die niet wekelijks sporten (enquête 1x per 4 jaar; 2022 en 2024)", "%", "lager", (39.2, 34.4, None), (42.5, 39.3, None), None, "3.4"),
 "banen": ("Sociaal domein", "Banen", "per 1.000 inwoners van 15-74 jaar", "", "hoger", (539.7, 560, None), (1026.3, 1049.76, None), None, "8.5"),
 "kinderenuitkering": ("Sociaal domein", "Kinderen in een uitkeringsgezin", "kinderen tot 18 jaar in een gezin met bijstand", "%", "lager", (3, 3, None), (2.8, 2.8, None), None, "1.3"),
 "arbeidsparticipatie": ("Sociaal domein", "Netto arbeidsparticipatie", "werkende beroepsbevolking als deel van de beroepsbevolking", "%", "hoger", (74.5, 74.2, 74.4), (75.04, 75.2, 75.2), "75,2%", "8.5"),
 "bijstand": ("Sociaal domein", "Bijstandsuitkeringen", "personen met bijstand per 10.000 inwoners van 18+", "", "lager", (146.2, 133.4, 134.1), (164.46, 163.7, 133.1), "164", "1.3"),
 "reintegratie": ("Sociaal domein", "Lopende re-integratievoorzieningen", "per 1.000 inwoners van 15-64 jaar", "", None, (93.9, 94.3, None), (144.42, 151.08, None), "94,3", "8.5"),
 "jeugdhulp": ("Sociaal domein", "Jongeren met jeugdhulp", "jongeren tot 18 jaar met jeugdhulp", "%", "lager", (14.6, 15.2, None), (12.8, 13.4, None), "13,4%", "3.4"),
 "jeugdbescherming": ("Sociaal domein", "Jongeren met jeugdbescherming", "jongeren tot 18 jaar met een jeugdbeschermingsmaatregel", "%", "lager", (0.6, 0.4, None), (0.5, 0.5, None), "0,4%", "16.2"),
 "wmo": ("Sociaal domein", "Wmo-cliënten met een maatwerkarrangement", "per 10.000 inwoners", "", None, (660, 660, 590), (627.5, 642.5, 607.5), "642,5", "3.8"),
 "mantelzorg": ("Sociaal domein", "Mantelzorgers die zich overbelast voelen", "deel van de mantelzorgers", "%", "lager", (None, 17.4, None), (None, 17.4, None), None, "3.8"),
 "restafval": ("Volksgezondheid en milieu", "Huishoudelijk restafval", "kg per inwoner per jaar", "", "lager", (96, 85, None), (94, 93, None), None, "12.5"),
 "nieuwbouw": ("Volkshuisvesting", "Nieuw gebouwde woningen", "per 1.000 woningen", "", "hoger", (4.3, 5.1, None), (8.3, 7.28, None), None, "11.1"),
 "woz": ("Volkshuisvesting", "Gemiddelde WOZ-waarde woningen", "× €1.000", "", None, (491, 509, 531), (468.4, 492.2, 518.6), None, "11.1"),
 "woonlasten1": ("Volkshuisvesting", "Woonlasten eenpersoonshuishouden", "gemiddelde gemeentelijke lasten per jaar in €", "", "lager", (902, 945, 1045), (876.2, 925.8, 984.6), None, "11.1"),
 "demodruk": ("Volkshuisvesting", "Demografische druk", "jongeren (0-19) en ouderen (65+) ten opzichte van 20-64-jarigen", "%", None, (86.6, 87.4, 88.0), (81.8, 82.3, 83.5), None, "11.1"),
}

N = ("nee", "")
SM = {
 "0.0": (("deels", "Duidelijk wat er bedoeld is, maar niet wat zelfstandig blijven concreet inhoudt."), ("deels", "Of Waalre zelfstandig blijft, is na te gaan: ja of nee. Voor de rest van het doel, taken leggen waar ze het meeste voordeel opleveren voor inwoners, is geen maatstaf genoemd."), ("nee", "Geen termijn."), []),
 "1.0": (("ja", "Beschrijft concreet de taak van de Rekenkamer."), ("deels", "Te volgen via het aantal onderzoeken, maar er is geen aantal afgesproken."), ("nee", "Geen termijn."), []),
 "2.0": (("nee", "Algemeen principe zonder concreet resultaat."), N, N, []),
 "3.0": (("deels", "Gaat over burgerzaken, maar 'kwaliteitsvol' is niet uitgewerkt."), ("nee", "Geen klanttevredenheid of normtijden genoemd."), N, []),
 "4.0": (("deels", "Veiligheid en veiligheidsgevoel, maar breed."), ("deels", "Er zijn meetcijfers (misdrijven per 1.000 inwoners), maar geen streefwaarde."), N, ["winkeldiefstal", "woninginbraak", "geweld", "vernieling", "halt"]),
 "5.0": (("deels", "Noemt bereikbaarheid, veiligheid, luchtkwaliteit en lopen/fietsen; erg breed."), ("deels", "Onder de voornemens staat één norm: maximaal 13.500 motorvoertuigen per etmaal op de Eindhovenseweg."), ("nee", "Geen einddatum; het effect wordt na 2026 gemeten."), []),
 "6.0": (("deels", "Onderhoud en vernieuwing van wegen."), ("deels", "Voor onderhoud geldt een norm: niveau B volgens CROW-publicatie 288. Voor verbeteren en vernieuwen is geen norm genoemd."), ("deels", "De norm hoort bij het Wegenbeheerplan 2019-2028. Het doel zelf heeft geen einddatum."), []),
 "7.0": (("deels", "Duurzame verlichting en minder lichthinder."), ("ja", "Minimaal 60% ledverlichting in 2030. Voor energiebesparing en lichthinder is geen getal genoemd."), ("ja", "2030."), []),
 "8.0": (("deels", "Regie op kabels en leidingen om overlast te beperken."), ("nee", "'Zo laag mogelijk' is niet meetbaar."), N, []),
 "9.0": (("deels", "Openbaar vervoer als alternatief voor de auto."), ("nee", "Geen reizigersaantallen of bereikbaarheidsnorm."), N, []),
 "10.0": (("nee", "'Een vitale economie' is niet afgebakend."), ("deels", "Er zijn meetcijfers (bedrijfsvestigingen, functiemenging), maar geen streefwaarde."), N, ["vestigingen", "functiemenging"]),
 "11.0": (("nee", "Doel van de regio, niet van Waalre zelf."), N, N, []),
 "12.0": (("deels", "Waalre als groene toegangspoort, maar zonder concrete uitwerking."), N, N, []),
 "13.0": (("deels", "Doorgaande lijn van voorschool naar school."), ("nee", "Geen norm voor uitval of achterstand."), N, []),
 "13.1": (("ja", "Concreet: een kwaliteitscyclus voor voor- en vroegschoolse educatie."), ("deels", "Of de cyclus er is, is na te gaan; de kwaliteit zelf niet."), ("nee", "Geen datum."), []),
 "14.0": (("deels", "Duurzame schoolgebouwen."), ("nee", "Geen norm voor duurzaamheid of staat van de gebouwen."), N, []),
 "15.0": (("nee", "Erg breed: een 'positief opgroeiklimaat'."), N, N, []),
 "16.0": (("ja", "Leerlingenvervoer voor wie het nodig heeft."), ("deels", "Toegankelijkheid is na te gaan via het aantal toekenningen, maar er is geen norm."), N, []),
 "16.1": (("ja", "Wie niet zelfstandig naar school kan, krijgt vervoer."), ("deels", "Na te gaan, maar geen norm."), N, []),
 "17.0": (("ja", "Schoolverzuim en voortijdig schoolverlaten."), ("deels", "Er zijn meetcijfers (verzuim, voortijdig schoolverlaten), maar geen streefwaarde."), N, ["absverzuim", "relverzuim", "vsv"]),
 "18.0": (("deels", "Gezonde leefstijl via sport en bewegen."), ("deels", "Er is een meetcijfer (niet-wekelijkse sporters), maar geen streefwaarde."), N, ["sporters"]),
 "19.0": (("nee", "Erg algemeen."), N, N, []),
 "20.0": (("ja", "Lokale omroep met lokaal nieuws."), ("nee", "Geen bereik of aantal uitzendingen genoemd."), N, []),
 "20.1": (("ja", "Leesbevordering, taal en mediawijsheid via de bibliotheek."), ("nee", "Geen bereik of resultaat genoemd."), N, []),
 "21.0": (("deels", "Groene uitstraling behouden en versterken."), ("nee", "Geen hoeveelheid groen of bomen genoemd."), N, []),
 "22.0": (("deels", "Inwoners vinden de weg naar hulp."), ("nee", "Geen wachttijd of bereik genoemd."), N, []),
 "23.0": (("nee", "Combineert levensloopbestendige wijken met deelname aan activiteiten."), N, N, []),
 "24.0": (("ja", "Inburgeraars doen mee en spreken Nederlands."), ("deels", "Taalniveau is meetbaar via examens, maar er is geen norm genoemd."), N, []),
 "25.0": (("ja", "Iedereen heeft een bestaansminimum."), ("deels", "Er is een meetcijfer (bijstand per 10.000 inwoners)."), N, ["bijstand", "kinderenuitkering"]),
 "26.0": (("deels", "Bestaanszekerheid via minimaregelingen."), ("deels", "Er is een meetcijfer (kinderen in een uitkeringsgezin), maar geen streefwaarde."), N, ["kinderenuitkering"]),
 "27.0": (("ja", "Werk, kans op werk of bijstand."), ("ja", "Er zijn streefwaarden: arbeidsparticipatie 75,2%, maximaal 164 bijstandsuitkeringen per 10.000 inwoners."), ("deels", "De streefwaarden gelden per jaar, maar er is geen einddatum voor het doel."), ["arbeidsparticipatie", "bijstand", "reintegratie", "banen"]),
 "28.0": (("nee", "'Volwaardig deelnemen' is niet afgebakend."), ("deels", "Er is een streefwaarde voor het aantal Wmo-cliënten (642,5 per 10.000), maar die zegt niets over deelname."), N, ["wmo", "mantelzorg"]),
 "29.0": (("deels", "Eigen kracht en ondersteuning waar nodig."), ("ja", "Er zijn streefwaarden: 13,4% jongeren met jeugdhulp en 0,4% met jeugdbescherming."), ("deels", "Streefwaarden per jaar, geen einddatum."), ["jeugdhulp", "jeugdbescherming"]),
 "30.0": (("deels", "Ouders zijn de eerste steun."), N, N, []),
 "31.0": (("nee", "'Een gezond Waalre' is niet afgebakend."), N, N, []),
 "32.0": (("ja", "Een goed werkend riool- en watersysteem."), ("nee", "Geen norm voor wateroverlast genoemd."), N, []),
 "33.0": (("deels", "Duurzamere afvalinzameling."), ("ja", "Minimaal 55% van het afval recyclen in 2025 en minimaal 60% in 2030."), ("ja", "2025 en 2030."), ["restafval"]),
 "34.0": (("deels", "Bijdragen aan de klimaatdoelen 'binnen de schaal en maat van onze gemeente'."), ("ja", "Minimaal 75% van de gebouwen energielabel A of B in 2030, 50% van de gemeentelijke gebouwen aardgasvrij vóór 2030 en alle gebouwen vóór 2050."), ("ja", "2030 en 2050."), []),
 "35.0": (("nee", "Doel van de regio, niet van Waalre zelf."), N, N, []),
 "36.0": (("nee", "'Op een goede manier' is niet afgebakend."), N, N, []),
 "37.0": (("ja", "Een vitaal dorpshart in Aalst, samen met ondernemers en inwoners."), ("nee", "Geen leegstand of bezoekersaantal genoemd."), N, []),
 "38.0": (("nee", "Erg breed: 'transitie van het landelijk gebied'."), N, N, []),
 "39.0": (("ja", "Afronding van de herontwikkeling rond sporthal 't Hazzo."), ("ja", "Afronding is na te gaan."), ("nee", "Geen datum genoemd."), []),
 "40.0": (("nee", "'Groen, fijn en goed om te wonen' is niet afgebakend."), ("deels", "Er zijn meetcijfers (nieuwbouw, woonlasten, WOZ), maar geen streefwaarde."), N, ["nieuwbouw", "woonlasten1", "woz", "demodruk"]),
 "41.0": (("deels", "Betrouwbare vergunningverlening en handhaving."), ("nee", "Geen afhandeltermijnen genoemd."), N, []),
 "41.1": (("deels", "Goede uitvoering van vergunningen, toezicht en handhaving."), N, N, []),
 "42.0": (("deels", "Een zelfstandige gemeente met een daadkrachtige organisatie."), N, N, []),
 "43.0": (("deels", "Goed werkgeverschap."), ("nee", "Geen ziekteverzuim of tevredenheid als norm."), N, []),
 "44.0": (("ja", "Een realistische, sluitende meerjarenbegroting."), ("ja", "Of de begroting sluit, is na te gaan. De voornemens noemen ook normen: vrije reserve meer dan 110% van de risico's en minimaal € 5 miljoen, solvabiliteit minimaal 20%, structurele exploitatieruimte minimaal 0%, OZB 5 tot 10% per jaar extra."), ("ja", "Vanaf 2025."), []),
 "45.0": (("nee", "'Verbinding en ontmoeting' is geen afgebakend resultaat."), N, N, []),
 "46.0": (("deels", "Betrouwbare ICT."), ("nee", "Geen beschikbaarheid of storingsnorm genoemd."), N, []),
 "47.0": (("ja", "Voldoen aan de Baseline Informatiebeveiliging Overheid."), ("ja", "Een landelijk normenkader is toetsbaar."), ("nee", "Geen datum."), []),
 "48.0": (("ja", "Voldoen aan de AVG."), ("deels", "Toetsbaar, maar er is geen meetwijze genoemd."), N, []),
 "48.1": (("ja", "Voldoen aan de Wet politiegegevens."), ("deels", "Toetsbaar, maar er is geen meetwijze genoemd."), N, []),
 "49.0": (("deels", "Juridische kwaliteit en leesbaarheid van besluiten."), ("nee", "Geen leesbaarheidsnorm (zoals taalniveau B1) genoemd."), N, []),
 "50.0": (("nee", "'Toegankelijk en persoonlijk' is niet afgebakend."), ("nee", "Geen klanttevredenheid of wachttijd genoemd."), N, []),
}

# A (acceptabel/afgesproken): alle doelen zijn vastgesteld door de raad in de begroting 2025.
A = ("ja", "Vastgesteld door de gemeenteraad in de begroting 2025. Dat geldt voor alle doelen, dus deze letter maakt geen onderscheid.")
# R (realistisch): alleen te beoordelen waar een streefwaarde is; dan op basis van de meetcijfers 2023-2025.
R_GEEN = ("nb", "Niet te beoordelen: er staat geen streefwaarde of concreet resultaat bij, dus er is niets om de haalbaarheid aan af te meten.")
R = {
 "27.0": ("ja", "Bijstand was 146,2 in 2023, 133,4 in 2024 en 134,1 in 2025 per 10.000 inwoners van 18 jaar en ouder, steeds onder het maximum van 164. Arbeidsparticipatie was 74,5%, 74,2% en 74,4%, steeds onder de streefwaarde van 75,2%."),
 "28.0": ("deels", "De streefwaarde voor Wmo-cliënten was 642,5 per 10.000 inwoners. In 2025 had Waalre 590. Die streefwaarde zegt niets over het doel zelf: volwaardig deelnemen."),
 "29.0": ("deels", "Jeugdbescherming was in 2024 0,4%, gelijk aan de streefwaarde van 0,4%. Jeugdhulp was in 2024 15,2%, boven de streefwaarde van maximaal 13,4%. De begroting 2027 noemt voor jeugdhulp 13,1% in 2025, onder de nieuwe streefwaarde van maximaal 13,6%."),
}


# ---------------------------------------------------------------------------------------------------------------------
# A (acceptabel/afgesproken), per doel gemotiveerd uit de stukken: wie het wilde, of het een wettelijke taak is, of het in
# de regio is afgesproken, en hoe de (nieuwe) raad er in 2026 over stemde. Links [tekst](#b:id) wijzen naar besluiten.
# De stemming over de begroting 2025 zelf (november 2024) wordt toegevoegd zodra die besluitenlijst is opgehaald.
RP = "[raadsprogramma 2026-2030](#b:raadsprog), dat alle zes fracties samen schreven en unaniem vaststelden"
A_DOEL = {
 "0.0": ("ja", f"Het {RP}, gaat uit van samenwerken in de regio 'vanuit onze eigen kracht' en vraagt om een strategische agenda over de rol van Waalre in de groeiende regio. Zelfstandigheid wordt nergens ter discussie gesteld."),
 "1.0": ("ja", "Wettelijke taak: elke gemeente moet een rekenkamer hebben (Gemeentewet). De raad nam in 2026 het [rekenkamerrapport 'Ruimte maken voor inwoners'](#b:rekenkamer) zonder stemming over."),
 "2.0": ("ja", f"Bevestigd in het {RP}: 'voorlopig blijven we aangehaakt bij alle regionale overlegtafels'. De raad stemde in 2026 unaniem in met de zienswijzen op de begrotingen van de [GGD](#b:ggd27), de [Veiligheidsregio](#b:vrbzo27), de [Omgevingsdienst](#b:odzob27), de [Metropoolregio](#b:mre27) en [Ergon](#b:ergon27), en met het [opheffen van het PlusTeam](#b:plusteam)."),
 "3.0": ("ja", f"Wettelijke taak (onder meer de basisregistratie personen, paspoorten en rijbewijzen). Het {RP}, vraagt dienstverlening die 'transparant en toegankelijk voor iedereen' is."),
 "4.0": ("ja", f"Het {RP}, noemt veiligheid 'een kerntaak van de gemeente'. De raad stemde unaniem in met de zienswijzen op het [beleidsplan](#b:vrbzo) en de [begroting](#b:vrbzo27) van de Veiligheidsregio en verlengde het [regionale veiligheidsplan](#b:veiligplan) zonder stemming."),
 "5.0": ("deels", f"De koers (Mobiliteitsplan, eerst lopen, fietsen en openbaar vervoer) staat in het {RP}. Over de uitwerking is de raad verdeeld: een [extra ontsluitingsweg voor Ekenrooi-Zuid](#b:ekz-am1) haalde het net niet (7 voor, 8 tegen), een [tweede oost-westverbinding](#b:noord-m3) werd verworpen (3 voor, 12 tegen) en het schrappen van de [doorfietsroute](#b:begr27-a12) ook (6 voor, 10 tegen)."),
 "6.0": ("ja", "Onderhoud van wegen is een basistaak van de gemeente als wegbeheerder. Bij de [begroting 2027](#b:begr27), met algemene stemmen vastgesteld, stelde de raad ook het onderhoudsplan voor bruggen en andere kunstwerken vast."),
 "7.0": ("ja", "Onderdeel van het wegbeheer. Het onderwerp kwam in 2026 niet apart in de raad; het is alleen via de begroting vastgesteld."),
 "8.0": ("ja", f"Het {RP}, vraagt hetzelfde: 'proactief communiceren bij afsluitingen en omleidingen' en dat ook van uitvoerende partijen vragen."),
 "9.0": ("ja", f"Het {RP}, wil toegankelijk en betaalbaar openbaar vervoer, ook buurtbus en taxbus. Het busvervoer zelf valt onder de provincie; Waalre kan dit alleen inbrengen bij nieuwe concessies."),
 "10.0": ("ja", f"Het {RP}, wil 'de aantrekkelijkheid van de dorpscentra behouden en versterken' en de regeldruk voor ondernemers verminderen."),
 "11.0": ("deels", "Doel van de regio Zuidoost-Brabant, niet van Waalre zelf. Waalre doet mee; de raad stemde unaniem in met de [zienswijze op de begroting van de Metropoolregio](#b:mre27)."),
 "12.0": ("ja", f"Het {RP}, wil de recreatieve fiets- en wandelroutes versterken, met oog voor cultuurhistorie en landschap."),
 "13.0": ("ja", "Wettelijke taak: de gemeente moet voor- en vroegschoolse educatie aanbieden aan kinderen met een risico op achterstand. Het raadsprogramma zet in op preventie en vroegsignalering."),
 "13.1": ("ja", "Wettelijke taak (voor- en vroegschoolse educatie). Het onderwerp kwam in 2026 niet apart in de raad."),
 "14.0": ("ja", f"Wettelijke taak: de gemeente zorgt voor de huisvesting van scholen. Het {RP}, wil schoolgebouwen multifunctioneel maken."),
 "15.0": ("ja", f"Het {RP}, heeft 'bijzondere aandacht voor onze jeugd' en wil nauwe samenwerking tussen onderwijs, jongerenwerk, zorg en ouders."),
 "16.0": ("ja", "Wettelijke taak: de gemeente regelt leerlingenvervoer voor wie dat nodig heeft. Het onderwerp kwam in 2026 niet apart in de raad."),
 "16.1": ("ja", "Wettelijke taak (leerlingenvervoer). Het onderwerp kwam in 2026 niet apart in de raad."),
 "17.0": ("ja", "Wettelijke taak (Leerplichtwet). Het onderwerp kwam in 2026 niet apart in de raad."),
 "18.0": ("ja", f"Bevestigd in het {RP}, en uitgewerkt in de [visie Sporten, Bewegen en Spelen](#b:sport), die de raad zonder stemming vaststelde. Ook de [pumptrack](#b:pumptrack) ging zonder stemming door."),
 "19.0": ("ja", f"Het {RP}, wil dat alle scholen meedoen aan de Cultuurloper, maar bekijkt pas bij de begroting of er geld is voor de maatregelen van de Cultuuraanjager."),
 "20.0": ("ja", "Wettelijke taak: de gemeente moet een lokale omroep bekostigen (Mediawet). Het onderwerp kwam in 2026 niet apart in de raad."),
 "20.1": ("ja", "Alleen via de begroting vastgesteld; het raadsprogramma noemt de bibliotheek niet."),
 "21.0": ("ja", f"Het {RP}: 'Waalre is en blijft een groene gemeente'; bestaande bomen waar mogelijk behouden en groen toevoegen."),
 "22.0": ("ja", f"Het {RP}, noemt het sociaal domein 'topprioriteit' en wil de wachttijden 'aantoonbaar' verminderen."),
 "23.0": ("ja", f"Het {RP}, geeft de wijkaanpak 'de hoogste prioriteit'. De raad stemde unaniem in met de [startnotitie Visie op Ontmoeten](#b:ontm)."),
 "24.0": ("ja", "Wettelijke taak (Wet inburgering 2021). De raad stelde de [verordening Participatiewet, schuldhulp en inburgering](#b:pw) met algemene stemmen vast."),
 "25.0": ("ja", "Wettelijke taak (Participatiewet). De raad stelde de [verordening Participatiewet, schuldhulp en inburgering](#b:pw) met algemene stemmen vast."),
 "26.0": ("ja", f"Het {RP}, wil schulden voorkomen door vroegsignalering. De [verordening schuldhulp](#b:pw) is met algemene stemmen vastgesteld."),
 "27.0": ("ja", f"Wettelijke taak (Participatiewet). Het {RP}, wil re-integratie naar werk actief stimuleren. De raad stemde unaniem in met de [zienswijze op de begroting van Ergon](#b:ergon27)."),
 "28.0": ("ja", f"Wettelijke taak (Wmo 2015). Het {RP}, wil mantelzorgers beter ondersteunen. De motie [Zorg om de zorg in Waalre](#b:zorg) werd door alle fracties ingediend en unaniem aangenomen."),
 "29.0": ("ja", "Wettelijke taak (Jeugdwet), regionaal uitgevoerd. De raad stemde unaniem in met de [zienswijze op de begroting van Een 10 voor de Jeugd](#b:jeugd27)."),
 "30.0": ("ja", f"Het {RP}: 'Er wordt blijvend geïnvesteerd in jongerenwerk en veilige ontmoetingsplekken.'"),
 "31.0": ("ja", "Wettelijke taak (Wet publieke gezondheid), uitgevoerd door de GGD. De raad stemde unaniem in met de zienswijze op de [meerjarenvisie van de GGD](#b:ggdvisie)."),
 "32.0": ("ja", f"Wettelijke zorgplichten voor afvalwater, hemelwater en grondwater. Het {RP}, wil water langer vasthouden in de kernen en het buitengebied."),
 "33.0": ("ja", f"Wettelijke taak (inzameling huishoudelijk afval). Het {RP}, wil inwoners blijven stimuleren afval te scheiden."),
 "34.0": ("ja", f"Volgt het landelijke Klimaatakkoord. Het {RP}, wil klimaat aanpakken 'op een voor inwoners toegankelijke en betaalbare manier'. Een motie over [betaalbaar laden](#b:laden) werd ingetrokken."),
 "35.0": ("deels", "Doel van de regio Zuidoost-Brabant, niet van Waalre zelf. Waalre doet mee aan de samenwerkingsagenda van het Stedelijk Gebied Eindhoven."),
 "36.0": ("deels", "Wettelijke taak (Omgevingswet). De uitwerking is niet onomstreden: het [omgevingsplan voor de bebouwde kom](#b:omgp) werd aangenomen met 14 stemmen voor en 3 tegen (VVD), na 14 zienswijzen."),
 "37.0": ("ja", f"Het {RP}, wil 'de aantrekkelijkheid van de dorpscentra behouden en versterken'."),
 "38.0": ("ja", f"Het {RP}, wil een langetermijnvisie op het buitengebied afronden en verstening tegengaan. De raad stemde unaniem in met de [startnotitie voor de noordrand](#b:noord)."),
 "39.0": ("ja", "Alleen via de begroting vastgesteld; het onderwerp kwam in 2026 niet apart in de raad."),
 "40.0": ("deels", f"Het doel zelf staat niet ter discussie: het {RP}, wil de regionale woningbouwopgave uitvoeren. Over de projecten is de raad wel verdeeld: [Ekenrooi-Zuid](#b:ekz) 8 voor en 7 tegen, [The Village](#b:village) 13 voor en 2 tegen. [Hoevenakkers](#b:hoev) en [Waalre-noord fase 3](#b:wn3) gingen met algemene stemmen."),
 "41.0": ("ja", "Wettelijke taak (vergunningen, toezicht en handhaving), deels uitgevoerd door de Omgevingsdienst. De raad stemde unaniem in met de [zienswijze op de begroting van de Omgevingsdienst](#b:odzob27)."),
 "41.1": ("ja", "Wettelijke taak (vergunningen, toezicht en handhaving). Zie hierboven."),
 "42.0": ("ja", "Bedrijfsvoering is een taak van het college; de raad stelt alleen het budget vast. Het raadsprogramma vraagt om 'gezamenlijke bedrijfsvoering en organisatiekracht' in de regio te verkennen."),
 "43.0": ("ja", "Bedrijfsvoering is een taak van het college; de raad stelt alleen het budget vast."),
 "44.0": ("ja", "De raad vroeg hier zelf om: bij de kadernota 2025 vroeg de raad het uitgangspunt 'meerjarig sluitende begroting' minder dwingend toe te passen. De nieuwe raad houdt vast aan een gezonde begroting in de [kaderbrief 2027](#b:kader27) en stelde de [begroting 2027](#b:begr27) met algemene stemmen vast. Eén onderdeel laat de nieuwe raad los: de extra OZB-verhoging (zie de belofte over de OZB)."),
 "45.0": ("ja", f"Het {RP}, wil communiceren 'in begrijpelijke taal' en de dialoog met inwoners vaker opzoeken."),
 "46.0": ("ja", f"Bedrijfsvoering van het college. Het {RP}, ziet digitale innovatie als kans, 'met privacy als fundament'."),
 "47.0": ("ja", "Verplicht: gemeenten moeten de Baseline Informatiebeveiliging Overheid volgen."),
 "48.0": ("ja", "Wettelijke plicht (Algemene verordening gegevensbescherming)."),
 "48.1": ("ja", "Wettelijke plicht (Wet politiegegevens), voor de boa's van de gemeente."),
 "49.0": ("ja", "Interne kwaliteitszorg van het college; alleen via de begroting vastgesteld."),
 "50.0": ("ja", f"Het {RP}, vraagt dienstverlening die toegankelijk is voor iedereen, met aandacht voor digitale en taalvaardigheid."),
}

# R (resultaat): wat kwam ervan terecht volgens de jaarrekening 2025. Handmatig waar de stukken het zeggen;
# de rest wordt in build_doelen.py afgeleid uit streefwaarden en de status van de voornemens.
# Doelen met een eigen norm in de tekst (geen indicator): wat zeggen de jaarstukken over de stand?
MAATSTAF = {
 "6.0": "Volgens de jaarstukken ligt het asfalt gemiddeld op niveau B; de elementenverharding (klinkers en tegels) nog niet.",
 "7.0": "Het doel is 60% led in 2030. De jaarstukken noemen twee standen: 47% bij het doel en 'ruim 56%' in de paragraaf over onderhoud.",
 "33.0": "Of in 2025 55% van het afval is gerecycled, staat niet in de jaarstukken.",
 "34.0": "Hoeveel gebouwen energielabel A of B hebben of aardgasvrij zijn, staat niet in de jaarstukken.",
}
# Getal of jaartal in de doeltekst dat bewust geen norm of termijn is (anders stopt de controle in build_doelen.py).
GEEN_NORM = {
 "11.0": "groeiprognose van de regio", "35.0": "groeiprognose van de regio", "36.0": "ingangsdatum van de Omgevingswet",
 "39.0": "jaar van de visie",
}
RES = {
 "44.0": ("deels", "Deels gehaald. Niet gehaald: de begroting was voor 2025, 2026 en 2027 níet sluitend (op verzoek van de raad) en de solvabiliteit was in 2024 19,6%, net onder de eigen norm van minimaal 20%. In de jaarrekening 2025 was de solvabiliteit 21,8%. De jaarstukken noemen 21,8% nog steeds matig: volgens de VNG-tabel in die stukken is meer dan 50% voldoende, 20 tot 50% matig en minder dan 20% onvoldoende. Wel gehaald: de vrije reserve bleef boven 110% van de risico's en boven € 5 miljoen, en de structurele exploitatieruimte was minimaal 0%. De OZB ging in 2025 met 7,5% extra omhoog, bovenop 3,5% indexering. De jaarrekening 2025 sloot met een overschot van € 2,85 miljoen. Het college wijst op onderbesteding en wil onzekere uitgaven voortaan minder vaak ramen."),
 "28.0": ("nb", "Het aantal Wmo-cliënten zegt niets over het doel zelf (volwaardig meedoen), dus of het doel gehaald is, is niet te zeggen. Van de 12 voornemens zijn er 6 gedaan; 2 lopen nog, 1 is niet gedaan en 3 zijn niet te beoordelen."),
}
