"""Figures of the broadcast transmission labs."""
from labfig import *
S = "btx"
lab(1, "The start file fm.grc in GNU Radio Companion: a mono transmitter.")(picture(S, "lab1", "grc_fm"))
@lab(1, "The stereo signal before the FM modulator: sum, pilot tone, and the difference around a carrier that is not there.", "b")
def f(k):
    c = Ckt(U=.42); X = lambda f_: f_ * .23; c.poly([(X(.2), 0), (X(.2), 2.4), (X(15), 2.4), (X(15), 0)], fc=F[0][0], ec=BLUE); c.txt((X(7.5), 1.2), "L + R"); L(c, (X(19), 0), (X(19), 1.5), c=RED, lw=3); c.txt((X(19), 1.8), "pilot", c=RED, fs=10.5)
    for a, b in ((23, 38), (38, 53)): c.poly([(X(a), 0), (X(a), 1.7), (X(b), 1.7), (X(b), 0)], fc=F[3][0], ec=GREEN)
    L(c, (X(38), 0), (X(38), 2.3), c="#777", ls="--"); c.txt((X(38), 2.6), "L − R", c=GREEN); ar(c, (0, 0), (X(57), 0), "#444", 1.2); [c.txt((X(v), -.4), str(v), fs=10.5) for v in (15, 23, 38, 53)]; c.txt((X(57), -.9), "frequency in kHz", ha="right", fs=10.5); c.save(S, k)
@lab(2, "Each OFDM symbol starts with a copy of its own end. An echo that is shorter than this guard does no harm.")
def f(k):
    c = Ckt(U=.42)
    for y, o, t, a in ((0, 0, "direct", 1), (-1.5, .8, "echo", 0)):
        c.txt((-.3, y + .4), t, ha="right", fs=10.5)
        for i in range(2): x = o + i * 6; c.box(x, y, 1.2, .85, "guard" if a else None, fc=F[2][0], ec=ORANGE, fs=10, r=0); c.box(x + 1.2, y, 4.8, .85, f"symbol {i + 1}", fc=F[0][0], ec=BLUE, fs=10.5, r=0)
    [L(c, (x, 1.2), (x, -1.8), c=GREEN, ls="--") for x in (1.2, 6)]; c.arrow((1.2, 1.15), (6, 1.15), c=GREEN, both=True); c.txt((3.6, 1.45), "the receiver uses this window", c=GREEN, fs=10.5); c.save(S, k)
@lab(2, "MER compares the ideal point with the error vector to the received point.", "b")
def f(k):
    c = Ckt(U=.42); r = np.random.default_rng(1)
    for x in (-3, -1, 1, 3):
        for y in (-3, -1, 1, 3): [c.circ((x + u, y + v), .05, fc=BLUE, ec=BLUE) for u, v in r.normal(0, .2, (22, 2))]; c.circ((x, y), .09, fc=RED, ec=RED, z=6)
    ar(c, (-3.8, 0), (3.9, 0), "#444", 1.1); ar(c, (0, -3.8), (0, 3.9), "#444", 1.1); ar(c, (3, 3), (3.55, 3.4), RED, 2); c.txt((3.8, 3.5), "error", c=RED, ha="left", fs=11); ar(c, (0, 0), (3, 3), GREEN, 1.6); c.txt((1.7, 2.25), "ideal", c=GREEN, fs=11, ha="right"); c.save(S, k)
@lab(3, "The four tubes of yagi.nec from above. The radio waves should leave to the right.")
def f(k):
    c = Ckt(U=.42); L(c, (-.6, 0), (8.4, 0), c="#999", lw=3)
    for x, h, t in ((0, 3.2, "reflector"), (2.8, 3, "dipole"), (5, 2.85, "director 1"), (7.6, 2.8, "director 2")): L(c, (x, -h), (x, h), lw=3.4, c=RED if t == "dipole" else BLUE); c.txt((x, h + .35), t, fs=10.5)
    c.circ((2.8, 0), .22, fc="white", ec=RED); c.txt((3.1, -.5), "feed", c=RED, ha="left", fs=10.5); ar(c, (8.8, 0), (11.4, 0), GREEN, 2.6); c.txt((10.1, .4), "front", c=GREEN); c.arrow((0, -3.6), (2.8, -3.6), c="#555", lw=1.1, both=True); c.txt((1.4, -4), "distance", fs=10.5); c.save(S, k)
