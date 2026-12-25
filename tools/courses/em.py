"""ECEN 301 Electromagnetics. Run: python3 tools/courses/em_figs.py && python3 tools/courses/em.py && node tools/courses/make_reviewer.js em"""
import sys
from em_core import c
for m in ("em_p1", "em_p2", "em_p3", "em_p4"):
    try: __import__(m)
    except ModuleNotFoundError as e:
        if e.name != m: raise
if __name__ == "__main__":
    from em_draw import DRAW
    n = len(c.M); print(n, "modules"); c.draw(DRAW); c.build(2, 6, {4: 1, 5: 1, 10: 1, 12: 1})
