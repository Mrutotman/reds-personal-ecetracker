"""Figures of the power supply labs."""
from labfig import *
S = "psu"
@lab(1, "The test bench: a closed box, a load that you can change, and two meters.")
def f(k):
    c = Ckt(U=.42); bx(c, 0, 0, 3.4, 2.6, "?\n12 V supply", 4); L(c, (1.7, 1), (9.5, 1)); L(c, (1.7, -1), (9.5, -1)); c.src((9.5, 1), (9.5, -1), "load\n0 to 5 A", "r", "i"); c.circ((3.6, 1), .5); c.txt((3.6, 1), "A"); L(c, (6, 1), (6, .5)); L(c, (6, -.5), (6, -1)); c.circ((6, 0), .5); c.txt((6, 0), "V"); c.dot((6, 1), (6, -1)); c.save(S, k)
@lab(1, "The ripple of the box with a load of 3 A. The slow wave and the fast one have different reasons.", "b")
def f(k):
    t, v = spice("psu/supply.sp", ["v(out)"], [("IL=0", "IL=3")]); i = t > 28e-3; fig, a = plot(5, 2.4, "time in ms", "output voltage"); a.plot(t[i] * 1e3, v[i], c=BLUE, lw=.5); a.set_yticks([]); a.set_xlim(28, 45); fig.tight_layout(); fig.savefig("/tmp/_r.png", dpi=190); plt.close(fig)
    from PIL import Image
    Image.open("/tmp/_r.png").convert("RGB").save(ckt.ROOT / "content" / S / "fig" / f"{k}.webp", quality=84)
@lab(2, "The regulator from single parts. The divider R₁, R₂ is compared with the reference, and Q1 is moved until both fit.")
def f(k):
    c = Ckt(U=.42); T = 4.4; L(c, (0, T), (2.9, T)); bx(c, 4.1, T, 2.4, 1.1, "Q1, Q2\npass", 1, 10.5); L(c, (5.3, T), (12, T)); c.term((0, T), "11.5 to 20 V", "t"); c.term((12, T), "9 V", "t"); L(c, (1.5, T), (1.5, T - .1)); c.res((1.5, T), (1.5, 2.2), "RB", "l"); L(c, (1.5, 2.2), (4.1, 2.2)); ar(c, (4.1, 2.2), (4.1, T - .55)); bx(c, 6, 1.8, 2.2, 1.2, "Q3 error\namplifier", 0, 10.5); L(c, (4.9, 2.2), (4.1, 2.2)); c.dot((1.5, T), (4.1, 2.2), (9.8, T), (9.8, 1.8)); c.res((9.8, T), (9.8, 1.8), "R₁", "r"); c.res((9.8, 1.8), (9.8, -.6), "R₂", "r"); c.gnd((9.8, -.6)); ar(c, (9.8, 1.8), (7.1, 1.8)); c.diode((6, -.6), (6, 1.3), "reference D1", "l", "zener", off=.6); c.gnd((6, -.6)); c.save(S, k)
@lab(3, "The buck converter in buck.sp.")
def f(k):
    c = Ckt(U=.42); T = 3; c.batt((0, 0), (0, T), "12 V"); L(c, (0, T), (1.4, T)); c.switch((1.4, T), (3.4, T), "S1, duty cycle D"); L(c, (3.4, T), (4.4, T)); c.diode((4, 0), (4, T), "D1", "r"); c.ind((4.2, T), (7.8, T), "L", "t"); L(c, (7.8, T), (11, T)); c.cap((8.2, 0), (8.2, T), "C", "l"); c.res((11, 0), (11, T), "load", "r"); L(c, (0, 0), (11, 0)); c.dot((4, T), (4, 0), (8.2, T), (8.2, 0)); c.txt((4, T + .3), "sw", fs=10.5, c=RED, ha="left") if 0 else None; c.save(S, k)
