import { esc } from "./util.js";

export const BEGRIPPEN = [
  { id: "motie-vreemd", term: "Motie vreemd aan de orde", vormen: ["motie vreemd aan de orde van de dag", "moties vreemd aan de orde van de dag", "motie vreemd aan de orde", "moties vreemd aan de orde"], uitleg: "Een motie over een onderwerp dat niet op de agenda van die vergadering staat. De raad kan het college daarmee toch om iets vragen." },
  { id: "motie", term: "Motie", vormen: ["moties", "motie"], uitleg: "Een verzoek van de raad aan het college, bijvoorbeeld om iets te onderzoeken of te regelen. Een aangenomen motie is geen wet, maar het college moet er wel op reageren." },
  { id: "amendement", term: "Amendement", vormen: ["amendementen", "amendement"], uitleg: "Een voorstel van raadsleden om een voorstel van het college te wijzigen. De raad stemt eerst over het amendement en daarna over het voorstel." },
  { id: "toezegging", term: "Toezegging", vormen: ["toezeggingen", "toezegging"], uitleg: "Een belofte van het college aan de raad, bijvoorbeeld om iets uit te zoeken of later informatie te sturen." },
  { id: "volger", term: "Volger", vormen: ["toezeggingenvolger", "moties-volger", "motievolger", "volgers", "volger"], uitleg: "Een overzicht waarin je per aangenomen motie en toezegging (belofte van het college) kunt bijhouden wat de gemeenteraad heeft gevraagd, welke deadline geldt en wat de laatste stand van zaken is." },
  { id: "griffier", term: "Griffier", vormen: ["griffier"], uitleg: "De griffier leidt de griffie en helpt de gemeenteraad, niet het college. In Waalre is dat Wouter Ernes. Hij is bereikbaar via griffie@waalre.nl of 040-2282500, onder meer voor inspreken, brieven aan de raad en een burgeragenderingsinitiatief." },
  { id: "griffie", term: "Griffie", vormen: ["griffie"], uitleg: "De griffie is het team dat de gemeenteraad ondersteunt. De griffie helpt bij vergaderingen, agenda's en stukken, en inwoners kunnen er terecht met vragen over de raad, inspreken en brieven. De griffie werkt voor de raad, niet voor het college van burgemeester en wethouders. In Waalre: griffie@waalre.nl of 040-2282500." },
  { id: "college-b-w", term: "College van B&W", vormen: ["college van burgemeester en wethouders", "college van b&w"], uitleg: "Het dagelijks bestuur van de gemeente: de burgemeester en de wethouders. Het college voert uit wat de raad besluit." },
  { id: "b-en-w", term: "B&W", vormen: ["b&w"], uitleg: "Afkorting van burgemeester en wethouders. Samen vormen zij het college, het dagelijks bestuur van de gemeente." },
  { id: "college", term: "College", vormen: ["college"], uitleg: "Het college is het dagelijks bestuur: de burgemeester en de wethouders. Zij bereiden plannen voor en voeren besluiten van de raad uit." },
  { id: "dualisme", term: "Dualisme", vormen: ["dualisme"], uitleg: "De raad en het college hebben elk een eigen rol. De raad stelt de kaders en controleert. Het college bestuurt de dagelijkse gang van zaken." },
  { id: "kaderstellend", term: "Kaderstellend", vormen: ["kaderstellende", "kaderstellend", "kaderstellen", "stelt de kaders", "stellen de kaders", "stelt kaders"], uitleg: "De raad bepaalt de hoofdlijnen: wat de gemeente wil bereiken en hoeveel geld daarvoor is. Dat heet kaderstellen." },
  { id: "controlerend", term: "Controlerend", vormen: ["controlerende", "controlerend", "controleert"], uitleg: "De raad kijkt of het college doet wat is afgesproken, en of het geld goed is besteed." },
  { id: "volksvertegenwoordigend", term: "Volksvertegenwoordigend", vormen: ["volksvertegenwoordigende", "volksvertegenwoordigend", "volksvertegenwoordigen", "vertegenwoordigt de inwoners"], uitleg: "De raad spreekt namens de inwoners. Raadsleden zijn gekozen en horen te weten wat er in de gemeente speelt." },
  { id: "bob", term: "BOB-model", vormen: ["bob-model", "bob-proces", "bob"], uitleg: "De vaste volgorde waarin de raad een onderwerp behandelt: eerst beeldvorming, dan oordeelsvorming, dan besluitvorming." },
  { id: "beeldvorming", term: "Beeldvorming", vormen: ["beeldvormende", "beeldvormend", "beeldvorming"], uitleg: "De eerste stap bij een groot of lastig onderwerp. Raadsleden krijgen feiten en uitleg. Er wordt nog niet besloten." },
  { id: "oordeelsvorming", term: "Oordeelsvorming", vormen: ["oordeelsvormende", "oordeelsvormend", "oordeelsvorming"], uitleg: "De bespreekstap. Fracties stellen vragen en inwoners kunnen inspreken. Daarna kijkt de raad of het voorstel klaar is voor een besluit." },
  { id: "besluitvorming", term: "Besluitvorming", vormen: ["besluitvormende", "besluitvormend", "besluitvorming"], uitleg: "De stap waarin de raad een besluit neemt. Als er debat is, gebeurt dat hier. Daarna stemt de raad." },
  { id: "raadsprogramma", term: "Raadsprogramma", vormen: ["raadsprogramma"], uitleg: "Het plan van de raad voor de komende vier jaar. Daarin staat welke onderwerpen aandacht krijgen en welke keuzes de raad wil maken." },
  { id: "uitvoeringsprogramma", term: "Uitvoeringsprogramma", vormen: ["uitvoeringsprogramma"], uitleg: "Het plan van het college om het raadsprogramma uit te voeren. Daarin staat wat er wanneer gebeurt." },
  { id: "rib", term: "Raadsinformatiebrief", vormen: ["raadsinformatiebrieven", "raadsinformatiebrief", "rib"], uitleg: "Een brief van het college aan de raad over de stand van zaken. De raad neemt daar meestal geen nieuw besluit over." },
  { id: "raadsinformatiebijeenkomst", term: "Raadsinformatiebijeenkomst", vormen: ["raadsinformatiebijeenkomsten", "raadsinformatiebijeenkomst", "raadsinformatieavonden", "raadsinformatieavond"], uitleg: "Een bijeenkomst waarin de raad uitleg krijgt over een groot of gevoelig onderwerp. Er wordt nog niet besloten. Dit is de stap beeldvorming. Als gast kun je hier vragen stellen. Inspreken over een voorstel doe je bij de oordeelsvorming." },
  { id: "ingekomen", term: "Ingekomen stuk", vormen: ["ingekomen stukken", "ingekomen stuk"], uitleg: "Een brief of mail aan de raad, bijvoorbeeld van een inwoner. In Waalre komt die brief geanonimiseerd op de site van de raad. De raadsleden bepalen daarna wat ermee gebeurt: bespreken, doorsturen naar het college, of voor kennisgeving aannemen." },
  { id: "stemverklaring", term: "Stemverklaring", vormen: ["stemverklaringen", "stemverklaring"], uitleg: "Een korte uitleg van een fractie of raadslid waarom zij voor of tegen stemmen. Op deze site staat die uitleg letterlijk." },
  { id: "afwijker", term: "Afwijker", vormen: ["afwijkers", "afwijker"], uitleg: "Een raadslid dat anders stemt dan de rest van de eigen fractie. De fractie heet dan verdeeld." },
  { id: "hoofdelijk", term: "Hoofdelijke stemming", vormen: ["hoofdelijke stemming", "hoofdelijk"], uitleg: "Een stemming waarbij per fractie, of per raadslid, wordt vastgelegd wie voor en wie tegen is." },
  { id: "algemene-stemmen", term: "Algemene stemmen", vormen: ["algemene stemmen"], uitleg: "De raad neemt het voorstel aan zonder dat per fractie wordt opgeschreven wie voor of tegen was. Uit de stukken blijkt wel dat het is aangenomen." },
  { id: "fractie", term: "Fractie", vormen: ["fracties", "fractie"], uitleg: "De raadsleden van één partij samen. In de raad stemt een fractie meestal als groep." },
  { id: "fractievertegenwoordiger", term: "Fractievertegenwoordiger", vormen: ["fractievertegenwoordigers", "fractievertegenwoordiger"], uitleg: "Iemand die een fractie helpt bij het raadswerk. Deze persoon is niet gekozen en mag in de raadsvergadering niet stemmen." },
  { id: "commissielid", term: "Commissielid", vormen: ["commissieleden", "commissielid"], uitleg: "Iemand die een raadscommissie helpt een onderwerp voor te bereiden. In Waalre gebeurt veel voorbereiding in de BOB-bijeenkomsten." },
  { id: "presidium", term: "Presidium", vormen: ["presidium"], uitleg: "Een overleg van de voorzitter van de raad met de fractievoorzitters. Daar wordt onder meer de agenda van de raad voorbereid." },
  { id: "rekenkamer", term: "Rekenkamer", vormen: ["rekenkamer"], uitleg: "Een onafhankelijke commissie die onderzoekt of het beleid van de gemeente werkt en of het geld goed is besteed. De rekenkamer helpt de raad bij het controleren." },
  { id: "auditcommissie", term: "Auditcommissie", vormen: ["auditcommissie"], uitleg: "Een commissie van de raad die meekijkt naar de controle van de jaarstukken en naar de accountant." },
  { id: "bbv", term: "BBV", vormen: ["bbv"], uitleg: "Het Besluit begroting en verantwoording. Dat zijn de landelijke regels voor hoe een gemeente haar begroting en jaarstukken opstelt." },
  { id: "taakveld", term: "Taakveld", vormen: ["taakvelden", "taakveld"], uitleg: "Een vast onderwerp in de begroting dat alle gemeenten gebruiken, zoals jeugdhulp of afval. Zo kun je gemeenten beter vergelijken." },
  { id: "begroting", term: "Begroting", vormen: ["begrotingen", "begroting"], uitleg: "Het plan van de gemeente voor inkomsten en uitgaven in een jaar. De raad stelt de begroting vast." },
  { id: "jaarstukken", term: "Jaarstukken", vormen: ["jaarstukken"], uitleg: "Het verslag achteraf: wat de gemeente heeft gedaan en wat het echt heeft gekost. De jaarstukken bestaan uit de jaarrekening en het jaarverslag." },
  { id: "jaarrekening", term: "Jaarrekening", vormen: ["jaarrekening"], uitleg: "Het financiële deel van de jaarstukken. Daarin staat wat de gemeente werkelijk heeft ontvangen en uitgegeven." },
  { id: "solvabiliteit", term: "Solvabiliteit", vormen: ["solvabiliteit"], uitleg: "Een maat voor hoe stevig de gemeente er financieel voor staat. Het laat zien welk deel van wat de gemeente bezit echt van de gemeente is, en niet geleend." },
  { id: "weerstandsvermogen", term: "Weerstandsvermogen", vormen: ["weerstandsvermogen"], uitleg: "Het geld en de ruimte die de gemeente heeft om tegenvallers op te vangen, zonder meteen te moeten bezuinigen." },
  { id: "lasten", term: "Lasten", vormen: ["lasten"], uitleg: "De uitgaven van de gemeente.", stil: true },
  { id: "baten", term: "Baten", vormen: ["baten"], uitleg: "De inkomsten van de gemeente.", stil: true },
  { id: "overhead", term: "Overhead", vormen: ["overhead"], uitleg: "Kosten die niet bij één taak horen, zoals het gemeentehuis, computers en algemene ondersteuning." },
  { id: "reserve", term: "Reserve", vormen: ["reserves", "reserve"], uitleg: "Geld dat de gemeente apart zet voor later, bijvoorbeeld voor een groot project of een tegenvaller." },
  { id: "begrotingswijziging", term: "Begrotingswijziging", vormen: ["begrotingswijzigingen", "begrotingswijziging"], uitleg: "Een aanpassing van de begroting tijdens het jaar, als inkomsten of uitgaven anders uitpakken dan gepland." },
  { id: "tussenrapportage", term: "Tussenrapportage", vormen: ["tussenrapportage"], uitleg: "Een tussentijds verslag over hoe de begroting loopt, vaak met voorstellen om bedragen bij te stellen." },
  { id: "kaderbrief", term: "Kaderbrief", vormen: ["kaderbrief"], uitleg: "Een brief met de uitgangspunten voor de begroting van het volgende jaar. De raad bespreekt daarmee de hoofdlijnen voordat de begroting er ligt." },
  { id: "grondexploitatie", term: "Grondexploitatie", vormen: ["grondexploitatie"], uitleg: "De rekening van een bouwproject: de gemeente koopt grond, maakt die bouwrijp en verkoopt die weer. Het verschil is winst of verlies." },
  { id: "omgevingsplan", term: "Omgevingsplan", vormen: ["omgevingsplan"], uitleg: "De regels van de gemeente voor wat waar gebouwd en gedaan mag worden, bijvoorbeeld wonen, werken of groen." },
  { id: "omgevingsvisie", term: "Omgevingsvisie", vormen: ["omgevingsvisie"], uitleg: "De lange-termijnvisie van de gemeente op de ruimte: waar woningen, wegen, groen en bedrijven een plek krijgen." },
  { id: "apv", term: "APV", vormen: ["apv"], uitleg: "De algemene plaatselijke verordening. Dat zijn de lokale regels voor bijvoorbeeld evenementen, overlast en openbare orde." },
  { id: "ozb", term: "OZB", vormen: ["ozb"], uitleg: "Onroerendezaakbelasting. Eigenaren van huizen en andere gebouwen betalen die belasting aan de gemeente." },
  { id: "dpia", term: "DPIA", vormen: ["dpia's", "dpia’s", "dpia"], uitleg: "Een onderzoek naar privacyrisico's voordat de gemeente persoonsgegevens gaat gebruiken. De afkorting komt uit het Engels: data protection impact assessment." },
  { id: "bio", term: "BIO", vormen: ["bio"], uitleg: "De Baseline Informatiebeveiliging Overheid. Dat is de landelijke norm voor hoe een gemeente haar computers en gegevens moet beveiligen." },
  { id: "wpg", term: "Wpg", vormen: ["wpg"], uitleg: "De Wet politiegegevens. Die wet regelt hoe gegevens van de politie en van boa's mogen worden gebruikt en bewaard." },
  { id: "smart-c", term: "SMART-C", vormen: ["smart-c"], uitleg: "SMART-C toetst of een doel specifiek, meetbaar, acceptabel, realistisch en tijdgebonden is, volgens de maatstaf van de Rekenkamer Rotterdam. De C staat voor consistentie: komt hetzelfde doel uit de jaarstukken ongewijzigd terug in de begroting van het volgende jaar?" },
  { id: "smart", term: "SMART", vormen: ["smart"], uitleg: "Een doel is SMART als het specifiek, meetbaar, acceptabel, realistisch en tijdgebonden is. Dan kun je later nagaan of het gelukt is." },
  { id: "consistentie", term: "Consistentie", vormen: ["consistentie", "consistent"], uitleg: "De vraag of hetzelfde doel in verschillende stukken hetzelfde betekent. Hier gaat het om de jaarstukken 2025 en de begroting 2027." },
  { id: "sdg", term: "SDG", vormen: ["sdg's", "sdg’s", "sdgs", "sdg"], uitleg: "Een van de 17 duurzame ontwikkelingsdoelen van de Verenigde Naties, zoals goede gezondheid of sterke publieke diensten." },
  { id: "subdoel", term: "Subdoel", vormen: ["subdoelen", "subdoel"], uitleg: "Een concretere afspraak onder een SDG. Die afspraken heten ook targets, bijvoorbeeld 16.7 over inspraak bij besluiten." },
  { id: "zienswijze", term: "Zienswijze", vormen: ["zienswijzen", "zienswijze"], uitleg: "Een formele reactie, bijvoorbeeld van de raad op de begroting van een samenwerking zoals de GGD. Het is geen gewoon raadsbesluit over eigen beleid." },
  { id: "hamerstuk", term: "Hamerstuk", vormen: ["hamerstukken", "hamerstuk"], uitleg: "Een voorstel waarover de raad niet meer debatteert, omdat alle fracties het eens zijn. Het wordt dan zonder stemming aangenomen." },
  { id: "bespreekstuk", term: "Bespreekstuk", vormen: ["bespreekstukken", "bespreekstuk"], uitleg: "Een voorstel waarover de raad nog wil praten voordat hij besluit." },
  { id: "raadsvoorstel", term: "Raadsvoorstel", vormen: ["raadsvoorstellen", "raadsvoorstel"], uitleg: "Een voorstel van het college waarover de gemeenteraad moet besluiten." },
  { id: "verordening", term: "Verordening", vormen: ["verordeningen", "verordening"], uitleg: "Een regel van de gemeente die de raad vaststelt. Inwoners en organisaties moeten zich daaraan houden." },
  { id: "wmo", term: "Wmo", vormen: ["wmo"], uitleg: "De Wet maatschappelijke ondersteuning. Die wet regelt hulp van de gemeente zodat mensen zo lang mogelijk zelfstandig kunnen wonen." },
  { id: "sociaal-domein", term: "Sociaal domein", vormen: ["sociaal domein"], uitleg: "Alles wat de gemeente regelt rond zorg, jeugd, werk en inkomen." },
  { id: "inspreken", term: "Inspreken", vormen: ["inspreekrecht", "inspreken", "inspreekt"], kort: "Inspreken is kort zeggen wat je van een voorstel vindt. In Waalre kan dat alleen bij de oordeelsvorming, over een onderwerp op die agenda. Meld je uiterlijk 24 uur van tevoren bij de griffie, met naam, adres, telefoonnummer en onderwerp. Als richtlijn krijg je maximaal 5 minuten. Inspreken kan niet over bezwaar, benoemingen, klachten of de besluitenlijst.", uitleg: "Inspreken betekent: in de vergadering kort zeggen wat je van een voorstel vindt. In Waalre kan dat alleen tijdens een oordeelsvormende bijeenkomst, over een onderwerp dat dan op de agenda staat. Tijdens de besluitvormende raadsvergadering kun je niet inspreken. Bij een raadsinformatieavond kun je als gast wel vragen stellen. Meld je uiterlijk 24 uur voor de vergadering aan bij de griffier, via griffie@waalre.nl of 040-2282500. Vermeld je naam, adres, telefoonnummer en het onderwerp. Als richtlijn is er 30 minuten spreektijd voor alle insprekers samen, en maximaal 5 minuten per inspreker per onderwerp. De voorzitter kan daarvan afwijken. Je spreekt op een vast moment, in de volgorde van aanmelding. De vergadering is in Het Huis van Waalre, Koningin Julianalaan 19, 5582 JV Waalre, en is ook live te volgen via waalre.bestuurlijkeinformatie.nl. Inspreken kan niet over een besluit waartegen bezwaar of beroep openstaat of openstond, over benoemingen of voordrachten van personen, over gedrag waarover je een klacht kunt of kon indienen, en niet over een besluitenlijst die nog moet worden vastgesteld. Staat je onderwerp niet op de agenda, of schrijf je liever? Stuur een brief of mail aan De gemeenteraad van Waalre. Als inwoner van 16 jaar of ouder kun je met genoeg steun ook een burgeragenderingsinitiatief doen. Overleg daarvoor eerst met de griffier." },
  { id: "besluitenlijst", term: "Besluitenlijst", vormen: ["besluitenlijsten", "besluitenlijst"], uitleg: "Het officiële overzicht van wat de raad in een vergadering heeft besloten, vaak met de uitslag van stemmingen. De griffier stelt de lijst op. Over een besluitenlijst die nog moet worden vastgesteld, kun je niet inspreken." },
  { id: "burgeragendering", term: "Burgeragenderingsinitiatief", vormen: ["burgeragenderingsinitiatieven", "burgeragenderingsinitiatief"], uitleg: "Een verzoek van inwoners om een nieuw onderwerp op de agenda van de raad te zetten. In Waalre kan dat als je inwoner bent, minstens 16 jaar, en genoeg steun hebt van andere inwoners. Overleg eerst met de griffier. Dit is iets anders dan inspreken over een onderwerp dat al op de agenda staat." },
  { id: "gemeenschappelijke-regeling", term: "Gemeenschappelijke regeling", vormen: ["gemeenschappelijke regelingen", "gemeenschappelijke regeling"], uitleg: "Een samenwerking van gemeenten, bijvoorbeeld voor de GGD of de veiligheidsregio. De raad van elke gemeente houdt daar invloed op." },
  { id: "streefwaarde", term: "Streefwaarde", vormen: ["streefwaarden", "streefwaarde"], uitleg: "Het getal dat de gemeente zelf wil halen. Zonder zo'n getal is later lastig te zien of een doel gelukt is." },
  { id: "indicator", term: "Indicator", vormen: ["indicatoren", "indicator"], uitleg: "Een meetcijfer, bijvoorbeeld het aandeel jongeren met jeugdhulp. Daarmee kun je zien hoe Waalre ervoor staat, vaak naast een gemiddelde van andere gemeenten." },
  { id: "amigo", term: "Amigo-gemeenten", vormen: ["amigo-gemeenten", "amigo-gemeente", "amigo"], uitleg: "Vijf gemeenten waarmee Waalre zich in de jaarstukken vergelijkt. De begroting 2027 noemt ze: Veldhoven, Son en Breugel, Nuenen, Gerwen en Nederwetten, Vught en Oisterwijk. De jaarstukken zelf geven alleen het gemiddelde, zonder die namen." },
  { id: "aanbeveling", term: "Aanbeveling", vormen: ["aanbevelingen", "aanbeveling"], uitleg: "Een advies, vaak van de rekenkamer, over wat de gemeente beter kan doen. De raad kan het college vragen daarmee aan de slag te gaan." },
  { id: "wethouder", term: "Wethouder", vormen: ["wethouders", "wethouder"], uitleg: "Een lid van het college. Een wethouder is verantwoordelijk voor een aantal onderwerpen, zoals zorg of wonen." },
  { id: "burgemeester", term: "Burgemeester", vormen: ["burgemeester"], uitleg: "De burgemeester is voorzitter van de raad en van het college. De burgemeester wordt niet gekozen door de inwoners, maar benoemd." },
  { id: "raadslid", term: "Raadslid", vormen: ["raadsleden", "raadslid"], uitleg: "Een gekozen lid van de gemeenteraad. Raadsleden besluiten over de hoofdlijnen en controleren het college." },
  { id: "bespreekavond", term: "Bespreekavond", vormen: ["bespreekavond"], uitleg: "De avond waarop de raad een voorstel bespreekt, vóór de vergadering waarin wordt besloten. In Waalre is dat meestal de oordeelsvormende bijeenkomst." },
  { id: "raadsvergadering", term: "Raadsvergadering", vormen: ["raadsvergaderingen", "raadsvergadering"], uitleg: "De openbare vergadering waarin de gemeenteraad debatteert en besluiten neemt." },
  { id: "ibabs", term: "iBabs", vormen: ["ibabs"], uitleg: "Het systeem waarin de gemeente agenda's, stukken en besluiten van de raad publiceert." },
  { id: "portefeuillehouder", term: "Portefeuillehouder", vormen: ["portefeuillehouder"], uitleg: "De wethouder of burgemeester die over een bepaald onderwerp gaat en daarover in de raad het woord voert." },
  { id: "budgetrecht", term: "Budgetrecht", vormen: ["budgetrecht"], uitleg: "Het recht van de raad om te bepalen waar het geld van de gemeente naartoe gaat. Dat gebeurt vooral via de begroting." },
  { id: "a-voorstel", term: "A-voorstel", vormen: ["a-voorstel", "a-voorstellen"], uitleg: "Een voorstel waarover minstens één fractie nog wil debatteren voordat de raad besluit." },
  { id: "b-voorstel", term: "B-voorstel", vormen: ["b-voorstel", "b-voorstellen"], uitleg: "Een voorstel waar alle fracties het mee eens zijn. De raad debatteert er niet meer over. Het heet ook hamerstuk." },
  { id: "reactieformulier", term: "Reactieformulier", vormen: ["reactieformulier"], uitleg: "Het verslag van de oordeelsvorming. Daarin staan de vragen van de raad, de antwoorden van het college en de toezeggingen." },
  { id: "voornemen", term: "Voornemen", vormen: ["voornemens", "voornemen"], uitleg: "Een concrete actie die de gemeente wilde doen. In de jaarstukken staat of die actie is gedaan, deels is gedaan of nog loopt." },
  { id: "afgestemd", term: "Afgestemd", vormen: ["afgestemd"], uitleg: "In de SMART-C-toets betekent dit: de raad heeft het doel vastgesteld, ook als dat samen met de begroting gebeurde." },
  { id: "basislaag", term: "Basislaag", vormen: ["basislaag"], uitleg: "Het deel van de site dat voor elke gemeente automatisch kan worden gevuld: vergaderingen, stukken, geld per taakveld en een eerste koppeling met de SDG's." },
  { id: "verdiepingslaag", term: "Verdiepingslaag", vormen: ["verdiepingslaag", "verdieping"], uitleg: "Het deel van de site dat per gemeente extra wordt nagelopen: echt stemgedrag, letterlijke stemverklaringen, de SMART-C-toets, moties en dossiers." },
];

