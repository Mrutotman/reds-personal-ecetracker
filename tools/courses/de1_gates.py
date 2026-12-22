"""Digital Electronics 1: logic circuits where one input feeds several gates, drawn with vertical input rails.
A dot marks a connection; lines that cross without a dot are not joined.
Run after tidy_svg.py: python3 tools/courses/de1_gates.py   (patches the figure files, questions.json and the hub copy)"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
K = "#1b1b1b"
ln = lambda *p: f'<path d="M{" L".join(f"{x:g},{y:g}" for x, y in p)}" fill="none" stroke="{K}" stroke-width="1.5"/>'
dot = lambda x, y: f'<circle cx="{x:g}" cy="{y:g}" r="2.8" fill="{K}"/>'
bub = lambda x, y: f'<circle cx="{x + 4:g}" cy="{y:g}" r="4" fill="#fff" stroke="{K}" stroke-width="1.5"/>'
def txt(x, y, s, a="middle", fs=14, c=K):
    if s.endswith("'"): s = f'<tspan text-decoration="overline">{s[:-1]}</tspan>'
    return f'<text x="{x:g}" y="{y:g}" font-size="{fs}" text-anchor="{a}" fill="{c}" font-weight="bold">{s}</text>'

def gate(kind, x, y, h=36):
    """Body with its left edge at x, centred on y. Returns (svg, output x, input x)."""
    t, b = y - h / 2, y + h / 2; st = f'fill="#fff" stroke="{K}" stroke-width="1.6"'
    if kind == "NOT": return f'<path d="M{x},{y-8} L{x+16},{y} L{x},{y+8} Z" {st}/>' + bub(x + 16, y), x + 24, x
    if "AND" in kind: s, o, i = f'<path d="M{x},{t} H{x+22} A18,{h/2} 0 0 1 {x+22},{b} H{x} Z" {st}/>', x + 40, x
    else: s, o, i = f'<path d="M{x},{t} Q{x+12},{y} {x},{b} Q{x+31},{b} {x+50},{y} Q{x+31},{t} {x},{t} Z" {st}/>', x + 50, x + 5
    return (s + bub(o, y), o + 8, i) if kind[0] == "N" else (s, o, i)

def svg(body, w, h): return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" style="max-width:100%;height:auto" font-family="Times New Roman,Times,serif" '
                             f'font-size="14" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')

def net(terms, out=None):
    """terms: [(gate, "A B' C")], a gate of None passes one input straight on. out: the gate that joins the terms."""
    names = sorted({l[0] for _, t in terms for l in t.split()}); rx = {n: 24 + 26 * i for i, n in enumerate(names)}; r = max(rx.values()); inv = any("'" in t for _, t in terms)
    gx = r + (76 if inv else 34); s, taps, y, ends = "", {n: [] for n in names}, 44, []
    for g, t in terms:
        L = t.split(); ys = [y + 18 * i for i in range(len(L))]; c = (ys[0] + ys[-1]) / 2; body, ox, ix = gate(g, gx, c, max(36, 18 * len(L) + 4)) if g else ("", gx, gx)
        for l, yy in zip(L, ys):
            taps[l[0]].append(yy)
            if "'" in l: n, no, ni = gate("NOT", r + 22, yy); s += ln((rx[l[0]], yy), (ni, yy)) + n + ln((no, yy), (ix, yy))
            else: s += ln((rx[l[0]], yy), (ix, yy))
        s += body; ends.append((ox, c)); y = ys[-1] + 34
    bottom = y - 34
    if out:
        n = len(ends); c = (ends[0][1] + ends[-1][1]) / 2; h = max(36, 18 * n + 4); x = max(e[0] for e in ends) + 44; body, ox, ix = gate(out, x, c, h)
        for i, (ex, ey) in enumerate(ends):
            py = c + 18 * (i - (n - 1) / 2) if n > 2 else c + 12 * (i - .5); mx = x - 24 + (10 if 0 < i < n - 1 else 0); s += ln((ex, ey), (ix, ey)) if abs(ey - py) < .5 else ln((ex, ey), (mx, ey), (mx, py), (ix, py))
        s += body
    else: ox, c = ends[0]
    s += ln((ox, c), (ox + 26, c)) + txt(ox + 32, c + 5, "Y", "start")
    for n in names: s += ln((rx[n], 24), (rx[n], max(taps[n]))) + "".join(dot(rx[n], v) for v in sorted(set(taps[n]))[:-1]) + txt(rx[n], 16, n)
    return s, ox + 50, bottom + 28

def tied(x, y, t=None):   # NAND with its inputs joined (an inverter)
    b, o, i = gate("NAND", x, y); return b + ln((x - 14, y), (x - 14, y - 6), (i, y - 6)) + ln((x - 14, y), (x - 14, y + 6), (i, y + 6)) + dot(x - 14, y), o
def nand_not(): b, o = tied(70, 40); return txt(22, 45, "A", "end") + ln((28, 40), (56, 40)) + b + ln((o, 40), (o + 24, 40)), o + 30, 40
def nand_and():
    b, o, i = gate("NAND", 58, 40); c, p = tied(o + 40, 40); return txt(22, 39, "A", "end") + txt(22, 53, "B", "end") + ln((28, 34), (i, 34)) + ln((28, 46), (i, 46)) + b + ln((o, 40), (o + 26, 40)) + c + ln((p, 40), (p + 24, 40)), p + 30, 40
def nand_or():
    a, o = tied(70, 30); b, _ = tied(70, 90); c, p, i = gate("NAND", o + 44, 60)
    return txt(22, 35, "A", "end") + txt(22, 95, "B", "end") + ln((28, 30), (56, 30)) + ln((28, 90), (56, 90)) + a + b + ln((o, 30), (o + 22, 30), (o + 22, 54), (i, 54)) + ln((o, 90), (o + 22, 90), (o + 22, 66), (i, 66)) + c + ln((p, 60), (p + 24, 60)), p + 30, 60
def nand_xor():
    a, o, i = gate("NAND", 80, 70); b, q, j = gate("NAND", 176, 34); c, _, _ = gate("NAND", 176, 106); d, p, k = gate("NAND", q + 44, 70); m = o + 16
    return (txt(22, 33, "A", "end") + txt(22, 117, "B", "end") + ln((28, 28), (j, 28)) + ln((28, 112), (j, 112)) + ln((52, 28), (52, 64), (i, 64)) + ln((52, 112), (52, 76), (i, 76)) + dot(52, 28) + dot(52, 112) + a + ln((o, 70), (m, 70)) + ln((m, 70), (m, 40), (j, 40)) + ln((m, 70), (m, 100), (j, 100))
            + dot(m, 70) + b + c + ln((q, 34), (q + 22, 34), (q + 22, 64), (k, 64)) + ln((q, 106), (q + 22, 106), (q + 22, 76), (k, 76)) + d + ln((p, 70), (p + 24, 70))), p + 30, 70
def one(f, h, label="Y"): s, x, y = f(); return svg(s + txt(x, y + 5, label, "start"), x + (16 if label == "Y" else 44), h)
def univ():
    G = lambda f, dx, dy, l: (lambda r: f'<g transform="translate({dx},{dy})">{r[0]}{txt(r[1], r[2] + 5, l, "start", 14, "#19468c")}</g>')(f())
    return svg(G(nand_not, 0, 0, "NOT") + G(nand_and, 236, 0, "AND") + G(nand_or, 0, 92, "OR") + G(nand_xor, 236, 82, "XOR"), 640, 226)

N = lambda *a: svg(*net(*a))
Q = {"M03-02": N([("AND", "A A'")]), "M03-03": N([(None, "A"), ("AND", "A' B")], "OR"), "M03-04": N([("AND", "A B' C"), ("AND", "A' B C")], "OR"), "M03-06": N([(None, "A"), ("AND", "A B")], "OR"),
     "M05-05": N([("AND", "A B"), ("AND", "B C"), ("AND", "A C")], "OR"), "M05-07": one(nand_xor, 142), "F1-03-01": N([("AND", "A B"), ("AND", "A' C"), ("AND", "B C")], "OR"), "F1-03-03": N([("AND", "A B'"), ("AND", "B C"), ("AND", "A' C")], "OR"),
     "F1-05-02": one(nand_or, 122), "F3-03-02": N([("OR", "A B"), ("OR", "A C")], "AND"), "F3-05-01": one(nand_and, 72), "F3-05-03": N([("AND", "A B'"), ("AND", "A' B")], "OR")}
F = {"m3_analysis": N([("AND", "A B'"), ("NAND", "B C"), ("AND", "A' C")], "OR"), "m3_sop": N([("AND", "A' B C'"), ("AND", "B' C"), ("AND", "A C")], "OR"), "m5_xor": Q["F3-05-03"], "m5_maj": Q["M05-05"],
     "m5_hazard": N([("AND", "A B'"), ("AND", "B C"), ("AND", "A C")], "OR"), "m5_univ": univ()}

if __name__ == "__main__":
    for n, s in F.items():
        for d in ("content", "reviewers"): (ROOT / d / "de1" / "fig" / f"{n}.svg").write_text(s, encoding="utf8")
    p = ROOT / "reviewers/de1/data/questions.json"; raw = p.read_text(encoding="utf8"); d = json.loads(raw); hub = ROOT / "content/de1/course.js"; h = hub.read_text(encoding="utf8"); n = m = 0; E = lambda s: json.dumps(s, ensure_ascii=False)[1:-1]
    for it in [i for v in d["quizzes"].values() for i in v] + [i for f in d["finals"] for i in f]:
        if it["id"] in Q and it["fig"] != Q[it["id"]]:
            i = raw.index(json.dumps(it["id"])); a, b = E(it["fig"]), E(Q[it["id"]]); assert a in raw[i:]; raw = raw[:i] + raw[i:].replace(a, b, 1); n += 1
            if a in h: h = h.replace(a, b); m += 1
    p.write_text(raw, encoding="utf8"); hub.write_text(h, encoding="utf8"); print(n, "question figures,", m, "in the hub copy,", len(F), "lesson figures")
