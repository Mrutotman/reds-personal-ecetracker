// Preset + TOS validator. Used by the app (preset import) and by tools/validate.js (CI).
(function (root) {
  function validateTOS(tos) {
    const errs = [], ids = new Set();
    for (const sub of tos) {
      let n = 0;
      for (const c of sub.courses) for (const [id, topic, items] of c.lines) {
        if (ids.has(id)) errs.push(`TOS: duplicate line id ${id}`);
        ids.add(id); n += items;
        if (!topic || !(items > 0)) errs.push(`TOS: bad line ${id}`);
      }
      if (n !== 100) errs.push(`TOS: ${sub.id} has ${n} items, expected 100`);
    }
    return { errs, ids };
  }

  function validatePreset(p, tos) {
    const { ids } = validateTOS(tos), errs = [], warns = [];
    if (!p || typeof p !== "object") return { errs: ["Preset is not an object"], warns };
    for (const f of ["id", "name", "school", "courses"]) if (!p[f]) errs.push(`Missing field: ${f}`);
    if (p.id && !/^[a-z0-9-]+$/.test(p.id)) errs.push(`id "${p.id}" must be lowercase letters, digits, dashes`);
    const codes = new Set(), used = new Set();
    for (const c of p.courses || []) {
      const at = c.code || "(no code)";
      if (!c.code || !c.title) errs.push(`${at}: needs code and title`);
      if (codes.has(c.code)) errs.push(`${at}: duplicate course code`);
      codes.add(c.code);
      if (!(c.y >= 1 && c.y <= 5)) errs.push(`${at}: y (year) must be 1-5`);
      if (![1, 2, 3].includes(c.s)) errs.push(`${at}: s (term) must be 1, 2 or 3`);
      if (!Array.isArray(c.modules)) { errs.push(`${at}: modules must be an array`); continue; }
      c.modules.forEach((m, i) => {
        if (!Array.isArray(m) || !m[0]) errs.push(`${at} M${i + 1}: module must be [title, [ids], flags?]`);
        for (const id of (m && m[1]) || []) { if (!ids.has(id)) errs.push(`${at} M${i + 1}: unknown TOS id ${id}`); used.add(id); }
      });
      if (c.reviewer && (!c.reviewer.path || !c.reviewer.key)) errs.push(`${at}: reviewer needs path and key`);
      if (c.content && !/^[a-z0-9-]+$/.test(c.content)) errs.push(`${at}: content slug must be lowercase letters, digits, dashes`);
    }
    for (const c of p.courses || []) for (const pre of c.pre || [])
      if (!codes.has(pre)) warns.push(`${c.code}: prereq ${pre} is not in this preset`);
    const miss = [...ids].filter(i => !used.has(i));
    if (miss.length) warns.push(`TOS lines no module covers: ${miss.join(", ")}`);
    return { errs, warns };
  }

  // Content file (content/<slug>/course.js) structure check.
  function validateContent(C) {
    const errs = [], ids = new Set();
    if (!C || !Array.isArray(C.modules)) return ["not a course object"];
    const ns = new Set(C.modules.map(m => m.n));
    const chk = (it, where) => {
      if (!it.id) errs.push(`${where}: item without id`);
      else if (ids.has(it.id)) errs.push(`${where}: duplicate item id ${it.id}`); else ids.add(it.id);
      if (!["mcq", "id", "ps"].includes(it.type)) errs.push(`${where} ${it.id}: type must be mcq, id or ps`);
      if (it.type === "mcq" && (!Array.isArray(it.ch) || !(it.cor >= 0 && it.cor < it.ch.length))) errs.push(`${where} ${it.id}: mcq needs ch[] and a valid cor`);
      if (!it.q) errs.push(`${where} ${it.id}: empty question`);
    };
    C.modules.forEach(m => { if (!m.title) errs.push(`module ${m.n}: no title`); (m.items || []).forEach(it => chk(it, `M${m.n}`)); });
    (C.finals || []).forEach(f => f.items.forEach(it => { chk(it, `Final ${f.id}`); if (it.n && !ns.has(it.n)) errs.push(`Final ${f.id} ${it.id}: module ${it.n} does not exist`); }));
    return errs;
  }

  const api = { validateTOS, validatePreset, validateContent };
  if (typeof module !== "undefined") module.exports = api; else root.Validate = api;
})(this);
