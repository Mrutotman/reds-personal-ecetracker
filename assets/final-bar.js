/* Timer bar for the final sets, in every reviewer: time, answered, right.
   Counts up from the first answer (or Start), keeps going while the set's page is open, pauses when you leave it,
   and stops when every item is answered. Saved per set in localStorage "ecet-ftimer". */
(function () {
  "use strict";
  const view = document.querySelector("#view"); if (!view) return;
  const slug = (location.pathname.match(/reviewers\/([^/]+)/) || [])[1] || "x", KEY = "ecet-ftimer";
  const setHash = () => (/^#(final-[abc]|f\d|set[abc])$/i.test(location.hash) ? location.hash.slice(1).toLowerCase() : "");
  const load = () => { try { return JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { return {}; } };
  const all = load();
  const store = () => { try { const o = load(); for (const k in all) if (k.startsWith(slug + ":")) o[k] = all[k]; localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) {} };
  const T = id => all[id] || (all[id] = { el: 0, run: 0, seen: 0 });
  // A page closed while the clock ran: count up to the last time it was seen, then wait for the next answer.
  for (const id in all) { const t = all[id]; if (id.startsWith(slug + ":") && t.run) { t.el += Math.max(0, (t.seen || t.run) - t.run); t.run = 0; } }
  let cur = setHash() ? slug + ":" + setHash() : "";
  const elapsed = t => t.el + (t.run ? Date.now() - t.run : 0);
  const fmt = ms => { const s = Math.floor(ms / 1000), p = x => String(x).padStart(2, "0"); return Math.floor(s / 3600) + ":" + p(Math.floor(s % 3600 / 60)) + ":" + p(s % 60); };
  const start = id => { const t = T(id); if (!t.run) { t.run = t.seen = Date.now(); store(); } };
  const pause = id => { const t = all[id]; if (t && t.run) { t.el = elapsed(t); t.run = 0; store(); } };
  const count = () => { const n = view.querySelectorAll(".q").length, r = view.querySelectorAll(".q.right").length, w = view.querySelectorAll(".q.wrong").length; return { n, r, done: r + w }; };

  let bar = null;
  function paint() {
    if (!bar || !cur) return;
    const t = T(cur), c = count(), put = (k, v) => { const e = bar.querySelector(k); if (e.textContent !== v) e.textContent = v; };
    put(".fb-clock", fmt(elapsed(t)));
    put(".fb-n", document.documentElement.classList.contains("mb") && innerWidth < 520 ? `${c.done}/${c.n} · ${c.r} right` : `${c.done}/${c.n} answered · ${c.r} right`);
    const full = c.n > 0 && c.done === c.n;
    put(".fb-go", full ? "Finished" : t.run ? "Pause" : t.el ? "Resume" : "Start"); bar.querySelector(".fb-go").disabled = full;
  }
  function mount() {
    const id = setHash() ? slug + ":" + setHash() : "";
    if (id !== cur) { pause(cur); cur = id; }
    if (!cur || !view.querySelector(".q")) return;
    if (!view.querySelector(".fbar")) {
      bar = document.createElement("div"); bar.className = "fbar";
      bar.innerHTML = '<span class="fb-clock" role="timer" aria-label="Time on this set"></span><span class="fb-n"></span><button type="button" class="btn small fb-go"></button><button type="button" class="btn small fb-reset">Reset time</button>';
      const at = view.querySelector("h1 + .lead") || view.querySelector("h1"); at ? at.after(bar) : view.prepend(bar);
    }
    paint();
  }
  view.addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b || !cur) return;
    if (b.classList.contains("fb-go")) { T(cur).run ? pause(cur) : start(cur); paint(); }
    else if (b.classList.contains("fb-reset")) { all[cur] = { el: 0, run: 0, seen: 0 }; store(); paint(); }
    else if (b.dataset.act === "clearscope") { all[cur] = { el: 0, run: 0, seen: 0 }; store(); }
  });
  view.addEventListener("click", e => { if (cur && e.target.closest(".opt:not([disabled])")) start(cur); }, true);   // first answer starts the clock
  new MutationObserver(() => { mount(); if (cur && bar) { const c = count(); if (c.n && c.done === c.n) { pause(cur); paint(); } } }).observe(view, { childList: true });
  window.addEventListener("hashchange", mount);
  window.addEventListener("pagehide", () => pause(cur));
  setInterval(() => { const t = cur && all[cur]; if (t && t.run) { if (Date.now() - t.seen > 15000) { t.seen = Date.now(); store(); } paint(); } }, 1000);
  mount();
})();
