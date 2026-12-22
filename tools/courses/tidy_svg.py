"""Tidy the hand-written circuit SVGs (Electronics 1 and 2 questions, Electronics 2 and Digital Electronics 1 lessons).
Labels sitting on a wire move off it, doubled labels are dropped, and drawings grow so no label is cut off. Safe to re-run.
Run: python3 tools/courses/tidy_svg.py && (cd tools/courses && python3 patch_orig.py elec2)"""
import json, re
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
JS = r"""src => {
  document.body.innerHTML = src; const s = document.querySelector('svg'), vb = s.viewBox.baseVal, notes = []; if (!vb.width) return [src, notes];
  const W0 = vb.width, wAttr = parseFloat(s.getAttribute('width')); let V = [vb.x, vb.y, vb.width, vb.height], ch = 0;
  s.style.cssText = ''; s.setAttribute('width', vb.width); s.setAttribute('height', vb.height);
  const seen = new Set(); for (const t of [...s.querySelectorAll('text')]) { const k = [t.getAttribute('x'), t.getAttribute('y'), t.getAttribute('transform'), t.textContent].join('|'); if (seen.has(k)) { t.remove(); ch = 1; } seen.add(k); }
  const T = [...s.querySelectorAll('text')], add = (t, a, d) => { t.setAttribute(a, +(parseFloat(t.getAttribute(a)) + d).toFixed(1)); ch = 1; };
  const panel = s.querySelector('rect[width="72"][height="120"][rx="6"]');
  if (panel && !s.dataset.tidy) {   // seven-segment display: labels outside the segments, inside the frame
    panel.setAttribute('x', -8); panel.setAttribute('y', -13); panel.setAttribute('width', 96); panel.setAttribute('height', 146); V = [-12, -17, 104, 172]; ch = 1; s.dataset.tidy = 1;
    for (const t of T) { const c = t.textContent; if (c === 'a') t.setAttribute('y', 2); else if ('ef'.includes(c)) t.setAttribute('x', 4); else if ('bc'.includes(c)) t.setAttribute('x', 76); else if (c === 'g') t.setAttribute('y', 51); else if (parseFloat(t.getAttribute('font-size')) >= 11) t.setAttribute('y', 149); }
  }
  if (!s.dataset.tidy && [...s.querySelectorAll('rect[width="40"][height="40"]')].length >= 8) { s.dataset.tidy = 1;   // K-map: cell numbers clear of the loops
    for (const t of T) if (t.getAttribute('font-size') === '9' && t.getAttribute('text-anchor') === 'end') { t.setAttribute('font-size', 7.5); t.setAttribute('fill', '#666'); add(t, 'x', -4); add(t, 'y', .5); t.setAttribute('stroke', '#fff'); t.setAttribute('stroke-width', 2.5); t.setAttribute('paint-order', 'stroke'); s.append(t); } }
  const H = [], U = [];
  for (const e of s.querySelectorAll('polyline,line,path')) {
    if (e.closest('defs')) continue; let p = [];
    if (e.tagName === 'polyline') p = [e.getAttribute('points').trim().split(/\s+/).map(q => q.split(',').map(Number))];
    else if (e.tagName === 'line') p = [[[+e.getAttribute('x1'), +e.getAttribute('y1')], [+e.getAttribute('x2'), +e.getAttribute('y2')]]];
    else { const d = e.getAttribute('d'); if (/[^MLZ0-9.,\s-]/.test(d)) continue; p = d.split('M').filter(x => x.trim()).map(x => x.split('L').map(q => (q.match(/-?[\d.]+/g) || []).map(Number))); }
    for (const P of p) for (let i = 1; i < P.length; i++) { const [a, b] = P[i - 1], [c, d] = P[i]; if (Math.abs(b - d) < .2) H.push([Math.min(a, c), Math.max(a, c), b]); else if (Math.abs(a - c) < .2) U.push([a, Math.min(b, d), Math.max(b, d)]); }
  }
  for (const t of T) if (/^Av = /.test(t.textContent) && t.getAttribute('text-anchor') === 'start') { t.setAttribute('text-anchor', 'middle'); t.setAttribute('x', 186); add(t, 'y', 38); }   // gain written under the amplifier, not across its outline
  const sign = t => /^[+−-]$/.test(t.textContent.trim());
  for (const t of T) if (t.isConnected && sign(t) && /^#[89abc]/i.test(t.getAttribute('fill') || '')) { t.setAttribute('fill', '#1b1b1b'); ch = 1; }   // faint + and − on sources
  const box = t => { const b = t.getBBox(), f = parseFloat(t.getAttribute('font-size') || s.getAttribute('font-size') || 13), y = parseFloat(t.getAttribute('y')), sub = t.querySelector('tspan[baseline-shift="sub"]'); return { l: b.x, r: b.x + b.width, t: y - .72 * f, b: y + (sub ? .3 * f : 0), y }; };
  for (const t of T) {
    if (!t.isConnected || t.getAttribute('transform') || sign(t)) continue; const b = box(t);
    const h = H.filter(q => q[0] < b.r - 1 && q[1] > b.l + 1 && q[2] > b.t + (b.b - b.t) * .5 && q[2] < b.b + 1.2), v = U.filter(q => q[0] > b.l && q[0] < b.r && q[1] > b.t + (b.b - b.t) * .5 && q[1] < b.b + .8);
    const y = Math.min(...h.map(q => q[2]), ...v.map(q => q[1]));
    if (isFinite(y)) add(t, 'y', -(b.b - y + 3));
  }
  for (const t of T) for (const o of T) if (t !== o && t.isConnected && o.isConnected && t.querySelector('tspan') && !sign(o) && parseFloat(o.getAttribute('y')) > parseFloat(t.getAttribute('y'))) {   // stacked labels: subscript clear of the next line
    const a = box(t), b = box(o); if (a.l < b.r - 2 && a.r > b.l + 2 && a.b > b.t - 1 && a.b - b.t < 9) add(o, 'y', a.b - b.t + 2); }
  for (const t of T) { if (!t.isConnected || sign(t)) continue; const b = box(t), x = U.filter(q => q[0] > b.l + 1 && q[0] < b.r - 1 && q[1] < b.b - 2 && q[2] > b.t + 2), h = H.filter(q => q[0] < b.r - 1 && q[1] > b.l + 1 && q[2] > b.t + 2 && q[2] < b.b - 1); if ((x.length || h.length) && !t.getAttribute('transform')) notes.push(t.textContent); }
  let [x0, y0, w, hh] = V, x1 = x0 + w, y1 = y0 + hh;
  for (const t of T) { if (!t.isConnected) continue; const b = t.getBBox(), k = box(t); const f = k.b - k.t; if (t.getAttribute('transform')) continue; if (b.x - 3 < x0) x0 = Math.floor(b.x - 6); if (b.x + b.width + 3 > x1) x1 = Math.ceil(b.x + b.width + 6); if (k.t - 3 < y0) y0 = Math.floor(k.t - 6); if (k.b + 3 > y1) y1 = Math.ceil(k.b + 6); }
  if (x0 !== vb.x || y0 !== vb.y || x1 - x0 !== vb.width || y1 - y0 !== vb.height) ch = 1;
  if (!ch) return [src, notes];
  s.setAttribute('viewBox', [x0, y0, x1 - x0, y1 - y0].join(' ')); s.removeAttribute('height'); if (wAttr) s.setAttribute('width', Math.round(wAttr * (x1 - x0) / W0)); s.setAttribute('style', 'max-width:100%;height:auto');
  return [new XMLSerializer().serializeToString(s), notes];
}"""

