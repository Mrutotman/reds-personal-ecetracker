// Offline support. App shell is cached up front; course content and figures are cached the first time you open them.
// Bump VERSION here and the ?v= numbers in index.html when you change any shell file.
const VERSION = "ecet-v3.48.0";
const SHELL = [
  "./", "index.html", "manifest.webmanifest", "icons/icon-192.png", "icons/favicon-32.png", "icons/favicon-64.png", "icons/logo-128.png", "icons/signature.png",
  "assets/style.css", "assets/alive.css", "assets/fonts.css", "assets/savedata.js", "assets/mobile.css", "assets/mobile.js", "assets/final-bar.js", "assets/labs.js", "assets/alive.js", "assets/alive-tools.js", "assets/app.js", "assets/reviewer-look.js", "assets/reviewer-home.js", "assets/themes.js", "assets/validate.js", "assets/content.js", "assets/study.js", "assets/sync.js",
  "vendor/katex/katex.min.css", "vendor/katex/katex.min.js", "vendor/katex/auto-render.min.js",
  "data/tos.js", "data/presets/pup-2022.js"
];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL.map(u => new Request(u, { cache: "reload" })))).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.origin !== location.origin) return;   // never touch GitHub API / CDN calls
  if (/\.zip$/.test(u.pathname)) return;                                      // downloads go straight to the network
  // Network first (fresh data when online), cache as fallback (offline).
  // cache: "no-cache" makes the browser re-check with GitHub Pages every time (a cheap 304 when nothing changed),
  // so a new deploy shows up right away instead of after Pages' 10-minute HTTP cache expires.
  e.respondWith(fetch(e.request, { cache: "no-cache" }).then(r => {
    if (r.ok) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); }
    return r;
  }).catch(() => caches.match(e.request, { ignoreSearch: true }).then(r => r || caches.match("index.html"))));
});
