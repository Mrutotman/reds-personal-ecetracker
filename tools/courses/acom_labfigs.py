"""Figures of the advanced communications labs."""
from labfig import *
S = "acom"; LABS_ = ckt.ROOT / "tools/labs/acom"
lab(1, "The start file band.grc in GNU Radio Companion.")(picture(S, "lab1", "grc_band"))
lab(1, "The running flowgraph shows the spectrum of the recording: four signals wait for you.", "b")(picture(S, "lab1b", "ac_s1", (0, 0, 465, 320)))
@lab(2, "The direct way hits the ridge. A relay sees both ends. The dashed ellipse is the first Fresnel zone.")
def f(k):
    c = Ckt(U=.42); x = np.linspace(0, 13, 120); g = .4 + 2.6 * np.exp(-((x - .6) / 1.3) ** 2) + 3.1 * np.exp(-((x - 7.2) / 1) ** 2) + .15 * np.sin(x * 3); c.poly([(0, -.4)] + list(zip(x, g)) + [(13, -.4)], fc="#e7dfcf", ec="#8a7a58")
    A, B = (.8, 3.6), (12.4, 1.3); [L(c, (a, b), (a, b - .9), lw=2.2) for a, b in (A, B)]; L(c, A, B, c=RED, ls="--"); t = np.linspace(0, 2 * pi, 80); an = math.atan2(B[1] - A[1], B[0] - A[0]); a = math.dist(A, B) / 2; m = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2); c.plot(m[0] + a * np.cos(t) * math.cos(an) - .6 * np.sin(t) * math.sin(an), m[1] + a * np.cos(t) * math.sin(an) + .6 * np.sin(t) * math.cos(an), c=ORANGE, lw=1.2, ls="--")
    R = (7.2, 4.6); L(c, R, (7.2, 3.5), lw=2.2); L(c, A, R, c=GREEN, lw=2); L(c, R, B, c=GREEN, lw=2); c.txt((7.2, 4.8), "relay", c=GREEN); c.txt((.9, 4), "hill", ha="left"); c.txt((12.6, 1.5), "school", ha="left"); c.save(S, k)
lab(2, "The direct way in the 3D view of terra.py: real heights of the San Bernardino Mountains. The red part of the ray is inside the rock. The profile below shows how much.", "b")(picture(S, "lab2b", "terra1", (0, 41, 1110, 880)))
@lab(1, "The start of one real message from planes.bin. Four pulses say: here begins an airplane. Then each bit has two halves.", "b2")
def f(k):
    r = np.fromfile(ckt.ROOT / "tools/labs/acom/real/planes.bin", np.uint8).astype(float) - 127.5; m = np.hypot(r[::2], r[1::2]); a = 42070; fig, A = plot(6.2, 2.4, "time in µs", "size of the signal"); y = m[a - 6:a + 40]; x = (np.arange(len(y)) - 6) / 2; A.step(x, y, where="post", c=BLUE, lw=1.6); A.fill_between(x, y, step="post", color=BLUE, alpha=.15)
    for i in (0, 2, 7, 9): A.annotate("", (i / 2 + .25, y.max() * 1.02), (i / 2 + .25, y.max() * 1.2), arrowprops=dict(arrowstyle="->", color=RED))
    A.axvline(8, c=GREEN, ls="--", lw=1.2); A.text(2.2, y.max() * 1.24, "preamble", color=RED, ha="center", fontsize=10.5); A.text(12, y.max() * 1.1, "bits, 1 µs each", color=GREEN, ha="center", fontsize=10.5); A.set_ylim(0, y.max() * 1.4); fig.tight_layout(); figkit.save(fig, S, k)
lab(3, "The start file ber.grc: random bits, constellation, noise, decision, comparison.")(picture(S, "lab3", "grc_ber"))
@lab(3, "The received symbols of both modulations with the same signal power and noise. The dashed lines are the decision limits.", "b")
def f(k):
    r = np.random.default_rng(3); fig, A = plot(5.4, 2.7, n=2)
    for a, M, t in ((A[0], [-1, 1], "QPSK"), (A[1], [-3, -1, 1, 3], "16-QAM")):
        M = np.array(M) / math.sqrt(2 * np.mean(np.square(M))); z = r.choice(M, (900, 2)) + r.normal(0, .13, (900, 2)); a.plot(z[:, 0], z[:, 1], ".", ms=2.2, c=BLUE); [(a.axvline(v, c=RED, ls="--", lw=.9), a.axhline(v, c=RED, ls="--", lw=.9)) for v in (M[1:] + M[:-1]) / 2]; a.set_title(t, fontsize=11); a.set_aspect("equal"); a.set_xlim(-1.5, 1.5); a.set_ylim(-1.5, 1.5); bare(a)
    fig.tight_layout(); figkit.save(fig, S, k)
