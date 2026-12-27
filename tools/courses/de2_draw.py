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
@d("flg", "acq")
def _(v): q = Q("Two bytes in binary"); b = lambda x: list(f"{x:08b}"); cells(q, 0, 0, b(v.a), 22, 24, tops=[str(7 - i) for i in range(8)]); cells(q, 0, 32, b(v.b), 22, 24); q.tx(-8, 48, "−" if getattr(v, "s", 0) is True else "+", "e", b=True); q.ln((-14, 64), (178, 64)); q.tx(88, 82, "?", c=RED, b=True); return q
@d("pipe")
def _(v):
    q = Q("Instructions in a pipeline"); k = min(v.k, 5)
    for i in range(3): [(q.rc(26 * (i + j), i * 22, 26, 20, [LB, LY, LG, LR, "#dff0e0"][j % 5], GREY, 1), q.tx(26 * (i + j) + 13, i * 22 + 14.5, f"S{j + 1}", z=11)) for j in range(k)]; q.tx(-6, i * 22 + 15, f"I{i + 1}", "e", z=12)
    q.ar((0, 78), (26 * (k + 2) + 10, 78), c="#555"); q.tx(26 * (k + 2) + 15, 82, "clocks", "s", z=12); return q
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
@d("cw")
def _(v): q = Q("Mode word of the 8255"); k = hasattr(v, "f") and v.v; val = list(f"{v.v:08b}") if "cw" == "" else ["1", "0", "0", "A", "C_u", "0", "B", "C_l"]; cells(q, 0, 0, val, 30, 28, tops=[f"D{7 - i}" for i in range(8)], fill=[LR, LG, LG, LB, LB, LG, LB, LB]); q.tx(120, 48, "1 = input, 0 = output", z=12, c="#555"); return q
@d("ledr")
def _(v): q = Q("LED on an output pin"); q.rc(0, -16, 50, 32, LB, BLUE, r=3); q.tx(25, 5, f"{n(v.V)} V"); q.res((50, 0), (120, 0), "R = ?", "t"); q.ln((120, 0), (150, 0), (150, 14)); q.ln((139, 14), (161, 14), (150, 32), close=True, fill=LR, c=RED); q.ln((139, 32), (161, 32), c=RED, w=2.2); q.ln((150, 32), (150, 50)); q.ln((138, 50), (162, 50), w=2.2); q.tx(170, 28, f"{n(v.vf)} V, {v.i} mA", "s"); return q
@d("seg7")
def _(v):
    q = Q("Seven-segment display"); S = dict(a=((6, 0), (44, 0)), b=((50, 5), (50, 38)), c=((50, 48), (50, 81)), d=((6, 86), (44, 86)), e=((0, 48), (0, 81)), f=((0, 5), (0, 38)), g=((6, 43), (44, 43))); P = dict(a=(25, 14), b=(41, 26), c=(41, 69), d=(25, 81), e=(9, 69), f=(9, 26), g=(25, 57))
    for k, (p, r) in S.items(): q.ln(p, r, c=RED, w=5.5); q.tx(*P[k], k, z=11)
    q.tx(72, 38, f"show {v.d}", "s", b=True); q.tx(72, 58, "bit 0 = a … bit 6 = g", "s", z=12, c="#555"); return q
