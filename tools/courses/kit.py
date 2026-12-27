"""authoring.py plus the small helpers that the newer courses share."""
from authoring import *
import sys
rad = math.radians; pi = math.pi
def sinp(a): return math.sin(rad(a))
def cosp(a): return math.cos(rad(a))
def par(a): return f"({a})" if a < 0 else str(a)
def cm(x): return f"{int(x):,}"
def I(q, v, wrongs, unit, sol):
    """Computed item with a whole-number answer."""
    f = sys._getframe(1); loc = dict(f.f_locals); LAST["v"] = loc; u = lambda x: f"{int(x):,}" + (f" {unit}" if unit else ""); ch = [u(v)]
    for w in [*wrongs, v + 1, v * 2, v + 2, v + 8, v // 2]:
        if w >= 0 and w == int(w) and u(w) not in ch: ch.append(u(w))
    loc["ANS"] = f"<span class='ans'>{u(v)}</span>"; return ("mcq", fill(q, f.f_globals, loc), ch[:4], usol(fill(sol, f.f_globals, loc)))
ENV.update(rad=rad, par=par, cm=cm, cosp=cosp, sinp=sinp)
def mny(x): return f"{'−' if x < -.004 else ''}₱{abs(x):,.2f}" if abs(x) < 1e6 else f"{'−' if x < 0 else ''}₱{abs(x):,.0f}"
def gr(x):
    """Number with thin spaces for use inside math: 1\\,250\\,000."""
    s = f"{x:,.2f}".rstrip("0").rstrip("."); return s.replace(",", "\\,")
def Pm(q, v, wrongs, sol, gap=.012):
    """Computed item with an answer in pesos. gap = smallest relative distance between two choices."""
    f = sys._getframe(1); loc = dict(f.f_locals); LAST["v"] = loc; ok = [v]
    for w in [*wrongs, v * 1.1, v * .85, v * 1.25, v * .7]:
        if len(ok) < 4 and w == w and all(abs(w - x) > gap * max(abs(w), abs(x), 1) for x in ok): ok.append(w)
    assert len(ok) == 4; loc["ANS"] = f"<span class='ans'>{mny(v)}</span>"; return ("mcq", fill(q, f.f_globals, loc), [mny(x) for x in ok], usol(fill(sol, f.f_globals, loc)))
ENV.update(mny=mny, gr=gr)