const OP_ID = Object.fromEntries(BEGRIPPEN.map((item) => [item.id, item]));
const VORMEN = BEGRIPPEN.filter((item) => !item.stil).flatMap((item) => item.vormen.map((vorm) => ({ id: item.id, vorm: vorm.toLowerCase() })))
  .sort((a, b) => b.vorm.length - a.vorm.length);
const BLOK = "article, details, section, .answer, footer";

const SKIP = "button, select, option, textarea, input, label, .sdg, .begrip, .begrip-info, script, style";

let openKnop = null;
let vast = false;
let viaFocus = false;
let sluitTimer = 0;
let negeerPopLeave = false;
let sluitSdg = () => {};

function annuleerSluit() {
  if (!sluitTimer) return;
  clearTimeout(sluitTimer);
  sluitTimer = 0;
}

function planSluit() {
  annuleerSluit();
  sluitTimer = setTimeout(() => {
    sluitTimer = 0;
    if (!vast) sluitBegrip();
  }, 220);
}

export function koppelSdgSluiter(fn) {
  sluitSdg = fn;
}

function isGrens(teken) {
  return !teken || !/[\p{L}\p{N}]/u.test(teken);
}

function vindTreffers(tekst) {
  const laag = tekst.toLowerCase();
  const bezet = Array(tekst.length).fill(false);
  const treffers = [];
  for (const { id, vorm } of VORMEN) {
    let start = 0;
    while (start <= laag.length - vorm.length) {
      const index = laag.indexOf(vorm, start);
      if (index < 0) break;
      const eind = index + vorm.length;
      const vrij = !bezet.slice(index, eind).some(Boolean);
      if (vrij && isGrens(tekst[index - 1]) && isGrens(tekst[eind])) {
        for (let i = index; i < eind; i += 1) bezet[i] = true;
        treffers.push({ index, eind, id });
      }
      start = index + 1;
    }
  }
  return treffers.sort((a, b) => a.index - b.index);
}