@d("spq")
def _(v): q = Q("Stack"); mem(q, 0, 0, [("", "", 0), ("", "", 0), (hx(v.s), "SP before", 1)]); q.ar((112, 62), (112, 8), c=RED); q.tx(119, 22, "PUSH: −2", "s", RED, 12); q.ar((200, 8), (200, 62), c=GREEN); q.tx(207, 52, "POP: +2", "s", GREEN, 12); return q
@d("pullc")
def _(v): q = Q("Key with a pull-up"); q.tx(40, -6, f"{n(v.V)} V"); q.res((40, 0), (40, 50), f"{n(v.R)} kΩ", "l"); q.ln((40, 50), (110, 50)); q.rc(110, 34, 58, 32, LB, BLUE, r=3); q.tx(139, 55, "MCU"); q.ln((40, 50), (40, 66)); q.dot(40, 68, INK, 2.6); q.dot(40, 92, INK, 2.6); q.ln((40, 92), (56, 70), w=2); q.ln((40, 92), (40, 104)); q.ln((28, 104), (52, 104), w=2.2); q.tx(62, 86, "key", "s", z=12); return q
@d("frm")
def _(v): q = Q("UART frame"); L = ["start"] + [f"D{i}" for i in range(8)] + (["par"] if v.p else []) + ["stop"]; x = 0; [None for _ in L]; w = [32] + [22] * 8 + ([28] if v.p else []) + [32]; [(q.rc(sum(w[:i]), 0, w[i], 26, LR if t in ("start", "stop") else LY if t == "par" else LB, GREY, 1), q.tx(sum(w[:i]) + w[i] / 2, 17, t, z=10.5)) for i, t in enumerate(L)]; q.tx(sum(w) / 2, 44, f"{v.b} baud", z=12); return q
@d("i2ct")
def _(v): q = Q("I²C transfer"); L = [("S", 20, LG), ("address + W", 82, LY), ("ACK", 32, LR), ("data", 60, LB), ("ACK", 32, LR), ("P", 20, LG)]; x = 0; [(q.rc(sum(a[1] for a in L[:i]), 0, w, 26, f, GREY, 1), q.tx(sum(a[1] for a in L[:i]) + w / 2, 17, t, z=11)) for i, (t, w, f) in enumerate(L)]; q.dim((134, 38), (226, 38), f"× {v.n}"); return q
@d("iavg")
def _(v): q = Q("Current of a sensor node"); [q.ln((x, 44), (x, 0), (x + 26, 0), (x + 26, 44), (x + 130, 44), c=BLUE, w=2) for x in (0, 130)]; q.tx(-6, 5, f"{v.a} mA", "e"); q.tx(80, 38, f"{n(v.s)} μA", z=12); q.dim((0, 58), (130, 58), f"{v.T} s"); q.dim((130, -10), (156, -10), "", 1); q.tx(143, -16, f"{n(v.on)} s", z=12); return q
@d("rbq")
def _(v):
    q = Q("Transistor switch"); q.rc(0, 34, 50, 32, LB, BLUE, r=3); q.tx(25, 55, f"{n(v.V)} V"); q.res((50, 50), (112, 50), "R_B = ?", "t"); q.ln((112, 50), (124, 50)); q.ln((124, 34), (124, 66), w=3); q.ln((124, 42), (146, 28), (146, 12)); q.ar((124, 58), (146, 74), w=1.6); q.ln((146, 74), (146, 88)); q.ln((134, 88), (158, 88), w=2.2); q.rc(126, -16, 40, 28, LY, ORANGE, r=3); q.tx(174, 2, f"relay, {v.I_} mA", "s", z=12); q.ln((146, -16), (146, -26)); return q

@d("rot", "lg85")
def _(v):
    q = Q("One byte, bit by bit"); cells(q, 0, 0, list(f"{v.a:08b}"), 26, 26, tops=[str(7 - i) for i in range(8)])
    if hasattr(v, "m"): cells(q, 0, 34, list(f"{v.m:08b}"), 26, 26, LY, ORANGE); q.tx(216, 40, {"ANI": "AND", "ORI": "OR", "XRI": "XOR"}[v.o] + "  ", "s", b=True)
    else: L = v.o in ("RLC", "RAL"); q.rc(-52, 0, 30, 26, LY, ORANGE, 1.2); q.tx(-37, 17, str(v.k)); q.tx(-37, -5, "CY", z=10.5, c="#666"); q.ar(*((208, 42), (0, 42)) if L else ((0, 42), (208, 42)), c=RED); q.tx(104, 58, v.o, c=RED)
    return q
@d("stk")
def _(v): q = Q("Stack after three pushes"); f = lambda x: f"{x:04X}H"; mem(q, 0, 0, [("SP →", f"{f(v.z)} (HL)", 1), ("", f"{f(v.y)} (DE)", 1), ("", f"{f(v.x)} (BC)", 1)], 118); q.tx(128, 17, "top", "s", c=RED); return q
@d("endi")
def _(v): q = Q("Two bytes in memory"); mem(q, 0, 0, [(hx(v.a), hx(v.x, 2) if v.k else "", 1), (hx(v.a + 1), hx(v.y, 2) if v.k else "?", 1)]); q.rc(150, 8, 90, 32, LB, BLUE, 1.3); q.tx(195, 29, "HL = ?" if v.k else hx(v.v)); q.ar((95, 24), (150, 24)) if v.k else q.ar((150, 24), (95, 24)); return q
@d("pllq", "plln")
def _(v):
    q = Q("PLL of the STM32F4"); w = 42; L = [f"÷ {v.M}", "×", f"÷ {v.P_}"]; L[1] = f"× {v.N_}" if hasattr(v, "N_") else "× N ?"; x = 0; q.tx(-24, 22, f"{v.h} MHz", "e")
    for i, t in enumerate(L): q.ar((x - 18, 18), (x, 18)); q.rc(x, 0, 62, 36, [LB, LY, LB][i], [BLUE, ORANGE, BLUE][i], r=4); q.tx(x + 31, 23, t); x += 80
    q.ar((x - 18, 18), (x, 18)); q.tx(x + 5, 22, f"{v.f} MHz" if hasattr(v, "f") else "?", "s", b=True); return q
