export const SDG_NAMEN = [
  null,
  ["Geen armoede", "#E5243B"],
  ["Geen honger", "#DDA63A"],
  ["Goede gezondheid en welzijn", "#4C9F38"],
  ["Kwaliteitsonderwijs", "#C5192D"],
  ["Gendergelijkheid", "#FF3A21"],
  ["Schoon water en sanitair", "#26BDE2"],
  ["Betaalbare en duurzame energie", "#FCC30B"],
  ["Waardig werk en economische groei", "#A21942"],
  ["Industrie, innovatie en infrastructuur", "#FD6925"],
  ["Ongelijkheid verminderen", "#DD1367"],
  ["Duurzame steden en gemeenschappen", "#FD9D24"],
  ["Verantwoorde consumptie en productie", "#BF8B2E"],
  ["Klimaatactie", "#3F7E44"],
  ["Leven in het water", "#0A97D9"],
  ["Leven op het land", "#56C02B"],
  ["Vrede, justitie en sterke publieke diensten", "#00689D"],
  ["Partnerschap om doelstellingen te bereiken", "#19486A"],
];
export const SDG_DONKER = new Set([2, 7, 11, 12]);

export function esc(value) {
  return String(value ?? "").replace(/[&<>"']/g, (ch) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;",
  }[ch]));
}

export function veiligUrl(url) {
  try {
    const parsed = new URL(url, location.origin);
    if (parsed.protocol === "https:" || parsed.protocol === "http:") return parsed.href;
  } catch {
    return "";
  }
  return "";
}

export function linkify(text) {
  const escaped = esc(text);
  return escaped.replace(/\[([^\]]+)\]\((https:\/\/[^)\s]+)\)/g, (_, label, url) => {
    const safe = veiligUrl(url.replace(/&amp;/g, "&"));
    return safe ? `<a href="${esc(safe)}" target="_blank" rel="noopener">${label}</a>` : label;
  });
}

export function datum(iso) {
  if (!iso) return "";
  const d = new Date(`${iso}T12:00:00`);
  if (Number.isNaN(d.getTime())) return iso;
  return new Intl.DateTimeFormat("nl-NL", { day: "numeric", month: "long", year: "numeric" }).format(d);
}

export function euroDuizend(n) {
  if (n == null || Number.isNaN(Number(n))) return "—";
  return new Intl.NumberFormat("nl-NL", { style: "currency", currency: "EUR", maximumFractionDigits: 0 }).format(Number(n) * 1000);
}

export function getal(n, digits = 1) {
  if (n == null || Number.isNaN(Number(n))) return "—";
  return new Intl.NumberFormat("nl-NL", { maximumFractionDigits: digits }).format(Number(n));
}

export function uitkomstLabel(value) {
  return ({
    aangenomen: "Aangenomen",
    verworpen: "Verworpen",
    ingetrokken: "Ingetrokken",
    niet_in_stemming: "Niet in stemming",
  })[value] || value || "";
}

export function stemwijzeLabel(value) {
  return ({
    hoofdelijk: "Hoofdelijke stemming",
    algemene_stemmen: "Algemene stemmen",
    unaniem: "Unaniem",
    ingetrokken: "Ingetrokken",
    zonder_stemming: "Zonder stemming",
    schriftelijk: "Schriftelijk",
    niet_in_stemming: "Niet in stemming",
  })[value] || value || "";
}

export function statusLabel(value) {
  return ({
    gedaan: "Gedaan",
    deels: "Deels",
    loopt: "Loopt",
    vertraagd: "Vertraagd",
    onduidelijk: "Onduidelijk",
    uitgevoerd: "Uitgevoerd",
    bezig: "Bezig",
    wacht: "Wacht",
    geen: "Geen stand bekend",
    ja: "Ja",
    nee: "Nee",
    nb: "Niet te beoordelen",
  })[value] || value || "";
}

export async function laadJson(url) {
  const response = await fetch(url);
  if (!response.ok) throw new Error(`Kon ${url} niet laden`);
  return response.json();
}

export function qs(root, selector) {
  return root.querySelector(selector);
}
