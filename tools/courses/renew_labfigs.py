"""Figures of the renewable energy labs."""
from labfig import *
S = "renew"
def data(f, skip=3): import csv; R = list(csv.reader(open(ckt.ROOT / "tools/labs/renew" / f)))[skip - 1:]; return {k: np.array([float(r[i]) for r in R[1:]]) for i, k in enumerate(R[0])}
@lab(1, "One week from ilocos.csv: sun on a flat area, and wind speed at 10 m.")
def f(k):
    d = data("ilocos.csv"); i = slice(24 * 10, 24 * 17); t = np.arange(168) / 24; fig, A = plt.subplots(2, 1, figsize=(5.2, 3.2), sharex=True)
    for a, y, c_, n in ((A[0], d["GHI"][i], ORANGE, "sun, W/m²"), (A[1], d["Wspd"][i], BLUE, "wind, m/s")): a.plot(t, y, c=c_, lw=1.7); a.fill_between(t, 0, y, color=c_, alpha=.15); a.set_ylabel(n, fontsize=10.5); a.spines[["top", "right"]].set_visible(False); a.grid(alpha=.25); a.tick_params(labelsize=9.5); a.set_ylim(0)
    A[1].set_xlabel("day", fontsize=10.5); fig.tight_layout(); figkit.save(fig, S, k)
@lab(1, "Wind power grows with the third power of the speed: double wind, eight times the power.", "b")
def f(k):
    fig, a = plot(4.6, 2.4, "wind speed in m/s", "W for each m²"); x = np.linspace(0, 12, 80); a.plot(x, .6125 * x ** 3, c=BLUE, lw=2.2); [(a.plot([v, v, 0], [0, .6125 * v ** 3, .6125 * v ** 3], c=RED, ls="--", lw=1), a.text(.1, .6125 * v ** 3 + 15, f"{.6125 * v ** 3:.0f}", color=RED, fontsize=10)) for v in (5, 10)]; a.set_xlim(0); a.set_ylim(0); fig.tight_layout(); figkit.save(fig, S, k)
@lab(2, "A module with 60 cells in three groups. Each group has a bypass diode. One cell lies in the shade.")
def f(k):
    c = Ckt(U=.42)
    for g in range(3):
        for i in range(2):
            for j in range(10): s = g == 1 and i == 0 and j == 3; c.box(j * .95, -(g * 2 + i) * .95 - g * .25, .85, .85, None, fc="#555" if s else "#2f5fa8", ec="#1c3a6b", r=.05)
        y = -(g * 2) * .95 - g * .25; L(c, (9.5, y + .85), (10.9, y + .85)); L(c, (9.5, y - .95), (10.9, y - .95)); c.diode((10.9, y - .95), (10.9, y + .85))
    c.txt((11.6, -2.6), "bypass\ndiodes", ha="left", fs=10.5); c.save(S, k)
@lab(2, "Current and power of a module over the voltage. The best point is at the knee.", "b")
def f(k):
    fig, a = plot(5, 2.6, "voltage", "current"); v = np.linspace(0, 1, 300); i = np.maximum(0, 1 - np.exp((v - 1) / .055)); p = v * i; a.plot(v, i, c=BLUE, lw=2.2); a.plot(v, p, c=RED, lw=1.8); m = p.argmax(); a.plot([v[m]] * 2, [0, 1.02], c=GREY, ls="--", lw=1); a.plot([v[m]] * 2, [i[m], p[m]], "o", c=GREEN); a.text(.2, 1.03, "current", color=BLUE, fontsize=10.5); a.text(.45, .52, "power", color=RED, fontsize=10.5, ha="right"); a.set_ylim(0, 1.15); a.text(v[m] - .02, .1, "maximum", ha="right", fontsize=10.5); bare(a); fig.tight_layout(); figkit.save(fig, S, k)
