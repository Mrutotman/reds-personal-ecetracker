"""Pictures inside the steps of the renewable energy labs. LibreOffice, ngspice, Octave and the live view are the real programs; SAM, EPANET and QBlade are shown as drawings."""
from stepfig import *
import ckt, numpy as np
S = "renew"; ED = "Text editor: "; V = r"= +(\S+)"
def sh(n, k, cap, src, crop=None, rects=(), part=""): step(n, k, cap, part)(cover(S, "", src, list(rects), crop))
def co(n, k, cap, f, a, b, hl, notes={}, part="", com="%", **o): step(n, k, cap, part)(code(S, f"renew/{f}", a, b, hl=hl, notes=notes, com=com, title=ED + f, **o))
def graph(n, k, cap, i, part="o"): sh(n, k, cap, f"rl{i}", (0, 568, 965, 860), part=part)
def live(n, k, f): step(n, k, "Start the live view in the folder of your file. It watches the file: save it, and the picture changes.", "z")(term(S, [f"$ python3 live/live.py {f}", "Open this page in your browser:  http://localhost:8392/", "End with Ctrl+C."], cols=62))
def form(rows, title, w=620):
    def f(k):
        im = Image.new("RGB", (w, 46 + 40 * len(rows)), "#f7f8fa"); d = ImageDraw.Draw(im); d.rectangle((0, 0, w, 34), fill="#2f6f8f"); d.text((12, 17), title, font=font(17, True, True), fill="#fff", anchor="lm")
        for i, (a, b) in enumerate(rows): y = 44 + 40 * i; d.text((w * .52, y + 15), a, font=font(17, False, True), fill="#333", anchor="rm"); d.rectangle((w * .55, y, w - 20, y + 30), fill="#fff", outline="#9aa1ad"); d.text((w * .55 + 10, y + 15), b, font=font(17, False, True), fill="#111", anchor="lm")
        out(S, k, im)
    return f
# 1
sh(1, 2, "ilocos.csv in LibreOffice (some columns are hidden here). Line 3 has the names. The formula in the bar adds one month.", "c_w1", (0, 0, 945, 500), [(610, 208, 100, 22)])
sh(1, 7, "The column v³, the table with COUNTIFS, and the histogram.", "c_w2", (0, 0, 945, 480)); here(1, "b", 6)
@step(1, 10, "Between two lines of the power curve, take the straight line. The example is 9.4 m/s.")
def f(k):
    import matplotlib.pyplot as plt; T = np.loadtxt(LABS / "renew/turbine_v90.csv", delimiter=",", skiprows=2); fig, a = plt.subplots(figsize=(5, 2.7)); a.plot(T[:, 0], T[:, 1], "-o", ms=3.5, color="#2563eb"); v = 9.4; p = np.interp(v, T[:, 0], T[:, 1]); a.plot([v, v, 0], [0, p, p], "--", color="#c2410c"); a.plot([v], [p], "o", color="#c2410c"); a.set_xlabel("wind at the hub (m/s)"); a.set_ylabel("power (kW)"); a.set_xlim(0, 25); a.set_ylim(0); a.spines[["top", "right"]].set_visible(False); a.grid(alpha=.25); fig.tight_layout(); fig.savefig(f"/tmp/{k}.png", dpi=170); plt.close(fig); out(S, k, Image.open(f"/tmp/{k}.png"))
# 2
co(2, 2, "The line with all your values.", "pv.sp", ".param I0", 1, [".param I0"], com="*", cols=60)
step(2, 2, "The first run: this module is not like the data sheet.", "m")(ng(S, "renew/pv.sp", []))
live(2, 4, "pv.sp"); step(2, 4, "The plot window of ngspice: current over voltage (start values).", "p")(ngplot(S, "renew/pv.sp", [("plot i vs v(m3)", "plot i vs v(m3)")]))
here(2, "b3", 6); REG["lab2b3"] = (*REG["lab2b3"][:3], cover(S, "", "rl2", [(766, 729, 70, 22)], (0, 41, 965, 860))); here(2, "b", 3); sh(2, 5, "The curve with one shaded cell has steps (here with the bypass diodes off).", "rl2", (0, 568, 965, 860), [(766, 729, 70, 22)], part="o")
# 3
step(3, 4, "The page System Design of SAM as a drawing: these are the fields that you fill in.")(form([("System nameplate size", "5 kWdc"), ("Module type", "Standard"), ("DC to AC ratio", "1.2"), ("Inverter efficiency", "96 %"), ("Array type", "Fixed roof mount"), ("Tilt", "10 degrees"), ("Azimuth", "180 degrees"), ("Total system losses", "14.08 %")], "SAM: PVWatts, System Design"))
step(3, 3, "The way in SAM (drawing).")(term(S, ["Location and Resource", "  > Add/remove Weather File Folders …   choose the folder of ilocos.csv", "  > Refresh library", "  > click on the line   ilocos"], "SAM", cols=78))
@step(3, 6, "The table for the tilt.")
def f(k): sheet(S, k, [["Tilt (°)", "0", "5", "10", "15", "20", "30", "45", "90"], ["kWh in a year", "", "", "", "", "", "", "", ""]], widths=[170] + [80] * 8)
@step(3, 7, "The azimuth from above.")
def f(k):
    c = ckt.Ckt(U=.5); c.box(-1.3, -.9, 2.6, 1.8, "house", fc="#e5e7eb", ec="#555")
    for x, y, t in ((0, 1, "north, 0°"), (1, 0, "east, 90°"), (0, -1, "south, 180°"), (-1, 0, "west, 270°")): c.arrow((x * 1.5, y * 1.1), (x * 2.7, y * 2), c="#c2410c"); c.txt((x * 3.9, y * 2.4), t)
    c.save(S, k)
