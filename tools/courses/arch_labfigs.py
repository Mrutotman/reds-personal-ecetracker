"""Figures of the computer architecture labs."""
from labfig import *
S = "arch"
lab(1, "Ripes with dot.s on the 5-stage processor after 22 clocks. Below: execution info, and the stage of each instruction.")(picture(S, "lab1", "rip_cpu", (0, 0, 1200, 720)))
@lab(1, "Single cycle: one long clock. Pipeline: short clocks, and five instructions at work at the same time.", "b")
def f(k):
    c = Ckt(U=.42); N = ("IF", "ID", "EX", "ME", "WB"); [c.box(i * 5.5, 3 - i * .8, 5.4, .65, f"instruction {i + 1}", fc=F[4][0], ec=GREY, fs=10.5, r=0) for i in range(2)]; c.txt((0, 4.1), "single cycle", ha="left", bold=True, fs=11); c.txt((0, 1.4), "5-stage pipeline", ha="left", bold=True, fs=11)
    for j in range(4): [c.box((i + j) * 1.1, .4 - j * .75, 1.05, .62, n, fc=F[(0, 3, 2, 1, 4)[i]][0], ec=F[(0, 3, 2, 1, 4)[i]][1], fs=10, r=0) for i, n in enumerate(N)]
    ar(c, (0, -2.4), (10.9, -2.4), "#555", 1.2); c.txt((10.9, -2.75), "time", fs=10.5, ha="right"); c.save(S, k)
@lab(2, "The stack while fact(3) calls fact(2) and so on. Each call needs its own frame for ra and s0.")
def f(k):
    c = Ckt(U=.42)
    for i, (t, m) in enumerate((("main", 4), ("frame of fact(3):  ra, s0", 0), ("frame of fact(2):  ra, s0", 3), ("frame of fact(1):  ra, s0", 2))): c.box(0, -i * 1, 6, .95, t, fc=F[m][0], ec=F[m][1], fs=10.5, r=0)
    ar(c, (7.6, -2.95), (6.1, -2.95), RED, 2); c.txt((7.7, -2.95), "sp", c=RED, ha="left", bold=True); c.txt((7.7, -3.5), "goes down with each call", ha="left", fs=10.5, c="#555"); c.txt((-.3, .9), "high addresses", ha="right", fs=10, c="#555"); c.txt((-.3, -3), "low addresses", ha="right", fs=10, c="#555"); ar(c, (-1, .4), (-1, -2.5), "#555", 1.2); c.save(S, k)
@lab(3, "The multiplier: add a if the lowest bit of p is 1, then shift everything right. 32 times.")
def f(k):
    c = Ckt(U=.42); bx(c, 1.6, 3.4, 3.2, .8, "a (32 bits)", 0, 10.5); c.poly([(0, 2.1), (1.2, 2.1), (1.6, 1.8), (2, 2.1), (3.2, 2.1), (2.6, 1.1), (.6, 1.1)], fc=F[2][0], ec=ORANGE); c.txt((1.6, 1.45), "+", fs=13); ar(c, (.6, 3), (.6, 2.1))
    c.box(0, -.7, 4.4, .9, "p high", fc=F[3][0], ec=GREEN, fs=10.5, r=0); c.box(4.4, -.7, 4.4, .9, "p low (starts with b)", fc=F[3][0], ec=GREEN, fs=10.5, r=0); ar(c, (1.6, 1.1), (1.6, .2)); c.txt((1.8, .65), "33 bits", ha="left", fs=10.5, c="#555"); ar(c, (3.2, .2), (2.7, 2.1), INK, 1.2) if 0 else None
    L(c, (4.1, .2), (4.1, 2.6), (2.7, 2.6)); ar(c, (2.7, 2.6), (2.7, 2.1)); L(c, (8.6, -.7), (8.6, -1.4), (-.9, -1.4), (-.9, 1.6), c=RED); ar(c, (-.9, 1.6), (.3, 1.6), RED, 1.5); c.txt((4, -1.75), "lowest bit of p: add or not", c=RED, fs=10.5); ar(c, (5.2, .75), (8.2, .75), BLUE, 2); c.txt((6.7, 1.1), "shift right in each clock", c=BLUE, fs=10.5); c.save(S, k)
lab(3, "The multiplier in GTKWave: st starts it, n counts the steps, done ends it.", "b")(picture(S, "lab3b", "gw1", (250, 90, 1150, 290)))
@lab(4, "A load followed at once by its use: the pipeline must wait one clock (stall).")
def f(k):
    c = Ckt(U=.42); C = (0, 3, 2, 1, 4); N = ("IF", "ID", "EX", "ME", "WB")
    def row(y, t, s, st=None):
        c.txt((-.2, y + .3), t, ha="right", fs=10.5); x = s
        for i, n in enumerate(N):
            if st == i: c.box(x * 1.1, y, 1.05, .62, "wait", fc="white", ec=RED, c=RED, fs=9.5, r=0); x += 1
            c.box(x * 1.1, y, 1.05, .62, n, fc=F[C[i]][0], ec=F[C[i]][1], fs=10, r=0); x += 1
    row(0, "lw   t0, 0(s0)", 0); row(-.85, "mul  t0, t0, s3", 1, 2); ar(c, (4.35, 0), (4.75, -.25), RED, 2); c.txt((5.9, .3), "t0 comes from memory here", ha="left", c=RED, fs=10.5); L(c, (5.85, .3), (4.4, .3), c=RED, lw=1); c.save(S, k)