@lab(3, "The waves with the start values: voltage at the switch, and current of the inductor. Your ripple must be smaller.", "b")
def f(k):
    t, v, i = spice("psu/buck.sp", ["v(sw)", "i(L1)"]); m = (t > 2.9e-3) & (t < 2.91e-3); t = (t[m] - 2.9e-3) * 1e6; fig, a = plot(5, 2.6, "time in µs", "current in A"); a.fill_between(t, 0, np.maximum(v[m], 0) / 12 * 5, color="#e8edf6"); a.text(.3, 4.55, "switch on", fontsize=10); a.plot(t, i[m], c=RED, lw=2); a.set_ylim(0, 5.3); fig.tight_layout(); figkit.save(fig, S, k)
@lab(4, "The flyback converter in flyback.sp. While the switch is on, the core stores energy. When it opens, the energy goes to the output.")
def f(k):
    c = Ckt(U=.42); T = 5; c.batt((0, 0), (0, T), "120 to\n370 V"); L(c, (0, T), (5, T)); c.res((2.3, T), (2.3, 2.6), "RSN", "l"); c.cap((3.5, T), (3.5, 2.6), "", "l"); L(c, (2.3, 2.6), (3.5, 2.6)); c.diode((5, 1.9), (3.5, 1.9)); L(c, (3.5, 1.9), (3.5, 2.6)); c.ind((5, 2.4), (5, T), "Lp", "l"); L(c, (5, 2.4), (5, 1.8)); c.switch((5, .2), (5, 1.8), "switch", "r"); L(c, (5, .2), (5, 0)); L(c, (0, 0), (5, 0)); [L(c, (x, 3), (x, 4.4), c=GREY, lw=2) for x in (5.75, 5.95)]; c.ind((6.7, T), (6.7, 2.4), "", "l"); c.dot((5, T), (3.5, T), (2.3, T), (3.5, 2.6), (5, 1.9)); c.circ((5.4, 2.75), .08, fc=INK); c.circ((6.35, 4.7), .08, fc=INK); L(c, (6.7, T), (7.4, T)); c.diode((7.4, T), (9.2, T), "", "t"); L(c, (9.2, T), (12, T)); L(c, (6.7, 2.4), (12, 2.4)); c.cap((9.6, 2.4), (9.6, T), "", "l"); c.res((12, 2.4), (12, T), "12 V\n2 A", "r"); c.dot((9.6, T), (9.6, 2.4)); c.save(S, k)
@lab(4, "The voltage at the open switch has three parts. All three together must stay below the limit of the switch.", "b")
def f(k):
    c = Ckt(U=.42); x = 0
    for w, t, m in ((6, "Vin", 0), (2.6, "n · Vo", 3), (1.7, "spike", 1)): c.box(x, 0, w, 1, t, fc=F[m][0], ec=F[m][1], r=0); x += w
    L(c, (11.6, -.5), (11.6, 1.5), c=RED, lw=2.4); c.txt((11.6, 1.8), "limit", c=RED); c.save(S, k)
@lab(5, "An E core with a winding and an air gap. The flux B goes through the middle, and must cross the gap.")
def f(k):
    c = Ckt(U=.42); c.poly([(0, 0), (9, 0), (9, 3), (7.6, 3), (7.6, 1.2), (5.8, 1.2), (5.8, 2.6), (3.2, 2.6), (3.2, 1.2), (1.4, 1.2), (1.4, 3), (0, 3)], fc="#d6d9de"); c.poly([(0, 6.1), (9, 6.1), (9, 3.1), (7.6, 3.1), (7.6, 4.9), (5.8, 4.9), (5.8, 3.5), (3.2, 3.5), (3.2, 4.9), (1.4, 4.9), (1.4, 3.1), (0, 3.1)], fc="#d6d9de")
    for x in (1.8, 2.35, 6.2, 6.75):
        for i in range(6): c.circ((x + .1, 1.6 + i * .57), .24, fc="#e2a36b", ec="#a65f1f", lw=1)
    ar(c, (4.5, 1.6), (4.5, 4.5), BLUE, 2.2); c.txt((4.75, 4.2), "B", c=BLUE, ha="left", bold=True); c.arrow((3.6, 2.6), (3.6, 3.5), c=RED, lw=1.2, both=True, head=7); c.txt((5.1, 3.05), "gap", c=RED); c.txt((-.3, 3), "N turns", ha="right"); L(c, (-.2, 3), (1.7, 3), c="#777", lw=1, z=6); c.save(S, k)
