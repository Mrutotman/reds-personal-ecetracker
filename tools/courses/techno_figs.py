"""Lesson figures for ENSC 029. Run: python3 tools/courses/techno_figs.py → content/techno/fig/*.svg"""
from figkit import *
S = "techno"
def L(k_, *a, **k): k_.line(list(a), **k)
def snake(c, T, per=3, w=3.3, g=.9, h=1.2, dy=2.5, fs=10.5):
    """Steps in rows of `per`, turning at the end of each row. T = (text, colour, note)."""
    for i, (t, k, n_) in enumerate(T):
        r, q = divmod(i, per); q = q if r % 2 == 0 else per - 1 - q; x, y = q * (w + g), -r * dy; bx(c, x, y, w, h, t, k, fs); n_ and c.txt((x, y - h / 2 - .33), n_, fs=10, c="#555")
        if i < len(T) - 1:
            if (i + 1) % per == 0: ar(c, (x, y - h / 2 - (.6 if n_ else 0)), (x, y - dy + h / 2))
            elif r % 2 == 0: ar(c, (x + w / 2, y), (x + w / 2 + g, y))
            else: ar(c, (x - w / 2, y), (x - w / 2 - g, y))
@fig
def design():
    c = Ckt(U=.42); flowrow(c, [("Empathize", 0, ""), ("Define", 2, ""), ("Ideate", 3, ""), ("Prototype", 4, ""), ("Test", 1, "")], w=2.5, g=.7, h=1.1, fs=10.5)
    for x, y in ((9.6, -1.5), (0, -2.3)): L(c, (12.8 - (.3 if x else -.3), -.55), (12.8 - (.3 if x else -.3), y), (x, y), c=RED, lw=1.5); ar(c, (x, y), (x, -.6), RED, 1.5)
    c.txt((11, -1.2), "fix it", fs=10, c=RED); c.txt((5, -2), "learn more about the users", fs=10, c=RED); c.save(S, "design")
@fig
def adoption():
    c = Ckt(U=.42); g = lambda x: 4 * np.exp(-x ** 2 / 2); X = lambda s: 5.4 + 1.85 * s
    for a, b, k, t, p, (tx, ty) in ((-2.9, -2, 1, "Innovators", "2.5%", (-2.75, 1.25)), (-2, -1, 2, "Early\nadopters", "13.5%", (-1.75, 2.75)), (-1, 0, 0, "Early\nmajority", "34%", (-.47, 1.7)), (0, 1, 3, "Late\nmajority", "34%", (.47, 1.7)), (1, 2.9, 4, "Laggards", "16%", (2, 1.7))):
        s = np.linspace(a, b, 40); c.poly([(X(a), 0), *[(X(v), g(v)) for v in s], (X(b), 0)], fc=F[k][0], ec=F[k][1], lw=1.4); c.txt((X(tx), ty), t, fs=10.5); c.txt((X((a + b) / 2), -.4), p, fs=10.5, c=F[k][1])
    c.arrow((X(-1) - .9, 4.1), (X(-1), 2.6), c=RED, lw=1.8); c.txt((X(-1) - 1, 4.4), "chasm", c=RED, bold=True, fs=11); L(c, (0, 0), (10.8, 0), lw=1.5); c.save(S, "adoption")
@fig
def canvas():
    c = Ckt(U=.42); c.box(0, 0, 4.6, 4.6, "", fc=F[0][0], ec=BLUE, r=0); L(c, (0, 0), (2.3, 2.3), (0, 4.6), c=BLUE, lw=1.3, z=6); L(c, (2.3, 2.3), (4.6, 2.3), c=BLUE, lw=1.3, z=6); c.txt((.85, 2.3), "products", fs=10); c.txt((3, 3.5), "gain creators", fs=10); c.txt((3, 1.1), "pain relievers", fs=10); c.txt((2.3, 5), "Your product", bold=True)
    c.circ((9.2, 2.3), 2.45, fc=F[3][0], ec=GREEN); L(c, (9.2, 2.3), (9.2 + 1.55, 4.2), c=GREEN, lw=1.3, z=6); L(c, (9.2, 2.3), (9.2 + 1.55, .4), c=GREEN, lw=1.3, z=6); L(c, (6.75, 2.3), (9.2, 2.3), c=GREEN, lw=1.3, z=6); c.txt((10.6, 2.3), "jobs", fs=10); c.txt((8.7, 3.5), "gains", fs=10); c.txt((8.7, 1.1), "pains", fs=10); c.txt((9.2, 5.1), "The customer", bold=True); ar(c, (4.7, 2.3), (6.65, 2.3), RED, 2.2, both=True); c.txt((5.7, 2.65), "fit", c=RED, bold=True, fs=11); c.save(S, "canvas")
