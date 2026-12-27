"""Problem diagrams for Digital Electronics 2 (see qfig.py)."""
from qfig import *
DRAW = {}
def d(*names):
    def g(f): [DRAW.__setitem__(k, f) for k in names]; return f
    return g
hx = lambda x, k=4: f"{int(x):0{k}X}H"
def cells(q, x, y, L, w=30, h=26, fill=LB, c=BLUE, tops=None):
    for i, t in enumerate(L):
        q.rc(x + i * w, y, w, h, fill[i] if isinstance(fill, list) else fill, c, 1.2); q.tx(x + i * w + w / 2, y + h / 2 + 4.5, t); tops and q.tx(x + i * w + w / 2, y - 5, tops[i], z=10.5, c="#666")
def reg(q, x, y, name, val, w=84): q.tx(x - 6, y + 17, name, "e", b=True); q.rc(x, y, w, 25, LB, BLUE, 1.2); q.tx(x + w / 2, y + 17, val)
def mem(q, x, y, rows, w=92):
    for i, (a, t, k) in enumerate(rows): q.rc(x, y + i * 25, w, 25, LY if k else "#fff", GREY, 1.1); q.tx(x + w / 2, y + i * 25 + 17, t); a and q.tx(x - 7, y + i * 25 + 17, a, "e", z=12, c="#555")
@d("phys")
def _(v): q = Q("Segment and offset"); reg(q, 0, 0, "segment", hx(v.s)); reg(q, 0, 40, "offset", hx(v.o)); q.ci(150, 32, 13, LG); q.tx(150, 37, "+", b=True); q.ar((84, 12), (150, 12), (150, 19)); q.ar((84, 52), (150, 52), (150, 45)); q.tx(112, 6, "× 10H", z=11, c="#666"); q.ar((163, 32), (192, 32)); q.tx(198, 37, "? (20 bits)", "s", RED); return q
@d("flagq", "psf")
def _(v): q = Q("Two bytes in binary"); b = lambda x: list(f"{x:08b}"); cells(q, 0, 0, b(v.a), 22, 24, tops=[str(7 - i) for i in range(8)]); cells(q, 0, 32, b(v.b), 22, 24); q.tx(-8, 48, "−" if getattr(v, "s", 0) is True else "+", "e", b=True); q.ln((-14, 64), (178, 64)); q.tx(88, 82, "?", c=RED, b=True); return q
@d("pipe")
def _(v):
    q = Q("Instructions in a pipeline"); k = min(v.k, 5)
    for i in range(3): [(q.rc(26 * (i + j), i * 22, 26, 20, [LB, LY, LG, LR, "#dff0e0"][j % 5], GREY, 1), q.tx(26 * (i + j) + 13, i * 22 + 14.5, f"S{j + 1}", z=11)) for j in range(k)]; q.tx(-6, i * 22 + 15, f"I{i + 1}", "e", z=12)
    q.ar((0, 78), (26 * (k + 2) + 10, 78), c="#555"); q.tx(26 * (k + 2) + 15, 82, "clocks", "s", z=12); return q
@d("bcyc")
def _(v):
    q = Q("Clock periods of a bus cycle"); L = ["T1", "T2", "T3"] + ["Tw"] * v.w + ["T4"]; w = 34
    for i, t in enumerate(L): q.ln((i * w, 20), (i * w + w * 2 / 3, 20), (i * w + w * 2 / 3, 2), (i * w + w, 2), (i * w + w, 20), c=BLUE, w=1.8); q.tx(i * w + w / 2, 38, t, c=RED if t == "Tw" else INK, z=12)
    q.dim((0, 52), (len(L) * w, 52), "t = ?"); return q
