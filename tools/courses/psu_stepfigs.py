"""Pictures inside the steps of the power supply labs. ngspice, KiCad and the live bench are the real programs."""
from stepfig import *
import ckt, numpy as np
S = "psu"; ED = "Text editor: "; V = r"= +(\S+)"
def sh(n, k, cap, src, crop=None, rects=(), part=""): step(n, k, cap, part)(cover(S, "", src, list(rects), crop))
def nl(n, k, cap, f, a, b, hl, notes={}, part="", **o): step(n, k, cap, part)(code(S, f"psu/{f}", a, b, hl=hl, notes=notes, com="*", title=ED + f, **o))
def scope(n, k, cap, i, part="o"): sh(n, k, cap, f"pb{i}", (0, 568, 965, 860), part=part)
def panel(n, k, cap, i, h, part="r"): sh(n, k, cap, f"pb{i}", (966, 0, 1280, h), part=part)
def bench(n, k, f): step(n, k, "Start the bench in the folder of your file. It watches the file: save it, and the bench computes again.", "z")(term(S, [f"$ python3 bench/bench.py {f}", "Open this page in your browser:  http://localhost:8391/", "End with Ctrl+C."], cols=62))
def msg(n, k, cap, f, mask=(), part="m"): step(n, k, cap, part)(term(S, lambda: [re.sub(r"\s+(targ|from|at|trig|with)=.*", "", l) for l in run([(f"ngspice -b {f} </dev/null 2>/dev/null | grep -E '=|must|above|below|DANGER|sees|larger|more than|overshoots|falls|moves|works' | grep -v -E 'TEMP|failed|^v\\(|branch'", f"ngspice {f}")], "psu", drop=NG)], "ngspice", mask=mask, cols=84))
# 1
nl(1, 2, "The only line that you change.", "supply.sp", ".param IL", 1, [".param IL"], {".param IL": "the load in A"}, cols=60)
step(1, 3, "The result for one load: mean value, highest and lowest value, and the ripple in mV.")(ng(S, "psu/supply.sp", [r"ripple_mv" + " +" + V]))
@step(1, 3, "The table.", "t")
def f(k): sheet(S, k, [["IL (A)", "mean (V)", "ripple (mV)"], ["0", "", ""], ["1", "", ""], ["2", "", ""], ["3", "", ""], ["4", "", ""], ["5", "", ""]], widths=[110, 150, 160])
bench(1, 5, "supply.sp"); here(1, "b3", 5); here(1, "b", 5)
@step(1, 7, "What a current limit does (a principle, not the values of the box): up to the limit the voltage stays, then it breaks down, and the current hardly grows.")
def f(k):
    c = ckt.Ckt(U=.5); c.arrow((0, 0), (10.5, 0), c="#444"); c.arrow((0, 0), (0, 4.4), c="#444"); c.line([(0, 3.4), (7, 3.3), (7.5, 2.6), (7.8, 0)], lw=2.6, c="#2563eb"); c.txt((10.4, -.45), "current"); c.txt((-.95, 4.2), "voltage"); c.txt((8.9, .5), "short circuit", c="#c2410c"); c.dot((7.8, 0)); c.save(S, k)
# 2
nl(2, 2, "The four transistors and diodes of the circuit in the netlist.", "linear.sp", "Vin in 0", 13, ["Q1 ", "Q2 ", "Q3 ", "D1 "], {"Q1 ": "pass transistor", "Q2 ": "driver", "Q3 ": "error amplifier", "D1 ": "reference"}, cols=60)
nl(2, 3, "Your three values stand in one line.", "linear.sp", ".param R1", 1, [".param R1"], {".param R1": "R1, R2 now, RB in step 4"}, cols=70)
msg(2, 6, "The answer for the start values: each sentence names a rule that is not kept.", "linear.sp")
bench(2, 7, "linear.sp"); here(2, "b3", 7); scope(2, 7, "The oscilloscope: the input rises slowly from 9 to 20 V, the output should stay a flat line.", 2)
@step(2, 9, "The way of the heat: compute it like resistors in series.")
def f(k):
    c = ckt.Ckt(U=.5)
    for i, (t, a) in enumerate((("chip, at most 125 °C", "θJC = 3"), ("case", "θCS = 0.5"), ("heat sink", "θSA = ?"), ("air, 40 °C", ""))):
        c.dot((i * 3.6, 0)); c.txt((i * 3.6, -.55), t, fs=10)
        if a: c.res((i * 3.6, 0), (i * 3.6 + 3.6, 0), a, "t")
    c.arrow((-1.7, 0), (-.2, 0), c="#c2410c", lw=2.6); c.txt((-1.2, .5), "heat P", c="#c2410c"); c.save(S, k)
