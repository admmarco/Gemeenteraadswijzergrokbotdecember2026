import { bindSdg, initSdg, koppelBegripSluiter, sdgBadge, sdgLijst, sluitSdg, zetTargets } from "./sdg.js";
import {
  bindBegrippen, bindBegrippenPagina, initBegrippen, koppelSdgSluiter, paginaBegrippen, sluitBegrip, verrijkBegrippen,
} from "./begrippen.js";
import {
  datum, esc, euroDuizend, getal, laadJson, linkify, statusLabel, stemwijzeLabel, uitkomstLabel, veiligUrl,
} from "./util.js";

const NAV = [
  ["", "Start"],
  ["dossiers", "Dossiers"],
  ["besluiten", "Besluiten"],
  ["smart", "SMART-C"],
  ["geld", "Geld & doelen"],
  ["moties", "Moties"],
];

const SMART_NAMEN = {
  S: "Specifiek",
  M: "Meetbaar",
  A: "Acceptabel / afgestemd",
  R: "Realistisch",
  T: "Tijdgebonden",
  C: "Consistentie",
};

const staat = {
  register: null,
  officieel: null,
  waalre: null,
};

function pad() {
  return location.pathname.replace(/\/+$/, "") || "/";
}

function ga(url) {
  history.pushState({}, "", url);
  const actief = document.activeElement;
  const naam = actief?.getAttribute?.("name");
  const formulier = actief?.form?.id;
  render().then(() => {
    if (!naam || !formulier) return;
    const veld = document.querySelector(`#${formulier} [name="${naam}"]`);
    if (!veld) return;
    veld.focus();
    if (veld.setSelectionRange && veld.value) veld.setSelectionRange(veld.value.length, veld.value.length);
  });
}

function huidigDeel() {
  const parts = pad().split("/").filter(Boolean);
  return { gemeente: parts[0] || "", pagina: parts[1] || "", id: parts[2] || "" };
}

async function register() {
  if (!staat.register) staat.register = await laadJson("/data/municipalities.json");
  if (!staat.officieel) {
    staat.officieel = await laadJson("/data/sdg_targets.json");
    zetTargets(staat.officieel);
  }
  return staat.register;
}

async function waalreData() {
  if (staat.waalre) return staat.waalre;
  const [data, dossiers, geld, doelen, moties, traject, toets] = await Promise.all([
    laadJson("/data/waalre/data.json"),
    laadJson("/data/waalre/dossiers.json"),
    laadJson("/data/waalre/geld.json"),
    laadJson("/data/waalre/doelen.json"),
    laadJson("/data/waalre/moties.json"),
    laadJson("/data/waalre/traject.json"),
    laadJson("/data/waalre/toets.json"),
  ]);
  const kort = {};
  for (const bron of [data.targets, geld.targets, doelen.targets]) {
    for (const [key, value] of Object.entries(bron || {})) {
      kort[key] = { tekst: staat.officieel[key] || value.tekst, kort: value.kort };
    }
  }
  zetTargets(staat.officieel, kort);
  const themaVan = {};
  for (const [id, dossier] of Object.entries(dossiers.dossiers)) {
    for (const besluit of dossier.besluiten || []) {
      themaVan[besluit.id] = themaVan[besluit.id] || [];
      themaVan[besluit.id].push({ id, titel: dossier.titel });
    }
  }
  staat.waalre = { data, dossiers, geld, doelen, moties, traject, toets, themaVan };
  return staat.waalre;
}

function logo() {
  return `<img src="/logo.svg" width="44" height="44" alt="" />`;
}

function schil({ titel, gemeente, pagina, inhoud }) {
  const naam = gemeente ? gemeente.naam : "";
  const nav = gemeente
    ? `<nav class="nav wrap" aria-label="Waalre">${NAV.map(([slug, label]) => {
        const href = slug ? `/waalre/${slug}` : "/waalre";
        const current = (pagina || "") === slug ? ' aria-current="page"' : "";
        return `<a href="${href}"${current}>${label}</a>`;
      }).join("")}</nav>`
    : "";
  document.title = titel;
  return `
    <header class="site-header">
      <div class="wrap brandbar">
        <a class="brand" href="/">
          ${logo()}
          <span><strong>Gemeenteraadswijzer</strong><span>${naam ? esc(naam) : "Gemeenteraden, uitgelegd voor inwoners"}</span></span>
        </a>
        <div class="header-actions">
          ${gemeente ? `<a class="btn" href="/">Andere gemeente</a>` : `<a class="btn primary" href="/waalre">Naar Waalre</a>`}
        </div>
      </div>
      ${nav}
    </header>
    <main id="inhoud"><div class="wrap">${inhoud}</div></main>
    <footer class="footer"><div class="wrap">
      Gemeenteraadswijzer is een onafhankelijk overzicht. Feiten komen uit openbare raadsstukken. Samenvattingen en SDG-koppelingen zijn interpretaties.
      Er staan geen scores, rapportcijfers of rangordes van fracties op deze site.
      <a href="/begrippen">Uitleg van moeilijke woorden</a>
      ${gemeente ? ` Bronnen voor Waalre: besluitenlijsten en stukken via waalre.nl, <a href="https://waalre.bestuurlijkeinformatie.nl">waalre.bestuurlijkeinformatie.nl</a> en iBabs. Gegevens bijgewerkt tot ${esc(staat.waalre?.data?.bijgewerkt || "2026-12-05")}.` : ""}
    </div></footer>`;
}

function externe(url, label) {
  const safe = veiligUrl(url);
  if (!safe) return esc(label);
  return `<a href="${esc(safe)}" target="_blank" rel="noopener">${esc(label)}</a>`;
}

function fractieWebsite(info) {
  const safe = veiligUrl(info?.website || "");
  if (!safe) return "";
  let host = "Website";
  try { host = new URL(safe).hostname.replace(/^www\./, ""); } catch { host = "Website"; }
  return `<a class="fractie-site" href="${esc(safe)}" target="_blank" rel="noopener noreferrer" aria-label="Website van ${esc(info.naam)}, opent in een nieuw tabblad">${esc(host)} <span aria-hidden="true">↗</span></a>`;
}

function bronTekst(tekst) {
  return esc(tekst || "")
    .replace(/\[([^\]]+)\]\(#b:([A-Za-z0-9._-]+)\)/g, '<a href="/waalre/besluiten/$2">$1</a>')
    .replace(/\[([^\]]+)\]\((https:\/\/[^)\s]+)\)/g, (_, label, url) => {
      const safe = veiligUrl(url.replace(/&amp;/g, "&"));
      return safe ? `<a href="${esc(safe)}" target="_blank" rel="noopener">${label}</a>` : label;
    });
}

function vergelijkNoot() {
  return `<p class="vergelijk-noot">De jaarstukken 2025 zetten naast Waalre twee gemiddelden. Het eerste is het gemiddelde van 5 Amigo-gemeenten. De jaarstukken noemen die vijf namen niet; ze geven alleen het gemiddelde. De begroting 2027 gebruikt dezelfde vergelijking en noemt: Veldhoven, Son en Breugel, Nuenen, Gerwen en Nederwetten, Vught en Oisterwijk. Dat is gekozen met het AMIGO-algoritme van januari 2025, in afstemming met de auditcommissie. Het tweede gemiddelde is dat van Nederlandse gemeenten met minder dan 25.000 inwoners. Die groep is een grootteklasse, geen lijst met namen. De cijfers komen uit Waarstaatjegemeente.nl, met de stand van voorjaar 2026. De jaarstukken leggen per indicator meestal niet uit waarom Waalre van een gemiddelde afwijkt. Bron: <a href="https://api1.ibabs.eu/publicdownload.aspx?site=Waalre&amp;id=8c58d97c-4f00-4d3a-a3b2-9e83371c72e4">begroting 2027</a> en de jaarstukken 2025.</p>`;
}

function kantLabel(kant, code) {
  if (code === "0.10") return kant === "baten" ? "baten, mutaties reserves" : "lasten, mutaties reserves";
  return kant === "baten" ? "inkomsten" : kant === "lasten" ? "uitgaven" : kant || "";
}

function verschilTekst(rij) {
  if (rij.r2025 == null || rij.gewijzigd == null) return "—";
  const delta = Number(rij.r2025) - Number(rij.gewijzigd);
  if (!delta) return "gelijk aan begroot";
  const bedrag = euroDuizend(Math.abs(delta));
  if (rij.code === "0.10" && rij.kant === "baten") return delta > 0 ? `${bedrag} meer baten (voordeel)` : `${bedrag} minder baten (nadeel)`;
  if (rij.code === "0.10") return delta > 0 ? `${bedrag} meer lasten (nadeel)` : `${bedrag} minder lasten (voordeel)`;
  if (rij.kant === "baten") return delta > 0 ? `${bedrag} meer ontvangen (voordeel)` : `${bedrag} minder ontvangen (nadeel)`;
  return delta > 0 ? `${bedrag} meer uitgegeven (nadeel)` : `${bedrag} minder uitgegeven (voordeel)`;
}

