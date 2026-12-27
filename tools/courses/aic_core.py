from kit import *
c = Course("aic", "ECEN 351", "Analog IC Design",
           "Open references: open course notes on analog CMOS design; ngspice manual; open SKY130 documentation",
           "A hands-on course: size real circuits, simulate them in ngspice, read the results, and lay them out. Eight labs and one final project.", 351, "AN")
KN, KP, VT, LN, LP = 300e-6, 70e-6, .45, .1, .12
def eng(x, u, n=3):
    for f, p in ((1e9, "G"), (1e6, "M"), (1e3, "k"), (1, ""), (1e-3, "m"), (1e-6, "µ"), (1e-9, "n"), (1e-12, "p"), (1e-15, "f")):
        if abs(x) >= f * .9995: return f"{float(f'{x / f:.{n}g}'):g} {p}{u}"
    return f"{x:g} {u}"
def E_(q, v, W, unit, sol, n=3):
    """Computed item with an answer in engineering units, such as 45.5 kΩ."""
    f = sys._getframe(1); loc = dict(f.f_locals); LAST["v"] = loc; ok = [v]
    for w in [*W, v * 2, v / 2, v * 10, v / 10, v * 1.5]:
        if len(ok) < 4 and w > 0 and all(abs(w - x) > .04 * max(w, x) for x in ok) and eng(w, unit, n) not in [eng(x, unit, n) for x in ok]: ok.append(w)
    loc["ANS"] = f"<span class='ans'>{eng(v, unit, n)}</span>"; return ("mcq", fill(q, f.f_globals, loc), [eng(x, unit, n) for x in ok], usol(fill(sol, f.f_globals, loc)))
ENV.update(eng=eng)