@d("fano")
def _(v): q = Q("One output and many inputs"); G = lambda x, y, t: (q.ln((x, y - 13), (x, y + 13), (x + 26, y), close=True, fill=LB, c=BLUE), q.ci(x + 29, y, 3, "#fff", BLUE, 1.3)); G(0, 40, ""); q.ln((32, 40), (90, 40)); q.ln((90, 5), (90, 75)); [(q.ln((90, y), (116, y)), G(116, y, "")) for y in (5, 40, 75)]; q.tx(60, 32, f"{n(v.ol)} mA", z=11.5); q.tx(156, 9, f"{n(v.il)} mA each", "s", z=12); q.tx(156, 44, "…", "s"); return q
@d("rcb")
def _(v): q = Q("Open-drain line"); q.res((60, 0), (60, 52), f"{n(v.R)} kΩ", "r"); q.tx(60, -6, "V_{CC}"); q.ln((0, 52), (150, 52)); q.cap((120, 52), (120, 104), f"{v.C_} pF", "r"); q.ln((108, 104), (132, 104)); q.tx(-6, 56, "line", "e"); return q
def memmap(q, a, b, name, A, B): q.rc(0, 0, 96, 110, "#fff", GREY, 1.2); q.rc(0, 35, 96, 42, LB, BLUE, 1.4); q.tx(48, 61, name); q.tx(102, 47, A, "s", z=12); q.tx(102, 77, B, "s", z=12); return q
@d("endad")
def _(v): return memmap(Q("Memory map"), 0, 0, f"{v.k} KB", hx(v.a), "last address = ?")
@d("sizeq")
def _(v): return memmap(Q("Memory map"), 0, 0, "size = ?", hx(v.a), hx(v.a + v.s - 1))
@d("dec138")
def _(v):
    q = Q("74LS138 decoder"); q.rc(0, 0, 84, 124, LB, BLUE); q.tx(42, 66, "74LS138", z=12, b=True)
    for i, (a, t) in enumerate((("A15", "C"), ("A14", "B"), ("A13", "A"))): y = 24 + 34 * i; q.ln((-26, y), (0, y)); q.tx(-31, y + 4.5, a, "e", z=12); q.tx(6, y + 4.5, t, "s", z=11)
    for i in range(8): y = 10 + 15 * i; k = i == v.o; q.ln((84, y), (106, y), c=RED if k else INK, w=2.2 if k else 1.2); q.tx(111, y + 4, f"Y{i}", "s", RED if k else "#555", 11)
    return q
@d("cach")
def _(v): q = Q("Cache and main memory"); q.bk(0, 20, "CPU"); q.rc(82, 2, 74, 36, LY, ORANGE, r=4); q.tx(119, 25, "cache"); q.rc(214, 2, 84, 36, LG, GREY, r=4); q.tx(256, 25, "memory"); q.ar((46, 20), (82, 20)); q.ar((156, 20), (214, 20)); q.tx(119, 56, f"{v.a} ns", c=GREEN); q.tx(256, 56, f"{v.b} ns", c=RED); q.tx(119, -8, f"hits: {n(v.h * 100)}%", z=12); return q
@d("vec_")
def _(v): q = Q("Interrupt vector table"); T = v.t if v.k else None; mem(q, 0, 0, [("?" if v.k else hx(4 * v.t, 5), "IP low", 1), ("", "IP high", 1), ("", "CS low", 1), ("", "CS high", 1)]); q.tx(102, 58, f"type {hx(v.t, 2)}" if v.k else "type = ?", "s", RED); return q
@d("cw", "rcw")
def _(v): q = Q("Mode word of the 8255"); k = hasattr(v, "f") and v.v; val = list(f"{v.v:08b}") if "cw" == "" else ["1", "0", "0", "A", "C_u", "0", "B", "C_l"]; cells(q, 0, 0, val, 30, 28, tops=[f"D{7 - i}" for i in range(8)], fill=[LR, LG, LG, LB, LB, LG, LB, LB]); q.tx(120, 48, "1 = input, 0 = output", z=12, c="#555"); return q
@d("ledr")
def _(v): q = Q("LED on an output pin"); q.rc(0, -16, 50, 32, LB, BLUE, r=3); q.tx(25, 5, f"{n(v.V)} V"); q.res((50, 0), (120, 0), "R = ?", "t"); q.ln((120, 0), (150, 0), (150, 14)); q.ln((139, 14), (161, 14), (150, 32), close=True, fill=LR, c=RED); q.ln((139, 32), (161, 32), c=RED, w=2.2); q.ln((150, 32), (150, 50)); q.ln((138, 50), (162, 50), w=2.2); q.tx(170, 28, f"{n(v.vf)} V, {v.i} mA", "s"); return q
@d("seg7")
def _(v):
    q = Q("Seven-segment display"); S = dict(a=((6, 0), (44, 0)), b=((50, 5), (50, 38)), c=((50, 48), (50, 81)), d=((6, 86), (44, 86)), e=((0, 48), (0, 81)), f=((0, 5), (0, 38)), g=((6, 43), (44, 43))); P = dict(a=(25, 14), b=(41, 26), c=(41, 69), d=(25, 81), e=(9, 69), f=(9, 26), g=(25, 57))
    for k, (p, r) in S.items(): q.ln(p, r, c=RED, w=5.5); q.tx(*P[k], k, z=11)
    q.tx(72, 38, f"show {v.d}", "s", b=True); q.tx(72, 58, "bit 0 = a … bit 6 = g", "s", z=12, c="#555"); return q