export function verrijkBegrippen(root) {
  if (!root) return;
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
    acceptNode(node) {
      if (!node.nodeValue || !node.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
      if (node.parentElement?.closest(SKIP)) return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT;
    },
  });
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  const gezien = new Map();
  for (const node of nodes) {
    const blok = node.parentElement?.closest(BLOK) || node.parentElement;
    const inLink = Boolean(node.parentElement?.closest("a"));
    const eigenKaart = node.parentElement?.closest(".begrip-lijst article");
    const eigenKaartId = eigenKaart?.id?.replace(/^begrip-/, "") || "";
    const eigenPop = node.parentElement?.closest("#begrip-pop")?.dataset.uitlegVan || "";
    if (node.parentElement?.closest(".begrip-lijst h2, #begrip-pop h3")) continue;
    const al = gezien.get(blok) || new Set();
    const treffers = [];
    for (const treffer of vindTreffers(node.nodeValue)) {
      if (treffer.id === eigenKaartId || treffer.id === eigenPop) continue;
      if (treffer.id !== "smart-c" && al.has(treffer.id)) continue;
      al.add(treffer.id);
      treffers.push(treffer);
    }
    if (!treffers.length) continue;
    gezien.set(blok, al);
    const frag = document.createDocumentFragment();
    let cursor = 0;
    for (const treffer of treffers) {
      if (treffer.index > cursor) frag.append(node.nodeValue.slice(cursor, treffer.index));
      const tekst = node.nodeValue.slice(treffer.index, treffer.eind);
      if (inLink) {
        const term = document.createElement("span");
        term.className = "begrip begrip-in-link";
        term.dataset.begrip = treffer.id;
        term.tabIndex = 0;
        term.setAttribute("aria-haspopup", "dialog");
        term.setAttribute("aria-expanded", "false");
        term.textContent = tekst;
        const info = document.createElement("span");
        info.className = "begrip-info";
        info.dataset.begrip = treffer.id;
        info.tabIndex = 0;
        info.setAttribute("role", "button");
        info.setAttribute("aria-label", `Uitleg: ${OP_ID[treffer.id].term}`);
        info.setAttribute("aria-haspopup", "dialog");
        info.setAttribute("aria-expanded", "false");
        frag.append(term, info);
      } else {
        const knop = document.createElement("button");
        knop.type = "button";
        knop.className = "begrip";
        knop.dataset.begrip = treffer.id;
        knop.setAttribute("aria-haspopup", "dialog");
        knop.setAttribute("aria-expanded", "false");
        knop.textContent = tekst;
        frag.append(knop);
      }
      cursor = treffer.eind;
    }
    if (cursor < node.nodeValue.length) frag.append(node.nodeValue.slice(cursor));
    node.parentNode.replaceChild(frag, node);
  }
}