@lab(5, "The inductor current with the start values. The peaks show that the core saturates.", "b")
def f(k):
    t, i = spice("psu/inductor.sp", ["i(v.x1.vs)"]); m = (t > 3.9e-3) & (t < 3.925e-3); fig, a = plot(4.8, 2.4, "time in µs", "current in A"); a.plot((t[m] - 3.9e-3) * 1e6, i[m], c=RED, lw=1.8); a.set_ylim(0); fig.tight_layout(); figkit.save(fig, S, k)
@lab(6, "The control loop. The compensator sees the error, and moves the duty cycle. Your five parts sit in the compensator.")
def f(k):
    c = Ckt(U=.42); bx(c, 0, 0, 2, 1, "reference\n0.8 V", 4, 10.5); bx(c, 3.8, 0, 2.6, 1.2, "compensator", 2, 10.5); bx(c, 7.2, 0, 1.9, 1.2, "PWM", 0); bx(c, 10.4, 0, 2.3, 1.2, "LC filter", 3); ar(c, (1, 0), (2.5, 0)); ar(c, (5.1, 0), (6.25, 0)); ar(c, (8.15, 0), (9.25, 0)); ar(c, (11.55, 0), (13, 0)); c.txt((12.9, .35), "5 V"); L(c, (12.2, 0), (12.2, -1.6), (3.8, -1.6)); ar(c, (3.8, -1.6), (3.8, -.6)); c.dot((12.2, 0)); c.txt((8, -1.95), "divider R₁, Rb", fs=10.5); c.save(S, k)
@lab(6, "The output with the start values after a load step: it oscillates and does not come to rest.", "b")
def f(k):
    t, v = spice("psu/loop.sp", ["tran 0.5u 0.9m 0.1m 0.5u uic".replace(" uic", ""), "v(out2)"]); fig, a = plot(5, 2.4, "time in ms", "output in V"); a.plot(t * 1e3, v, c=RED, lw=1.2); a.axhline(5, c=GREY, ls="--", lw=1); fig.tight_layout(); figkit.save(fig, S, k)
@lab(7, "A rectifier with a capacitor behind it, and a choke in the line.")
def f(k):
    c = Ckt(U=.42); c.src((0, 0), (0, 4), "230 V\n60 Hz", "l"); L(c, (0, 4), (.6, 4)); c.ind((.6, 4), (3.2, 4), "LCH", "t"); L(c, (3.2, 4), (3.2, 2), (5, 2)); L(c, (0, 0), (0, -.6), (6, -.6), (6, 2), (7, 2))
    for x in (5, 7): c.diode((x, 2), (x, 3.6)); c.diode((x, .4), (x, 2)); c.dot((x, 2))
    [L(c, (5, y), (10.6, y)) for y in (3.6, .4)]; c.cap((8.6, .4), (8.6, 3.6), "100 µF", "r"); c.res((10.6, .4), (10.6, 3.6), "100 W", "r"); c.dot((7, 3.6), (7, .4), (8.6, 3.6), (8.6, .4)); c.save(S, k)
@lab(7, "Mains voltage (gray) and current (red) with the start values. The current flows only in short needles.", "b")
def f(k):
    t, v, i = spice("psu/mains.sp", ["tran 20u 350m 300m 20u UIC", "v(a,b)", "i(Vac)"]); t = (t - .3) * 1e3; fig, a = plot(5, 2.5, "time in ms", "current in A"); a.plot(t, -i, c=RED, lw=1.8); m = max(abs(i)); a.plot(t, v / 325 * m, c=GREY, lw=1.2, ls="--"); fig.tight_layout(); figkit.save(fig, S, k)
