// Reads a reviewer's own localStorage save and scores it per module.
// Works only when the reviewer is served from the same site as the hub (GitHub Pages or a local server).
(function () {
  const cache = {};          // data path -> parsed JSON (or null if unreachable)

  async function loadData(path) {
    if (path in cache) return cache[path];
    try { const r = await fetch(path); cache[path] = r.ok ? await r.json() : null; }
    catch (e) { cache[path] = null; }
    return cache[path];
  }
  const readSave = key => { try { return JSON.parse(localStorage.getItem(key) || "null"); } catch (e) { return null; } };
  const add = (o, m, ok) => { const b = (o[m] ||= { done: 0, right: 0 }); b.done++; if (ok) b.right++; };

  // -> { byMod: {N: {done,right}}, total: {done,right}, partial: bool } or null if no save yet
  async function score(r) {
    const S = readSave(r.key); if (!S) return null;
    const byMod = {}, total = { done: 0, right: 0 };
    const tally = (m, ok) => { if (m) add(byMod, m, ok); total.done++; if (ok) total.right++; };

    if (r.fmt === "mark" || !r.fmt) {
      for (const [k, v] of Object.entries(S.mark || {})) {
        const mm = /^m(\d+)q/.exec(k) || /^d(\d+)/.exec(k);   // module quiz (m3q4) or day (d3W1)
        tally(mm ? +mm[1] : 0, v === 1 || v === true);
      }
      return { byMod, total, partial: false };
    }
    const D = await loadData(r.data);
    if (r.fmt === "a") {
      const A = S.a || {};
      if (!D) { total.done = Object.values(A).filter(x => x && x.p != null).length; return { byMod, total, partial: true }; }
      const all = [...Object.values(D.quizzes || {}).flat(), ...(D.finals || []).flat()];
      for (const q of all) { const a = A[q.id]; if (a && a.p != null) tally(q.id.startsWith("M") ? q.m : 0, a.p === q.k); }
      return { byMod, total, partial: false };
    }
    if (r.fmt === "pick") {
      const P = S.pick || {};
      if (!D) { total.done = Object.keys(P).length; return { byMod, total, partial: true }; }
      for (const md of D.modules || []) for (const q of md.quiz || []) if (q.key in P) tally(md.m, P[q.key] === q.cor);
      return { byMod, total, partial: false };
    }
    return null;
  }

  window.Reviewers = { score, readSave };
})();