function ontbrekendeToelichting(prog) {
  const rijen = (prog.rijen || []).filter((rij) => rij.toel == null && rij.r2025 != null && rij.gewijzigd != null && Number(rij.r2025) !== Number(rij.gewijzigd));
  if (!rijen.length) return "";
  return rijen.map((rij) => `<p class="muted">Bij ${esc(rij.code)} ${esc(rij.naam)}, ${esc(kantLabel(rij.kant, rij.code))}, wijkt het bedrag af van de gewijzigde begroting. De jaarstukken geven daar geen aparte toelichting bij.</p>`).join("");
}

function standLabel(status, soort) {
  const motie = { uitgevoerd: "Uitgevoerd", deels: "Deels uitgevoerd", bezig: "Nog bezig", wacht: "Wacht op een reactie", geen: "Geen stand in de bron" };
  const voornemen = { gedaan: "Gedaan", deels: "Deels gedaan", loopt: "Nog bezig", vertraagd: "Vertraagd of niet gedaan", onduidelijk: "Niet te beoordelen uit de jaarstukken" };
  if (soort === "motie") return motie[status] || statusLabel(status);
  if (soort === "voornemen") return voornemen[status] || statusLabel(status);
  return statusLabel(status);
}

function toelichtingTekst(tekst) {
  return esc(String(tekst || "").replace(/\uf0b7/g, "•"));
}

function paginaLanding(reg) {
  const waalre = reg.gemeenten.find((g) => g.slug === "waalre");
  return schil({
    titel: "Gemeenteraadswijzer",
    inhoud: `
      <section class="hero">
        <div class="stack">
          <p class="eyebrow">Landelijk · te beginnen bij één gemeente</p>
          <h1>Zie wat de gemeenteraad besluit, en waarom dat jou raakt.</h1>
          <p class="lead">Een gemeenteraad stelt de kaders, controleert het college en vertegenwoordigt de inwoners. Die besluiten staan vaak verspreid over agenda’s, PDF’s en besluitenlijsten. Gemeenteraadswijzer zet ze bij elkaar, in gewone taal, met de bron erbij.</p>
          <form class="search" id="zoek" role="search">
            <label class="sr-only" for="gemeentezoek" style="position:absolute;left:-9999px">Zoek een gemeente</label>
            <input id="gemeentezoek" name="q" type="search" placeholder="Zoek een gemeente, bijvoorbeeld Waalre" autocomplete="off" />
            <button class="btn primary" type="submit">Zoek</button>
          </form>
          <div id="zoekuitslag"></div>
        </div>
        <a class="card muni" href="/waalre">
          <span class="badge">Actief · ${esc(waalre.periode)}</span>
          <h2>${esc(waalre.naam)}</h2>
          <p>${esc(waalre.samenvatting)}</p>
          <span class="muted">${esc(waalre.provincie)} · ${waalre.zetels} zetels</span>
        </a>
      </section>
      <section class="section">
        <h2>Waarom deze site bestaat</h2>
        <div class="grid-3">
          <article class="card"><h3>Besluiten zijn openbaar</h3><p>Wat de raad besluit, is van de inwoners. Openbaarheid helpt alleen als je het besluit, de stemming en het stuk ook kunt vinden.</p></article>
          <article class="card"><h3>Invloed zit vóór de stemming</h3><p>Als de raad stemt, liggen de standpunten meestal vast. Inzicht in het traject laat zien wanneer inspreken, een brief of een vraag nog verschil kan maken.</p></article>
          <article class="card"><h3>Geld en doelen horen bij elkaar</h3><p>Een begroting zegt wat de gemeente wil uitgeven. De jaarstukken zeggen wat ervan terechtkwam. Beide horen naast de besluiten.</p></article>
        </div>
      </section>
      <section class="section">
        <h2>Twee lagen, klaar voor meer gemeenten</h2>
        <div class="grid-2">
          <article class="card"><p class="eyebrow">Schaalt mee</p><h3>${esc(reg.lagen.basis.naam)}</h3><p>${esc(reg.lagen.basis.uitleg)}</p></article>
          <article class="card"><p class="eyebrow">Nu volledig voor Waalre</p><h3>${esc(reg.lagen.verdieping.naam)}</h3><p>${esc(reg.lagen.verdieping.uitleg)}</p></article>
        </div>
      </section>
      <section class="section">
        <h2>Andere gemeenten kunnen aansluiten</h2>
        <p class="lead">De site scheidt de gedeelde weergave van de gegevens per gemeente. Een nieuwe gemeente begint met de basislaag: vergaderingen, documenten, geld per taakveld en SDG’s. De verdieping volgt zodra stemgedrag, citaten en dossiers uit de bron zijn gecontroleerd. Er wordt niets ingevuld dat niet in de stukken staat.</p>
      </section>`,
  });
}

function bindLanding() {
  const form = document.getElementById("zoek");
  const input = document.getElementById("gemeentezoek");
  const out = document.getElementById("zoekuitslag");
  const toon = () => {
    const q = input.value.trim().toLowerCase();
    if (!q) { out.innerHTML = ""; return; }
    if ("waalre".includes(q) || q.includes("waalre")) {
      out.innerHTML = `<p><a href="/waalre">Waalre</a> is actief voor 2026–2030.</p>`;
    } else {
      out.innerHTML = `<p class="empty">${esc(input.value.trim())} is nog niet aangesloten. De basislaag kan later worden toegevoegd, zonder de gegevens van Waalre te mengen.</p>`;
    }
    activeerBegrippen(out);
    bindLinks();
  };
  form.addEventListener("submit", (event) => { event.preventDefault(); toon(); });
  input.addEventListener("input", toon);
}

function volgendeVergadering(agenda) {
  const vandaag = new Date().toISOString().slice(0, 10);
  return agenda.find((item) => item.date >= vandaag) || null;
}