@lab(3, "Two angles of a roof: the tilt against the ground, and the azimuth as on a compass.")
def f(k):
    c = Ckt(U=.42); L(c, (0, 0), (6, 0), lw=2, c="#8a7a58"); an = math.radians(24); P1 = (5.6 * math.cos(an), 5.6 * math.sin(an)); L(c, (0, 0), P1, lw=6, c="#2f5fa8"); a = np.linspace(0, an, 20); c.plot(3 * np.cos(a), 3 * np.sin(a), c=RED); c.txt((3.3, .65), "tilt", c=RED, ha="left"); c.circ((1.2, 4.5), .5, fc="#ffd76a", ec=ORANGE); [ar(c, (1.7 + i * .25, 4.1 - i * .1 + .15 * i), (2.5 + i * .5, 2.4 + .1 * i), ORANGE, 1.4) for i in range(3)]
    C = (10, 2.2); c.circ(C, 1.8, ec="#aaa"); [c.txt((C[0] + 2.2 * math.sin(v), C[1] + 2.2 * math.cos(v)), n, fs=11) for n, v in (("N 0°", 0), ("E", pi / 2), ("S 180°", pi), ("W", 1.5 * pi))]; ar(c, C, (C[0], C[1] - 1.7), BLUE, 2.2); a = np.linspace(0, pi, 40); c.plot(C[0] + .8 * np.sin(a), C[1] + .8 * np.cos(a), c=RED); c.txt((C[0] + .55, C[1]), "azimuth", c=RED, fs=9.5) if 0 else c.txt((C[0] - .15, C[1] + .4), "azimuth", c=RED, fs=10, ha="right"); c.save(S, k)
def naca(n=80, m=.04, p=.4, t=.12):
    x = (1 - np.cos(np.linspace(0, pi, n))) / 2; y = 5 * t * (.2969 * np.sqrt(x) - .126 * x - .3516 * x ** 2 + .2843 * x ** 3 - .1036 * x ** 4); z = np.where(x < p, m / p ** 2 * (2 * p * x - x * x), m / (1 - p) ** 2 * (1 - 2 * p + 2 * p * x - x * x)); return np.r_[x, x[::-1]], np.r_[z + y, (z - y)[::-1]]
@lab(4, "The airfoil NACA 4412 in the wind. The angle of attack α decides about lift and drag.")
def f(k):
    c = Ckt(U=.42); X, Y = naca(); a = math.radians(-12); X, Y = X * 8, Y * 8; U, V = X * math.cos(a) - Y * math.sin(a), X * math.sin(a) + Y * math.cos(a); c.poly(list(zip(U, V)), fc=F[0][0], ec=BLUE); L(c, (-1, .2126), (9, -1.913), c=GREY, ls="--"); ar(c, (-4.4, 0), (-.5, 0), INK, 2); c.txt((-2.6, .35), "wind"); L(c, (0, 0), (9.4, 0), c="#bbb", ls=":"); t = np.linspace(a, 0, 15); c.plot(8.6 * np.cos(t), 8.6 * np.sin(t), c=RED); c.txt((8.9, -.85), "α", c=RED, ha="left"); ar(c, (2.2, .4), (2.2, 3.4), GREEN, 2.4); c.txt((2.5, 3.1), "lift CL", c=GREEN, ha="left"); ar(c, (2.2, .4), (4, .4), ORANGE, 2.4) if 0 else ar(c, (2.2, 1.6), (4, 1.6), ORANGE, 2.2); c.txt((4.2, 1.6), "drag CD", c=ORANGE, ha="left"); c.save(S, k)
@lab(4, "A blade is wide and turned at the hub, narrow and nearly flat at the tip. The program computes it in small rings.", "b")
def f(k):
    c = Ckt(U=.42); x = np.linspace(1.5, 12, 60); w = 6 / (x + 1.6); c.poly(list(zip(x, .25 * w + .1)) + list(zip(x[::-1], -.75 * w[::-1] + .1)), fc=F[0][0], ec=BLUE); c.circ((0, 0), .9, fc=F[4][0]); L(c, (.9, 0), (1.5, 0), lw=5); c.poly([(6, -.65), (6, .35), (6.7, .33), (6.7, -.55)], fc=F[1][0], ec=RED); c.txt((6.3, 1), "one ring", c=RED, fs=10.5); c.txt((0, -1.4), "hub", fs=10.5); c.txt((12, -.9), "tip", fs=10.5); c.save(S, k)
