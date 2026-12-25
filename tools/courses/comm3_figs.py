"""Lesson figures for ECEN 303 Data Communications. Run: python3 tools/courses/comm3_figs.py [names…]  → content/comm3/fig/*.svg"""
import sys
from ckt import *
S = "comm3"; FIG = {}
def fig(f): FIG[f.__name__] = f; return f
def pc(c, x, y, t=None, s=1): c.box(x - .7 * s, y - .5 * s, 1.4 * s, .95 * s, None, r=.12); c.line([(x - .45 * s, y - .68 * s), (x + .45 * s, y - .68 * s)], c=BLUE, lw=2.4); t and c.txt((x, y - 1.15 * s), t, fs=10.5)
def bx(c, x, y, w, h, t, red=0, fs=10.5): f = [(LBLUE, BLUE), (LRED, RED), (LYEL, ORANGE), (LGREY, GREY)][red]; c.box(x - w / 2, y - h / 2, w, h, t, fc=f[0], ec=f[1], fs=fs)
def ar(c, a, b, col=INK, lw=1.4, both=False): c.arrow(a, b, c=col, lw=lw, both=both)
def cells(c, x, y, P_, h=1.1, fs=10):
    for t, w, k, l in P_: f = [(LBLUE, BLUE), (LRED, RED), (LYEL, ORANGE), (LGREY, GREY), ("white", INK)][k]; c.box(x, y, w, h, t, fc=f[0], ec=f[1], fs=fs, r=0); l and c.txt((x + w / 2, y - .38), l, fs=9.5, c="#555"); x += w
    return x
def ring(n, r, a=90): return [(r * np.cos(np.radians(a + 360 * i / n)), r * np.sin(np.radians(a + 360 * i / n))) for i in range(n)]

@fig
def circuit():
    c = Ckt(U=.4); bx(c, 0, 0, 2.2, 1.3, "DTE\ncomputer"); bx(c, 4, 0, 2.2, 1.3, "DCE\nmodem", 2); bx(c, 10.6, 0, 2.2, 1.3, "DCE\nmodem", 2); bx(c, 14.6, 0, 2.2, 1.3, "DTE\ncomputer")
    for a, b in ((1.1, 2.9), (11.7, 13.5)): ar(c, (a, 0), (b, 0), both=True)
    c.line([(5.1, 0), (9.5, 0)], c=ORANGE, lw=3); c.txt((7.3, .4), "transmission medium", fs=10.5); c.txt((0, -1.15), "source, transmitter", fs=10); c.txt((14.6, -1.15), "receiver, destination", fs=10); c.txt((2, .4), "digital", fs=9.5, c="#666"); c.save(S, "circuit")
@fig
def topo():
    c = Ckt(U=.31); node = lambda p: c.circ(p, .24, fc=LBLUE, ec=BLUE)
    c.at(0, 0); P_ = ring(6, 1.35); [c.line([(0, 0), p], c="#555", lw=1.3) for p in P_]; [node(p) for p in P_]; c.box(-.3, -.24, .6, .48, None, fc=LYEL, ec=ORANGE); c.txt((0, -2.1), "Star", bold=True)
    c.at(4.7, 0); c.line([(-1.7, 0), (1.7, 0)], c=ORANGE, lw=3); [(c.line([(x, 0), (x, .8 * s)], c="#555", lw=1.3), node((x, 1 * s))) for x, s in ((-1.3, 1), (-.5, -1), (.3, 1), (1.1, -1))]; [c.box(x - .08, -.2, .16, .4, None, fc=INK, ec=INK, r=0) for x in (-1.75, 1.75)]; c.txt((0, -2.1), "Bus", bold=True)
    c.at(9.4, 0); c.circ((0, 0), 1.3, fc="none", ec="#555"); [node(p) for p in ring(6, 1.3)]; c.txt((0, -2.1), "Ring", bold=True)
    c.at(13.6, 0); P_ = ring(5, 1.35); [c.line([P_[i], P_[j]], c="#555", lw=1.1) for i in range(5) for j in range(i)]; [node(p) for p in P_]; c.txt((0, -2.1), "Mesh", bold=True)
    c.at(18.4, 0); c.line([(-1.9, .9), (1.9, .9)], c=ORANGE, lw=3)
    for x in (-1.1, 1.1): c.line([(x, .9), (x, .1)], c="#555", lw=1.3); [(c.line([(x, .1), (x + d, -.9)], c="#555", lw=1.3), node((x + d, -1.05))) for d in (-.65, 0, .65)]; c.box(x - .25, -.12, .5, .42, None, fc=LYEL, ec=ORANGE)
    c.txt((0, -2.1), "Hybrid", bold=True); c.save(S, "topo")
