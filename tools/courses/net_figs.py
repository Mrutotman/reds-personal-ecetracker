"""Lesson figures for ECEN 361. Run: python3 tools/courses/net_figs.py → content/net/fig/*.svg"""
from figkit import *
from aic_figs import chain, L, B
FIG.clear(); S = "net"
def node(c, x, y, t, k=0, r=.62, fs=10.5): c.circ((x, y), r, fc=F[k][0], ec=F[k][1]); c.txt((x, y), t, bold=True, fs=fs)
@fig
def encap():
    c = Ckt(U=.42); R = [("Transport", [("TCP", 2, 2), ("data", 5, 4)]), ("Network", [("IP", 2, 0), ("TCP", 2, 2), ("data", 5, 4)]), ("Data link", [("Ethernet", 2.4, 3), ("IP", 2, 0), ("TCP", 2, 2), ("data", 5, 4), ("FCS", 1.4, 3)])]
    for i, (n_, P_) in enumerate(R):
        y = -i * 1.7; x = 11.4 - sum(w for t, w, k in P_ if t != "FCS")
        for t, w, k in P_: B(c, x, y, w, 1, k, t); x += w
        c.txt((-.5, y + .5), n_, ha="right", bold=True, fs=11)
    c.txt((5.6, 1.45), "segment, packet, frame", fs=10.5, c="#555"); c.save(S, "encap")
@fig
def hop():
    c = Ckt(U=.42)
    for x, t, k in ((0, "PC\n192.168.1.5", 0), (5.4, "Router", 2), (10.8, "Server\n10.0.0.9", 3)): bx(c, x, 0, 2.9, 1.3, t, k, 10.5)
    for a, m in ((1.45, "MAC: PC to router"), (6.85, "MAC: router to server")): ar(c, (a, 0), (a + 2.5, 0), BLUE, 2); c.txt((a + 1.25, 1.15), m, fs=10.5, c=RED)
    c.txt((5.4, -1.3), "IP: 192.168.1.5 to 10.0.0.9 on both links, TTL 64 then 63", fs=10.5, c=BLUE); c.save(S, "hop")
@fig
def subnet():
    c = Ckt(U=.42)
    for i, n_ in enumerate((0, 64, 128, 192)): B(c, i * 3.2, 0, 3.2, 1, 2 if i == 1 else 4, f"/26"); c.txt((i * 3.2, 1.35), str(n_), fs=11)
    c.txt((12.8, 1.35), "256", fs=11); x = 3.2 * 77 / 64; c.dot((x, .0)); ar(c, (x, -1.1), (x, -.1), RED); c.txt((x, -1.45), ".77", c=RED, bold=True); c.txt((3.1, 2.1), "network .64", fs=10.5, c=BLUE); c.txt((6.9, 2.1), "broadcast .127", fs=10.5, c=BLUE, ha="center"); c.save(S, "subnet")
@fig
def vlan():
    c = Ckt(U=.42); bx(c, 5, 0, 5, 1.2, "Switch", 4)
    for x, t, k in ((1, "PC1\nVLAN 10", 0), (4, "PC2\nVLAN 10", 0), (7, "PC3\nVLAN 20", 2), (10, "PC4\nVLAN 20", 2)): bx(c, x, -3, 2.2, 1.3, t, k, 10.5); L(c, (x, -2.35), (3.2 + (x - 1) * .4, -.6), c=F[k][1])
    bx(c, 5, 3, 3, 1.2, "Router", 3); L(c, (4.8, .6), (4.8, 2.4), c=BLUE, lw=2.2); L(c, (5.2, .6), (5.2, 2.4), c=ORANGE, lw=2.2); c.txt((5.6, 1.5), "trunk: tags 10 and 20", ha="left", fs=10.5); c.txt((.2, -1.5), "access ports", ha="right", fs=10.5); c.save(S, "vlan")
@fig
def stp():
    c = Ckt(U=.45); L(c, (0, 0), (-3, -3.4), lw=2.4, c=GREEN); L(c, (0, 0), (3, -3.4), lw=2.4, c=GREEN); L(c, (-3, -3.4), (3, -3.4), c=GREY, ls="--", lw=1.8)
    for x, y, t, k in ((0, 0, "SW1\nroot", 3), (-3, -3.4, "SW2", 0), (3, -3.4, "SW3", 0)): bx(c, x, y, 2, 1.2, t, k)
    c.txt((1.75, -3.4), "×", c=RED, fs=18, bold=True); c.txt((1.6, -4.3), "blocked port", c=RED, fs=10.5); c.txt((-2.1, -1.4), "cost 4", ha="right", fs=10.5); c.txt((2.1, -1.4), "cost 4", ha="left", fs=10.5); c.save(S, "stp")
