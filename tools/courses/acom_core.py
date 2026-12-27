from kit import *
from aic_core import eng, E_
c = Course("acom", "ECEN 461", "Advanced Communication System and Design",
           "Open references: ITU-R recommendations P.525, P.530, P.676 and P.838; ITU-T G.652; open course notes on digital and wireless communication",
           "A hands-on course with real tools: build receivers in GNU Radio, plan a link over a ridge with SPLAT!, and analyze recordings and measurements in Octave and a spreadsheet. Eight labs and one final project.", 461, "AV")
ENV.update(eng=eng)
def db(x): return 10 * math.log10(x)
def fs(d, f): return 92.45 + 20 * math.log10(d) + 20 * math.log10(f)          # km, GHz
def Q(x): return .5 * math.erfc(x / math.sqrt(2))
def erlb(n, a):
    b = 1.0
    for k in range(1, n + 1): b = a * b / (k + a * b)
    return b
def pool(right, W, f=str):
    o = [f(right)]
    for w in W:
        if f(w) not in o: o.append(f(w))
    assert len(o) >= 4; return o[:4]
ENV.update(db=db, Q=Q, erlb=erlb, fs=fs)
