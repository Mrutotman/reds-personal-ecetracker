/* Phones and tablets: top bar, slide-in menu, bottom tabs, tap-to-enlarge figures, scratch paper as a bottom sheet.
   Loaded in <head> by the hub and every reviewer. Turns itself on with the class "mb" on <html>; styles are in mobile.css. */
(function () {
  "use strict";
  const root = document.documentElement, inReviewer = /\/reviewers\//.test(location.pathname), embed = window.top !== window.self;
  const mq = matchMedia("(max-width:900px),(max-height:500px) and (pointer:coarse)");
  const on = () => mq.matches;
  const flag = () => { root.classList.toggle("mb", on()); root.classList.toggle("mb-embed", embed); if (!on()) root.classList.remove("mb-open"); };
  flag(); mq.addEventListener("change", flag);
  if (matchMedia("(pointer:coarse)").matches) root.classList.add("mb-touch");
  { const v = document.querySelector('meta[name="viewport"]'); if (v) v.content = "width=device-width, initial-scale=1, viewport-fit=cover"; }

  const ico = d => `<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
  const I = { menu: '<path d="M4 6h16M4 12h16M4 18h16"/>', home: '<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>', exam: '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V2.5h6V4M9 10h6M9 14h6"/>', miss: '<path d="M4 12a8 8 0 1 1 2.5 5.8M4 20v-5h5"/>',
    set: '<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>', all: '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
    book: '<path d="M12 6c-2-1.6-5-2-8-1.8v14c3-.2 6 .2 8 1.8 2-1.6 5-2 8-1.8v-14C17 4 14 4.4 12 6zM12 6v14"/>', lab: '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3M7.5 15h9"/>', fx: '<path d="M18 5H7l6 7-6 7h11"/>' };

  function boot() {
    const nav = document.querySelector("#side, #nav, nav"), view = document.querySelector("#view, #app"); if (!nav || document.querySelector(".mb-top")) return;
    nav.classList.add("mb-drawer"); if (!nav.id) nav.id = "nav";
    const top = document.createElement("header"); top.className = "mb-top";
    top.innerHTML = `<button type="button" class="mb-menu" aria-label="Open menu" aria-expanded="false" aria-controls="${nav.id}">${ico(I.menu)}</button><div class="mb-title" aria-live="polite"></div>`;
    const back = document.createElement("div"); back.className = "mb-back";
    const tabs = document.createElement("div"); tabs.className = "mb-tabs"; tabs.setAttribute("role", "navigation"); tabs.setAttribute("aria-label", "Quick links");
    document.body.prepend(top, back); document.body.append(tabs);
    const btn = top.querySelector("button");
    const open = v => { if (v === root.classList.contains("mb-open")) return; root.classList.toggle("mb-open", v); btn.setAttribute("aria-expanded", v); btn.setAttribute("aria-label", v ? "Close menu" : "Open menu");
      if (v) { const a = nav.querySelector("a.on"); if (a) nav.scrollTop = Math.max(0, a.offsetTop - innerHeight / 3); } else if (nav.contains(document.activeElement)) btn.focus(); };
    btn.addEventListener("click", () => open(!root.classList.contains("mb-open"))); back.addEventListener("click", () => open(false));
    nav.addEventListener("click", e => { if (e.target.closest("a")) open(false); });
    document.addEventListener("keydown", e => { if (e.key === "Escape") { open(false); zoomClose(); } });
    let sx = 0, sy = 0; nav.addEventListener("touchstart", e => { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }, { passive: true });
    nav.addEventListener("touchend", e => { const t = e.changedTouches[0]; if (sx - t.clientX > 60 && Math.abs(t.clientY - sy) < 50) open(false); }, { passive: true });

    const text = a => { const s = a.querySelector("span:not(.pill)"); return ((s || a).textContent || "").trim(); };
    let last = "";
    function sync() {   // title and tabs follow the page
      const cur = nav.querySelector("a.on:not(.brand)"), h1 = view && view.querySelector("h1"), brand = nav.querySelector(".brand");
      top.querySelector(".mb-title").textContent = (inReviewer && cur && /^\s*Home/i.test(text(cur)) && brand && brand.textContent.trim()) || (!inReviewer && /^#?\/?$/.test(location.hash) && brand && brand.textContent.trim()) || (cur && text(cur)) || (h1 && h1.textContent.trim()) || (brand && brand.textContent.trim()) || document.title;
      let T;
      if (inReviewer) {
        const L = [...nav.querySelectorAll('a[href^="#"]')], find = re => (L.find(a => re.test(a.textContent)) || { getAttribute: () => "" }).getAttribute("href");
        T = [["../../index.html", "Courses", I.all], [find(/^\s*Home/i) || "#home", "Tracker", I.home], ["menu", "Modules", I.book], [find(/^\s*Labs\b/), "Labs", I.lab], [find(/\bformula/i), "Formulas", I.fx], [find(/\bmiss/i), "Misses", I.miss]];
      } else T = [["#/", "Home", I.home], ["menu", "Courses", I.book], ["#/exam", "Exam", I.exam], ["#/misses", "Misses", I.miss], ["#/settings", "Settings", I.set]];
      const h = location.hash || (inReviewer ? "#home" : "#/");
      const html = T.filter(t => t[0]).map(([u, n, i]) => { const act = u === "menu" ? (inReviewer ? /^#(m\d|day)/.test(h) : /^#\/(c|r)\//.test(h)) : h.split("?")[0] === u;
        return u === "menu" ? `<button type="button" class="${act ? "on" : ""}" data-menu>${ico(i)}<span>${n}</span></button>` : `<a href="${u}" class="${act ? "on" : ""}"${act ? ' aria-current="page"' : ""}>${ico(i)}<span>${n}</span></a>`; }).join("");
      if (html !== last) { last = html; tabs.innerHTML = html; }
    }
    tabs.addEventListener("click", e => { if (e.target.closest("[data-menu]")) open(!root.classList.contains("mb-open")); else open(false); });
    let q = 0; const soon = () => { if (!q) q = requestAnimationFrame(() => { q = 0; sync(); figures(); }); };
    new MutationObserver(soon).observe(nav, { childList: true, subtree: true, attributes: true, attributeFilter: ["class"] });
    if (view) new MutationObserver(soon).observe(view, { childList: true, subtree: true });
    addEventListener("hashchange", () => { open(false); soon(); }); mq.addEventListener("change", soon); sync(); figures();

    // the tab bar steps aside while you read down, and returns when you scroll up
    let y0 = scrollY, acc = 0;
    addEventListener("scroll", () => { const y = scrollY, d = y - y0; y0 = y; acc = d * acc > 0 ? acc + d : d;
      const end = innerHeight + y > root.scrollHeight - 40;
      if (acc > 24 && y > 120 && !end) root.classList.add("mb-down"); else if (acc < -16 || y < 80 || end) root.classList.remove("mb-down"); }, { passive: true });

    // ── figures: tap to enlarge when the drawing is wider than the screen shows ──
    function figures() {
      if (!view) return;
      for (const g of view.querySelectorAll(".fig>img,.fig>svg")) {
        const f = g.parentElement; if (g.tagName === "IMG" && !g.complete) { g.addEventListener("load", soon, { once: true }); continue; }
        const natural = g.tagName === "IMG" ? g.naturalWidth : (g.viewBox.baseVal.width || 0); f.classList.toggle("mb-zoom", root.classList.contains("mb") && natural > 1.12 * g.clientWidth);
      }
    }
    addEventListener("resize", soon);
    let box = null, w = 0;
    function zoomClose() { if (box) { box.remove(); box = null; root.classList.remove("mb-lock"); } }
    document.addEventListener("click", e => {
      const f = e.target.closest(".fig.mb-zoom"); if (!f || document.body.classList.contains("al-inking") || e.target.closest(".mb-view")) return;
      const g = f.querySelector("img,svg").cloneNode(true); g.removeAttribute("style"); g.removeAttribute("loading"); const cap = f.querySelector(".figcap");
      const nat = g.tagName.toLowerCase() === "img" ? f.querySelector("img").naturalWidth : f.querySelector("svg").viewBox.baseVal.width; w = Math.max(nat * 1.15, innerWidth * 1.5);
      box = document.createElement("div"); box.className = "mb-view"; box.setAttribute("role", "dialog"); box.setAttribute("aria-label", "Enlarged figure");
      box.innerHTML = `<div class="mb-vbar"><span>${cap ? cap.textContent.replace(/</g, "&lt;") : "Drag to look around"}</span><button type="button" data-z="-1" aria-label="Smaller">−</button><button type="button" data-z="1" aria-label="Bigger">+</button><button type="button" data-z="0" aria-label="Close">✕</button></div><div class="mb-vport fig"></div>`;
      const port = box.querySelector(".mb-vport"); port.append(g); const size = () => { g.style.width = w + "px"; }; size(); document.body.append(box); root.classList.add("mb-lock"); port.scrollLeft = (port.scrollWidth - port.clientWidth) / 2; box.querySelector('[data-z="0"]').focus();
      box.addEventListener("click", ev => { const b = ev.target.closest("[data-z]"); if (!b) return; const z = +b.dataset.z; if (!z) return zoomClose(); const c = (port.scrollLeft + port.clientWidth / 2) / port.scrollWidth; w = Math.max(innerWidth - 24, Math.min(4000, w * (z > 0 ? 1.3 : 1 / 1.3))); size(); port.scrollLeft = c * port.scrollWidth - port.clientWidth / 2; });
    });

    // ── scratch paper: a bottom sheet you can drag taller or shorter; the question stays in view above it ──
    const sheetMode = () => !matchMedia("(orientation:landscape) and (max-height:500px)").matches && (root.classList.contains("mb") || matchMedia("(orientation:portrait) and (max-width:1100px)").matches);
    addEventListener("resize", () => root.classList.toggle("mb-sheet", sheetMode()));
    let H = +(localStorage.getItem("ecet-scratch-h") || 0);
    const setH = v => { H = Math.round(Math.max(220, Math.min(innerHeight * .92, v))); root.style.setProperty("--mb-scr-h", H + "px"); };
    if (H) setH(H);
    new MutationObserver(() => {
      const p = document.querySelector(".al-scratch"), is = document.body.classList.contains("al-scr-open"); if (!p) return; root.classList.toggle("mb-sheet", sheetMode());
      if (!p.querySelector(".mb-grab")) { const g = document.createElement("div"); g.className = "mb-grab"; g.setAttribute("aria-hidden", "true"); p.prepend(g);
        g.addEventListener("pointerdown", e => { g.setPointerCapture(e.pointerId); const mv = ev => setH(innerHeight - ev.clientY + 10), up = () => { g.removeEventListener("pointermove", mv); try { localStorage.setItem("ecet-scratch-h", H); } catch (x) {} }; g.addEventListener("pointermove", mv); g.addEventListener("pointerup", up, { once: true }); g.addEventListener("pointercancel", up, { once: true }); }); }
      if (is && !p._mb) { p._mb = 1; const show = () => { const qn = document.querySelector(".q.al-scr-on"); if (qn && document.body.classList.contains("al-scr-open")) scrollTo({ top: qn.getBoundingClientRect().top + scrollY - parseFloat(getComputedStyle(document.querySelector(".mb-top")).height || 0) - (document.querySelector(".fbar") ? 62 : 8), behavior: "instant" }); }; if (root.classList.contains("mb") || sheetMode()) { setTimeout(show, 60); setTimeout(show, 560); } setTimeout(() => dispatchEvent(new Event("resize")), 80); }
      if (!is) p._mb = 0;
    }).observe(document.body, { attributes: true, attributeFilter: ["class"] });

    // coming back to the hub from a course: show the new progress
    if (!inReviewer) addEventListener("pageshow", e => { if (e.persisted) location.reload(); });
    else if (!embed) gistPush();
  }

  // A course opened on its own still sends its progress to your Gist (the hub does this when it is the open page).
  function gistPush() {
    let c; try { c = JSON.parse(localStorage.getItem("ecet-gh") || "null"); } catch (e) {} if (!c || !c.token || !c.gist) return;
    const slug = (location.pathname.match(/reviewers\/([^/]+)/) || [])[1]; let sent = null;
    const key = () => window.CONTENT && window.CONTENT[slug] && window.CONTENT[slug].legacy && window.CONTENT[slug].legacy.key;
    const send = () => { const k = key(), v = k && localStorage.getItem(k); if (sent === null) { if (k) sent = v || ""; return; } if (!v || v === sent) return; const was = sent; sent = v;
      fetch("https://api.github.com/gists/" + c.gist, { method: "PATCH", headers: { Authorization: "Bearer " + c.token, Accept: "application/vnd.github+json", "Content-Type": "application/json" }, body: JSON.stringify({ files: { [`reviewer-${k}.json`]: { content: v } } }), keepalive: v.length < 30000 }).then(r => { if (!r.ok) sent = was; }).catch(() => { sent = was; }); };
    setInterval(send, 20000); setTimeout(send, 1500); document.addEventListener("visibilitychange", () => { if (document.hidden) send(); }); addEventListener("pagehide", send);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})();