function paginaStart(w) {
  const { data, dossiers, moties, doelen } = w;
  const acties = doelen.themas.reduce((n, thema) => n + thema.acties.length, 0);
  const volgend = volgendeVergadering(data.agenda);
  const zetels = data.zetels.nieuw;
  const totaal = Object.values(zetels).reduce((a, b) => a + b, 0);
  return `
    <section class="stack">
      <p class="eyebrow">Waalre · raad 2026–2030</p>
      <h1>Hoe werkt de raad van Waalre?</h1>
      <p class="lead">De gemeenteraad gaat over de hoofdlijnen. Het college van burgemeester en wethouders bestuurt de dagelijkse gang van zaken. Provincie en Rijk gaan over taken die de gemeente niet zelf vaststelt, zoals een deel van het openbaar vervoer en landelijke wetten.</p>
      <div class="stats">
        <div class="stat"><b>${data.besluiten.length}</b><span>verwerkte besluiten</span></div>
        <div class="stat"><b>${moties.moties.length}</b><span>moties, toezeggingen en aanbevelingen in de volger</span></div>
        <div class="stat"><b>${acties}</b><span>voornemens uit de jaarstukken 2025</span></div>
        <div class="stat"><b>${Object.keys(dossiers.dossiers).length}</b><span>dossiers</span></div>
      </div>
    </section>
    <section class="section">
      <h2>Wie doet wat?</h2>
      <div class="grid-3">
        <article class="card"><h3>Gemeenteraad</h3><p>De raad stelt kaders, zoals de begroting en verordeningen. Hij controleert het college en vertegenwoordigt de inwoners. In Waalre heeft de raad ${totaal} zetels.</p>${sdgBadge("16.7", "De raad neemt besluiten namens de inwoners; ontvankelijke en representatieve besluitvorming is de kern van die rol.")}</article>
        <article class="card"><h3>College van B&amp;W</h3><p>Burgemeester en wethouders bereiden voorstellen voor en voeren uit wat de raad besluit. Het college legt verantwoording af aan de raad.</p>${sdgBadge("16.6", "Het college en de organisatie moeten doeltreffend, verantwoordelijk en transparant werken tegenover de raad.")}</article>
        <article class="card"><h3>Provincie en Rijk</h3><p>Niet elk onderwerp is van de gemeente. De provincie gaat bijvoorbeeld over concessies voor busvervoer. Landelijke wetten bepalen een groot deel van zorg, onderwijs en belastingen.</p></article>
      </div>
    </section>
    <section class="section">
      <h2>Het BOB-model in Waalre</h2>
      <p class="lead">De raad van Waalre behandelt onderwerpen in twee of drie stappen: beeldvorming, oordeelsvorming en besluitvorming. Die stappen zijn op verschillende avonden. Tussen oordeelsvorming en besluitvorming zitten meestal twee weken. Alle vergaderingen zijn openbaar en worden live uitgezonden via waalre.bestuurlijkeinformatie.nl.</p>
      <div class="bob">
        <article class="card"><div class="num">1</div><h3>Beeldvorming</h3><p>Alleen grote, ingewikkelde of voor inwoners bijzonder belangrijke onderwerpen komen eerst in een raadsinformatiebijeenkomst, ook wel raadsinformatieavond. Een raadslid zit voor. Raadsleden, ambtenaren, deskundigen en het college wisselen feiten uit. Er wordt nog niet besloten. Als gast kun je hier vragen stellen. Inspreken over een voorstel doe je bij de oordeelsvorming.</p></article>
        <article class="card"><div class="num">2</div><h3>Oordeelsvorming</h3><p>Een raadslid zit voor. Fracties stellen vragen aan de wethouder. Inwoners kunnen inspreken over een onderwerp dat op de agenda van deze bijeenkomst staat. Meld je uiterlijk 24 uur van tevoren aan bij de griffie, met je naam, adres, telefoonnummer en het onderwerp. Als richtlijn krijg je maximaal 5 minuten. Daarna zegt de raad of het voorstel klaar is voor een besluit, en of er nog debat nodig is.</p></article>
        <article class="card"><div class="num">3</div><h3>Besluitvorming</h3><p>In de raadsvergadering debatteert de raad als dat nodig is en neemt hij een besluit. Meestal is dat ongeveer twee weken na de oordeelsvorming. Eerst stemt de raad over amendementen, dan over het voorstel, daarna over moties bij dat voorstel. Een voorstel waar alle fracties het mee eens zijn, kan zonder stemming worden aangenomen.</p></article>
      </div>
      <p class="note-box">Als inwoner kun je een openbare vergadering bijwonen of de uitzending volgen. Inspreken kan alleen bij oordeelsvorming, na aanmelding bij de griffie. Tijdens de besluitvormende raadsvergadering kun je niet inspreken. Een brief aan de raad kan ook als het onderwerp niet op de agenda staat. Na het besluit kun je de uitvoering volgen, maar de keuze zelf is dan gemaakt. Bronnen: <a href="https://www.waalre.nl/bestuur-en-organisatie/hoe-vergadert-de-gemeenteraad.html">Hoe vergadert de gemeenteraad?</a> en <a href="https://www.waalre.nl/bestuur-en-organisatie/meepraten-met-de-raad.html">Meepraten met de raad</a>.</p>
      <article class="card" id="inspreken">
        <h3>Inspreken en andere manieren om mee te praten</h3>
        <p>Inspreken kan alleen tijdens een oordeelsvormende bijeenkomst, over een onderwerp dat op de agenda van die bijeenkomst staat. Meld je uiterlijk 24 uur voor aanvang aan bij de griffie, via <a href="mailto:griffie@waalre.nl">griffie@waalre.nl</a> of 040-2282500. Griffier is Wouter Ernes. Vermeld je naam, adres, telefoonnummer en het agendapunt of onderwerp.</p>
        <p>Als richtlijn is er 30 minuten spreektijd voor alle insprekers samen, met maximaal 5 minuten per inspreker per onderwerp. De voorzitter kan daarvan afwijken als de voortgang of de orde van de vergadering dat vraagt. Je spreekt op een vast moment, in de volgorde van aanmelding. De voorzitter kan die volgorde wijzigen als de orde van de vergadering dat vraagt.</p>
        <p>De vergadering is in Het Huis van Waalre, Koningin Julianalaan 19, 5582 JV Waalre. Alle vergaderingen zijn openbaar en live te volgen via <a href="https://waalre.bestuurlijkeinformatie.nl">waalre.bestuurlijkeinformatie.nl</a>.</p>
        <p>Inspreken kan niet over een besluit waartegen bezwaar of beroep openstaat of heeft opengestaan, over benoemingen, keuzen, voordrachten of aanbevelingen van personen, over gedrag waarover een klacht kan of kon worden ingediend, en niet over een besluitenlijst die nog moet worden vastgesteld.</p>
        <p>Staat je onderwerp niet op de agenda, of schrijf je liever? Mail naar <a href="mailto:griffie@waalre.nl">griffie@waalre.nl</a> of stuur een brief naar Gemeenteraad Waalre, Postbus 10.000, 5580 GA Waalre. Richt de brief aan De gemeenteraad van Waalre. De brief komt geanonimiseerd bij de ingekomen stukken. De raad beslist daarna of de brief wordt besproken, naar het college gaat, of voor kennisgeving wordt aangenomen.</p>
        <p>Als inwoner van Waalre, vanaf 16 jaar, kun je met genoeg steun van andere inwoners een burgeragenderingsinitiatief doen om een nieuw onderwerp op de agenda te krijgen. Overleg eerst met de griffier. Je kunt ook rechtstreeks contact opnemen met een raadslid of fractie via <a href="https://waalre.bestuurlijkeinformatie.nl">waalre.bestuurlijkeinformatie.nl</a>.</p>
        <p class="muted">Bronnen: <a href="https://zoek.officielebekendmakingen.nl/gmb-2026-53731.html">Reglement van orde 2026, artikel 21</a>, <a href="https://www.waalre.nl/bestuur-en-organisatie/meepraten-met-de-raad.html">Meepraten met de raad</a>, <a href="https://www.waalre.nl/bestuur-en-organisatie/contact-met-de-gemeenteraad.html">Contact met de gemeenteraad</a> en <a href="https://www.waalre.nl/bestuur-en-organisatie/burgeragenderingsinitiatief.html">Burgeragenderingsinitiatief</a>.</p>
      </article>
      <div>${sdgBadge("16.7", "Inspreken en openbare behandeling horen bij ontvankelijke en participatieve besluitvorming.")} ${sdgBadge("16.10", "Agenda’s, stukken en besluitenlijsten maken overheidsinformatie toegankelijk.")}</div>
    </section>
    <section class="section" id="wegwijzer">
      <h2>Wat wil jij bereiken?</h2>
      <p>Kies een doel. Je krijgt het kanaal, het moment in het BOB-proces en de contactgegevens van de griffie.</p>
      <div class="grid-2" id="wegwijs-keuzes">
        ${[
          ["inspreken", "Mijn mening geven over een voorstel dat op de agenda staat"],
          ["brief", "De raad wijzen op iets dat niet op de agenda staat"],
          ["volgen", "Weten wat de raad heeft besloten"],
          ["motie", "Zien wat er met een aangenomen motie gebeurt"],
          ["geld", "Begrijpen waar het geld naartoe gaat"],
          ["smart", "Een doel of raadsvoorstel zelf nalopen"],
        ].map(([id, label]) => `<button type="button" class="choice" data-weg="${id}" aria-pressed="false">${label}</button>`).join("")}
      </div>
      <div id="wegwijs-uit" class="answer" hidden></div>
      <p class="muted">Griffie: <a href="mailto:griffie@waalre.nl">griffie@waalre.nl</a> · <a href="tel:0402282500">040-2282500</a> · <a href="https://waalre.bestuurlijkeinformatie.nl">waalre.bestuurlijkeinformatie.nl</a></p>
    </section>
    <section class="section">
      <h2>De raad 2026–2030</h2>
      <p>${totaal} zetels, zes fracties. De volgorde is die van de zetelverdeling, geen rangorde.</p>
      <div class="seats" aria-hidden="true">${Object.entries(zetels).map(([fractie, n]) => `<span title="${esc(data.fracties[fractie].naam)}" style="width:${(n / totaal) * 100}%;background:${esc(data.fracties[fractie].kleur)}"></span>`).join("")}</div>
      <div class="grid-3">${Object.entries(zetels).map(([fractie, n]) => {
        const info = data.fracties[fractie] || { naam: fractie };
        return `<article class="card"><h3>${esc(info.naam)}</h3><p>${n} zetels</p>${info.noot ? `<p class="muted">${esc(info.noot)}</p>` : ""}${fractieWebsite(info)}</article>`;
      }).join("")}</div>
      <p class="muted">Tot 31 maart 2026 waren GroenLinks en PvdA aparte fracties. Daarna vormen zij samen PRO.</p>
    </section>
    ${volgend ? `<section class="section"><article class="card"><p class="eyebrow">Volgende vergadering in de agenda</p><h3>${esc(volgend.name)}</h3><p>${datum(volgend.date)}${volgend.time ? ` · ${esc(volgend.time)}` : ""}${volgend.place ? ` · ${esc(volgend.place)}` : ""}</p>${externe(volgend.url, "Bekijk de vergadering")}</article></section>` : ""}
    <section class="section">
      <h2>Verder kijken</h2>
      <div class="grid-3">
        <a class="card muni" href="/waalre/dossiers"><h3>Dossiers</h3><p>De uitdagingen uit het raadsprogramma, met cijfers, besluiten en geld.</p></a>
        <a class="card muni" href="/waalre/besluiten"><h3>Besluiten</h3><p>Stemgedrag per fractie en letterlijke stemverklaringen.</p></a>
        <a class="card muni" href="/waalre/smart"><h3>SMART-C</h3><p>56 doelen uit de jaarstukken, getoetst met bron en paginanummer.</p></a>
      </div>
    </section>`;
}

