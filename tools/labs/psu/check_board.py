"""Checks your KiCad project of the final project: values, connections, and the layout rules of a switching converter.

  python3 check_board.py            (reads board/converter.kicad_sch and board/converter.kicad_pcb)

Save both files in KiCad first. In the board editor, press B before you save: this fills the copper areas.
Reads files of KiCad 7 and newer. Needs only Python."""
import math, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ files of KiCad are nested lists
def read(path):
    stack = [[]]
    for m in re.finditer(r'"((?:\\.|[^"\\])*)"|([()])|([^\s()"]+)', open(path, encoding="utf-8").read()):
        if m[2] == "(": stack.append([])
        elif m[2] == ")": x = stack.pop(); stack[-1].append(x)
        else: stack[-1].append(m[1] if m[1] is not None else m[3])
    return stack[0][0]
def all_(x, key): return [y for y in x if isinstance(y, list) and y and y[0] == key]
def one(x, key, no=None): y = all_(x, key); return y[0][1:] if y else no
def num(v):
    m = re.match(r"\s*([\d.]+)\s*([pnuµmkKMR]?)(\d*)", v)
    if not m: return None
    return float(m[1] + ("." + m[3] if m[3] else "")) * {"p": 1e-12, "n": 1e-9, "u": 1e-6, "µ": 1e-6, "m": 1e-3, "k": 1e3, "K": 1e3, "M": 1e6}.get(m[2], 1)

# ------------------------------------------------------------------ geometry: a shape is a list of points and a radius
def seg(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; n = dx * dx + dy * dy; t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / n)) if n else 0; return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)
def inside(p, q):
    r = False
    for (x1, y1), (x2, y2) in zip(q, q[1:] + q[:1]):
        if (y1 > p[1]) != (y2 > p[1]) and p[0] < (x2 - x1) * (p[1] - y1) / (y2 - y1) + x1: r = not r
    return r
def cross(a, b, c, d):
    o = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]); return o(a, b, c) * o(a, b, d) < 0 and o(c, d, a) * o(c, d, b) < 0
def edges(q): return list(zip(q, q[1:] + q[:1])) if len(q) > 2 else [(q[0], q[-1])]
class Shape:
    def __init__(s, kind, net, layers, pts, r=0, ref="", width=9): s.kind, s.net, s.layers, s.pts, s.r, s.ref, s.width = kind, net, layers, pts, r, ref, width; xs, ys = [p[0] for p in pts], [p[1] for p in pts]; s.box = min(xs) - r, min(ys) - r, max(xs) + r, max(ys) + r
    def gap(s, o, far=1.0):
        """Smallest distance between two shapes. 0: they touch. Shapes that are far away: far."""
        a, b = s.box, o.box
        if a[0] - b[2] > far or b[0] - a[2] > far or a[1] - b[3] > far or b[1] - a[3] > far: return far
        if len(s.pts) > 2 and inside(o.pts[0], s.pts) or len(o.pts) > 2 and inside(s.pts[0], o.pts): return 0
        x0, y0, x1, y1 = max(a[0], b[0]) - far, max(a[1], b[1]) - far, min(a[2], b[2]) + far, min(a[3], b[3]) + far; near = lambda e: max(e[0][0], e[1][0]) >= x0 and min(e[0][0], e[1][0]) <= x1 and max(e[0][1], e[1][1]) >= y0 and min(e[0][1], e[1][1]) <= y1
        d = far + s.r + o.r; E, F = [e for e in edges(s.pts) if near(e)], [e for e in edges(o.pts) if near(e)]
        for u in E:
            for v in F:
                if cross(*u, *v): return 0
                d = min(d, seg(u[0], *v), seg(u[1], *v), seg(v[0], *u), seg(v[1], *u))
        return max(0, d - s.r - o.r)
def area(q): return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(q, q[1:] + q[:1]))) / 2