lab(3, "The start file yagi.nec in xnec2c.", "b")(picture(S, "lab3b", "xn2"))
Q = {"STATION": (121.3, 14.4), "PORT": (121.42, 14.24), "NORTH": (121.42, 14.88), "VALLEY": (121.52, 14.55), "EAST": (121.88, 14.45), "RIDGE": (121.3, 14.62)}
def land(pts, k, lines=()):
    src = (ckt.ROOT / "tools/labs/btx/splat/make_map.py").read_text().split("with open")[0]; g = {}; exec(src, g); z = g["z"][::4, ::4]
    from matplotlib.colors import LightSource
    fig, a = plot(4.8, 4.5, "degrees east", "degrees north"); rgb = LightSource(315, 40).shade(z.astype(float), plt.cm.terrain, vert_exag=.02, blend_mode="soft", vmin=-250, vmax=900); a.imshow(rgb, origin="lower", extent=(121, 122, 14, 15), aspect=1.03)
    for n, (x, y) in pts.items(): m = n == "STATION"; a.plot(x, y, "^" if m else "o", c=RED if m else INK, ms=9 if m else 6, mec="white"); a.annotate(n, (x, y), (6, 5), textcoords="offset points", fontsize=10.5, weight="bold", color=RED if m else INK, bbox=dict(fc="white", ec="none", alpha=.75, pad=1))
    a.grid(False); fig.tight_layout()
    fig.savefig("/tmp/_land.png", dpi=190); plt.close(fig)
    from PIL import Image
    Image.open("/tmp/_land.png").convert("RGB").save(ckt.ROOT / "content" / S / "fig" / f"{k}.webp", quality=84, method=6)
lab(4, "The invented landscape with the station and the five towns. Brown and white places are hills.")(lambda k: land(Q, k))
@lab(4, "Behind a mountain, the field is weak. More height at the station helps to look over it.", "b")
def f(k):
    c = Ckt(U=.42); x = np.linspace(0, 13, 100); g = .3 + 2 * np.exp(-((x - 7) / 1.1) ** 2); c.poly([(0, -.4)] + list(zip(x, g)) + [(13, -.4)], fc="#e7dfcf", ec="#8a7a58"); L(c, (1, .3), (1, 4.6), lw=2.4)
    for h, k_, e in ((1.8, RED, (6.4, 1.79)), (4.6, GREEN, (12, .7))): c.circ((1, h), .13, fc=k_, ec=k_); L(c, (1, h), e, c=k_, lw=2)
    c.txt((6.3, 2.15), "✕", c=RED, fs=14, ha="right"); bx(c, 12.2, .6, .9, .6, "", 2); c.txt((12.2, 1.2), "town", fs=10.5); c.txt((1.3, 1.35), "30 m", ha="left", fs=10.5, c=RED); c.txt((1.3, 4.9), "higher", ha="left", fs=10.5, c=GREEN); c.save(S, k)
@lab(5, "Two angles aim the dish: the elevation up from the horizon, and the azimuth from the north.")
def f(k):
    c = Ckt(U=.42); L(c, (0, 0), (6, 0), c="#8a7a58", lw=2); t = np.linspace(-1.15, 1.15, 40); an = .85; c.plot(1.4 + .5 * np.cos(an) * (t ** 2 * .6) * 1 - np.sin(an) * t, 1.4 + .5 * np.sin(an) * (t ** 2 * .6) + np.cos(an) * t, lw=3, c=BLUE); L(c, (1.4, 1.4), (1.4, 0), lw=2.4); P0 = (1.4 + 4.6 * math.cos(an), 1.4 + 4.6 * math.sin(an)); L(c, (1.5, 1.5), P0, c=GREEN, ls="--"); L(c, (1.4, 1.4), (5.4, 1.4), c="#aaa", ls=":"); a = np.linspace(0, an, 20); c.plot(1.4 + 2.6 * np.cos(a), 1.4 + 2.6 * np.sin(a), c=RED); c.txt((4.3, 2.4), "elevation", c=RED, fs=10.5, ha="left"); c.box(P0[0] - .3, P0[1] - .2, .6, .4, None, fc=F[2][0], ec=ORANGE)
    C = (10, 2.4); c.circ(C, 1.9, fc="white", ec="#aaa"); [c.txt((C[0] + 2.2 * math.sin(v), C[1] + 2.2 * math.cos(v)), n, fs=11) for n, v in (("N", 0), ("E", pi / 2), ("S", pi), ("W", 1.5 * pi))]; ar(c, C, (C[0], C[1] + 1.8), "#777"); v = 2.2; ar(c, C, (C[0] + 1.8 * math.sin(v), C[1] + 1.8 * math.cos(v)), GREEN, 2); a = np.linspace(0, v, 30); c.plot(C[0] + .8 * np.sin(a), C[1] + .8 * np.cos(a), c=RED); c.txt((C[0] + .85, C[1] + .75), "azimuth", c=RED, fs=10.5, ha="left"); c.txt((2.8, -.5), "from the side", fs=10.5); c.txt((10, -.5), "from above", fs=10.5); c.save(S, k)
@lab(5, "The link: power, distance and the size of the dish decide. Rain takes signal, and adds noise.", "b")
def f(k):
    c = Ckt(U=.42); c.box(0, 4.4, 2, .9, "satellite", fc=F[2][0], ec=ORANGE, fs=10.5); c.poly([(5.2, 2.6), (5.2, 3.3), (6.1, 3.9), (7.3, 3.7), (8.1, 3.1), (8, 2.6)], fc=F[4][0], ec=GREY); c.txt((6.6, 3.1), "rain", fs=11); [L(c, (5.5 + i * .55, 2.45), (5.3 + i * .55, 1.9), c=BLUE) for i in range(5)]; ar(c, (2.1, 4.6), (10.4, .9), RED, 1.8); bx(c, 11.4, .5, 1.8, .9, "dish", 0, 10.5); c.txt((3.2, 4.75), "EIRP", ha="left", c=RED, fs=10.5); c.txt((8.6, 2), "loss of the way", ha="left", c=RED, fs=10.5); c.txt((11.4, -.3), "gain, noise", fs=10.5); c.save(S, k)
