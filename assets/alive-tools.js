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
  const inkSet = (k, v) => idb("readwrite", s => (v && v.length ? s.put(v, k) : s.delete(k)));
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
  const T = { tool: "pen", color: 0, size: 1, penSeen: false, penOnly: false };
  // A surface: canvas + strokes in coordinates normalised to the canvas width (so drawings survive resizes).
  function Surface(canvas, onChange) {
    const g = canvas.getContext("2d"); let strokes = [], hist = [], redo = [], cur = null, W = 1;
    const S = {
      get strokes() { return strokes; },
      load(s) { strokes = s || []; hist = []; redo = []; S.fit(); },
      fit() { const r = canvas.getBoundingClientRect(), d = devicePixelRatio || 1; W = r.width || 1; canvas.width = r.width * d; canvas.height = r.height * d; g.setTransform(d, 0, 0, d, 0, 0); S.draw(); },
      draw() { g.clearRect(0, 0, canvas.width, canvas.height); strokes.forEach(paint); },
      undo() { const h = hist.pop(); if (!h) return; if (h.add) strokes = strokes.filter(s => s !== h.add); else strokes.push(...h.del); redo.push(h); S.draw(); onChange(); },
      redo() { const h = redo.pop(); if (!h) return; if (h.add) strokes.push(h.add); else strokes = strokes.filter(s => !h.del.includes(s)); hist.push(h); S.draw(); onChange(); },
      clear() { if (!strokes.length) return; hist.push({ del: strokes.slice() }); strokes = []; redo = []; S.draw(); onChange(); }
    };
    function paint(s) {
      const p = s.p; g.save(); g.lineCap = g.lineJoin = "round"; g.strokeStyle = g.fillStyle = s.c;
      if (s.t === "hl") { g.globalAlpha = .32; g.globalCompositeOperation = "multiply"; }
      if (p.length === 1) { g.beginPath(); g.arc(p[0][0] * W, p[0][1] * W, s.w / 2 + .6, 0, 7); g.fill(); }
      for (let i = 1; i < p.length; i++) {
        const a = p[i - 1], b = p[i];
        g.lineWidth = s.t === "hl" ? s.w * 5 : s.w * (0.45 + (b[2] ?? .5) * 1.1);
        g.beginPath(); g.moveTo(a[0] * W, a[1] * W); g.lineTo(b[0] * W, b[1] * W); g.stroke();
      }
      g.restore();
    }
    const pos = e => { const r = canvas.getBoundingClientRect(); return [(e.clientX - r.left) / W, (e.clientY - r.top) / W, e.pointerType === "pen" ? (e.pressure || .5) : .5]; };
    function allowed(e) {
      if (e.pointerType === "pen") { if (!T.penSeen) { T.penSeen = true; document.dispatchEvent(new CustomEvent("al-pen")); } return true; }
      return !(T.penOnly || T.penSeen);
    }
    function erase(p) {
      const R = 12 / W, hit = strokes.filter(s => s.p.some(q => Math.hypot(q[0] - p[0], q[1] - p[1]) < R + s.w / W));
      if (hit.length) { strokes = strokes.filter(s => !hit.includes(s)); cur.del.push(...hit); S.draw(); }
    }
    canvas.addEventListener("pointerdown", e => {
      if (!allowed(e) || e.button > 0) return;
      e.preventDefault(); canvas.setPointerCapture(e.pointerId);
      if (T.tool === "eraser") { cur = { eraser: true, del: [] }; erase(pos(e)); return; }
      cur = { t: T.tool, c: COLORS[T.color], w: SIZES[T.size], p: [pos(e)] }; paint(cur);
    });
    canvas.addEventListener("pointermove", e => {
      if (!cur) return;
      const evs = e.getCoalescedEvents ? e.getCoalescedEvents() : [e];
      if (cur.eraser) { evs.forEach(ev => erase(pos(ev))); return; }
      const n0 = cur.p.length; evs.forEach(ev => cur.p.push(pos(ev)));
      paint({ ...cur, p: cur.p.slice(Math.max(0, n0 - 1)) });
    });
    const end = () => {
      if (!cur) return;
      if (cur.eraser) { if (cur.del.length) { hist.push({ del: cur.del }); redo = []; onChange(); } }
      else { strokes.push(cur); hist.push({ add: cur }); redo = []; onChange(); }
      cur = null;
    };
    canvas.addEventListener("pointerup", end); canvas.addEventListener("pointercancel", end);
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
      <label class="al-po"><input type="checkbox" data-do="penonly"> Pen only</label></div>`;
  }
  function syncBars() {
    $$(".al-tools").forEach(b => {
      $$("[data-tool]", b).forEach(x => x.classList.toggle("on", x.dataset.tool === T.tool));
      $$("[data-color]", b).forEach(x => x.classList.toggle("on", +x.dataset.color === T.color));
      const sz = $(".al-sz", b); if (sz) sz.textContent = "SML"[T.size];
      const po = $("[data-do=penonly]", b); if (po) po.checked = T.penOnly || T.penSeen;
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
  let panel = null, sheet = null, scr = null, scrKey = null, lastQ = null, saveT = 0;
  function buildPanel() {
    panel = document.createElement("aside"); panel.className = "al-scratch"; panel.setAttribute("aria-hidden", "true");
    panel.innerHTML = `<div class="al-sbar"><div class="al-stitle"><strong>Scratch paper</strong><span class="al-sq"></span></div>
      ${toolbarHtml(`<button class="al-tb" data-do="bg" title="Background (G)">Plain</button>`)}<button class="al-tb al-close" data-do="close" title="Close (S or Esc)">✕</button></div>
      <div class="al-sheet" data-bg="plain"><canvas></canvas></div>
      <div class="al-shint"><kbd>S</kbd> open/close · <kbd>P</kbd> <kbd>H</kbd> <kbd>E</kbd> tools · <kbd>1</kbd>–<kbd>6</kbd> colours · <kbd>[</kbd> <kbd>]</kbd> size · <kbd>Ctrl</kbd>+<kbd>Z</kbd>/<kbd>Y</kbd> · <kbd>G</kbd> background · <kbd>Shift</kbd>+<kbd>Del</kbd> clear · <span class="al-penst">mouse and touch draw until a pen is used</span></div>`;
    document.body.appendChild(panel);
    sheet = $(".al-sheet", panel);
    scr = Surface($("canvas", sheet), () => { clearTimeout(saveT); saveT = setTimeout(() => scrKey && inkSet(scrKey, scr.strokes), 300); markDot(); });
    panel.addEventListener("click", e => barClick(e, () => scr, b => {
      if (b.dataset.do === "close") openScratch(false);
      else if (b.dataset.do === "bg") setBg(BGS[(BGS.indexOf(sheet.dataset.bg) + 1) % 3]);
    }));
    panel.addEventListener("change", e => barClick(e, () => scr));
    new ResizeObserver(() => panel.classList.contains("open") && scr.fit()).observe(sheet);
    let bg = "plain"; try { bg = localStorage.getItem("ecet-scratch-bg") || "plain"; } catch (e) {}
    setBg(bg); syncBars();
  }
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
      panel.classList.add("open"); panel.setAttribute("aria-hidden", "false"); document.body.classList.add("al-scr-open");
      requestAnimationFrame(async () => { scr.load(await inkGet(scrKey)); setTimeout(() => q.scrollIntoView({ block: "center", behavior: "smooth" }), 80); });
    } else {
      panel.classList.remove("open"); panel.setAttribute("aria-hidden", "true"); document.body.classList.remove("al-scr-open");
      $$(".q.al-scr-on").forEach(x => x.classList.remove("al-scr-on"));
    }
  }
  function nearestQ() {
    const qs = $$(".q").filter(q => qKeyOf(q)); let best = null, bd = 1e9;
    for (const q of qs) { const r = q.getBoundingClientRect(), d = Math.abs(r.top + r.height / 2 - innerHeight / 2); if (r.bottom > 0 && r.top < innerHeight && d < bd) { bd = d; best = q; } }
    return best;
  }
  async function markDot() { if (lastQ) { const b = $(".al-scr-btn", lastQ); if (b) b.classList.toggle("has", !!(scr.strokes.length)); } }
  function addButtons(rootEl) {
    const list = rootEl.nodeType === 1 ? (rootEl.matches(".q") ? [rootEl] : $$(".q", rootEl)) : $$(".q");
    for (const q of list) {
      if (!qKeyOf(q) || $(".al-scr-btn", q)) continue;
      const head = $(".qhead", q) || q;
      const b = document.createElement("button"); b.type = "button"; b.className = "al-scr-btn"; b.title = "Scratch paper (S)"; b.innerHTML = "✎ Scratch";
      head.appendChild(b);
      inkGet(scratchKey(q)).then(s => { if (s && s.length) b.classList.add("has"); });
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
  let inkOn = false, ink = null, inkEl = null, inkKey = null, inkBar = null, inkT = 0;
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
      inkEl = el; inkKey = "ink:" + annKey(el); inkOn = true;
      el.classList.add("al-inkhost");
      let c = $("canvas.al-ink", el); if (!c) { c = document.createElement("canvas"); c.className = "al-ink"; el.appendChild(c); }
      c.classList.add("on");
      ink = Surface(c, () => { clearTimeout(inkT); inkT = setTimeout(() => inkSet(inkKey, ink.strokes), 300); });
      ink.load(await inkGet(inkKey));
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
      const c = inkEl && $("canvas.al-ink", inkEl); if (c) c.classList.remove("on");
    }
  }
  // show saved lesson drawings (read-only) whenever a lesson appears
  async function showSavedInk(el) {
    if (el.dataset.alInk) return; el.dataset.alInk = "1";
    const key = annKey(el); if (!key) return;
    const s = await inkGet("ink:" + key); if (!s || !s.length) return;
    el.classList.add("al-inkhost");
    let c = $("canvas.al-ink", el); if (!c) { c = document.createElement("canvas"); c.className = "al-ink"; el.appendChild(c); }
    const v = Surface(c, () => {}); v.load(s);
    new ResizeObserver(() => v.fit()).observe(el);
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