function pop() {
  return document.getElementById("begrip-pop");
}

function plaats(knop) {
  const box = pop();
  const rect = knop.getBoundingClientRect();
  const width = box.offsetWidth;
  const height = box.offsetHeight;
  let left = rect.left;
  let top = rect.bottom + 4;
  if (left + width > window.innerWidth - 12) left = window.innerWidth - width - 12;
  if (left < 12) left = 12;
  if (top + height > window.innerHeight - 12) top = rect.top - height - 4;
  if (top < 12) top = 12;
  if (top + height > window.innerHeight - 12) top = Math.max(12, window.innerHeight - height - 12);
  box.style.left = `${left}px`;
  box.style.top = `${top}px`;
}

function toon(knop, pin) {
  const begrip = OP_ID[knop.dataset.begrip];
  if (!begrip) return;
  sluitSdg();
  annuleerSluit();
  const box = pop();
  box.hidden = false;
  negeerPopLeave = true;
  box.dataset.uitlegVan = begrip.id;
  box.innerHTML = `<h3 id="begrip-pop-title">${esc(begrip.term)}</h3><p>${esc(begrip.kort || begrip.uitleg)}</p><p class="begrip-meer"><a href="/begrippen#${esc(begrip.id)}">Alle begrippen</a></p>`;
  verrijkBegrippen(box);
  bindBegrippen(box);
  if (openKnop && openKnop !== knop) {
    openKnop.setAttribute("aria-expanded", "false");
    openKnop.removeAttribute("aria-describedby");
  }
  openKnop = knop;
  vast = pin;
  knop.setAttribute("aria-expanded", "true");
  knop.setAttribute("aria-describedby", "begrip-pop");
  plaats(knop);
  requestAnimationFrame(() => { negeerPopLeave = false; });
  const link = box.querySelector("a");
  link?.addEventListener("click", (event) => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    const doel = link.getAttribute("href") || "/begrippen";
    sluitBegrip();
    history.pushState({}, "", doel);
    window.dispatchEvent(new PopStateEvent("popstate"));
  });
}