@lab(8, "The charge of a lithium cell: first constant current (CC), then constant voltage (CV), and a clear end.")
def f(k):
    fig, a = plot(5.2, 2.7, "time"); t = np.linspace(0, 1, 400); i = np.where(t < .5, 1, np.exp(-(t - .5) * 6)); i[t > .93] = 0; v = np.minimum(1.5, 1.18 + .16 * (1 - np.exp(-t * 25)) + .32 * t ** 1.0); a.plot(t, v, c=BLUE, lw=2.2); a.plot(t, i, c=RED, lw=2.2); a.axvline(.5, c="#999", ls="--", lw=1); a.text(.25, .3, "CC", ha="center", fontsize=12); a.text(.72, .55, "CV", ha="center", fontsize=12); a.text(.98, 1.57, "voltage", color=BLUE, ha="right", fontsize=10.5); a.text(.03, .82, "current", color=RED, fontsize=10.5); a.annotate("end", (.93, .08), (.98, .35), ha="center", fontsize=10.5, arrowprops=dict(arrowstyle="-|>", color=INK)); a.set_ylim(0, 1.75); bare(a); fig.tight_layout(); figkit.save(fig, S, k)
@lab(8, "Four resistors set the charger.", "a2")
def f(k):
    c = Ckt(U=.42); bx(c, 0, 0, 3.2, 3.2, "charger", 0); c.res((-1.6, .8), (-4.4, .8), "RSET: current", "t"); c.res((-1.6, -.8), (-4.4, -.8), "RTERM: end", "b"); [c.gnd((-4.4, y)) for y in (.8, -.8)]; L(c, (1.6, 1.2), (8, 1.2)); c.batt((8, -1.8), (8, 1.2), "cell", "r"); c.gnd((8, -1.8)); c.res((4.6, 1.2), (4.6, -.4), "RA", "r"); c.res((4.6, -.4), (4.6, -2), "RB", "r"); c.gnd((4.6, -2)); ar(c, (4.6, -.4), (1.6, -.4)); c.dot((4.6, 1.2), (4.6, -.4)); c.txt((3, -.8), "voltage", fs=10.5); c.save(S, k)
@lab(9, "The whole converter: power stage on top, control below.")
def f(k):
    c = Ckt(U=.42); P_ = dict(IN=(0, 0, "9 to 15 V", 4), SW=(3.6, 0, "two switches\ndead time", 1), LC=(7.4, 0, "L and C", 3), OUT=(11, 0, "5 V, 2 A", 4), DIV=(11, -2.8, "divider", 5), EA=(7.4, -2.8, "compensator", 2), CMP=(3.6, -2.8, "ramp,\ncomparator", 0), SS=(7.4, -4.8, "soft start,\nreference", 4))
    for x, y, t, m in P_.values(): bx(c, x, y, 2.8, 1.3, t, m, 10.5)
    for a, b in (((1.4, 0), (2.2, 0)), ((5, 0), (6, 0)), ((8.8, 0), (9.6, 0)), ((11, -.65), (11, -2.15)), ((9.6, -2.8), (8.8, -2.8)), ((6, -2.8), (5, -2.8)), ((3.6, -2.15), (3.6, -.65)), ((7.4, -4.15), (7.4, -3.45))): ar(c, a, b)
    c.save(S, k)
CAP = {1: "The live bench with the closed supply. The oscilloscope shows only the ripple.", 2: "The live bench of this lab with the thermal camera on. At 17 V, the transistor on the heat sink is much too hot.",
 3: "The live bench with the start values. The diode conducts now: the current goes in a circle through diode, inductor and capacitor.", 4: "The start values kill the switch: it gets 808 V. The transformer has a core EF25, and its yellow turns come from your n.",
 5: "Your inductor on the board. Turns, wire and gap come from your file, and the core has the sizes of the catalog.", 6: "The live bench with the start values: after the load step, the swings become larger and larger.",
 7: "Half a period of the mains. The current is one short needle. The small part in the large outline is the choke with 1 µH.", 8: "The live charger with the start values. The oscilloscope shows voltage, current and charge of the cell.", 9: "The live bench of the project. The start values miss four rules."}
for n, t in CAP.items(): lab(n, t, "b3")(picture(S, f"lab{n}b3", f"pb{n}"))
lab(9, "The schematic in KiCad, as you get it. Three values are wrong.", "c1")(picture(S, "lab9c1", "pbs", (320, 610, 2300, 1000)))
lab(9, "The goal: the finished board in 3D. All parts of the input loop sit close together.", "c2")(picture(S, "lab9c2", "pb10", (0, 45, 960, 560)))
if __name__ == "__main__": go(S)