const WEGWIJS = {
  inspreken: {
    titel: "Inspreken bij de oordeelsvorming",
    tekst: "Inspreken kan alleen tijdens een oordeelsvormende bijeenkomst, over een onderwerp dat dan op de agenda staat. Meld je uiterlijk 24 uur van tevoren bij de griffie, via griffie@waalre.nl of 040-2282500. Vermeld je naam, adres, telefoonnummer en het onderwerp. Als richtlijn krijg je maximaal 5 minuten. De vergadering is in Het Huis van Waalre en ook live te volgen. De volledige regels, ook waarover je niet kunt inspreken, staan hierboven bij Inspreken en andere manieren om mee te praten.",
    link: ["/waalre#inspreken", "Naar de uitleg over inspreken"],
  },
  brief: {
    titel: "Een brief of ingekomen stuk",
    tekst: "Je kunt de raad altijd een brief of mail sturen, ook als het onderwerp niet op de agenda staat. Mail naar griffie@waalre.nl of schrijf naar Gemeenteraad Waalre, Postbus 10.000, 5580 GA Waalre. Richt de brief aan De gemeenteraad van Waalre. De brief komt geanonimiseerd bij de ingekomen stukken. De raad beslist daarna wat ermee gebeurt.",
  },
  volgen: {
    titel: "Besluiten teruglezen",
    tekst: "Na de raadsvergadering staat de uitslag in de besluitenlijst. Op deze site zie je per besluit de samenvatting, het stemgedrag en de stukken.",
    link: ["/waalre/besluiten", "Naar de besluiten"],
  },
  motie: {
    titel: "Moties en toezeggingen volgen",
    tekst: "Een aangenomen motie is een verzoek van de raad aan het college. De volger laat zien wat er gevraagd werd, welke termijn geldt en wat de laatste stand is.",
    link: ["/waalre/moties", "Naar de moties"],
  },
  geld: {
    titel: "Geld per taakveld",
    tekst: "De jaarstukken 2025 zetten begroot en werkelijk naast elkaar, per taakveld. Verschillen staan erbij met de toelichting uit de jaarstukken.",
    link: ["/waalre/geld", "Naar geld en doelen"],
  },
  smart: {
    titel: "Zelf een doel nalopen",
    tekst: "De SMART-C-toets laat per doel zien of het specifiek, meetbaar, afgestemd, realistisch, tijdgebonden en consistent is. De check voor inwoners staat op dezelfde pagina.",
    link: ["/waalre/smart", "Naar de SMART-C-toets"],
  },
};

function bindStart() {
  const uit = document.getElementById("wegwijs-uit");
  document.querySelectorAll("[data-weg]").forEach((knop) => {
    knop.addEventListener("click", () => {
      document.querySelectorAll("[data-weg]").forEach((ander) => ander.setAttribute("aria-pressed", String(ander === knop)));
      const keuze = WEGWIJS[knop.dataset.weg];
      uit.hidden = false;
      uit.innerHTML = `<h3>${esc(keuze.titel)}</h3><p>${esc(keuze.tekst)}</p><p>Griffie: <a href="mailto:griffie@waalre.nl">griffie@waalre.nl</a> · 040-2282500 · <a href="https://waalre.bestuurlijkeinformatie.nl">waalre.bestuurlijkeinformatie.nl</a></p>${keuze.link ? `<p><a href="${keuze.link[0]}">${esc(keuze.link[1])}</a></p>` : ""}`;
      activeerBegrippen(uit);
      bindLinks();
    });
  });
}

function paginaDossiers(w) {
  const overzicht = w.dossiers.overzicht;
  return `
    <section class="stack">
      <p class="eyebrow">Raadsprogramma 2026–2030</p>
      <h1>Dossiers</h1>
      <p class="lead">Tien uitdagingen uit het raadsprogramma. Per dossier: wat er speelt, wat de raad heeft besloten en wat het kost. Waalre telt ${getal(w.dossiers.inwoners, 0)} inwoners in deze bron.</p>
      ${vergelijkNoot()}
    </section>
    <section class="section list">
      ${overzicht.map((item) => `
        <a class="item" href="/waalre/dossiers/${esc(item.id)}">
          <span><strong>${esc(item.titel)}</strong><br /><span class="muted">${esc(item.vraag)}</span><br />${esc(item.antwoord)}</span>
          <span class="pill">${esc(item.kompas)}</span>
        </a>`).join("")}
    </section>`;
}

function stemLabel(stem, besluit, fractie) {
  if (stem !== "verdeeld") return stem;
  const anders = (besluit?.afwijkers || []).filter((item) => item.fractie === fractie);
  if (!anders.length) return "verdeeld: niet alle raadsleden van deze fractie stemden hetzelfde";
  return `verdeeld: ${anders.map((item) => `${item.naam} stemde ${item.stem}`).join("; ")}`;
}

function stemSamenvatting(besluit, data) {
  if (!besluit) return "";
  return `<div class="votes">${Object.entries(besluit.stem || {}).map(([fractie, stem]) => {
    const info = data.fracties[fractie] || { naam: fractie };
    return `<div class="vote"><span>${esc(info.naam)}</span><span class="s ${esc(stem)}">${esc(stemLabel(stem, besluit, fractie))}</span></div>`;
  }).join("")}</div>`;
}

function paginaDossier(w, id) {
  const dossier = w.dossiers.dossiers[id];
  if (!dossier) return `<p class="empty">Dit dossier staat niet in de bron.</p>`;
  const besluiten = (dossier.besluiten || []).map((item) => w.data.besluiten.find((b) => b.id === item.id) || item);
  return `
    <p><a href="/waalre/dossiers">Alle dossiers</a></p>
    <section class="stack">
      <p class="eyebrow">Dossier</p>
      <h1>${esc(dossier.titel)}</h1>
      <p class="lead">${esc(dossier.vraag)}</p>
      <p>${bronTekst(dossier.antwoord)}</p>
      ${(dossier.indicatoren || []).length ? vergelijkNoot() : ""}
    </section>
    <section class="section"><h2>In het kort</h2>${(dossier.kort || []).map((zin) => `<p>${bronTekst(zin)}</p>`).join("")}</section>
    ${(dossier.volgen || []).length ? `<section class="section"><h2>Beloften die worden gevolgd</h2>${dossier.volgen.map((item) => `<article class="card"><h3>${esc(item.belofte)}</h3><p>${bronTekst(item.stand)}</p><p class="muted">${esc(item.meetregel || "")}</p><p>${esc(item.definitief || "")}</p>${(item.bronnen || []).map((bron) => `<p>${externe(bron.u, bron.n)}</p>`).join("")}</article>`).join("")}</section>` : ""}
    <section class="section"><h2>Wat het raadsprogramma belooft</h2>
      ${(dossier.belofte || []).map((citaat) => `<blockquote>${esc(citaat)}</blockquote>`).join("")}
      ${dossier.belofte_bron ? `<p>${externe(dossier.belofte_bron.u, dossier.belofte_bron.n)}</p>` : ""}
      ${dossier.belofte_noot ? `<p class="muted">${esc(dossier.belofte_noot)}</p>` : ""}
    </section>
    <section class="section"><h2>Meetcijfers</h2>
      <div class="grid-2">${(dossier.indicatoren || []).map((ind) => indicatorKaart(ind)).join("") || `<p class="empty">Geen meetcijfers gekoppeld.</p>`}</div>
    </section>
    <section class="section"><h2>Besluiten</h2>
      <div class="list">${besluiten.map((besluit) => `
        <a class="item" href="/waalre/besluiten/${esc(besluit.id)}">
          <span><strong>${esc(besluit.titel)}</strong><br /><span class="muted">${datum(besluit.date)} · ${esc(besluit.samenvatting || "")}</span>
          ${stemSamenvatting(w.data.besluiten.find((b) => b.id === besluit.id), w.data)}</span>
          <span class="pill ${esc(besluit.uitkomst)}">${esc(uitkomstLabel(besluit.uitkomst))}</span>
        </a>`).join("") || `<p class="empty">Geen besluiten gekoppeld.</p>`}</div>
    </section>
    <section class="section"><h2>Moties</h2>
      ${(dossier.moties || []).length ? `<div class="list">${dossier.moties.map((motie) => `<a class="item" href="/waalre/besluiten/${esc(motie.besluit || motie.id)}"><span><strong>${esc(motie.titel || motie.id)}</strong><br />${esc(motie.verzoek || "")}</span><span class="pill ${esc(motie.status || "")}">${esc(standLabel(motie.status, "motie"))}</span></a>`).join("")}</div>` : `<p class="muted">In dit dossier staan geen moties uit de volger.</p>`}
    </section>
    <section class="section"><h2>Geld</h2>
      ${dossier.geld ? `<div class="stats"><div class="stat"><b>${euroDuizend(dossier.geld.gewijzigd)}</b><span>uitgaven, gewijzigd begroot</span></div><div class="stat"><b>${euroDuizend(dossier.geld.r2025)}</b><span>uitgaven, werkelijk 2025</span></div><div class="stat"><b>${euroDuizend(dossier.geld.per_inwoner)}</b><span>werkelijke uitgaven per inwoner, gerekend met ongeveer 17.900 inwoners</span></div></div>
      <p>${verschilTekst({ kant: "lasten", gewijzigd: dossier.geld.gewijzigd, r2025: dossier.geld.r2025 })} ten opzichte van de gewijzigde begroting.</p>` : ""}
      ${dossier.geld_noot ? `<p>${esc(dossier.geld_noot)}</p>` : ""}
      <p class="muted">Alleen uitgaven. Bedragen in euro’s. In de jaarstukken staan ze in duizenden euro’s.</p>
      <div class="table-wrap"><table class="geld-tabel"><thead><tr><th>Taakveld</th><th>Begroot, uitgaven</th><th>Werkelijk, uitgaven</th><th>Verschil</th></tr></thead><tbody>
        ${(dossier.geld_rijen || []).map((rij) => `<tr><td>${esc(rij.code)} ${esc(rij.naam)} ${rij.sdg ? sdgBadge(rij.sdg, rij.sdg_waarom || "") : ""}<span class="verschil-mobiel">${esc(verschilTekst(rij))}</span></td><td class="num">${euroDuizend(rij.gewijzigd)}</td><td class="num">${euroDuizend(rij.r2025)}</td><td class="verschil">${esc(verschilTekst(rij))}</td></tr>`).join("")}
      </tbody></table></div>
      ${(dossier.geld_toel || []).map((toel) => `<details><summary>${esc(toel.kop)} · ${esc(kantLabel(toel.kant))}</summary><p>${toelichtingTekst(toel.tekst)}</p></details>`).join("")}
      ${(dossier.geld_rijen || []).filter((rij) => rij.toel == null && rij.r2025 != null && rij.gewijzigd != null && Number(rij.r2025) !== Number(rij.gewijzigd)).map((rij) => `<p class="muted">Bij ${esc(rij.code)} ${esc(rij.naam)} wijken de uitgaven af van de gewijzigde begroting. De jaarstukken geven daar geen aparte toelichting bij.</p>`).join("")}
      ${dossier.geld_bron ? `<p>${externe(dossier.geld_bron, "Bron: jaarstukken 2025")}</p>` : ""}
    </section>`;
}

