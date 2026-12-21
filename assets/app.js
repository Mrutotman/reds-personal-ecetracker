/* Red's Personal ECE Tracker — plain JS, no build step. */
(() => {
  "use strict";
  const LS = "ecet-v2", LS_LOCAL = "ecet-local", LS_OLD = "bsece-tracker-v1";
  const DEF_STATUS = ["Not started", "Learning", "Reviewed", "Mastered"];
  const REVIEW_DAYS = { 2: 14, 3: 30 };
  const PASS_AVG = 70, PASS_MIN = 60;                       // RA 9292 Sec. 18
  const SECTIONS = { summary: "Board readiness", pace: "Pace to exam", thissem: "This semester",
    due: "Due for review", gaps: "Gaps and missing reviewers", curriculum: "Curriculum" };
  const T = window.TOS;

  // ───────── state ─────────
  const blankUI = () => ({ theme: "auto", vars: {}, status: DEF_STATUS.slice(), cview: "cards",
    home: Object.keys(SECTIONS).map(k => [k, 1]),
    lessonFont: "sans", mathScale: 1.1, width: "normal", solOpen: false,
    examShuffle: { items: false, choices: false }, finalMinutes: 0, examCfg: {} });
  const blank = () => ({ v: 2, upd: 0, setup: null, m: {}, unlock: {}, done: {}, grade: {}, ui: blankUI(), hist: {}, customPresets: {},
    q: {}, fin: {}, exams: [], run: null, mig: {} });
  const load = (k, d) => { try { return JSON.parse(localStorage.getItem(k) || "null") || d; } catch (e) { return d; } };
  const norm = o => { const s = Object.assign(blank(), o || {}); s.ui = Object.assign(blankUI(), s.ui || {});
    s.ui.examShuffle = Object.assign({ items: false, choices: false }, s.ui.examShuffle);
    for (const k of Object.keys(SECTIONS)) if (!s.ui.home.some(h => h[0] === k)) s.ui.home.push([k, 1]); return s; };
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
  let P, C, byCode, LINE, COVER;
  function index() {
    P = presets()[S.setup && S.setup.preset] || window.PRESETS["pup-2022"];
    C = P.courses; byCode = Object.fromEntries(C.map(c => [c.code, c]));
    for (const d of P.drills || []) byCode["drill:" + d.content] = { code: "drill:" + d.content, title: d.subject + " board drill", content: d.content, reviewer: d.reviewer, kind: "drill", modules: [], pre: [], y: 0, s: 1, units: 0 };
    LINE = {}; COVER = {};
    for (const sub of T) for (const tc of sub.courses) for (const [id, topic, items] of tc.lines) LINE[id] = { id, topic, items, subj: sub, tc };
    C.filter(c => c.kind !== "lab").forEach(c => c.modules.forEach((m, i) => (m[1] || []).forEach(id => (COVER[id] ||= []).push({ c, i }))));
  }
  index();

  const mkey = (c, i) => c.code + "#" + i;
  const mod = (c, i) => S.m[mkey(c, i)] || { s: 0, c: 0, t: 0, n: "" };
  const score = (c, i) => mod(c, i).s / 3;
  const curYear = () => (S.setup ? S.setup.year : 2);
  const isLocked = c => c.y > curYear() && !S.unlock[c.code];
  const isThisSem = c => S.setup && c.y === S.setup.year && c.s === S.setup.sem;
  const coursePct = c => !c.modules.length ? (S.done[c.code] ? 1 : 0) : c.modules.reduce((a, _, i) => a + score(c, i), 0) / c.modules.length;
  const lineReady = id => { const cv = COVER[id]; return cv ? cv.reduce((a, x) => a + score(x.c, x.i), 0) / cv.length : 0; };
  const subjReady = sub => { let g = 0, a = 0; for (const tc of sub.courses) for (const [id, , n] of tc.lines) { g += n * lineReady(id); a += n; } return a ? g / a : 0; };
  const readiness = () => { const by = {}; let gen = 0; for (const s of T) { by[s.id] = subjReady(s) * 100; gen += by[s.id] * s.weight / 100; } return { by, gen }; };
  const daysAgo = t => t ? Math.floor((Date.now() - t) / 864e5) : null;
  const isDue = m => m.s >= 2 && m.t && daysAgo(m.t) >= REVIEW_DAYS[m.s];
  const stName = k => esc(S.ui.status[k] || DEF_STATUS[k]);

  // ───────── helpers ─────────
  const $ = s => document.querySelector(s);
  const esc = s => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
  const pct = x => Math.round(x * 100);
  const tone = p => p >= PASS_AVG ? "ok" : p >= PASS_MIN ? "warn" : "bad";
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
    st.fontSize = L.font + "px";
    document.body.classList.toggle("compact", L.density === "compact");
    document.body.classList.toggle("serif", S.ui.lessonFont === "serif");
    document.body.classList.toggle("wide", S.ui.width === "wide");
    st.setProperty("--math", S.ui.mathScale || 1.1);
    const meta = document.querySelector('meta[name="theme-color"]'); if (meta) meta.content = v.card;
  }
  mq.addEventListener("change", () => { applyLook(); });

  // ───────── history + pace ─────────
  function snapshot() {
    const r = readiness(), d = new Date().toISOString().slice(0, 10);
    const v = { g: +r.gen.toFixed(2) }; for (const s of T) v[s.id] = +r.by[s.id].toFixed(2);
    const old = S.hist[d];
    if (!old || JSON.stringify(old) !== JSON.stringify(v)) {
      S.hist[d] = v;
      const keys = Object.keys(S.hist).sort(); while (keys.length > 400) delete S.hist[keys.shift()];
      save(true);
    }
  }
  function pace() {
    if (!S.setup || !S.setup.target) return null;
    const [Y, M] = S.setup.target.split("-").map(Number);
    const exam = new Date(Y, M - 1, 15), weeks = Math.max(0.1, (exam - Date.now()) / 6048e5);
    const r = readiness(), keys = Object.keys(S.hist).sort();
    const now = new Date(), ago = k => (now - new Date(k)) / 864e5;
    let ref = null; for (const k of keys) if (ago(k) >= 7) ref = k;          // newest entry at least a week old
    for (const k of keys) if (ago(k) >= 28 && ago(k) <= 35) { ref = k; break; } // prefer ~4 weeks back
    const span = ref ? ago(ref) / 7 : 0;
    const rate = id => ref ? ((id === "g" ? r.gen : r.by[id]) - S.hist[ref][id]) / span : null;
    const row = (id, now) => { const need = Math.max(0, PASS_AVG - now) / weeks, rt = rate(id);
      return { now, need, rate: rt, label: now >= PASS_AVG ? "at target" : rt === null ? "no data yet" : rt >= need ? "on track" : "behind" }; };
    const subs = T.map(s => Object.assign({ s }, row(s.id, r.by[s.id])));
    let left = 0; C.forEach(c => { if (c.kind === "board") c.modules.forEach((m, i) => { if ((m[1] || []).length && mod(c, i).s < 3) left++; }); });
    return { exam, weeks, gen: row("g", r.gen), subs, modsPerWeek: left / weeks, left };
  }

  // ───────── reviewer scores (async fill-in) ─────────
  async function contentScore(slug) {
    const C = await Content.load(slug); if (!C) return null;
    if (Content.migrate(C, S)) save(true);
    return Content.score(C, S);
  }
  const fmtScore = b => b && b.done ? `${Math.round(100 * b.right / b.done)}% <span class="mute">(${b.right}/${b.done})</span>` : `<span class="mute">—</span>`;

  // ───────── views ─────────
  function viewSetup(first) {
    const ps = presets(), st = S.setup || { preset: "pup-2022", year: 2, sem: 2, target: "" };
    return `<h1>${first ? "Welcome" : "Setup"}</h1>
      <p class="mute">${first ? "Four quick answers. You can change these any time in Settings." : ""}</p>
      <div class="card form">
        <label>School / curriculum<select id="su-p">${Object.values(ps).map(p => `<option value="${esc(p.id)}" ${p.id === st.preset ? "selected" : ""}>${esc(p.name)} — ${esc(p.school)}</option>`).join("")}</select></label>
        <label>Current year level<select id="su-y">${[1, 2, 3, 4, 5].map(y => `<option ${y === st.year ? "selected" : ""}>${y}</option>`).join("")}</select></label>
        <label>Current term<select id="su-s">${[1, 2, 3].map(s => `<option value="${s}" ${s === st.sem ? "selected" : ""}>${["", "1st semester", "2nd semester", "Summer"][s]}</option>`).join("")}</select></label>
        <label>Target board exam (month)<input id="su-t" type="month" value="${esc(st.target)}"><span class="small mute">PRC usually holds the ECELE in April and October/November. Check prc.gov.ph for the actual schedule.</span></label>
        <div><button class="pri" data-act="setup-save">Save</button></div>
      </div>`;
  }

  function viewHome() {
    let h = "";
    for (const [id, on] of S.ui.home) if (on) h += sec[id]();
    return h || `<p class="mute">All home sections are hidden. Turn some on in <a href="#/settings">Settings</a>.</p>`;
  }
  const sec = {
    summary() {
      const r = readiness(), pass = r.gen >= PASS_AVG && T.every(s => r.by[s.id] >= PASS_MIN);
      let h = `<section><h2>Board readiness</h2><div class="grid g4">
        <div class="card"><div class="mute small">Weighted readiness</div><div class="big">${r.gen.toFixed(1)}%</div>
        ${bar(r.gen / 100, tone(r.gen), [PASS_AVG])}<div class="small" style="margin-top:6px">If the exam were today: <span class="pass ${pass ? "y" : "n"}">${pass ? "pass" : "not yet"}</span></div></div>`;
      for (const s of T) { const v = Math.round(r.by[s.id]);
        h += `<a class="card course" href="#/board/${s.id}"><div class="row"><span class="mute small">${s.weight}% of exam</span><span class="chip">${s.id}</span></div>
          <h3>${esc(s.name)}</h3><div class="row"><b>${v}%</b><span class="small mute">min ${PASS_MIN}</span></div>${bar(v / 100, tone(v), [PASS_MIN, PASS_AVG])}</a>`; }
      return h + `</div></section>`;
    },
    pace() {
      const p = pace();
      if (!p) return `<section><h2>Pace to exam</h2><div class="card mute">Set a target exam month in <a href="#/setup">Setup</a> to see pace.</div></section>`;
      const f = x => x === null ? "—" : (x >= 0 ? "+" : "") + x.toFixed(2);
      let h = `<section><h2>Pace to exam</h2><div class="card"><div class="row"><span><b>${p.exam.toLocaleDateString(undefined, { month: "long", year: "numeric" })}</b> · ${Math.max(0, Math.round(p.weeks))} weeks left</span>
        <span class="small">Master about <b>${p.modsPerWeek.toFixed(1)}</b> modules / week (${p.left} board modules left)</span></div>
        <table class="pace"><thead><tr><th>Subject</th><th>Now</th><th>Need / week</th><th>Your rate / week</th><th></th></tr></thead><tbody>`;
      const row = (name, x) => `<tr><td>${name}</td><td>${x.now.toFixed(1)}%</td><td>${x.need.toFixed(2)}</td><td>${f(x.rate)}</td>
        <td><span class="chip ${x.label === "behind" ? "need" : x.label === "no data yet" ? "" : "rev"}">${x.label}</span></td></tr>`;
      h += row("<b>Overall</b>", p.gen) + p.subs.map(x => row(esc(x.s.name), x)).join("");
      return h + `</tbody></table><p class="small mute">Rate uses your readiness history (saved once a day). It needs at least a week of history.</p></div></section>`;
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
    gaps() {
      const gaps = []; C.forEach(c => c.modules.forEach((m, i) => { if (m[2] && m[2].gap && !isLocked(c) && mod(c, i).s === 0) gaps.push({ c, m }); }));
      const need = C.filter(c => c.kind === "board" && !c.content && !isLocked(c));
      let h = "";
      if (gaps.length) h += `<div class="banner"><b>TOS topics missing from your reviewers (${gaps.length})</b> · ` + gaps.map(x => `<a href="${link(x.c)}">${esc(x.c.code)}: ${esc(x.m[0])}</a>`).join(" · ") + `</div>`;
      if (need.length) h += `<div class="banner"><b>Board courses with no reviewer yet (${need.length})</b> · ` + need.map(c => `<a href="${link(c)}">${esc(c.code)} ${esc(c.title)}</a>`).join(" · ") + `</div>`;
      return h ? `<section>${h}</section>` : "";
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
    if (c.content) out.push(`<span class="chip rev" data-rev="${esc(c.code)}">reviewer</span>`);
    else if (c.kind === "board" && !lock) out.push(`<span class="chip need">no reviewer</span>`);
    [...new Set(c.modules.flatMap(m => m[1] || []).map(id => id.split("-")[0]))].forEach(s => out.push(`<span class="chip">${s}</span>`));
    if (c.modules.some(m => m[2] && m[2].gap)) out.push(`<span class="chip gap">gap</span>`);
    if (S.grade[c.code]) out.push(`<span class="chip">grade ${esc(S.grade[c.code])}</span>`);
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
      <p class="mute">Year ${c.y}, ${esc(termName(c.s))} · ${c.units} units` +
      ((c.pre || []).length ? ` · Prereq: ${c.pre.map(p => byCode[p] ? `<a href="${link(byCode[p])}">${esc(p)}</a>` : esc(p)).join(", ")}` : "") + `</p><div class="toolbar">`;
    if (c.y > curYear()) h += `<button data-act="unlock">${lock ? "Unlock this course" : "Lock again"}</button>`;
    h += `<label class="small mute">Final grade <input data-act="grade" size="5" value="${esc(S.grade[c.code] || "")}" placeholder="e.g. 1.25"></label>`;
    if (!c.content && c.kind === "board") h += `<span class="chip need">No reviewer content yet — modules follow CHED + TOS</span>`;
    h += `</div>`;
    if (c.content) h += `<div id="studyblock" class="mute small">Loading reviewer…</div>`;
    if (lock) h += `<div class="banner">Locked: later-year course. You can still plan, but it's not current work.</div>`;
    if (!c.modules.length) return h + `<div class="card"><label><input type="checkbox" data-act="done" ${S.done[c.code] ? "checked" : ""}> Completed</label>
      <p class="mute small">No board items map to this course. Track it as a milestone.</p></div>`;

    h += `<div class="card"><table class="mods"><thead><tr><th>#</th><th>Module</th><th class="hide-sm">TOS</th><th>Status</th>
      ${c.content ? `<th>Quiz</th><th></th>` : ""}<th class="hide-sm">Confidence</th><th class="hide-sm">Last</th></tr></thead><tbody>`;
    c.modules.forEach((m, i) => {
      const st = mod(c, i);
      h += `<tr data-i="${i}"><td>${i + 1}</td><td>${esc(m[0])}${m[2] && m[2].gap ? ` <span class="chip gap" title="In TOS, not in your reviewer">gap</span>` : ""}
        ${isDue(st) ? ` <span class="chip need">review due</span>` : ""}<span class="warn-slot"></span>
        <textarea data-act="note" rows="1" placeholder="notes, weak spots, page refs">${esc(st.n || "")}</textarea></td>
        <td class="hide-sm"><div class="pill-list">${(m[1] || []).map(id => `<a class="chip" href="#/board/${id.split("-")[0]}" title="${esc(LINE[id] ? LINE[id].topic : "")}">${id}</a>`).join("") || `<span class="small mute">—</span>`}</div></td>
        <td><select class="st" data-act="s" data-s="${st.s}">${[0, 1, 2, 3].map(k => `<option value="${k}" ${k === st.s ? "selected" : ""}>${stName(k)}</option>`).join("")}</select></td>
        ${c.content ? `<td class="quiz small">…</td><td>${m[2] && m[2].gap ? "" : `<a class="btnlike sm" href="${c.reviewer ? `#/r/${encodeURIComponent(c.code)}?m=${i + 1}` : `#/c/${encodeURIComponent(c.code)}/m/${i + 1}`}">Study</a>`}</td>` : ""}
        <td class="hide-sm"><span class="conf">${[1, 2, 3, 4, 5].map(k => `<b data-act="c" data-v="${k}" class="${k <= st.c ? "on" : ""}">★</b>`).join("")}</span></td>
        <td class="hide-sm small mute">${date(st.t)}${st.t ? `<br>${daysAgo(st.t)}d ago` : ""}</td></tr>`;
    });
    h += `</tbody></table></div>`;

    const ids = [...new Set(c.modules.flatMap(m => m[1] || []))];
    if (ids.length) {
      h += `<h2>Board coverage</h2><div class="card"><table><tbody>`;
      for (const id of ids) { const Ln = LINE[id]; if (!Ln) continue; const r = lineReady(id);
        h += `<tr class="line"><td>${id}</td><td>${esc(Ln.topic)}<div class="small mute">${esc(Ln.subj.name)} · ${esc(Ln.tc.name)}</div></td>
          <td style="width:80px">${Ln.items} items</td><td style="width:150px">${bar(r, tone(pct(r)))}<span class="small">${pct(r)}%</span></td></tr>`; }
      h += `</tbody></table></div>`;
    }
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

  function viewBoard(focus) {
    let h = `<h1>ECELE board map</h1><p class="mute">PRC Board of ECE enhanced TOS (Res. 2022-10). Each subject = 100 items.
      A line's readiness averages every module that covers it. Lines with no module are true gaps.</p>`;
    const rv = P.drills || [];
    if (rv.length) h += `<div class="toolbar"><span class="small mute">Board drills:</span>` + rv.map((r, k) => `<a class="chip rev" href="#/c/drill:${esc(r.content)}">${esc(r.subject)} · ${esc(r.content)}</a><span class="small mute" data-brev="${k}"></span>`).join("") + `</div>`;
    h += `<div class="toolbar">` + T.map(s => `<a class="chip ${s.id === focus ? "rev" : ""}" href="#/board/${s.id}">${s.id} · ${pct(subjReady(s))}%</a>`).join("") + `<a class="chip" href="#/board">all</a></div>`;
    for (const sub of T) {
      if (focus && sub.id !== focus) continue;
      h += `<h2>${esc(sub.name)} <span class="chip">${sub.weight}%</span> <span class="chip">${pct(subjReady(sub))}% ready</span></h2>`;
      for (const tc of sub.courses) {
        const items = tc.lines.reduce((a, l) => a + l[2], 0), got = tc.lines.reduce((a, l) => a + l[2] * lineReady(l[0]), 0);
        h += `<div class="card mb"><div class="row"><h3>${tc.no}.0 ${esc(tc.name)}</h3><span class="small mute">${items} items · ${pct(got / items)}%</span></div><table><tbody>`;
        for (const [id, topic, n] of tc.lines) { const cv = COVER[id] || [], lr = lineReady(id);
          h += `<tr class="line"><td>${id}</td><td>${esc(topic)}<div class="pill-list mt">` +
            (cv.length ? cv.map(x => `<a class="chip" href="${link(x.c)}" title="${esc(x.c.modules[x.i][0])}"><span class="dot s${mod(x.c, x.i).s}"></span>${esc(x.c.code)} M${x.i + 1}</a>`).join("")
              : `<span class="chip gap">no module covers this</span>`) +
            `</div></td><td style="width:70px">${n} items</td><td style="width:140px">${bar(lr, tone(pct(lr)))}<span class="small">${pct(lr)}%</span></td></tr>`; }
        h += `</tbody></table></div>`;
      }
    }
    return h;
  }
  async function fillBoardReviewers() {
    const rv = P.drills || [];
    for (let k = 0; k < rv.length; k++) { const sc = await contentScore(rv[k].content), el = document.querySelector(`[data-brev="${k}"]`);
      if (el && sc) el.innerHTML = fmtScore(sc.total); }
  }

  function viewSettings() {
    const v = themeVars(), sy = Sync.cfg();
    const cr = (a, b) => contrast(v[a], v[b]);
    const checks = [["ink", "bg", 4.5], ["ink", "card", 4.5], ["mute", "card", 4.5], ["acc", "card", 3]]
      .map(([a, b, min]) => ({ a, b, min, r: cr(a, b) })).filter(x => x.r < x.min);
    const st = S.setup;
    return `<h1>Settings</h1>
    <h2>Setup</h2><div class="card row"><span>${esc(P.name)} · Year ${st ? st.year : "?"}, ${esc(termName(st ? st.sem : 1))} · Target exam: ${st && st.target ? esc(st.target) : "not set"}</span>
      <a class="chip rev" href="#/setup">Change</a></div>

    <h2>Appearance</h2><div class="card form">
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
      <label>Lesson font<select data-act="ui" data-k="lessonFont">${[["sans", "Sans-serif"], ["serif", "Serif (LaTeX-like)"]].map(([v, l]) => `<option value="${v}" ${S.ui.lessonFont === v ? "selected" : ""}>${l}</option>`).join("")}</select></label>
      <label>Page width<select data-act="ui" data-k="width">${[["normal", "Normal"], ["wide", "Wide"]].map(([v, l]) => `<option value="${v}" ${S.ui.width === v ? "selected" : ""}>${l}</option>`).join("")}</select></label>
      <label>Math size <input type="range" min="0.9" max="1.6" step="0.05" value="${S.ui.mathScale}" data-act="ui" data-k="mathScale"></label>
      <label><span><input type="checkbox" data-act="ui" data-k="solOpen" ${S.ui.solOpen ? "checked" : ""}> Open solutions automatically after answering</span></label>
      <label>Finals time limit (minutes, 0 = none)<input type="number" min="0" max="600" value="${S.ui.finalMinutes}" data-act="ui" data-k="finalMinutes"></label>
      <label><span><input type="checkbox" data-act="exsh" data-k="items" ${S.ui.examShuffle.items ? "checked" : ""}> Shuffle item order in finals</span>
        <span><input type="checkbox" data-act="exsh" data-k="choices" ${S.ui.examShuffle.choices ? "checked" : ""}> Shuffle choices in finals</span></label>
    </div><p class="small mute">Custom exams have their own options on the Exam page.</p></div>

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
  async function render() {
    applyLook();
    const { parts, q } = route(), seq = ++renderSeq;
    let html, nav = "home", after = null;
    if (!S.setup && parts[0] !== "setup") { html = viewSetup(true); nav = ""; }
    else if (parts[0] === "setup") { html = viewSetup(!S.setup); nav = "settings"; }
    else if (parts[0] === "c") {
      const code = parts[1], c = byCode[code];
      $("#app").innerHTML = `<p class="mute">Loading…</p>`;
      if (parts[2] === "m") html = await study.viewModule(code, +parts[3]);
      else if (parts[2] === "sheet") html = await study.viewSheet(code);
      else if (parts[2] === "final") { await study.startFinal(code, parts[3]); return; }
      else if (c && c.kind === "drill") html = await drillPage(c);
      else { html = viewCourse(code); after = () => fillCourseQuiz(c); }
    }
    else if (parts[0] === "r") { html = viewReviewer(parts[1], q); nav = ""; }
    else if (parts[0] === "run") { html = await study.viewRun(); nav = "exam"; }
    else if (parts[0] === "exam") { html = await study.viewExam(q); nav = "exam"; }
    else if (parts[0] === "misses") { html = await study.viewMisses(q); nav = "misses"; }
    else if (parts[0] === "board") { html = viewBoard(parts[1]); nav = "board"; after = fillBoardReviewers; }
    else if (parts[0] === "settings") { html = viewSettings(); nav = "settings"; }
    else { snapshot(); html = viewHome(); after = fillCardQuiz; }
    if (seq !== renderSeq) return;                 // a newer navigation won
    $("#app").innerHTML = html;
    document.body.classList.toggle("rv", parts[0] === "r");
    document.querySelectorAll("nav a").forEach(a => a.classList.toggle("on", a.dataset.nav === nav));
    renderMath();
    if (after) after();
  }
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
    const back = c.kind === "drill" ? "#/board" : link(c);
    return `<div class="rv-bar"><a href="${back}">← ${esc(c.kind === "drill" ? "Board" : c.code)}</a><b>${esc(c.title)}</b>
      <a class="small" href="${esc(c.reviewer.path)}${hash}" target="_blank" rel="noopener">Open in new tab ↗</a></div>
      <iframe class="rv-frame" src="${esc(c.reviewer.path)}${hash}" title="${esc(c.title)} reviewer"></iframe>`;
  }
  async function drillPage(c) {
    const C = await study.course(c.content); if (!C) return `<p>Content missing.</p>`;
    const sc = Content.score(C, S);
    return `<p class="small"><a href="#/board">← Board</a></p><h1>${esc(C.title)}</h1><p class="mute">${esc(C.subject)} board drill · ${sc.total.right}/${sc.total.done} correct of ${sc.total.all}</p>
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
    else if (act === "import") readFile(el, o => { if (!o.m) return alert("Not a tracker export."); S = norm(o); save(); index(); render(); alert("Imported."); });
    else if (act === "theme-import") readFile(el, o => { if (!o.vars) return alert("Not a theme file."); if (o.base && THEMES[o.base]) S.ui.theme = o.base; S.ui.vars = o.vars; save(); render(); });
    else if (act === "preset-import") readFile(el, o => {
      const r = Validate.validatePreset(o, T), msg = $("#preset-msg");
      if (r.errs.length) { msg.innerHTML = `<div class="banner bad"><b>Preset rejected</b><br>${r.errs.map(esc).join("<br>")}</div>`; return; }
      S.customPresets[o.id] = o; save();
      msg.innerHTML = `<div class="banner"><b>Imported ${esc(o.name)}.</b> Pick it in Setup.${r.warns.length ? "<br>" + r.warns.map(esc).join("<br>") : ""}</div>`;
    });
  });
  document.addEventListener("input", e => { if (e.target.dataset.act === "font") { L.font = +e.target.value; applyLook(); } });

  document.addEventListener("click", async e => {
    const el = e.target.closest("[data-act]"); if (!el || el.tagName === "INPUT" || el.tagName === "SELECT" || el.tagName === "TEXTAREA") return;
    const act = el.dataset.act, c = curCourse(), k = el.dataset.k;
    if (act === "jump") e.preventDefault();
    if (await study.onClick(el, act)) return;
    if (act === "c" && c) { const i = +el.closest("tr").dataset.i, v = +el.dataset.v; setMod(c, i, { c: mod(c, i).c === v ? 0 : v }); render(); }
    else if (act === "unlock" && c) { S.unlock[c.code] = !S.unlock[c.code]; save(); render(); }
    else if (act === "cview") { S.ui.cview = el.dataset.v; save(); render(); }
    else if (act === "setup-save") {
      const t = $("#su-t").value;
      S.setup = { preset: $("#su-p").value, year: +$("#su-y").value, sem: +$("#su-s").value, target: t };
      save(); index(); location.hash = "#/"; render();
    }
    else if (act === "varclear") { delete S.ui.vars[k]; save(); render(); }
    else if (act === "vars-reset") { S.ui.vars = {}; save(); render(); }
    else if (act === "theme-export") download("ecet-theme.json", { base: S.ui.theme, vars: Object.assign({}, themeVars()) });
    else if (act === "home-up" || act === "home-dn") { const i = +k, j = act === "home-up" ? i - 1 : i + 1; [S.ui.home[i], S.ui.home[j]] = [S.ui.home[j], S.ui.home[i]]; save(); render(); }
    else if (act === "export") download("ecet-progress-" + new Date().toISOString().slice(0, 10) + ".json", S);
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

  window.addEventListener("hashchange", () => { render(); scrollTo(0, 0); });
  Sync.init({
    getHub: () => S,
    setHub: o => { S = norm(o); try { localStorage.setItem(LS, JSON.stringify(S)); } catch (e) {} index(); render(); },
    reviewerKeys: () => [...new Set(Object.values(presets()).flatMap(p => [...p.courses, ...(p.drills || [])].filter(c => c.reviewer).map(c => c.reviewer.key)))],
    onStatus: s => { const el = $("#syncst"); if (el) el.textContent = s; const d = $("#syncdot"); if (d) { d.title = "Sync: " + s; d.className = s.startsWith("error") ? "bad" : s.startsWith("synced") ? "ok" : ""; } }
  });
  render();
  if ("serviceWorker" in navigator && location.protocol.startsWith("http")) navigator.serviceWorker.register("sw.js").catch(() => {});
})();
