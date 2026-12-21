// Offline support. App shell is cached up front; course content and figures are cached the first time you open them.
// Bump VERSION when you change any shell file so phones pick up the update.
const VERSION = "ecet-v3.1.0";
const SHELL = [
  "./", "index.html", "manifest.webmanifest", "icons/icon.svg", "icons/icon-192.png",
  "assets/style.css", "assets/app.js", "assets/themes.js", "assets/validate.js", "assets/content.js", "assets/study.js", "assets/sync.js",
  "vendor/katex/katex.min.css", "vendor/katex/katex.min.js", "vendor/katex/auto-render.min.js",
  "data/tos.js", "data/presets/pup-2022.js"
];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.origin !== location.origin) return;   // never touch GitHub API / CDN calls
  // Network first (fresh data when online), cache as fallback (offline).
  e.respondWith(fetch(e.request).then(r => {
    if (r.ok) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); }
    return r;
  }).catch(() => caches.match(e.request, { ignoreSearch: true }).then(r => r || caches.match("index.html"))));
});
