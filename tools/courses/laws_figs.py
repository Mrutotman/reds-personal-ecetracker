"""Lesson figures for ECEN 308. Run: python3 tools/courses/laws_figs.py → content/laws/fig/*.svg"""
import sys
from ckt import *
S = "laws"; FIG = {}
F = {0: (LBLUE, BLUE), 1: (LRED, RED), 2: (LYEL, ORANGE), 3: ("#dff0e0", GREEN), 4: (LGREY, GREY)}
def fig(f): FIG[f.__name__] = f; return f
def bx(c, x, y, w, h, t, k=0, fs=10.5): c.box(x - w / 2, y - h / 2, w, h, t, fc=F[k][0], ec=F[k][1], fs=fs)
def layers(c, L, w0, w1, h=.95):
    n = len(L)
    for i, (t, k) in enumerate(L):
        f = lambda j: (w0 + (w1 - w0) * j / n) / 2
        a, b, y = f(i), f(i + 1), -i * h; c.poly([(-a, y), (a, y), (b, y - h), (-b, y - h)], fc=F[k][0], ec=F[k][1]); c.txt((0, y - h / 2 - .02), t, fs=10.5)
@fig
def pyramid(): c = Ckt(U=.45); layers(c, [("Constitution", 1), ("Statutes (RA, CA, BP, PD)", 2), ("Rules of agencies: IRR, circulars", 0), ("Local ordinances", 3)], 2.6, 9.5, 1.1); c.arrow((-5.6, -4.4), (-5.6, 0), c="#555"); c.txt((-5.8, -2.2), "higher", ha="right", fs=10); c.save(S, "pyramid")
@fig
def contract():
    c = Ckt(U=.42)
    for x, t, b, k in ((0, "Consent", "missing: void\nspoiled: voidable", 0), (4.2, "Object", "illegal or\nimpossible: void", 2), (8.4, "Cause", "none, false or\nillegal: void", 3)): bx(c, x, 0, 3, 1.2, t, k, 12); c.txt((x, -1.3), b, fs=10, c="#555"); x < 8 and c.txt((x + 2.1, 0), "+", bold=True)
    c.arrow((10.1, 0), (11.1, 0), c=INK); bx(c, 12.9, 0, 3.4, 1.4, "Valid\ncontract", 1, 11.5); c.save(S, "contract")
@fig
def duties():
    c = Ckt(U=.42); layers(c, [("Public safety, health and welfare", 1), ("Client and employer", 2), ("Colleagues and the profession", 0), ("Own interest", 4)], 9.5, 4.5, 1.05); c.txt((5.4, -.5), "first", ha="left", fs=10.5, bold=True); c.txt((5.4, -3.7), "last", ha="left", fs=10.5, bold=True); c.arrow((5.7, -.9), (5.7, -3.35), c="#555"); c.save(S, "duties")
def chain(name, L, U=.44, w=3.3, g=.8, h=1.25, note={}, per=3):
    """Steps in rows of three, so that the text stays readable on a phone."""
    c = Ckt(U=U)
    for i, (t, k) in enumerate(L):
        r, q = divmod(i, per); x, y = q * (w + g), -r * 2.6; bx(c, x, y, w, h, t, k, 11); i in note and c.txt((x, y - h / 2 - .38), note[i], fs=10, c="#555")
        if i < len(L) - 1:
            if q < per - 1: c.arrow((x + w / 2, y), (x + w / 2 + g, y), c=INK, lw=1.5)
            else: m = y - 1.5; c.line([(x + w / 2, y), (x + w / 2 + .35, y), (x + w / 2 + .35, m), (-w / 2 - .5, m), (-w / 2 - .5, y - 2.6)], lw=1.5); c.arrow((-w / 2 - .5, y - 2.6), (-w / 2, y - 2.6), c=INK, lw=1.5)
    c.save(S, name)
@fig
def path(): chain("path", [("BS degree in\nelectronics eng.", 4), ("Board exam\n≥ 70% each", 2), ("Oath and\nregistration", 2), ("ECE", 0), ("7 years, 2 in\ncharge", 2), ("PECE", 3)], note={3: "design, teach, operate", 5: "consult, sign, seal"})
@fig
def project(): chain("project", [("Feasibility\nstudy", 4), ("Design and\nestimate", 0), ("Bidding and\ncontract", 2), ("Installation", 0), ("Testing and\ncommissioning", 0), ("Acceptance,\nwarranty", 3)])
@fig
def cyber():
    c = Ckt(U=.4)
    for x, t, L, k in ((0, "Against data\nand systems", "illegal access\nillegal interception\ndata interference\nsystem interference\nmisuse of devices\ncyber-squatting", 0), (5.4, "Computer-related", "forgery\nfraud\nidentity theft", 2), (10.8, "Content-related", "cybersex\nchild abuse materials\nonline libel", 1)):
        bx(c, x, 0, 4.4, 1.2, t, k, 11); [c.txt((x, -1.05 - .55 * i), s, fs=10.5) for i, s in enumerate(L.split("\n"))]
    c.save(S, "cyber")
@fig
def hoc():
    c = Ckt(U=.44); layers(c, [("Elimination: remove the hazard", 3), ("Substitution: use something safer", 3), ("Engineering: guards, interlocks", 0), ("Administrative: rules, training", 2), ("PPE", 1)], 11, 3.2, .95); c.txt((5.8, -.45), "best", ha="left", bold=True, fs=11); c.txt((5.8, -4.25), "weakest", ha="left", bold=True, fs=11); c.arrow((6.2, -.85), (6.2, -3.9), c="#555"); c.save(S, "hoc")
if __name__ == "__main__":
    for n in sys.argv[1:] or FIG: FIG[n]()
    print(len(sys.argv[1:] or FIG), "figures")