@lab(6, "Three programs share one stream. Tables (PAT, PMT) say which packets belong together, and empty packets fill the rest.")
def f(k):
    c = Ckt(U=.42)
    for y, t, m in ((2.2, "101 Campus News", 0), (.8, "102 Campus Sport", 3), (-.6, "103 Campus Radio", 2)): bx(c, 0, y, 4, 1, t, m, 10.5); ar(c, (2, y), (3.6, .8 + (y - .8) * .3))
    bx(c, 4.7, .8, 2.1, 1.8, "multi-\nplexer", 4); x = 6.2
    for m, t in ((1, "T"), (0, ""), (0, ""), (3, ""), (0, ""), (2, ""), (3, ""), (3, ""), (5, "empty"), (0, "")): w = 1.15 if t == "empty" else .62; c.box(x, .45, w, .7, t, fc=F[m][0], ec=F[m][1], fs=9.5, r=0); x += w + .04
    c.txt((9.4, -.2), "one stream, constant bit rate", fs=10.5); c.txt((6.5, 1.5), "tables", fs=10.5, c=RED); c.save(S, k)
@lab(7, "Three versions, cut at the same times. The player can change the version at each border.")
def f(k):
    c = Ckt(U=.42); W = [2, 2, 1, 0, 0, 1, 2]
    for r, (t, m) in enumerate((("240p", 1), ("360p", 2), ("720p", 3))):
        c.txt((-.3, r * 1.1 + .4), t, ha="right")
        for i in range(7): on = W[i] == r; c.box(i * 1.7, r * 1.1, 1.62, .8, "4 s", fc=F[m][0] if on else "white", ec=F[m][1] if on else "#bbb", fs=10.5, c=INK if on else "#aaa", r=0)
    x = 11.9; ar(c, (0, -.5), (x, -.5), "#555", 1.2); c.txt((6.2, -.9), "bus drives into a tunnel", fs=10.5, c=RED); c.txt((x, -.9), "time", fs=10.5, ha="right"); c.save(S, k)
@lab(8, "Two meters on the line: power to the antenna, and power that comes back.")
def f(k):
    c = Ckt(U=.42); bx(c, 0, 0, 2.8, 1.7, "transmitter\nwith fan", 0, 10.5); bx(c, 5, 0, 2.2, 1.3, "coupler", 4, 10.5); L(c, (1.4, 0), (3.9, 0), lw=3); L(c, (6.1, 0), (11, 0), (11, 2.6), lw=3); L(c, (10, 3.8), (11, 2.6), (12, 3.8), lw=2.4); L(c, (11, 2.6), (11, 3.9), lw=2.4); ar(c, (6.9, .4), (10.2, .4), GREEN, 2); c.txt((8.5, .75), "forward", c=GREEN, fs=10.5); ar(c, (10.2, -.45), (6.9, -.45), RED, 2); c.txt((8.5, -.85), "reflected", c=RED, fs=10.5); c.txt((11.4, 1.5), "water?", ha="left", c=BLUE, fs=10.5); c.txt((0, -1.3), "heat?", c=RED, fs=10.5); c.save(S, k)
@lab(8, "How a slow fault looks (example): each day is noisy, but the mean of 24 hours shows when it starts.", "b")
def f(k):
    fig, a = plot(5, 2.5, "day", "temperature"); r = np.random.default_rng(2); d = np.linspace(0, 60, 1440); b = 47 + np.maximum(0, d - 38) * .45; y = b + 2.5 * np.sin(2 * pi * d) + r.normal(0, .8, d.size); a.plot(d, y, c="#9db7dd", lw=.7); a.plot(d[12:-11], np.convolve(y, np.ones(24) / 24, "valid"), c=RED, lw=2); bare(a); fig.tight_layout(); figkit.save(fig, S, k)
@lab(9, "From the microphone to five towns: the parts that you design.")
def f(k):
    c = Ckt(U=.42); P_ = [("studio", 0, 0, 3), ("radio link", 3.5, 0, 0), ("transmitter", 7, 0, 1), ("filter", 10.5, 0, 4), ("cable", 10.5, -2.2, 4), ("antenna", 7, -2.2, 0), ("five towns", 3.5, -2.2, 3)]; [bx(c, x, y, 2.7, 1.1, t, m) for t, x, y, m in P_]
    for a, b in zip(P_, P_[1:]): d = (np.sign(b[1] - a[1]), np.sign(b[2] - a[2])); ar(c, (a[1] + 1.35 * d[0], a[2] + .55 * d[1]), (b[1] - 1.35 * d[0], b[2] - .55 * d[1]), RED if a[0] == "antenna" else INK)
    c.save(S, k)
if __name__ == "__main__": go(S)
