/* ECE Personal Tracker — plain JS, no build step. */
(() => {
  "use strict";
  const LS = "ecet-v2", LS_LOCAL = "ecet-local", LS_OLD = "bsece-tracker-v1";
  const DEF_STATUS = ["Not started", "Learning", "Reviewed", "Mastered"];
  const REVIEW_DAYS = { 2: 14, 3: 30 };
  const SECTIONS = { summary: "Overall progress", thissem: "This semester", due: "Due for review", curriculum: "Curriculum" };

  // ───────── state ─────────
  const blankUI = () => ({ aliveMotion: true, aliveSound: false, aliveVol: 60, aliveExplain: "now", theme: "latex", font: "sans", look: 3, vars: {}, status: DEF_STATUS.slice(), cview: "cards",
    home: Object.keys(SECTIONS).map(k => [k, 1]),
    lessonFont: "sans", mathScale: 1.1, width: "normal", solOpen: false,
    examShuffle: { items: false, choices: false }, finalMinutes: 0, examCfg: {} });
  const blank = () => ({ v: 2, upd: 0, setup: null, m: {}, unlock: {}, done: {}, grade: {}, ui: blankUI(), hist: {}, customPresets: {},
    q: {}, fin: {}, exams: [], run: null, mig: {} });
  const load = (k, d) => { try { return JSON.parse(localStorage.getItem(k) || "null") || d; } catch (e) { return d; } };
  const norm = o => { const s = Object.assign(blank(), o || {}), oldUI = s.ui || {}; s.ui = Object.assign(blankUI(), oldUI);
    s.ui.examShuffle = Object.assign({ items: false, choices: false }, s.ui.examShuffle);
    s.ui.home = s.ui.home.filter(h => h[0] in SECTIONS);
    for (const k of Object.keys(SECTIONS)) if (!s.ui.home.some(h => h[0] === k)) s.ui.home.push([k, 1]);
    if (!(oldUI.look >= 2) && o && o.ui) { if (s.ui.theme === "auto") s.ui.theme = "latex"; s.ui.font = "latex"; s.ui.look = 2; }   // v3.2: LaTeX look becomes the default
    if (o && o.ui && !(s.ui.look >= 3)) { s.ui.font = "sans"; s.ui.look = 3; }                    // v3.5: sans-serif becomes the default font
    return s; };
  let S = norm(load(LS, null));
  if (!localStorage.getItem(LS)) {                          // migrate v1
    const o = load(LS_OLD, null);
    if (o) { for (const k of ["m", "unlock", "done", "grade"]) S[k] = o[k] || {}; }
  }
  let L = Object.assign({ density: "comfy", font: 15 }, load(LS_LOCAL, {}));
  const save = (quiet) => { S.upd = Date.now(); try { localStorage.setItem(LS, JSON.stringify(S)); } catch (e) {} if (!quiet) Sync.pushSoon(); };
  const saveLocal = () => localStorage.setItem(LS_LOCAL, JSON.stringify(L));

  // ───────── preset + indexes ─────────
  const presets = () => Object.assign({}, window.PRESETS, S.customPresets);
  let P, C, byCode;
  // Electives come in strict pairs (3xx → 4xx); the student picks up to P.maxElectivePairs of them.
  function chosenPairs(p) {
    p = p || P; if (!p.electivePairs) return [];
    const ids = p.electivePairs.map(x => x.id), own = S.setup && Array.isArray(S.setup.electives) ? S.setup.electives : (p.defaultElectives || []);
    return own.filter(x => ids.includes(x)).slice(0, p.maxElectivePairs || 2);
  }
  function index() {
    P = presets()[S.setup && S.setup.preset] || window.PRESETS["pup-2022"];
    const pick = chosenPairs();
    // ECE Electives 1 & 2 = the two 3xx courses (Y3 S2); Elective 3 (Y4 S1) continues your 1st pair, Elective 4 (Y4 S2) your 2nd.
    C = P.courses.filter(c => !c.elective || !c.pair || pick.includes(c.pair)).map(c => {
      if (!c.elective || !c.pair || !P.electivePairs) return c;
      const n = pick.indexOf(c.pair), second = c.code === (P.electivePairs.find(x => x.id === c.pair) || { codes: [] }).codes[1];
      return Object.assign({}, c, second ? { y: 4, s: n === 0 ? 1 : 2, slot: n + 3 } : { slot: n + 1 });
    }); byCode = Object.fromEntries(C.map(c => [c.code, c]));
    for (const d of P.drills || []) byCode["drill:" + d.content] = { code: "drill:" + d.content, title: d.subject + " drill", content: d.content, reviewer: d.reviewer, kind: "drill", modules: [], pre: [], y: 0, s: 1, units: 0 };
  }
  index();

  const mkey = (c, i) => c.code + "#" + i;
  const mod = (c, i) => S.m[mkey(c, i)] || { s: 0, c: 0, t: 0, n: "" };
  const score = (c, i) => mod(c, i).s / 3;
  const curYear = () => (S.setup ? S.setup.year : 2);
  const isLocked = c => c.y > curYear() && !S.unlock[c.code];
  const isThisSem = c => S.setup && c.y === S.setup.year && c.s === S.setup.sem;
  const coursePct = c => !c.modules.length ? (S.done[c.code] ? 1 : 0) : c.modules.reduce((a, _, i) => a + score(c, i), 0) / c.modules.length;
  // Overall progress: every module of every non-lab course you have unlocked, weighted equally.
  const progress = () => { let n = 0, sum = 0; const cnt = [0, 0, 0, 0];
    for (const c of C) { if (c.kind === "lab" || isLocked(c)) continue; c.modules.forEach((_, i) => { const st = mod(c, i).s; cnt[st]++; sum += st / 3; n++; }); }
    return { pct: n ? sum / n : 0, cnt, n }; };
  const daysAgo = t => t ? Math.floor((Date.now() - t) / 864e5) : null;
  const isDue = m => m.s >= 2 && m.t && daysAgo(m.t) >= REVIEW_DAYS[m.s];
  const stName = k => esc(S.ui.status[k] || DEF_STATUS[k]);

  // ───────── helpers ─────────
  const $ = s => document.querySelector(s);
  const esc = s => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
  const pct = x => Math.round(x * 100);
  const tone = p => p >= 75 ? "ok" : p >= 60 ? "warn" : "bad";        // score colour: green from 75%, amber from 60%
  const bar = (x, cls = "", marks = []) => `<div class="bar ${cls}"><i style="width:${Math.min(100, pct(x))}%"></i>${marks.map(m => `<span class="mk" style="left:${m}%"></span>`).join("")}</div>`;
  const link = c => "#/c/" + encodeURIComponent(c.code);
  const date = t => t ? new Date(t).toLocaleDateString() : "—";
  const termName = s => (P.terms && P.terms[s]) || ["", "1st term", "2nd term", "Summer"][s];
  const download = (name, obj) => { const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([JSON.stringify(obj, null, 1)], { type: "application/json" })); a.download = name; a.click(); };

  // ───────── appearance ─────────
  const mq = matchMedia("(prefers-color-scheme: dark)");
  function themeVars() {
    const base = S.ui.theme === "auto" ? (mq.matches ? THEMES.dark : THEMES.light) : (THEMES[S.ui.theme] || THEMES.light);
    return Object.assign({}, base, S.ui.vars);
  }
  function applyLook() {
    const v = themeVars(), st = document.documentElement.style;
    for (const [k] of THEME_VARS) st.setProperty("--" + k, v[k]);
    const F = window.fontOf(S.ui.font || "sans");
    st.fontSize = (L.font * (F.scale || 1)).toFixed(2) + "px";
    st.setProperty("--ufont", F.stack);
    st.setProperty("--ulh", F.lh || 1.5);
    document.body.classList.toggle("font-tall", !!F.lh);
    document.body.classList.toggle("compact", L.density === "compact");
    for (const f of ["latex", "serif", "sans"]) document.body.classList.toggle("font-" + f, F.id === f);
    document.body.classList.toggle("font-custom", !["latex", "serif", "sans"].includes(F.id));
    document.body.classList.toggle("wide", S.ui.width === "wide");
    st.setProperty("--math", S.ui.mathScale || 1.1);
    const meta = document.querySelector('meta[name="theme-color"]'); if (meta) meta.content = v.card;
    try { localStorage.setItem("ecet-lookcache", JSON.stringify({ v: Object.fromEntries(THEME_VARS.map(([k]) => [k, v[k]])), f: L.font * (F.scale || 1), ff: F.stack, lh: F.lh || 0 })); } catch (e) {}
  }
  mq.addEventListener("change", () => { applyLook(); });


  // ───────── reviewer scores (async fill-in) ─────────
  async function contentScore(slug) {
    const C = await Content.load(slug); if (!C) return null;
    if (Content.migrate(C, S)) save(true);
    return Content.score(C, S);
  }
  const fmtScore = b => b && b.done ? `${Math.round(100 * b.right / b.done)}% <span class="mute">(${b.right}/${b.done})</span>` : `<span class="mute">—</span>`;

  // ───────── views ─────────
  function viewSetup(first) {
    const ps = presets(), st = S.setup || { preset: "pup-2022", year: 2, sem: 2 };
    return `<h1>${first ? "Welcome" : "Setup"}</h1>
      <p class="mute">${first ? "A few quick choices. You can change these any time in Settings." : ""}</p>
      <div class="card form">
        <label>School / curriculum<select id="su-p">${Object.values(ps).map(p => `<option value="${esc(p.id)}" ${p.id === st.preset ? "selected" : ""}>${esc(p.name)} — ${esc(p.school)}</option>`).join("")}</select></label>
        <label>Current year level<select id="su-y">${[1, 2, 3, 4, 5].map(y => `<option ${y === st.year ? "selected" : ""}>${y}</option>`).join("")}</select></label>
        <label>Current term<select id="su-s">${[1, 2, 3].map(s => `<option value="${s}" ${s === st.sem ? "selected" : ""}>${["", "1st semester", "2nd semester", "Summer"][s]}</option>`).join("")}</select></label>
        ${electivePicker(ps[st.preset] || P)}
        <fieldset class="elx"><legend>Look &amp; feel <span class="small mute">· shows live, change any time in Settings</span></legend>
          <div class="two">
            <label>Theme<select id="su-theme"><option value="auto" ${S.ui.theme === "auto" ? "selected" : ""}>Auto (follow device)</option>
              ${Object.entries(THEMES).map(([k, t]) => `<option value="${k}" ${S.ui.theme === k ? "selected" : ""}>${esc(t.name)}</option>`).join("")}</select></label>
            <label>Font<select id="su-font">${[...new Set(window.FONT_LIST.map(f => f.group))].map(g => `<optgroup label="${g}">${window.FONT_LIST.filter(f => f.group === g).map(f => `<option value="${f.id}" ${window.fontOf(S.ui.font).id === f.id ? "selected" : ""}>${esc(f.name)}</option>`).join("")}</optgroup>`).join("")}</select>
              <span class="small mute fprev">The quick brown fox · V = IR · 0123456789</span></label>
          </div>
          <div class="lbl">Course list style</div>
          <div class="seg su-cv">${[["cards", "Cards"], ["list", "List"], ["table", "Table"]].map(([v, l]) => `<label><input type="radio" name="su-cv" value="${v}" ${(S.ui.cview || "cards") === v ? "checked" : ""}><span>${l}</span></label>`).join("")}</div>
          <label class="elx-row"><input type="checkbox" id="su-snd" ${S.ui.aliveSound ? "checked" : ""}><span><b>Sounds</b><span class="small mute">Correct, wrong, module complete, exam finished, 5-minute warning</span></span></label>
          <div><button type="button" data-act="su-sndtest">Test sound</button></div>
        </fieldset>
        <div><button class="pri" data-act="setup-save">Save</button></div>
      </div>`;
  }
  function electivePicker(p) {
    if (!p.electivePairs) return "";
    const max = p.maxElectivePairs || 2, on = chosenPairs(p), name = c => (p.courses.find(x => x.code === c) || {}).title || c;
    return `<fieldset class="elx" id="su-e" data-max="${max}" data-order="${esc(on.join(","))}"><legend>ECE electives <span class="small mute">· pick up to ${max} pairs</span></legend>
      <p class="small mute">Pairs are fixed. Electives 1 and 2 (3rd year, 2nd sem) are your two first courses; Elective 3 (4th year, 1st sem) continues your 1st pick and Elective 4 (4th year, 2nd sem) your 2nd.</p>
      ${p.electivePairs.map(x => `<label class="elx-row"><input type="checkbox" value="${esc(x.id)}" ${on.includes(x.id) ? "checked" : ""} ${!on.includes(x.id) && on.length >= max ? "disabled" : ""}>
        <span><b>${esc(x.name)} <span class="chip elx-slot" data-id="${esc(x.id)}"></span></b><span class="small mute">${x.codes.map(c => esc(c) + " " + esc(name(c))).join(" → ")}</span></span></label>`).join("")}
      <div class="row"><p class="small mute elx-n"></p><button type="button" class="elx-swap" data-act="elx-swap">Swap 1st and 2nd</button></div></fieldset>`;
  }

  function viewHome() {
    let h = "";
    for (const [id, on] of S.ui.home) if (on) h += sec[id]();
    return h || `<p class="mute">All home sections are hidden. Turn some on in <a href="#/settings">Settings</a>.</p>`;
  }
  const sec = {
    summary() {
      const p = progress(), rv = C.filter(c => c.reviewer && !isLocked(c)).length;
      const box = (lab, val, sub) => `<div class="card stat"><div class="n">${val}</div><div class="l">${lab}</div>${sub || ""}</div>`;
      return `<section><h2>Overall progress</h2><div class="grid g4">
        ${box("modules rated", pct(p.pct) + "%", bar(p.pct))}
        ${box(stName(3).toLowerCase(), p.cnt[3], `<div class="small mute">of ${p.n} modules</div>`)}
        ${box(stName(2).toLowerCase() + " or " + stName(1).toLowerCase(), p.cnt[2] + p.cnt[1], `<div class="small mute">in progress</div>`)}
        ${box("reviewers", rv, `<div class="small mute">courses with lessons + quizzes</div>`)}</div></section>`;
    },
    thissem() {
      const list = C.filter(isThisSem);
      if (!list.length) return "";
      return `<section><h2>This semester <span class="chip">Year ${S.setup.year} · ${esc(termName(S.setup.sem))}</span></h2>${courseBlock(list)}</section>`;
    },
    due() {
      const due = []; C.forEach(c => c.modules.forEach((m, i) => { if (isDue(mod(c, i))) due.push({ c, i, m }); }));
      if (!due.length) return "";
      return `<section><div class="banner"><b>Due for review (${due.length})</b> · ` +
        due.map(x => `<a href="${link(x.c)}">${esc(x.c.code)} M${x.i + 1}: ${esc(x.m[0])}</a>`).join(" · ") + `</div></section>`;
    },
    curriculum() {
      let h = `<section><div class="row"><h2>Curriculum <span class="chip">${esc(P.name)}</span></h2>
        <span class="seg">${["cards", "list", "table"].map(v => `<button data-act="cview" data-v="${v}" class="${S.ui.cview === v ? "on" : ""}">${v}</button>`).join("")}</span></div>
        <div class="legend">${[0, 1, 2, 3].map(k => `<span><span class="dot s${k}"></span>${stName(k)}</span>`).join("")}</div>`;
      const years = [...new Set(C.map(c => c.y))].sort();
      if (S.ui.cview === "table") return h + tableView(years) + `</section>`;
      for (const y of years) {
        h += `<div class="year"><h3 class="yh">Year ${y} ${y > curYear() ? `<span class="chip lock">locked</span>` : ""}</h3>`;
        for (const s of [1, 2, 3]) { const list = C.filter(c => c.y === y && c.s === s); if (!list.length) continue;
          h += `<div class="sem">${esc(termName(s))}</div>${courseBlock(list)}`; }
        h += `</div>`;
      }
      return h + `</section>`;
    }
  };

  function courseBlock(list) {
    if (S.ui.cview === "list") return `<div class="card list">${list.map(courseRow).join("")}</div>`;
    return `<div class="grid g3">${list.map(courseCard).join("")}</div>`;
  }
  function chips(c) {
    const lock = isLocked(c), out = [];
    if (lock) out.push(`<span class="chip lock">locked</span>`);
    if (isThisSem(c)) out.push(`<span class="chip rev">now</span>`);
    if (c.kind === "milestone") out.push(`<span class="chip">${S.done[c.code] ? "done" : "milestone"}</span>`);
    if (c.kind === "lab") out.push(`<span class="chip">lab</span>`);
    if (c.elective) out.push(`<span class="chip">${c.slot ? "ECE Elective " + c.slot : "elective"}</span>`);
    if (c.content) out.push(`<span class="chip rev" data-rev="${esc(c.code)}">reviewer</span>`);
    else if (c.kind === "board" && !lock) out.push(`<span class="chip need">no reviewer</span>`);
    return out.join("");
  }
  const dots = c => c.modules.map((_, i) => `<span class="dot s${mod(c, i).s}" title="M${i + 1}"></span>`).join("");
  function courseCard(c) {
    const p = coursePct(c);
    return `<a class="card course ${isLocked(c) ? "locked" : ""}" href="${link(c)}">
      <div class="row"><span class="code">${esc(c.code)} · ${c.units}u</span><span class="small">${pct(p)}%</span></div>
      <h3>${esc(c.title)}</h3>${bar(p)}<div class="dots">${dots(c)}</div><div class="chips">${chips(c)}</div></a>`;
  }
  function courseRow(c) {
    const p = coursePct(c);
    return `<a class="lrow ${isLocked(c) ? "locked" : ""}" href="${link(c)}"><span class="code">${esc(c.code)}</span>
      <span class="ttl">${esc(c.title)}</span><span class="lbar">${bar(p)}</span><span class="small">${pct(p)}%</span><span class="chips hide-sm">${chips(c)}</span></a>`;
  }
  function tableView(years) {
    let h = `<div class="card tview"><table><thead><tr><th>Year</th>${[1, 2, 3].map(s => `<th>${esc(termName(s))}</th>`).join("")}</tr></thead><tbody>`;
    for (const y of years) {
      h += `<tr><td><b>${y}</b></td>`;
      for (const s of [1, 2, 3]) h += `<td>` + C.filter(c => c.y === y && c.s === s).map(c => { const p = pct(coursePct(c));
        return `<a class="tcell ${isLocked(c) ? "locked" : ""}" href="${link(c)}" title="${esc(c.title)}"><span>${esc(c.code)}</span>${bar(p / 100)}<span class="small">${p}%</span></a>`; }).join("") + `</td>`;
      h += `</tr>`;
    }
    return h + `</tbody></table></div>`;
  }

  function viewCourse(code) {
    const c = byCode[code]; if (!c) return `<p>Unknown course.</p>`;
    const lock = isLocked(c);
    let h = `<p class="small"><a href="#/">← Home</a></p><h1>${esc(c.code)} · ${esc(c.title)}</h1>
      <p class="mute">${c.elective ? (c.slot ? "ECE Elective " + c.slot : "Elective") + " · " : ""}Year ${c.y}, ${esc(termName(c.s))} · ${c.units} units` +
      ((c.pre || []).length ? ` · Prereq: ${c.pre.map(p => byCode[p] ? `<a href="${link(byCode[p])}">${esc(p)}</a>` : esc(p)).join(", ")}` : "") + `</p><div class="toolbar">`;
    if (c.y > curYear()) h += `<button data-act="unlock">${lock ? "Unlock this course" : "Lock again"}</button>`;
    if (!c.content && c.kind === "board") h += `<span class="chip need">No reviewer yet — modules follow the CHED syllabus</span>`;
    h += `</div>`;
    if (c.content) h += `<div id="studyblock" class="mute small">Loading reviewer…</div>`;
    if (lock) h += `<div class="banner">Locked: later-year course. You can still plan, but it's not current work.</div>`;
    if (!c.modules.length) return h + `<div class="card"><label><input type="checkbox" data-act="done" ${S.done[c.code] ? "checked" : ""}> Completed</label>
      <p class="mute small">No modules for this course. Track it as done / not done.</p></div>`;

    h += `<div class="card"><table class="mods"><thead><tr><th>#</th><th>Module</th><th>Status</th>
      ${c.content ? `<th>Quiz</th><th></th>` : ""}<th class="hide-sm">Confidence</th><th class="hide-sm">Last</th></tr></thead><tbody>`;
    c.modules.forEach((m, i) => {
      const st = mod(c, i);
      h += `<tr data-i="${i}"><td>${i + 1}</td><td>${esc(m[0])}${m[2] && m[2].gap ? ` <span class="chip gap" title="Topic in the syllabus that your reviewer does not cover yet">not in reviewer</span>` : ""}
        ${isDue(st) ? ` <span class="chip need">review due</span>` : ""}<span class="warn-slot"></span>
</td>
        <td><select class="st" data-act="s" data-s="${st.s}">${[0, 1, 2, 3].map(k => `<option value="${k}" ${k === st.s ? "selected" : ""}>${stName(k)}</option>`).join("")}</select></td>
        ${c.content ? `<td class="quiz small">…</td><td>${m[2] && m[2].gap ? "" : `<a class="btnlike sm" href="${c.reviewer ? `#/r/${encodeURIComponent(c.code)}?m=${i + 1}` : `#/c/${encodeURIComponent(c.code)}/m/${i + 1}`}">Study</a>`}</td>` : ""}
        <td class="hide-sm"><span class="conf">${[1, 2, 3, 4, 5].map(k => `<b data-act="c" data-v="${k}" class="${k <= st.c ? "on" : ""}">★</b>`).join("")}</span></td>
        <td class="hide-sm small mute">${date(st.t)}${st.t ? `<br>${daysAgo(st.t)}d ago` : ""}</td></tr>`;
    });
    h += `</tbody></table></div>`;

    return h;
  }
  async function fillCourseQuiz(c) {
    if (!c || !c.content) return;
    const blk = $("#studyblock"); if (blk) blk.outerHTML = `<div id="studyblock">${await study.studyBlock(c)}</div>`;
    const sc = await contentScore(c.content);
    document.querySelectorAll("table.mods tr[data-i]").forEach(tr => {
      const i = +tr.dataset.i, b = sc && sc.byMod[i + 1], cell = tr.querySelector(".quiz");
      if (cell) cell.innerHTML = c.modules[i][2] && c.modules[i][2].gap ? `<span class="mute">not in reviewer</span>` : fmtScore(b);
      if (!b || b.done < 5) return;
      const q = 100 * b.right / b.done, s = mod(c, i).s, w = tr.querySelector(".warn-slot");
      if (s === 3 && q < 60) w.innerHTML = ` <span class="chip need" title="Your rating and quiz score disagree">rated ${stName(3)}, quiz ${Math.round(q)}%</span>`;
      else if (s <= 1 && q >= 85) w.innerHTML = ` <span class="chip rev" title="Your quiz score is high">quiz ${Math.round(q)}% — rate higher?</span>`;
    });
  }
  async function fillCardQuiz() {
    for (const el of document.querySelectorAll("[data-rev]")) {
      const c = byCode[el.dataset.rev]; const sc = c && await contentScore(c.content);
      if (sc && sc.total.done) el.textContent = `quiz ${Math.round(100 * sc.total.right / sc.total.done)}%`;
    }
  }


  function viewSettings() {
    const v = themeVars(), sy = Sync.cfg();
    const cr = (a, b) => contrast(v[a], v[b]);
    const checks = [["ink", "bg", 4.5], ["ink", "card", 4.5], ["mute", "card", 4.5], ["acc", "card", 3]]
      .map(([a, b, min]) => ({ a, b, min, r: cr(a, b) })).filter(x => x.r < x.min);
    const st = S.setup;
    return `<h1>Settings</h1>
    <h2>Setup</h2><div class="card row"><span>${esc(P.name)} · Year ${st ? st.year : "?"}, ${esc(termName(st ? st.sem : 1))}${P.electivePairs ? ` · Electives: ${esc(chosenPairs().map(id => P.electivePairs.find(x => x.id === id).name).join(", ") || "none")}` : ""}</span>
      <a class="chip rev" href="#/setup">Change</a></div>

    <h2>Appearance</h2><p class="small mute">Theme, colors, font, sizes, page width and density also apply inside every course reviewer.</p><div class="card form">
      <label>Theme<select data-act="theme"><option value="auto" ${S.ui.theme === "auto" ? "selected" : ""}>Auto (follow device)</option>
        ${Object.entries(THEMES).map(([k, t]) => `<option value="${k}" ${S.ui.theme === k ? "selected" : ""}>${esc(t.name)}</option>`).join("")}</select></label>
      <div class="two"><label>Density (this device)<select data-act="density">${["comfy", "compact"].map(d => `<option ${L.density === d ? "selected" : ""}>${d}</option>`).join("")}</select></label>
      <label>Font size (this device) <input type="range" min="12" max="20" step="1" value="${L.font}" data-act="font"> <span class="small">${L.font}px</span></label></div>
      <label>Curriculum view<select data-act="cviewsel">${["cards", "list", "table"].map(x => `<option ${S.ui.cview === x ? "selected" : ""}>${x}</option>`).join("")}</select></label>
      <div><div class="lbl">Status names</div><div class="two">${[0, 1, 2, 3].map(k => `<label class="small"><span class="dot s${k}"></span>Level ${k}<input data-act="stname" data-k="${k}" value="${esc(S.ui.status[k])}" placeholder="${DEF_STATUS[k]}"></label>`).join("")}</div></div>
    </div>

    <h2>Colors</h2><div class="card">
      <p class="small mute">Overrides on top of the theme. Changes show live.</p>
      ${checks.length ? `<div class="banner bad">Low contrast: ${checks.map(x => `${x.a} on ${x.b} = ${x.r.toFixed(2)}:1 (need ${x.min}:1)`).join(" · ")}</div>` : `<p class="small ok-t">Contrast OK.</p>`}
      <div class="vars">${THEME_VARS.map(([k, name]) => `<label class="var ${k in S.ui.vars ? "set" : ""}"><input type="color" data-act="var" data-k="${k}" value="${v[k]}">
        <span>${esc(name)}<br><code class="small">--${k}</code></span>${k in S.ui.vars ? `<button class="x" data-act="varclear" data-k="${k}" title="Back to theme">×</button>` : ""}</label>`).join("")}</div>
      <div class="toolbar"><button data-act="vars-reset">Reset to theme</button><button data-act="theme-export">Export theme</button>
        <label class="btnlike">Import theme…<input type="file" accept=".json" data-act="theme-import" hidden></label></div>
      <div class="preview"><div class="card"><div class="row"><b>Preview</b><span class="chip rev">reviewer</span></div>${bar(.62, "ok", [60, 70])}
        <p class="mute small">Muted text sample · <a href="#/settings">link</a></p><div class="legend">${[0, 1, 2, 3].map(k => `<span><span class="dot s${k}"></span>${stName(k)}</span>`).join("")}</div></div></div>
    </div>

    <h2>Reading & exams</h2><div class="card form"><div class="two">
      <label>Font<select data-act="ui" data-k="font">${[...new Set(window.FONT_LIST.map(f => f.group))].map(g => `<optgroup label="${g}">${window.FONT_LIST.filter(f => f.group === g).map(f => `<option value="${f.id}" ${window.fontOf(S.ui.font).id === f.id ? "selected" : ""}>${esc(f.name)}</option>`).join("")}</optgroup>`).join("")}</select>
        <span class="small mute fprev">The quick brown fox · V = IR · 0123456789</span></label>
      <label>Page width<select data-act="ui" data-k="width">${[["normal", "Normal"], ["wide", "Wide"]].map(([v, l]) => `<option value="${v}" ${S.ui.width === v ? "selected" : ""}>${l}</option>`).join("")}</select></label>
      <label>Math size <input type="range" min="0.9" max="1.6" step="0.05" value="${S.ui.mathScale}" data-act="ui" data-k="mathScale"></label>
      <label><span><input type="checkbox" data-act="ui" data-k="solOpen" ${S.ui.solOpen ? "checked" : ""}> Open solutions automatically after answering</span></label>
      <label>Finals time limit (minutes, 0 = none)<input type="number" min="0" max="600" value="${S.ui.finalMinutes}" data-act="ui" data-k="finalMinutes"></label>
      <label><span><input type="checkbox" data-act="exsh" data-k="items" ${S.ui.examShuffle.items ? "checked" : ""}> Shuffle item order in finals</span>
        <span><input type="checkbox" data-act="exsh" data-k="choices" ${S.ui.examShuffle.choices ? "checked" : ""}> Shuffle choices in finals</span></label>
    </div><p class="small mute">Custom exams have their own options on the Exam page.</p></div>

    <h2>Motion, sound & explanations</h2><div class="card form"><div class="two">
      <label><span><input type="checkbox" data-act="ui" data-k="aliveMotion" ${S.ui.aliveMotion !== false ? "checked" : ""}> Animations (page transitions, answer feedback, celebrations)</span></label>
      <label><span><input type="checkbox" data-act="ui" data-k="aliveSound" ${S.ui.aliveSound ? "checked" : ""}> Sounds (correct, wrong, module complete, exam finished, 5-minute warning)</span></label>
      <label>Volume <input type="range" min="0" max="100" step="5" value="${S.ui.aliveVol ?? 60}" data-act="ui" data-k="aliveVol"> <button type="button" data-act="alive-test">Test sound</button></label>
      <label>Explanations in module quizzes<select data-act="ui" data-k="aliveExplain">${[["now", "Right after each answer"], ["end", "After I finish the module quiz"]].map(([v, l]) => `<option value="${v}" ${(S.ui.aliveExplain || "now") === v ? "selected" : ""}>${l}</option>`).join("")}</select></label>
    </div><p class="small mute">Applies here and inside every course reviewer. Explanations never show in finals or custom exams. Animations also stop when your device asks for reduced motion.</p></div>

    <h2>Home layout</h2><div class="card">${S.ui.home.map(([id, on], k) => `<div class="hrow"><label><input type="checkbox" data-act="home-on" data-k="${k}" ${on ? "checked" : ""}> ${SECTIONS[id]}</label>
      <span><button data-act="home-up" data-k="${k}" ${k === 0 ? "disabled" : ""}>↑</button><button data-act="home-dn" data-k="${k}" ${k === S.ui.home.length - 1 ? "disabled" : ""}>↓</button></span></div>`).join("")}</div>

    <h2>Sync (GitHub Gist)</h2><div class="card form">
      ${sy.gist ? `<p>Connected · gist <code>${esc(sy.gist.slice(0, 8))}…</code> · <span id="syncst">${esc(Sync.status())}</span></p>
        <div class="toolbar"><button data-act="sync-now">Sync now</button><button data-act="sync-off">Disconnect this device</button></div>`
      : `<p class="small mute">Backs up your progress, quiz and exam answers, and your theme/layout to a <b>secret gist in your own GitHub account</b>.
        Create a token at GitHub → Settings → Developer settings → Fine-grained tokens with only <b>Gists: read and write</b>.
        The token stays in this browser only. Use the same token on your other devices.</p>
        <label>GitHub token<input id="gh-tok" type="password" autocomplete="off" placeholder="github_pat_…"></label>
        <div><button class="pri" data-act="sync-on">Connect</button> <span id="syncst" class="small"></span></div>`}
    </div>

    <h2>Data</h2><div class="card">
      <div class="toolbar"><button data-act="export">Export progress</button><label class="btnlike">Import progress…<input type="file" accept=".json" data-act="import" hidden></label>
        <button data-act="ink-export">Export drawings</button><label class="btnlike">Import drawings…<input type="file" accept=".json" data-act="ink-import" hidden></label>
        <button data-act="reset">Reset all</button></div>
      <p class="small mute">School presets: import a preset JSON to try a curriculum without a PR. Export the current one to use as a starting point.</p>
      <div class="toolbar"><button data-act="preset-export">Export current preset</button><label class="btnlike">Import preset…<input type="file" accept=".json" data-act="preset-import" hidden></label>
        ${Object.keys(S.customPresets).map(id => `<button data-act="preset-del" data-k="${esc(id)}">Remove ${esc(id)}</button>`).join("")}</div>
      <div id="preset-msg"></div>
    </div>`;
  }

  // ───────── router ─────────
  const study = Study({
    S: () => S, save, render: () => render(), esc, $, bar, tone, P: () => P, byCode: code => byCode[code],
    mod, stName, math: () => renderMath()
  });
  const route = () => { const [path, qs] = decodeURIComponent(location.hash.slice(1) || "/").split("?");
    return { parts: path.split("/").filter(Boolean), q: new URLSearchParams(qs || "") }; };
  let renderSeq = 0;
  let sideMem = 0;                                   // sidebar scroll, kept even while a reviewer hides the sidebar
  document.addEventListener("scroll", e => { if (e.target && e.target.id === "side" && e.target.offsetParent !== null) sideMem = e.target.scrollTop; }, { capture: true, passive: true });
  async function render() {
    applyLook();
    const { parts, q } = route(), seq = ++renderSeq;
    let html, nav = "home", after = null, rv = parts[0] === "r";
    if (!S.setup && parts[0] !== "setup") { html = viewSetup(true); nav = ""; }
    else if (parts[0] === "setup") { html = viewSetup(!S.setup); nav = "settings"; }
    else if (parts[0] === "c") {
      nav = "";
      const code = parts[1], c = byCode[code];
      if (!$("#app").children.length) $("#app").innerHTML = `<p class="mute">Loading…</p>`;   // keep the old page up meanwhile, so the scroll isn't lost
      // A course with a reviewer opens straight into it.
      if (!parts[2] && c && c.reviewer) { html = viewReviewer(code, q); rv = true; }
      else if (parts[2] === "m") html = await study.viewModule(code, +parts[3]);
      else if (parts[2] === "sheet") html = await study.viewSheet(code);
      else if (parts[2] === "final") { await study.startFinal(code, parts[3]); return; }
      else if (c && c.kind === "drill") html = await drillPage(c);
      else { html = viewCourse(code); after = () => fillCourseQuiz(c); }
    }
    else if (parts[0] === "r") { html = viewReviewer(parts[1], q); nav = ""; }
    else if (parts[0] === "run") { html = await study.viewRun(); nav = "exam"; }
    else if (parts[0] === "exam") { html = await study.viewExam(q); nav = "exam"; }
    else if (parts[0] === "misses") { html = await study.viewMisses(q); nav = "misses"; }
    else if (parts[0] === "board") { location.replace("#/"); return; }
    else if (parts[0] === "settings") { html = viewSettings(); nav = "settings"; }
    else { html = viewHome(); after = fillCardQuiz; }
    if (seq !== renderSeq) return;                 // a newer navigation won
    const side = $("#side"), sideY = sideMem, linksY = $("#side-links") ? $("#side-links").scrollTop : 0;
    $("#app").innerHTML = html;
    document.body.classList.toggle("rv", rv);
    renderSide(nav, parts);
    if (side) side.scrollTop = sideY;                     // the sidebar never jumps back to the top
    if ($("#side-links")) $("#side-links").scrollTop = linksY;
    renderMath();
    if (after) after();
  }
  // Sidebar, laid out like the standalone reviewers: title, progress bar, links with % pills.
  function renderSide(nav, parts) {
    const box = $("#side-links"); if (!box) return;
    const cur = parts[0] === "c" ? decodeURIComponent(parts[1] || "") : "";
    const pill = (v, txt) => `<span class="pill ${v >= 0.8 ? "ok" : ""}">${txt ?? pct(v) + "%"}</span>`;
    const a = (href, label, on, right = "") => `<a href="${href}" class="${on ? "on" : ""}"><span>${label}</span>${right}</a>`;
    const p = progress();
    $("#side-prog").innerHTML = S.setup ? `<div class="sbar"><div style="width:${pct(p.pct)}%"></div></div>
      <div class="xp">${pct(p.pct)}% · ${p.cnt[2] + p.cnt[3]} / ${p.n} modules ${stName(2).toLowerCase()} or better</div>` : "";
    if (!S.setup) { box.innerHTML = a("#/setup", "Setup", true); return; }
    let h = a("#/", "Home &amp; tracker", nav === "home") + a("#/exam", "Exam builder", nav === "exam") + a("#/misses", "Review my misses", nav === "misses") + a("#/settings", "Settings", nav === "settings");
    const sem = C.filter(isThisSem);
    if (sem.length) h += `<div class="grp">This semester · Y${S.setup.year} S${S.setup.sem}</div>` + sem.map(c => a(link(c), esc(c.title), cur === c.code, pill(coursePct(c)))).join("");
    const rv = C.filter(c => c.reviewer && !isThisSem(c));
    if (rv.length) h += `<div class="grp">Reviewers</div>` + rv.map(c => a(link(c), esc(c.title), cur === c.code, isLocked(c) ? pill(0, "locked") : pill(coursePct(c)))).join("");
    const dr = (P.drills || []).map(d => byCode["drill:" + d.content]).filter(Boolean);
    if (dr.length) h += `<div class="grp">Drills</div>` + dr.map(c => a(link(c), esc(c.title), cur === c.code)).join("");
    box.innerHTML = h;
    $("#side").classList.remove("open"); $("#menu").setAttribute("aria-expanded", "false");
  }
  document.addEventListener("click", e => { if (e.target.id === "menu") { const o = $("#side").classList.toggle("open"); e.target.setAttribute("aria-expanded", o); } });
  function renderMath(el) {
    if (!window.renderMathInElement) return;
    renderMathInElement(el || $("#app"), { delimiters: [{ left: "\\[", right: "\\]", display: true }, { left: "\\(", right: "\\)", display: false }, { left: "$$", right: "$$", display: true }],
      macros: Object.assign({}, KMAC), throwOnError: false, ignoredClasses: ["katex"] });
  }
  const KMAC = { "\\U": "\\,\\mathrm{#1}", "\\pll": "\\mathbin{\\|}", "\\ans": "{\\color{#2f6fd0}{#1}}", "\\ok": "\\checkmark" };
  // Your standalone reviewer, embedded. Answers you give there are read back by the hub.
  function viewReviewer(code, q) {
    const c = byCode[code]; if (!c || !c.reviewer) return `<p>No reviewer for this course.</p>`;
    const m = q.get("m"), hash = m ? (c.kind === "drill" ? "#day" : "#m") + m : "";
    // phones and tablets: open the course itself, full screen, instead of a page inside a page (Back returns here)
    if (document.documentElement.classList.contains("mb") || matchMedia("(pointer:coarse) and (max-width:1250px)").matches) { location.replace(c.reviewer.path + hash); return `<p class="mute">Opening ${esc(c.title)}…</p>`; }
    return `<div class="rv-bar"><a href="#/">← Home</a><b>${c.kind === "drill" ? "" : esc(c.code) + " · "}${esc(c.title)}</b>
      <a class="small" href="${esc(c.reviewer.path)}${hash}" target="_blank" rel="noopener">Open in new tab ↗</a></div>
      <iframe class="rv-frame" src="${esc(c.reviewer.path)}?v=3.11.0${hash}" title="${esc(c.title)} reviewer"></iframe>`;
  }
  async function drillPage(c) {
    const C = await study.course(c.content); if (!C) return `<p>Content missing.</p>`;
    const sc = Content.score(C, S);
    return `<p class="small"><a href="#/">← Home</a> · <a href="${link(c)}">← Back to reviewer</a></p><h1>${esc(C.title)}</h1><p class="mute">${esc(C.subject)} drill · ${sc.total.right}/${sc.total.done} correct of ${sc.total.all}</p>
      <div class="toolbar"><a class="btnlike" href="#/exam">Custom exam…</a><a class="btnlike" href="#/misses?c=${encodeURIComponent(c.code)}">Missed items</a></div>
      <div class="card"><table><tbody>${C.modules.map(m => { const b = sc.byMod[m.n] || { done: 0, right: 0 };
        return `<tr><td>Day ${m.n}</td><td><a href="${c.reviewer ? `#/r/${encodeURIComponent(c.code)}?m=${m.n}` : `#/c/${encodeURIComponent(c.code)}/m/${m.n}`}">${esc(m.title)}</a></td><td class="small">${b.done ? Math.round(100 * b.right / b.done) + "%" : "—"} <span class="mute">(${b.done}/${m.items.length})</span></td></tr>`; }).join("")}</tbody></table></div>`;
  }
  const curCourse = () => { const { parts } = route(); return parts[0] === "c" ? byCode[parts[1]] : null; };
  const setMod = (c, i, patch) => { const k = mkey(c, i); S.m[k] = Object.assign({ s: 0, c: 0, t: 0, n: "" }, S.m[k], patch); save(); };
  const readFile = (el, fn) => el.files[0] && el.files[0].text().then(t => { let o; try { o = JSON.parse(t); } catch (e) { alert("Not valid JSON."); return; } fn(o); el.value = ""; });

  document.addEventListener("change", e => {
    const el = e.target, act = el.dataset.act, c = curCourse();
    if (study.onChange(el)) return;
    if (act === "mstat" && c) { setMod(c, +el.dataset.i, { s: +el.value, t: Date.now() }); el.dataset.s = el.value; return; }
    if (act === "ui") { const k = el.dataset.k; S.ui[k] = el.type === "checkbox" ? el.checked : el.type === "number" || el.type === "range" ? +el.value : el.value; save(); applyLook(); return; }
    if (act === "exsh") { S.ui.examShuffle[el.dataset.k] = el.checked; save(); return; }
    if (act === "s" && c) { setMod(c, +el.closest("tr").dataset.i, { s: +el.value, t: Date.now() }); render(); }
    else if (act === "note" && c) setMod(c, +el.closest("tr").dataset.i, { n: el.value });
    else if (act === "grade" && c) { S.grade[c.code] = el.value.trim(); save(); }
    else if (act === "done" && c) { S.done[c.code] = el.checked; save(); }
    else if (act === "theme") { S.ui.theme = el.value; save(); render(); }
    else if (act === "density") { L.density = el.value; saveLocal(); render(); }
    else if (act === "font") { L.font = +el.value; saveLocal(); render(); }
    else if (act === "cviewsel") { S.ui.cview = el.value; save(); }
    else if (act === "stname") { S.ui.status[+el.dataset.k] = el.value.trim() || DEF_STATUS[+el.dataset.k]; save(); }
    else if (act === "var") { S.ui.vars[el.dataset.k] = el.value; save(); render(); }
    else if (act === "home-on") { S.ui.home[+el.dataset.k][1] = el.checked ? 1 : 0; save(); }
    else if (act === "import") readFile(el, o => { if (!o.m) return alert("Not a tracker export."); if (o.annot) { try { localStorage.setItem("ecet-annot", JSON.stringify(o.annot)); } catch (e) {} delete o.annot; } S = norm(o); save(); index(); render(); alert("Imported."); });
    else if (act === "ink-import") readFile(el, o => { if (o.kind !== "ecet-drawings") return alert("Not a drawings export."); window.aliveInk && window.aliveInk.import(o.ink).then(() => alert("Drawings imported.")); });
    else if (act === "theme-import") readFile(el, o => { if (!o.vars) return alert("Not a theme file."); if (o.base && THEMES[o.base]) S.ui.theme = o.base; S.ui.vars = o.vars; save(); render(); });
    else if (act === "preset-import") readFile(el, o => {
      const r = Validate.validatePreset(o, window.TOS), msg = $("#preset-msg");
      if (r.errs.length) { msg.innerHTML = `<div class="banner bad"><b>Preset rejected</b><br>${r.errs.map(esc).join("<br>")}</div>`; return; }
      S.customPresets[o.id] = o; save();
      msg.innerHTML = `<div class="banner"><b>Imported ${esc(o.name)}.</b> Pick it in Setup.${r.warns.length ? "<br>" + r.warns.map(esc).join("<br>") : ""}</div>`;
    });
  });
  document.addEventListener("change", e => {          // Setup: theme and font preview live
    if (e.target.id === "su-theme") { S.ui.theme = e.target.value; applyLook(); }
    if (e.target.id === "su-font") { S.ui.font = e.target.value; applyLook(); }
  });
  document.addEventListener("change", e => {
    const box = e.target.closest && e.target.closest("#su-e"); if (!box) return;
    let ord = box.dataset.order ? box.dataset.order.split(",") : [];
    ord = e.target.checked ? ord.filter(x => x !== e.target.value).concat(e.target.value) : ord.filter(x => x !== e.target.value);
    box.dataset.order = ord.join(","); elxPaint(box);
  });
  function elxPaint(box) {
    if (!box) return;
    const max = +box.dataset.max, all = [...box.querySelectorAll("input")], ord = box.dataset.order ? box.dataset.order.split(",").filter(Boolean) : [];
    all.forEach(i => { i.disabled = !i.checked && ord.length >= max; });
    box.querySelectorAll(".elx-slot").forEach(c => { const n = ord.indexOf(c.dataset.id); c.textContent = n < 0 ? "" : `Electives ${n + 1} → ${n + 3}`; c.hidden = n < 0; });
    box.querySelector(".elx-n").textContent = `${ord.length} of ${max} chosen`;
    box.querySelector(".elx-swap").hidden = ord.length < 2;
  }
  new MutationObserver(() => { const b = $("#su-e"); if (b && !b.dataset.painted) { b.dataset.painted = 1; elxPaint(b); } }).observe(document.getElementById("app"), { childList: true });
  document.addEventListener("input", e => { if (e.target.dataset.act === "font") { L.font = +e.target.value; applyLook(); } });

  document.addEventListener("click", async e => {
    const el = e.target.closest("[data-act]"); if (!el || el.tagName === "INPUT" || el.tagName === "SELECT" || el.tagName === "TEXTAREA") return;
    const act = el.dataset.act, c = curCourse(), k = el.dataset.k;
    if (act === "jump") e.preventDefault();
    if (act === "su-sndtest") { const ui = S.ui.aliveSound; S.ui.aliveSound = true; save(true); window.aliveSound && window.aliveSound("ok", true); setTimeout(() => { window.aliveSound && window.aliveSound("done", true); S.ui.aliveSound = ui; save(true); }, 450); return; }
    if (act === "alive-test") { save(); window.aliveSound && window.aliveSound("ok", true); setTimeout(() => window.aliveSound && window.aliveSound("done", true), 450); return; }
    if (await study.onClick(el, act)) return;
    if (act === "c" && c) { const i = +el.closest("tr").dataset.i, v = +el.dataset.v; setMod(c, i, { c: mod(c, i).c === v ? 0 : v }); render(); }
    else if (act === "unlock" && c) { S.unlock[c.code] = !S.unlock[c.code]; save(); render(); }
    else if (act === "cview") { S.ui.cview = el.dataset.v; save(); render(); }
    else if (act === "elx-swap") { const b = $("#su-e"), o = b.dataset.order.split(","); b.dataset.order = [o[1], o[0]].join(","); elxPaint(b); }
    else if (act === "setup-save") {
      S.setup = { preset: $("#su-p").value, year: +$("#su-y").value, sem: +$("#su-s").value };
      if ($("#su-theme")) { S.ui.theme = $("#su-theme").value; S.ui.font = $("#su-font").value; S.ui.aliveSound = $("#su-snd").checked; S.ui.cview = (document.querySelector("input[name=su-cv]:checked") || { value: "cards" }).value; S.ui.look = 3; }
      const ex = $("#su-e"); if (ex) S.setup.electives = (ex.dataset.order || "").split(",").filter(Boolean);
      save(); index(); location.hash = "#/"; render();
    }
    else if (act === "varclear") { delete S.ui.vars[k]; save(); render(); }
    else if (act === "vars-reset") { S.ui.vars = {}; save(); render(); }
    else if (act === "theme-export") download("ecet-theme.json", { base: S.ui.theme, vars: Object.assign({}, themeVars()) });
    else if (act === "home-up" || act === "home-dn") { const i = +k, j = act === "home-up" ? i - 1 : i + 1; [S.ui.home[i], S.ui.home[j]] = [S.ui.home[j], S.ui.home[i]]; save(); render(); }
    else if (act === "export") { let annot = null; try { annot = JSON.parse(localStorage.getItem("ecet-annot") || "null"); } catch (e) {} download("ecet-progress-" + new Date().toISOString().slice(0, 10) + ".json", Object.assign({}, S, annot ? { annot } : {})); }
    else if (act === "ink-export") { if (window.aliveInk) window.aliveInk.export().then(o => download("ecet-drawings-" + new Date().toISOString().slice(0, 10) + ".json", { kind: "ecet-drawings", v: 1, ink: o })); }
    else if (act === "reset" && confirm("Erase all tracker progress in this browser? Reviewer answers are not touched.")) { S = blank(); save(); index(); render(); }
    else if (act === "preset-export") download(P.id + ".json", P);
    else if (act === "preset-del") { delete S.customPresets[k]; if (S.setup && S.setup.preset === k) S.setup.preset = "pup-2022"; save(); index(); render(); }
    else if (act === "sync-on") {
      const tok = $("#gh-tok").value.trim(); if (!tok) return;
      Sync.connect(tok).then(() => { S = norm(S); index(); render(); }).catch(err => { Sync.disconnect(); $("#syncst").textContent = err.message; });
    }
    else if (act === "sync-now") Sync.pull().then(() => Sync.push()).then(render);
    else if (act === "sync-off" && confirm("Disconnect this device? Your gist stays on GitHub.")) { Sync.disconnect(); render(); }
  });

  // Scroll memory: each history entry remembers where you were. Back/forward returns you there; a new page opens at its top.
  if ("scrollRestoration" in history) history.scrollRestoration = "manual";
  let scrollT = 0;
  addEventListener("scroll", () => { clearTimeout(scrollT); scrollT = setTimeout(() => { try { history.replaceState(Object.assign({}, history.state, { y: scrollY }), ""); } catch (e) {} }, 120); }, { passive: true });
  const keepY = () => { clearTimeout(scrollT); try { history.replaceState(Object.assign({}, history.state, { y: scrollY }), ""); } catch (e) {} };
  addEventListener("pointerdown", keepY, true); addEventListener("keydown", e => { if (e.key === "Enter") keepY(); }, true);
  window.addEventListener("hashchange", async () => {
    clearTimeout(scrollT);
    const y = history.state && typeof history.state.y === "number" ? history.state.y : 0;
    await render();
    const go = () => scrollTo(0, y);
    go(); if (y) { requestAnimationFrame(go); setTimeout(go, 250); }       // again after math/figures settle
  });
  Sync.init({
    getHub: () => S,
    setHub: o => { S = norm(o); try { localStorage.setItem(LS, JSON.stringify(S)); } catch (e) {} index(); render(); },
    reviewerKeys: () => [...new Set(Object.values(presets()).flatMap(p => [...p.courses, ...(p.drills || [])].filter(c => c.reviewer).map(c => c.reviewer.key)).concat(["ecet-annot"]))],
    onStatus: s => { const el = $("#syncst"); if (el) el.textContent = s; const ss = $("#side-sync"); if (ss) ss.textContent = s.startsWith("off") ? "Saved in this browser" : "Gist sync: " + s; const d = $("#syncdot"); if (d) { d.title = "Sync: " + s; d.className = s.startsWith("error") ? "bad" : s.startsWith("synced") ? "ok" : ""; } }
  });
  render();
  if ("serviceWorker" in navigator && location.protocol.startsWith("http")) navigator.serviceWorker.register("sw.js").catch(() => {});
})();