def load(path):
    b = read(path); names = {n[1]: n[2] for n in all_(b, "net") if len(n) > 2}; val = lambda x: (lambda n: "" if not n else n[-1] if len(n) > 1 else names.get(n[0], n[0]))(one(x, "net")); S, parts, outline = [], {}, []
    f2 = lambda q: (float(q[0]), float(q[1]))
    for f in all_(b, "footprint"):
        ref = next((p[2] for p in all_(f, "property") if p[1] == "Reference"), None) or next((t[2] for t in all_(f, "fp_text") if t[1] == "reference"), "?"); value = next((p[2] for p in all_(f, "property") if p[1] == "Value"), None) or next((t[2] for t in all_(f, "fp_text") if t[1] == "value"), "?")
        q = one(f, "at"); x, y = f2(q); a = math.radians(float(q[2]) if len(q) > 2 else 0); parts[ref] = dict(value=value, at=(x, y), pads={}, name=f[1])
        for p in all_(f, "pad"):
            z = one(p, "at"); px, py = f2(z); t = math.radians(float(z[2]) if len(z) > 2 else 0); w, h = f2(one(p, "size")); cx, cy = x + px * math.cos(a) + py * math.sin(a), y - px * math.sin(a) + py * math.cos(a); L = {l for l in ("F.Cu", "B.Cu") if l in one(p, "layers") or "*.Cu" in one(p, "layers")}
            if not L: continue
            if p[3] == "circle": s = Shape("pad", val(p), L, [(cx, cy)] * 2, w / 2, ref)
            else: r = min(w, h) * .2 if p[3] == "roundrect" else min(w, h) * .499 if p[3] == "oval" else 0; s = Shape("pad", val(p), L, [(cx + u * math.cos(t) + v * math.sin(t), cy - u * math.sin(t) + v * math.cos(t)) for u, v in ((w / 2 - r, h / 2 - r), (r - w / 2, h / 2 - r), (r - w / 2, r - h / 2), (w / 2 - r, r - h / 2))], r, ref)
            s.at = (cx, cy); s.size = (w, h); parts[ref]["pads"][p[1]] = s; S.append(s)
    for t in all_(b, "segment") + all_(b, "arc"): S.append(Shape("track", val(t), {one(t, "layer")[0]}, [f2(one(t, "start")), f2(one(t, "end"))], float(one(t, "width")[0]) / 2, width=float(one(t, "width")[0])))
    for v in all_(b, "via"): S.append(Shape("via", val(v), {"F.Cu", "B.Cu"}, [f2(one(v, "at"))] * 2, float(one(v, "size")[0]) / 2))
    zones = []
    for z in all_(b, "zone"):
        if all_(z, "keepout"): continue
        n = one(z, "net_name", [""])[0] or val(z)
        for q in all_(z, "filled_polygon"): s = Shape("zone", n, {(one(q, "layer") or one(z, "layer"))[0]}, [f2(p[1:]) for p in all_(all_(q, "pts")[0], "xy")]); S.append(s); zones.append(s)
        if not all_(z, "filled_polygon"): zones.append(None)
    for k in ("gr_line", "gr_rect", "gr_arc"):
        for g in all_(b, k):
            if one(g, "layer") == ["Edge.Cuts"]: outline += [f2(one(g, "start")), f2(one(g, "end"))]
    return S, parts, zones, outline
def groups(S, ok=lambda s: True):
    """Which pieces of copper of the same net touch each other: a number for each piece."""
    T = [s for s in S if ok(s)]; g = {id(s): i for i, s in enumerate(T)}
    def top(i):
        while T_[i] != i: T_[i] = T_[T_[i]]; i = T_[i]
        return i
    T_ = list(range(len(T)))
    for i, a in enumerate(T):
        for j in range(i):
            c = T[j]
            if a.net and a.net == c.net and a.layers & c.layers and top(i) != top(j) and a.gap(c, .01) <= .001: T_[top(i)] = top(j)
    return {k: top(i) for k, i in g.items()}