function streefUitleg(ind) {
  const oordeel = ind.oordeel || "";
  if (oordeel === "gehaald") return "De streefwaarde is gehaald.";
  if (oordeel === "niet gehaald") return "De streefwaarde is niet gehaald.";
  if (oordeel === "onder streefwaarde") return "Waalre ligt onder die streefwaarde. De jaarstukken zeggen bij dit cijfer niet of een lager getal het doel is.";
  if (oordeel === "boven streefwaarde") return "Waalre ligt boven die streefwaarde. De jaarstukken zeggen bij dit cijfer niet of een hoger getal het doel is.";
  if (oordeel === "op streefwaarde") return "Waalre zit op die streefwaarde.";
  return oordeel ? `Oordeel in de bron: ${oordeel}.` : "";
}

function indicatorGetal(n, ind) {
  if (n == null || Number.isNaN(Number(n))) return "—";
  const waarden = [...Object.values(ind.waalre || {}), ...Object.values(ind.vergelijk || {}), ...Object.values(ind.kleiner || {})];
  const decimalen = waarden.some((waarde) => waarde != null && !Number.isInteger(Number(waarde)));
  return new Intl.NumberFormat("nl-NL", { minimumFractionDigits: decimalen ? 1 : 0, maximumFractionDigits: 2 }).format(Number(n));
}

function indicatorKaart(ind) {
  const sport = ind.id === "sporters" || ind.naam === "Niet-wekelijkse sporters";
  const jaren = sport ? ["2022", "2023", "2024"] : ["2023", "2024", "2025"];
  const sleutel = (jaar) => (sport ? ({ 2022: "2023", 2023: "", 2024: "2024" })[jaar] : jaar);
  const laatsteJaar = sport ? "2024" : ind.laatste?.[0];
  const laatsteWaarde = sport ? ind.waalre?.["2024"] : ind.laatste?.[1];
  const vergelijkLaatst = laatsteJaar ? ind.vergelijk?.[sport ? "2024" : laatsteJaar] : null;
  const kleinerLaatst = laatsteJaar ? ind.kleiner?.[sport ? "2024" : laatsteJaar] : null;
  const eenheid = [ind.omschrijving, ind.eenheid].filter(Boolean).join(" · ");
  let omrekening = "";
  if (laatsteWaarde != null && ind.omschrijving === "per 1.000 inwoners") {
    omrekening = `<p class="muted">Bij ongeveer 17.900 inwoners komt ${indicatorGetal(laatsteWaarde, ind)} per 1.000 in ${esc(laatsteJaar)} neer op ongeveer ${getal(laatsteWaarde * 17.9, 0)}. Dat is een omrekening van de verhouding, geen apart geteld aantal in de jaarstukken.</p>`;
  } else if (laatsteWaarde != null && ind.omschrijving === "per 10.000 inwoners") {
    omrekening = `<p class="muted">Bij ongeveer 17.900 inwoners komt ${indicatorGetal(laatsteWaarde, ind)} per 10.000 in ${esc(laatsteJaar)} neer op ongeveer ${getal(laatsteWaarde * 1.79, 0)}. Dat is een omrekening van de verhouding, geen apart geteld aantal in de jaarstukken.</p>`;
  }
  return `<article class="card">
    <h3>${esc(ind.naam)}</h3>
    <p class="muted">${esc(eenheid)}</p>
    ${sport ? `<p class="muted">Dit cijfer komt uit een enquête in 2022 en 2024. In 2023 is niet gemeten.</p>` : ""}
    <div class="table-wrap"><table><thead><tr><th></th>${jaren.map((jaar) => `<th>${jaar}</th>`).join("")}</tr></thead>
    <tbody>
      <tr><th>Waalre</th>${jaren.map((jaar) => `<td class="num">${indicatorGetal(ind.waalre?.[sleutel(jaar)], ind)}</td>`).join("")}</tr>
      <tr><th>Amigo-gemiddelde</th>${jaren.map((jaar) => `<td class="num">${indicatorGetal(ind.vergelijk?.[sleutel(jaar)], ind)}</td>`).join("")}</tr>
      ${ind.kleiner ? `<tr><th>Gemeenten &lt; 25.000 inwoners</th>${jaren.map((jaar) => `<td class="num">${indicatorGetal(ind.kleiner?.[sleutel(jaar)], ind)}</td>`).join("")}</tr>` : ""}
    </tbody></table></div>
    ${laatsteJaar && laatsteWaarde != null ? `<p>Laatste cijfer in deze tabel: Waalre ${indicatorGetal(laatsteWaarde, ind)} in ${esc(laatsteJaar)}${vergelijkLaatst != null ? `, Amigo-gemiddelde ${indicatorGetal(vergelijkLaatst, ind)}` : ", geen Amigo-gemiddelde in de jaarstukken"}${kleinerLaatst != null ? `, gemeenten met minder dan 25.000 inwoners ${indicatorGetal(kleinerLaatst, ind)}` : ""}${eenheid ? ` (${esc(eenheid)})` : ""}.</p>` : ""}
    ${!sport && ind.waalre?.["2025"] == null ? `<p class="muted">Voor 2025 staat bij dit cijfer geen waarde in de jaarstukken.</p>` : ""}
    ${ind.ambitie ? `<p>Streefwaarde van de gemeente: ${esc(ind.ambitie)}${eenheid ? ` (${esc(eenheid)})` : ""}${ind.laatste ? `. Gemeten waarde: ${indicatorGetal(ind.laatste[1], ind)} in ${esc(ind.laatste[0])}` : ""}. ${streefUitleg(ind)}</p>` : `<p>De jaarstukken noemen voor dit cijfer geen streefwaarde.</p>`}
    ${omrekening}
    ${ind.later ? `<p class="muted">${esc(ind.later)}</p>` : ""}
    ${ind.sdg ? sdgBadge(ind.sdg, `Meetcijfer ${ind.naam} in dit dossier.`) : ""}
  </article>`;
}

function paginaBesluiten(w, filters) {
  const data = w.data;
  const lijst = data.besluiten.filter((besluit) => {
    if (filters.q && !`${besluit.titel} ${besluit.samenvatting}`.toLowerCase().includes(filters.q.toLowerCase())) return false;
    if (filters.uitkomst && besluit.uitkomst !== filters.uitkomst) return false;
    if (filters.fractie && !(besluit.stem && besluit.stem[filters.fractie])) return false;
    if (filters.sdg && !(besluit.sdgs || []).some((s) => s.target === filters.sdg || (!s.target && String(s.doel) === filters.sdg))) return false;
    if (filters.thema && !(w.themaVan[besluit.id] || []).some((t) => t.id === filters.thema)) return false;
    return true;
  });
  const sdgs = [...new Set(data.besluiten.flatMap((b) => (b.sdgs || []).map((s) => s.target).filter(Boolean)))].sort((a, b) => a.localeCompare(b, "nl", { numeric: true }));
  const fracties = Object.keys(data.zetels.nieuw);
  return `
    <section class="stack">
      <p class="eyebrow">Stemgedrag</p>
      <h1>Besluiten</h1>
      <p class="lead">Elk besluit heeft een samenvatting in gewone taal, de uitslag en, waar de besluitenlijst die geeft, het stemgedrag per fractie. Stemverklaringen staan letterlijk op de besluitpagina.</p>
    </section>
    <form class="filters section" id="besluit-filters">
      <label>Zoeken<input name="q" value="${esc(filters.q || "")}" /></label>
      <label>Uitkomst<select name="uitkomst"><option value="">Alle</option>${["aangenomen", "verworpen", "ingetrokken", "niet_in_stemming"].map((v) => `<option ${filters.uitkomst === v ? "selected" : ""} value="${v}">${uitkomstLabel(v)}</option>`).join("")}</select></label>
      <label>Fractie<select name="fractie"><option value="">Alle</option>${fracties.map((f) => `<option ${filters.fractie === f ? "selected" : ""} value="${f}">${esc(data.fracties[f].naam)}</option>`).join("")}<option value="GL" ${filters.fractie === "GL" ? "selected" : ""}>GroenLinks (tot april 2026)</option><option value="PvdA" ${filters.fractie === "PvdA" ? "selected" : ""}>PvdA (tot april 2026)</option></select></label>
      <label>Thema<select name="thema"><option value="">Alle</option>${Object.entries(w.dossiers.dossiers).map(([id, d]) => `<option value="${id}" ${filters.thema === id ? "selected" : ""}>${esc(d.titel)}</option>`).join("")}</select></label>
      <label>SDG<select name="sdg"><option value="">Alle</option>${sdgs.map((s) => `<option ${filters.sdg === s ? "selected" : ""}>${esc(s)}</option>`).join("")}</select></label>
    </form>
    <p class="muted" id="besluit-telling">${lijst.length} van de ${data.besluiten.length} besluiten</p>
    <div class="list" id="besluit-lijst">${besluitRijen(lijst)}</div>`;
}

