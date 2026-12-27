"""Lesson figures for ECEN 362. Run: python3 tools/courses/arch_figs.py → content/arch/fig/*.svg"""
from figkit import *
from aic_figs import chain, L, B
FIG.clear(); S = "arch"
@fig
def parts():
    c = Ckt(U=.42); c.box(-1.8, -2, 7.4, 4, None, fc=F[4][0], ec=GREY); c.txt((1.9, 1.6), "Processor", bold=True, fs=11)
    for x, y, t, k in ((0, .4, "Control", 2), (0, -1.1, "Registers", 0), (3.8, .4, "ALU", 1), (3.8, -1.1, "Cache", 3)): bx(c, x, y, 2.6, 1, t, k, 10.5)
    bx(c, 9.2, .8, 3, 1.2, "Main memory", 3); bx(c, 9.2, -1.4, 3, 1.2, "Input, output", 4); L(c, (5.6, -.3), (6.8, -.3), c=BLUE, lw=3); L(c, (6.8, .8), (6.8, -1.4), c=BLUE, lw=3); L(c, (6.8, .8), (7.7, .8), c=BLUE, lw=3); L(c, (6.8, -1.4), (7.7, -1.4), c=BLUE, lw=3); c.txt((6.6, 1.3), "bus", c=BLUE, fs=10.5); c.save(S, "parts")
@fig
def stack():
    c = Ckt(U=.45)
    for i, (t, k) in enumerate((("caller's data", 4), ("saved ra", 1), ("saved s0", 0), ("local", 2), ("local", 2))): B(c, 0, -i, 4, 1, k, t)
    ar(c, (-1.6, .0), (-.1, 0), "#555"); c.txt((-1.7, 0), "old sp", ha="right", fs=10.5); ar(c, (-1.6, -4), (-.1, -4), RED); c.txt((-1.7, -4), "sp in the function", ha="right", fs=10.5, c=RED); ar(c, (5, 0), (5, -4), BLUE); c.txt((5.3, -2), "grows to\nlower addresses", ha="left", fs=10.5, c=BLUE); c.save(S, "stack")
@fig
def _float():
    c = Ckt(U=.42); x = 0
    for w, t, k, n_ in ((1, "1", 1, "S"), (4, "10000001", 2, "E: 8 bits"), (9, "10010000000000000000000", 0, "F: 23 bits")): B(c, x, 0, w, 1, k, t, 11); c.txt((x + w / 2, 1.4), n_, fs=11, bold=True); x += w
    c.txt((7, -.65), "−1.1001 (binary) × 2 to the power (129 − 127) = −6.25", fs=11); c.save(S, "float")
FIG["float"] = FIG.pop("_float")
@fig
def datapath():
    c = Ckt(U=.42)
    for x, t, k, w in ((0, "PC", 4, 1.2), (3, "Instruction\nmemory", 3, 2.4), (6.9, "Registers", 0, 2.4), (10.6, "ALU", 1, 1.7), (14.1, "Data\nmemory", 3, 2.2)): bx(c, x, 0, w, 1.9, t, k, 10.5)
    for a, b in ((.6, 1.8), (4.2, 5.7), (8.1, 9.75), (11.45, 13)): ar(c, (a, 0), (b, 0), BLUE, 1.8)
    L(c, (4.9, 0), (4.9, -1.9), (9.1, -1.9)); ar(c, (9.1, -1.9), (9.95, -.95)); c.txt((8.15, -1.55), "immediate", fs=10.5); L(c, (15.2, 0), (16.2, 0), (16.2, -2.9), (6.9, -2.9)); ar(c, (6.9, -2.9), (6.9, -.95)); c.txt((11.6, -2.6), "write back", fs=10.5); L(c, (12.2, 0), (12.2, 1.7), (16.2, 1.7), (16.2, 0)); c.txt((14.2, 2), "ALU result", fs=10.5); L(c, (.9, 0), (.9, 1.8), (-1.3, 1.8), (-1.3, 0)); ar(c, (-1.3, 0), (-.6, 0)); c.txt((-.2, 2.1), "+4 or branch", fs=10.5); c.dot((.9, 0), (4.9, 0), (12.2, 0), (16.2, 0)); c.save(S, "datapath")
@fig
def pipe():
    c = Ckt(U=.42); T_ = ["IF", "ID", "EX", "MEM", "WB"]; K = [0, 2, 1, 3, 4]
    for i, n_ in enumerate(("lw", "add", "sub", "and")):
        c.txt((-.4, -i * 1.1 + .45), n_, ha="right", fs=11, bold=True)
        for j in range(5): B(c, (i + j) * 1.6, -i * 1.1, 1.5, .9, K[j], T_[j])
    for j in range(8): c.txt((j * 1.6 + .75, 1.35), str(j + 1), fs=10.5, c="#555")
    c.txt((-.4, 1.35), "cycle", ha="right", fs=10.5, c="#555"); c.save(S, "pipe")
