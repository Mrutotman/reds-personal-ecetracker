from authoring import *
c = Course("laws", "ECEN 308", "ECE Laws, Contracts, Ethics, Standards and Safety",
           "RA 9292; Civil Code of the Philippines (RA 386), Book IV; RA 7925, 10173, 10175, 11058, 12234; IECEP Code of Ethics",
           "Obligations and contracts, the Code of Ethics, RA 9292 and the board exam, professional practice, telecom, privacy and cybercrime laws, and safety standards.", 308, "LW")
def peso(x): return "₱" + f"{x:,.0f}"
def P(q, v, wrongs, sol):
    """Computed item with the answer in pesos."""
    import sys
    f = sys._getframe(1); loc = dict(f.f_locals); ch = [peso(v)]
    for w in [*wrongs, v * 2, v / 2, v * 1.5, v * 3]:
        if peso(w) not in ch and w >= 0: ch.append(peso(w))
    LAST["v"] = loc; loc["ANS"] = f"<span class='ans'>{peso(v)}</span>"
    return ("mcq", fill(q, f.f_globals, loc), ch[:4], usol(fill(sol, f.f_globals, loc)))
def W(q, v, wrongs, unit, sol):
    """Computed item with a whole-number answer and a word for its unit."""
    import sys
    f = sys._getframe(1); loc = dict(f.f_locals); u = lambda x: f"{x:,} {unit if x != 1 else unit.rstrip('s')}"; ch = [u(v)]
    for w in [*wrongs, v + 1, v + 2, v * 2, v + 5]:
        if u(w) not in ch and w >= 0: ch.append(u(w))
    LAST["v"] = loc; loc["ANS"] = f"<span class='ans'>{u(v)}</span>"
    return ("mcq", fill(q, f.f_globals, loc), ch[:4], usol(fill(sol, f.f_globals, loc)))
ENV.update(peso=peso)