function besluitRijen(lijst) {
  return lijst.map((besluit) => `
      <a class="item" href="/waalre/besluiten/${esc(besluit.id)}">
        <span><strong>${esc(besluit.titel)}</strong><br /><span class="meta">${datum(besluit.date)} · ${esc(besluit.type)} · ${esc(stemwijzeLabel(besluit.stemwijze))}</span><br />${esc(besluit.samenvatting || "")}</span>
        <span class="pill ${esc(besluit.uitkomst)}">${esc(uitkomstLabel(besluit.uitkomst))}</span>
      </a>`).join("") || `<p class="empty">Geen besluiten bij deze filters.</p>`;
}

function besluitPast(besluit, filters, themaVan) {
  if (filters.q && !`${besluit.titel} ${besluit.samenvatting}`.toLowerCase().includes(filters.q.toLowerCase())) return false;
  if (filters.uitkomst && besluit.uitkomst !== filters.uitkomst) return false;
  if (filters.fractie && !(besluit.stem && besluit.stem[filters.fractie])) return false;
  if (filters.sdg && !(besluit.sdgs || []).some((s) => s.target === filters.sdg || (!s.target && String(s.doel) === filters.sdg))) return false;
  if (filters.thema && !(themaVan[besluit.id] || []).some((t) => t.id === filters.thema)) return false;
  return true;
}

function bindBesluitFilters() {
  const form = document.getElementById("besluit-filters");
  if (!form || !staat.waalre) return;
  const toepassen = (viaUrl) => {
    const filters = Object.fromEntries(new FormData(form).entries());
    const lijst = staat.waalre.data.besluiten.filter((besluit) => besluitPast(besluit, filters, staat.waalre.themaVan));
    const telling = document.getElementById("besluit-telling");
    const lijstEl = document.getElementById("besluit-lijst");
    if (telling) telling.textContent = `${lijst.length} van de ${staat.waalre.data.besluiten.length} besluiten`;
    if (lijstEl) {
      lijstEl.innerHTML = besluitRijen(lijst);
      bindLinks();
    }
    const params = new URLSearchParams();
    for (const [key, value] of Object.entries(filters)) if (value) params.set(key, value);
    const url = `/waalre/besluiten${params.toString() ? `?${params}` : ""}`;
    if (viaUrl) history.replaceState({}, "", url);
  };
  form.addEventListener("change", (event) => {
    if (event.target?.name === "q") return;
    toepassen(true);
  });
  form.querySelector("[name=q]")?.addEventListener("input", () => toepassen(true));
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    toepassen(true);
  });
}

function paginaBesluit(w, id) {
  const besluit = w.data.besluiten.find((item) => item.id === id);
  if (!besluit) return `<p class="empty">Dit besluit staat niet in de bron.</p>`;
  const stappen = w.traject[id] || [];
  const ouder = besluit.hoort_bij ? w.data.besluiten.find((item) => item.id === besluit.hoort_bij) : null;
  return `
    <p><a href="/waalre/besluiten">Alle besluiten</a></p>
    <section class="stack">
      <p class="eyebrow">${datum(besluit.date)} · ${esc(besluit.type)}</p>
      <h1>${esc(besluit.titel)}</h1>
      <p><span class="pill ${esc(besluit.uitkomst)}">${esc(uitkomstLabel(besluit.uitkomst))}</span> · ${esc(stemwijzeLabel(besluit.stemwijze))}${besluit.voor != null ? ` · ${besluit.voor} voor, ${besluit.tegen} tegen` : ""}</p>
      <p class="lead">${esc(besluit.samenvatting || "")}</p>
      ${ouder ? `<p>Hoort bij <a href="/waalre/besluiten/${esc(ouder.id)}">${esc(ouder.titel)}</a>.</p>` : ""}
      ${besluit.indieners?.length ? `<p>Indieners: ${besluit.indieners.map((f) => esc(w.data.fracties[f]?.naam || f)).join(", ")}</p>` : ""}
    </section>
    <section class="section"><h2>Stemgedrag</h2>
      ${stemSamenvatting(besluit, w.data) || `<p class="muted">Voor dit besluit staat geen stem per fractie in de besluitenlijst.</p>`}
      ${(besluit.afwijkers || []).map((a) => `<p>${esc(a.naam)} (${esc(w.data.fracties[a.fractie]?.naam || a.fractie)}) stemde ${esc(a.stem)}, anders dan de rest van de fractie.</p>`).join("")}
    </section>
    <section class="section"><h2>Stemverklaringen</h2>
      ${(besluit.verklaringen || []).length ? besluit.verklaringen.map((v) => `<blockquote>${esc(v.tekst)}<cite>${esc(v.wie)}, ${esc(w.data.fracties[v.fractie]?.naam || v.fractie)}</cite></blockquote>`).join("") : `<p class="muted">Bij dit besluit staat geen stemverklaring in de besluitenlijst.</p>`}
    </section>
    <section class="section"><h2>SDG’s</h2>${sdgLijst(besluit.sdgs) || `<p class="muted">Geen SDG-koppeling.</p>`}
      ${(besluit.sdgs || []).map((s) => `<p><strong>${esc(s.target || `SDG ${s.doel}`)}</strong> — ${esc(s.waarom)}</p>`).join("")}
    </section>
    <section class="section"><h2>Besluittraject</h2>
      <div class="timeline">${stappen.map((stap) => `
        <article class="step"><span class="dot ${esc(stap.soort)}"></span><div>
          <strong>${esc(stap.titel)}</strong>
          <div class="muted">${datum(stap.date)} · ${esc(stap.soort)}</div>
          ${stap.tekst ? `<p>${linkify(stap.tekst)}</p>` : ""}
          ${stap.advies ? `<p>${esc(stap.advies)}</p>` : ""}
          ${(stap.insprekers || []).map((regel) => `<p>${linkify(regel)}</p>`).join("")}
          ${(stap.toezeggingen || []).map((regel) => `<p>Toezegging: ${esc(regel)}</p>`).join("")}
          ${(stap.docs || []).map((doc) => `<div>${externe(doc.u, doc.n)}${doc.t ? ` <span class="muted">${esc(doc.t)}</span>` : ""}</div>`).join("")}
          ${stap.url ? `<div>${externe(stap.url, "Vergaderpagina")}</div>` : ""}
          ${stap.bron ? `<div>${externe(stap.bron.u, stap.bron.n)}</div>` : ""}
        </div></article>`).join("") || `<p class="muted">Geen trajectstappen gevonden.</p>`}</div>
    </section>
    <section class="section"><h2>Stukken</h2>
      ${besluit.doc ? `<p>${externe(besluit.doc.url, besluit.doc.name)}</p>` : ""}
      ${besluit.vergadering ? `<p>${externe(besluit.vergadering, "Vergadering op waalre.nl")}</p>` : ""}
    </section>`;
}