@lab(4, "19 sites. Left: all use the same frequency. Right: three groups of frequencies (reuse 3).")
def f(k):
    c = Ckt(U=.42); s3 = math.sqrt(3); H = [(q, r) for q in range(-2, 3) for r in range(-2, 3) if abs(q + r) <= 2]
    for o, g in ((0, 0), (9.6, 1)):
        for q, r in H: x, y = s3 * (q + r / 2) * 1, 1.5 * r; m = (0, 2, 3)[(q - r) % 3] if g else 0; c.poly([(o + x + math.cos(pi / 6 + i * pi / 3), y + math.sin(pi / 6 + i * pi / 3)) for i in range(6)], fc=F[m][0], ec=F[m][1], lw=1.2); L(c, (o + x, y - .3), (o + x, y + .25), lw=1.6); c.circ((o + x, y + .3), .09, fc=INK)
        c.txt((o, -4.7), "reuse 3" if g else "reuse 1", bold=True, fs=13)
    c.save(S, k)
@lab(5, "The satellite comes, passes, and goes. Only the speed along the line of sight changes the frequency.")
def f(k):
    c = Ckt(U=.42); t = np.linspace(.42, pi - .42, 60); c.plot(6 + 6 * np.cos(t), 4.4 * np.sin(t), c=GREY, ls="--"); G = (6, 0); L(c, (0, 0), (12, 0), c="#8a7a58", lw=2); c.txt((6, -.45), "you")
    for a, k_, n in ((2.6, BLUE, "higher tone"), (pi / 2, GREEN, "no shift"), (.55, RED, "lower tone")): p = (6 + 6 * math.cos(a), 4.4 * math.sin(a)); L(c, G, p, c=k_, lw=1.2, ls=":"); c.box(p[0] - .25, p[1] - .2, .5, .4, None, fc=F[2][0], ec=ORANGE); v = (6 * math.sin(a), -4.4 * math.cos(a)); n_ = math.hypot(*v) / 1.7; ar(c, p, (p[0] + v[0] / n_, p[1] + v[1] / n_), k_, 1.8); c.txt((p[0] + (0 if n == "no shift" else -.4 if k_ == BLUE else .45), p[1] + (.6 if n == "no shift" else .15)), n, c=k_, fs=10.5, ha="center" if n == "no shift" else "right" if k_ == BLUE else "left")
    c.save(S, k)
@lab(5, "What your plot should look like: an S. The nearest point is where the shift is zero, and the slope there gives the distance.", "b")
def f(k):
    fig, a = plot(4.6, 2.5, "time", "Doppler shift"); t = np.linspace(-1, 1, 300); a.plot(t, -t / np.sqrt(t ** 2 + .06), c=BLUE, lw=2.2); a.plot([-.28, .28], [1.14, -1.14], c=RED, ls="--"); a.axhline(0, c=GREY, lw=.8); a.plot(0, 0, "o", c=GREEN); a.text(.08, .1, "nearest point", c=GREEN, fontsize=10.5); a.text(-.22, 1.05, "slope", c=RED, fontsize=10.5); bare(a); fig.tight_layout(); figkit.save(fig, S, k)
@lab(6, "What events look like in an OTDR trace (an example, not your line). A peak is a reflection.")
def f(k):
    fig, a = plot(5.4, 2.7, "distance", "level in dB"); x = np.linspace(0, 30, 900); y = 30 - .3 * x; y[x > 7] -= .9; y[x > 14] -= 1.3; y[x > 21] -= 1.4
    for p, h in ((0, 5), (14, 5), (28, 7)): i = (x >= p) & (x < p + .35); y[i] += h
    r = np.random.default_rng(1); i = x > 28.35; y[i] = 6 + r.normal(0, 1.1, i.sum()); a.plot(x, y, c=BLUE, lw=1.7)
    for p, q, t in ((7, 29.5, "splice"), (14.2, 31.8, "connector"), (21, 22.5, "bend"), (28, 30.5, "end")): a.text(p, q, t, ha="center", va="bottom", fontsize=10.5, color=RED)
    a.text(25.6, 8, "noise", fontsize=10.5, ha="center", color="#555"); a.set_ylim(0, 38); a.set_xticks([]); fig.tight_layout(); figkit.save(fig, S, k)
@lab(6, "Loss of an event: extend the lines before and after it, and take the difference at the event.", "b")
def f(k):
    c = Ckt(U=.42); L(c, (0, 3), (5, 2.2), lw=2.2, c=BLUE); L(c, (5, 2.2), (5.2, .9), (11, 0), lw=2.2, c=BLUE); L(c, (5, 2.2), (11, 1.24), c=RED, ls="--"); L(c, (2, 1.4), (5.2, .9), c=RED, ls="--"); c.arrow((5.1, 2.15), (5.1, .95), c=GREEN, both=True); c.txt((5.4, 1.6), "loss", c=GREEN, ha="left"); c.save(S, k)