def pyr(c, T, w0, w1, h, notes=(), nx=5):
    n = len(T); f = lambda j: (w0 + (w1 - w0) * j / n) / 2
    for i, (t, k) in enumerate(T): a, b, y = f(i), f(i + 1), -i * h; c.poly([(-a, y), (a, y), (b, y - h), (-b, y - h)], fc=F[k][0], ec=F[k][1]); c.txt((0, y - h / 2 - .02), t, fs=11); i < len(notes) and c.txt((nx, y - h / 2), notes[i], ha="left", fs=10.5, c="#555")
@fig
def csr(): c = Ckt(U=.45); pyr(c, [("Philanthropic", 3), ("Ethical", 0), ("Legal", 2), ("Economic", 4)], 2.8, 8.4, 1.15, ["give back", "be fair", "obey the law", "be profitable"], 4.6); c.save(S, "csr")
@fig
def entry():
    c = Ckt(U=.42); c.axes(0, 11.6, 0, 6, yl="control, cost and risk")
    for i, (t, k) in enumerate((("Exporting", 3), ("Licensing", 0), ("Franchising", 0), ("Joint venture", 2), ("Direct\ninvestment", 1))): bx(c, 1.6 + 2.1 * i, .8 + 1.05 * i, 2.5, 1, t, k, 10.5)
    c.save(S, "entry")
@fig
def tam():
    c = Ckt(U=.45)
    for r_, k, t, y in ((3.2, 0, "TAM: all with the need", 5.3), (2.2, 3, "SAM: you can serve", 3.45), (1.15, 2, "SOM:\nyou can win", 1.15)): c.circ((0, r_), r_, fc=F[k][0], ec=F[k][1]); c.txt((0, y), t, fs=10.5, bold=k == 2)
    c.save(S, "tam")
@fig
def forces():
    c = Ckt(U=.42); bx(c, 0, 0, 3.2, 1.4, "Rivalry in\nthe industry", 1, 11)
    for x, y, t, k, a, b in ((0, 2.9, "New entrants", 0, (0, 2.3), (0, .75)), (0, -2.9, "Substitutes", 4, (0, -2.3), (0, -.75)), (-5.2, 0, "Suppliers", 2, (-3.7, 0), (-1.65, 0)), (5.2, 0, "Buyers", 3, (3.7, 0), (1.65, 0))): bx(c, x, y, 3, 1.15, t, k, 11); ar(c, a, b, INK, 1.8)
    c.save(S, "forces")
@fig
def vrio():
    c = Ckt(U=.42)
    for i, (t, n_, k) in enumerate((("Valuable?", "disadvantage", 1), ("Rare?", "equality", 4), ("Hard to\nimitate?", "short\nadvantage", 2), ("Organized?", "unused\nadvantage", 0))): x = i * 3.4; bx(c, x, 0, 2.5, 1.2, t, 5, 10.5); bx(c, x, -2.5, 2.7, 1.1, n_, k, 10); ar(c, (x, -.6), (x, -1.95), RED); c.txt((x + .2, -1.25), "no", ha="left", fs=10, c=RED); ar(c, (x + 1.25, 0), (x + 2.15, 0), GREEN); c.txt((x + 1.7, .35), "yes", fs=10, c=GREEN)
    bx(c, 13.7, 0, 2.9, 1.2, "Sustained\nadvantage", 3, 10.5); c.save(S, "vrio")
@fig
def bmc():
    c = Ckt(U=.45); B = [(0, 2, 2.6, 5, "Key\npartners", 0), (2.6, 4.5, 2.6, 2.5, "Key\nactivities", 0), (2.6, 2, 2.6, 2.5, "Key\nresources", 0), (5.2, 2, 2.6, 5, "Value\nproposition", 2), (7.8, 4.5, 2.6, 2.5, "Customer\nrelationships", 3), (7.8, 2, 2.6, 2.5, "Channels", 3), (10.4, 2, 2.6, 5, "Customer\nsegments", 3), (0, 0, 6.5, 2, "Cost structure", 1), (6.5, 0, 6.5, 2, "Revenue streams", 1)]
    for x, y, w, h, t, k in B: c.box(x, y, w, h, t, fc=F[k][0], ec=F[k][1], r=0, fs=10.5)
    c.save(S, "bmc")
@fig
def lean():
    c = Ckt(U=.45); P = [(0, 2.3), (3.2, -1.6), (-3.2, -1.6)]
    for (x, y), t, k in zip(P, ("Build", "Measure", "Learn"), (0, 2, 3)): bx(c, x, y, 2.5, 1.1, t, k, 11.5)
    ar(c, (1, 1.65), (2.9, -.95), INK, 1.8); ar(c, (1.85, -1.6), (-1.85, -1.6), INK, 1.8); ar(c, (-2.9, -.95), (-1, 1.65), INK, 1.8); c.txt((2.4, .6), "product", ha="left", fs=10.5, c="#555"); c.txt((0, -2), "data", fs=10.5, c="#555"); c.txt((-2.4, .6), "ideas", ha="right", fs=10.5, c="#555"); c.save(S, "lean")
