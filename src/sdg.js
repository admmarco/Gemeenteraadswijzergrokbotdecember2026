import { SDG_DONKER, SDG_NAMEN, esc } from "./util.js";

let targets = {};
let openBadge = null;
let pinned = false;
let geopendDoorFocus = false;
let sluitBegrip = () => {};

export function koppelBegripSluiter(fn) {
  sluitBegrip = fn;
}

export function zetTargets(alle, extra = {}) {
  targets = { ...alle, ...extra };
}

function doelNummer(target) {
  return Number(String(target || "").split(".")[0]);
}

function officieel(target) {
  const raw = targets[target];
  if (!raw) return "";
  const text = typeof raw === "string" ? raw : raw.tekst || "";
  return text.replace(/^[.\s]+/, "");
}

function kort(target) {
  const raw = targets[target];
  if (raw && typeof raw === "object" && raw.kort) return raw.kort;
  return "";
}

export function sdgBadge(target, waarom, doelHint) {
  const doel = doelNummer(target) || Number(doelHint) || 0;
  const code = target || String(doel || "");
  const kleur = SDG_NAMEN[doel]?.[1] || "#0b5d69";
  const dark = SDG_DONKER.has(doel) ? " dark" : "";
  const label = target ? (kort(target) || SDG_NAMEN[doel]?.[0] || "SDG") : (SDG_NAMEN[doel]?.[0] || "SDG");
  return `<button type="button" class="sdg${dark}" style="background:${kleur}" data-sdg="${esc(code)}" data-doel="${esc(doel)}" data-waarom="${esc(waarom || "")}" aria-haspopup="dialog" aria-expanded="false"><span class="n">${esc(code)}</span><span>${esc(label)}</span></button>`;
}

export function sdgLijst(items) {
  if (!items?.length) return "";
  return `<div class="meta">${items.map((item) => sdgBadge(item.target, item.waarom || item.sdg_waarom || "", item.doel)).join("")}</div>`;
}

function pop() {
  return document.getElementById("sdg-pop");
}

function plaats(badge) {
  const box = pop();
  const rect = badge.getBoundingClientRect();
  const width = box.offsetWidth;
  const height = box.offsetHeight;
  let left = rect.left;
  let top = rect.bottom + 8;
  if (left + width > window.innerWidth - 12) left = window.innerWidth - width - 12;
  if (left < 12) left = 12;
  if (top + height > window.innerHeight - 12) top = rect.top - height - 8;
  if (top < 12) top = 12;
  box.style.left = `${left}px`;
  box.style.top = `${top}px`;
}

function toon(badge, pin) {
  const target = badge.dataset.sdg;
  const doel = Number(badge.dataset.doel) || doelNummer(target);
  const naam = SDG_NAMEN[doel]?.[0] || "";
  const heeftTarget = Boolean(target && String(target).includes("."));
  const waarom = badge.dataset.waarom || "Deze koppeling hoort bij het onderwerp op deze pagina.";
  sluitBegrip();
  const box = pop();
  box.hidden = false;
  box.innerHTML = `
    <h3 id="sdg-pop-title">SDG ${esc(heeftTarget ? target : doel)}</h3>
    <h4>Wat de target is</h4>
    <p><strong>SDG ${doel}: ${esc(naam)}.</strong> ${heeftTarget ? esc(officieel(target) || "De officiële omschrijving van deze target ontbreekt in de bronlijst.") : "In de bron is dit besluit aan dit SDG-doel gekoppeld, zonder een specifieker subdoel."}</p>
    <h4>Waarom van toepassing</h4>
    <p>${esc(waarom)}</p>`;
  if (openBadge && openBadge !== badge) openBadge.setAttribute("aria-expanded", "false");
  openBadge = badge;
  pinned = pin;
  badge.setAttribute("aria-expanded", "true");
  plaats(badge);
}

export function sluitSdg() {
  const box = pop();
  box.hidden = true;
  box.innerHTML = "";
  if (openBadge) openBadge.setAttribute("aria-expanded", "false");
  openBadge = null;
  pinned = false;
}

export function bindSdg(root = document) {
  root.querySelectorAll("[data-sdg]").forEach((badge) => {
    badge.addEventListener("mouseenter", () => { if (!pinned) toon(badge, false); });
    badge.addEventListener("mouseleave", () => { if (!pinned) sluitSdg(); });
    badge.addEventListener("focus", () => {
      geopendDoorFocus = true;
      toon(badge, true);
    });
    badge.addEventListener("click", (event) => {
      event.preventDefault();
      event.stopPropagation();
      if (openBadge === badge && pinned && !geopendDoorFocus) sluitSdg();
      else toon(badge, true);
      geopendDoorFocus = false;
    });
  });
}

export function initSdg() {
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") sluitSdg();
  });
  document.addEventListener("click", (event) => {
    const box = pop();
    if (box.hidden) return;
    if (box.contains(event.target) || event.target.closest?.("[data-sdg]")) return;
    sluitSdg();
  });
  window.addEventListener("resize", () => { if (openBadge && !pop().hidden) plaats(openBadge); });
  window.addEventListener("scroll", () => { if (openBadge && !pop().hidden) plaats(openBadge); }, true);
}