@fig
def cache():
    c = Ckt(U=.42)
    for x, w, t, k in ((0, 5, "tag", 1), (5, 3, "index", 2), (8, 2.4, "offset", 3)): B(c, x, 3, w, 1, k, t)
    for i in range(4): on = i == 2; [B(c, x, -i * .75, w, .7, k if on else 4, t if on else "") for x, w, t, k in ((1, .8, "V", 0), (1.85, 2.6, "tag", 1), (4.5, 5.6, "data block", 0))]
    L(c, (6.5, 3), (6.5, 2.2), (.1, 2.2), (.1, -1.15)); ar(c, (.1, -1.15), (.95, -1.15), ORANGE); c.txt((0, .6), "choose\nthe set", ha="right", fs=10.5); L(c, (2.5, 3), (2.5, 2.7), (-2.4, 2.7), (-2.4, -3.3), (2.65, -3.3), c=RED); ar(c, (3.1, -1.5), (3.1, -2.85), RED); c.circ((3.1, -3.3), .45); c.txt((3.1, -3.3), "=", fs=12); ar(c, (3.55, -3.3), (4.8, -3.3)); c.txt((4.9, -3.3), "hit or miss", ha="left", fs=10.5); c.save(S, "cache")
@fig
def vm():
    c = Ckt(U=.42); B(c, 0, 3, 5, 1, 0, "page number"); B(c, 5, 3, 3, 1, 3, "offset"); c.txt((-.3, 3.5), "virtual", ha="right", fs=10.5); bx(c, 2.5, .6, 4, 1.4, "TLB, page table", 2); ar(c, (2.5, 3), (2.5, 1.3), BLUE); ar(c, (2.5, -.1), (2.5, -1.6), BLUE); ar(c, (6.5, 3), (6.5, -1.6), GREEN); B(c, 0, -2.7, 5, 1, 1, "frame number"); B(c, 5, -2.7, 3, 1, 3, "offset"); c.txt((-.3, -2.2), "physical", ha="right", fs=10.5); c.txt((6.8, .6), "not changed", ha="left", fs=10.5, c=GREEN); c.save(S, "vm")
@fig
def dma():
    c = Ckt(U=.42)
    for i, (n_, P_) in enumerate((("Polling", [("ask", 1, 1.3)] * 6 + [("work", 3, 2)]), ("Interrupt", [("other work", 4, 3), ("ISR", 1, 1), ("other work", 4, 3), ("ISR", 1, 1), ("other", 4, 1.8)]), ("DMA", [("start", 0, 1.3), ("other work", 4, 7.2), ("ISR", 1, 1.3)]))):
        x = 0; y = -i * 1.6; c.txt((-.3, y + .45), n_, ha="right", bold=True, fs=11)
        for t, k, w in P_: B(c, x, y, w - .06, .9, k, t, 10); x += w
    ar(c, (0, -4), (9.8, -4), "#555"); c.txt((9.9, -4), "time", ha="left", fs=10.5); c.save(S, "dma")
@fig
def ring():
    c = Ckt(U=.45); n_ = 8
    for i in range(n_):
        a, b = math.radians(90 - i * 45), math.radians(90 - (i + 1) * 45); t = np.linspace(a, b, 12); c.poly([(2.4 * math.cos(q), 2.4 * math.sin(q)) for q in t] + [(1.4 * math.cos(q), 1.4 * math.sin(q)) for q in t[::-1]], fc=F[0][0] if 1 <= i <= 4 else "white", ec=BLUE); m = (a + b) / 2; c.txt((1.9 * math.cos(m), 1.9 * math.sin(m)), str(i), fs=11)
    for i, t, k in ((1, "tail: read here", RED), (5, "head: write here", GREEN)): m = math.radians(90 - (i + .5) * 45); p, q = (3.6 * math.cos(m), 3.6 * math.sin(m)), (2.5 * math.cos(m), 2.5 * math.sin(m)); ar(c, p, q, k); c.txt((p[0] + (.15 if i < 4 else -.15), p[1]), t, ha="left" if i < 4 else "right", c=k, fs=10.5)
    c.txt((0, 0), "4 bytes\nwait", fs=10.5); c.save(S, "ring")
@fig
def race():
    c = Ckt(U=.42); c.txt((1.6, 1.3), "Thread A", bold=True, c=BLUE); c.txt((8.4, 1.3), "Thread B", bold=True, c=ORANGE); c.txt((5, 1.3), "count", bold=True)
    for i, (a, m, b) in enumerate((("load: 5", "5", ""), ("", "5", "load: 5"), ("add: 6", "5", "add: 6"), ("store 6", "6", ""), ("", "6", "store 6"))):
        y = -i * 1; a and bx(c, 1.6, y, 2.8, .8, a, 0, 10.5); b and bx(c, 8.4, y, 2.8, .8, b, 2, 10.5); c.txt((5, y), m, fs=12, bold=True, c=RED if i == 4 else INK)
    c.txt((5, -5), "7 would be right: one update is lost", fs=10.5, c=RED); c.save(S, "race")
if __name__ == "__main__": main()
