"""ECEN 305 Feedback and Control Systems. Run: python3 tools/courses/fcs_figs.py && python3 tools/courses/fcs.py && node tools/courses/make_reviewer.js fcs"""
from fcs_core import c
for m in ("fcs_p1", "fcs_p2", "fcs_p3"):
    try: __import__(m)
    except ModuleNotFoundError as e:
        if e.name != m: raise
if __name__ == "__main__":
    from fcs_draw import DRAW
    c.draw(DRAW); c.build(2, 8)
