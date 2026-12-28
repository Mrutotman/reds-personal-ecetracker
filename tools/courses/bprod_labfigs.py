"""Figures of the broadcast production labs."""
from labfig import *
S = "bprod"
@lab(1, "An interlaced picture has two halves. When something moves, both halves do not fit together (left). A progressive picture has all lines from one moment (right).")
def f(k):
    c = Ckt(U=.42)
    for o, t in ((0, "interlaced"), (7, "progressive")):
        c.box(o, 0, 5.6, 4.2, None, fc="#24344d", ec=INK, r=0)
        for i in range(21):
            y = 4.1 - i * .2; h = math.sqrt(max(0, 1.5 ** 2 - (y - 2.05) ** 2)); d = .5 if (o == 0 and i % 2) else 0
            if h: L(c, (o + 2.5 + d - h, y - .05), (o + 2.5 + d + h, y - .05), c="#ffd76a", lw=2.7, z=5)
        c.txt((o + 2.8, -.4), t)
    c.save(S, k)
@lab(1, "4:2:2 and 4:2:0: brightness (dots) for each pixel, color (squares) for fewer pixels.", "b")
def f(k):
    c = Ckt(U=.42)
    for o, t in ((0, "4:4:4"), (4.6, "4:2:2"), (9.2, "4:2:0")):
        for i in range(4):
            for j in range(4): w = 1 if o == 0 else 2; h = 2 if o > 9 else 1; (i % w == 0 and j % h == 0) and c.box(o + i * .9 + .04, -j * .9 - (h - 1) * .9 + .04, w * .9 - .08, h * .9 - .08, None, fc=F[2][0], ec=ORANGE, r=0); c.circ((o + i * .9 + .45, -j * .9 + .45), .13, fc=INK)
        c.txt((o + 1.8, -3.2), t, bold=True)
    c.save(S, k)
lab(2, "The recording voice.flac in Audacity: a real voice, quiet, with hum, noise and three clicks.")(picture(S, "lab2", "aud1"))
@lab(2, "The order of the repair. The loudness always comes last.", "b")
def f(k):
    c = Ckt(U=.42); P_ = [("clicks\nout", 1), ("high-pass,\nnotch", 0), ("noise\nreduction", 4), ("compressor", 2), ("loudness", 3)]; flowrow(c, [(t, m, None) for t, m in P_], w=2.5, g=.5, h=1.3); c.save(S, k)
lab(3, "The start picture chart.mp4: the five fields in the upper row should be gray.")(picture(S, "lab3", "bp_chart"))
@lab(3, "The parade of the start picture. In the upper row of the chart, red, green and blue must become equal.", "b")
def f(k):
    from PIL import Image
    im = np.asarray(Image.open(f"{SHOTS}/bp_chart.png").convert("RGB")).astype(float); up = im[100:200, 60:1220]; fig, A = plot(5.6, 2.5, "", "level", 3)
    for i, a in enumerate(A): q = up[::9, ::4, i]; x = np.tile(np.arange(q.shape[1]), q.shape[0]); a.plot(x, q.ravel() / 2.55, ".", ms=1.6, c=("#d33", "#2a2", "#36c")[i]); a.set_ylim(0, 100); a.set_xticks([]); a.set_title(("red", "green", "blue")[i], fontsize=11); i and a.set_yticklabels([])
    fig.tight_layout(); figkit.save(fig, S, k)
lab(3, "scene.mp4 from the same camera. Your correction must also bring the skin and the shirt back.", "b2")(picture(S, "lab3b2", "bp_scene"))
@lab(4, "The studio from above. The green wall gets its own even light, and the person stands far away from it.")
def f(k):
    c = Ckt(U=.42); c.poly([(0, 6), (9, 6), (9, 6.35), (0, 6.35)], fc="#3cb043"); c.txt((4.5, 6.75), "green wall", c=GREEN); c.circ((4.5, 3), .42, fc=F[2][0], ec=INK); c.txt((5.1, 3), "person", ha="left", fs=10.5); bx(c, 4.5, -.6, 1.8, .8, "camera", 4, 10); [bx(c, x, 4.9, 1.1, .5, "light", 3, 9.5) for x in (.2, 8.8)]; ar(c, (.6, 5.2), (2.6, 5.95), GREEN); ar(c, (8.4, 5.2), (6.4, 5.95), GREEN); bx(c, 1, .6, 1.4, .6, "key", 2, 10.5); bx(c, 8, .6, 1.4, .6, "fill", 2, 10.5); ar(c, (1.5, .95), (4.1, 2.7), ORANGE); ar(c, (7.5, .95), (4.9, 2.7), ORANGE); c.arrow((2.9, 3.05), (2.9, 5.95), c="#555", lw=1.1, both=True); c.txt((2.7, 4), "far", ha="right", fs=10.5); c.save(S, k)
