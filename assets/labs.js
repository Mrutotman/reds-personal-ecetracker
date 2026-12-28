/* Labs for the hands-on courses: a "Labs" page, one page for each lab, and a link in each module.
   Data: window.LABS (content/<slug>/labs.js, made by tools/courses/make_reviewer.js).
   Progress lives in the reviewer's own saved state as S.labs, so export, reset and sync include it. */
/* global S, save */
(function () {
  "use strict";
  const D = window.LABS, view = document.getElementById("view"); if (!D || !view || !D.length) return;
  const $ = (s, e = view) => e.querySelector(s), $$ = (s, e = view) => [...e.querySelectorAll(s)];
  const esc = t => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
  const by = n => D.find(l => l.n === +n);
  const peek = n => (S.labs && S.labs[n]) || {};
  const st = n => { const a = S.labs || (S.labs = {}); return a[n] || (a[n] = {}); };
  const keep = () => { try { save(); } catch (e) {} marks(); };
  const right = l => { const a = peek(l.n).a || {}; return l.checks.filter((c, i) => a[i] && a[i].ok).length + (l.code && peek(l.n).cok ? 1 : 0); };
  const total = l => l.checks.length + (l.code ? 1 : 0);
  const done = l => right(l) === total(l) && (!l.project || l.steps.every((s, i) => (peek(l.n).s || {})[i]));
  const started = l => right(l) > 0 || Object.values(peek(l.n).s || {}).some(Boolean);
  const name = l => (l.project ? "Project" : "Lab " + l.n);
  const tag = l => (done(l) ? '<span class="lb-tag ok">Done</span>' : started(l) ? '<span class="lb-tag go">In progress</span>' : '<span class="lb-tag no">Not started</span>');

  function list() {
    const k = D.filter(done).length;
    return `<div class="lb-page"><h1>Labs</h1><p class="lead">Do each lab in the real tool, then enter your results here. The page checks the values and gives a hint when one is wrong.</p>
      <div class="scorebar big"><div style="width:${(100 * k) / D.length}%"></div></div><p class="mini">${k} of ${D.length} finished. Lab progress is separate from the quiz scores.</p>
      <div class="lb-list">${D.map(l => `<a class="lb-item" href="#lab${l.n}"><span class="lb-no">${l.project ? "★" : l.n}</span><span class="lb-t"><b>${l.title}</b><span class="mini">${l.project ? "Final project" : "Module " + l.m} · ${esc(l.tool)} · ${esc(l.time)}</span></span>${tag(l)}</a>`).join("")}</div>
      ${D.setup ? `<h2>Set up the tools</h2>${D.setup}` : ""}</div>`;
  }
  const GH = "https://github.com/Mrutotman/reds-personal-ecetracker/raw/main/";
  const figs = (l, pos) => (l.figs || []).filter(f => f.pos === pos).map(f => `<div class="fig lb-fig"><img src="${esc(f.src)}" alt="${esc(f.cap)}" loading="lazy"><div class="figcap">${esc(f.cap)}</div></div>`).join("");
  function checkHtml(l, c, i) {
    const a = (peek(l.n).a || {})[i] || {}, cls = a.ok ? "right" : a.t ? "wrong" : "";
    let h = `<div class="lb-c ${cls}" data-i="${i}"><div class="lb-q"><b>${i + 1}.</b> ${c.q}</div>`;
    if (c.ch) h += `<div class="opts">${c.ch.map((x, k) => `<button type="button" class="opt ${a.ok && k === c.cor ? "cor" : a.v === k && !a.ok ? "bad" : ""}" data-lb="mc" data-k="${k}" ${a.ok ? "disabled" : ""}><b>(${"ABCD"[k]})</b>${x}</button>`).join("")}</div>`;
    else h += `<div class="lb-in"><input type="text" inputmode="text" autocomplete="off" spellcheck="false" aria-label="Your result${c.u ? " in " + esc(c.u) : ""}" value="${a.v == null ? "" : esc(a.v)}" ${a.ok ? "disabled" : ""}>${c.u ? `<span class="lb-u">${c.u}</span>` : ""}<button type="button" class="btn small" data-lb="num" ${a.ok ? "disabled" : ""}>Check</button></div>`;
    if (a.ok) h += `<div class="lb-fb ok"><b>✓ Correct.</b> ${c.why}</div>`;
    else if (a.t) h += `<div class="lb-fb no"><b>✗ ${a.bad ? "Enter a number, such as 1.25 or 3.2e-5." : c.ch ? "Not this one." : "Not in the expected range."}</b> ${a.bad ? "" : c.hint || ""} ${a.t >= 2 && !a.bad ? `<button type="button" class="btn small" data-lb="show">Show the expected answer</button>` : ""}</div>`;
    if (a.show && !a.ok) h += `<div class="lb-fb">Expected: <b>${c.ch ? c.ch[c.cor] : c.exp}</b>. ${c.why}</div>`;
    return h + "</div>";
  }
  function page(l) {
    const p = peek(l.n), i = D.indexOf(l), prev = D[i - 1], next = D[i + 1];
    return `<div class="lb-page" data-n="${l.n}"><div class="secno">${l.project ? "Final project" : `Lab ${l.n} of ${D.filter(x => !x.project).length} · <a href="#m${l.m}">Module ${l.m}</a>`}</div><h1>${l.title}</h1>
      <p class="lb-meta"><span>${esc(l.tool)}</span><span>${esc(l.time)}</span><span>${esc(l.tested)}</span></p>
      <div class="box box-tip"><div class="box-title">Goal</div><div class="box-body">${l.goal}</div></div>${figs(l, "a")}
      ${l.hand ? `<h2>Compute first</h2>${l.hand}` : ""}
      ${l.files.length || l.links.length ? `<h2>Files and tools</h2>` : ""}
      ${l.links.length ? `<p class="lb-act" style="flex-wrap:wrap">${l.links.map(x => /\.zip$/.test(x[1]) ? `<a class="btn small" href="${esc(x[1])}" download="${esc(x[1].split("/").pop())}" data-lb="zip">${esc(x[0])} ↓</a>` : `<a class="btn small" href="${esc(x[1])}" target="_blank" rel="noopener">${esc(x[0])} ↗</a>`).join(" ")}</p>` : ""}
      ${l.links.filter(x => /\.zip$/.test(x[1])).map(x => `<p class="mini lb-zip" aria-live="polite">No download? <a href="${GH + esc(x[1].replace(/^[./]+/, ""))}" target="_blank" rel="noopener">Get the same file from GitHub</a>. In Messenger or Facebook, open this page in Chrome or Safari first.</p>`).join("")}
      ${l.files.map((f, k) => `<details class="lb-file" ${k ? "" : "open"}><summary><code>${esc(f.name)}</code></summary><div class="lb-act"><button type="button" class="btn small" data-lb="copy" data-f="${k}">Copy</button><button type="button" class="btn small" data-lb="dl" data-f="${k}">Download</button><span class="note" aria-live="polite"></span></div><pre tabindex="0"><code>${esc(f.text)}</code></pre></details>`).join("")}
      <h2>${l.project ? "Checklist" : "Steps"}</h2><ol class="lb-steps">${l.steps.map((s, k) => `<li><label><input type="checkbox" data-lb="step" data-k="${k}" ${(p.s || {})[k] ? "checked" : ""}><span>${s}</span></label>${figs(l, "s" + (k + 1))}</li>`).join("")}</ol>${figs(l, "b")}
      ${l.code ? `<h2>Write the code</h2>${l.code.intro}<div class="lb-code"><textarea spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="Your code" rows="${Math.min(26, l.code.start.split("\n").length + 3)}">${esc(p.code == null ? l.code.start : p.code)}</textarea>
        <div class="lb-act"><button type="button" class="btn solid small" data-lb="run">Run the tests</button><button type="button" class="btn small" data-lb="restart">Start over</button></div><div class="lb-out" aria-live="polite">${p.cok ? '<div class="lb-fb ok"><b>✓ All tests passed.</b></div>' : ""}</div></div>` : ""}
      <h2>Check your results</h2><p class="mini">Type numbers in the unit shown. 2.5e-3 is fine.</p><div class="lb-checks">${l.checks.map((c, k) => checkHtml(l, c, k)).join("")}</div>
      ${l.fixes.length ? `<h2>If it does not work</h2><table class="lb-fix"><thead><tr><th>What you see</th><th>Try this</th></tr></thead><tbody>${l.fixes.map(f => `<tr><td>${f[0]}</td><td>${f[1]}</td></tr>`).join("")}</tbody></table>` : ""}
      ${l.more ? `<h2>Go further</h2>${l.more}` : ""}
      ${l.sol ? `<details class="lb-file lb-sol"><summary>Show one solution</summary><p class="mini">Try it first. Your own solution may differ and still be right.</p><pre tabindex="0"><code>${esc(l.sol)}</code></pre></details>` : ""}
      <div class="lb-status">${status(l)}</div>
      <div class="navfoot">${prev ? `<a href="#lab${prev.n}">← ${name(prev)}</a>` : `<a href="#labs">← All labs</a>`}${next ? `<a href="#lab${next.n}">${name(next)} →</a>` : `<a href="#labs">All labs →</a>`}</div></div>`;
  }
  const status = l => (done(l) ? `<div class="lb-fb ok"><b>✓ ${name(l)} is finished.</b></div>` : `<p class="mini">${right(l)} of ${total(l)} results are correct${l.project ? ". Tick each item of the checklist to finish the project" : ""}.</p>`);

  // ───── the code runner: your code and the tests run in a worker, stopped after 4 s ─────
  function run(l, out) {
    const code = $(".lb-code textarea").value; st(l.n).code = code; keep(); out.innerHTML = '<p class="mini">Running…</p>';
    const src = `"use strict";const __r=[];let __p=null;const test=(n,ok,m)=>__r.push([n,!!ok,m||""]);const plot=p=>{__p=p};const near=(a,b,t)=>typeof a==="number"&&isFinite(a)&&Math.abs(a-b)<=(t==null?1e-6:t)*Math.max(1,Math.abs(b));const show=x=>typeof x==="number"?String(+x.toPrecision(5)):JSON.stringify(x);\ntry{\n${code}\n;(function(){${l.code.test}\n})();}catch(e){__r.push(["The code runs",false,String(e&&e.message||e)])}\npostMessage({r:__r,p:__p});`;
    let w; const end = html => { clearTimeout(tm); if (w) w.terminate(); out.innerHTML = html; const s = $(".lb-status"); if (s) s.innerHTML = status(l); };
    const tm = setTimeout(() => end('<div class="lb-fb no"><b>✗ Stopped after 4 seconds.</b> Look for a loop that never ends.</div>'), 4000);
    try { const u = URL.createObjectURL(new Blob([src], { type: "text/javascript" })); w = new Worker(u); setTimeout(() => URL.revokeObjectURL(u), 1000); } catch (e) { return end('<div class="lb-fb no">This browser cannot run the tests.</div>'); }
    w.onerror = e => { e.preventDefault(); end(`<div class="lb-fb no"><b>✗ The code has an error:</b> ${esc(e.message || "syntax error")}</div>`); };
    w.onmessage = e => { const { r, p } = e.data, ok = r.length > 0 && r.every(x => x[1]); if (ok) st(l.n).cok = 1; keep();
      end(`${r.map(x => `<div class="lb-test ${x[1] ? "ok" : "no"}">${x[1] ? "✓" : "✗"} ${esc(x[0])}${x[2] && !x[1] ? `<span class="mini"> ${esc(x[2])}</span>` : ""}</div>`).join("")}${p ? chart(p) : ""}${ok ? '<div class="lb-fb ok"><b>✓ All tests passed.</b></div>' : ""}`); };
  }
  function chart(p) {   // p = { x:[…], y:[[name, […]], …], xl, yl, equal }
    try {
      const W = 560, H = 300, L = 48, B = 36, K = ["#1f4e8c", "#c8640a", "#2f7d32", "#b3261e"], X = p.xy ? p.y.flatMap(s => s[2]) : p.x, Y = p.y.flatMap(s => s[1]).filter(isFinite);
      let x0 = Math.min(...X), x1 = Math.max(...X), y0 = Math.min(...Y), y1 = Math.max(...Y); if (x0 === x1) x1++; if (y0 === y1) { y0--; y1++; }
      const f = (x, y) => `${(L + ((x - x0) / (x1 - x0)) * (W - L - 12)).toFixed(1)},${(H - B - ((y - y0) / (y1 - y0)) * (H - B - 14)).toFixed(1)}`, n = v => String(+v.toPrecision(3));
      return `<svg class="lb-chart" viewBox="0 0 ${W} ${H}" role="img" aria-label="Chart of the result"><path d="M${L} 14V${H - B}H${W - 12}" fill="none" stroke="currentColor"/>${p.y.map((s, i) => `<polyline fill="none" stroke="${K[i % 4]}" stroke-width="2" points="${s[1].map((y, k) => f(p.xy ? s[2][k] : p.x[k], y)).join(" ")}"/><text x="${L + 10 + i * 130}" y="12" font-size="12" fill="${K[i % 4]}">${esc(s[0])}</text>`).join("")}
        <g font-size="11" fill="currentColor"><text x="${L - 4}" y="${H - B}" text-anchor="end">${n(y0)}</text><text x="${L - 4}" y="24" text-anchor="end">${n(y1)}</text><text x="${L}" y="${H - B + 14}">${n(x0)}</text><text x="${W - 12}" y="${H - B + 14}" text-anchor="end">${n(x1)}</text><text x="${W / 2}" y="${H - 6}" text-anchor="middle">${esc(p.xl || "")}</text></g></svg>`;
    } catch (e) { return ""; }
  }

  // ───── number input: 1.25, 1,250, 3.2e-5, 12k, 40u, −3 ─────
  const SI = { T: 1e12, G: 1e9, M: 1e6, k: 1e3, m: 1e-3, u: 1e-6, "µ": 1e-6, n: 1e-9, p: 1e-12, f: 1e-15 };
  function num(t) { const s = String(t).trim().replace(/[−–]/g, "-").replace(/,(?=\d{3}\b)/g, "").replace(/\s+/g, ""); const m = /^([-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?)([TGMkmuµnpf]?)$/i.exec(s); if (!m) return NaN; return +m[1] * (m[2] ? SI[m[2]] || NaN : 1); }

  // ───── the zip: fetched here and saved from memory, so no new tab is needed. If this fails, the plain link still works. ─────
  view.addEventListener("click", async e => {
    const a = e.target.closest('[data-lb="zip"]'); if (!a || a.dataset.plain) return; e.preventDefault(); if (a.dataset.busy) return; a.dataset.busy = 1;
    const note = $(".lb-zip"), name = a.getAttribute("download"), help = note.dataset.help || (note.dataset.help = note.innerHTML), say = t => { note.innerHTML = t + " " + help; }; say("Loading…");
    try {
      const r = await fetch(a.href, { cache: "no-store" }), b = await r.arrayBuffer(), h = new Uint8Array(b, 0, 2); if (!r.ok || h[0] !== 80 || h[1] !== 75) throw 0;
      const u = URL.createObjectURL(new Blob([b], { type: "application/zip" })), t = document.createElement("a"); t.href = u; t.download = name; document.body.append(t); t.click(); t.remove(); setTimeout(() => URL.revokeObjectURL(u), 60000);
      say(`<b>${esc(name)}</b> (${Math.max(1, Math.round(b.byteLength / 1024))} KB) was sent to your Downloads folder. Unzip it before you start.`);
    } catch (_) { a.dataset.plain = 1; say("The file did not load. Click the button once more, or use the second link."); }
    delete a.dataset.busy;
  });
  view.addEventListener("click", e => {
    const b = e.target.closest("[data-lb]"); if (!b) return; const pg = b.closest(".lb-page"), l = by(pg && pg.dataset.n); if (!l) return; const act = b.dataset.lb;
    if (act === "zip") return;
    if (act === "copy" || act === "dl") {
      const f = l.files[+b.dataset.f], note = b.parentNode.querySelector(".note");
      if (act === "copy") (navigator.clipboard ? navigator.clipboard.writeText(f.text) : Promise.reject()).then(() => (note.textContent = "Copied."), () => (note.textContent = "Select the text and copy it."));
      else { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([f.text], { type: "text/plain" })); a.download = f.name; document.body.append(a); a.click(); a.remove(); note.textContent = "Saved to your downloads."; }
      return;
    }
    if (act === "run") return run(l, $(".lb-out"));
    if (act === "restart") { const s = st(l.n); delete s.code; delete s.cok; $(".lb-code textarea").value = l.code.start; $(".lb-out").innerHTML = ""; keep(); return; }
    if (act === "step") return;
    const box = b.closest(".lb-c"); if (!box) return; const i = +box.dataset.i, c = l.checks[i], A = st(l.n).a || (st(l.n).a = {}), a = A[i] || (A[i] = { t: 0 });
    if (act === "show") a.show = 1;
    else if (act === "mc") { a.v = +b.dataset.k; a.t++; a.ok = a.v === c.cor ? 1 : 0; }
    else { a.v = box.querySelector("input").value; const v = num(a.v); a.bad = isNaN(v) ? 1 : 0; a.t++; a.ok = !a.bad && v >= c.lo && v <= c.hi ? 1 : 0; }
    keep(); box.outerHTML = checkHtml(l, c, i); $(".lb-status").innerHTML = status(l);
  });
  view.addEventListener("change", e => { const b = e.target.closest('[data-lb="step"]'); if (!b) return; const l = by(b.closest(".lb-page").dataset.n), s = st(l.n); (s.s || (s.s = {}))[b.dataset.k] = b.checked ? 1 : 0; keep(); $(".lb-status").innerHTML = status(l); });
  view.addEventListener("input", e => { if (e.target.matches(".lb-code textarea")) { const l = by(e.target.closest(".lb-page").dataset.n); st(l.n).code = e.target.value; clearTimeout(run.t); run.t = setTimeout(keep, 800); } });
  view.addEventListener("keydown", e => {
    if (e.key === "Enter" && e.target.matches(".lb-in input")) { e.preventDefault(); e.target.parentNode.querySelector("button").click(); }
    if (e.key === "Tab" && !e.shiftKey && e.target.matches(".lb-code textarea")) { e.preventDefault(); const t = e.target, a = t.selectionStart; t.setRangeText("  ", a, t.selectionEnd, "end"); }
  });

  // ───── routes, menu link, link in each module ─────
  const cur = () => { const m = /^#lab(s|\d+)$/.exec(location.hash); return m && (m[1] === "s" || by(m[1])) ? m[1] : null; };
  function draw() { const c = cur(); if (c) { if (view.firstElementChild && view.firstElementChild.classList.contains("lb-page") && (view.firstElementChild.dataset.n || "s") === c) return; view.innerHTML = c === "s" ? list() : page(by(c)); scrollTo(0, 0); marks(); } else inModule(); }
  function inModule() {
    const m = /^#m(\d+)$/.exec(location.hash); if (!m || $(".lb-link")) return; const L = D.filter(l => l.m === +m[1] && !l.project); if (!L.length) return;
    const q = $$("h2").find(h => /^Quiz/.test(h.textContent.trim())); if (!q) return;
    const d = document.createElement("div"); d.className = "lb-link"; d.innerHTML = `<h2>Lab</h2>` + L.map(l => `<a class="lb-item" href="#lab${l.n}"><span class="lb-no">${l.n}</span><span class="lb-t"><b>${l.title}</b><span class="mini">${esc(l.tool)} · ${esc(l.time)}</span></span>${tag(l)}</a>`).join(""); q.before(d);
  }
  const nav = document.getElementById("nav");
  function marks() {
    if (!nav) return; let a = nav.querySelector('a[href="#labs"]'); const txt = `${D.filter(done).length}/${D.length}`, on = !!cur();
    if (!a) { a = document.createElement("a"); a.href = "#labs"; a.innerHTML = '<span><b>Labs</b></span><span class="pill"></span>'; const f = nav.querySelector('a[href^="#final"]'); f ? f.before(a) : nav.append(a); }
    const p = a.querySelector(".pill"); if (p.textContent !== txt) p.textContent = txt; if (a.classList.contains("on") !== on) a.classList.toggle("on", on);
    const h = nav.querySelector('a[href="#home"]'); if (on && h && h.classList.contains("on")) h.classList.remove("on");
  }
  if (nav) new MutationObserver(marks).observe(nav, { childList: true });
  new MutationObserver(draw).observe(view, { childList: true });
  addEventListener("hashchange", () => { draw(); marks(); });

  const css = document.createElement("style");
  css.textContent = `
.lb-list{display:grid;gap:8px;margin:14px 0}.lb-item{display:flex;align-items:center;gap:12px;border:1px solid var(--rule);border-radius:8px;padding:10px 12px;text-decoration:none;color:inherit;background:var(--paper)}
.lb-item:hover{border-color:var(--blue)}.lb-no{flex:none;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:var(--blue);color:#fff;font-weight:bold;font-size:14px}
.lb-t{flex:1;min-width:0;display:flex;flex-direction:column}.lb-tag{flex:none;font-size:12px;border-radius:9px;padding:1px 8px;white-space:nowrap}
.lb-tag.ok{background:#cfe8d8;color:#144d2a}.lb-tag.go{background:#fde7c6;color:#7a4b00}.lb-tag.no{background:#ecebe6;color:#555}
.lb-meta{display:flex;flex-wrap:wrap;gap:6px}.lb-meta span{border:1px solid var(--rule);border-radius:9px;padding:1px 9px;font-size:13px;color:var(--muted)}
.lb-file{border:1px solid var(--rule);border-radius:8px;padding:8px 12px;margin:10px 0}.lb-file summary{cursor:pointer}.lb-file pre,.lb-code textarea{background:#1f2430;color:#e8eaf0;border-radius:6px;padding:10px 12px;font:13px/1.5 ui-monospace,Menlo,Consolas,monospace;overflow:auto;max-height:460px;tab-size:2}
.lb-file pre code{background:none;color:inherit;padding:0;font:inherit;white-space:pre}.lb-code textarea{width:100%;box-sizing:border-box;border:1px solid var(--rule);resize:vertical;white-space:pre;max-height:none}
.lb-page p code,.lb-page li code,.lb-page td code,.lb-q code,.lb-fb code{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.88em;background:rgba(127,127,127,.16);border-radius:4px;padding:0 4px;overflow-wrap:anywhere}
.lb-act{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:8px 0}.lb-fig img{max-width:min(100%,620px)}.lb-steps{padding-left:26px}.lb-steps li{margin:7px 0}.lb-steps label{display:flex;gap:9px;align-items:flex-start;cursor:pointer}.lb-steps p{margin:0 0 6px}.lb-steps table{margin:4px 0 8px}.lb-steps .lb-fig{margin:8px 0 16px 26px;padding:8px;text-align:left}.lb-steps .lb-fig img{max-width:min(100%,560px);max-height:460px;width:auto;height:auto;margin:0;border-radius:6px}.lb-steps .lb-fig .figcap{text-align:left;margin:6px 0 0!important}@media(max-width:640px){.lb-steps .lb-fig{margin-left:0;padding:6px}.lb-steps .lb-fig img{max-height:none}}.lb-steps input{flex:none;width:17px;height:17px;margin-top:4px}
.lb-c{border:1px solid var(--rule);border-left:4px solid var(--rule);border-radius:6px;padding:10px 12px;margin:10px 0}.lb-c.right{border-left-color:var(--green)}.lb-c.wrong{border-left-color:var(--red)}
.lb-in{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:8px}.lb-in input{font:inherit;width:9em;max-width:100%;padding:6px 9px;border:1px solid var(--muted);border-radius:6px;background:var(--paper);color:inherit;font-size:16px}
.lb-fb{margin-top:8px}.lb-fb.ok b:first-child{color:var(--green)}.lb-fb.no>b:first-child{color:var(--red)}.lb-test.ok{color:var(--green)}.lb-test.no{color:var(--red)}.lb-test .mini{color:inherit}
.lb-chart{width:100%;max-width:600px;height:auto;margin:10px 0}.lb-fix{width:100%}.lb-page img{max-width:100%}`;
  document.head.append(css); marks(); draw();
})();
