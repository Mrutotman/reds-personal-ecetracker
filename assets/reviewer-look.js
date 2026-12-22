/* Applies your hub look (Settings → Appearance / Colors / Reading) inside a course reviewer.
   Each reviewer loads assets/themes.js and this file. Settings come from the hub's saved state in this browser
   (localStorage "ecet-v2" and "ecet-local"), so the reviewer matches whether it is opened inside the hub or in its own tab.
   Changes made in another tab apply live (storage event). */
(function () {
  "use strict";
  const read = k => { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch (e) { return null; } };
  const mq = window.matchMedia ? matchMedia("(prefers-color-scheme: dark)") : { matches: false, addEventListener() {} };
  const FONTS = {
    latex: 'KaTeX_Main,"Latin Modern Roman","CMU Serif","Computer Modern Serif",Georgia,serif',
    serif: '"Latin Modern Roman","CMU Serif",Cambria,Georgia,serif',
    sans: 'system-ui,-apple-system,"Segoe UI",Roboto,sans-serif'
  };
  const mix = (a, pct, b) => `color-mix(in srgb, ${a} ${pct}%, ${b})`;

  function css() {
    const S = read("ecet-v2") || {}, L = read("ecet-local") || {}, ui = S.ui || {};
    const T = window.THEMES || {};
    let theme = ui.theme || "latex";
    if (!(ui.look >= 2) && theme === "auto") theme = "latex";               // same one-time move as the hub
    const base = theme === "auto" ? (mq.matches ? T.dark : T.light) : (T[theme] || T.latex || T.light);
    if (!base) return "";
    const v = Object.assign({}, base, ui.vars || {});
    const F = window.fontOf ? window.fontOf(ui.look >= 3 ? ui.font : "sans") : { stack: FONTS.sans };
    const font = F.stack;
    const zoom = (L.font || 15) * (F.scale || 1) / 15, math = (ui.mathScale || 1.1) / 1.1;
    const P = "var(--paper)";
    return `
:root{--bg:${v.bg};--paper:${v.card};--ink:${v.ink};--muted:${v.mute};--rule:${v.line};
  --blue:${v.acc};--green:${v.ok};--orange:${v.warn};--red:${v.bad};
  --blue-l:${mix(v.acc, 12, v.card)};--green-l:${mix(v.ok, 12, v.card)};--orange-l:${mix(v.warn, 12, v.card)};--red-l:${mix(v.bad, 12, v.card)};
  color-scheme:${theme === "auto" ? (mq.matches ? "dark" : "light") : (/^(dark|ocean|contrast)$/.test(theme) ? "dark" : "light")}}
html,body{background:var(--bg)!important;color:var(--ink)!important}
body{font-family:${font}!important}
${F.lh ? `body{line-height:${F.lh}!important} body :is(p,li,a,label,span,div,td,th,dt,dd,h1,h2,h3,h4,button,select,input,textarea,b,strong,small,em,legend,summary,.btnlike):not(.katex *):not(.katex){line-height:${F.lh}!important}` : ""}
main{zoom:${zoom}}
.katex{font-size:${(1.05 * math).toFixed(3)}em!important}
${ui.width === "wide" ? ".paper{max-width:1300px!important}" : ""}
${L.density === "compact" ? ".paper{padding:22px 26px!important}.q{padding:9px 11px!important;margin:8px 0!important}" : ""}
nav{background:${mix(P, 55, "var(--bg)")}!important}
nav a{color:var(--ink)!important}nav a.on{color:${P}!important}
nav a .pill{background:${v.s0}!important;color:var(--ink)!important}
nav a .pill.ok,.tag.ok{background:${mix(v.ok, 25, v.card)}!important;color:var(--ink)!important}
nav a.on .pill{background:rgba(255,255,255,.25)!important;color:${P}!important}
nav .grp,nav .sub,nav .xp,nav .sync,.figcap,.badge,.badge.x,.mini,.lead,.secno{color:var(--muted)!important}
.box-title,.btn.solid,.btn.g.on,.btn.g.solid,.btn.r.on{color:${P}!important}
h3,h4,h5{color:var(--blue)!important}
thead tr,tbody tr:last-child{border-color:var(--ink)!important}
.btn:not(.solid):not(.on){background:${P}!important}
.stat,.q{background:${P}!important}
.q{border-left-color:${mix(v.acc, 35, v.card)}}
.q.right{border-left-color:var(--green)!important}.q.wrong{border-left-color:var(--red)!important}.q.picked{border-left-color:var(--orange)!important}
.badge{border-color:var(--rule)!important}
.opt{border-color:var(--rule)!important;background:${mix(P, 92, "var(--bg)")}!important;color:var(--ink)!important}
.opt.cor{border-color:var(--green)!important;background:var(--green-l)!important}
.opt.bad{border-color:var(--red)!important;background:var(--red-l)!important}
.opt.sel{border-color:var(--blue)!important;background:${mix(v.acc, 18, v.card)}!important}
.reveal{border-top-color:var(--rule)!important}
.bar,.scorebar,.segbar>div,.navbar,nav .bar{background:${v.s0}!important}
.ring .bg{stroke:${v.s0}!important}
.tag.go{background:${mix(v.warn, 25, v.card)}!important;color:var(--ink)!important}
.tag.no{background:${mix(v.mute, 15, v.card)}!important;color:var(--ink)!important}
.plan td:first-child,.flist .fl{color:var(--ink)!important}
.plan tr.now{background:${mix(v.warn, 18, v.card)}!important}
.inp,textarea.log,textarea,input,select{background:${mix(P, 90, "var(--bg)")}!important;color:var(--ink)!important;border-color:var(--rule)!important}
.lesson td,.lesson th{border-color:var(--rule)!important}
.fi{border-bottom-color:var(--rule)!important}
pre.code{background:${mix(P, 85, "var(--bg)")}!important}
.fig img,.fig svg:not(.katex svg),.qfig svg:not(.katex svg),.sol svg:not(.katex svg){background:#fff}`;
  }

  function apply() {
    let el = document.getElementById("ecet-look");
    if (!el) { el = document.createElement("style"); el.id = "ecet-look"; }
    (document.body || document.head || document.documentElement).appendChild(el);   // last in the page, so it wins over the reviewer's own styles
    el.textContent = css();
  }
  apply();
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", apply);   // keep our style last
  window.addEventListener("storage", e => { if (e.key === "ecet-v2" || e.key === "ecet-local") apply(); });
  mq.addEventListener && mq.addEventListener("change", apply);
  window.ReviewerLook = { apply };
})();