export function sluitBegrip() {
  const box = pop();
  if (!box) return;
  annuleerSluit();
  box.hidden = true;
  box.innerHTML = "";
  delete box.dataset.uitlegVan;
  if (openKnop) {
    openKnop.setAttribute("aria-expanded", "false");
    openKnop.removeAttribute("aria-describedby");
  }
  openKnop = null;
  vast = false;
  viaFocus = false;
}

export function bindBegrippen(root = document) {
  root.querySelectorAll("[data-begrip]").forEach((knop) => {
    if (knop.dataset.gebonden) return;
    knop.dataset.gebonden = "1";
    knop.addEventListener("mouseenter", () => {
      annuleerSluit();
      if (!vast || knop.closest("#begrip-pop")) toon(knop, false);
    });
    knop.addEventListener("mouseleave", () => { if (!vast) planSluit(); });
    knop.addEventListener("focus", () => {
      viaFocus = true;
      toon(knop, true);
    });
    knop.addEventListener("click", (event) => {
      const inLink = Boolean(knop.closest("a"));
      const info = knop.classList.contains("begrip-info");
      if (inLink && !info) return;
      event.preventDefault();
      event.stopPropagation();
      if (openKnop === knop && vast && !viaFocus) sluitBegrip();
      else toon(knop, true);
      viaFocus = false;
    });
    if (knop.classList.contains("begrip-info")) {
      knop.addEventListener("keydown", (event) => {
        if (event.key !== "Enter" && event.key !== " ") return;
        event.preventDefault();
        event.stopPropagation();
        toon(knop, true);
      });
    }
    if (knop.classList.contains("begrip-in-link")) {
      knop.addEventListener("keydown", (event) => {
        if (event.key !== "Enter") return;
        const link = knop.closest("a");
        if (!link) return;
        event.preventDefault();
        link.click();
      });
    }
  });
}

