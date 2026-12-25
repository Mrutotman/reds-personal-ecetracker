"""ECEN 302 Signals, Spectra & Signal Processing. Run: python3 tools/courses/sssp_figs.py && python3 tools/courses/sssp.py && node tools/courses/make_reviewer.js sssp"""
from sssp_core import c
for m in ("sssp_p1", "sssp_p2", "sssp_p3"):
    try: __import__(m)
    except ModuleNotFoundError as e:
        if e.name != m: raise
if __name__ == "__main__":
    from sssp_draw import DRAW
    c.draw(DRAW); c.build(2, 6, {2: 1, 7: 1, 8: 1, 10: 1})