@fig
def modes():
    c = Ckt(U=.4)
    for i, (t, A) in enumerate((("Simplex", [(0, 1, BLUE, "")]), ("Half duplex", [(.18, 1, BLUE, ""), (-.18, -1, RED, "")]), ("Full duplex", [(.18, 1, BLUE, ""), (-.18, -1, RED, "")]))):
        y = -1.7 * i; c.txt((-1.2, y), t, ha="right", bold=True); pc(c, 0, y, None, .85); pc(c, 5.6, y, None, .85)
        for d, s, col, _ in A: ar(c, (.8, y + d) if s > 0 else (4.8, y + d), (4.8, y + d) if s > 0 else (.8, y + d), col, 1.8)
        c.txt((6.8, y), ("one way only", "one direction at a time", "both at the same time")[i], ha="left", fs=10.5, c="#555")
    y = -5.2; c.txt((-1.2, y), "Full/full duplex", ha="right", bold=True); [pc(c, x, y, None, .85) for x in (0, 2.8, 5.6)]; ar(c, (.75, y), (2.05, y), BLUE, 1.8); ar(c, (3.55, y), (4.85, y), BLUE, 1.8); c.txt((6.8, y), "with two different stations", ha="left", fs=10.5, c="#555"); c.save(S, "modes")
@fig
def hybrid():
    c = Ckt(U=.4)
    for x, s in ((0, 1), (15, -1)): c.box(x - .95, -.65, 1.9, 1.3, "telephone", fs=10); c.line([(x + s * .95, .15), (x + s * 2.7, .15)], c=ORANGE); c.line([(x + s * .95, -.15), (x + s * 2.7, -.15)], c=ORANGE); c.txt((x + s * 1.85, .55), "2-wire", fs=9.5); bx(c, x + s * 3.55, 0, 1.7, 2.6, "Hybrid", 2); c.box(x + s * 3.55 - .75, -2.9, 1.5, .8, "balance", fc=LGREY, ec=GREY, fs=9.5); c.line([(x + s * 3.55, -1.3), (x + s * 3.55, -2.1)])
    for y, a, b, col in ((.85, 4.4, 10.6, BLUE), (-.85, 10.6, 4.4, RED)): ar(c, (a, y), (b, y), col, 1.8); s = np.sign(b - a); c.poly([(7.5 - s * .5, y - .5), (7.5 - s * .5, y + .5), (7.5 + s * .5, y)], fc="white", ec=col)
    c.txt((7.5, 0), "4-wire trunk", fs=10.5); c.save(S, "hybrid")
@fig
def vrclrc():
    c = Ckt(U=.42); W = "DATA"; R_ = [format(ord(x), "07b") for x in W]; bad = (1, 4); w = .8
    for i, r in enumerate(R_):
        c.txt((-.5, -i * w + w / 2), W[i], bold=True); p = str(r.count("1") % 2)
        for j, b in enumerate(r): e = (i, j) == bad; b = str(1 - int(b)) if e else b; c.box(j * w, -i * w, w, w, b, fc=LRED if e else "white", ec=INK, r=0, fs=11)
        c.box(7.3 * w, -i * w, w, w, p, fc=LYEL, ec=ORANGE, r=0, fs=11)
    for j in range(7): c.box(j * w, -4.3 * w, w, w, str(sum(int(r[j]) for r in R_) % 2), fc=LBLUE, ec=BLUE, r=0, fs=11)
    c.txt((7.8 * w, 1.15), "VRC", bold=True, c=ORANGE); c.txt((-.7, -4.3 * w + w / 2), "LRC", bold=True, c=BLUE); c.arrow((9.4 * w, -.5 * w), (8.4 * w, -.5 * w), c=RED); c.txt((9.55 * w, -.5 * w), "row fails", ha="left", c=RED, fs=10); c.arrow((4.5 * w, -5.3 * w), (4.5 * w, -4.4 * w), c=RED); c.txt((4.5 * w, -5.65 * w), "column fails", c=RED, fs=10); c.save(S, "vrclrc")
def wave(c, y, B, w=1, h=1, col=BLUE, x0=0):
    p = []
    for i, b in enumerate(B): p += [(x0 + i * w, y + b * h), (x0 + (i + 1) * w, y + b * h)]
    c.line(p, c=col, lw=2.3)
