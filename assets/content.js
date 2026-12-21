// Course content loader (content/<slug>/course.js) + legacy reviewer progress import.
(function () {
  const loading = {};
  window.CONTENT = window.CONTENT || {};

  // Load content/<slug>/course.js with a <script> tag (works on file:// and GitHub Pages).
  function load(slug) {
    if (window.CONTENT[slug]) return Promise.resolve(window.CONTENT[slug]);
    if (loading[slug]) return loading[slug];
    return (loading[slug] = new Promise(res => {
      const s = document.createElement("script");
      s.src = `content/${slug}/course.js`;
      s.onload = () => res(window.CONTENT[slug] || null);
      s.onerror = () => { delete loading[slug]; res(null); };
      document.head.appendChild(s);
    }));
  }

  // Index helpers, built once per course.
  const idx = {};
  function index(C) {
    if (idx[C.slug]) return idx[C.slug];
    const byId = {};
    C.modules.forEach(m => m.items.forEach(it => { byId[it.id] = it; }));
    C.finals.forEach(f => f.items.forEach(it => { byId[it.id] = it; }));
    return (idx[C.slug] = { byId });
  }

  // Import answers from the old standalone reviewers (same site, old localStorage keys). Runs once per course.
  function migrate(C, S) {
    if (!C.legacy || (S.mig && S.mig[C.slug])) return false;
    let o; try { o = JSON.parse(localStorage.getItem(C.legacy.key) || "null"); } catch (e) { o = null; }
    S.mig = S.mig || {}; S.mig[C.slug] = 1;
    if (!o) return true;
    const { byId } = index(C), Q = (S.q[C.slug] ||= {}), t = o.upd || o.savedAt || Date.now();
    const put = (id, p, ok) => { if (byId[id] && !Q[id]) Q[id] = { p, ok: ok ? 1 : 0, t }; };
    if (C.legacy.fmt === "mark") for (const [k, v] of Object.entries(o.mark || {})) put(k, o.mcq ? o.mcq[k] : undefined, v === 1 || v === true);
    if (C.legacy.fmt === "a") for (const [k, v] of Object.entries(o.a || {})) if (v && v.p != null && byId[k]) put(k, v.p, v.p === byId[k].cor);
    if (C.legacy.fmt === "pick") for (const [k, v] of Object.entries(o.pick || {})) if (byId[k]) put(k, v, v === byId[k].cor);
    return true;
  }

  // Score answers: per module number and total. Only items you've answered count.
  function score(C, S) {
    const Q = (S.q && S.q[C.slug]) || {}, { byId } = index(C), byMod = {}, total = { done: 0, right: 0, all: 0 };
    for (const m of C.modules) for (const it of m.items) {
      total.all++;
      const a = Q[it.id]; if (!a || a.ok == null) continue;
      const b = (byMod[m.n] ||= { done: 0, right: 0 }); b.done++; total.done++;
      if (a.ok) { b.right++; total.right++; }
    }
    for (const f of C.finals) for (const it of f.items) { const a = Q[it.id]; if (a && a.ok != null) { total.done++; if (a.ok) total.right++; } }
    return { byMod, total, byId };
  }

  window.Content = { load, index, migrate, score };
})();
