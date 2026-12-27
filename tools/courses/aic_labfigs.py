"""Figures of the analog IC labs."""
from labfig import *
S = "aic"
def vdd(c, x0, x1, y): L(c, (x0, y), (x1, y), lw=2.2); c.txt(((x0 + x1) / 2, y + .35), "VDD", fs=10.5)
@lab(1, "One NMOS from above, and the cut through the silicon under it. Where the poly crosses the diffusion, there is the gate.")
def f(k):
    c = Ckt(U=.42); c.txt((-.4, 5), "from\nabove", ha="right", fs=10.5); c.txt((-.4, 1), "cut", ha="right", fs=10.5)
    c.box(1, 3.9, 8, 2.2, None, fc="#cfe8cf", ec=GREEN, r=0); c.poly([(4.4, 3.2), (5.6, 3.2), (5.6, 6.9), (4.4, 6.9)], fc="#f2b8b0", ec=RED, z=4)
    for x in (1.6, 6.9): c.poly([(x, 4.2), (x + 1.6, 4.2), (x + 1.6, 5.8), (x, 5.8)], fc="#bcd3f5", ec=BLUE, z=4); [c.poly([(x + .6, y), (x + 1, y), (x + 1, y + .4), (x + .6, y + .4)], fc="#333", z=5) for y in (4.45, 5.15)]
    c.txt((5, 7.2), "poly", c=RED, fs=10.5); c.txt((9.3, 5), "n diffusion", c=GREEN, ha="left", fs=10.5); c.txt((8.3, 6.45), "metal 1", c=BLUE, fs=10.5, ha="left"); c.poly([(0, -1), (10, -1), (10, 1), (0, 1)], fc="#f3ead8", ec="#8a7a58"); c.txt((5, -.55), "p substrate", fs=10.5)
    for a, b, t in ((1, 4.4, "source  n+"), (5.6, 9, "drain  n+")): c.poly([(a, .2), (b, .2), (b, 1), (a, 1)], fc="#cfe8cf", ec=GREEN, z=4); c.txt(((a + b) / 2, .6), t, fs=10)
    c.poly([(4.4, 1.12), (5.6, 1.12), (5.6, 1.7), (4.4, 1.7)], fc="#f2b8b0", ec=RED, z=4); c.txt((5, 2), "gate", c=RED, fs=10.5); c.save(S, k)
@lab(2, "The test bench in nmos_iv.sp: four pins, three voltages, and the drain current is measured.")
def f(k):
    c = Ckt(U=.42); mos(c, 5, 2, t=None); L(c, (3.9, 2), (1.5, 2)); c.batt((1.5, 0), (1.5, 2), "VG"); L(c, (5, 2.9), (5, 4), (9, 4)); c.batt((9, 0), (9, 4), "VD 1.2 V", "r"); L(c, (5, 1.1), (5, 0)); L(c, (1.5, 0), (9, 0)); L(c, (5, 2), (6.9, 2)); c.batt((6.9, 0), (6.9, 2), "VB", "r"); c.dot((5, 0), (6.9, 0)); c.gnd((5, 0)); ar(c, (6, 4.35), (7.6, 4.35), RED, 2); c.txt((6.8, 4.7), "I", c=RED); c.save(S, k)
@lab(2, "The square root of the current is a straight line. Extend it to zero, and you find VT.", "b")
def f(k):
    fig, a = plot(4.8, 2.5, "VGS", "√I"); x = np.linspace(0, 1, 200); y = np.maximum(0, x - .4); a.plot(x, y, c=BLUE, lw=2.3); a.plot([.7, .85], [.3, .45], "o", c=RED); a.plot([.4, .85], [0, .45], c=RED, ls="--"); a.annotate("VT", (.4, 0), (.25, .22), fontsize=12, arrowprops=dict(arrowstyle="-|>", color=INK)); bare(a); a.set_ylim(-.02); fig.tight_layout(); figkit.save(fig, S, k)
