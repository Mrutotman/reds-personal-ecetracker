"""Figures of the digital IC labs."""
from labfig import *
S = "dic"
def rail(c, x0, x1, y, t="VDD"): L(c, (x0, y), (x1, y), lw=2.2); c.txt(((x0 + x1) / 2, y + .35), t, fs=10.5)
def inv(c, x, y, s=1, t=None): c.poly([(x, y + .5 * s), (x, y - .5 * s), (x + .9 * s, y)], fc="white"); c.circ((x + .9 * s + .1, y), .1); t and c.txt((x + .3 * s, y), t, fs=9.5); return x + .9 * s + .2
@lab(1, "The inverter, and its curve. VM is the point where input and output are equal.")
def f(k):
    c = Ckt(U=.42); mos(c, 2.2, 3.4, p=True); mos(c, 2.2, 1.2); L(c, (2.2, 2.5), (2.2, 2.1)); L(c, (1.1, 3.4), (.7, 3.4), (.7, 1.2), (1.1, 1.2)); L(c, (0, 2.3), (.7, 2.3)); c.term((0, 2.3), "in", "l"); L(c, (2.2, 2.3), (3.6, 2.3)); c.term((3.6, 2.3), "out", "r"); c.dot((.7, 2.3), (2.2, 2.3)); rail(c, 1.4, 3, 4.3); c.gnd((2.2, .3)); c.txt((2.5, 3.4), "WP", ha="left", c=RED, fs=10.5); c.txt((2.5, 1.2), "WN", ha="left", c=BLUE, fs=10.5)
    X, Y = 6.6, .2; c.axes(X - .3, X + 5.4, Y - .3, Y + 5, X, Y, "input", "output"); x = np.linspace(0, 1, 120); y = 1 / (1 + np.exp((x - .5) * 22)); c.plot(X + 4.6 * x, Y + 4.4 * y, c=BLUE, lw=2.4); c.plot(X + 4.4 * x, Y + 4.4 * x, c=GREY, ls="--"); c.circ((X + 2.27, Y + 2.24), .14, fc=RED, ec=RED, z=6); c.txt((X + 2.6, Y + 2.1), "VM", c=RED, ha="left"); c.save(S, k)
@lab(1, "The noise margins: how much disturbance a 0 and a 1 can take before the next gate reads them wrong.", "b")
def f(k):
    c = Ckt(U=.42)
    for x, P_, t in ((0, ((0, .5, "0", 0), (5.5, 6, "1", 0)), "output of gate 1"), (6.5, ((0, 2.1, "read as 0", 3), (2.1, 3.8, "not sure", 1), (3.8, 6, "read as 1", 3)), "input of gate 2")): [c.box(x, a, 3.4, b - a, n, fc=F[m][0], ec=F[m][1], fs=10.5, r=0) for a, b, n, m in P_]; c.txt((x + 1.7, -.5), t, fs=10.5)
    for a, b, t in ((.5, 2.1, "NML"), (3.8, 5.5, "NMH")): [L(c, (3.4, y), (6.5, y), c="#999", ls=":") for y in (a, b)]; c.arrow((4.9, a), (4.9, b), c=RED, both=True); c.txt((5.1, (a + b) / 2), t, c=RED, ha="left", fs=10.5)
    c.save(S, k)
@lab(2, "The NAND gate. To pull the output down, the current must go through two transistors in series.")
def f(k):
    c = Ckt(U=.42); mos(c, 1.4, 5.4, p=True); mos(c, 5, 5.4, p=True, flip=True); L(c, (1.4, 4.5), (1.4, 4), (5, 4), (5, 4.5)); mos(c, 3.2, 2.8); mos(c, 3.2, 1); L(c, (3.2, 4), (3.2, 3.7)); rail(c, 1, 5.4, 6.3); c.gnd((3.2, .1)); L(c, (5, 4), (7.4, 4)); c.term((7.4, 4), "out", "r"); [c.txt(p, t, fs=10.5, ha=h) for p, t, h in (((.1, 5.4), "A", "right"), ((6.3, 5.4), "B", "left"), ((1.9, 2.8), "A", "right"), ((1.9, 1), "B", "right"), ((3.5, 1.9), "node x", "left"))]; c.dot((3.2, 4), (5, 4)); ar(c, (5.6, 3.5), (5.6, .4), RED, 2.2); c.txt((5.9, 1.9), "current", c=RED, ha="left", fs=10.5); c.save(S, k)
