# Maakt een losse statische versie van de site voor Vercel in ./vercel/
# Deze versie is installeerbaar als app (PWA) op Android en iPhone:
# - manifest.webmanifest + iconen (scripts/make_icons.py)
# - sw.js: werkt offline met de laatst geladen gegevens (eerst netwerk, anders de bewaarde versie)
# - een korte uitleg "Zet de Raadswijzer op je beginscherm", alleen in de browser, niet in de geïnstalleerde app
import json, os, shutil, subprocess, sys
P = sys.argv[1]; out = os.path.join(P, "vercel"); os.makedirs(out, exist_ok=True)
DATA = ("data.json", "docs.json", "geld.json", "traject.json", "doelen.json", "moties.json", "dossiers.json")
page = open(os.path.join(P, "site", "index.html"), encoding="utf8").read()

subprocess.run([sys.executable, "-I", os.path.join(P, "scripts", "make_icons.py"), P], check=True)

head = ('<!doctype html><html lang="nl"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<meta name="description" content="Onafhankelijk overzicht van de besluiten van de gemeenteraad van Waalre: stemgedrag per partij, SDG-koppelingen en doorzoekbare raadsstukken.">'
        '<link rel="manifest" href="/manifest.webmanifest">'
        '<meta name="theme-color" content="#0b5d69">'
        '<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png">'
        '<link rel="apple-touch-icon" href="/icons/apple-touch-icon.png">'
        '<meta name="apple-mobile-web-app-capable" content="yes">'
        '<meta name="mobile-web-app-capable" content="yes">'
        '<meta name="apple-mobile-web-app-title" content="Raadswijzer">'
        '<meta name="apple-mobile-web-app-status-bar-style" content="default">'
        '<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}[hidden]{display:none!important}'
        '.install{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(env(safe-area-inset-bottom,0px) + 14px);z-index:55;width:min(520px,calc(100% - 24px));'
        'background:var(--surface,#fff);color:var(--ink,#13232a);border:1px solid var(--line,#d5dfde);border-radius:14px;box-shadow:0 8px 24px rgba(19,35,42,.18);'
        'padding:12px 14px;display:grid;grid-template-columns:44px minmax(0,1fr) auto;gap:12px;align-items:center;font:15px/1.4 "Atkinson Hyperlegible",system-ui,sans-serif}'
        '.install img{width:44px;height:44px;border-radius:10px}.install b{display:block}.install .k{display:flex;gap:6px;align-items:center}'
        '.install button{font:inherit;font-weight:700;border-radius:8px;padding:7px 12px;cursor:pointer;border:1px solid var(--line,#d5dfde);background:transparent;color:inherit}'
        '.install button.ja{background:var(--accent,#0b5d69);color:var(--accent-ink,#fff);border-color:var(--accent,#0b5d69)}'
        '.install .share{display:inline-block;vertical-align:-3px;width:15px;height:15px}</style>'
        '</head><body>')

install = r'''
<div class="install" id="install" hidden role="dialog" aria-labelledby="install-t">
  <img src="/icons/icon-192.png" alt="">
  <div><b id="install-t">Raadswijzer als app</b><span id="install-tekst"></span></div>
  <div class="k"><button type="button" class="ja" id="install-ja" hidden>Installeer</button><button type="button" id="install-nee" aria-label="Niet nu">Niet nu</button></div>
</div>
<script>
(function(){
  if ("serviceWorker" in navigator) window.addEventListener("load", function(){ navigator.serviceWorker.register("/sw.js").catch(function(){}); });
  var standalone = window.matchMedia("(display-mode: standalone)").matches || navigator.standalone === true;
  var weg = false; try { weg = localStorage.getItem("rw-install-weg") === "1"; } catch (e) {}
  if (standalone || weg) return;
  var box = document.getElementById("install"), tekst = document.getElementById("install-tekst"), ja = document.getElementById("install-ja");
  function sluit(){ box.hidden = true; try { localStorage.setItem("rw-install-weg", "1"); } catch (e) {} }
  document.getElementById("install-nee").addEventListener("click", sluit);
  var ua = navigator.userAgent, ios = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  var deferred = null;
  window.addEventListener("beforeinstallprompt", function(e){
    e.preventDefault(); deferred = e;
    tekst.textContent = "Zet de Raadswijzer op je beginscherm. Opent zonder adresbalk en werkt ook offline.";
    ja.hidden = false; box.hidden = false;
  });
  ja.addEventListener("click", function(){ if (!deferred) return; deferred.prompt(); deferred.userChoice.finally(function(){ deferred = null; box.hidden = true; }); });
  window.addEventListener("appinstalled", function(){ box.hidden = true; });
  if (ios) {
    var safari = /Safari/.test(ua) && !/CriOS|FxiOS|EdgiOS/.test(ua);
    tekst.innerHTML = safari
      ? 'Tik op <svg class="share" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-label="Deel"><path d="M12 3v12M7 8l5-5 5 5M5 12v8h14v-8"/></svg> en kies <b style="display:inline">Zet op beginscherm</b>.'
      : 'Open deze pagina in Safari, tik op de deelknop en kies <b style="display:inline">Zet op beginscherm</b>.';
    setTimeout(function(){ box.hidden = false; }, 4000);
  }
})();
</script>'''

open(os.path.join(out, "index.html"), "w", encoding="utf8").write(head + page + install + "</body></html>")
for f in DATA: shutil.copy(os.path.join(P, "site", f), out)

manifest = {
  "name": "Raadswijzer Waalre", "short_name": "Raadswijzer", "lang": "nl",
  "description": "Onafhankelijk overzicht van de besluiten van de gemeenteraad van Waalre.",
  "start_url": "/", "scope": "/", "id": "/", "display": "standalone",
  "background_color": "#f3f6f5", "theme_color": "#0b5d69",
  "icons": [{"src": "/icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any maskable"},
            {"src": "/icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}]}
json.dump(manifest, open(os.path.join(out, "manifest.webmanifest"), "w", encoding="utf8"), ensure_ascii=False, indent=1)

# Versie = inhoud van de site: verandert er iets, dan haalt de app de nieuwe bestanden op.
import hashlib
h = hashlib.sha256()
for f in ("index.html",) + DATA: h.update(open(os.path.join(out, f), "rb").read())
versie = h.hexdigest()[:12]
sw = f'''// Raadswijzer service worker, versie {versie}
const CACHE = "rw-{versie}";
const KERN = ["/", "/index.html", "/manifest.webmanifest", "/icons/icon-192.png", {", ".join('"/' + f + '"' for f in DATA)}];
self.addEventListener("install", e => {{ e.waitUntil(caches.open(CACHE).then(c => c.addAll(KERN)).then(() => self.skipWaiting())); }});
self.addEventListener("activate", e => {{ e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); }});
// Eerst het netwerk (altijd de nieuwste besluiten), en alleen zonder verbinding de bewaarde versie.
self.addEventListener("fetch", e => {{
  const r = e.request; if (r.method !== "GET") return;
  const url = new URL(r.url);
  if (url.origin !== location.origin) return;
  e.respondWith(fetch(r).then(res => {{ if (res.ok) {{ const kopie = res.clone(); caches.open(CACHE).then(c => c.put(r, kopie)); }} return res; }})
    .catch(() => caches.match(r).then(m => m || (r.mode === "navigate" ? caches.match("/index.html") : Response.error()))));
}});
'''
open(os.path.join(out, "sw.js"), "w", encoding="utf8").write(sw)
print("klaar:", out, sorted(os.listdir(out)), "versie", versie)