def main():
    files = sorted((ROOT / "tools/courses/origfig/elec2").glob("*.svg")) + sorted((ROOT / "content/de1/fig").glob("*.svg")) + sorted((ROOT / "reviewers/de1/fig").glob("*.svg"))
    files += [ROOT / p for p in ("reviewers/elec2/index.html", "content/elec2/course.js", "content/de1/course.js", "content/edct/course.js", "reviewers/de1/data/questions.json", "reviewers/de1/data/lessons.json", "reviewers/edct/data/questions.json", "tools/courses/origfig/de1/gates.html") if (ROOT / p).exists()]
    memo, left, total = {}, {}, 0
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path="/usr/bin/google-chrome"); pg = b.new_page(viewport={"width": 1400, "height": 900}); pg.set_content("<body></body>")
        for f in files:
            src = f.read_text(encoding="utf8"); n = 0
            def rep(m):
                nonlocal n
                raw = m.group(0); esc = '\\"' in raw[:200]
                if "<text" not in raw or not re.search(r'class=\\?"sch|Times New Roman|KaTeX_Main', raw[:900]) or "${" in raw: return raw
                svg = json.loads('"' + raw + '"') if esc else raw
                if svg not in memo:
                    memo[svg] = pg.evaluate(JS, svg)
                    if memo[svg][1]: left[svg] = (f.name, memo[svg][1])
                out = memo[svg][0]
                if out == svg: return raw
                n += 1
                if not esc: return out
                out = json.dumps(out, ensure_ascii=False)[1:-1]; return out.replace("</", "<\\/") if "<\\/" in raw else out
            new = re.sub(r"<svg\b.*?<(?:\\)?/svg>", rep, src, flags=re.S)
            if new != src: f.write_text(new, encoding="utf8"); total += n; print(f.relative_to(ROOT), n)
    json.dump([(k, memo[k][0]) for k in memo if memo[k][0] != k], open("/tmp/tidied.json", "w")); json.dump([(memo[k][0], *v) for k, v in left.items()], open("/tmp/left.json", "w"), ensure_ascii=False)
    print(total, "changed;", len(memo), "distinct; label still touching a line:", len(left))

main()