@lab(2, "A chain of inverters for a large load: each one is larger than the one before.", "b")
def f(k):
    c = Ckt(U=.42); x = 0; L(c, (-1, 0), (0, 0))
    for s in (1, 1.7, 2.9): e = inv(c, x, 0, s); L(c, (e, 0), (e + .7, 0)); x = e + .7
    c.txt((x + .2, 0), "…"); L(c, (x + .5, 0), (x + 1.6, 0)); c.cap((x + 1.2, -2), (x + 1.2, 0), "large\nload", "r"); c.gnd((x + 1.2, -2)); c.save(S, k)
@lab(3, "The state diagram of the starter. The red arrows are not finished: where do they go?")
def f(k):
    c = Ckt(U=.42); X = (0, 3.5, 7, 11.2)
    for x, n, t in zip(X, ("S0", "S1", "S2", "S3"), ("nothing", "1", "10", "101")): c.circ((x, 0), .75, fc=LBLUE, ec=BLUE); c.txt((x, 0), n, bold=True); c.txt((x, -1.1), t, fs=10.5, c="#555")
    ar(c, (.75, 0), (2.75, 0)); c.txt((1.75, .3), "1"); ar(c, (4.25, 0), (6.25, 0)); c.txt((5.25, .3), "0")
    for x, n in ((0, "0"), (3.5, "1")): q = np.linspace(-.35 * pi, 1.35 * pi, 40)[::-1]; c.plot(x + .5 * np.cos(q), 1.1 + .5 * np.sin(q), c=INK, lw=1.4); ar(c, (x + .5 * math.cos(q[-2]), 1.1 + .5 * math.sin(q[-2])), (x + .27, .7), INK, 1.4); c.txt((x, 1.85), n)
    for x in (7, 11.2): [(ar(c, (x + d * .5, .55), (x + d * 1.1, 1.5), RED, 1.8), c.txt((x + d * 1.25, 1.85), t + " → ?", c=RED, fs=10.5)) for d, t in ((-1, "0"), (1, "1"))]
    c.save(S, k)
@lab(4, "The wire of wire.sp: ten small resistors and capacitors. The last capacitor is charged through all resistors.")
def f(k):
    c = Ckt(U=.42); inv(c, -1.2, 0, 1.2); c.res((.08, 0), (2.4, 0), "RD", "t")
    for i, x in enumerate((2.4, 4.8, 8.2)): c.res((x, 0), (x + 2.4, 0), ("R1", "R2", "R10")[i], "t"); c.cap((x + 2.4, -1.8), (x + 2.4, 0), ("C1", "C2", "C10")[i], "r" if 0 else "l"); c.gnd((x + 2.4, -1.8)); c.dot((x + 2.4, 0))
    c.txt((7.7, 0), "…", fs=14); L(c, (7.2, 0), (7.4, 0)); L(c, (8, 0), (8.2, 0)); L(c, (10.6, 0), (11.6, 0)); c.term((11.6, 0), "end", "r"); c.save(S, k)
@lab(4, "The voltages of wire.sp. The edge becomes slower along the wire.", "b")
def f(k):
    t, a0, b, e = spice("dic/wire.sp", ["tran 0.2p 1n", "v(in)", "v(w5)", "v(w10)"]); fig, a = plot(4.8, 2.5, "time", "voltage in V"); [a.plot(t * 1e12, y, c=q, lw=2, label=n) for y, q, n in ((a0, GREY, "input"), (b, BLUE, "middle"), (e, RED, "end"))]; a.legend(frameon=False, fontsize=10, loc="lower right"); a.set_xticks([]); a.set_xlim(-20, 900); fig.tight_layout(); figkit.save(fig, S, k)