@fig
def async_():
    c = Ckt(U=.42); B = [1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1]; wave(c, 0, B); L_ = ["", "", "start", "b_0", "b_1", "b_2", "b_3", "b_4", "b_5", "b_6", "parity", "stop", "", ""]
    for i, t in enumerate(L_): c.line([(i, -.1), (i, 1.15)], c=GREY, lw=.8, ls=":") if 2 <= i <= 12 else None; t and c.txt((i + .5, -.45), t, fs=10, c=RED if t == "start" else GREEN if t == "stop" else ORANGE if t == "parity" else INK)
    c.txt((1, 1.4), "idle = 1", fs=10); c.txt((-.3, 1), "1", ha="right", fs=10); c.txt((-.3, 0), "0", ha="right", fs=10); c.arrow((2, -1.1), (12, -1.1), both=True, c="#555", lw=1.2); c.txt((7, -1.5), "one character frame", fs=10.5); c.arrow((12.6, .4), (13.9, .4), c="#555", lw=1.2); c.txt((14.1, .4), "time", ha="left", fs=10); c.save(S, "async")
FIG["async"] = FIG.pop("async_")
@fig
def lcu():
    c = Ckt(U=.4); bx(c, 0, 0, 2, 2, "Host\ncomputer"); bx(c, 3.6, 0, 1.7, 2, "FEP\n(LCU)", 2); ar(c, (1, 0), (2.75, 0), both=True); c.txt((1.87, .35), "parallel", fs=9)
    for y in (1.7, -1.7):
        bx(c, 7, y, 1.6, .9, "modem", 3); c.line([(4.45, y / 2.2), (5.2, y / 2.2), (5.2, y), (6.2, y)], lw=1.4); c.line([(7.8, y), (11, y)], c=ORANGE, lw=2.6); bx(c, 11.8, y, 1.6, .9, "modem", 3); ar(c, (12.6, y), (13.4, y), both=True); bx(c, 14.4, y, 2, 1.1, "cluster\ncontroller", 2, 9.5)
        for d in (.75, 0, -.75): c.line([(15.4, y), (16.3, y + d)], lw=1.2); c.box(16.3, y + d - .24, .8, .48, None)
    c.txt((9.4, 2.05), "line", fs=10); c.txt((5.3, 2.05), "serial", fs=9); c.txt((17.4, 1.7), "terminals", ha="left", fs=10); c.save(S, "lcu")
@fig
def keys():
    c = Ckt(U=.4)
    for y, t, k1, k2, c1, c2 in ((0, "Symmetric", "secret key", "same secret key", RED, RED), (-4.4, "Public-key", "receiver's public key", "receiver's private key", GREEN, RED)):
        c.txt((-2.2, y + 2.15), t, bold=True, ha="left"); c.txt((-.2, y), "plaintext", ha="right"); ar(c, (0, y), (1.2, y)); bx(c, 2.4, y, 2.4, 1.2, "encrypt"); c.arrow((3.6, y), (7.6, y), c=ORANGE, lw=2.4); c.txt((5.6, y + .4), "ciphertext", fs=10.5); bx(c, 8.8, y, 2.4, 1.2, "decrypt"); ar(c, (10, y), (11.2, y)); c.txt((11.4, y), "plaintext", ha="left")
        for x, k, col in ((2.4, k1, c1), (8.8, k2, c2)): c.arrow((x, y + 1.25), (x, y + .6), c=col); c.txt((x, y + 1.5), k, c=col, fs=10.5)
    c.save(S, "keys")
@fig
def osi():
    c = Ckt(U=.4); O = ["Physical", "Data link", "Network", "Transport", "Session", "Presentation", "Application"]; N_ = ["Physical control", "Data link control", "Path control", "Transmission control", "Data flow control", "Presentation services", "Transaction services"]
    for i, (a, b) in enumerate(zip(O, N_)): y = i * .95; k = 0 if i < 3 else 2 if i == 3 else 1; bx(c, 0, y, 3.4, .85, f"{i+1}  {a}", k); bx(c, 10.4, y, 4.6, .85, b, k)
    for y0, n, t, k in ((0, 2, "Network access", 0), (2, 1, "Internet", 0), (3, 1, "Transport", 2), (4, 3, "Application", 1)): f = [(LBLUE, BLUE), (LRED, RED), (LYEL, ORANGE)][k]; c.box(3.2, y0 * .95 - .425, 3.4, n * .95 - .1, t, fc=f[0], ec=f[1], fs=10.5)
    [c.txt((x, 6.55), t, bold=True) for x, t in ((0, "OSI"), (4.9, "TCP/IP"), (10.4, "SNA"))]; c.save(S, "osi")
