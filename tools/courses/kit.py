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
