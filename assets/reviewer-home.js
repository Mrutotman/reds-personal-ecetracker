/* One "Home & tracker" page for every course reviewer, laid out like the AEM reviewer:
   progress ring + four stat boxes, a module tracker table and a final-set tracker.
   It keeps each reviewer's own title and intro, reads progress from that reviewer's saved data,
   and redraws whenever the reviewer draws its home page. Reviewers that already have this layout are left alone. */
(function () {
  "use strict";
  const slug = (location.pathname.match(/reviewers\/([^/]+)\//) || [])[1];
  const view = document.getElementById("view");
  if (!slug || !view) return;
  const MASTER = 0.8, PASS = 0.8;
  let C = null, busy = false;

  const s = document.createElement("script");                     // the course's item bank (answers, module titles)
  s.src = `../../content/${slug}/course.js`;
  s.onload = () => { C = (window.CONTENT || {})[slug] || null; navNames(); draw(); sheet(); };
  document.head.appendChild(s);

  // Short sidebar names for reviewers whose sidebar only says "Module N".
  const SHORT = {
    de1: ["Number Systems & Codes", "Logic Gates & Families", "Boolean Algebra", "Karnaugh Maps", "Combinational Logic", "Arithmetic Circuits",
          "Decoders, Encoders, MUX", "Latches & Flip-Flops", "Counters", "Shift Registers & Sequential"],
    edct: ["Semiconductor Diode", "Diode Equivalent Circuit", "Wave Shaping Circuits", "Special Purpose Diodes", "Power Supply",
           "Bipolar Junction Transistor", "BJT Small-Signal Analysis", "Field Effect Transistor", "FET Small-Signal Analysis"]
  }[slug];
  const shortName = m => (SHORT && SHORT[m.n - 1]) || m.short || m.title;
  function navNames() {
    if (!C) return;
    for (const a of document.querySelectorAll('nav a[href^="#m"]')) {
      const n = +a.getAttribute("href").slice(2), m = C.modules.find(x => x.n === n); if (!m) continue;
      const span = a.querySelector("span") || a;
      if (/^\s*Module\s*\d+\s*$/.test(span.textContent)) span.textContent = `${n}. ${shortName(m)}`;
    }
  }
  { const nav = document.querySelector("nav"); if (nav) new MutationObserver(() => navNames()).observe(nav, { childList: true }); }

  const isHome = () => { const h = location.hash.slice(1); return !h || h === "home"; };
  const pct = (a, b) => (b ? Math.round((100 * a) / b) : 0);
  const esc = t => String(t ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;");

  // Read this reviewer's saved answers (three storage formats exist across the reviewers).
  function answers() {
    let o = null; try { o = JSON.parse(localStorage.getItem(C.legacy.key) || "null"); } catch (e) {}
    o = o || {};
    const byId = {}; C.modules.forEach(m => m.items.forEach(it => (byId[it.id] = it))); C.finals.forEach(f => f.items.forEach(it => (byId[it.id] = it)));
    const ok = {};                                                   // id -> true/false (answered)
    if (C.legacy.fmt === "mark") for (const [k, v] of Object.entries(o.mark || {})) { if (byId[k] && (v === 0 || v === 1 || v === true || v === false)) ok[k] = v === 1 || v === true; }
    if (C.legacy.fmt === "a") for (const [k, v] of Object.entries(o.a || {})) { if (byId[k] && v && v.p != null) ok[k] = v.p === byId[k].cor; }
    if (C.legacy.fmt === "pick") for (const [k, v] of Object.entries(o.pick || {})) { if (byId[k]) ok[k] = v === byId[k].cor; }
    const read = n => !!(o.read && (o.read[n] || o.read["m" + n] || o.read[String(n)]));
    return { ok, read };
  }
  // For assets/alive.js: one module's progress (guide read, answered, right, total), or null before the bank loads.
  window.ehModuleState = n => {
    if (!C) return null;
    const m = C.modules.find(x => x.n === +n); if (!m) return null;
    const { ok, read } = answers(); let done = 0, right = 0;
    for (const it of m.items) if (it.id in ok) { done++; if (ok[it.id]) right++; }
    return { read: read(m.n), done, right, total: m.items.length };
  };

  function ring(p) {
    const R = 62, L = 2 * Math.PI * R;
    return `<svg class="eh-ring" viewBox="0 0 150 150" role="img" aria-label="${p}% overall progress"><circle class="bg" cx="75" cy="75" r="${R}"/>
      <circle class="fg" cx="75" cy="75" r="${R}" stroke-dasharray="${L}" stroke-dashoffset="${L * (1 - p / 100)}" transform="rotate(-90 75 75)"/>
      <text x="75" y="80" text-anchor="middle" font-size="30">${p}%</text><text x="75" y="102" text-anchor="middle" font-size="12" class="sub">overall</text></svg>`;
  }

  // Final-set links come from the reviewer's own sidebar ("Set A" → its href).
  function finalHref(k, id) {
    for (const a of document.querySelectorAll("nav a")) if (new RegExp("Set\\s*" + id + "\\b").test(a.textContent)) return a.getAttribute("href");
    return "#final-" + id.toLowerCase();
  }

  function html(title, lead) {
    const { ok, read } = answers();
    const tag = (cls, t) => `<span class="eh-tag ${cls}">${t}</span>`;
    let all = 0, right = 0, nm = 0, nr = 0, nf = 0, rows = "", frows = "";
    for (const m of C.modules) {
      const n = m.items.length; let done = 0, r = 0;
      for (const it of m.items) { if (it.id in ok) { done++; if (ok[it.id]) r++; } }
      all += n; right += r;
      const mastered = r >= Math.ceil(MASTER * n); if (mastered) nm++; if (read(m.n)) nr++;
      const st = mastered ? tag("ok", "Mastered") : done ? tag("go", "In progress") : tag("no", "Not started");
      rows += `<tr><td><a href="#m${m.n}"><b>${m.n}.</b> ${shortName(m)}</a><div class="eh-bar"><div style="width:${pct(r, n)}%"></div></div></td>
        <td class="c">${read(m.n) ? "✓" : ""}</td><td class="c">${done}/${n}</td><td class="c">${done ? r : "—"}</td><td class="c">${st}</td></tr>`;
    }
    C.finals.forEach((f, k) => {
      const n = f.items.length; let done = 0, r = 0;
      for (const it of f.items) { if (it.id in ok) { done++; if (ok[it.id]) r++; } }
      all += n; right += r;
      const passed = done === n && r >= Math.ceil(PASS * n); if (passed) nf++;
      const st = passed ? tag("ok", "Passed") : done ? tag("go", `${done}/${n} answered`) : tag("no", "Not started");
      frows += `<tr><td><a href="${finalHref(k, f.id)}"><b>Set ${f.id}</b></a><div class="eh-bar"><div style="width:${pct(r, n)}%"></div></div></td>
        <td class="c">${done ? `${r}/${n}` : "—"}</td><td class="c">${st}</td></tr>`;
    });
    const M = C.modules.length, F = C.finals.length, q = C.modules[0] ? C.modules[0].items.length : 20, fq = C.finals[0] ? C.finals[0].items.length : 100;
    return `<h1>${title}</h1>${lead ? `<p class="lead">${lead}</p>` : ""}
      <div class="eh-hero">${ring(pct(right, all))}<div>
        <div class="eh-grid">
          <div class="eh-stat"><div class="n">${right}</div><div class="l">answered correctly of ${all}</div></div>
          <div class="eh-stat"><div class="n">${nr}/${M}</div><div class="l">guides read</div></div>
          <div class="eh-stat"><div class="n">${nm}/${M}</div><div class="l">modules mastered</div></div>
          <div class="eh-stat"><div class="n">${nf}/${F}</div><div class="l">final sets passed</div></div></div>
        <p class="mini">The ring fills only with correct answers: each module and final item counts once while its latest answer is right.</p></div></div>
      <h2>Module tracker</h2>
      <table class="eh-tracker"><thead><tr><th>Module</th><th class="c">Guide</th><th class="c">Answered</th><th class="c">Score /${q}</th><th class="c">Status</th></tr></thead><tbody>${rows}</tbody></table>
      <p class="mini">A module is mastered at ${Math.ceil(MASTER * q)}/${q} (80%). Below that, reread the guide sections behind your misses and try those items again.</p>
      <h2>Final assessment tracker</h2>
      <table class="eh-tracker"><thead><tr><th>Set</th><th class="c">Score</th><th class="c">Status</th></tr></thead><tbody>${frows}</tbody></table>
      <p class="mini">Each set mixes every module. A set is passed at 80% once all ${fq} items are answered.</p>
      <div class="box"><div class="box-title">How to use this reviewer</div><div class="box-body"><ol>
        <li><b>Read the study guide</b> for a module, reworking each worked example on paper, then tick that you've read it.</li>
        <li><b>Take the ${q}-item quiz.</b> Each answer grades itself and shows the solution. Aim for ${Math.ceil(MASTER * q)}/${q}.</li>
        <li><b>Fix your misses</b> in <a href="#misses">Review my misses</a> before moving on.</li>
        <li>When every module is mastered, sit <b>Final Set A</b> under time, then B and C on later days.</li></ol></div></div>`;
  }

  let last = { title: "", lead: "", keep: [] };
  function redraw() { busy = true; view.innerHTML = html(last.title, last.lead); last.keep.forEach(n => view.appendChild(n)); busy = false; }
  function draw() {
    if (!C || !C.legacy || busy || !isHome()) return;
    if (view.querySelector(".hero, .eh-hero")) return;            // AEM's own layout, or ours already drawn
    const h1 = view.querySelector("h1"); if (!h1) return;          // reviewer hasn't drawn its home yet
    const lead = view.querySelector("h1 + p") || view.querySelector("p.lead");
    const backup = [...view.querySelectorAll("h2")].find(h => /save|backup|copy/i.test(h.textContent));
    const keep = [];
    if (backup) { let n = backup; while (n) { keep.push(n); n = n.nextElementSibling; } }   // keep the reviewer's save/backup tools
    last = { title: h1.innerHTML, lead: lead ? lead.innerHTML : "", keep };
    redraw();
  }

  // ───────── Formula sheet in the common format (for reviewers whose sheet differs or is missing) ─────────
  const SHEET = { aem: "#formulas", comm1: "#formulas", comm2: "#formulas", elec2: "#formulas", edct: "#sheet", de1: "#sheet" }[slug];
  let F = null;
  if (SHEET) {
    {
      const f = document.createElement("script"); f.src = `../../content/${slug}/formulas.js?v=3.5.18`;
      f.onload = () => { F = (window.FORMULAS || {})[slug] || null; sheet(); }; f.onerror = () => sheet();
      document.head.appendChild(f);
    }
    if (!window.katex) {                                            // some reviewers pre-render math and don't ship KaTeX
      const k = document.createElement("script"); k.src = "../../vendor/katex/katex.min.js"; k.onload = () => sheet(); document.head.appendChild(k);
      const l = document.createElement("link"); l.rel = "stylesheet"; l.href = "../../vendor/katex/katex.min.css"; document.head.appendChild(l);
    }
  }
  const tex = t => { try { return window.katex.renderToString(t, { displayMode: true, throwOnError: false }); } catch (e) { return esc(t); } };
  // Comm 1's lessons carry their own "Formulas to know" boxes: its sheet is built from them, so the sheet
  // holds exactly what each lesson teaches.
  const FROM_LESSON = false;   // every reviewer now has a named formula sheet in content/<slug>/formulas.js
  function lessonFormulas(n) {
    let mods = null; try { mods = DATA.modules; } catch (e) { return ""; }           // eslint-disable-line no-undef
    const mod = (mods || []).find(x => +x.m === +n); if (!mod || !mod.lesson) return "";
    const doc = new DOMParser().parseFromString(`<div>${mod.lesson}</div>`, "text/html");
    const items = [];
    doc.querySelectorAll(".box").forEach(b => {
      const t = b.querySelector(".box-title"); if (!t || !/formulas to know/i.test(t.textContent)) return;
      b.querySelectorAll(".box-body > p, .box-body > ul > li, .box-body > .katex-display").forEach(e => {
        if (!e.querySelector(".katex")) return;                                      // prose-only line
        e.innerHTML.split(/<br\s*\/?>/i).map(x => x.trim()).filter(x => /class="katex/.test(x)).forEach(html => {   // one item per line
          const at = html.search(/<span class="katex/);
          let name = "", eq = html;
          const before = html.slice(0, at).replace(/<[^>]+>/g, "").trim();
          if (before && before.length < 70 && /:\s*$/.test(before)) { name = before.replace(/:\s*$/, ""); eq = html.slice(at); }
          items.push(`<div class="fi">${name ? `<div class="fn">${name[0].toUpperCase() + name.slice(1)}</div>` : ""}<div class="eq">${eq}</div></div>`);
        });
      });
    });
    return items.length ? `<div class="fgrid">${items.join("")}</div>` : "";
  }
  function sheetHtml() {
    const parts = C.modules.map(m => {
      let body = FROM_LESSON ? lessonFormulas(m.n) : "";
      if (body) {}
      else if (F && F[m.n]) body = `<div class="fgrid">` + F[m.n].map(([n, t]) => `<div class="fi"><div class="fn">${n}</div><div class="eq">${tex(t)}</div></div>`).join("") + `</div>`;
      else if (m.formulas) body = m.formulas.replace(/\\\[|\\\]/g, "");   // pre-rendered; drop leftover \[ \] markers
      else body = `<p class="mini">No formulas listed for this module.</p>`;
      return `<h2>Module ${m.n} <span class="secno">${m.title}</span></h2>${body}<p class="mini"><a href="#m${m.n}">Open Module ${m.n} →</a></p>`;
    }).join("");
    return `<div class="eh-sheet"><h1>Formula sheet</h1><p class="lead">Every module's formulas on one page. Recite them from memory before each quiz.</p>${parts}</div>`;
  }
  function sheet() {
    if (!SHEET || !C) return;
    navLink();
    if (location.hash !== SHEET || view.querySelector(".eh-sheet")) return;
    if (F && !window.katex) return;                                  // wait for KaTeX
    busy = true; view.innerHTML = sheetHtml(); busy = false; window.scrollTo(0, 0);
  }
  function navLink() {
    const nav = document.querySelector("nav"); if (!nav) return;
    let a = [...nav.querySelectorAll("a")].find(x => x.getAttribute("href") === SHEET);
    if (!a) {
      const miss = [...nav.querySelectorAll("a")].find(x => x.getAttribute("href") === "#misses");
      a = document.createElement("a"); a.href = SHEET; a.innerHTML = "<span>Formula sheet</span>";
      miss ? miss.parentNode.insertBefore(a, miss) : nav.appendChild(a);
    }
    a.classList.toggle("on", location.hash === SHEET);
  }
  // Every reviewer: the Formula sheet link sits right before "Review my misses".
  function sheetBeforeMisses() {
    const nav = document.querySelector("nav"); if (!nav) return;
    const links = [...nav.querySelectorAll("a")];
    const miss = links.find(x => x.getAttribute("href") === "#misses");
    const fs = links.find(x => /^formula sheet/i.test(x.textContent.trim()));
    if (!miss || !fs || miss.previousElementSibling === fs) return;     // already in place (also stops observer loops)
    miss.parentNode.insertBefore(fs, miss);
  }
  { const nav = document.querySelector("nav");
    if (nav) { sheetBeforeMisses(); new MutationObserver(sheetBeforeMisses).observe(nav, { childList: true, subtree: true }); } }
  if (SHEET) {
    const nav = document.querySelector("nav");
    if (nav) new MutationObserver(() => navLink()).observe(nav, { childList: true, subtree: false });
    window.addEventListener("hashchange", () => setTimeout(sheet, 0));
  }

  new MutationObserver(() => { if (!busy) { draw(); sheet(); } }).observe(view, { childList: true });
  window.addEventListener("hashchange", () => setTimeout(draw, 0));
  window.addEventListener("storage", e => { if (C && e.key === C.legacy.key && isHome() && view.querySelector(".eh-hero")) redraw(); });

  const css = document.createElement("style");
  css.textContent = `
.eh-hero{display:grid;grid-template-columns:auto minmax(0,1fr);gap:22px;align-items:center;margin:16px 0 8px}
.eh-ring{width:150px;height:150px}.eh-ring circle{fill:none;stroke-width:13}.eh-ring .bg{stroke:#e7e4da}.eh-ring .fg{stroke:var(--green);stroke-linecap:round}
.eh-ring text{font-family:inherit;fill:var(--blue);font-weight:bold}.eh-ring text.sub{fill:var(--muted);font-weight:normal}
.eh-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin:10px 0}
.eh-stat{border:1px solid var(--rule);border-radius:6px;padding:10px 8px;text-align:center;background:var(--paper)}
.eh-stat .n{font-size:22px;font-weight:bold;color:var(--blue)}.eh-stat .l{font-size:13px;color:var(--muted)}
.eh-tracker{width:100%;border-collapse:collapse}.eh-tracker td,.eh-tracker th{vertical-align:middle;padding:5px 9px}.eh-tracker .c{text-align:center}
.eh-tracker thead tr{border-top:1.5px solid var(--ink);border-bottom:1px solid var(--ink)}.eh-tracker tbody tr:last-child{border-bottom:1.5px solid var(--ink)}
.eh-bar{height:6px;background:#e7e4da;border-radius:3px;overflow:hidden;margin:4px 0;max-width:260px}.eh-bar>div{height:100%;background:var(--green)}
.eh-tag{font-size:12px;border-radius:9px;padding:1px 8px;white-space:nowrap;font-family:system-ui,sans-serif}
.eh-tag.ok{background:#cfe8d8;color:#144d2a}.eh-tag.go{background:#fde7c6;color:#7a4b00}.eh-tag.no{background:#ecebe6;color:#555}
.eh-sheet .fgrid{display:block!important;margin:4px 0 6px}.eh-sheet .fi{padding:6px 0;border-bottom:1px solid var(--rule)}.eh-sheet .fi:last-child{border-bottom:0}
.eh-sheet .fn{font-size:15px}.eh-sheet .eq{text-align:center;overflow-x:auto}.eh-sheet .eq .katex-display{margin:.4em 0}
@media (max-width:640px){.eh-hero{grid-template-columns:1fr;justify-items:center}.eh-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}`;
  document.head.appendChild(css);
})();