@lab(5, "The 6T cell while it is read. The full bitline pushes current through the access transistor into the node that holds the 0.")
def f(k):
    c = Ckt(U=.42); 
    for x, fl in ((3.8, False), (7.6, True)): mos(c, x, 4, p=True, flip=fl) if 0 else None
    c.box(4.3, 3.1, 3, 1.1, "inverter 1  →", fc=F[0][0], ec=BLUE, fs=10.5); c.box(4.3, 1.1, 3, 1.1, "←  inverter 2", fc=F[0][0], ec=BLUE, fs=10.5); Q, B = 3.2, 8.4
    L(c, (4.3, 3.65), (Q, 3.65), (Q, 1.65), (4.3, 1.65)); L(c, (7.3, 3.65), (B, 3.65), (B, 1.65), (7.3, 1.65)); L(c, (Q, 2.65), (2.4, 2.65)); L(c, (B, 2.65), (9.2, 2.65)); c.dot((Q, 2.65), (B, 2.65)); c.txt((3.4, 2.65), "q = 0", ha="left", c=RED, fs=10.5); c.txt((8.2, 2.65), "qb = 1", ha="right", fs=10.5)
    for a, b, bl, t in ((1.2, 2.4, 0, "BL"), (9.2, 10.4, 11.6, "BLB")): L(c, (a, 2.65), (a, 2.95), (b, 2.95), (b, 2.65)); L(c, (a, 3.2), (b, 3.2)); L(c, ((a + b) / 2, 3.2), ((a + b) / 2, 5.4)); L(c, (bl, 0), (bl, 6.2), lw=2.4); L(c, (bl, 2.65), (a if bl == 0 else b, 2.65)); c.dot((bl, 2.65), ((a + b) / 2, 5.4)); c.txt((bl, 6.5), t)
    L(c, (-.6, 5.4), (12.2, 5.4), lw=2.4, c=GREEN); c.txt((5.8, 5.75), "word line WL", c=GREEN, fs=10.5); ar(c, (.4, 2.15), (2.8, 2.15), RED, 2); c.save(S, k)
@lab(5, "The read of the starter cell. Look at the small bump of q: it must stay small.", "b")
def f(k):
    t, q, qb, bl, wl = spice("dic/sram_read.sp", ["tran 1p 3n uic", "v(q)", "v(qb)", "v(bl)", "v(wl)"]); fig, a = plot(5, 2.7, "time", "voltage"); [a.plot(t * 1e9, y, c=u, lw=l, label=n, ls=s) for y, u, l, n, s in ((wl, GREEN, 1.4, "WL", "--"), (qb, GREY, 1.6, "qb", "-"), (bl, BLUE, 2, "BL", "-"), (q, RED, 2.4, "q", "-"))]; a.legend(frameon=False, fontsize=10, loc="center right"); a.set_xlim(.13, 3.6); bare(a); fig.tight_layout(); figkit.save(fig, S, k)
@lab(6, "The testbench sends the same inputs to your ALU and to a reference, and compares the answers.")
def f(k):
    c = Ckt(U=.42); bx(c, 0, 0, 2.6, 1.4, "random\na, b, op", 4); bx(c, 5.2, 1.3, 3, 1.2, "your ALU", 2); bx(c, 5.2, -1.3, 3, 1.2, "reference", 0); bx(c, 9.8, 0, 2, 1.2, "equal?", 3); ar(c, (1.3, .3), (3.7, 1.2)); ar(c, (1.3, -.3), (3.7, -1.2)); ar(c, (6.7, 1.2), (8.8, .3)); ar(c, (6.7, -1.2), (8.8, -.3)); ar(c, (10.8, 0), (11.8, 0)); c.txt((12, 0), "PASS", ha="left", c=GREEN, bold=True); c.save(S, k)
@lab(6, "Inside: all operations are ready at the same time, and op chooses one of them.", "a2")
def f(k):
    c = Ckt(U=.42)
    for i, (t, m) in enumerate((("add, sub", 2), ("and, or, xor", 3), ("shift", 0), ("compare", 4))): y = 3 - i * 1.15; bx(c, 3.4, y, 3, .85, t, m, 10.5); ar(c, (.9, y), (1.9, y), INK, 1.2); ar(c, (4.9, y), (6.8, y), INK, 1.2)
    L(c, (.9, 3), (.9, -.45), lw=2); c.txt((.6, 1.3), "a, b", ha="right"); c.poly([(6.8, 3.7), (6.8, -1.1), (7.8, -.4), (7.8, 3)], fc="white"); ar(c, (7.3, -1.7), (7.3, -.8)); c.txt((7.3, -2), "op"); ar(c, (7.8, 1.3), (9.6, 1.3)); c.txt((9.8, 1.3), "y, flags", ha="left"); c.save(S, k)
@lab(7, "Synthesis turns the text into gates and flip-flops. The report shows also what you did not want.")
def f(k):
    c = Ckt(U=.42); flowrow(c, [("Verilog\nlatch.v", 4, None), ("Yosys", 0, "synth.ys"), ("list of cells", 3, None), ("report", 2, "read it!")], w=2.5, g=1, h=1.3); c.save(S, k)