@lab(5, "The water power plant from the side. The pipe eats a part of the height.")
def f(k):
    c = Ckt(U=.42); c.poly([(0, 4.6), (2.6, 4.6), (4, 3.9), (8.4, .9), (13, .5), (13, -.4), (0, -.4)], fc="#e7dfcf", ec="#8a7a58"); c.poly([(.3, 4.6), (2.3, 4.6), (2.3, 5.2), (.3, 5.2)], fc="#cfe2f7", ec=BLUE); L(c, (2.3, 4.8), (4.1, 4.2), (8.5, 1.25), (9.2, 1.25), c=BLUE, lw=5); bx(c, 10.3, 1.45, 2.2, 1.1, "turbine", 3); c.txt((1.3, 5.55), "intake"); c.txt((6.6, 3.2), "pipe", c=BLUE); L(c, (2.3, 5.2), (12.6, 5.2), c="#aaa", ls=":"); c.arrow((12.4, 5.2), (12.4, .9), c=RED, both=True); c.txt((12.2, 3.6), "height", c=RED, ha="right"); c.save(S, k)
@lab(5, "How to make the flow duration curve: sort all days from much water to little water. Q90 is the flow at 90% (example data).", "b")
def f(k):
    fig, a = plot(5, 2.5, "part of the days in %", "flow"); x = np.linspace(.5, 100, 200); y = 60 + 900 * np.exp(-x / 13) + 220 * (1 - x / 100); a.plot(x, y, c=BLUE, lw=2.2); a.fill_between(x, 0, y, color=BLUE, alpha=.1); q = np.interp(90, x, y); a.plot([90, 90, 0], [0, q, q], c=RED, ls="--"); a.text(5, q + 25, "Q90", color=RED, fontsize=11); a.set_yticks([]); a.set_xlim(0, 100); a.set_ylim(0); fig.tight_layout(); figkit.save(fig, S, k)
@lab(6, "The rule for each hour: first the sun, then the battery, and what is still missing is dark.")
def f(k):
    c = Ckt(U=.42); bx(c, 0, 0, 2.6, 1.3, "solar", 2); bx(c, 5.4, 0, 2.6, 1.3, "village", 4); bx(c, 2.7, -3, 2.8, 1.3, "battery C", 3); ar(c, (1.3, 0), (4.1, 0), ORANGE, 2.2); c.txt((2.7, .35), "first", fs=10.5); ar(c, (.4, -.65), (1.7, -2.35), ORANGE, 1.8); c.txt((.6, -1.6), "too much", ha="right", fs=10.5); ar(c, (3.7, -2.35), (5, -.65), GREEN, 1.8); c.txt((4.7, -1.6), "too little", ha="left", fs=10.5); c.save(S, k)
@lab(6, "The first six days with 100 kWp and 200 kWh. Your columns should look like this.", "b")
def f(k):
    d = data("village.csv", 1); n = d["pv_kW_per_kWp"] * 100 - d["load_kW"]; b = 200.; R = []
    for v in n[:144]: b = min(200, b + v * .95) if v > 0 else max(0, b + v / .95); R.append(b)
    fig, a = plot(5.2, 2.5, "day", "battery in kWh"); a.plot(np.arange(1, 145) / 24, R, c=GREEN, lw=2); a.fill_between(np.arange(1, 145) / 24, 0, R, color=GREEN, alpha=.12); a.set_ylim(0, 215); fig.tight_layout(); figkit.save(fig, S, k)