# 3
nl(3, 2, "The line with your values.", "buck.sp", ".param D=", 3, [".param D="], cols=70); msg(3, 2, "The start values break three rules.", "buck.sp")
bench(3, 4, "buck.sp"); here(3, "b3", 4); scope(3, 4, "The oscilloscope with two periods. On-time: the switch node is high, and the inductor current rises.", 3)
here(3, "b", 6)
nl(3, 8, "The load stands in the second line.", "buck.sp", ".param fs", 1, ["RL="], {"RL=": "RL = 16.667"}, cols=70, part="b")
# 4
nl(4, 2, "The values, and below them the leakage inductance LEAK.", "flyback.sp", ".param Lp", 4, [".param Lp", "LEAK"], cols=78)
bench(4, 3, "flyback.sp"); here(4, "b3", 3); panel(4, 3, "The list of problems for the start values.", 4, 330)
here(4, "b", 4); scope(4, 7, "The voltage at the switch (above): after the switch opens come spike, flat part and ringing.", 4)
@step(4, 8, "Two sides of a real adapter: nothing may cross the line except parts that are made for it.")
def f(k):
    c = ckt.Ckt(U=.5); c.box(0, 0, 5.4, 3.6, "", fc="#ffe4d5", ec="#c2410c"); c.box(7, 0, 5.4, 3.6, "", fc="#e8f5e9", ec="#2f7d3a"); c.txt((2.4, 3.95), "mains side: dangerous", c="#c2410c"); c.txt((9.9, 3.95), "output side"); c.line([(6.2, -.4), (6.2, 4.4)], ls="--")
    for y, t in ((2.7, "transformer"), (1.6, "optocoupler"), (.5, "Y capacitor")): c.box(5, y - .35, 2.4, .7, t, fc="white", ec="#444", fs=9.5)
    c.box(.4, 1.4, 1.5, .7, "fuse", fc="white", ec="#444", fs=9.5); c.txt((6.2, -.75), "distance on the board: about 6 to 8 mm"); c.save(S, k)
# 5
nl(5, 2, "Turns, air gap in mm, and the copper area of the wire in mm².", "inductor.sp", ".param N=", 1, [".param N="], cols=60)
bench(5, 3, "inductor.sp"); here(5, "b3", 3); here(5, "b", 3); panel(5, 4, "Below “Measured”, bmax is the flux density in T, and ipp the ripple.", 5, 720)
@step(5, 8, "The skin effect at 150 kHz: only the dark ring carries current. Many thin wires use all their copper.")
def f(k):
    c = ckt.Ckt(U=.5); c.circ((0, 0), 1.8, fc="#c2410c", ec="#7c2d12"); c.circ((0, 0), 1.45, fc="#fde4d3", ec="#7c2d12"); c.txt((0, -2.4), "one thick wire")
    for i in range(-2, 3):
        for j in range(-2, 3):
            if i * i + j * j < 6: c.circ((6 + i * .72 + (j % 2) * .36, j * .66), .33, fc="#c2410c", ec="#7c2d12")
    c.txt((6, -2.4), "litz: many thin wires"); c.save(S, k)