@d("eaq")
def _(v): q = Q("Registers for an address"); reg(q, 0, 0, "DS", hx(v.s)); reg(q, 0, 32, "BX", hx(v.b)); reg(q, 0, 64, "SI", hx(v.i)); q.tx(100, 50, f"EA = BX + SI + {hx(v.d, 2)}", "s", z=12.5); return q
@d("endi")
def _(v): q = Q("Two bytes in memory"); mem(q, 0, 0, [(hx(v.a), hx(v.x, 2) if v.k else "", 1), (hx(v.a + 1), hx(v.y, 2) if v.k else "?", 1)]); q.rc(150, 8, 90, 32, LB, BLUE, 1.3); q.tx(195, 29, "AX = ?" if v.k else hx(v.v)); q.ar((95, 24), (150, 24)) if v.k else q.ar((150, 24), (95, 24)); return q
@d("shiftq", "maskq", "logicq")
def _(v):
    q = Q("One byte, bit by bit"); a = v.p if hasattr(v, "p") else v.a; cells(q, 0, 0, list(f"{a:08b}"), 26, 26, tops=[str(7 - i) for i in range(8)])
    if hasattr(v, "m"): cells(q, 0, 34, list(f"{v.m:08b}"), 26, 26, LY, ORANGE); q.tx(216, 40, v.o, "s", b=True)
    elif hasattr(v, "k"): (q.ar((208, 42), (0, 42), c=RED) if v.o in ("SHL", "ROL") else q.ar((0, 42), (208, 42), c=RED)); q.tx(104, 58, f"{v.o} by {v.k}", c=RED)
    else: x = 26 * (7 - v.n) + 13; q.ar((x, 46), (x, 28), c=RED); q.tx(x, 60, f"bit {v.n}", c=RED)
    return q
@d("trace2")
def _(v): q = Q("Stack after three pushes"); f = lambda x: f"{x:04X}H"; mem(q, 0, 0, [("SP →", f"{f(v.z)} (CX)", 1), ("", f"{f(v.y)} (BX)", 1), ("", f"{f(v.x)} (AX)", 1)], 118); q.tx(128, 17, "top", "s", c=RED); return q
@d("spq")
def _(v): q = Q("Stack"); mem(q, 0, 0, [("", "", 0), ("", "", 0), (hx(v.s), "SP before", 1)]); q.ar((112, 62), (112, 8), c=RED); q.tx(119, 22, "PUSH: −2", "s", RED, 12); q.ar((200, 8), (200, 62), c=GREEN); q.tx(207, 52, "POP: +2", "s", GREEN, 12); return q
@d("pullc")
def _(v): q = Q("Key with a pull-up"); q.tx(40, -6, f"{n(v.V)} V"); q.res((40, 0), (40, 50), f"{n(v.R)} kΩ", "l"); q.ln((40, 50), (110, 50)); q.rc(110, 34, 58, 32, LB, BLUE, r=3); q.tx(139, 55, "MCU"); q.ln((40, 50), (40, 66)); q.dot(40, 68, INK, 2.6); q.dot(40, 92, INK, 2.6); q.ln((40, 92), (56, 70), w=2); q.ln((40, 92), (40, 104)); q.ln((28, 104), (52, 104), w=2.2); q.tx(62, 86, "key", "s", z=12); return q
@d("ledon")
def _(v): q = Q("LEDs on a port"); [(q.ci(i * 28, 0, 9, LR if 7 - i in v.P_ else "#fff", RED if 7 - i in v.P_ else GREY), q.tx(i * 28, 24, str(7 - i), z=11.5)) for i in range(8)]; q.tx(98, 42, "red = must be on", z=12, c="#555"); return q
@d("duty")
def _(v):
    q = Q("PWM output"); D = (v.o + 1) / 256; T = 80
    for i in range(3): x = i * T; q.ln((x, 40), (x, 0), (x + D * T, 0), (x + D * T, 40), (x + T, 40), c=BLUE, w=2)
    q.dim((0, 54), (T, 54), "256 steps"); q.dim((T, -10), (T + D * T, -10), "", 1); q.tx(T + D * T / 2, -16, f"{v.o} + 1", z=12); q.tx(-6, 5, f"{n(v.V)} V", "e"); return q