@lab(7, "The inverter: a bridge with four switches makes pulses, and L₁, C, L₂ make a sine of them.")
def f(k):
    c = Ckt(U=.42); T = 5; c.batt((0, 0), (0, T), "400 V"); L(c, (0, T), (4.2, T)); L(c, (0, 0), (4.2, 0))
    for x in (2, 4.2): c.switch((x, 3), (x, T), "", "r"); c.switch((x, 0), (x, 2), "", "r"); L(c, (x, 2), (x, 3))
    c.dot((2, T), (2, 0), (2, 2.8), (4.2, 1.6 + .6)); L(c, (2, 2.8), (3.5, 2.8)); L(c, (3.5, 2.8), (4.9, 2.8)); c.ind((4.9, 2.8), (7.3, 2.8), "L₁", "t"); L(c, (7.3, 2.8), (8.3, 2.8)); c.ind((8, 2.8), (10.4, 2.8), "L₂", "t"); L(c, (10.4, 2.8), (12, 2.8)); L(c, (4.2, 2.2), (5, 2.2), (5, .6), (12, .6)); c.cap((7.7, .6), (7.7, 2.8), "C", "l"); c.res((12, .6), (12, 2.8), "230 V", "r"); c.dot((7.7, 2.8), (7.7, .6)); c.save(S, k)
@lab(7, "The output with the start values: pulses of the switches still sit on the sine.", "b")
def f(k):
    t, v = spice("renew/inverter.sp", ["v(o1,b)"]); m = (t > .0335) & (t < .0502); fig, a = plot(5, 2.5, "time in ms", "output in V"); a.plot((t[m] - .0335) * 1e3, v[m], c=RED, lw=.7); fig.tight_layout(); fig.savefig("/tmp/_r.png", dpi=190); plt.close(fig)
    from PIL import Image
    Image.open("/tmp/_r.png").convert("RGB").save(ckt.ROOT / "content" / S / "fig" / f"{k}.webp", quality=84)
@lab(8, "Pay once, save each year. Later money counts less: the dark part is its value today (example).")
def f(k):
    c = Ckt(U=.42); c.box(0, -4, .9, 4, None, fc=F[1][0], ec=RED, r=0); c.txt((.45, -4.4), "cost", c=RED, fs=10.5)
    for i in range(1, 11): h = 1.6; c.box(i * 1.1, 0, .85, h, None, fc=F[3][0], ec=GREEN, r=0); c.box(i * 1.1, 0, .85, h / 1.08 ** i, None, fc="#7dbb83", ec=GREEN, r=0); c.txt((i * 1.1 + .42, -.35), str(i), fs=10.5)
    L(c, (-.3, 0), (12.4, 0)); c.txt((12.4, -.9), "year", ha="right", fs=10.5); c.txt((6.4, 1.95), "savings", c=GREEN, fs=10.5); c.save(S, k)
@lab(9, "The plant of the island: your program decides in each hour who works.")
def f(k):
    c = Ckt(U=.42); bx(c, 5.4, 0, 3, 1.2, "your control", 1)
    for x, y, t, m in ((0, 2, "solar", 2), (0, 0, "wind", 0), (0, -2, "diesel", 4)): bx(c, x, y, 2.4, 1, t, m); ar(c, (1.2, y), (3.9, y * .2))
    bx(c, 5.4, -2.6, 2.6, 1, "battery", 3); ar(c, (5.4, -.6), (5.4, -2.1), INK, 1.5, True); bx(c, 11, .9, 2.6, 1, "village", 5); ar(c, (6.9, .25), (9.7, .9)); bx(c, 11, -1.2, 2.6, 1, "too much:\nthrown away", 4, 10); ar(c, (6.9, -.25), (9.7, -1.2)); c.save(S, k)
for n, k, t, src in ((2, "b3", "The live view with the thermal camera. Leaves cover one cell, and the bypass diodes are off: this cell gets the heat of the whole module.", "rl2"), (3, "b3", "The live roof in the sun of 21 March. Tilt, direction and day are yours to change.", "rl3"),
 (4, "b3", "The start values of rotor.m as real blades. The width is the same everywhere: a poor rotor.", "rl4"), (5, "b3", "The live view of penstock.inp. The labels show diameter, speed, loss, and the pressure at each point.", "rl5"),
 (7, "b3", "The inverter on the live bench with the start values. The current of the ripple burns the resistor RD.", "rl7"), (9, "b3", "The island of the project with the start values, in the live view.", "rl9"), (9, "b4", "The power station: battery and diesel. The start program never uses the battery, and the diesel runs each evening.", "rl9b")): lab(n, t, k)(picture(S, f"lab{n}{k}", src, (0, 42, 960, 860) if n == 2 else None))
if __name__ == "__main__": go(S)