@fig
def encap():
    c = Ckt(U=.4); D = ("user data", 4.2, 0, "")
    for i, (t, P_, x) in enumerate((("Application", [D], 5.1), ("Segment (4)", [("TCP", 1.5, 1, "20"), D], 3.6), ("Packet (3)", [("IP", 1.5, 2, "20"), ("TCP", 1.5, 1, ""), D], 2.1), ("Frame (2)", [("Ethernet", 2.1, 3, "14"), ("IP", 1.5, 2, ""), ("TCP", 1.5, 1, ""), D, ("FCS", 1.2, 3, "4")], 0))): y = -1.75 * i; c.txt((-.5, y + .5), t, ha="right", bold=True); cells(c, x, y, P_, 1)
    c.save(S, "encap")
@fig
def window():
    c = Ckt(U=.4)
    for x0, W, t in ((0, 1, "Stop and wait"), (9.5, 4, "Sliding window")):
        c.at(x0, 0); X = 5; c.txt((X / 2, 1.3), t, bold=True); c.line([(0, .3), (0, -7.4)], c="#555"); c.line([(X, .3), (X, -7.4)], c="#555"); c.txt((0, .6), "A"); c.txt((X, .6), "B")
        for r in range(2 if W == 1 else 1):
            for i in range(W): y = -4.2 * r - .85 * i; c.poly([(0, y), (X, y - 1.4), (X, y - 2.15), (0, y - .75)], fc=LBLUE, ec=BLUE, lw=1.2)
            for i in range(W if W > 1 else 1): y = -4.2 * r - .85 * i - 2.15; (y - 1.4 > -7.4) and c.arrow((X, y), (0, y - 1.4), c=RED, lw=1.4)
        if W == 1: c.arrow((-.4, -.85), (-.4, -4.1), both=True, c="#555", lw=1.1); c.txt((-.6, -2.5), "idle", ha="right", fs=10)
        else: [c.txt((-.35, -.85 * i - .37), str(i), ha="right", fs=10) for i in range(4)]
        c.txt((X / 2 + 1.2, -3.75 if W == 1 else -6), "ACK", c=RED, fs=10)
    c.at(0, 0); c.save(S, "window")
@fig
def sdlc():
    c = Ckt(U=.42); cells(c, 0, 0, [("Flag", 1.7, 3, "8 bits"), ("Address", 1.9, 2, "8"), ("Control", 1.9, 1, "8"), ("Information", 4.6, 0, "multiple of 8"), ("FCS", 1.6, 2, "16"), ("Flag", 1.7, 3, "8")]); c.txt((.85, 1.45), "01111110", fs=10); c.txt((12.55, 1.45), "01111110", fs=10); c.line([(3.6, 1.1), (1.8, 2.3)], c=GREY, lw=.9, ls="--"); c.line([(5.5, 1.1), (10, 2.3)], c=GREY, lw=.9, ls="--")
    cells(c, 1.8, 2.3, [("n_r", 3.1, 0, ""), ("P/F", 1, 1, ""), ("n_s", 3.1, 0, ""), ("0", 1, 2, "")], .9); [c.txt((1.8 + .51 + 1.025 * i, 3.5), f"b_{i}", fs=9.5, c="#666") for i in range(8)]; c.txt((10.3, 2.75), "information frame", ha="left", fs=10); c.save(S, "sdlc")
@fig
def csma():
    c = Ckt(U=.4)
    for i, (t, a, b, hit) in enumerate((("A starts to send", 3.4, None, 0), ("B hears nothing and starts too", 7.2, 8.8, 0), ("collision; the news goes back to A", 8.4, 7.6, 1))):
        y = -2.3 * i; c.line([(0, y), (10, y)], c=ORANGE, lw=3); pc(c, 0, y + 1, None, .8); pc(c, 10, y + 1, None, .8); c.line([(0, y + .45), (0, y)], lw=1.2); c.line([(10, y + .45), (10, y)], lw=1.2); c.arrow((.2, y - .3), (a, y - .3), c=BLUE, lw=2)
        if b: c.arrow((9.8, y - .3 - (.3 if hit else 0)), (b, y - .3 - (.3 if hit else 0)), c=RED, lw=2)
        if hit: c.txt((8, y + .1), "✶", fs=22, c=RED); c.arrow((7.6, y + .4), (1.2, y + .4), c="#666", lw=1.2)
        c.txt((11.2, y + .4), t, ha="left", fs=10.5); i == 0 and (c.txt((0, y + 1.05), "A"), c.txt((10, y + 1.05), "B"))
    c.save(S, "csma")