@d("moder")
def _(v): q = Q("Two mode bits of a pin"); m = min(max(v.n, 1), 14); [(q.rc(i * 62, 0, 62, 26, LR if m + 1 - i == v.n else LB, BLUE, 1.2), q.tx(i * 62 + 31, 17, f"pin {m + 1 - i}", z=12), q.tx(i * 62 + 31, 42, f"bits {2 * (m + 1 - i) + 1}, {2 * (m + 1 - i)}", z=10.5, c="#666")) for i in range(3)]; q.tx(-8, 17, "MODER  …  ", "e", z=12); return q
@d("bsrr", "bs2")
def _(v): q = Q("BSRR register"); q.rc(0, 0, 130, 28, LR, RED, 1.2); q.rc(130, 0, 130, 28, "#dff0e0", GREEN, 1.2); q.tx(65, 19, "reset pins 15…0", z=12); q.tx(195, 19, "set pins 15…0", z=12); q.tx(0, -5, "31", "s", z=10.5, c="#666"); q.tx(128, -5, "16", "e", z=10.5, c="#666"); q.tx(133, -5, "15", "s", z=10.5, c="#666"); q.tx(260, -5, "0", "e", z=10.5, c="#666"); return q
@d("updt", "arrq")
def _(v):
    q = Q("Timer counter"); [q.ln((i * 70, 44), (i * 70 + 70, 0), (i * 70 + 70, 44), c=BLUE, w=2) for i in range(3)]; q.ln((0, 0), (215, 0), c=GREY, w=1, d="4 3"); q.tx(-6, 4, f"ARR = {v.a}" if hasattr(v, "a") else "ARR = ?", "e", z=12); q.tx(-6, 48, "0", "e", z=12); q.dim((70, 58), (140, 58), f"{1000 / v.q:g} ms" if hasattr(v, "q") else "T"); return q
@d("dut")
def _(v):
    q = Q("PWM output"); T = 80
    for i in range(3): x = i * T; q.ln((x, 40), (x, 0), (x + v.D * T, 0), (x + v.D * T, 40), (x + T, 40), c=BLUE, w=2)
    q.dim((0, 54), (T, 54), f"{v.a} + 1"); q.dim((T, -10), (T + v.D * T, -10), "", 1); q.tx(T + v.D * T / 2, -16, "CCR = ?" if v.k == 1 else f"CCR = {v.cc}", z=12); return q
