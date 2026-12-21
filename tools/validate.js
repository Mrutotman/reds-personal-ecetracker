#!/usr/bin/env node
// Validates data/tos.js and every preset in data/presets/. Exit 1 on any error.
// Usage: node tools/validate.js
const fs = require("fs"), path = require("path");
const root = path.join(__dirname, "..");
global.window = {};
require(path.join(root, "data/tos.js"));
const { validateTOS, validatePreset, validateContent } = require(path.join(root, "assets/validate.js"));

let bad = 0;
const t = validateTOS(window.TOS);
t.errs.forEach(e => { console.error("✗", e); bad++; });

const dir = path.join(root, "data/presets");
const html = fs.readFileSync(path.join(root, "index.html"), "utf8");
for (const f of fs.readdirSync(dir).filter(f => f.endsWith(".js"))) {
  require(path.join(dir, f));
  if (!html.includes(`data/presets/${f}`)) { console.error(`✗ ${f}: not loaded in index.html (add a <script> tag)`); bad++; }
}
for (const [key, p] of Object.entries(window.PRESETS || {})) {
  if (key !== p.id) { console.error(`✗ ${key}: registry key must equal preset id "${p.id}"`); bad++; }
  const r = validatePreset(p, window.TOS);
  r.errs.forEach(e => { console.error(`✗ [${key}] ${e}`); bad++; });
  r.warns.forEach(w => console.warn(`! [${key}] ${w}`));
  for (const r of [...p.courses.map(c => c.reviewer), ...(p.drills || []).map(d => d.reviewer)].filter(Boolean))
    if (!fs.existsSync(path.join(root, r.path))) { console.error(`✗ [${key}] ${r.path} missing`); bad++; }
  const slugs = [...p.courses.filter(c => c.content).map(c => c.content), ...(p.drills || []).map(d => d.content)];
  for (const slug of slugs) {
    const f = path.join(root, "content", slug, "course.js");
    if (!fs.existsSync(f)) { console.error(`✗ [${key}] content/${slug}/course.js missing`); bad++; continue; }
    window.CONTENT = window.CONTENT || {};
    require(f);
    const e = validateContent(window.CONTENT[slug]);
    e.slice(0, 20).forEach(x => { console.error(`✗ [${slug}] ${x}`); bad++; });
    const C = window.CONTENT[slug], n = C.modules.reduce((a, m) => a + m.items.length, 0) + C.finals.reduce((a, f) => a + f.items.length, 0);
    console.log(`  · ${slug}: ${C.modules.length} modules, ${n} items`);
  }
  const mods = p.courses.reduce((a, c) => a + c.modules.length, 0);
  console.log(`✓ [${key}] ${p.courses.length} courses, ${mods} modules`);
}
if (bad) { console.error(`\n${bad} error(s)`); process.exit(1); }
console.log("All good.");