@lab(3, "The simple mirror of mirror.sp, and the cascode mirror. M1 makes the gate voltage, M2 copies the current.")
def f(k):
    c = Ckt(U=.42)
    def pair(x, y): mos(c, x, y, flip=True); mos(c, x + 3, y); L(c, (x + 1.1, y), (x + 1.9, y)); L(c, (x, y + .9), (x, y + 1.3), (x + 1.5, y + 1.3), (x + 1.5, y)); c.dot((x + 1.5, y), (x, y + 1.3))
    pair(0, 1.2); L(c, (0, .3), (0, 0), (3, 0), (3, .3)); c.gnd((1.5, 0)); c.src((0, 5.4), (0, 2.5), "IREF", "l", "i"); c.txt((-.35, 1.2), "M1", ha="right", fs=10.5); c.txt((3.3, 1.2), "M2", ha="left", fs=10.5); L(c, (3, 2.1), (3, 3.4)); c.term((3, 3.4), "OUT", "t"); vdd(c, -.8, .8, 5.4)
    pair(7.6, 1.2); pair(7.6, 3.6); L(c, (7.6, .3), (7.6, 0), (10.6, 0), (10.6, .3)); c.gnd((9.1, 0)); L(c, (7.6, 2.5), (7.6, 2.7)); L(c, (10.6, 2.1), (10.6, 2.7)); L(c, (10.6, 4.5), (10.6, 5.2)); c.term((10.6, 5.2), "OUT", "t"); c.src((7.6, 7.4), (7.6, 4.9), "IREF", "l", "i"); vdd(c, 6.8, 8.4, 7.4); c.txt((1.5, -1.1), "simple"); c.txt((9.1, -1.1), "cascode"); c.save(S, k)
@lab(3, "What the plot shows: the simple mirror still climbs with the voltage. Below the bend, the copy fails.", "b")
def f(k):
    v, i = spice("aic/mirror.sp", ["dc VOUT 0 1.8 0.01", "-i(VOUT)"]); w, j = spice("aic/cascode.sp", ["dc VOUT 0 1.8 0.01", "-i(VOUT)"]); fig, a = plot(4.8, 2.6, "output voltage in V", "output current"); a.plot(v, i, c=BLUE, lw=2.2, label="simple"); a.plot(w, j, c=GREEN, lw=2.2, label="cascode"); a.legend(frameon=False, fontsize=10); a.set_yticks([]); a.set_ylim(0); fig.tight_layout(); figkit.save(fig, S, k)
def ota(c, x=0, note=()):
    m = lambda *a, **q: mos(c, *a, **q); P3, P4, N1, N2, T = (x, 5.6), (x + 4, 5.6), (x, 3.2), (x + 4, 3.2), (x + 2, 1)
    m(*P3, p=True, flip=True); m(*P4, p=True); L(c, (x + 1.1, 5.6), (x + 2.9, 5.6)); L(c, (x, 4.7), (x, 4.1)); L(c, (x + 4, 4.7), (x + 4, 4.1)); L(c, (x, 4.4), (x + 1.7, 4.4), (x + 1.7, 5.6)); c.dot((x, 4.4), (x + 1.7, 5.6), (x + 4, 4.4), (x + 2, 2.1)); m(*N1); m(*N2, flip=True); L(c, (x, 2.3), (x, 2.1), (x + 4, 2.1), (x + 4, 2.3)); L(c, (x + 2, 2.1), (x + 2, 1.9)); m(*T); c.gnd((x + 2, .1)); vdd(c, x - .4, x + 4.4, 6.5)
    c.term((x - 1.1, 3.2), "in +", "l"); c.term((x + 5.1, 3.2), "in −", "r"); L(c, (x + 4, 4.4), (x + 7.4, 4.4)); c.term((x + 7.4, 4.4), "out", "r"); c.cap((x + 6.6, 2.9), (x + 6.6, 4.4), "CL", "r"); c.gnd((x + 6.6, 2.9)); c.dot((x + 6.6, 4.4)); L(c, (x + .9, 1), (x - .5, 1)); c.txt((x - .7, 1), "bias", ha="right", fs=10.5)
    for p, t, h in (((x - .3, 5.6), "M3", "right"), ((x + 4.35, 5.6), "M4", "left"), ((x + .3, 3.2), "M1", "left"), ((x + 3.7, 3.2), "M2", "right"), ((x + 2.35, 1), "M5", "left")): c.txt(p, t, ha=h, fs=10.5)
@lab(4, "The five-transistor OTA of ota.sp. M1 and M2 are the input pair, M3 and M4 the mirror, M5 the tail.")
def f(k): c = Ckt(U=.42); ota(c); c.save(S, k)
@lab(4, "The common-source stage: only in a few millivolts does the output move. Outside, it sticks at a rail.", "b")
def f(k):
    v, o = spice("aic/cs.sp", ["dc VIN 0.5 0.9 0.0002", "v(out)"]); fig, a = plot(4.6, 2.5, "input", "output in V"); a.plot(v, o, c=BLUE, lw=2.2); a.set_xticks([]); fig.tight_layout(); figkit.save(fig, S, k)