@lab(4, "Unrolling: one round does the work of four. Fewer counters, fewer jumps.", "b")
def f(k):
    c = Ckt(U=.42)
    for j, (t, W) in enumerate((("4 rounds", [("work", 1.5, 0), ("count, jump", 1.7, 1)] * 4), ("1 round, unrolled", [("work", 1.5, 0)] * 4 + [("count, jump", 1.7, 1)]))):
        x = 0; c.txt((0, .95 - j * 1.8), t, ha="left", bold=True, fs=11)
        for n, w, m in W: c.box(x, -j * 1.8, w, .65, n if m == 0 else "jump", fc=F[m][0], ec=F[m][1], fs=10, r=0); x += w
    c.save(S, k)
lab(5, "The cache window of Ripes before the run: 32 lines with 4 words each.")(picture(S, "lab5", "rip_c0", (0, 60, 1075, 605)))
@lab(5, "Memory keeps a matrix row after row. One cache line holds four neighbors of a row.", "b")
def f(k):
    c = Ckt(U=.42)
    for o, t, m in ((0, "along the rows", 0), (7.2, "along the columns", 1)):
        for i in range(6):
            for j in range(8): c.box(o + j * .7, -i * .6, .68, .56, None, fc=F[(0, 3)[(j // 4) % 2]][0], ec="#aab", r=0)
        if m == 0: [ar(c, (o + .2, -i * .6 + .28), (o + 5.4, -i * .6 + .28), BLUE, 1.8) for i in (0, 1)]
        else: [ar(c, (o + .35 + j * .7, .4), (o + .35 + j * .7, -3), RED, 1.8) for j in (0, 1)]
        c.txt((o + 2.8, 1), t, bold=True, fs=11, c=RED if m else BLUE); c.txt((o + 2.8, -3.5), "each step in a new line" if m else "four steps in one line", fs=10.5)
    c.save(S, k)
@lab(6, "Sv32: the virtual address is cut into three parts. Two of them choose entries in two tables.")
def f(k):
    c = Ckt(U=.42); [c.box(x, 3.6, w, .85, t, fc=F[m][0], ec=F[m][1], fs=10.5, r=0) for x, w, t, m in ((0, 3.6, "VPN₁ (10 bits)", 0), (3.6, 3.6, "VPN₀ (10 bits)", 3), (7.2, 4.3, "offset (12 bits)", 2))]
    for x, t, m, r in ((.8, "table 1", 0, 2), (5, "table 0", 3, 1)): [c.box(x, 1.4 - i * .55, 2.2, .53, "entry" if i == r else None, fc=F[m][0] if i == r else "white", ec=F[m][1], fs=10, r=0) for i in range(4)]; c.txt((x + 1.1, -.65), t, fs=10.5)
    ar(c, (.4, 3.6), (.4, .55), BLUE); ar(c, (.4, .55), (.8, .55), BLUE); ar(c, (3, .55), (5, 1.75), INK); ar(c, (4.4, 3.6), (4.4, 1.1), GREEN); ar(c, (4.4, 1.1), (5, 1.1), GREEN); bx(c, 9.8, 1.1, 2.6, 1, "physical\npage", 1, 10.5); ar(c, (7.2, 1.1), (8.5, 1.1)); ar(c, (9.8, 3.6), (9.8, 1.6), ORANGE); c.txt((-.2, -.2), "root", ha="right", fs=10.5); ar(c, (-.15, -.2), (.75, -.2), "#555", 1.2); c.save(S, k)
lab(6, "One translation in GTKWave: two reads (req), then done.", "b")(picture(S, "lab6b", "gw2", (270, 105, 1130, 370)))
@lab(7, "The ring buffer: the interrupt writes at head, the main program reads at tail.")
def f(k):
    c = Ckt(U=.42); R = 2.2
    for i in range(8): a = pi / 2 - (i + .5) * pi / 4; full = i in (2, 3, 4); c.circ((R * math.cos(a), R * math.sin(a)), .62, fc=F[3 if full else 5][0], ec=GREEN if full else GREY); c.txt((R * math.cos(a), R * math.sin(a)), str(i), fs=10.5)
    def at(i, r): a = pi / 2 - (i + .5) * pi / 4; return r * math.cos(a), r * math.sin(a)
    ar(c, (4.6, -1), at(2, 2.9), BLUE, 2); c.txt((4.7, -1), "tail: get()", ha="left", c=BLUE); ar(c, (-4.6, -1), at(5, 2.9), RED, 2); c.txt((-4.7, -1), "head: interrupt", ha="right", c=RED); c.txt((0, 0), "3 bytes\nwait", fs=10.5); c.save(S, k)
lab(7, "uart.s in RARS after “Assemble”: the program on top, the data below, the registers on the right.", "b")(picture(S, "lab7b", "rars", (0, 0, 1200, 700)))
@lab(8, "Why total++ loses counts: both threads load the same old value.", "b")
def f(k):
    c = Ckt(U=.42)
    for x, t, m in ((0, "thread 1", 0), (4.4, "total", 4), (8.8, "thread 2", 3)): bx(c, x, .3, 2.6, .8, t, m, 10.5); L(c, (x, -.1), (x, -5), c="#999", lw=1.1)
    for y, a, b, t, k_ in ((-.9, 4.4, 0, "load 7", BLUE), (-1.7, 4.4, 8.8, "load 7", GREEN), (-3.3, 0, 4.4, "store 8", BLUE), (-4.2, 8.8, 4.4, "store 8", GREEN)): ar(c, (a, y), (b, y), k_, 1.7); c.txt(((a + b) / 2, y + .28), t, c=k_, fs=10.5)
    c.txt((-.2, -2.4), "add 1", ha="right", fs=10.5, c=BLUE); c.txt((9, -2.4), "add 1", ha="left", fs=10.5, c=GREEN); c.txt((4.4, -5.4), "8, but 9 is right", c=RED, bold=True, fs=11); c.save(S, k)
@lab(8, "Four counters in one cache line: the line jumps from core to core. With padding, each core keeps its own.", "b2")
def f(k):
    c = Ckt(U=.42)
    for o, t, g in ((0, "neighbors", 0), (6.6, "with padding", 1)):
        [bx(c, o + i * 1.35, 2.2, 1.15, .7, f"core {i + 1}", 4, 9.5) for i in range(4)]; c.txt((o + 2, 3), t, bold=True, fs=11)
        for i in range(4 if g else 1):
            y = -i * .62
            for j in range(8): u = j == 0 if g else j < 4; c.box(o - .55 + j * .65, y, .63, .5, f"n{i + j + 1}" if u else None, fc=F[3 if g else 1][0] if u else "white", ec="#999", fs=9.5, r=0)
        if g: [c.txt((o + 4.8, .25 - i * .62), f"core {i + 1}", ha="left", fs=9.5, c=GREEN) for i in range(4)]
        else: [L(c, (o + i * 1.35, 1.85), (o - .25 + i * .65, .5), c=RED, lw=1.2) for i in range(4)]
    c.save(S, k)
@lab(9, "The datapath of the project: one instruction in each clock, from left to right.")
def f(k):
    c = Ckt(U=.42); B = [("PC", 0, 1.2, 4), ("instruction\nmemory", 2.7, 2.4, 0), ("registers", 5.9, 2.2, 3), ("ALU", 9, 1.8, 2), ("data\nmemory", 11.8, 2, 1)]; [bx(c, x, 0, w, 1.8, t, m, 10.5) for t, x, w, m in B]
    for a, b in ((.6, 1.5), (3.9, 4.8), (7, 8.1), (9.9, 10.8)): ar(c, (a, .3), (b, .3))
    bx(c, 5.9, -2, 2.2, .8, "immediates", 5, 10.5); L(c, (4.3, .3), (4.3, -2), (4.8, -2)); L(c, (7, -2), (7.6, -2), (7.6, -.5)); ar(c, (7.6, -.5), (8.1, -.5)); L(c, (12.8, .3), (13.4, .3), (13.4, 2.1), (5.9, 2.1), c=RED); ar(c, (5.9, 2.1), (5.9, .9), RED); c.txt((9.6, 2.4), "result back to rd", c=RED, fs=10.5); L(c, (9, -.9), (9, -3.1), (0, -3.1), c=BLUE); ar(c, (0, -3.1), (0, -.9), BLUE); c.txt((3.5, -3.4), "next PC: +4, branch or jump", c=BLUE, fs=10.5); c.save(S, k)
lab(9, "Your processor as a computer. It draws this picture itself, with 178 million instructions.", "c1")(picture(S, "lab9c1", "ac1"))
lab(9, "The same processor plays a 3D game. Each column of the picture is one ray.", "c2")(picture(S, "lab9c2", "ac2"))
lab(9, "The board on the desk. The LEDs show what the program writes to address 80000010.", "c3")(picture(S, "lab9c3", "ac3", (0, 42, 950, 820)))
lab(9, "A processor in the FPGA iCE40-HX8K: each square holds 8 logic cells. The colors show the parts. Make this picture of your own design.", "c4")(picture(S, "lab9c4", "chip", (0, 0, 1200, 1185)))
if __name__ == "__main__": go(S)