@fig
def ipmap():
    c = Ckt(U=.42); c.box(0, 0, 3.2, 6, "", fc="white", ec=INK, r=.35); c.box(.3, .9, 2.6, 4.4, "", fc=F[0][0], ec=BLUE, r=.1); c.circ((1.6, .45), .25); c.txt((1.6, 3.2), "LOGO", fs=11, bold=True)
    for y, a, t, n_, right in ((5.2, (3.2, 5.6), "Industrial design", "shape of the case", 1), (3.2, (2.4, 3.2), "Trademark", "name and logo", 1), (1.2, (2.6, 1.6), "Copyright", "app code, music", 1), (4.2, (.5, 4.2), "Patent", "antenna, battery", 0), (1.7, (.5, 1.9), "Trade secret", "process settings", 0)):
        x = 5 if right else -1.8; ar(c, (x - .1 if right else x + .1, y), a, "#555", 1.3); c.txt((x, y + .2), t, ha="left" if right else "right", bold=True, fs=11); c.txt((x, y - .3), n_, ha="left" if right else "right", fs=10, c="#555")
    c.save(S, "ipmap")
@fig
def patent(): c = Ckt(U=.42); snake(c, [("Prior art\nsearch", 0, "is it new?"), ("Write claims", 0, ""), ("File", 1, "day 1 of 20 years"), ("Publication", 2, "after 18 months"), ("Examination", 2, ""), ("Grant", 3, "fees each year")], dy=2.9); c.save(S, "patent")
@fig
def register(): c = Ckt(U=.42); snake(c, [("Name and form", 0, "DTI or SEC"), ("Barangay\nclearance", 0, ""), ("Mayor's permit", 2, "city hall"), ("BIR", 2, "tax number, receipts"), ("SSS, PhilHealth,\nPag-IBIG", 3, "if you have workers"), ("Special permits", 1, "NTC, FDA…")], dy=2.9); c.save(S, "register")
@fig
def runway():
    c = Ckt(U=.42); c.axes(-.2, 9.6, -.2, 5.2, yl="cash"); c.txt((9.7, 0), "months", ha="left", fs=10.5); L(c, (0, 4.4), (7.2, 0), c=RED, lw=2.4); c.dot((4, 4.4 * (1 - 4 / 7.2))); c.txt((4.3, 2.3), "look for money now", ha="left", fs=10.5); L(c, (4, 0), (4, 1.95), c=GREY, ls=":", lw=1.3); ar(c, (4.1, .55), (6.2, .55), "#555", 1.3, True) if 0 else None; c.txt((7.2, -.4), "cash is gone", fs=10.5, c=RED); c.txt((1.8, 4.2), "slope = burn rate", ha="left", fs=10.5, c=RED); c.save(S, "runway")
@fig
def income():
    c = Ckt(U=.42); V = [("Sales", 0, 5, 0), ("Cost of\ngoods", 2, 5, 1), ("Gross\nprofit", 0, 2, 3), ("Operating\ncost", .8, 2, 1), ("Tax", .64, .8, 1), ("Net\nincome", 0, .64, 3)]
    for i, (t, a, b, k) in enumerate(V): x = i * 1.9; c.box(x, a, 1.4, b - a, "", fc=F[k][0], ec=F[k][1], r=0); c.txt((x + .7, -.75), t, fs=10); c.txt((x + .7, b + .3), f"{'−' if k == 1 else ''}{b - a:.2g} M", fs=10, c=F[k][1])
    L(c, (-.3, 0), (11.3, 0), lw=1.4); c.save(S, "income")
@fig
def rounds():
    c = Ckt(U=.42); c.axes(0, 12.4, 0, 5.6, yl="money raised")
    for i, (t, n_, k) in enumerate((("Idea", "own money,\nfamily", 4), ("Seed", "angels,\ngrants", 3), ("Series A", "venture\ncapital", 0), ("Series B, C", "venture\ncapital", 2), ("IPO", "public", 1))): h = .7 + i * 1.05; x = .5 + i * 2.35; c.box(x, 0, 1.9, h, "", fc=F[k][0], ec=F[k][1], r=0); c.txt((x + .95, h + .3), t, fs=10.5, bold=True); c.txt((x + .95, -.7), n_, fs=10, c="#555")
    c.save(S, "rounds")
if __name__ == "__main__": main()
