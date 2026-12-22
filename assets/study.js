// Study views: lessons, module quizzes, formula sheet, finals, custom exams, missed items.
// Registered by app.js through window.Study(api).
window.Study = function (api) {
  "use strict";
  const { esc, $ } = api;
  const LETTERS = "ABCDEFGH";
  const S = () => api.S();

  // ───────── helpers ─────────
  const ans = (slug, id) => ((S().q[slug] || {})[id]);
  const setAns = (slug, id, v) => { (S().q[slug] ||= {})[id] = Object.assign({ t: Date.now() }, v); api.save(); };
  const pctStr = (r, d) => d ? Math.round(100 * r / d) + "%" : "—";
  const shuffle = (a, rnd = Math.random) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const fmtTime = s => { s = Math.max(0, Math.round(s)); const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return (h ? h + ":" : "") + String(m).padStart(h ? 2 : 1, "0") + ":" + String(x).padStart(2, "0"); };
  const figHtml = it => it.fig ? `<div class="fig"><img src="${it.fig}" alt="figure" ${it.figw ? `style="max-width:${it.figw}px"` : ""}></div>` : "";
  const tagChip = it => it.tag ? `<span class="chip">${esc(it.tag)}</span>` : "";
  const openSol = () => S().ui.solOpen ? "open" : "";

  async function course(slug) {
    const C = await Content.load(slug); if (!C) return null;
    if (Content.migrate(C, S())) api.save(true);
    return C;
  }
  const courseOf = code => api.byCode(code);

  // ───────── one quiz item (practice mode: instant feedback) ─────────
  function itemCard(C, it, label) {
    const a = ans(C.slug, it.id), done = a && a.ok != null, st = done ? (a.ok ? "right" : "wrong") : "";
    let h = `<div class="q ${st}" data-slug="${C.slug}" data-id="${esc(it.id)}"><div class="qhead"><b>${esc(label)}.</b>${tagChip(it)}
      ${done ? `<span class="qst ${st}">${a.ok ? "correct" : "wrong"}</span><button class="link" data-act="q-retry">retry</button>` : ""}</div>
      <div class="qq">${it.q}</div>${figHtml(it)}`;
    if (it.type === "mcq") {
      h += `<div class="ch">` + it.ch.map((c, i) => {
        let cls = ""; if (done) { if (i === it.cor) cls = "cor"; else if (a.p === i) cls = "bad"; }
        return `<button class="opt ${cls}" data-act="q-pick" data-i="${i}" ${done ? "disabled" : ""}><span class="let">${LETTERS[i]}</span><span>${c}</span></button>`;
      }).join("") + `</div>`;
    } else {
      if (it.type === "id") h += `<div class="idrow"><input data-act="q-type" placeholder="your answer" value="${esc(a && a.p || "")}"></div>`;
      h += done ? "" : `<div class="toolbar"><button data-act="q-reveal">Show answer</button></div>`;
      if (a && a.rev && !done) h += `<div class="ans-box">${it.a ? `<b>Answer:</b> ${it.a}` : ""}</div>
        <div class="toolbar"><span class="small mute">Did you get it?</span><button data-act="q-self" data-v="1">✓ Right</button><button data-act="q-self" data-v="0">✗ Wrong</button></div>`;
      if (done && it.a) h += `<div class="ans-box"><b>Answer:</b> ${it.a}</div>`;
    }
    if (done || (a && a.rev)) h += `<details class="sol" ${openSol()}><summary>Solution</summary><div>${it.sol || "<i>No solution written.</i>"}</div></details>`;
    return h + `</div>`;
  }

  // ───────── course: study tab ─────────
  async function studyBlock(c) {
    const C = await course(c.content); if (!C) return `<div class="banner bad">Content file missing: content/${esc(c.content)}/course.js</div>`;
    const sc = Content.score(C, S());
    let h = `<div class="toolbar">${c.reviewer ? `<a class="btnlike pri" href="#/c/${encodeURIComponent(c.code)}">Open reviewer</a>` : ""}<a class="btnlike" href="#/c/${encodeURIComponent(c.code)}/sheet">Formula sheet</a>`;
    C.finals.forEach(f => { const best = (S().fin[C.slug] || {})[f.id]; const b = best && best.length ? Math.max(...best.map(x => x.score)) : null;
      h += `<a class="btnlike" href="#/c/${encodeURIComponent(c.code)}/final/${f.id}">Final ${f.id} <span class="small mute">${f.items.length} items${b !== null ? ` · best ${b}%` : ""}</span></a>`; });
    h += `<a class="btnlike" href="#/exam?c=${encodeURIComponent(c.code)}">Custom exam…</a><a class="btnlike" href="#/misses?c=${encodeURIComponent(c.code)}">Missed items</a></div>
      <p class="small mute">Overall quiz: ${pctStr(sc.total.right, sc.total.done)} (${sc.total.right}/${sc.total.done} answered of ${sc.total.all} module items)${C.ref ? " · Ref: " + esc(C.ref) : ""}</p>`;
    return h;
  }

  // ───────── module page ─────────
  async function viewModule(code, n) {
    const c = courseOf(code); if (!c || !c.content) return `<p>No content for this course.</p>`;
    const C = await course(c.content); if (!C) return `<p>Content missing.</p>`;
    const k = C.modules.findIndex(m => m.n === n), M = C.modules[k]; if (!M) return `<p>No module ${n}.</p>`;
    const b = Content.score(C, S()).byMod[n] || { done: 0, right: 0 };
    const prev = C.modules[k - 1], next = C.modules[k + 1], base = `#/c/${encodeURIComponent(code)}`;
    const st = api.mod(c, k);
    let h = `<p class="small"><a href="${base}">← ${esc(c.code)}</a></p>
      <div class="row"><h1>M${n}. ${esc(M.title)}</h1>
      <select class="st" data-act="mstat" data-i="${k}" data-s="${st.s}">${[0, 1, 2, 3].map(x => `<option value="${x}" ${x === st.s ? "selected" : ""}>${api.stName(x)}</option>`).join("")}</select></div>
      <p class="mute small">${esc(C.title)}${M.ref ? " · " + esc(M.ref) : ""} · Quiz ${pctStr(b.right, b.done)} (${b.done}/${M.items.length} answered)</p>
      <div class="tabs"><a href="#lesson" data-act="jump" data-to="lesson">Lesson</a>${M.formulas ? `<a data-act="jump" data-to="formulas" href="#formulas">Formulas</a>` : ""}<a data-act="jump" data-to="quiz" href="#quiz">Quiz (${M.items.length})</a></div>`;
    if (M.goals && M.goals.length) h += `<div class="card goals"><b>You should be able to</b><ul>${M.goals.map(g => `<li>${g}</li>`).join("")}</ul></div>`;
    h += `<article class="lesson card" id="lesson">${M.lesson || "<p class='mute'>No lesson text yet.</p>"}</article>`;
    if (M.formulas) h += `<h2 id="formulas">Formulas</h2><div class="lesson card">${M.formulas}</div>`;
    h += `<div class="row" id="quiz"><h2>Quiz</h2><span><button data-act="mod-reset" data-slug="${C.slug}" data-n="${n}">Reset this quiz</button></span></div>
      ${M.items.map((it, i) => itemCard(C, it, String(i + 1))).join("")}
      <div class="row navrow">${prev ? `<a class="btnlike" href="${base}/m/${prev.n}">← M${prev.n}. ${esc(prev.short || prev.title)}</a>` : "<span></span>"}
      ${next ? `<a class="btnlike" href="${base}/m/${next.n}">M${next.n}. ${esc(next.short || next.title)} →</a>` : ""}</div>`;
    return h;
  }

  async function viewSheet(code) {
    const c = courseOf(code), C = c && c.content && await course(c.content); if (!C) return `<p>No content.</p>`;
    let body = C.sheet || C.modules.filter(m => m.formulas).map(m => `<h3>M${m.n}. ${esc(m.title)}</h3>${m.formulas}`).join("");
    return `<p class="small"><a href="#/c/${encodeURIComponent(code)}">← ${esc(code)}</a></p><div class="row"><h1>Formula sheet · ${esc(C.title)}</h1><button data-act="print">Print</button></div>
      <div class="lesson card sheet">${body || "<p class='mute'>No formula sheet yet.</p>"}</div>`;
  }

  // ───────── exams (finals + custom) ─────────
  // run = { kind, title, back, items: [[slug, id]], perm: {key: [order]}, ans: {key: i}, start, limit (s), done, result }
  const key = (slug, id) => slug + "|" + id;

  async function startFinal(code, set) {
    const c = courseOf(code), C = await course(c.content), F = C.finals.find(f => f.id === set);
    const sh = S().ui.examShuffle;
    let items = F.items.filter(it => it.type === "mcq").map(it => [C.slug, it.id]);
    if (sh.items) items = shuffle(items);
    newRun({ kind: "final", title: `${c.code} · Final ${set}`, back: `#/c/${encodeURIComponent(code)}`, slug: C.slug, set, items, shuffleCh: sh.choices, limit: (S().ui.finalMinutes || 0) * 60 });
  }
  function newRun(o) {
    const perm = {};
    S().run = Object.assign({ ans: {}, start: Date.now(), done: false }, o, { perm });
    api.save(); location.hash = "#/run";
  }
  async function viewRun() {
    const R = S().run; if (!R) return `<p>No exam in progress. <a href="#/exam">Build one</a>.</p>`;
    const Cs = {}; for (const [slug] of R.items) if (!Cs[slug]) Cs[slug] = await course(slug);
    const it = ([slug, id]) => Content.index(Cs[slug]).byId[id];
    if (R.done) return resultView(R, Cs, it);
    const left = R.limit ? R.limit - (Date.now() - R.start) / 1000 : null;
    if (left !== null && left <= 0) { submitRun(Cs, it); return resultView(S().run, Cs, it); }
    const answered = Object.keys(R.ans).length;
    let h = `<div class="exam-bar"><b>${esc(R.title)}</b><span id="clock" data-start="${R.start}" data-limit="${R.limit || 0}">${left !== null ? fmtTime(left) : fmtTime((Date.now() - R.start) / 1000)}</span>
      <span class="small">${answered}/${R.items.length} answered</span><button class="pri" data-act="run-submit">Submit</button><button data-act="run-quit">Quit</button></div>`;
    R.items.forEach((ref, i) => {
      const q = it(ref); if (!q) return;
      const k = key(...ref), order = permOf(R, k, q.ch.length), pick = R.ans[k];
      h += `<div class="q" data-k="${esc(k)}"><div class="qhead"><b>${i + 1}.</b>${R.kind === "custom" ? `<span class="chip">${esc(Cs[ref[0]].code)} M${q.n}</span>` : ""}</div><div class="qq">${q.q}</div>${figHtml(q)}
        <div class="ch">${order.map((oi, j) => `<button class="opt ${pick === oi ? "picked" : ""}" data-act="run-pick" data-i="${oi}"><span class="let">${LETTERS[j]}</span><span>${q.ch[oi]}</span></button>`).join("")}</div></div>`;
    });
    return h + `<div class="toolbar"><button class="pri" data-act="run-submit">Submit exam</button></div>`;
  }
  function permOf(R, k, n) {
    if (!R.shuffleCh) return [...Array(n).keys()];
    if (!R.perm[k]) { R.perm[k] = shuffle([...Array(n).keys()]); api.save(true); }
    return R.perm[k];
  }
  function submitRun(Cs, it) {
    const R = S().run; if (!R || R.done) return;
    let right = 0; const by = {};
    R.items.forEach(ref => {
      const q = it(ref); if (!q) return;
      const k = key(...ref), p = R.ans[k], ok = p === q.cor;
      const g = `${Cs[ref[0]].code} · M${q.n}`; (by[g] ||= [0, 0])[1]++;
      if (ok) { right++; by[g][0]++; }
      if (p !== undefined) setAns(ref[0], ref[1], { p, ok: ok ? 1 : 0 });
    });
    const secs = Math.round((Date.now() - R.start) / 1000), score = Math.round(100 * right / R.items.length);
    R.done = true; R.result = { right, total: R.items.length, score, by, secs };
    const rec = { at: Date.now(), title: R.title, score, right, total: R.items.length, secs };
    if (R.kind === "final") ((S().fin[R.slug] ||= {})[R.set] ||= []).push(rec);
    else S().exams.push(rec);
    api.save();
    setTimeout(() => window.aliveCelebrate && window.aliveCelebrate(`${R.title} finished — ${right}/${R.items.length} (${score}%)`, true), 400);
  }
  function resultView(R, Cs, it) {
    const r = R.result;
    let h = `<p class="small"><a href="${R.back || "#/"}">← Back</a></p><h1>${esc(R.title)} — ${r.score}%</h1>
      <p class="mute">${r.right}/${r.total} correct · ${fmtTime(r.secs)} · ${r.score >= 70 ? `<span class="pass y">passing (70%)</span>` : `<span class="pass n">below 70%</span>`}</p>
      <div class="card"><table><thead><tr><th>Topic</th><th>Score</th><th></th></tr></thead><tbody>` +
      Object.entries(r.by).map(([g, [a, b]]) => `<tr><td>${esc(g)}</td><td>${a}/${b}</td><td style="width:160px">${api.bar(a / b, api.tone(Math.round(100 * a / b)))}</td></tr>`).join("") +
      `</tbody></table></div><div class="toolbar"><button data-act="run-again">Retake</button><a class="btnlike" href="#/misses">Review all misses</a></div><h2>Review</h2>`;
    R.items.forEach((ref, i) => {
      const q = it(ref); if (!q) return; const p = R.ans[key(...ref)], ok = p === q.cor;
      h += `<div class="q ${ok ? "right" : "wrong"}"><div class="qhead"><b>${i + 1}.</b><span class="qst ${ok ? "right" : "wrong"}">${ok ? "correct" : p === undefined ? "blank" : "wrong"}</span></div>
        <div class="qq">${q.q}</div>${figHtml(q)}<div class="ch">${q.ch.map((c, j) => `<div class="opt ${j === q.cor ? "cor" : j === p ? "bad" : ""}"><span class="let">${LETTERS[j]}</span><span>${c}</span></div>`).join("")}</div>
        ${R.kind === "final" || R.kind === "custom" ? "" : `<details class="sol" ${ok ? "" : "open"}><summary>Solution</summary><div>${q.sol || ""}</div></details>`}</div>`;
    });
    return h;
  }

  // ───────── custom exam builder ─────────
  function allContentCourses() {
    const P = api.P(), list = P.courses.filter(c => c.content).map(c => ({ code: c.code, title: c.title, slug: c.content }));
    for (const d of P.drills || []) list.push({ code: (d.subject || "") + " drill", title: d.content, slug: d.content, drill: true });
    return list;
  }
  async function viewExam(q) {
    const list = allContentCourses(), pre = q.get("c"), cfg = S().ui.examCfg;
    let h = `<h1>Build an exam</h1><p class="mute">Pick courses and modules, set the size and rules. Choices and order can be shuffled. Only multiple-choice items are used.</p>
      <div class="card form">`;
    for (const x of list) {
      const C = await course(x.slug); if (!C) continue;
      const on = pre ? pre === x.code : (cfg.courses || []).includes(x.slug);
      h += `<details class="pick" ${on ? "open" : ""}><summary><label><input type="checkbox" data-ex="course" value="${x.slug}" ${on ? "checked" : ""}> <b>${esc(C.code)}</b> ${esc(C.title)}</label></summary>
        <div class="mods">${C.modules.map(m => `<label class="small"><input type="checkbox" data-ex="mod" data-slug="${x.slug}" value="${m.n}" ${on ? "checked" : ""}> M${m.n}. ${esc(m.short || m.title)} <span class="mute" data-excount="${x.slug}:${m.n}"></span></label>`).join("")}</div></details>`;
    }
    h += `<div class="two">
      <label>Number of items<input type="number" min="1" max="500" id="ex-n" value="${cfg.n || 50}"></label>
      <label>Time limit (minutes, 0 = none)<input type="number" min="0" max="600" id="ex-t" value="${cfg.t ?? 60}"></label>
      <label>Item pool<select id="ex-pool">${[["quiz", "Module quizzes"], ["finals", "Finals sets"], ["both", "Both"]].map(([v, l]) => `<option value="${v}" ${cfg.pool === v ? "selected" : ""}>${l}</option>`).join("")}</select></label>
      <label>Which items<select id="ex-which">${[["all", "All"], ["new", "Never answered"], ["miss", "Ones I missed"], ["newmiss", "Never answered + missed"]].map(([v, l]) => `<option value="${v}" ${cfg.which === v ? "selected" : ""}>${l}</option>`).join("")}</select></label>
      <label><span><input type="checkbox" id="ex-si" ${cfg.si !== false ? "checked" : ""}> Shuffle item order</span></label>
      <label><span><input type="checkbox" id="ex-sc" ${cfg.sc ? "checked" : ""}> Shuffle choices</span></label>
      <label><span><input type="checkbox" id="ex-bal" ${cfg.bal !== false ? "checked" : ""}> Spread evenly across modules</span></label>
      </div><p id="ex-hint" class="small"></p><div><button class="pri" data-act="ex-start">Start exam</button> <span id="ex-msg" class="small"></span></div></div>`;
    setTimeout(examHint, 0);
    if (S().exams.length) h += `<h2>History</h2><div class="card"><table><tbody>${S().exams.slice(-15).reverse().map(e => `<tr><td>${new Date(e.at).toLocaleString()}</td><td>${esc(e.title)}</td><td>${e.right}/${e.total}</td><td><b>${e.score}%</b></td><td>${fmtTime(e.secs)}</td></tr>`).join("")}</tbody></table></div>`;
    return h;
  }
  // Item filter shared by the builder and the module-count hint.
  function itemFilter(slug, which) {
    return it => it.type === "mcq" && (() => { const a = ans(slug, it.id);
      return which === "all" || (which === "new" && !a) || (which === "miss" && a && a.ok === 0) || (which === "newmiss" && (!a || a.ok === 0)); })();
  }
  // Usable items per module, for the current pool and filter.
  async function moduleCounts(slug, pool, which) {
    const C = await course(slug), ok = itemFilter(slug, which), cnt = {};
    C.modules.forEach(m => { cnt[m.n] = 0; });
    if (pool !== "finals") C.modules.forEach(m => { cnt[m.n] += m.items.filter(ok).length; });
    if (pool !== "quiz") C.finals.forEach(f => f.items.filter(ok).forEach(it => { if (it.n in cnt) cnt[it.n]++; }));
    return cnt;
  }
  // Live hint: the fewest modules that can supply the requested number of items.
  let hintSeq = 0;
  async function examHint() {
    const out = document.getElementById("ex-hint"); if (!out) return;
    const seq = ++hintSeq, n = Math.max(1, +$("#ex-n").value || 0), pool = $("#ex-pool").value, which = $("#ex-which").value;
    const slugs = [...document.querySelectorAll('[data-ex="course"]:checked')].map(x => x.value);
    const all = [], chosen = [], rest = [];
    for (const slug of [...new Set(slugs.concat([...document.querySelectorAll('[data-ex="mod"]:checked')].map(x => x.dataset.slug)))]) {
      const cnt = await moduleCounts(slug, pool, which); if (seq !== hintSeq) return;
      for (const [m, k] of Object.entries(cnt)) {
        const span = document.querySelector(`[data-excount="${slug}:${m}"]`); if (span) span.textContent = `(${k})`;
        all.push(k);
        if (document.querySelector(`[data-ex="mod"][data-slug="${slug}"][value="${m}"]`)?.checked) chosen.push(k); else rest.push(k);
      }
    }
    if (!all.length) { out.textContent = " Tick a course to see how many modules this exam needs."; out.className = "small mute"; return; }
    const need = (arr) => { let sum = 0, k = 0; for (const v of [...arr].sort((a, b) => b - a)) { if (sum >= n) break; sum += v; k++; } return sum >= n ? k : null; };
    const kAll = need(all), have = chosen.reduce((a, b) => a + b, 0), totalAll = all.reduce((a, b) => a + b, 0);
    const avg = Math.round(totalAll / all.length);
    let msg, warn = false;
    if (kAll === null) { msg = ` Not enough items: all ${all.length} modules of the ticked courses have only ${totalAll}. Lower the number to ${totalAll} or tick another course.`; warn = true; }
    else {
      msg = ` ${n} items need at least ${kAll} module${kAll > 1 ? "s" : ""} (about ${avg} usable items per module). Selected: ${chosen.length} module${chosen.length === 1 ? "" : "s"}, ${have} items`;
      if (have < n) {
        let sum = have, more = 0; for (const v of [...rest].sort((a, b) => b - a)) { if (sum >= n) break; sum += v; more++; }
        msg += ` — not enough: tick at least ${more} more module${more === 1 ? "" : "s"} or lower the number to ${have}.`; warn = true;
      }
      else msg += " — enough.";
    }
    out.textContent = msg; out.className = "small " + (warn ? "warn" : "mute");
  }
  async function buildExam() {
    const pool = $("#ex-pool").value, which = $("#ex-which").value, n = Math.max(1, +$("#ex-n").value || 50);
    const cfg = { courses: [...document.querySelectorAll('[data-ex="course"]:checked')].map(x => x.value), n, t: +$("#ex-t").value || 0, pool, which,
      si: $("#ex-si").checked, sc: $("#ex-sc").checked, bal: $("#ex-bal").checked };
    S().ui.examCfg = cfg;
    const groups = [];
    for (const slug of cfg.courses) {
      const C = await course(slug), mods = new Set([...document.querySelectorAll(`[data-ex="mod"][data-slug="${slug}"]:checked`)].map(x => +x.value));
      const okIt = itemFilter(slug, which), pick = it => mods.has(it.n) && okIt(it);
      const byN = {};
      if (pool !== "finals") C.modules.forEach(m => m.items.filter(pick).forEach(it => (byN[it.n] ||= []).push([slug, it.id])));
      if (pool !== "quiz") C.finals.forEach(f => f.items.filter(pick).forEach(it => (byN[it.n] ||= []).push([slug, it.id])));
      const modLists = shuffle(Object.values(byN).map(g => shuffle(g)).filter(g => g.length));
      if (modLists.length) groups.push(modLists);                            // one entry per course: its modules' item lists
    }
    let items = [];
    if (cfg.bal) {
      // Spread evenly: take turns between courses (in random order), and within each course
      // take turns between its modules, so a small exam still draws from every ticked course.
      const courses = shuffle(groups).map(mods => ({ mods, next: 0 }));
      let left = courses.length;
      while (items.length < n && left) {
        left = 0;
        for (const c of shuffle(courses)) {
          if (items.length >= n) break;
          for (let k = 0; k < c.mods.length; k++) {
            const g = c.mods[(c.next + k) % c.mods.length];
            if (g.length) { items.push(g.pop()); c.next = (c.next + k + 1) % c.mods.length; break; }
          }
          if (c.mods.some(g => g.length)) left++;
        }
      }
    }
    else items = shuffle(groups.flat(2)).slice(0, n);
    if (!items.length) { $("#ex-msg").textContent = "No items match. Pick more modules or change 'Which items'."; return; }
    if (cfg.si) items = shuffle(items); else items.sort();
    api.save(true);
    newRun({ kind: "custom", title: `Custom exam · ${items.length} items`, back: "#/exam", items, shuffleCh: cfg.sc, limit: cfg.t * 60, cfg });
  }

  // ───────── missed items ─────────
  async function viewMisses(q) {
    const only = q.get("c"), list = allContentCourses().filter(x => !only || x.code === only);
    let h = `<h1>Missed items</h1><p class="mute">Every item you got wrong, newest first. Retry them here; a right answer clears it.</p>
      <div class="toolbar">${only ? `<a class="chip" href="#/misses">all courses</a>` : ""}<a class="btnlike" href="#/exam">Exam from misses…</a></div>`;
    let total = 0;
    for (const x of list) {
      const Q = S().q[x.slug]; if (!Q) continue;
      const C = await course(x.slug), { byId } = Content.index(C);
      const miss = Object.entries(Q).filter(([id, a]) => a.ok === 0 && byId[id]).sort((a, b) => b[1].t - a[1].t);
      if (!miss.length) continue; total += miss.length;
      h += `<h2>${esc(C.code)} · ${esc(C.title)} <span class="chip">${miss.length}</span></h2>` + miss.map(([id]) => itemCard(C, byId[id], `M${byId[id].n}`)).join("");
    }
    return h + (total ? "" : `<div class="card mute">No misses. Nice.</div>`);
  }

  // ───────── events ─────────
  async function onClick(el, act) {
    const card = el.closest(".q");
    if (act === "q-pick" || act === "q-retry" || act === "q-reveal" || act === "q-self") {
      const slug = card.dataset.slug, id = card.dataset.id, C = await course(slug), it = Content.index(C).byId[id];
      if (act === "q-pick") { const p = +el.dataset.i; setAns(slug, id, { p, ok: p === it.cor ? 1 : 0 }); }
      if (act === "q-retry") { delete S().q[slug][id]; api.save(); }
      if (act === "q-reveal") { const a = ans(slug, id) || {}; const inp = card.querySelector('[data-act="q-type"]'); setAns(slug, id, { p: inp ? inp.value : a.p, rev: 1 }); }
      if (act === "q-self") { const a = ans(slug, id) || {}; setAns(slug, id, { p: a.p, ok: +el.dataset.v }); }
      card.outerHTML = itemCard(C, it, card.querySelector(".qhead b").textContent.replace(".", ""));
      api.math(); return true;
    }
    if (act === "mod-reset" && confirm("Clear your answers for this module's quiz?")) {
      const C = await course(el.dataset.slug), M = C.modules.find(m => m.n === +el.dataset.n);
      M.items.forEach(it => delete (S().q[C.slug] || {})[it.id]); api.save(); api.render(); return true;
    }
    if (act === "run-pick") {
      const R = S().run, k = card.dataset.k, i = +el.dataset.i;
      if (R.ans[k] === i) delete R.ans[k]; else R.ans[k] = i;
      card.querySelectorAll(".opt").forEach(b => b.classList.toggle("picked", +b.dataset.i === R.ans[k]));
      api.save(true); const c = document.querySelector(".exam-bar .small"); if (c) c.textContent = `${Object.keys(R.ans).length}/${R.items.length} answered`;
      return true;
    }
    if (act === "run-submit") {
      const R = S().run, blank = R.items.length - Object.keys(R.ans).length;
      if (blank && !confirm(`${blank} item(s) blank. Submit anyway?`)) return true;
      const Cs = {}; for (const [slug] of R.items) Cs[slug] = await course(slug);
      submitRun(Cs, ([s, id]) => Content.index(Cs[s]).byId[id]); api.render(); scrollTo(0, 0); return true;
    }
    if (act === "run-quit" && confirm("Quit this exam? Answers are discarded.")) { const b = S().run.back; S().run = null; api.save(); location.hash = b || "#/"; return true; }
    if (act === "run-again") { const R = S().run; newRun({ kind: R.kind, title: R.title, back: R.back, slug: R.slug, set: R.set, items: R.cfg && R.cfg.si !== false ? shuffle(R.items) : R.items, shuffleCh: R.shuffleCh, limit: R.limit, cfg: R.cfg }); return true; }
    if (act === "ex-start") { await buildExam(); return true; }
    if (act === "print") { window.print(); return true; }
    if (act === "jump") { const t = document.getElementById(el.dataset.to); if (t) t.scrollIntoView({ behavior: "smooth" }); return true; }
    return false;
  }
  function onChange(el) {
    if (el.dataset.act === "q-type") { const c = el.closest(".q"); const a = ans(c.dataset.slug, c.dataset.id) || {}; setAns(c.dataset.slug, c.dataset.id, Object.assign({}, a, { p: el.value })); return true; }
    if (el.dataset.ex === "course") { el.closest("details").querySelectorAll('[data-ex="mod"]').forEach(x => x.checked = el.checked); if (el.checked) el.closest("details").open = true; examHint(); return true; }
    if (el.dataset.ex === "mod" || ["ex-n", "ex-pool", "ex-which"].includes(el.id)) { examHint(); return el.dataset.ex === "mod"; }
    return false;
  }
  document.addEventListener("input", e => { if (e.target.id === "ex-n") examHint(); });
  // exam clock
  setInterval(() => {
    const c = document.getElementById("clock"); if (!c) return;
    const st = +c.dataset.start, lim = +c.dataset.limit, el = (Date.now() - st) / 1000;
    if (lim) { const left = lim - el; c.textContent = fmtTime(left); c.classList.toggle("late", left < 300); if (left <= 0) api.render(); }
    else c.textContent = fmtTime(el);
  }, 1000);

  return { studyBlock, viewModule, viewSheet, viewRun, viewExam, viewMisses, startFinal, onClick, onChange, course };
};