@lab(7, "A latch lets the input through while its gate is open. A flip-flop looks only at the clock edge.", "b")
def f(k):
    c = Ckt(U=.42); CK = [(0, 1), (1, 2), (0, 2), (1, 2), (0, 2), (1, 2), (0, 1)]; ck = lambda t: 1 if (t % 4) >= 1 and (t % 4) < 3 else 0; D = [(0, 1.6), (1, 1), (0, 2.8), (1, 1.2), (0, .5), (1, 3), (0, 1.9)]; ed = np.cumsum([0] + [l for _, l in D]); val = lambda t: D[min(6, np.searchsorted(ed, t, "right") - 1)][0]; T_ = np.arange(0, 12, .05); la, ff, l_, f_, o = [], [], 0, 0, 0
    for t in T_: c0 = ck(t); l_ = val(t) if c0 else l_; f_ = val(t) if c0 and not o else f_; o = c0; la.append(l_); ff.append(f_)
    for y, t, Y, m in ((3.9, "clock", [ck(t) for t in T_], GREY), (2.6, "input", [val(t) for t in T_], INK), (1.3, "latch", la, RED), (0, "flip-flop", ff, GREEN)): c.txt((-.3, y + .4), t, ha="right", fs=10.5); c.plot(np.repeat(T_, 2)[1:], y + .8 * np.repeat(Y, 2)[:-1], c=m, lw=2.1)
    [L(c, (x, -.2), (x, 4.9), c="#bbb", ls=":") for x in (1, 5, 9)]; c.save(S, k)
@lab(8, "A stuck-at-0 fault, and how a test finds it: first make the net 1 (excite), then let the change reach an output (propagate).")
def f(k):
    c = Ckt(U=.42)
    def nd(x, y): t = np.linspace(-pi / 2, pi / 2, 24); c.poly([(x, y - .7), (x + .7, y - .7)] + [(x + .7 + .7 * math.cos(v), y + .7 * math.sin(v)) for v in t] + [(x, y + .7)], fc="white"); c.circ((x + 1.52, y), .12); return x + 1.64
    e = nd(2.5, 0); L(c, (0, .35), (2.5, .35)); L(c, (0, -.35), (2.5, -.35)); g = nd(7, -.35); L(c, (e, 0), (7, 0)); L(c, (5, -.7), (7, -.7)); L(c, (g, -.35), (10.4, -.35)); c.term((10.4, -.35), "output", "r"); c.txt((5.5, .0), "✕", c=RED, fs=16); c.txt((5.5, .65), "stuck at 0", c=RED, fs=10.5); c.txt((3.2, -1.3), "excite: make it 1", c=BLUE, fs=10.5); c.txt((8.2, -1.6), "propagate", c=GREEN, fs=10.5); [c.txt((-.2, y), "?", ha="right") for y in (.35, -.35)]; c.txt((4.8, -.7), "?", ha="right"); c.save(S, k)
@lab(9, "One frame on the wire (example: the byte 8'h0F). The receiver looks at each bit in the middle.")
def f(k):
    c = Ckt(U=.42); B = [0, 1, 1, 1, 1, 0, 0, 0, 0, 1]; dig(c, 0, [(1, .8)] + [(v, 1) for v in B] + [(1, .6)], w=1.08, h=1.5)
    for i, v in enumerate(B): x = (.8 + i + .5) * 1.08; c.txt((x, 2.55), "start" if i == 0 else "stop" if i == 9 else str(i - 1), fs=10, c=RED if i in (0, 9) else "#555"); ar(c, (x, -.9), (x, -.15), GREEN, 1.3); L(c, (x - .54, -.1), (x - .54, 2.2), c="#ccc", ls=":")
    c.arrow((.86, -1.3), (1.94, -1.3), c="#555", both=True, lw=1.1, head=7); c.txt((2.2, -1.3), "DIV clocks", ha="left", fs=10.5); c.save(S, k)
@lab(9, "The three registers of the transmitter.", "a2")
def f(k):
    c = Ckt(U=.42); bx(c, 0, 0, 3.2, 1.3, "clock counter\n0 to DIV − 1", 4, 10.5); bx(c, 5, 0, 3.2, 1.3, "bit counter\n0 to 9", 2, 10.5); bx(c, 10, 0, 3.2, 1.3, "shift register", 0, 10.5); ar(c, (1.6, 0), (3.4, 0)); ar(c, (6.6, 0), (8.4, 0)); ar(c, (10, 1.7), (10, .65)); c.txt((10, 2), "data", fs=10.5); ar(c, (11.6, 0), (13, 0)); c.txt((13, .35), "tx"); c.save(S, k)
if __name__ == "__main__": go(S)
