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
      if (c.reviewer) {
        const r = c.reviewer;
        if (!r.path || !r.key) errs.push(`${at}: reviewer needs path and key`);
        if (r.fmt && !["mark", "a", "pick"].includes(r.fmt)) errs.push(`${at}: reviewer fmt must be mark, a or pick`);
        if ((r.fmt === "a" || r.fmt === "pick") && !r.data) errs.push(`${at}: reviewer fmt "${r.fmt}" needs a data path`);
      }
    }
    for (const c of p.courses || []) for (const pre of c.pre || [])
      if (!codes.has(pre)) warns.push(`${c.code}: prereq ${pre} is not in this preset`);
    const miss = [...ids].filter(i => !used.has(i));
    if (miss.length) warns.push(`TOS lines no module covers: ${miss.join(", ")}`);
    return { errs, warns };
  }

  const api = { validateTOS, validatePreset };
  if (typeof module !== "undefined") module.exports = api; else root.Validate = api;
})(this);