@d("servo")
def _(v): q = Q("Servo pulse"); q.ln((0, 40), (20, 40), (20, 0), (50, 0), (50, 40), (200, 40), (200, 0), (230, 0), (230, 40), (245, 40), c=BLUE, w=2); q.dim((20, -10), (50, -10), "", 1); q.tx(35, -16, f"{n(v.t)} ms", z=12); q.dim((20, 54), (200, 54), "20 ms"); return q
@d("capt")
def _(v): q = Q("Two captures"); q.ln((0, 34), (30, 34), (30, 0), (75, 0), (75, 34), (130, 34), (130, 0), (175, 0), (175, 34), (200, 34), c=BLUE, w=2); [(q.ar((x, 62), (x, 40), c=RED), q.tx(x, 77, str(t), c=RED, z=12)) for x, t in ((30, v.a), (130, v.b))]; q.dim((30, -10), (130, -10), "", 1); q.tx(80, -16, "one period", z=12); return q
@d("adcq", "adcv", "lm35")
def _(v): q = Q("ADC"); N_ = getattr(v, "n", 12); t = f"{n(v.x)} V" if hasattr(v, "x") else "LM35, ? °C" if hasattr(v, "T") else "? V"; q.ar((-30, 22), (0, 22)); q.tx(-35, 26, t, "e"); q.rc(0, 0, 90, 44, LB, BLUE, r=4); q.tx(45, 27, f"{N_}-bit ADC"); q.ar((90, 22), (120, 22)); q.tx(125, 26, "?" if hasattr(v, "x") else str(v.d), "s"); q.ar((45, 72), (45, 44)); q.tx(45, 86, f"V_{{ref}} = {n(getattr(v, 'V', 3.3) if hasattr(v, 'n') else 3.3)} V"); return q
@d("alias")
def _(v):
    q = Q("Samples of a signal"); W = 220; F = v.f / v.fs; q.ln((0, 0), (W + 8, 0), c=GREY, w=1); q.cv(lambda x: math.sin(2 * math.pi * F * x), 0, 8, lambda x: x * W / 8, lambda y: -30 * y, k=300) if False else q.ln(*[(i * W / 320, -30 * math.sin(2 * math.pi * F * i / 40)) for i in range(321)], c=BLUE, w=1.5); [q.dot(i * W / 8, -30 * math.sin(2 * math.pi * F * i), RED, 3.6) for i in range(9)]; q.tx(W / 2, 50, "red dots: the samples", z=12, c=RED); return q
@d("canb")
def _(v):
    q = Q("Time quanta of a CAN bit"); T = 1 + v.a + v.b; w = 230 / T; [q.rc(i * w, 0, w, 24, LG if i == 0 else LB if i <= v.a else LY, GREY, 1) for i in range(T)]; q.tx(w / 2, -6, "sync", z=10.5); q.tx(w * (1 + v.a / 2), 42, f"TS1 = {v.a}"); q.tx(w * (1 + v.a + v.b / 2) + 14, 42, f"TS2 = {v.b}"); x = w * (1 + v.a); q.ar((x, -20), (x, -2), c=RED); q.tx(x, -25, "sample", c=RED, z=12); return q
@d("arb")
def _(v): q = Q("Three CAN nodes on one bus"); [q.ln((-10, y), (250, y), c=ORANGE, w=2.2) for y in (46, 56)]; [(q.rc(i * 84, 0, 72, 28, LB, BLUE, r=4), q.tx(i * 84 + 36, 19, hx(v.L[i], 3)), q.ln((i * 84 + 28, 28), (i * 84 + 28, 46), w=1.3), q.ln((i * 84 + 44, 28), (i * 84 + 44, 56), w=1.3)) for i in range(3)]; q.res((-10, 46), (-10, 56), "", "l") if False else [q.tx(x, 76, "120 Ω", z=11.5, c="#8a4d00") for x in (0, 240)]; return q
@d("rpu")
def _(v): q = Q("I²C bus with pull-ups"); [(q.res((x, 0), (x, 42), "", "r"), q.ln((x, 42), (x, y))) for x, y in ((60, 50), (90, 66))]; q.ln((50, 0), (100, 0)); q.tx(75, -7, "V_{DD}"); q.ln((20, 50), (220, 50), c=BLUE, w=2); q.ln((20, 66), (220, 66), c=RED, w=2); q.tx(14, 54, "SCL", "e", BLUE, 12); q.tx(14, 70, "SDA", "e", RED, 12); [(q.rc(x, 80, 44, 24, LG, GREY, r=3), q.ln((x + 14, 80), (x + 14, 66)), q.ln((x + 30, 80), (x + 30, 50))) for x in (110, 170)]; return q
@d("resp")
def _(v):
    q = Q("Tasks as a table"); [(q.rc(0, i * 25, 58, 25, [LB, LY, LR][i], GREY, 1), q.tx(29, i * 25 + 17, f"task {i + 1}", z=12), q.rc(58, i * 25, 66, 25, "#fff", GREY, 1), q.tx(91, i * 25 + 17, f"C = {a}"), q.rc(124, i * 25, 66, 25, "#fff", GREY, 1), q.tx(157, i * 25 + 17, f"T = {b}")) for i, (a, b) in enumerate(((v.C_[0], v.T_[0]), (v.C_[1], v.T_[1]), (v.c3, v.T3)))]; q.ar((206, 70), (206, 4), c=GREEN); q.tx(213, 40, "higher priority", "s", GREEN, 12); return q
