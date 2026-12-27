#!/usr/bin/env node
// Build a standalone reviewer (same look and features as reviewers/comm2) from content/<slug>/course.js.
//   node tools/courses/make_reviewer.js circuits1
// Output: reviewers/<slug>/index.html, one self-contained file: math pre-rendered with KaTeX, figures inlined.
// Its progress is saved under localStorage "<slug>-tracker-v1"; the hub reads it (content.legacy).
const fs = require("fs"), path = require("path");
const katex = require(path.join(__dirname, "..", "node_modules", "katex"));
const ROOT = path.join(__dirname, "..", "..");
const slug = process.argv[2];
if (!slug) { console.error("usage: make_reviewer.js <slug>"); process.exit(1); }

global.window = {};
require(path.join(ROOT, "content", slug, "course.js"));
const C = window.CONTENT[slug];
const TPL = fs.readFileSync(path.join(ROOT, "reviewers", "comm2", "index.html"), "utf8");
const MACROS = { "\\U": "\\,\\mathrm{#1}", "\\pll": "\\mathbin{\\|}", "\\ans": "{\\color{#2f6fd0}{#1}}", "\\ok": "\\checkmark" };

// ---------- pre-render math and inline figures ----------
function tex(s) {
  if (!s) return s;
  const r = (src, display) => { try { return katex.renderToString(src, { displayMode: display, throwOnError: false, macros: Object.assign({}, MACROS) }); }
    catch (e) { return src; } };
  return String(s)
    .replace(/\\\[([\s\S]+?)\\\]/g, (_, t) => r(t, true))
    .replace(/\\\(([\s\S]+?)\\\)/g, (_, t) => r(t, false));
}
function figs(s) {
  return String(s || "").replace(/src="(content\/[^"]+\.svg)"/g, (_, p) => {
    const f = path.join(ROOT, p);
    return fs.existsSync(f) ? `src="data:image/svg+xml;base64,${fs.readFileSync(f).toString("base64")}"` : `src="${p}"`;
  });
}
const html = s => tex(figs(s));
const kind = it => (it.tag === "concept" ? "c" : "n");
const item = (it, lab, withM) => Object.assign({ key: it.id, lab: String(lab), q: html(it.q), ch: it.ch.map(html), cor: it.cor, sol: html(it.sol), kind: kind(it) }, { m: it.n });

const goals = M => M.goals && M.goals.length
  ? `<div class="box box-tip"><div class="box-title">Study guide: you must be able to</div><div class="box-body"><ul>${M.goals.map(g => `<li>${html(g)}</li>`).join("")}</ul></div></div>` : "";
const DATA = {
  modules: C.modules.map(M => ({
    m: M.n, title: M.title, short: M.short || M.title,
    lesson: goals(M) + (M.ref ? `<p class="mini">Reference: ${M.ref}</p>` : "") + html(M.lesson),
    formulas: html(M.formulas || ""),
    quiz: M.items.filter(it => it.type === "mcq").map((it, i) => item(it, i + 1))
  })),
  finals: C.finals.map(F => ({ id: F.id.toLowerCase(), items: F.items.filter(it => it.type === "mcq").map((it, i) => item(it, i + 1)) }))
};
const nMod = DATA.modules.length;

// ---------- fill the template ----------
const i = TPL.indexOf("const DATA = ") + "const DATA = ".length;
const end = i + (() => { let d = 0, k = i, inStr = false, esc = false;      // find end of the JSON literal
  for (; k < TPL.length; k++) { const c = TPL[k];
    if (inStr) { if (esc) esc = false; else if (c === "\\") esc = true; else if (c === '"') inStr = false; continue; }
    if (c === '"') inStr = true; else if (c === "{" || c === "[") d++; else if (c === "}" || c === "]") { d--; if (!d) break; } }
  return k + 1 - i; })();
let out = TPL.slice(0, i) + JSON.stringify(DATA) + TPL.slice(end);

const title = C.title, sub = (C.subtitle || C.code) + " · tracker, reviewer &amp; study guide";
const plan = C.plan || chunk(DATA.modules);
function chunk(mods) {           // default study plan: blocks of 2–3 modules
  const out = [], size = mods.length > 8 ? 3 : 2;
  for (let k = 0; k < mods.length; k += size) {
    const g = mods.slice(k, k + size);
    out.push([`Block ${out.length + 1} · M${g[0].m}–M${g[g.length - 1].m}`, g.map(m => m.short).join("; ") + ". About " + (g.length * 0.75).toFixed(1).replace(".0", "") + " h."]);
  }
  out.push(["Finish", "Final Set A cold, review misses, then Sets B and C on later days."]);
  return out;
}
const rep = (a, b, all) => { if (!out.includes(a)) { console.error("template string not found:", a.slice(0, 60)); process.exit(1); }
  out = all ? out.split(a).join(b) : out.replace(a, b); };