@lab(7, "Calls need lines only while they last. When all lines are busy, the next call is blocked.")
def f(k):
    c = Ckt(U=.42)
    for i, r in enumerate(([(0, 4), (4.6, 3), (9, 3.3)], [(1, 6.5), (8, 2)], [(2.2, 2.4), (5.6, 5)])):
        y = -i * .95; c.txt((-.3, y + .32), f"line {i + 1}", ha="right", fs=10.5); L(c, (0, y), (12.6, y), c="#bbb", lw=1); [c.box(a, y + .04, w, .6, None, fc=F[0][0], ec=BLUE) for a, w in r]
    ar(c, (6.3, -3.1), (6.3, -2.05), RED, 2); c.txt((6.3, -3.4), "a new call: blocked", c=RED); ar(c, (0, -4.1), (12.6, -4.1), "#555", 1.2); c.txt((12.6, -4.45), "time", ha="right", fs=10.5); c.save(S, k)
@lab(7, "What your chart should show: the traffic in each hour. The busy hour has the highest bar (example data).", "b")
def f(k):
    fig, a = plot(5, 2.4, "hour of the day", "traffic in erlang"); h = np.arange(24); y = 9 * np.exp(-((h - 11) / 2.4) ** 2) + 7 * np.exp(-((h - 16) / 2) ** 2) + .3; a.bar(h, y, color=[RED if v == y.max() else BLUE for v in y], width=.8); fig.tight_layout(); figkit.save(fig, S, k)
@lab(8, "The own channel in the middle, and the two neighbor channels in which only little power may land.")
def f(k):
    fig, a = plot(5.2, 2.7, "frequency from the center in kHz", "level in dB"); x = np.linspace(-45, 45, 700); r = np.random.default_rng(2); n = r.normal(0, 1.2, x.size)
    y = np.where(abs(x) < 8.5, 0, -32 - (abs(x) - 8.5) * .5); y = np.where((abs(x) >= 7.5) & (abs(x) < 9.5), -(abs(x) - 7.5) * 16, y); a.plot(x, y + n, c=BLUE, lw=1.3)
    for a0, b0, t, k_ in ((-37.5, -12.5, "neighbor", RED), (-12.5, 12.5, "own channel", GREEN), (12.5, 37.5, "neighbor", RED)): a.axvspan(a0, b0, color=k_, alpha=.1); a.text((a0 + b0) / 2, 7, t, ha="center", color=k_, fontsize=10.5)
    a.set_ylim(-62, 16); fig.tight_layout(); figkit.save(fig, S, k)
@lab(9, "The receiver that you build, block after block.")
def f(k):
    c = Ckt(U=.42); T = [("recording", 4), ("level", 5), ("matched\nfilter", 0), ("symbol\nclock", 3), ("frequency,\nphase", 2), ("decision", 0), ("messages", 4)]; P_ = [(0, 0), (3.6, 0), (7.2, 0), (10.8, 0), (10.8, -2.4), (7.2, -2.4), (3.6, -2.4)]
    for (t, m), p in zip(T, P_): bx(c, *p, 2.8, 1.3, t, m, 11)
    for a, b in zip(P_, P_[1:]): d = (np.sign(b[0] - a[0]), np.sign(b[1] - a[1])); ar(c, (a[0] + 1.4 * d[0], a[1] + .65 * d[1]), (b[0] - 1.4 * d[0], b[1] - .65 * d[1]))
    c.save(S, k)
lab(9, "The start file packet.grc in GNU Radio Companion.", "a2")(picture(S, "lab9a2", "grc_packet"))
@lab(9, "The symbols after each step: first a cloud, then a ring, at the end four points.", "b")
def f(k):
    r = np.random.default_rng(5); n = 700; z = (r.choice([-1, 1], n) + 1j * r.choice([-1, 1], n)) / math.sqrt(2); w = .1 * (r.normal(size=n) + 1j * r.normal(size=n)); fig, A = plot(6, 2.3, n=3); rot = np.exp(1j * np.linspace(0, 40, n))
    for a, q, t in zip(A, ((z * r.uniform(.1, 1.1, n) + .3 * np.roll(z, 1) + w) * rot, z * rot + w, z + w), ("wrong clock", "clock is right", "phase is right")): a.plot(q.real, q.imag, ".", ms=2.4, c=BLUE); a.set_title(t, fontsize=11); a.set_aspect("equal"); a.set_xlim(-1.6, 1.6); a.set_ylim(-1.6, 1.6); bare(a)
    fig.tight_layout(); figkit.save(fig, S, k)
if __name__ == "__main__": go(S)
