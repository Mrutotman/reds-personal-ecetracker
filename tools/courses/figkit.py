"""Shared helpers for the lesson figures of the newer courses (on top of ckt.py)."""
import sys, math
from ckt import *
F = {0: (LBLUE, BLUE), 1: (LRED, RED), 2: (LYEL, ORANGE), 3: ("#dff0e0", GREEN), 4: (LGREY, GREY), 5: ("white", INK)}
FIG = {}
def fig(f): FIG[f.__name__] = f; return f
def bx(c, x, y, w, h, t, k=0, fs=11, r=.1): c.box(x - w / 2, y - h / 2, w, h, t, fc=F[k][0], ec=F[k][1], fs=fs, r=r)
def ar(c, a, b, col=INK, lw=1.5, both=False): c.arrow(a, b, c=col, lw=lw, both=both)
def dig(c, y, P, w=1, h=.8, col=BLUE, x0=0):
    x, L = x0, []
    for v, l in P: L += [(x, y + v * h), (x + l * w, y + v * h)]; x += l * w
    c.line(L, c=col, lw=2.1)
def flowrow(c, L, w=3, g=.9, h=1.2, y=0, fs=10.5, x0=0):
    """Row of boxes with arrows: L = (text, colour, note below)."""
    for i, (t, k, n) in enumerate(L): x = x0 + i * (w + g); bx(c, x, y, w, h, t, k, fs); n and c.txt((x, y - h / 2 - .4), n, fs=10, c="#555"); i < len(L) - 1 and ar(c, (x + w / 2, y), (x + w / 2 + g, y))
def opamp(c, x, y, s=1.0, t=None):
    """Op-amp, output at (x + 1.3s, y); inputs at (x, y ± .5s), minus on top."""
    c.poly([(x, y + s), (x, y - s), (x + 1.3 * s * 1.0, y)], fc="white"); c.txt((x + .25, y + .5 * s), "−", fs=10); c.txt((x + .25, y - .5 * s), "+", fs=10); t and c.txt((x + .55 * s, y), t, fs=9)
def scr(c, x, y, s=.5, triac=False, up=False):
    """SCR (anode on top) or TRIAC centred at (x, y); leads end at y ± 1; gate lead ends at (x + 1.1, y − .75)."""
    if triac:
        c.poly([(x - .75, y + .3), (x - .05, y + .3), (x - .4, y - .3)]); c.poly([(x + .05, y - .3), (x + .75, y - .3), (x + .4, y + .3)])
        for k in (.3, -.3): c.line([(x - .8, y + k), (x + .8, y + k)], lw=2)
    else: c.poly([(x - .42, y + .3), (x + .42, y + .3), (x, y - .3)]); c.line([(x - .45, y - .3), (x + .45, y - .3)], lw=2)
    c.line([(x, y + 1), (x, y + .3)]); c.line([(x, y - .3), (x, y - 1)]); c.line([(x + (.5 if triac else .05), y - .3), (x + .75, y - .8), (x + 1.2, y - .8)])
def mos(c, x, y, p=False, flip=False, t=None, k=INK):
    """IC-style MOSFET. Channel leads end at (x, y ± .9); the gate lead ends at (x ∓ 1.1, y). Drain is up for NMOS, source is up for PMOS."""
    d = -1 if flip else 1; g = x - .42 * d; c.line([(x, y + .9), (x, y + .38), (x - .28 * d, y + .38)], c=k); c.line([(x, y - .9), (x, y - .38), (x - .28 * d, y - .38)], c=k); c.line([(x - .28 * d, y - .5), (x - .28 * d, y + .5)], c=k, lw=2.8); c.line([(g, y - .38), (g, y + .38)], c=k, lw=2)
    if p: c.circ((g - .1 * d, y), .1, fc="white", ec=k, lw=1.3); c.line([(g - .2 * d, y), (x - 1.1 * d, y)], c=k); c.arrow((x, y + .38), (x - .3 * d, y + .38), c=k, lw=1.2, head=9)
    else: c.line([(g, y), (x - 1.1 * d, y)], c=k); c.arrow((x - .28 * d, y - .38), (x + .03 * d, y - .38), c=k, lw=1.2, head=9)
    t and c.txt((x + .22 * d, y), t, ha="left" if d > 0 else "right", fs=10.5)
def main(n=None):
    for n in sys.argv[1:] or FIG: FIG[n]()
    print(len(sys.argv[1:] or FIG), "figures")