out = out.replace("</head>", '<style>ul.where{margin:2px 0 12px;padding-left:24px}ul.where li{margin:2px 0}.katex-display{margin:.8em 0}.lb-pre{background:#1f2430;color:#e8eaf0;border-radius:6px;padding:10px 12px;font:13px/1.5 ui-monospace,Menlo,Consolas,monospace;overflow:auto;white-space:pre;margin:8px 0}p code,li code,td code,.qtext code,.opt code{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.9em;background:rgba(127,127,127,.16);border-radius:4px;padding:0 4px}</style>\n</head>');
rep("<title>Communication 2 Tracker</title>", `<title>${title} Tracker</title>`);
out = out.replace(/<meta name="claude:search" content="[^"]*">/, `<meta name="description" content="${title} reviewer: lessons, quizzes, three final sets, formula sheet, missed-items review.">`);
rep('const LS_KEY = "comm2-tracker-v1";', `const LS_KEY = "${slug}-tracker-v1";`);
const FNn = DATA.finals.length ? DATA.finals[0].items.length : 100;
rep("const QN = 20, FN = 100, MASTER = 16, FMASTER = 80;", `const QN = 20, FN = ${FNn}, MASTER = 16, FMASTER = ${Math.round(FNn * 0.8)};`);
rep('<div class="brand">Communication 2</div><div class="sub">Modulation &amp; Coding Techniques · tracker, reviewer &amp; study guide</div>',
    `<div class="brand">${title}</div><div class="sub">${sub}</div>`);
out = out.replace(/const PLAN = \[[\s\S]*?\n\];/, "const PLAN = " + JSON.stringify(plan) + ";");
rep("10*QN", "MOD.length*QN", true);
rep("Module ${n} of 10", "Module ${n} of ${MOD.length}", true);
rep("for (let m=1;m<=10;m++)", "for (let m=1;m<=MOD.length;m++)", true);
rep("+mm[1]<=10)", "+mm[1]<=MOD.length)");
rep("${n<10?`<a href=\"#m${n+1}\">", "${n<MOD.length?`<a href=\"#m${n+1}\">");
rep("Thirteen items from each module, shuffled.", "Items from every module, shuffled.");
rep("<h1>Communication 2 — Modulation &amp; Coding Techniques</h1>", `<h1>${title}${C.subtitle ? " — " + C.subtitle : ""}</h1>`);
out = out.replace(/Reviewer, study guide and progress tracker for Communication 2, Modules 1–10: [^.]*\./,
  `Reviewer, study guide and progress tracker for ${title}, Modules 1–${nMod}: ${C.blurb || DATA.modules.map(m => m.short).join(", ")}.`);
rep('app:"comm2"', `app:"${slug}"`, true);
rep('x.app !== "comm2"', `x.app !== "${slug}"`, true);
rep('"comm2-progress-"', `"${slug}-progress-"`, true);
rep("a Communication 2 progress file", `a ${title} progress file`, true);
out = out.replace(/three sets of 100 items \(10 per module, shuffled\)/g, `three sets of ${FNn} items (about ${Math.round(FNn / nMod)} per module, shuffled)`)
  .replace(/Three 100-item final/g, `Three ${FNn}-item final`).replace(/All modules · 100 items/g, `All modules · ${FNn} items`)
  .split("${FMASTER}/100").join("${FMASTER}/${FN}");
out = out.replace(/Communication 2/g, title).replace(/#m10"/g, `#m${nMod}"`);
if (/Comm(unication)? ?2|comm2/.test(out.replace(/data:[^"]+/g, ""))) console.warn("! leftover Comm 2 text — check the output");

// ---------- labs (hands-on courses): content/<slug>/labs.json → labs.js with rendered math ----------
const LJ = path.join(ROOT, "content", slug, "labs.json");
out = out.replace(/<script src="[^"]*labs\.js[^"]*"><\/script>/g, "");
if (fs.existsSync(LJ)) {
  const L = JSON.parse(fs.readFileSync(LJ, "utf8")), h = html, ver = (out.match(/final-bar\.js\?v=([\d.]+)/) || [])[1];
  for (const l of L.labs) { l.title = h(l.title); l.goal = h(l.goal); l.hand = h(l.hand); l.more = h(l.more); l.steps = l.steps.map(h); l.fixes = l.fixes.map(f => f.map(h));
    for (const c of l.checks) { c.q = h(c.q); c.why = h(c.why); c.hint = h(c.hint); if (c.ch) c.ch = c.ch.map(h); if (c.exp) c.exp = h(c.exp); } if (l.code) l.code.intro = h(l.code.intro); }
  if (JSON.stringify(L).includes("katex-error")) throw new Error("labs: a formula does not render");
  fs.writeFileSync(path.join(ROOT, "content", slug, "labs.js"), `window.LABS = ${JSON.stringify(L.labs)}; window.LABS.setup = ${JSON.stringify(h(L.setup || ""))};\n`);
  out = out.replace("</body>", `<script src="../../content/${slug}/labs.js?v=${ver}"></script><script src="../../assets/labs.js?v=${ver}"></script>\n</body>`);
  console.log("labs:", L.labs.length, "checks:", L.labs.reduce((a, l) => a + l.checks.length, 0));
}

const dir = path.join(ROOT, "reviewers", slug);
fs.mkdirSync(dir, { recursive: true });
fs.writeFileSync(path.join(dir, "index.html"), out);
const n = DATA.modules.reduce((a, m) => a + m.quiz.length, 0) + DATA.finals.reduce((a, f) => a + f.items.length, 0);
console.log(`reviewers/${slug}/index.html: ${nMod} modules, ${n} items, ${(out.length / 1024 / 1024).toFixed(1)} MB`);