export function initBegrippen() {
  const box = pop();
  box?.addEventListener("mouseenter", annuleerSluit);
  box?.addEventListener("mousemove", annuleerSluit);
  box?.addEventListener("mouseleave", () => { if (!vast && !negeerPopLeave) planSluit(); });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") sluitBegrip();
  });
  document.addEventListener("click", (event) => {
    const box = pop();
    if (!box || box.hidden) return;
    if (box.contains(event.target) || event.target.closest?.("[data-begrip]")) return;
    sluitBegrip();
  });
  document.addEventListener("mousemove", (event) => {
    const box = pop();
    if (!box || box.hidden || vast) return;
    if (box.contains(event.target) || event.target.closest?.("[data-begrip]")) {
      annuleerSluit();
      return;
    }
    planSluit();
  });
  window.addEventListener("resize", () => { if (openKnop && !pop().hidden) plaats(openKnop); });
  window.addEventListener("scroll", () => { if (openKnop && !pop().hidden) plaats(openKnop); }, true);
}

export function paginaBegrippen() {
  const items = [...BEGRIPPEN].sort((a, b) => a.term.localeCompare(b.term, "nl"));
  return `
    <section class="stack begrippen">
      <p class="eyebrow">Uitleg in gewone taal</p>
      <h1>Begrippen</h1>
      <p class="lead">Moeilijke woorden uit de raad, de stukken en de begroting. Op de site kun je zo'n woord aantikken voor dezelfde uitleg.</p>
      <label class="zoek-begrip">Zoek een begrip
        <input id="begrip-zoek" type="search" placeholder="Bijvoorbeeld motie of taakveld" autocomplete="off" />
      </label>
      <p class="muted" id="begrip-telling">${BEGRIPPEN.length} begrippen</p>
      <div class="begrip-lijst" id="begrippen-lijst">
        ${items.map((item) => `<article class="card" id="begrip-${esc(item.id)}" data-zoek="${esc(`${item.term} ${item.kort || ""} ${item.uitleg} ${item.vormen.join(" ")}`.toLowerCase())}"><h2>${esc(item.term)}</h2><p>${esc(item.uitleg)}</p></article>`).join("")}
      </div>
    </section>`;
}

export function bindBegrippenPagina() {
  const input = document.getElementById("begrip-zoek");
  const lijst = document.getElementById("begrippen-lijst");
  const telling = document.getElementById("begrip-telling");
  if (!input || !lijst) return;
  const filter = () => {
    const q = input.value.trim().toLowerCase();
    let zichtbaar = 0;
    lijst.querySelectorAll("[data-zoek]").forEach((kaart) => {
      const raak = !q || kaart.dataset.zoek.includes(q);
      kaart.hidden = !raak;
      if (raak) zichtbaar += 1;
    });
    if (!q) telling.textContent = `${BEGRIPPEN.length} begrippen`;
    else if (!zichtbaar) telling.textContent = "Geen begrip gevonden.";
    else telling.textContent = `${zichtbaar} van de ${BEGRIPPEN.length} begrippen`;
  };
  input.addEventListener("input", filter);
  const id = decodeURIComponent(location.hash.replace(/^#/, ""));
  const kaart = id ? document.getElementById(`begrip-${id}`) : null;
  if (!kaart) return;
  kaart.classList.add("begrip-doel");
  kaart.scrollIntoView({ block: "center" });
}
