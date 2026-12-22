/* Study tools shared by the hub and every reviewer:
   • Scratch paper per question (pen pressure, highlighter, stroke eraser, colours, sizes, undo/redo, backgrounds), saved in IndexedDB.
   • Annotation: text highlights with notes on lessons and question text (localStorage "ecet-annot", included in Gist sync and backups),
     and a pen layer over lessons (IndexedDB).
   Shortcuts: S scratch · A lesson pen · while a tool is open: P/H/E, 1–6, [ ], Ctrl+Z/Y, G, Shift+Delete, Esc. */
(function () {
  "use strict";
  if (window.__aliveTools) return; window.__aliveTools = true;
  const SLUG = (location.pathname.match(/reviewers\/([^/]+)\//) || [])[1] || "hub";
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = t => String(t ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
  const typing = e => !!(e.target.closest && e.target.closest("input:not([type=checkbox]):not([type=radio]):not([type=range]),textarea,select,[contenteditable=true]"));

  // ───────────────────────── storage ─────────────────────────
  const dbP = new Promise(res => {
    try { const r = indexedDB.open("ecet-ink", 1); r.onupgradeneeded = () => r.result.createObjectStore("ink"); r.onsuccess = () => res(r.result); r.onerror = () => res(null); }
    catch (e) { res(null); }
  });
  async function idb(mode, fn) { const db = await dbP; if (!db) return null; return new Promise(res => { try { const st = db.transaction("ink", mode).objectStore("ink"), q = fn(st); q.onsuccess = () => res(q.result ?? null); q.onerror = () => res(null); } catch (e) { res(null); } }); }
  const inkGet = k => idb("readonly", s => s.get(k));
  const empty = v => !v || (Array.isArray(v) ? !v.length : !(v.pages && v.pages.some(p => p.length)));
  const inkSet = (k, v) => idb("readwrite", s => (empty(v) ? s.delete(k) : s.put(v, k)));
  // export / import of every drawing (hub Settings → Data)
  window.aliveInk = {
    async export() { const db = await dbP; if (!db) return {}; return new Promise(res => { const out = {}, st = db.transaction("ink").objectStore("ink"), c = st.openCursor();
      c.onsuccess = () => { const cur = c.result; if (cur) { out[cur.key] = cur.value; cur.continue(); } else res(out); }; c.onerror = () => res(out); }); },
    async import(o) { for (const [k, v] of Object.entries(o || {})) await inkSet(k, v); }
  };
  const ANN = "ecet-annot";
  const annAll = () => { try { return JSON.parse(localStorage.getItem(ANN) || "null") || { upd: 0, items: {} }; } catch (e) { return { upd: 0, items: {} }; } };
  const annSave = o => { o.upd = Date.now(); try { localStorage.setItem(ANN, JSON.stringify(o)); } catch (e) {} };

  // ───────────────────────── drawing core (shared by scratch and lesson pen) ─────────────────────────
  const COLORS = ["#1d1d1f", "#1f4e94", "#c8371e", "#22794a", "#d18a00", "#7a3fb0"], SIZES = [1.6, 3, 6];
  const T = { tool: "pen", color: 0, size: 1, penSeen: false, penOnly: false, shapes: (() => { try { return localStorage.getItem("ecet-shapes") !== "0"; } catch (e) { return true; } })() };

  // ───────────────────────── hold-to-shape ─────────────────────────
  // Draw an enclosed shape and keep the pen still for a moment: it turns into a clean circle, ellipse, triangle, rectangle or polygon.
  // Points are [x, y] in pixels; returns new points (pixels) or null if nothing fits well.
  function recognize(P) {
    if (P.length < 6) return null;
    let L = 0; for (let i = 1; i < P.length; i++) L += Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]);
    const xs = P.map(p => p[0]), ys = P.map(p => p[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
    const bw = x1 - x0, bh = y1 - y0, big = Math.max(bw, bh);
    if (big < 18) return null;
    const A = P[0], B = P[P.length - 1], gap = Math.hypot(B[0] - A[0], B[1] - A[1]);
    const segDist = (p, a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], l2 = dx * dx + dy * dy || 1, t = Math.max(0, Math.min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / l2)); return Math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy); };
    const rdp = (pts, eps) => { if (pts.length < 3) return pts; let m = 0, k = 0; for (let i = 1; i < pts.length - 1; i++) { const d = segDist(pts[i], pts[0], pts[pts.length - 1]); if (d > m) { m = d; k = i; } } return m > eps ? rdp(pts.slice(0, k + 1), eps).slice(0, -1).concat(rdp(pts.slice(k), eps)) : [pts[0], pts[pts.length - 1]]; };
    const dense = (vs, closed) => { const out = []; const n = closed ? vs.length : vs.length - 1;
      for (let i = 0; i < n; i++) { const a = vs[i], b = vs[(i + 1) % vs.length], k = Math.max(2, Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / 3)); for (let j = 0; j < k; j++) out.push([a[0] + (b[0] - a[0]) * j / k, a[1] + (b[1] - a[1]) * j / k]); out.push([b[0], b[1]]); }
      if (!closed) out.push(vs[vs.length - 1]); else out.push([vs[0][0], vs[0][1]]); return out; };
    // enclosed shapes only: straight lines and open strokes stay as drawn
    if (gap > 0.9 * L || P.every(p => segDist(p, A, B) < Math.max(4, gap * 0.06))) return null;
    const closed = gap < Math.max(22, 0.25 * big);
    if (closed) {
      // ellipse / circle: every point sits about the same normalised distance from the centre
      const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2, rx = bw / 2 || 1, ry = bh / 2 || 1;
      const rs = P.map(p => Math.hypot((p[0] - cx) / rx, (p[1] - cy) / ry)), mu = rs.reduce((a, b) => a + b, 0) / rs.length;
      const sd = Math.sqrt(rs.reduce((a, r) => a + (r - mu) ** 2, 0) / rs.length) / mu;
      const loop = P.concat([P[0]]); let v = rdp(loop, big * 0.09); v = v.slice(0, -1);
      while (v.length > 3 && Math.hypot(v[0][0] - v[v.length - 1][0], v[0][1] - v[v.length - 1][1]) < big * 0.12) v.pop();
      for (let k = 0; k < 2; k++) for (let i = 0; v.length > 3 && i < v.length; i++) {   // merge corners that sit close together or barely turn
        const a = v[(i - 1 + v.length) % v.length], c = v[i], d = v[(i + 1) % v.length];
        const t1 = Math.atan2(c[1] - a[1], c[0] - a[0]), t2 = Math.atan2(d[1] - c[1], d[0] - c[0]); let turn = Math.abs(t2 - t1); if (turn > Math.PI) turn = 2 * Math.PI - turn;
        if (Math.hypot(d[0] - c[0], d[1] - c[1]) < big * 0.12) { v.splice((i + 1) % v.length, 1, [(c[0] + d[0]) / 2, (c[1] + d[1]) / 2]); v.splice(i, 1); i--; }
        else if (turn < 0.3) { v.splice(i, 1); i--; }
      }
      // corners or curve? compare how well a polygon and an ellipse each fit the stroke
      const ellErr = rs.reduce((a, r) => a + Math.abs(r - mu), 0) / rs.length * big / 2;
      const polyErr = v.length >= 3 ? P.reduce((a, p) => { let m = 1e9; for (let i = 0; i < v.length; i++) m = Math.min(m, segDist(p, v[i], v[(i + 1) % v.length])); return a + m; }, 0) / P.length : 1e9;
      const isPoly = v.length >= 3 && v.length <= 8 && polyErr < ellErr * 0.8;
      if (!isPoly) {                                                // round loop → circle or ellipse
        if (sd > 0.16) return null;
        const round = Math.abs(bw - bh) < 0.15 * big, RX = round ? (bw + bh) / 4 : rx, RY = round ? RX : ry, out = [];
        for (let i = 0; i <= 96; i++) { const t = i / 96 * Math.PI * 2; out.push([cx + RX * Math.cos(t), cy + RY * Math.sin(t)]); }
        return out;
      }
      if (v.length === 4) {                                         // box: straight-sided if it fills its bounding box
        let ar = 0; for (let i = 0; i < 4; i++) { const a = v[i], b = v[(i + 1) % 4]; ar += a[0] * b[1] - b[0] * a[1]; }
        if (Math.abs(ar) / 2 > 0.82 * bw * bh) return dense([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], true);
      }
      if (v.length >= 3) {                                         // level out nearly flat / upright edges
        const tol = big * 0.05;
        for (let i = 0; i < v.length; i++) { const a = v[i], b = v[(i + 1) % v.length];
          if (Math.abs(a[1] - b[1]) < tol) a[1] = b[1] = (a[1] + b[1]) / 2; else if (Math.abs(a[0] - b[0]) < tol) a[0] = b[0] = (a[0] + b[0]) / 2; }
        return dense(v, true);
      }
      return null;
    }
    return null;
  }
  // A surface: canvas + strokes in coordinates normalised to the canvas width (so drawings survive resizes).
  // The stroke in progress is drawn on a separate live layer, redrawn whole each frame, so it can be smoothed
  // (curves through the midpoints of the pointer samples) and highlighter overlaps stay even.
  function Surface(canvas, onChange) {
    const g = canvas.getContext("2d");
    const live = document.createElement("canvas"); live.className = canvas.className + " al-live"; live.setAttribute("aria-hidden", "true");
    canvas.after(live); const lg = live.getContext("2d");
    let strokes = [], hist = [], redo = [], cur = null, W = 1, raf = 0;
    const S = {
      get strokes() { return strokes; },
      load(s) { strokes = Array.isArray(s) ? s : []; hist = []; redo = []; S.fit(); },
      fit() {
        const r = canvas.getBoundingClientRect(), d = Math.max(1, devicePixelRatio || 1) * 1.5;   // supersample for crisp lines
        W = r.width || 1;
        for (const [c, x] of [[canvas, g], [live, lg]]) { c.width = Math.round(r.width * d); c.height = Math.round(r.height * d); x.setTransform(d, 0, 0, d, 0, 0); }
        S.draw();
      },
      draw() { g.clearRect(0, 0, W, canvas.height); strokes.forEach(s => paint(g, s)); },
      undo() { const h = hist.pop(); if (!h) return; if (h.add) strokes = strokes.filter(s => s !== h.add); else strokes.push(...h.del); redo.push(h); S.draw(); onChange(); },
      redo() { const h = redo.pop(); if (!h) return; if (h.add) strokes.push(h.add); else strokes = strokes.filter(s => !h.del.includes(s)); hist.push(h); S.draw(); onChange(); },
      clear() { if (!strokes.length) return; hist.push({ del: strokes.slice() }); strokes = []; redo = []; S.draw(); onChange(); }
    };
    const widthAt = (s, q) => s.t === "hl" ? s.w * 5 : s.w * (0.45 + (q[2] ?? .5) * 1.1);
    function paint(x, s) {
      const p = s.p, X = q => q[0] * W, Y = q => q[1] * W;
      x.save(); x.lineCap = x.lineJoin = "round"; x.strokeStyle = x.fillStyle = s.c;
      if (s.t === "hl") x.globalAlpha = .32;
      if (p.length < 3) {
        if (p.length === 1) { x.beginPath(); x.arc(X(p[0]), Y(p[0]), widthAt(s, p[0]) / 2, 0, 7); x.fill(); }
        else { x.lineWidth = widthAt(s, p[1]); x.beginPath(); x.moveTo(X(p[0]), Y(p[0])); x.lineTo(X(p[1]), Y(p[1])); x.stroke(); }
        x.restore(); return;
      }
      const mid = (a, b) => [(X(a) + X(b)) / 2, (Y(a) + Y(b)) / 2];
      if (s.t === "hl" || p.every(q => (q[2] ?? .5) === (p[0][2] ?? .5))) {      // constant width: one smooth path
        x.lineWidth = widthAt(s, p[0]); x.beginPath(); x.moveTo(X(p[0]), Y(p[0]));
        for (let i = 1; i < p.length - 1; i++) { const m = mid(p[i], p[i + 1]); x.quadraticCurveTo(X(p[i]), Y(p[i]), m[0], m[1]); }
        x.lineTo(X(p[p.length - 1]), Y(p[p.length - 1])); x.stroke();
      } else {                                                                     // pressure: smooth pieces of varying width
        let a = [X(p[0]), Y(p[0])];
        for (let i = 1; i < p.length - 1; i++) {
          const m = mid(p[i], p[i + 1]); x.lineWidth = widthAt(s, p[i]);
          x.beginPath(); x.moveTo(a[0], a[1]); x.quadraticCurveTo(X(p[i]), Y(p[i]), m[0], m[1]); x.stroke(); a = m;
        }
        x.lineWidth = widthAt(s, p[p.length - 1]); x.beginPath(); x.moveTo(a[0], a[1]); x.lineTo(X(p[p.length - 1]), Y(p[p.length - 1])); x.stroke();
      }
      x.restore();
    }
    const pos = e => { const r = canvas.getBoundingClientRect(); return [(e.clientX - r.left) / W, (e.clientY - r.top) / W, e.pointerType === "pen" ? (e.pressure || .5) : .5]; };
    function allowed(e) {
      if (e.pointerType === "pen") { if (!T.penSeen) { T.penSeen = true; document.dispatchEvent(new CustomEvent("al-pen")); } return true; }
      return !(T.penOnly || T.penSeen);
    }
    function erase(q) {
      const R = 12 / W, hit = strokes.filter(s => s.p.some(v => Math.hypot(v[0] - q[0], v[1] - q[1]) < R + widthAt(s, v) / 2 / W));
      if (hit.length) { strokes = strokes.filter(s => !hit.includes(s)); cur.del.push(...hit); S.draw(); }
    }
    const showLive = () => { raf = 0; lg.clearRect(0, 0, W, live.height); if (cur && !cur.eraser) paint(lg, cur); };
    const target = live;                                                          // the live layer sits on top and takes the pointer
    target.addEventListener("pointerdown", e => {
      if (!allowed(e) || e.button > 0) return;
      e.preventDefault(); target.setPointerCapture(e.pointerId);
      if (T.tool === "eraser") { cur = { eraser: true, del: [] }; erase(pos(e)); return; }
      cur = { t: T.tool, c: COLORS[T.color], w: SIZES[T.size], p: [pos(e)] }; showLive();
    });
    let holdT = 0, holdAt = null;
    function snap() {
      holdT = 0; if (!cur || cur.eraser || cur.snapped || !T.shapes) return;
      const px = cur.p.map(q => [q[0] * W, q[1] * W]), out = recognize(px); if (!out) return;
      const pr = cur.p.reduce((a, q) => a + (q[2] ?? .5), 0) / cur.p.length;
      cur.p = out.map(q => [q[0] / W, q[1] / W, +pr.toFixed(2)]); cur.snapped = true; showLive();
      live.classList.remove("al-snap"); void live.offsetWidth; live.classList.add("al-snap");
      if (navigator.vibrate) try { navigator.vibrate(8); } catch (e) {}
    }
    const armHold = q => {                                                        // re-arm only on real movement, so a resting pen still counts as "holding"
      if (!holdAt || Math.hypot(q[0] - holdAt[0], q[1] - holdAt[1]) * W > 4) { holdAt = q; clearTimeout(holdT); holdT = setTimeout(snap, 550); }
    };
    target.addEventListener("pointermove", e => {
      if (!cur) return;
      const evs = e.getCoalescedEvents ? e.getCoalescedEvents() : [e];
      if (cur.eraser) { evs.forEach(ev => erase(pos(ev))); return; }
      if (cur.snapped) return;                                                    // shape is set; lift to keep it
      const min = 1.5 / W;                                                        // drop samples closer than 1.5 px (removes the pixel staircase)
      for (const ev of evs) { const q = pos(ev), l = cur.p[cur.p.length - 1]; if (Math.hypot(q[0] - l[0], q[1] - l[1]) >= min) cur.p.push(q); }
      if (T.shapes && T.tool !== "eraser") armHold(pos(e));
      if (!raf) raf = requestAnimationFrame(showLive);
    });
    const end = () => {
      clearTimeout(holdT); holdT = 0; holdAt = null;
      if (!cur) return;
      delete cur.snapped;
      if (cur.eraser) { if (cur.del.length) { hist.push({ del: cur.del }); redo = []; onChange(); } }
      else { cur.p = cur.p.map(q => [+q[0].toFixed(5), +q[1].toFixed(5), +(q[2] ?? .5).toFixed(2)]); strokes.push(cur); paint(g, cur); hist.push({ add: cur }); redo = []; onChange(); }
      cur = null; lg.clearRect(0, 0, W, live.height);
    };
    target.addEventListener("pointerup", end); target.addEventListener("pointercancel", end);
    S.live = live;
    return S;
  }

  // ───────────────────────── toolbar (used by both tools) ─────────────────────────
  function toolbarHtml(extra) {
    return `<div class="al-tools">
      <button data-tool="pen" class="al-tb" title="Pen (P)">Pen</button><button data-tool="hl" class="al-tb" title="Highlighter (H)">Highlighter</button><button data-tool="eraser" class="al-tb" title="Eraser (E)">Eraser</button>
      <span class="al-sep"></span>${COLORS.map((c, i) => `<button class="al-sw" data-color="${i}" style="background:${c}" title="Colour ${i + 1}" aria-label="Colour ${i + 1}"></button>`).join("")}
      <span class="al-sep"></span><button class="al-tb" data-size="-1" title="Thinner ([)">−</button><span class="al-sz">M</span><button class="al-tb" data-size="1" title="Thicker (])">+</button>
      <span class="al-sep"></span><button class="al-tb" data-do="undo" title="Undo (Ctrl+Z)">↶</button><button class="al-tb" data-do="redo" title="Redo (Ctrl+Y)">↷</button>
      ${extra}<button class="al-tb" data-do="clear" title="Clear (Shift+Delete)">Clear</button>
      <label class="al-po" title="Draw a box, circle, triangle or any enclosed shape and keep the pen still for a moment to make it neat"><input type="checkbox" data-do="shapes"> Hold to shape</label>
      <label class="al-po"><input type="checkbox" data-do="penonly"> Pen only</label></div>`;
  }
  function syncBars() {
    $$(".al-tools").forEach(b => {
      $$("[data-tool]", b).forEach(x => x.classList.toggle("on", x.dataset.tool === T.tool));
      $$("[data-color]", b).forEach(x => x.classList.toggle("on", +x.dataset.color === T.color));
      const sz = $(".al-sz", b); if (sz) sz.textContent = "SML"[T.size];
      const po = $("[data-do=penonly]", b); if (po) po.checked = T.penOnly || T.penSeen;
      const sh = $("[data-do=shapes]", b); if (sh) sh.checked = T.shapes;
    });
  }
  let confirmAt = 0;
  function barClick(e, surface, extraFn) {
    const b = e.target.closest("button,input"); if (!b) return;
    if (b.dataset.tool) T.tool = b.dataset.tool;
    else if (b.dataset.color) { T.color = +b.dataset.color; if (T.tool === "eraser") T.tool = "pen"; }
    else if (b.dataset.size) T.size = Math.max(0, Math.min(2, T.size + +b.dataset.size));
    else if (b.dataset.do === "undo") surface().undo();
    else if (b.dataset.do === "redo") surface().redo();
    else if (b.dataset.do === "clear") clearConfirm(b, surface);
    else if (b.dataset.do === "shapes") { T.shapes = b.checked; try { localStorage.setItem("ecet-shapes", b.checked ? "1" : "0"); } catch (e) {} }
    else if (b.dataset.do === "penonly") { T.penOnly = b.checked; if (!b.checked) T.penSeen = false; }
    else if (extraFn) extraFn(b);
    syncBars();
  }
  function clearConfirm(btn, surface) {
    if (!surface().strokes.length) return;
    if (Date.now() - confirmAt > 2500) { confirmAt = Date.now(); if (btn) { btn.textContent = "Press again to clear"; setTimeout(() => btn.textContent = "Clear", 2500); } return; }
    surface().clear(); if (btn) btn.textContent = "Clear";
  }

  // ───────────────────────── scratch paper ─────────────────────────
  const BGS = ["plain", "grid", "lined"];
  let panel = null, sheet = null, scr = null, scrKey = null, lastQ = null, saveT = 0, pages = [[]], page = 0;
  const saveScratch = () => { pages[page] = scr.strokes; clearTimeout(saveT); saveT = setTimeout(() => scrKey && inkSet(scrKey, pages.some(p => p.length) ? { pages, cur: page } : null), 300); };
  function showPage(i) {
    pages[page] = scr.strokes; page = Math.max(0, Math.min(pages.length - 1, i)); scr.load(pages[page]);
    $(".al-pg", panel).textContent = `Page ${page + 1} of ${pages.length}`;
    $("[data-do=pgprev]", panel).disabled = page === 0; $("[data-do=pgnext]", panel).disabled = page === pages.length - 1;
    $("[data-do=pgdel]", panel).disabled = pages.length === 1;
  }
  function addPage() { pages[page] = scr.strokes; pages.splice(page + 1, 0, []); page++; scr.load(pages[page]); showPage(page); saveScratch(); }
  let delAt = 0;
  function delPage(btn) {
    if (pages.length === 1) return;
    if (pages[page].length && Date.now() - delAt > 2500) { delAt = Date.now(); btn.textContent = "Press again"; setTimeout(() => btn.textContent = "Delete page", 2500); return; }
    pages.splice(page, 1); page = Math.min(page, pages.length - 1); scr.load(pages[page]); showPage(page); saveScratch(); btn.textContent = "Delete page";
  }
  function buildPanel() {
    panel = document.createElement("aside"); panel.className = "al-scratch"; panel.setAttribute("aria-hidden", "true");
    panel.innerHTML = `<div class="al-sbar"><div class="al-stitle"><strong>Scratch paper</strong><span class="al-sq"></span>
        <span class="al-pager"><button class="al-tb" data-do="pgprev" title="Previous page (Page Up)">‹</button><span class="al-pg">Page 1 of 1</span><button class="al-tb" data-do="pgnext" title="Next page (Page Down)">›</button>
        <button class="al-tb" data-do="pgadd" title="New page (N)">+ Page</button><button class="al-tb" data-do="pgdel" title="Delete this page">Delete page</button></span></div>
      ${toolbarHtml(`<button class="al-tb" data-do="bg" title="Background (G)">Plain</button>`)}<button class="al-tb al-close" data-do="close" title="Close (S or Esc)">✕</button></div>
      <div class="al-sheet" data-bg="plain"><canvas></canvas></div>
      <div class="al-shint"><kbd>S</kbd> open/close · <kbd>N</kbd> new page · <kbd>PgUp</kbd>/<kbd>PgDn</kbd> pages · <kbd>P</kbd> <kbd>H</kbd> <kbd>E</kbd> tools · <kbd>1</kbd>–<kbd>6</kbd> colours · <kbd>[</kbd> <kbd>]</kbd> size · <kbd>Ctrl</kbd>+<kbd>Z</kbd>/<kbd>Y</kbd> · <kbd>G</kbd> background · <kbd>Shift</kbd>+<kbd>Del</kbd> clear · hold still after closing a shape to make it neat · <span class="al-penst">mouse and touch draw until a pen is used</span></div>`;
    document.body.appendChild(panel);
    sheet = $(".al-sheet", panel);
    // drag the left edge to resize (saved per device); arrow keys on the handle; double-click resets
    const grip = document.createElement("div"); grip.className = "al-grip"; grip.tabIndex = 0; grip.setAttribute("role", "separator");
    grip.setAttribute("aria-label", "Resize scratch paper"); grip.title = "Drag to resize · double-click to reset"; panel.prepend(grip);
    // Width limits: 320–900 px, always leaving at least 520 px of page beside it so the question stays readable; small screens use the full width.
    const maxW = () => innerWidth < 760 ? innerWidth : Math.max(320, Math.min(900, innerWidth - sideW() - 520, innerWidth * 0.6));
    const setW = w => { const v = Math.round(Math.max(Math.min(320, innerWidth), Math.min(maxW(), w))); document.documentElement.style.setProperty("--al-scr-w", v + "px"); try { localStorage.setItem("ecet-scratch-w", v); } catch (e) {} pushCheck(); };
    let w0 = 0; try { w0 = +localStorage.getItem("ecet-scratch-w") || 0; } catch (e) {} if (w0) setW(w0);
    grip.addEventListener("pointerdown", e => {
      e.preventDefault(); grip.setPointerCapture(e.pointerId); panel.classList.add("al-resizing");
      const move = ev => setW(innerWidth - ev.clientX), up = () => { grip.removeEventListener("pointermove", move); panel.classList.remove("al-resizing"); scr.fit(); };
      grip.addEventListener("pointermove", move); grip.addEventListener("pointerup", up, { once: true }); grip.addEventListener("pointercancel", up, { once: true });
    });
    addEventListener("resize", () => { const cur = +localStorage.getItem("ecet-scratch-w") || 0; if (cur) setW(cur); });
    grip.addEventListener("dblclick", () => { document.documentElement.style.removeProperty("--al-scr-w"); try { localStorage.removeItem("ecet-scratch-w"); } catch (e) {} pushCheck(); scr.fit(); });
    grip.addEventListener("keydown", e => { if (e.key === "ArrowLeft" || e.key === "ArrowRight") { e.preventDefault(); e.stopPropagation(); setW(panel.getBoundingClientRect().width + (e.key === "ArrowLeft" ? 40 : -40)); scr.fit(); } });
    scr = Surface($("canvas", sheet), () => { saveScratch(); markDot(); });
    panel.addEventListener("click", e => barClick(e, () => scr, b => {
      if (b.dataset.do === "close") openScratch(false);
      else if (b.dataset.do === "bg") setBg(BGS[(BGS.indexOf(sheet.dataset.bg) + 1) % 3]);
      else if (b.dataset.do === "pgprev") showPage(page - 1);
      else if (b.dataset.do === "pgnext") showPage(page + 1);
      else if (b.dataset.do === "pgadd") addPage();
      else if (b.dataset.do === "pgdel") delPage(b);
    }));
    panel.addEventListener("change", e => barClick(e, () => scr));
    new ResizeObserver(() => panel.classList.contains("open") && scr.fit()).observe(sheet);
    let bg = "plain"; try { bg = localStorage.getItem("ecet-scratch-bg") || "plain"; } catch (e) {}
    setBg(bg); syncBars();
  }
  // push the page aside only while the panel takes at most half a wide screen; wider, it floats over the page
  // width of a fixed left sidebar (reviewer nav / hub side), so "room for the page" means room for the actual questions
  function sideW() { const n = document.querySelector(".side, nav"); if (!n) return 0; const r = n.getBoundingClientRect(); return r.left < 5 && r.height > innerHeight * 0.6 && r.width < innerWidth * 0.4 ? r.width : 0; }
  function pushCheck() { if (!panel) return; const w = panel.getBoundingClientRect().width; document.body.classList.toggle("al-scr-push", panel.classList.contains("open") && innerWidth >= 1000 && innerWidth - sideW() - w >= 480); }
  addEventListener("resize", pushCheck);
  function setBg(b) { sheet.dataset.bg = b; const btn = $("[data-do=bg]", panel); if (btn) btn.textContent = b[0].toUpperCase() + b.slice(1); try { localStorage.setItem("ecet-scratch-bg", b); } catch (e) {} }
  const qKeyOf = q => q.id || q.dataset.key || q.dataset.k || q.dataset.id || "";
  const scratchKey = q => "scr:" + SLUG + ":" + qKeyOf(q);
  async function openScratch(open, q) {
    if (!panel) buildPanel();
    open = open ?? !panel.classList.contains("open");
    if (open) {
      q = q || lastQ || nearestQ(); if (!q) return;
      lastQ = q; scrKey = scratchKey(q);
      const lab = q.querySelector(".qlab, .qhead b"); $(".al-sq", panel).textContent = lab ? "· question " + lab.textContent.replace(/[.\s]+$/, "") : "";
      $$(".q.al-scr-on").forEach(x => x.classList.remove("al-scr-on")); q.classList.add("al-scr-on");
      panel.classList.add("open"); panel.setAttribute("aria-hidden", "false"); document.body.classList.add("al-scr-open"); pushCheck();
      requestAnimationFrame(async () => { const d = await inkGet(scrKey); pages = Array.isArray(d) ? [d] : (d && d.pages && d.pages.length ? d.pages : [[]]); page = Math.min((d && d.cur) || 0, pages.length - 1);
        scr.load(pages[page]); showPage(page); setTimeout(() => q.scrollIntoView({ block: "center", behavior: "smooth" }), 80); });
    } else {
      panel.classList.remove("open"); panel.setAttribute("aria-hidden", "true"); document.body.classList.remove("al-scr-open", "al-scr-push");
      $$(".q.al-scr-on").forEach(x => x.classList.remove("al-scr-on"));
    }
  }
  function nearestQ() {
    const qs = $$(".q").filter(q => qKeyOf(q)); let best = null, bd = 1e9;
    for (const q of qs) { const r = q.getBoundingClientRect(), d = Math.abs(r.top + r.height / 2 - innerHeight / 2); if (r.height && d < bd) { bd = d; best = q; } }
    return best;
  }
  function markDot() { if (lastQ) { const b = $(".al-scr-btn", lastQ); if (b) b.classList.toggle("has", pages.some((p, i) => (i === page ? scr.strokes : p).length)); } }
  function addButtons(rootEl) {
    const list = rootEl.nodeType === 1 ? (rootEl.matches(".q") ? [rootEl] : $$(".q", rootEl)) : $$(".q");
    for (const q of list) {
      if (!qKeyOf(q) || $(".al-scr-btn", q)) continue;
      const head = $(".qhead", q) || q;
      const b = document.createElement("button"); b.type = "button"; b.className = "al-scr-btn"; b.title = "Scratch paper (S)"; b.innerHTML = "✎ Scratch";
      head.appendChild(b);
      inkGet(scratchKey(q)).then(d => { if (d && (Array.isArray(d) ? d.length : d.pages && d.pages.some(p => p.length))) b.classList.add("has"); });
    }
  }
  document.addEventListener("click", e => {
    const b = e.target.closest(".al-scr-btn"); if (!b) return;
    e.preventDefault(); e.stopPropagation();
    const q = b.closest(".q"); if (panel && panel.classList.contains("open") && lastQ === q) openScratch(false); else openScratch(true, q);
  }, true);
  document.addEventListener("pointerover", e => { const q = e.target.closest && e.target.closest(".q"); if (q && qKeyOf(q)) lastQ = q; }, true);
  document.addEventListener("focusin", e => { const q = e.target.closest && e.target.closest(".q"); if (q && qKeyOf(q)) lastQ = q; }, true);
  document.addEventListener("al-pen", () => { $$(".al-penst").forEach(s => s.textContent = "pen detected — finger now scrolls"); syncBars(); });

  // ───────────────────────── annotation: text highlights + notes ─────────────────────────
  const ANN_SEL = ".lesson, .qtext, .qq";
  function annKey(el) {
    if (el.matches(".lesson")) return SLUG + ":" + (location.hash || "#") + ":lesson:" + $$(".lesson").indexOf(el);
    const q = el.closest(".q"); return q && qKeyOf(q) ? SLUG + ":q:" + qKeyOf(q) : null;
  }
  // text nodes in reading order, skipping KaTeX's hidden MathML copy
  function texts(el) {
    const out = [], w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, { acceptNode: n => n.parentElement && n.parentElement.closest(".katex-mathml, .al-ink, script, style") ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT });
    let n, pos = 0; while ((n = w.nextNode())) { out.push([n, pos]); pos += n.data.length; }
    return { nodes: out, text: out.map(x => x[0].data).join("") };
  }
  function offsetsOf(el, range) {
    const { nodes } = texts(el); let s = -1, e = -1;
    for (const [n, p] of nodes) {
      if (n === range.startContainer) s = p + range.startOffset;
      if (n === range.endContainer) e = p + range.endOffset;
    }
    if (s < 0) { const r = document.createRange(); r.setStart(el, 0); r.setEnd(range.startContainer, range.startOffset); s = r.toString().length; }
    if (e < 0) { const r = document.createRange(); r.setStart(el, 0); r.setEnd(range.endContainer, range.endOffset); e = r.toString().length; }
    return [Math.min(s, e), Math.max(s, e)];
  }
  function paintHighlights(el) {
    const key = annKey(el); if (!key) return;
    $$("mark.al-hl", el).forEach(m => m.replaceWith(...m.childNodes)); el.normalize();
    const list = (annAll().items[key] || []).slice().sort((a, b) => b.s - a.s);   // from the end, so earlier offsets stay valid
    for (const [i, a] of list.entries()) {
      let { nodes, text } = texts(el), s = a.s, e = a.e;
      if (text.slice(s, e) !== a.q) { const at = text.indexOf(a.q); if (at < 0) continue; s = at; e = at + a.q.length; }
      for (const [n, p] of nodes.slice().reverse()) {
        const ns = Math.max(s, p), ne = Math.min(e, p + n.data.length); if (ns >= ne) continue;
        if (n.parentElement.closest(".katex")) continue;                           // never split typeset math
        const mid = n.splitText(ns - p); mid.splitText(ne - ns);
        const m = document.createElement("mark"); m.className = "al-hl"; m.dataset.id = a.id; if (a.n) m.dataset.note = a.n;
        mid.replaceWith(m); m.appendChild(mid);
      }
    }
    el.dataset.alAnn = "1";
  }
  function paintAll(rootEl) { for (const el of $$(ANN_SEL, rootEl.nodeType === 1 ? rootEl : document)) if (!el.dataset.alAnn) paintHighlights(el); if (rootEl.nodeType === 1 && rootEl.matches && rootEl.matches(ANN_SEL) && !rootEl.dataset.alAnn) paintHighlights(rootEl); }

  const pop = document.createElement("div"); pop.className = "al-annpop"; pop.hidden = true;
  pop.innerHTML = `<button type="button" data-a="hl">Highlight</button><button type="button" data-a="note">Note…</button>`;
  const box = document.createElement("div"); box.className = "al-notebox"; box.hidden = true;
  box.innerHTML = `<label class="al-small" for="al-note">Note</label><textarea id="al-note" rows="3"></textarea>
    <div class="al-row"><button type="button" data-a="save" class="al-tb on">Save</button><button type="button" data-a="del" class="al-tb">Remove highlight</button><button type="button" data-a="cancel" class="al-tb">Cancel</button></div>`;
  const tip = document.createElement("div"); tip.className = "al-tip"; tip.hidden = true;
  let sel = null, editing = null;
  function selectionInfo() {
    const s = getSelection(); if (!s.rangeCount || s.isCollapsed) return null;
    const r = s.getRangeAt(0), el = r.commonAncestorContainer.nodeType === 1 ? r.commonAncestorContainer.closest(ANN_SEL) : r.commonAncestorContainer.parentElement.closest(ANN_SEL);
    if (!el || !annKey(el) || !r.toString().trim()) return null;
    return { el, range: r };
  }
  document.addEventListener("mouseup", () => setTimeout(showPop, 10));
  document.addEventListener("keyup", e => { if (e.shiftKey) setTimeout(showPop, 10); });
  document.addEventListener("selectionchange", () => { if (!getSelection() || getSelection().isCollapsed) setTimeout(() => { if (getSelection().isCollapsed) pop.hidden = true; }, 200); });
  function showPop() {
    sel = selectionInfo(); if (!sel) { pop.hidden = true; return; }
    const r = sel.range.getBoundingClientRect();
    pop.style.left = Math.max(8, Math.min(innerWidth - 220, r.left)) + scrollX + "px"; pop.style.top = (r.top + scrollY - 48) + "px"; pop.hidden = false;
  }
  pop.addEventListener("mousedown", e => e.preventDefault());
  pop.addEventListener("click", e => {
    const a = e.target.dataset.a; if (!a || !sel) return;
    const [s, en] = offsetsOf(sel.el, sel.range), q = sel.range.toString(), key = annKey(sel.el), all = annAll();
    const rec = { id: Date.now().toString(36) + Math.random().toString(36).slice(2, 6), s, e: en, q, n: "" };
    (all.items[key] ||= []).push(rec); annSave(all);
    getSelection().removeAllRanges(); pop.hidden = true; paintHighlights(sel.el);
    if (a === "note") { const m = $(`mark.al-hl[data-id="${rec.id}"]`, sel.el); if (m) openNote(m, sel.el); }
  });
  function openNote(m, el) {
    editing = { id: m.dataset.id, el }; $("#al-note", box).value = m.dataset.note || ""; box.hidden = false; $("#al-note", box).focus();
  }
  box.addEventListener("click", e => {
    const a = e.target.dataset.a; if (!a || !editing) return;
    const key = annKey(editing.el), all = annAll(), list = all.items[key] || [], rec = list.find(x => x.id === editing.id);
    if (a === "save" && rec) rec.n = $("#al-note", box).value.trim();
    if (a === "del") all.items[key] = list.filter(x => x.id !== editing.id);
    if (a !== "cancel") { if (all.items[key] && !all.items[key].length) delete all.items[key]; annSave(all); paintHighlights(editing.el); }
    box.hidden = true; editing = null;
  });
  document.addEventListener("click", e => {
    const m = e.target.closest && e.target.closest("mark.al-hl"); if (!m || !getSelection().isCollapsed) return;
    const el = m.closest(ANN_SEL); if (el) { e.preventDefault(); e.stopPropagation(); openNote(m, el); }
  }, true);
  document.addEventListener("mouseover", e => {
    const m = e.target.closest && e.target.closest("mark.al-hl[data-note]"); if (!m) { tip.hidden = true; return; }
    const r = m.getBoundingClientRect(); tip.textContent = m.dataset.note; tip.style.left = r.left + scrollX + "px"; tip.style.top = r.bottom + scrollY + 6 + "px"; tip.hidden = false;
  });

  // ───────────────────────── annotation: pen layer over lessons ─────────────────────────
  let inkOn = false, ink = null, inkEl = null, inkBar = null;
  function lessonUnderView() {
    const ls = $$(".lesson").filter(l => l.offsetParent); let best = null, bd = 1e9;
    for (const l of ls) { const r = l.getBoundingClientRect(); const d = r.top > innerHeight ? 1e8 : Math.abs(r.top); if (r.bottom > 0 && d < bd) { bd = d; best = l; } }
    return best || ls[0] || null;
  }
  async function toggleInk(on) {
    on = on ?? !inkOn;
    if (on) {
      const el = lessonUnderView(); if (!el) { flash("Open a module's study guide to draw on it."); return; }
      if (el.tagName === "DETAILS") el.open = true;
      inkEl = el; inkOn = true;
      ink = inkSurface(el); ink.live.classList.add("on");
      if (!inkBar) {
        inkBar = document.createElement("div"); inkBar.className = "al-inkbar";
        inkBar.innerHTML = `<strong>Lesson pen</strong>${toolbarHtml("")}<button class="al-tb on" data-do="done" title="Done (A)">Done</button>`;
        document.body.appendChild(inkBar);
        inkBar.addEventListener("click", e => barClick(e, () => ink, b => { if (b.dataset.do === "done") toggleInk(false); }));
        inkBar.addEventListener("change", e => barClick(e, () => ink));
      }
      inkBar.hidden = false; document.body.classList.add("al-inking"); syncBars();
    } else {
      inkOn = false; document.body.classList.remove("al-inking"); if (inkBar) inkBar.hidden = true;
      if (inkEl && inkEl._alInk) inkEl._alInk.live.classList.remove("on");
    }
  }
  // show saved lesson drawings (read-only) whenever a lesson appears
  // One drawing surface per lesson element: shows saved strokes, becomes editable while the lesson pen is on.
  function inkSurface(el) {
    if (el._alInk) return el._alInk;
    el.classList.add("al-inkhost");
    const c = document.createElement("canvas"); c.className = "al-ink"; el.appendChild(c);
    let t = 0; const surf = Surface(c, () => { clearTimeout(t); t = setTimeout(() => inkSet("ink:" + annKey(el), surf.strokes), 300); });
    el._alInk = surf; new ResizeObserver(() => surf.fit()).observe(el);
    inkGet("ink:" + annKey(el)).then(s => surf.load(s));
    return surf;
  }
  async function showSavedInk(el) {
    if (el.dataset.alInk) return; el.dataset.alInk = "1";
    const key = annKey(el); if (!key) return;
    const s = await inkGet("ink:" + key); if (s && s.length) inkSurface(el);
  }
  function flash(msg) { if (window.aliveToast) window.aliveToast(msg); else { const t = document.createElement("div"); t.className = "al-toast"; t.textContent = msg; document.body.appendChild(t); setTimeout(() => t.remove(), 2400); } }

  // ───────────────────────── keyboard ─────────────────────────
  window.addEventListener("keydown", e => {
    if (typing(e)) return;
    const open = panel && panel.classList.contains("open"), active = open ? scr : inkOn ? ink : null, k = e.key.toLowerCase();
    if (active && (e.ctrlKey || e.metaKey)) {
      if (k === "z" && !e.shiftKey) { e.preventDefault(); e.stopImmediatePropagation(); active.undo(); }
      else if (k === "y" || (k === "z" && e.shiftKey)) { e.preventDefault(); e.stopImmediatePropagation(); active.redo(); }
      return;
    }
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    if (k === "s" && !inkOn) { e.preventDefault(); e.stopImmediatePropagation(); openScratch(); return; }
    if (k === "a" && !open) { e.preventDefault(); e.stopImmediatePropagation(); toggleInk(); return; }
    if (!active) return;
    let used = true;
    if (k === "p") T.tool = "pen"; else if (k === "h") T.tool = "hl"; else if (k === "e") T.tool = "eraser";
    else if (e.key >= "1" && e.key <= "6") { T.color = +e.key - 1; if (T.tool === "eraser") T.tool = "pen"; }
    else if (e.key === "[") T.size = Math.max(0, T.size - 1); else if (e.key === "]") T.size = Math.min(2, T.size + 1);
    else if (k === "g" && open) setBg(BGS[(BGS.indexOf(sheet.dataset.bg) + 1) % 3]);
    else if (k === "n" && open) addPage();
    else if (e.key === "PageDown" && open) showPage(page + 1);
    else if (e.key === "PageUp" && open) showPage(page - 1);
    else if (e.key === "Delete" && e.shiftKey) { confirmAt = confirmAt && Date.now() - confirmAt < 2500 ? confirmAt : Date.now() - 1; active.clear(); }
    else if (e.key === "Escape") { if (open) openScratch(false); else toggleInk(false); }
    else used = false;
    if (used) { e.preventDefault(); e.stopImmediatePropagation(); syncBars(); }   // keep answer shortcuts (1–4, A–D) from firing
  }, true);

  // ───────────────────────── boot ─────────────────────────
  function boot() {
    document.body.append(pop, box, tip);
    addButtons(document); paintAll(document); $$(".lesson").forEach(showSavedInk);
    new MutationObserver(muts => {
      for (const m of muts) for (const n of m.addedNodes) {
        if (n.nodeType !== 1 || n.closest && n.closest(".al-scratch, .al-inkbar, .al-annpop, .al-notebox")) continue;
        if (n.matches && n.matches("mark.al-hl, canvas.al-ink")) continue;
        addButtons(n); paintAll(n);
        (n.matches && n.matches(".lesson") ? [n] : $$(".lesson", n)).forEach(showSavedInk);
      }
    }).observe(document.body, { childList: true, subtree: true });
    addEventListener("hashchange", () => { if (panel && panel.classList.contains("open")) openScratch(false); if (inkOn) toggleInk(false); });
    addEventListener("storage", e => { if (e.key === ANN) $$(ANN_SEL).forEach(paintHighlights); });
  }
  if (document.body) boot(); else document.addEventListener("DOMContentLoaded", boot);
})();