# 6
bench(6, 2, "loop.sp"); here(6, "b3", 2); here(6, "b", 2)
nl(6, 3, "The five parts of the compensator in one line.", "loop.sp", ".param R2", 1, [".param R2"], cols=66)
msg(6, 6, "The start values: fc is the crossover, pm the phase margin. A negative margin means unstable.", "loop.sp")
# 7
nl(7, 2, "The two lines with your values: part A and part B.", "mains.sp", ".param LCH", 2, [".param LCH", ".param LCM"], {".param LCH": "choke, part A", ".param LCM": "filter, part B"}, cols=60)
bench(7, 3, "mains.sp"); here(7, "b3", 3); here(7, "b", 3)
msg(7, 3, "The printed values of the start file. The power factor is covered.", "mains.sp", [r"^pf " + V])
@step(7, 4, "The table.")
def f(k): sheet(S, k, [["LCH (mH)", "PF", "THD (%)", "rms current (A)"], ["0.001", "", "", ""], ["5", "", "", ""], ["10", "", "", ""], ["20", "", "", ""], ["30", "", "", ""]], widths=[130, 110, 120, 180])
@step(7, 7, "The filter of part B: the choke stops the noise in both wires, the Y capacitors lead it to the case.")
def f(k):
    c = ckt.Ckt(U=.5)
    for y in (0, 2.2): c.line([(0, y), (1.6, y)]); c.ind((1.6, y), (4.6, y)); c.line([(4.6, y), (9, y)])
    c.line([(2, 1.05), (4.2, 1.05)], lw=2); c.line([(2, 1.2), (4.2, 1.2)], lw=2); c.txt((3.1, 3.2), "LCM"); c.txt((-.9, 1.1), "mains"); c.box(9, -.3, 2.6, 2.8, "converter", fc="#dbeafe", ec="#2563eb")
    c.cap((6, 2.2), (6, 1.1), "CY", "r"); c.cap((6, 0), (6, 1.1), "CY", "r"); c.line([(6, 1.1), (7.9, 1.1), (7.9, -1.2)]); c.gnd((7.9, -1.2)); c.dot((6, 1.1), (6, 0), (6, 2.2)); c.txt((9.5, -1.6), "case, earth"); c.save(S, k)
# 8
nl(8, 2, "The values that you choose.", "charger.sp", ".param RSET", 1, [".param RSET"], cols=70)
msg(8, 3, "The answer for the start values. Read the second sentence twice.", "charger.sp")
bench(8, 5, "charger.sp"); here(8, "b3", 5); scope(8, 6, "The oscilloscope with voltage, current and charge. Where the current begins to fall, the constant voltage begins.", 8)
# 9
nl(9, 2, "The beginning of project.sp: power stage, divider, compensator, soft start.", "project.sp", ".param L=", 4, [".param"], cols=70)
msg(9, 6, "The first run: the file tests 9 V and 15 V one after the other.", "project.sp")
bench(9, 7, "project.sp"); here(9, "b3", 7); scope(9, 7, "The start: the output rises slowly, because the soft start raises the target.", 9)
here(9, "c1", 8); sh(9, 8, "The schematic editor. Put the mouse on a part, and press E to change its value.", "kc_s", (240, 330, 1560, 640), part="s")
sh(9, 9, "The board editor at the start: the empty board at the left, the parts beside it. The thin lines show which pads belong together. (F8 works only when you came from converter.kicad_pro.)", "kc_p", (0, 0, 1600, 960))
sh(9, 10, "A finished board in the editor (two values are covered). Red is the copper on the front, blue on the back.", "kc_f", (0, 100, 1395, 960), [(735, 595, 90, 40), (525, 622, 90, 40)]); here(9, "c2", 10)
step(9, 11, "The answer of the check for the empty board.")(term(S, lambda: run(["python3 check_board.py"], "psu", head=12), cols=84))
@step(9, 13, "The short ground spring: the loop of the probe is small, so it does not pick up noise.")
def f(k):
    c = ckt.Ckt(U=.5)
    for x, t, w in ((0, "long wire: wrong", 2.6), (8, "short spring: right", .55)):
        c.box(x, 0, 4.6, .5, "", fc="#2f7d3a", ec="#1b5e20"); c.box(x + 1, 2, .8, 2.2, "", fc="#374151", ec="#111"); c.line([(x + 1.4, 2), (x + 1.4, .5)], lw=2.4); c.line([(x + 1.8, 2.2), (x + 1.8 + w, 2.2 if w > 1 else 1.4), (x + 1.4 + w + (.3 if w > 1 else 0), .5)], lw=2, c="#c2410c"); c.txt((x + 2.3, -.5), t)
    c.save(S, k)
