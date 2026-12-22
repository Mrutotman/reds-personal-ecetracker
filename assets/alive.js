/* "Alive" layer, shared by the hub and every reviewer.
   Look B (lively paper) + C-style tonal sounds (no clicks): answer feedback, explanation rules,
   module-complete and exam-finished celebrations, 5-minute warning. Settings live in the hub's ui
   (localStorage "ecet-v2"): aliveMotion, aliveSound, aliveVol, aliveExplain ("now" | "end"). */
(function () {
  "use strict";
  if (window.__alive) return; window.__alive = true;
  const root = document.documentElement, body = () => document.body;
  const inReviewer = /\/reviewers\//.test(location.pathname);
  const slug = (location.pathname.match(/reviewers\/([^/]+)\//) || [])[1];

  // ── settings ──
  function ui() { try { return (JSON.parse(localStorage.getItem("ecet-v2") || "{}").ui) || {}; } catch (e) { return {}; } }
  const cfg = () => { const u = ui(); return { motion: u.aliveMotion !== false, sound: !!u.aliveSound, vol: u.aliveVol ?? 60, explain: u.aliveExplain || "now" }; };
  const reduced = () => !cfg().motion || matchMedia("(prefers-reduced-motion: reduce)").matches;
  function applyClasses() {
    if (!document.body) return;
    body().classList.add("alive");
    body().classList.toggle("al-still", !cfg().motion);
    darkCheck();
  }
  // Dark theme? Judge by the page's actual paper colour, so it works for every theme and custom colours.
  function lum(c) { const m = String(c).match(/[\d.]+/g); if (!m || m.length < 3 || (m[3] !== undefined && +m[3] === 0)) return null;
    const [r, g, b] = m.slice(0, 3).map(v => { v = +v / 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }); return .2126 * r + .7152 * g + .0722 * b; }
  function darkCheck() {
    const el = document.querySelector(".paper") || document.body;
    let L = lum(getComputedStyle(el).backgroundColor); if (L === null) L = lum(getComputedStyle(document.body).backgroundColor);
    root.classList.toggle("al-dark", L !== null && L < 0.2);
  }
  setInterval(darkCheck, 1500);

  // ── sound: short square/triangle blips made with Web Audio (no files) ──
  let ac = null;
  function audio() { if (!ac) { try { ac = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { return null; } } if (ac.state === "suspended") ac.resume(); return ac; }
  function tone(f, t0, dur, type, g0) {
    const o = ac.createOscillator(), g = ac.createGain(), t = ac.currentTime + t0, V = (cfg().vol / 100) * g0;
    o.type = type; o.frequency.setValueAtTime(f, t);
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(Math.max(V, 0.0002), t + 0.008); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.connect(g).connect(ac.destination); o.start(t); o.stop(t + dur + 0.05);
  }
  const SOUNDS = {
    ok:   () => { tone(1200, 0, .09, "square", .07); tone(1600, .08, .12, "square", .07); },
    no:   () => { tone(180, 0, .2, "square", .09); tone(140, .1, .22, "square", .07); },
    done: () => { [440, 660, 880].forEach((f, i) => tone(f, i * .1, .2, "square", .065)); tone(1320, .32, .35, "triangle", .08); },
    module: () => { [523, 784, 1047].forEach((f, i) => tone(f, i * .09, .22, "square", .06)); },
    warn: () => [0, .25, .5].forEach(t => tone(760, t, .12, "square", .085))
  };
  function play(k, force) { const c = cfg(); if ((!c.sound && !force) || !c.vol || !audio()) return; try { SOUNDS[k](); } catch (e) {} }
  window.aliveSound = play;                                          // hub Settings uses it for a test button

  // ── toast and confetti ──
  function toast(msg, warn) {
    let t = document.querySelector(".al-toast"); if (t) t.remove();
    t = document.createElement("div"); t.className = "al-toast" + (warn ? " warn" : ""); t.setAttribute("role", "status"); t.textContent = msg;
    document.body.appendChild(t); setTimeout(() => t.remove(), 2800);
  }
  function confetti(n) {
    if (reduced()) return;
    const c = document.createElement("canvas"); c.className = "al-fx"; document.body.appendChild(c);
    const x = c.getContext("2d"), d = devicePixelRatio || 1, W = c.width = innerWidth * d, H = c.height = innerHeight * d;
    const cs = getComputedStyle(document.body), pal = [cs.getPropertyValue("--al-acc"), cs.getPropertyValue("--al-ok"), "#e2b13c", "#d9534f"].map(s => s.trim() || "#3d6fe0");
    const P = Array.from({ length: n }, () => ({ x: W / 2 + (Math.random() - .5) * W * .3, y: H * .35, vx: (Math.random() - .5) * 14 * d, vy: (-Math.random() * 16 - 4) * d,
      r: (3 + Math.random() * 5) * d, c: pal[Math.random() * pal.length | 0], a: Math.random() * 6 }));
    let f = 0;
    (function step() {
      x.clearRect(0, 0, W, H);
      for (const p of P) { p.vy += .45 * d; p.x += p.vx; p.y += p.vy; p.a += .2; x.globalAlpha = Math.max(0, 1 - f / 110); x.fillStyle = p.c;
        x.beginPath(); x.ellipse(p.x, p.y, p.r, p.r * Math.abs(Math.sin(p.a)) + 1, p.a, 0, 7); x.fill(); }
      if (++f < 110) requestAnimationFrame(step); else c.remove();
    })();
  }
  window.aliveCelebrate = (msg, big) => { toast(msg); confetti(big ? 150 : 100); play(big ? "done" : "module"); };

  // ── answer feedback: watch every .q for the moment it turns right/wrong after a tap ──
  let lastTap = 0;
  document.addEventListener("pointerdown", e => { if (e.target.closest(".opt, [data-act=pick], [data-act=run-pick], .q button")) lastTap = Date.now(); }, true);
  document.addEventListener("keydown", () => { lastTap = Date.now(); }, true);
  // keyed by question id, because some reviewers re-render the whole quiz after each answer
  const state = new Map(), qKey = q => q.id || q.dataset.key || q.dataset.k || q.dataset.id || "";
  const qState = q => q.classList.contains("right") ? "right" : q.classList.contains("wrong") ? "wrong" : "";
  function feedback(q, s) {
    if (Date.now() - lastTap > 1500) return;                       // a re-render, not an answer
    play(s === "right" ? "ok" : "no");
    if (!reduced()) {
      const cor = q.querySelector(".opt.cor"), bad = q.querySelector(".opt.bad");
      if (cor) { cor.classList.remove("al-pop"); void cor.offsetWidth; cor.classList.add("al-pop"); }
      if (bad) { bad.classList.remove("al-shake"); void bad.offsetWidth; bad.classList.add("al-shake"); }
      q.classList.add(s === "right" ? "al-flash-ok" : "al-flash-bad"); setTimeout(() => q.classList.remove("al-flash-ok", "al-flash-bad"), 900);
    }
    setTimeout(() => { explainRule(); moduleCheck(); }, 350);
  }
  function scanQs(rootEl) {
    const list = rootEl.classList && rootEl.classList.contains("q") ? [rootEl] : (rootEl.querySelectorAll ? rootEl.querySelectorAll(".q") : []);
    for (const q of list) {
      const k = qKey(q); if (!k) continue;
      const s = qState(q), prev = state.get(k);
      state.set(k, s);
      if (prev !== undefined && s !== prev && s) feedback(q, s);
    }
  }

  // ── explanation rules ──
  const finalView = () => inReviewer && /^#(final|f\d|set)/i.test(location.hash);
  const moduleView = () => inReviewer && /^#m\d+/i.test(location.hash);
  function explainRule() {
    if (!document.body) return;
    body().classList.toggle("al-final", finalView());
    let wait = false;
    if (moduleView() && cfg().explain === "end") {
      const qs = [...document.querySelectorAll("#view .q")];
      wait = qs.length > 0 && qs.some(q => !qState(q));
    }
    body().classList.toggle("al-sol-wait", wait);
  }

  // ── module complete: guide read + every item answered + ≥ 75% ──
  const announced = new Set();
  function moduleCheck() {
    if (!moduleView() || typeof window.ehModuleState !== "function") return;
    const n = +(location.hash.match(/^#m(\d+)/i) || [])[1]; if (!n) return;
    const s = window.ehModuleState(n); if (!s) return;
    const done = s.read && s.done >= s.total && s.right / s.total >= 0.75, key = slug + ":" + n;
    let seen = {}; try { seen = JSON.parse(localStorage.getItem("ecet-alive-done") || "{}"); } catch (e) {}
    if (done && !seen[key] && !announced.has(key)) {
      announced.add(key); seen[key] = Date.now(); try { localStorage.setItem("ecet-alive-done", JSON.stringify(seen)); } catch (e) {}
      window.aliveCelebrate(`Module ${n} complete — guide read, ${s.done}/${s.total} answered, ${Math.round(100 * s.right / s.total)}%`, false);
    }
  }
  // ticking "I've read this" can also complete a module
  document.addEventListener("change", e => { if (e.target.type === "checkbox" && e.target.closest(".readrow, label, p")) setTimeout(moduleCheck, 400); }, true);

  // ── 5-minute warning: any timer element that gains the "late" class, or reads 5:00 ──
  let warned = "";
  function timerCheck() {
    const c = document.querySelector("#clock, [id*=timer], .timer, .clock"); if (!c) return;
    const t = c.textContent.trim(), late = c.classList.contains("late") || /^0?4:5\d$|^0?5:00$/.test(t);
    const key = location.hash + (c.dataset.start || "");
    if (late && warned !== key) { warned = key; toast("5 minutes left", true); play("warn"); }
  }
  setInterval(timerCheck, 1000);

  // ── page transitions: animate the main view when its content is replaced ──
  function enter(el) { if (!el || reduced()) return; el.classList.remove("al-enter"); void el.offsetWidth; el.classList.add("al-enter"); }
  let lastHash = location.hash;

  // ── branding: cow logo at the top left, favicon, and the RCSD signature watermark at the bottom right ──
  const BASE = inReviewer ? "../../" : "";
  function favicon() {
    document.querySelectorAll('link[rel~="icon"]').forEach(l => l.remove());
    for (const [rel, href, sizes] of [["icon", "icons/favicon-32.png", "32x32"], ["icon", "icons/favicon-64.png", "64x64"], ["apple-touch-icon", "icons/apple-touch-icon.png", "180x180"]]) {
      const l = document.createElement("link"); l.rel = rel; l.href = BASE + href; l.sizes = sizes; document.head.appendChild(l);
    }
  }
  function logo() {
    for (const b of document.querySelectorAll(".side .brand, nav .brand")) {
      if (b.querySelector(".al-logo")) continue;
      const img = document.createElement("img"); img.className = "al-logo"; img.src = BASE + "icons/logo-128.png"; img.alt = ""; img.width = img.height = 34;
      b.classList.add("al-branded"); b.prepend(img);
    }
  }
  function watermark() {
    if (document.querySelector(".al-mark")) return;                         // (inside the hub, the open reviewer shows its own stamp)
    const m = document.createElement("div"); m.className = "al-mark"; m.setAttribute("aria-label", "Signed by Red Colby S.D");
    const sig = new URL(BASE + "icons/signature.png", location.href).href;
    m.innerHTML = `<i style="-webkit-mask-image:url('${sig}');mask-image:url('${sig}')"></i><b>Red Colby S.D</b>`;
    document.body.appendChild(m);
    // fade the stamp when the pointer comes near, so it never sits in the way of what you're reading or clicking
    let t = 0;
    addEventListener("pointermove", e => {
      if (t) return; t = requestAnimationFrame(() => { t = 0;
        const r = m.getBoundingClientRect(), near = e.clientX > r.left - 60 && e.clientY > r.top - 60;
        m.classList.toggle("al-mark-away", near);
      });
    }, { passive: true });
  }

  function boot() {
    applyClasses(); explainRule(); watermark(); favicon(); logo();
    const view = document.getElementById("view") || document.getElementById("app");
    scanQs(document);
    new MutationObserver(muts => {
      let replaced = false;
      for (const m of muts) {
        if (m.type === "attributes" && m.target.classList && m.target.classList.contains("q")) scanQs(m.target);
        else if (m.type === "childList") {
          for (const n of m.addedNodes) if (n.nodeType === 1) scanQs(n);
          if (view && m.target === view && m.addedNodes.length > 2) replaced = true;
        }
      }
      if (replaced && location.hash !== lastHash) { lastHash = location.hash; enter(view); }
      logo();
      explainRule();
    }).observe(document.body, { subtree: true, childList: true, attributes: true, attributeFilter: ["class"] });
    addEventListener("hashchange", () => { explainRule(); setTimeout(moduleCheck, 600); });
    addEventListener("storage", e => { if (e.key === "ecet-v2") { applyClasses(); explainRule(); } });
    enter(view);
  }
  if (document.body) boot(); else document.addEventListener("DOMContentLoaded", boot);
})();