function paginaSmart(w, filters) {
  const lijst = w.toets.filter((doel) => {
    if (filters.prog && doel.prog !== filters.prog) return false;
    if (filters.oordeel) {
      const letter = filters.letter;
      if (letter) return doel.n[letter][0] === filters.oordeel;
      return Object.values(doel.n).some((oordeel) => oordeel[0] === filters.oordeel);
    }
    return true;
  });
  const programmas = [...new Set(w.toets.map((d) => d.prog))];
  return `
    <section class="stack">
      <p class="eyebrow">Jaarstukken 2025 en begroting 2027</p>
      <h1>SMART-C-toets</h1>
      <p class="lead">De 56 doelen uit de jaarstukken zijn getoetst met de maatstaf van de Rekenkamer Rotterdam: specifiek, meetbaar, acceptabel, realistisch en tijdgebonden. In deze toets heet acceptabel “afgestemd”: heeft de raad het doel vastgesteld. Consistentie tussen de jaarstukken 2025 en de begroting 2027 staat apart en telt niet mee in de SMART-score. Het resultaat staat ook apart.</p>
      <p class="muted">De oordelen zijn een lezing van de bron, geen oordeel van de Rekenkamer over Waalre. Citaten zijn letterlijk.</p>
    </section>
    <form class="filters section" id="smart-filters">
      <label>Programma<select name="prog"><option value="">Alle</option>${programmas.map((p) => `<option ${filters.prog === p ? "selected" : ""}>${esc(p)}</option>`).join("")}</select></label>
      <label>Onderdeel<select name="letter"><option value="">Alle onderdelen</option>${Object.entries(SMART_NAMEN).map(([k, v]) => `<option value="${k}" ${filters.letter === k ? "selected" : ""}>${k} · ${v}</option>`).join("")}</select></label>
      <label>Oordeel<select name="oordeel"><option value="">Alle</option>${["ja", "deels", "nee", "nb"].map((v) => `<option value="${v}" ${filters.oordeel === v ? "selected" : ""}>${statusLabel(v)}</option>`).join("")}</select></label>
    </form>
    <p class="muted">${lijst.length} van de ${w.toets.length} doelen</p>
    <div class="list">${lijst.map((doel) => smartKaart(doel)).join("") || `<p class="empty">Geen doelen bij deze filters.</p>`}</div>
    <section class="section" id="smart-check">
      <h2>SMART-check voor inwoners</h2>
      <p>Vijf vragen die je zelf kunt stellen bij een raadsvoorstel of voordat je inspreekt. Dit is een hulpmiddel, geen score van de gemeente.</p>
      <form id="smart-check-form">
        ${[
          ["s", "Specifiek", "Is duidelijk wat er moet veranderen, voor wie, en wat niet?"],
          ["m", "Meetbaar", "Staat er een getal, norm of andere manier om te zien of het gelukt is?"],
          ["a", "Acceptabel", "Kan de raad of het college dit echt beslissen, en is duidelijk wie het uitvoert?"],
          ["r", "Realistisch", "Is er geld, tijd of eerdere ervaring die laat zien dat het kan?"],
          ["t", "Tijdgebonden", "Staat er wanneer het klaar moet zijn?"],
        ].map(([id, naam, vraag]) => `<div class="check-q"><strong>${naam}</strong><span>${vraag}</span><div>
          <label><input type="radio" name="${id}" value="ja" /> Ja</label>
          <label><input type="radio" name="${id}" value="deels" /> Deels</label>
          <label><input type="radio" name="${id}" value="nee" /> Nee</label>
        </div></div>`).join("")}
        <button class="btn primary" type="submit">Bekijk wat je nog kunt vragen</button>
      </form>
      <div id="smart-check-uit"></div>
    </section>`;
}

function smartKaart(doel) {
  return `<details class="blok">
    <summary>${esc(doel.kop)} <span class="muted">· ${esc(doel.prog)}</span>
      <span class="smart-letters">${Object.keys(SMART_NAMEN).map((k) => `<span class="${esc(doel.n[k][0])}" title="${esc(SMART_NAMEN[k])}">${k}</span>`).join("")}</span>
    </summary>
    <p>${esc(doel.tekst || "")}</p>
    <p>${(doel.br || []).map((bron) => externe(bron[1], bron[0])).join(" · ")}</p>
    ${Object.keys(SMART_NAMEN).map((k) => {
      const oordeel = doel.n[k];
      return `<div class="check-q"><strong>${k} · ${SMART_NAMEN[k]}</strong> <span class="pill ${esc(oordeel[0])}">${esc(statusLabel(oordeel[0]))}</span>
        <p>${esc(oordeel[1])}</p>
        ${oordeel[2] ? `<blockquote>${esc(oordeel[2])}</blockquote>` : ""}
        <p>${(oordeel[3] || []).map((bron) => externe(bron[1], bron[0])).join(" · ")}</p>
        ${doel.tip?.[k] ? tipBlok(doel.tip[k]) : ""}
      </div>`;
    }).join("")}
    <div class="check-q"><strong>Resultaat</strong> <span class="pill ${esc(doel.res.o)}">${esc(statusLabel(doel.res.o))}</span>
      <p>${esc(doel.res.u)}</p>
      <p>${(doel.res.br || []).map((bron) => externe(bron[1], bron[0])).join(" · ")}</p>
    </div>
  </details>`;
}

function tipBlok(tip) {
  return `<details><summary>${esc(tip.vraag)}</summary><p>${esc(tip.in)}</p>
    <div class="table-wrap"><table>${tip.tabel.map((rij, i) => `<tr>${rij.map((cel, j) => {
      const tag = i === 0 ? "th" : "td";
      const link = i > 0 && j === 0 && tip.links?.[i - 1] ? externe(tip.links[i - 1], cel) : esc(cel);
      return `<${tag}>${i === 0 ? esc(cel) : link}</${tag}>`;
    }).join("")}</tr>`).join("")}</table></div>
    ${(tip.al || []).map((al) => `<p><strong>${esc(al[0])}.</strong> ${esc(al[1])}</p>`).join("")}
  </details>`;
}

function bindSmart(filters) {
  const form = document.getElementById("smart-filters");
  form?.addEventListener("change", () => {
    const params = new URLSearchParams(new FormData(form));
    for (const [key, value] of [...params.entries()]) if (!value) params.delete(key);
    ga(`/waalre/smart${params.toString() ? `?${params}` : ""}`);
  });
  const check = document.getElementById("smart-check-form");
  check?.addEventListener("submit", (event) => {
    event.preventDefault();
    const data = new FormData(check);
    const vragen = { s: "Wat moet er precies veranderen?", m: "Waaraan zie je later of het gelukt is?", a: "Wie kan dit beslissen en wie voert het uit?", r: "Waaruit blijkt dat het haalbaar is?", t: "Wanneer moet het klaar zijn?" };
    const open = Object.keys(vragen).filter((key) => data.get(key) !== "ja");
    const uit = document.getElementById("smart-check-uit");
    uit.innerHTML = open.length
      ? `<div class="answer"><p>Deze punten zijn nog niet helemaal duidelijk. Je kunt ze in een inspraakreactie of vraag aan de raad zo stellen:</p><ul>${open.map((key) => `<li>${vragen[key]}</li>`).join("")}</ul></div>`
      : `<div class="answer"><p>Op deze vijf vragen antwoordde je ja. Dan is het doel in elk geval concreet genoeg om later op terug te komen.</p></div>`;
  });
  void filters;
}

function paginaGeld(w, filters) {
  const geld = w.geld;
  const max = Math.max(...geld.programmas.flatMap((p) => [p.lasten.gewijzigd || 0, p.lasten.r2025 || 0]), 1);
  const themas = w.doelen.themas.filter((thema) => {
    if (filters.prog && thema.programma !== filters.prog) return false;
    if (filters.status && !thema.acties.some((actie) => actie.status === filters.status)) return false;
    return true;
  });
  const programmas = [...new Set(w.doelen.themas.map((t) => t.programma))];
  return `
    <section class="stack">
      <p class="eyebrow">Jaarstukken ${geld.jaar}</p>
      <h1>Geld en doelen</h1>
      <p class="lead">Per programma en taakveld: wat was begroot, wat is werkelijk uitgegeven of ontvangen, en hoe het college het verschil toelicht. Uitgaven heten lasten. Inkomsten heten baten. Meer uitgeven dan begroot is een nadeel. Meer ontvangen dan begroot is een voordeel. Bij mutaties van reserves staan stortingen bij de lasten en de andere mutaties bij de baten, zoals in de jaarstukken. Bedragen komen uit de jaarstukken en staan daar in duizenden euro’s; hieronder in euro’s. De tabel rekent het verschil uit die duizendtallen. Daardoor kan het €1.000 verschillen van het bedrag in de toelichting van het college.</p>
      <p>${externe(geld.bron, geld.bron_naam)}</p>
    </section>
    <section class="section">
      <h2>Begroot en werkelijk</h2>
      <p class="legend"><span><i class="bar-begroot" style="background:#9bb8bc"></i>Gewijzigd begroot, lasten</span><span><i class="bar-echt" style="background:#0b5d69"></i>Werkelijk 2025, lasten</span></p>
      <div class="bars">${geld.programmas.map((prog) => `
        <details class="blok">
          <summary>${esc(prog.naam)}</summary>
          <div class="bar-row"><span>Begroot ${euroDuizend(prog.lasten.gewijzigd)}</span><div class="bar-track"><span class="bar-begroot" style="width:${(prog.lasten.gewijzigd / max) * 100}%"></span></div></div>
          <div class="bar-row"><span>Werkelijk ${euroDuizend(prog.lasten.r2025)}</span><div class="bar-track"><span class="bar-echt" style="width:${(prog.lasten.r2025 / max) * 100}%"></span></div></div>
          <div class="table-wrap"><table class="geld-tabel"><thead><tr><th>Taakveld</th><th>Begroot</th><th>Werkelijk</th><th>Verschil</th></tr></thead><tbody>
            ${prog.rijen.map((rij) => `<tr><td>${esc(rij.code)} ${esc(rij.naam)} <span class="muted">${esc(kantLabel(rij.kant, rij.code))}</span> ${rij.sdg ? sdgBadge(rij.sdg, rij.sdg_waarom || "") : ""}<span class="verschil-mobiel">${esc(verschilTekst(rij))}</span></td><td class="num">${euroDuizend(rij.gewijzigd)}</td><td class="num">${euroDuizend(rij.r2025)}</td><td class="verschil">${esc(verschilTekst(rij))}</td></tr>`).join("")}
          </tbody></table></div>
          ${(prog.toel || []).map((toel) => `<details><summary>${esc(toel.kop)} · ${esc(kantLabel(toel.kant, prog.id === "RES" ? "0.10" : ""))}</summary><p>${toelichtingTekst(toel.tekst)}</p></details>`).join("")}
          ${ontbrekendeToelichting(prog)}
          ${!(prog.toel || []).length && !ontbrekendeToelichting(prog) ? `<p class="muted">Bij dit programma staat geen aparte toelichting van het college.</p>` : ""}
        </details>`).join("")}</div>
    </section>
    <section class="section">
      <h2>Doelen en voornemens</h2>
      <p>De jaarstukken bevatten ${w.doelen.themas.reduce((n, t) => n + t.doelen.length, 0)} doelen en ${w.doelen.themas.reduce((n, t) => n + t.acties.length, 0)} voornemens. Bij deels en niet gedaan staat een letterlijk citaat uit de bron.</p>
      <form class="filters" id="doel-filters">
        <label>Programma<select name="prog"><option value="">Alle</option>${programmas.map((p) => `<option ${filters.prog === p ? "selected" : ""}>${esc(p)}</option>`).join("")}</select></label>
        <label>Stand<select name="status"><option value="">Alle</option>${["gedaan", "deels", "loopt", "vertraagd", "onduidelijk"].map((s) => `<option value="${s}" ${filters.status === s ? "selected" : ""}>${standLabel(s, "voornemen")}</option>`).join("")}</select></label>
      </form>
      ${themas.map((thema) => `<details class="blok"><summary>${esc(thema.thema)} · ${esc(thema.taakveld)} ${thema.sdg ? sdgBadge(thema.sdg, `Taakveld ${thema.taakveld} in de jaarstukken.`) : ""}</summary>
        ${thema.doelen.map((doel) => `<h3>${esc(doel.kop)}</h3><p>${esc(doel.tekst)}</p>`).join("")}
        ${thema.acties.filter((actie) => !filters.status || actie.status === filters.status).map((actie) => `<article class="check-q"><strong>${esc(actie.kop)}</strong> <span class="pill ${esc(actie.status)}">${esc(standLabel(actie.status, "voornemen"))}</span><p>${esc(actie.tekst || "")}</p>${actie.citaat ? `<blockquote>${esc(actie.citaat)}</blockquote>` : ""}${actie.noot ? `<p class="muted">${esc(actie.noot)}</p>` : ""}</article>`).join("")}
      </details>`).join("")}
    </section>
    <section class="section">
      <h2>BBV-indicatoren</h2>
      <p>Verplichte cijfers uit de jaarstukken 2025. Een streefwaarde staat er alleen als de gemeente die zelf noemt.</p>
      ${vergelijkNoot()}
      <div class="grid-2">${Object.entries(w.doelen.indicatoren).map(([id, ind]) => indicatorKaart({ ...ind, id })).join("")}</div>
    </section>`;
}