@fig
def eth():
    c = Ckt(U=.42); cells(c, 0, 0, [("Preamble", 2.1, 3, "7"), ("SFD", 1, 3, "1"), ("Destination", 2.3, 1, "6"), ("Source", 1.8, 1, "6"), ("Type or\nlength", 1.8, 2, "2"), ("Data and pad", 4.4, 0, "46 to 1500"), ("FCS", 1.2, 2, "4")]); c.arrow((3.1, 1.55), (14.6, 1.55), both=True, c="#555", lw=1.2); c.txt((8.85, 1.9), "64 to 1518 bytes", fs=10.5); c.txt((-.2, -.38), "bytes", ha="right", fs=9.5, c="#555"); c.save(S, "eth")
@fig
def isdn():
    c = Ckt(U=.4); W = 1.6
    for y, P_ in ((1.2, [(0, "TE1", 0)]), (-1.2, [(-3.4, "TE2", 3), (0, "TA", 3)])):
        for x, t, k in P_: bx(c, x, y, W, 1, t, k)
    c.line([(-2.6, -1.2), (-.8, -1.2)]); bx(c, 4.2, 0, W, 1.2, "NT2", 2); bx(c, 7.8, 0, W, 1.2, "NT1", 2); bx(c, 12.2, 0, 2.4, 1.4, "Exchange\n(LT, ET)")
    c.line([(.8, 1.2), (1.9, 1.2), (1.9, 0), (3.4, 0)]); c.line([(.8, -1.2), (1.9, -1.2), (1.9, 0)]); c.line([(5, 0), (7, 0)]); c.line([(8.6, 0), (11, 0)], c=ORANGE, lw=2.6)
    for x, y, t in ((-1.7, -1.2, "R"), (2.6, 0, "S"), (6, 0, "T"), (9.8, 0, "U")): c.circ((x, y), .13, fc=RED, ec=RED, z=6); c.txt((x, y + .5), t, c=RED, bold=True)
    c.txt((9.8, -.5), "2-wire loop", fs=9.5); c.line([(-4.4, -2.3), (8.7, -2.3)], c=GREY, lw=1); c.txt((2, -2.65), "customer's side", fs=10, c="#666"); c.save(S, "isdn")
@fig
def access():
    c = Ckt(U=.4); K = [(LBLUE, BLUE), (LRED, RED), (LYEL, ORANGE), ("#dcefdc", GREEN)]
    for i, t in enumerate(("FDMA", "TDMA", "CDMA")):
        c.at(6.2 * i, 0); c.arrow((0, 0), (4.8, 0), c="#444", lw=1.3); c.arrow((0, 0), (0, 4.4), c="#444", lw=1.3); c.txt((4.9, -.35), "time", fs=10); c.txt((-.2, 4.4), "frequency", fs=10, ha="left", va="bottom"); c.txt((2.3, -1.1), t, bold=True)
        for j, (f, e) in enumerate(K):
            if i == 0: c.box(.15, .15 + j, 4.2, .85, f"user {j+1}", fc=f, ec=e, r=0, fs=10)
            if i == 1: c.box(.15 + 1.05 * j, .15, .95, 3.85, str(j + 1), fc=f, ec=e, r=0, fs=11)
        if i == 2: c.box(.15, .15, 4.2, 3.85, None, fc="#eef1f5", ec=GREY, r=0); [c.txt((2.25, 3.4 - .85 * j), f"user {j+1}, code {j+1}", c=K[j][1], fs=10.5) for j in range(4)]
    c.at(0, 0); c.save(S, "access")
@fig
def tdma():
    c = Ckt(U=.42); X = cells(c, 0, 0, [("preamble", 2, 3, "")] + [(f"slot {i}", 1.45, 0 if i != 3 else 1, "") for i in range(1, 9)]); c.arrow((0, 1.5), (X, 1.5), both=True, c="#555", lw=1.2); c.txt((X / 2, 1.85), "one TDMA frame", fs=10.5); x = 2 + 2 * 1.45; c.line([(x, 0), (2.2, -1.4)], c=GREY, lw=.9, ls="--"); c.line([(x + 1.45, 0), (11.4, -1.4)], c=GREY, lw=.9, ls="--")
    cells(c, 2.2, -2.5, [("sync", 1.4, 3, ""), ("data", 2.4, 0, ""), ("training", 1.7, 2, ""), ("data", 2.4, 0, ""), ("guard", 1.3, 3, "")]); c.save(S, "tdma")

if __name__ == "__main__":
    for n in sys.argv[1:] or FIG: FIG[n]()
    print(len(sys.argv[1:] or FIG), "figures")