lab(4, "The scene in OBS Studio with a first try of the key: folds, corners and edges are still green.", "b")(picture(S, "lab4b", "obs2", (0, 0, 1080, 728)))
@lab(5, "How a timeline works. Shot 3 is a J-cut: its sound starts before its picture.")
def f(k):
    c = Ckt(U=.42); 
    for y, t in ((1.1, "picture"), (0, "sound")): c.txt((-.2, y + .4), t, ha="right", fs=10.5)
    for i, (n, w, m) in enumerate((("shot 1", 3, 0), ("shot 2", 2.6, 3), ("shot 3", 3.4, 2), ("shot 4", 2.6, 1))): x = [0, 3, 5.6, 9][i]; c.box(x, 1.1, w, .85, n, fc=F[m][0], ec=F[m][1], fs=10.5, r=0); a = x - (1 if i == 2 else 0); b = x + w - (1 if i == 1 else 0); c.box(a, 0, b - a, .85, None, fc=F[m][0], ec=F[m][1], r=0)
    [L(c, (x, y0), (x, y1), c=RED, ls="--") for x, y0, y1 in ((5.6, -.3, 2.3), (4.6, -.6, .85))]; c.txt((5.65, 2.55), "cut of the picture", c=RED, fs=10.5); c.txt((4.5, -.9), "cut of the sound", c=RED, fs=10.5); c.save(S, k)
@lab(5, "In an edit list, “Out” is the first frame that is not in the edit any more.", "b")
def f(k):
    c = Ckt(U=.42)
    for i in range(12): on = 3 <= i < 9; c.box(i * 1.05, 0, .98, .8, str(i + 10), fc=F[3][0] if on else "white", ec=GREEN if on else "#bbb", fs=10.5, r=0)
    for i, t in ((3, "In = 13"), (9, "Out = 19")): ar(c, (i * 1.05 + .5, 1.6), (i * 1.05 + .5, .85), RED); c.txt((i * 1.05 + .5, 1.9), t, c=RED)
    c.txt((6.3, -.4), "19 − 13 = 6 frames", c=GREEN); c.save(S, k)
lab(5, "The clips A to E with name, time code, and the strip that check.py reads. Film: Big Buck Bunny, © Blender Foundation, CC BY 3.0.", "b2")(picture(S, "lab5b2", "bp_clips"))
lab(6, "One frame of sport.mp4. The camera moves fast, and grain costs many bits. Film: Big Buck Bunny, © Blender Foundation, CC BY 3.0.")(picture(S, "lab6", "bp_sport"))
@lab(6, "I frames are whole pictures and large. P and B frames only hold changes. A player can start only at an I frame.", "b")
def f(k):
    c = Ckt(U=.42); c.txt((0, 3.4), "size of the frames", ha="left", fs=10.5)
    for i, t in enumerate("IBBPBBPBBPBBIBBP"): h, m = {"I": (2.8, 1), "P": (1.3, 0), "B": (.6, 4)}[t]; c.box(i * .8, 0, .68, h, None, fc=F[m][0], ec=F[m][1], r=0); c.txt((i * .8 + .34, -.35), t, fs=10.5, c=F[m][1])
    c.arrow((0, -.9), (9.6, -.9), c="#555", lw=1.1, both=True); c.txt((4.8, -1.3), "distance of key frames", fs=10.5); c.save(S, k)
@lab(7, "The minute as a clock. The ident C comes at the start of each half.")
def f(k):
    c = Ckt(U=.42); R = 3; t0 = 0; M = dict(C=1, A=0, B=3, D=2, E=4)
    for n, d in (("C", 5), ("A", 10), ("B", 10), ("D", 5), ("C", 5), ("E", 10), ("A", 10), ("D", 5)):
        a = [pi / 2 - (t0 + d * i / 20) / 60 * 2 * pi for i in range(21)]; c.poly([(0, 0)] + [(R * math.cos(v), R * math.sin(v)) for v in a], fc=F[M[n]][0], ec=F[M[n]][1]); v = a[10]; c.txt((.68 * R * math.cos(v), .68 * R * math.sin(v)), n, bold=True); t0 += d
    c.txt((0, 3.35), "0 s"); c.txt((0, -3.35), "30 s"); c.save(S, k)