@lab(5, "The circuit of miller.sp. The small capacitor CF between input and output looks much larger from the input.")
def f(k):
    c = Ckt(U=.42); c.term((0, 2), "in", "l"); c.res((0, 2), (3, 2), "RS 10 kΩ", "t"); L(c, (3, 2), (4.9, 2)); mos(c, 6, 2); L(c, (6, 1.1), (6, .7)); c.gnd((6, .7)); L(c, (6, 2.9), (6, 3.8)); c.res((6, 3.8), (6, 6), "RD 8 kΩ", "r"); vdd(c, 5.2, 6.8, 6); L(c, (6, 3.8), (9, 3.8)); c.term((9, 3.8), "out", "r"); L(c, (3.7, 2), (3.7, 3.8)); c.cap((3.7, 3.8), (6, 3.8), "CF", "t"); c.dot((3.7, 2), (6, 3.8)); c.save(S, k)
@lab(5, "A switch is a small resistor, and a resistor makes noise. When it opens, the noise stays on the capacitor.", "b")
def f(k):
    c = Ckt(U=.42); c.term((0, 0), "signal", "l"); c.res((0, 0), (2.6, 0), "R1", "t"); c.switch((2.6, 0), (4.4, 0)); L(c, (4.4, 0), (5.6, 0)); c.cap((5.2, -2), (5.2, 0), "C1", "r"); c.gnd((5.2, -2)); c.dot((5.2, 0)); r = np.random.default_rng(6); x = np.linspace(7, 12.6, 260); n = np.convolve(r.normal(0, 1, 264), np.ones(5) / 5, "valid") * .55; n[150:] = n[150]; c.plot(x, n - .6, c=RED, lw=1.4); L(c, (x[150], -2), (x[150], .9), c=GREY, ls="--"); c.txt((x[150], 1.2), "switch opens", fs=10.5); c.save(S, k)
@lab(6, "The two-stage op-amp. CC goes from the output back to the output of the first stage. RZ sits in series.")
def f(k):
    c = Ckt(U=.42); opamp(c, 0, 0, 1.3); c.txt((.75, 0), "1", fs=12); L(c, (-1.4, .65), (0, .65)); L(c, (-1.4, -.65), (0, -.65)); L(c, (1.69, 0), (6, 0)); c.poly([(6, 1.2), (6, -1.2), (7.9, 0)], fc="white"); c.txt((6.6, 0), "2", fs=12); L(c, (7.9, 0), (11, 0)); c.term((11, 0), "out", "r"); L(c, (3, 0), (3, 2.2)); c.res((3, 2.2), (5.6, 2.2), "RZ", "t"); c.cap((5.6, 2.2), (8.8, 2.2), "CC", "t"); L(c, (8.8, 2.2), (8.8, 0)); c.cap((9.8, -1.8), (9.8, 0), "CL", "r"); c.gnd((9.8, -1.8)); c.dot((3, 0), (8.8, 0), (9.8, 0)); c.save(S, k)
@lab(6, "How to read the phase margin: go to the frequency where the gain is 0 dB, and see how far the phase is above −180°.", "b")
def f(k):
    fig, A = plt.subplots(2, 1, figsize=(4.8, 3.3), sharex=True); f_ = np.logspace(2, 9, 300); H = 3000 / (1 + 1j * f_ / 1e4) / (1 + 1j * f_ / 4e7); g = 20 * np.log10(abs(H)); p = np.degrees(np.unwrap(np.angle(H))); u = f_[np.argmin(abs(g))]; pu = p[np.argmin(abs(g))]
    A[0].semilogx(f_, g, c=BLUE, lw=2); A[0].axhline(0, c=GREY, lw=1); A[1].semilogx(f_, p, c=RED, lw=2); A[1].axhline(-180, c=GREY, lw=1); [a.axvline(u, c="#777", ls="--", lw=1) for a in A]; A[1].annotate("", (u, -180), (u, pu), arrowprops=dict(arrowstyle="<|-|>", color=GREEN, lw=1.8)); A[1].text(u / 1.6, -160, "margin", color=GREEN, ha="right", fontsize=11); A[0].set_ylabel("gain in dB", fontsize=10); A[1].set_ylabel("phase in °", fontsize=10); A[1].set_yticks([0, -90, -180]); A[0].text(u * 1.3, 8, "fu", fontsize=11); [a.spines[["top", "right"]].set_visible(False) for a in A]; [a.tick_params(labelsize=9) for a in A]; A[1].set_xlabel("frequency", fontsize=10.5); A[1].set_xticks([]); A[1].minorticks_off(); fig.tight_layout(); figkit.save(fig, S, k)
