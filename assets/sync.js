// Optional sync through the user's own secret GitHub Gist.
// Token + gist id live only in this browser (localStorage "ecet-gh"); they are never synced or sent anywhere but api.github.com.
// Files in the gist: hub.json, reviewer-<key>.json (one per reviewer save), backup-<name>.json (copy that lost a conflict).
(function () {
  const CFG = "ecet-gh", DESC = "reds-personal-ecetracker sync (do not rename)", API = "https://api.github.com";
  let hooks = null, timer = null, busy = false, status = "off";

  const cfg = () => { try { return JSON.parse(localStorage.getItem(CFG) || "{}"); } catch (e) { return {}; } };
  const setCfg = c => localStorage.setItem(CFG, JSON.stringify(c));
  const ts = o => (o && (o.upd || o.savedAt)) || 0;
  const setStatus = s => { status = s; hooks && hooks.onStatus && hooks.onStatus(s); };

  async function gh(path, opts = {}) {
    const c = cfg();
    const r = await fetch(API + path, Object.assign({}, opts, {
      headers: { Authorization: "Bearer " + c.token, Accept: "application/vnd.github+json", "Content-Type": "application/json" }
    }));
    if (!r.ok) throw new Error(`GitHub ${r.status}: ${(await r.text()).slice(0, 120)}`);
    return r.status === 204 ? null : r.json();
  }
  async function fileText(f) {
    if (!f) return null;
    if (!f.truncated) return f.content;
    const r = await fetch(f.raw_url); return r.ok ? r.text() : null;
  }
  const parse = t => { try { return JSON.parse(t); } catch (e) { return null; } };

  async function connect(token) {
    setCfg({ token });
    setStatus("connecting");
    let id = null;
    for (let page = 1; page <= 5 && !id; page++) {
      const list = await gh(`/gists?per_page=100&page=${page}`);
      const g = list.find(x => x.description === DESC); if (g) id = g.id;
      if (list.length < 100) break;
    }
    if (!id) {
      const g = await gh("/gists", { method: "POST", body: JSON.stringify({
        description: DESC, public: false, files: { "hub.json": { content: JSON.stringify(hooks.getHub()) } } }) });
      id = g.id;
    }
    setCfg({ token, gist: id });
    await pull();
    await push();
    return id;
  }
  function disconnect() { localStorage.removeItem(CFG); setStatus("off"); }

  // Newer side wins. The loser is kept as backup-<name>.json in the gist.
  async function pull() {
    const c = cfg(); if (!c.token || !c.gist || busy) return;
    busy = true; setStatus("syncing");
    try {
      const g = await gh("/gists/" + c.gist), backups = {};
      const rh = parse(await fileText(g.files["hub.json"])), lh = hooks.getHub();
      if (rh && ts(rh) > ts(lh)) { if (ts(lh)) backups["backup-hub.json"] = lh; hooks.setHub(rh); }
      for (const key of hooks.reviewerKeys()) {
        const name = `reviewer-${key}.json`;
        const rv = parse(await fileText(g.files[name]));
        const lv = parse(localStorage.getItem(key));
        if (rv && ts(rv) > ts(lv)) { if (lv) backups[`backup-${key}.json`] = lv; localStorage.setItem(key, JSON.stringify(rv)); }
      }
      if (Object.keys(backups).length) await patch(backups);
      setStatus("synced " + new Date().toLocaleTimeString());
    } catch (e) { setStatus("error: " + e.message); }
    busy = false;
  }

  async function patch(objs) {
    const files = {};
    for (const [n, o] of Object.entries(objs)) files[n] = { content: JSON.stringify(o) };
    await gh("/gists/" + cfg().gist, { method: "PATCH", body: JSON.stringify({ files }) });
  }

  async function push() {
    const c = cfg(); if (!c.token || !c.gist) return;
    if (busy) { pushSoon(); return; }
    busy = true; setStatus("syncing");
    try {
      const out = { "hub.json": hooks.getHub() };
      for (const key of hooks.reviewerKeys()) { const v = parse(localStorage.getItem(key)); if (v) out[`reviewer-${key}.json`] = v; }
      await patch(out);
      setStatus("synced " + new Date().toLocaleTimeString());
    } catch (e) { setStatus("error: " + e.message); }
    busy = false;
  }
  function pushSoon() { if (!cfg().gist) return; clearTimeout(timer); timer = setTimeout(push, 4000); }

  function init(h) {
    hooks = h;
    if (cfg().gist) pull();
    document.addEventListener("visibilitychange", () => {   // pick up reviewer progress made in other tabs
      if (!cfg().gist) return;
      if (document.visibilityState === "visible") pull(); else push();
    });
  }

  window.Sync = { init, connect, disconnect, pull, push, pushSoon, cfg, status: () => status };
})();