@lab(7, "Before: each clip has its own loudness. After: all are on the same line, and nobody needs the remote control (example).", "b")
def f(k):
    c = Ckt(U=.42)
    for o, H, t in ((0, (1.2, 2.9, .8, 2.3, 1.7), "before"), (6.6, (1.9,) * 5, "after")): [c.box(o + i * 1.05, 0, .85, h, n, fc=F[0 if o else 1][0], ec=F[0 if o else 1][1], fs=10.5, r=0) for i, (h, n) in enumerate(zip(H, "ABCDE"))]; L(c, (o - .2, 1.9), (o + 5.3, 1.9), c=GREEN, ls="--"); c.txt((o + 2.5, -.45), t)
    c.txt((12.1, 1.9), "−23 LUFS", c=GREEN, ha="left", fs=10.5); c.save(S, k)
@lab(8, "A caption: at most two lines, broken at a good place, inside the safe area.")
def f(k):
    c = Ckt(U=.42); c.box(0, 0, 9.6, 5.4, None, fc="#24344d", ec=INK, r=0); L(c, (.5, .3), (9.1, .3), (9.1, 5.1), (.5, 5.1), (.5, .3), c="#9fd0a0", ls="--", z=4); c.circ((4.8, 3.6), .75, fc="#e7c39c", ec="#e7c39c"); c.poly([(3.3, 1.4), (3.7, 2.7), (5.9, 2.7), (6.3, 1.4)], fc="#5c79a8", ec="#5c79a8"); c.box(1.5, .55, 6.6, 1.15, None, fc="#101010", ec="#101010"); c.txt((4.8, 1.12), "The library is open again,\nand it has new rooms.", c="white", fs=11); c.txt((9.8, 4.6), "safe area", ha="left", c=GREEN, fs=10.5); c.save(S, k)
@lab(8, "Timing: the caption starts with the voice, and never ends before it.", "b")
def f(k):
    c = Ckt(U=.42); r = np.random.default_rng(3); x = np.linspace(0, 12.5, 500); e = sum(np.clip(np.minimum(x - a, b - x) * 4, 0, 1) for a, b in ((.8, 4.6), (6, 11))); c.plot(x, 1.6 + e * r.uniform(-.8, .8, 500), lw=.9)
    for a, b in ((.8, 5), (6, 11.4)): c.box(a, -.3, b - a, .8, "caption", fc=F[2][0], ec=ORANGE, fs=10.5, r=0); L(c, (a, .5), (a, 2.6), c=RED, ls="--")
    c.txt((-.1, 1.6), "voice", ha="right", fs=10.5); c.save(S, k)
@lab(9, "The plan of the 30 seconds. The voice lies under everything.")
def f(k):
    c = Ckt(U=.42)
    for y, t in ((2.2, "picture"), (1.1, "graphics"), (0, "voice")): c.txt((-.2, y + .4), t, ha="right", fs=10.5)
    for x, w, t, m in ((0, 3.4, "speaker", 0), (3.4, 2.7, "clip", 3), (6.1, 2.7, "clip", 3), (8.8, 3.4, "speaker", 0)): c.box(x, 2.2, w, .85, t, fc=F[m][0], ec=F[m][1], fs=10.5, r=0)
    c.box(.5, 1.1, 2.2, .85, "name", fc=F[2][0], ec=ORANGE, fs=10.5, r=0); c.box(4, 1.1, 3, .85, "one more", fc=F[2][0], ec=ORANGE, fs=10.5, r=0); c.box(.2, 0, 11.6, .85, "your voice, clean and loud enough", fc=F[4][0], ec=GREY, fs=10.5, r=0); ar(c, (0, -.4), (12.2, -.4), "#555", 1.2); c.txt((0, -.8), "0 s", fs=10.5); c.txt((12.2, -.8), "30 s", fs=10.5); c.save(S, k)
if __name__ == "__main__": go(S)