live(3, 9, "roof"); here(3, "b3", 9); graph(3, 9, "One day in the live view: the sun on flat ground, and the power of the modules.", 3)
@step(3, 10, "A string: the voltages add up. The coldest morning decides.")
def f(k):
    c = ckt.Ckt(U=.5)
    for i in range(6):
        if i == 4: c.txt((i * 1.9 + .75, .5), "…", fs=16); continue
        c.box(i * 1.9, 0, 1.5, 1, "+ −", fc="#1f3b73", ec="#111", c="white")
        if i: c.line([(i * 1.9 - .4, .5), (i * 1.9, .5)], lw=2.2)
    c.box(12.4, -.1, 2.4, 1.2, "inverter", fc="#fff1a8", ec="#d97706"); c.line([(11, .5), (12.4, .5)], lw=2.2); c.line([(0, .5), (-.5, .5), (-.5, -1), (13.6, -1), (13.6, -.1)], lw=2.2); c.txt((5, -1.45), "sum of all voltages: at most 600 V"); c.save(S, k)
# 4
step(4, 2, "The commands. An empty line leaves a menu, or says “no file”.")(term(S, ["$ xfoil", " XFOIL   c>  NACA 4412", " XFOIL   c>  PANE", " XFOIL   c>  OPER", ".OPERi   c>  VISC 200000", ".OPERv   c>  ITER 200", ".OPERv   c>  PACC", " Enter  polar save filename  s>  polar.txt", " Enter  polar dump filename  s>  ", ".OPERva  c>  ASEQ -2 14 0.5", ".OPERva  c>  PACC"], "XFOIL", cols=60))
co(4, 3, "The head and the first lines of the polar: the columns alpha, CL and CD are the ones that you need.", "polar_example.txt", "alpha", 5, ["alpha"], com="*", cols=82)
co(4, 5, "The five lines for your design.", "rotor.m", "% ================= your work", 6, ["alpha =", "CL =", "twist =", "chord ="], cols=88)
step(4, 6, "The start file: a blade with the same width and twist everywhere.")(octv(S, "renew/rotor.m", cols=100))
live(4, 7, "rotor.m"); here(4, "b3", 7); here(4, "b", 5); graph(4, 7, "Cp of the start blade over the tip speed ratio. Your curve must be higher at 6.", 4)
# 5
sh(5, 2, "The sorted flow with its rank, and the flow duration curve.", "c_riv", (0, 0, 945, 455)); here(5, "b", 3)
co(5, 5, "penstock.inp: points, and pipes with their diameter. EPANET shows the same as a drawing.", "penstock.inp", "[JUNCTIONS]", 14, ["P1", "P2", "P3", "TURBINE 0"], com=";", cols=78)
@step(5, 7, "The table.")
def f(k): sheet(S, k, [["pipe (mm)", "height left (m)", "loss (%)", "speed (m/s)", "power (kW)"], ["160", "", "", "", ""], ["200", "", "", "", ""], ["225", "", "", "", ""], ["250", "", "", "", ""], ["280", "", "", "", ""], ["315", "", "", "", ""]], widths=[120, 170, 120, 140, 140])
live(5, 9, "penstock.inp"); here(5, "b3", 9)
# 6
sh(6, 5, "The sheet with the first hours. In the bar stands the formula of the column battery.", "c_bat", (0, 0, 945, 440)); here(6, "b", 6)
@step(6, 8, "The table for the drawing.")
def f(k): sheet(S, k, [["C (kWh)", "100", "200", "300", "400", "500"], ["missing, 100 kWp (%)", "", "", "", "", ""], ["missing, 120 kWp (%)", "", "", "", "", ""]], widths=[230] + [90] * 5)
# 7
co(7, 2, "The line with your five values.", "inverter.sp", ".param M", 1, [".param M"], com="*", cols=66)
step(7, 3, "The live bench is in the folder of the power supply labs, and also in the ZIP file of this course.", "z")(term(S, ["$ python3 bench/bench.py inverter.sp", "Open this page in your browser:  http://localhost:8391/", "End with Ctrl+C."], cols=62))
here(7, "b", 3); here(7, "b3", 3); graph(7, 5, "Above: the pulses of the bridge. In the middle: the current in L1, its thick band is the ripple. Below: the output.", 7)
step(7, 8, "The answer for the start values.")(term(S, lambda: [re.sub(r"\s+(targ|from|at)=.*", "", l) for l in run([("ngspice -b inverter.sp </dev/null 2>/dev/null | grep -E '=|must|above|more than|not clean' | grep -v TEMP", "ngspice inverter.sp")], "renew", drop=NG)], "ngspice", cols=84))
# 8
sh(8, 2, "The beginning of the table. The bar shows the formula of the discount factor.", "c_cash", (0, 0, 945, 380))
step(8, 6, "The LCOE Calculator of SAM as a drawing.")(form([("System capacity", "5 kW"), ("Capital cost", "300,000"), ("Fixed operating cost", "your service for one year"), ("Fixed charge rate", "0.1019"), ("Annual energy", "from Lab 3")], "SAM: LCOE Calculator (FCR Method)"))
# 9
@step(9, 2, "The first question of the flow chart. Continue below both arrows.")
def f(k):
    c = ckt.Ckt(U=.5); c.poly([(0, 1.1), (2.8, 0), (0, -1.1), (-2.8, 0)], fc="#fff1a8", ec="#d97706"); c.txt((0, 0), "net > 0 ?"); c.arrow((2.8, 0), (5.4, 0)); c.txt((3.8, .35), "yes"); c.arrow((-2.8, 0), (-5.4, 0)); c.txt((-3.8, .35), "no"); c.box(5.4, -.6, 3.4, 1.2, "charge the battery", fc="#e8f5e9", ec="#2f7d3a"); c.box(-8.9, -.6, 3.5, 1.2, "use the battery", fc="#ffe4d5", ec="#c2410c"); c.arrow((7.1, -.6), (7.1, -1.7)); c.txt((7.1, -2), "full?"); c.arrow((-7.1, -.6), (-7.1, -1.7)); c.txt((-7.1, -2), "empty?"); c.save(S, k)