@lab(7, "The idea of the bandgap: one voltage falls with temperature, one rises. The right sum is flat.")
def f(k):
    fig, a = plot(4.8, 2.7, "temperature", "voltage"); t = np.linspace(0, 1, 50); a.plot(t, .75 - .3 * t, c=BLUE, lw=2.2); a.plot(t, .42 + .3 * t, c=RED, lw=2.2); a.plot(t, 1.17 + 0 * t, c=GREEN, lw=2.6); a.text(.02, .77, "VBE falls", color=BLUE, fontsize=10.5); a.text(.02, .33, "K · ΔVBE rises", color=RED, fontsize=10.5); a.text(.02, 1.2, "sum", color=GREEN, fontsize=11); a.set_ylim(.2, 1.4); bare(a); fig.tight_layout(); figkit.save(fig, S, k)
@lab(7, "The circuit of bandgap.sp. The amplifier holds a and b at the same voltage.", "a2")
def f(k):
    c = Ckt(U=.42); T = 6
    L(c, (2, T), (9.4, T)); c.term((9.4, T), "vref", "r")
    for x, n in ((2, "a"), (6, "b")): c.res((x, 3.6), (x, T), "R2", "l" if x == 2 else "r"); c.txt((x + (-.3 if x == 2 else .3), 3.6), n, ha="right" if x == 2 else "left", c=BLUE, bold=True)
    c.dot((2, T), (6, T), (2, 3.6), (6, 3.6)); L(c, (2, 3.6), (2, 1.3)); c.res((6, 1.3), (6, 3.6), "R1", "r")
    for x, t in ((2, "Q1: 1"), (6, "Q2: 8")): c.diode((x, -.4), (x, 1.3)) if 0 else c.diode((x, 1.3), (x, -.4), t, "l" if x == 2 else "r"); c.gnd((x, -.4))
    c.poly([(3.4, 3), (4.6, 3), (4, 4.4)], fc="white"); L(c, (2, 3.6), (2.7, 3.6), (2.7, 2.6), (3.7, 2.6), (3.7, 3)); L(c, (6, 3.6), (5.3, 3.6), (5.3, 2.6), (4.3, 2.6), (4.3, 3)); L(c, (4, 4.4), (4, T)); c.dot((4, T)); c.txt((3.7, 3.3), "+", fs=10); c.txt((4.3, 3.3), "−", fs=10); c.save(S, k)
@lab(8, "The threshold voltage changes slowly over the chip. If all A lie left and all B lie right, they are not equal.")
def f(k):
    c = Ckt(U=.42); c.plot([0, 12], [2.2, 3.9], c=RED, lw=2.2); c.txt((9.2, 4.1), "VT", c=RED)
    for i, t in enumerate("DAABBD"): m = dict(D=4, A=0, B=2)[t]; c.box(i * 2.02, 0, 1.75, 1.5, t, fc=F[m][0], ec=F[m][1], r=0); L(c, (i * 2.02 + .87, 1.5), (i * 2.02 + .87, 2.2 + (i * 2.02 + .87) * 1.7 / 12), c="#aaa", ls=":")
    c.txt((3.9, -.45), "center of A", c=BLUE, fs=10.5); c.txt((8.1, -.45), "center of B", c=ORANGE, fs=10.5); c.txt((.87, -.45), "dummy", fs=10.5, c="#555"); c.save(S, k)
@lab(9, "Your starting point is the OTA of Lab 4, now with 2 pF at the output.")
def f(k): c = Ckt(U=.42); ota(c); c.save(S, k)
@lab(9, "Which value moves which line of the table.", "a2")
def f(k):
    c = Ckt(U=.42)
    for y, a, b in ((2.8, "more tail current", "more GBW, more supply current"), (1.4, "wider M1, M2", "more gm: more gain, more GBW"), (0, "longer L", "more gain, larger transistors")): bx(c, 0, y, 4, 1, a, 2, 10.5); ar(c, (2, y), (3.4, y)); bx(c, 7, y, 7.1, 1, b, 0, 10.5)
    c.save(S, k)
if __name__ == "__main__": go(S)