def main():
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "board"); sch, pcb = os.path.join(d, "converter.kicad_sch"), os.path.join(d, "converter.kicad_pcb"); bad = []
    for f in (sch, pcb):
        if not os.path.isfile(f): print("I cannot find " + f + ". Give the folder of your project: python3 check_board.py board"); return 1
    def say(ok, good, wrong): print(("  ok    " if ok else "  WRONG ") + (good if ok else wrong)); bad.append(wrong) if not ok else None
    print("1. Schematic"); V = {}
    for s in all_(read(sch), "symbol"):
        p = {q[1]: q[2] for q in all_(s, "property")}
        if not p.get("Reference", "#").startswith("#"): V[p["Reference"]] = (p.get("Value", ""), p.get("Footprint", ""))
    need = ["J1", "F1", "C1", "U1", "R3", "C3", "L1", "R1", "R2", "C4", "C5", "J2"]; miss = [r for r in need if r not in V]
    if miss: print("  WRONG these parts are missing: " + ", ".join(miss)); return 1
    n = {r: num(V[r][0]) for r in ("C1", "C3", "C4", "C5", "L1", "R1", "R2")}
    if None in n.values(): print("  WRONG I cannot read the value of " + ", ".join(r for r in n if n[r] is None) + ". Write for example 22u or 52.3k"); return 1
    vo = .8 * (1 + n["R1"] / n["R2"]); say(abs(vo - 5) < .075, f"output voltage {vo:.2f} V", f"R1 and R2 give {vo:.2f} V. The chip has 0.8 V at FB")
    rip = 5 * (1 - 5 / 15) / (500e3 * n["L1"]); say(.3 <= rip <= .9, f"ripple in L1: {rip:.2f} A at 15 V", f"the ripple in L1 is {rip:.2f} A at 15 V and 500 kHz. Take 0.3 to 0.9 A")
    say(n["C1"] >= 9.9e-6, "input capacitor", "C1 is too small: the data sheet wants 10 µF or more"); say(n["C4"] + n["C5"] >= 40e-6, "output capacitors", "C4 and C5 together must have 44 µF"); say(abs(n["C3"] - 1e-7) < 1e-8, "capacitor for the upper switch", "C3 must be 100 nF")
    print("2. Board and schematic"); S, P, Z, O = load(pcb); miss = [r for r in V if r not in P]; say(not miss, "all parts are on the board", "not on the board: " + ", ".join(miss))
    if miss: return 1
    diff = [r for r in V if P[r]["value"] != V[r][0]]; say(not diff, "the same values in both", f"other values than in the schematic: {', '.join(diff)}. Tools, Update PCB from Schematic (F8)")
    if O: x0, y0, x1, y1 = min(p[0] for p in O), min(p[1] for p in O), max(p[0] for p in O), max(p[1] for p in O)
    else: print("  WRONG the board has no edge (layer Edge.Cuts)"); return 1
    out = sorted({s.ref for s in S if s.kind == "pad" and not (x0 + .3 <= s.box[0] and s.box[2] <= x1 - .3 and y0 + .3 <= s.box[1] and s.box[3] <= y1 - .3)}); say(not out, "all parts are inside the edge", "outside the board: " + ", ".join(out)); W, H = x1 - x0, y1 - y0; say(W * H <= 56 * 32, f"size {W:.1f} x {H:.1f} mm", f"the board has {W:.0f} x {H:.0f} mm: more than 56 x 32 mm")
    if out: print("\nPlace the parts first, then start me again."); return 1
    say(all(Z) and Z != [], "the copper areas are filled", "a copper area is empty, or there is none. Press B in the board editor, and save")
    G = groups(S); nets = {}
    for s in S:
        if s.kind == "pad" and s.net: nets.setdefault(s.net, []).append(s)
    openn = [f"{k.lstrip('/')} ({', '.join(sorted({s.ref for s in v}))})" for k, v in nets.items() if len({G[id(s)] for s in v}) > 1]; say(not openn, "all connections are made", "not completely connected: " + "; ".join(openn[:5]))
    close = [(a, b, a.gap(b)) for i, a in enumerate(S) for b in S[:i] if a.net != b.net and a.layers & b.layers and (a.kind, b.kind) != ("pad", "pad")]; close = [(a, b, g) for a, b, g in close if g < .148]; say(not close, "0.15 mm or more between all nets", "too close, or a short circuit: " + "; ".join(sorted({f"{a.net.lstrip('/')} and {b.net.lstrip('/')} ({g:.2f} mm)" for a, b, g in close})[:4]))
    print("3. Layout of the converter"); U, pad = P["U1"]["pads"], lambda r, i: P[r]["pads"][str(i)]
    net = lambda r, name: next((s for s in P[r]["pads"].values() if s.net.lstrip("/") == name), None); vin, gnd, sw, fb = U["3"], U["4"], U["5"], U["1"]; cv, cg = net("C1", vin.net.lstrip("/")), net("C1", "GND")
    if not cv or not cg: print("  WRONG C1 must be between the input of the chip and GND"); return 1
    a, b = vin.gap(cv, 30), gnd.gap(cg, 30); say(max(a, b) <= 2.5, f"input loop: C1 is {a:.1f} mm and {b:.1f} mm from the chip", f"input loop: from the pads of C1 to pin 3 and pin 4 there are {a:.1f} mm and {b:.1f} mm. 2.5 mm at most")
    k = groups(S, lambda s: s.kind in ("pad", "zone") or s.kind == "track" and s.width >= .99 or s.kind == "via"); wide = lambda *q: len({k[id(x)] for x in q}) == 1
    ways = {"input": (net("F1", vin.net.lstrip("/")), cv, vin), "switch node": (sw, net("L1", sw.net.lstrip("/"))), "output": (net("L1", "VOUT"), net("C4", "VOUT"), net("C5", "VOUT"), net("J2", "VOUT")), "from the plug to the fuse": (net("J1", "VIN_J"), net("F1", "VIN_J"))}
    thin = [w for w, q in ways.items() if None in q or not wide(*q)]; say(not thin, "wide copper where the large currents flow", "needs an area or a track of 1 mm or more: " + ", ".join(thin))
    A = sum(area(s.pts) for s in S if s.kind == "zone" and s.net == sw.net) + sum(math.dist(*s.pts) * s.width for s in S if s.kind == "track" and s.net == sw.net); say(A <= 60, f"small switch node: {A:.0f} mm²", f"the switch node has {A:.0f} mm² of copper. It is an antenna: 60 mm² at most")
    far = max(net(r, "FB").gap(fb, 60) if net(r, "FB") else 60 for r in ("R1", "R2")); say(far <= 4, "divider near the pin FB", f"R1 or R2 is {far:.1f} mm from the pin FB. 4 mm at most: this line is sensitive")
    dist = min([s.gap(o, 9) for s in S if s.net == fb.net and s.kind != "pad" for o in S if o.net == sw.net] or [0]); say(dist >= 1, f"FB stays {dist:.1f} mm away from the switch node", f"the track FB is {dist:.1f} mm from the switch node. 1 mm or more")
    back = sum(area(s.pts) for s in S if s.kind == "zone" and s.net == "GND" and "B.Cu" in s.layers) / (W * H); say(back >= .7, f"ground area on the back: {100 * back:.0f}%", f"the ground area on the back covers {100 * back:.0f}% of the board. 70% or more")
    v = sum(1 for s in S if s.kind == "via" and s.net == "GND" and min(s.gap(cg, 9), s.gap(gnd, 9)) <= 2.5); say(v >= 3, f"{v} vias to the ground beside C1 and the chip", f"only {v} vias to the ground within 2.5 mm of C1 and pin 4. 3 or more")
    c = shutil.which("kicad-cli")
    if c:
        r = subprocess.run([c, "pcb", "drc", "--severity-error", "--exit-code-violations", "-o", os.path.join(d, "drc.txt"), pcb], capture_output=True, text=True)
        if r.returncode in (0, 5): print("4. Design rules of KiCad"); say(r.returncode == 0, "0 errors", "KiCad found errors. Read board/drc.txt")
    if bad: print(f"\n{len(bad)} {'thing' if len(bad) == 1 else 'things'} to correct."); return 1
    print("\nYour board can be ordered.\nCODE 6350"); return 0
if __name__ == "__main__": sys.exit(main())