co(9, 3, "The place for your control. The line with gen lets the diesel do everything.", "village.m", "your work 2", 5, ["if net < 0"], cols=96)
step(9, 4, "The start file.")(octv(S, "renew/village.m", cols=100))
live(9, 4, "village.m"); here(9, "b3", 4); here(9, "b4", 4); graph(9, 4, "One week: load, sun, wind, diesel, and the level of the battery.", 9)
@step(9, 5, "The table for your designs. The first line is the start file.")
def f(k): sheet(S, k, [["PV", "NW", "CAP", "₱/kWh", "renewable (%)", "diesel (h)", "thrown away (kWh)"], ["40", "1", "50", "25.20", "31.5", "5507", "52250"], ["", "", "", "", "", "", ""], ["", "", "", "", "", "", ""]], widths=[70, 70, 80, 100, 150, 120, 200])
@step(9, 9, "The beginning of a single-line diagram: each line stands for all wires of a cable.")
def f(k):
    c = ckt.Ckt(U=.5); c.line([(0, 0), (13, 0)], lw=3); c.txt((13.9, 0), "230 V bus")
    for x, t, m in ((1.5, "solar\ninverter", "#fff1a8"), (5, "battery\ninverter", "#e8f5e9"), (8.5, "diesel\ngenerator", "#ffe4d5"), (12, "wind\nturbine", "#dbeafe")): c.box(x - 1.2, 2.2, 2.4, 1.3, t, fc=m, ec="#444"); c.line([(x, 2.2), (x, 0)]); c.box(x - .25, .8, .5, .6, "", fc="white", ec="#111"); c.dot((x, 0))
    c.line([(6.5, 0), (6.5, -1.6)]); c.box(6.25, -1.1, .5, .6, "", fc="white", ec="#111"); c.box(5, -2.9, 3, 1.2, "village", fc="#f3f4f6", ec="#444"); c.dot((6.5, 0)); c.txt((3.1, -1), "□ = circuit breaker"); c.save(S, k)