@fig
def ospf():
    c = Ckt(U=.45); P_ = dict(R1=(0, 0), R2=(4, 1.8), R3=(4, -1.8), R4=(8, 0))
    for a, b, w, g in (("R1", "R2", 10, 0), ("R1", "R3", 1, 1), ("R2", "R3", 2, 1), ("R2", "R4", 1, 1), ("R3", "R4", 10, 0)):
        p, q = P_[a], P_[b]; L(c, p, q, c=GREEN if g else GREY, lw=2.6 if g else 1.6); m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); c.txt((m[0] + (.35 if a == "R2" and b == "R3" else 0), m[1] + (0 if a == "R2" and b == "R3" else .42 if (m[1] > 0) else -.42)), str(w), fs=11, bold=True)
    [node(c, x, y, n_) for n_, (x, y) in P_.items()]; c.txt((4, -3.1), "R1, R3, R2, R4: cost 1 + 2 + 1 = 4", fs=10.5, c=GREEN); c.save(S, "ospf")
@fig
def mpls():
    c = Ckt(U=.42); X = [0, 3.4, 6.8, 10.2, 13.6]
    for x, t, k in zip(X, ("Customer", "LER\npush", "LSR\nswap", "LSR\npop", "LER"), (4, 2, 0, 0, 2)): bx(c, x, 0, 2, 1.3, t, k, 10.5)
    for i in range(4): ar(c, (X[i] + 1, 0), (X[i + 1] - 1, 0), BLUE)
    for x, t, k in ((1.7, "IP", 4), (5.1, "17 | IP", 1), (8.5, "42 | IP", 1), (11.9, "IP", 4)): bx(c, x, 1.5, 1.6 if "|" in t else 1, .75, t, k, 10)
    c.txt((6.8, -1.3), "inside, only the label is read", fs=10.5, c="#555"); c.save(S, "mpls")
@fig
def chan():
    c = Ckt(U=.42); L(c, (-1.3, 0), (14.6, 0), c=GREY); u = np.linspace(-1, 1, 60)
    for n_ in range(1, 12): on = n_ in (1, 6, 11); x = n_ * 1.1; on and c.poly([(x + 2 * 1.1 * v, 2.4 * (1 - abs(v) ** 6)) for v in u], fc=F[0][0], ec=BLUE, z=2); c.txt((x, -.4), str(n_), fs=11, bold=on, c=BLUE if on else INK)
    c.txt((14.8, 0), "channel", ha="left", fs=10.5); [c.txt((n_ * 1.1, 1.1), "20 MHz", fs=10) for n_ in (1, 6, 11)]; c.save(S, "chan")
@fig
def cells():
    c = Ckt(U=.42); K = {1: 0, 6: 2, 11: 3}
    for r_ in range(3):
        for q in range(4): n_ = (1, 6, 11)[(q + 2 * r_) % 3 if 0 else (q - r_) % 3]; x, y = q * 2.2 * math.sqrt(3) / 2 * 1.16 + (r_ % 2) * 1.1 * 1.0, -r_ * 1.95; c.poly([(x + 1.27 * math.cos(math.radians(60 * i + 30)), y + 1.27 * math.sin(math.radians(60 * i + 30))) for i in range(6)], fc=F[K[n_]][0], ec=F[K[n_]][1]); c.txt((x, y), str(n_), bold=True, fs=12)
    c.save(S, "cells")
@fig
def zones():
    c = Ckt(U=.42); bx(c, 0, 0, 2.6, 1.3, "Internet", 1); bx(c, 5, 0, 2.4, 1.3, "Firewall", 2); bx(c, 10.4, 0, 3.4, 1.3, "Inside: PCs,\ndatabase", 3, 10.5); bx(c, 5, -3.2, 3.4, 1.3, "DMZ: web, mail", 0, 10.5)
    ar(c, (1.3, .25), (3.8, .25), GREEN, 1.8); c.txt((2.55, .65), "443 only", fs=10.5, c=GREEN); ar(c, (5, -.65), (5, -2.55), GREEN, 1.8); ar(c, (8.7, .25), (6.2, .25), GREEN, 1.8); c.txt((7.45, .65), "allowed", fs=10.5, c=GREEN); L(c, (6.7, -3), (9.6, -.65), c=RED, ls="--"); c.txt((8.2, -1.85), "×", c=RED, fs=17, bold=True); c.txt((8.9, -2.3), "blocked", ha="left", fs=10.5, c=RED); c.save(S, "zones")
@fig
def queue():
    c = Ckt(U=.42); ar(c, (-1.6, -1.2), (0, -1.2)); bx(c, 1.2, -1.2, 2.2, 1.3, "Classify", 2)
    for i, (t, k, n_) in enumerate((("voice", 1, 2), ("video", 0, 4), ("data", 3, 6))):
        y = 1 - i * 2.2; L(c, (2.3, -1.2), (3.2, y)); ar(c, (3.2, y), (3.8, y)); L(c, (3.8, y + .5), (8.4, y + .5)); L(c, (3.8, y - .5), (8.4, y - .5)); L(c, (8.4, y + .5), (8.4, y - .5)); [B(c, 7.7 - j * .72, y - .38, .6, .76, k) for j in range(min(n_, 6))]; c.txt((6.1, y + .85), t, fs=10.5); ar(c, (8.4, y), (9.6, -1.2 + (1 - i) * .3))
    bx(c, 11, -1.2, 2.6, 1.5, "Scheduler:\nvoice first", 2, 10.5); ar(c, (12.3, -1.2), (14, -1.2)); c.txt((14.1, -1.2), "link", ha="left", fs=10.5); c.save(S, "queue")
if __name__ == "__main__": main()