@d("adcq", "adcv")
def _(v): q = Q("ADC"); q.ar((-30, 22), (0, 22)); q.tx(-35, 26, f"{n(v.x)} V" if hasattr(v, "x") else "? V", "e"); q.rc(0, 0, 90, 44, LB, BLUE, r=4); q.tx(45, 27, f"{v.n}-bit ADC"); q.ar((90, 22), (120, 22)); q.tx(125, 26, "?" if hasattr(v, "x") else str(v.d), "s"); q.ar((45, 72), (45, 44)); q.tx(45, 86, f"V_{{ref}} = {n(v.V)} V"); return q
@d("frm")
def _(v): q = Q("UART frame"); L = ["start"] + [f"D{i}" for i in range(8)] + (["par"] if v.p else []) + ["stop"]; x = 0; [None for _ in L]; w = [32] + [22] * 8 + ([28] if v.p else []) + [32]; [(q.rc(sum(w[:i]), 0, w[i], 26, LR if t in ("start", "stop") else LY if t == "par" else LB, GREY, 1), q.tx(sum(w[:i]) + w[i] / 2, 17, t, z=10.5)) for i, t in enumerate(L)]; q.tx(sum(w) / 2, 44, f"{v.b} baud", z=12); return q
@d("i2ct")
def _(v): q = Q("I²C transfer"); L = [("S", 20, LG), ("address + W", 82, LY), ("ACK", 32, LR), ("data", 60, LB), ("ACK", 32, LR), ("P", 20, LG)]; x = 0; [(q.rc(sum(a[1] for a in L[:i]), 0, w, 26, f, GREY, 1), q.tx(sum(a[1] for a in L[:i]) + w / 2, 17, t, z=11)) for i, (t, w, f) in enumerate(L)]; q.dim((134, 38), (226, 38), f"× {v.n}"); return q
@d("iavg")
def _(v): q = Q("Current of a sensor node"); [q.ln((x, 44), (x, 0), (x + 26, 0), (x + 26, 44), (x + 130, 44), c=BLUE, w=2) for x in (0, 130)]; q.tx(-6, 5, f"{v.a} mA", "e"); q.tx(80, 38, f"{n(v.s)} μA", z=12); q.dim((0, 58), (130, 58), f"{v.T} s"); q.dim((130, -10), (156, -10), "", 1); q.tx(143, -16, f"{n(v.on)} s", z=12); return q
@d("regh")
def _(v): q = Q("Linear regulator"); q.ar((-30, 18), (0, 18)); q.tx(-35, 22, f"{n(v.a)} V", "e"); q.rc(0, 0, 84, 36, LY, ORANGE, r=4); q.tx(42, 23, "regulator"); q.ar((84, 18), (116, 18)); q.tx(121, 22, f"{n(v.b)} V, {v.i} mA", "s"); q.ln((42, 36), (42, 50)); q.ln((30, 50), (54, 50), w=2.2); return q
@d("divd")
def _(v): q = Q("Resistor divider"); q.term(0, 0); q.tx(-8, 4, f"{n(v.V)} V", "e"); q.res((3, 0), (80, 0), f"{n(v.R1)} kΩ", "t"); q.ln((80, 0), (130, 0)); q.res((80, 0), (80, 56), f"{n(v.R2)} kΩ", "l"); q.ln((68, 56), (92, 56), w=2.2); q.rc(130, -16, 60, 32, LB, BLUE, r=3); q.tx(160, 5, "pin: ?"); return q
@d("rbq")
def _(v):
    q = Q("Transistor switch"); q.rc(0, 34, 50, 32, LB, BLUE, r=3); q.tx(25, 55, f"{n(v.V)} V"); q.res((50, 50), (112, 50), "R_B = ?", "t"); q.ln((112, 50), (124, 50)); q.ln((124, 34), (124, 66), w=3); q.ln((124, 42), (146, 28), (146, 12)); q.ar((124, 58), (146, 74), w=1.6); q.ln((146, 74), (146, 88)); q.ln((134, 88), (158, 88), w=2.2); q.rc(126, -16, 40, 28, LY, ORANGE, r=3); q.tx(174, 2, f"relay, {v.I_} mA", "s", z=12); q.ln((146, -16), (146, -26)); return q
