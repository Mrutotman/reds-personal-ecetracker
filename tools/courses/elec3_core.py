from authoring import *
import sys
c = Course("elec3", "ECEN 310", "Electronics 3: Electronic Systems and Design",
           "Open references: Lessons in Electric Circuits (thyristors); device data sheets; NFPA 72 practice for fire alarm; open course notes on instrumentation and PLCs",
           "Thyristors, trigger circuits, optoelectronics, sensors, data acquisition, PLCs, building management and SCADA, and safety, security, audio-video and lighting systems.", 310, "ES")
rad = math.radians; pi = math.pi
def sinp(a): return math.sin(rad(a))
def cosp(a): return math.cos(rad(a))
def phf(a): return math.sqrt(1 - a / 180 + math.sin(rad(2 * a)) / (2 * pi))
def I(q, v, wrongs, unit, sol):
    """Computed item with a whole-number answer."""
    f = sys._getframe(1); loc = dict(f.f_locals); LAST["v"] = loc; u = lambda x: f"{int(x):,}" + (f" {unit}" if unit else ""); ch = [u(v)]
    for w in [*wrongs, v + 1, v * 2, v + 2, v + 8, v // 2]:
        if w >= 0 and w == int(w) and u(w) not in ch: ch.append(u(w))
    loc["ANS"] = f"<span class='ans'>{u(v)}</span>"; return ("mcq", fill(q, f.f_globals, loc), ch[:4], usol(fill(sol, f.f_globals, loc)))
ENV.update(rad=rad, phf=phf, cosp=cosp, sinp=sinp, par=lambda a: f"({a})" if a < 0 else str(a))