function bindGeld() {
  document.getElementById("doel-filters")?.addEventListener("change", (event) => {
    const form = event.currentTarget;
    const params = new URLSearchParams(new FormData(form));
    for (const [key, value] of [...params.entries()]) if (!value) params.delete(key);
    ga(`/waalre/geld${params.toString() ? `?${params}` : ""}`);
  });
}

function paginaMoties(w, filters) {
  const lijst = w.moties.moties.filter((motie) => {
    if (filters.soort && motie.soort !== filters.soort) return false;
    if (filters.status && motie.status !== filters.status) return false;
    return true;
  });
  return `
    <section class="stack">
      <p class="eyebrow">Volger · bijgewerkt ${esc(w.moties.bijgewerkt)}</p>
      <h1>Moties en toezeggingen</h1>
      <p class="lead">Aangenomen moties, toezeggingen en aanbevelingen. Per stuk: wie het indiende, wat er gevraagd werd, de termijn en de stand van zaken, met de bron.</p>
    </section>
    <form class="filters section" id="motie-filters">
      <label>Soort<select name="soort"><option value="">Alle</option>${["motie", "toezegging", "aanbeveling"].map((s) => `<option ${filters.soort === s ? "selected" : ""}>${s}</option>`).join("")}</select></label>
      <label>Stand<select name="status"><option value="">Alle</option>${["uitgevoerd", "deels", "bezig", "wacht", "geen"].map((s) => `<option value="${s}" ${filters.status === s ? "selected" : ""}>${standLabel(s, "motie")}</option>`).join("")}</select></label>
    </form>
    <div class="list">${lijst.map((motie) => `
      <article class="card">
        <p class="eyebrow">${esc(motie.soort)} · ${datum(motie.date)}</p>
        <h2>${esc(motie.titel)}</h2>
        <p><span class="pill ${esc(motie.status)}">${esc(standLabel(motie.status, "motie"))}</span> ${motie.indieners?.length ? `· ${motie.indieners.map((f) => esc(w.data.fracties[f]?.naam || f)).join(", ")}` : ""}</p>
        <p>${esc(motie.verzoek)}</p>
        <p><strong>Termijn.</strong> ${esc(motie.termijn)}</p>
        <p><strong>Stand van zaken.</strong> ${esc(motie.stand)}</p>
        ${(motie.bronnen || []).map((bron) => `<p>${externe(bron.u, bron.n)}</p>`).join("")}
        ${motie.besluit ? `<p><a href="/waalre/besluiten/${esc(motie.besluit)}">Naar het besluit</a></p>` : ""}
      </article>`).join("") || `<p class="empty">Geen stukken bij deze filters.</p>`}</div>`;
}

function bindMoties() {
  document.getElementById("motie-filters")?.addEventListener("change", (event) => {
    const params = new URLSearchParams(new FormData(event.currentTarget));
    for (const [key, value] of [...params.entries()]) if (!value) params.delete(key);
    ga(`/waalre/moties${params.toString() ? `?${params}` : ""}`);
  });
}

function filtersUitUrl() {
  return Object.fromEntries(new URLSearchParams(location.search).entries());
}

function activeerBegrippen(root) {
  verrijkBegrippen(root);
  bindBegrippen(root);
}

async function render() {
  sluitSdg();
  sluitBegrip();
  const app = document.getElementById("app");
  const deel = huidigDeel();
  try {
    const reg = await register();
    if (!deel.gemeente) {
      app.innerHTML = paginaLanding(reg);
      bindLanding();
      activeerBegrippen(app);
      bindLinks();
      return;
    }
    if (deel.gemeente === "begrippen" && !deel.pagina) {
      app.innerHTML = schil({ titel: "Begrippen · Gemeenteraadswijzer", inhoud: paginaBegrippen() });
      activeerBegrippen(app);
      bindLinks();
      bindBegrippenPagina();
      if (!location.hash) window.scrollTo(0, 0);
      return;
    }
    if (deel.gemeente !== "waalre") {
      app.innerHTML = schil({ titel: "Gemeente niet gevonden", inhoud: `<h1>Deze gemeente is nog niet aangesloten</h1><p><a href="/">Terug naar de startpagina</a></p>` });
      activeerBegrippen(app);
      bindLinks();
      return;
    }
    const w = await waalreData();
    const gemeente = reg.gemeenten[0];
    const filters = filtersUitUrl();
    let inhoud = "";
    let titel = "Waalre · Gemeenteraadswijzer";
    if (!deel.pagina) inhoud = paginaStart(w);
    else if (deel.pagina === "dossiers" && deel.id) { inhoud = paginaDossier(w, deel.id); titel = "Dossier · Waalre"; }
    else if (deel.pagina === "dossiers") inhoud = paginaDossiers(w);
    else if (deel.pagina === "besluiten" && deel.id) { inhoud = paginaBesluit(w, deel.id); titel = "Besluit · Waalre"; }
    else if (deel.pagina === "besluiten") inhoud = paginaBesluiten(w, filters);
    else if (deel.pagina === "smart") inhoud = paginaSmart(w, filters);
    else if (deel.pagina === "geld") inhoud = paginaGeld(w, filters);
    else if (deel.pagina === "moties") inhoud = paginaMoties(w, filters);
    else inhoud = `<h1>Pagina niet gevonden</h1><p><a href="/waalre">Naar de start van Waalre</a></p>`;
    app.innerHTML = schil({ titel, gemeente, pagina: deel.pagina, inhoud });
    activeerBegrippen(app);
    bindLinks();
    bindSdg(app);
    if (!deel.pagina) bindStart();
    if (deel.pagina === "besluiten" && !deel.id) bindBesluitFilters();
    if (deel.pagina === "smart") bindSmart(filters);
    if (deel.pagina === "geld") bindGeld();
    if (deel.pagina === "moties") bindMoties();
    if (location.hash === "#inspreken") document.getElementById("inspreken")?.scrollIntoView({ block: "start" });
    else window.scrollTo(0, 0);
  } catch (error) {
    app.innerHTML = `<main class="wrap"><h1>De gegevens konden niet worden geladen</h1><p>${esc(error.message)}</p></main>`;
  }
}

function bindLinks() {
  document.querySelectorAll("a[href^='/']").forEach((link) => {
    if (link.dataset.gebonden) return;
    link.dataset.gebonden = "1";
    link.addEventListener("click", (event) => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      ga(link.getAttribute("href"));
    });
  });
}

koppelSdgSluiter(sluitSdg);
koppelBegripSluiter(sluitBegrip);
initSdg();
initBegrippen();
window.addEventListener("popstate", render);
render();

if ("serviceWorker" in navigator) {
  window.addEventListener("load", () => navigator.serviceWorker.register("/sw.js").catch(() => {}));
}
