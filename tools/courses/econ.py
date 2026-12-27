"""ENSC 023 Engineering Economics. Run: python3 tools/courses/econ_figs.py && python3 tools/courses/econ.py && node tools/courses/make_reviewer.js econ"""
from econ_core import c
import econ_p1, econ_p2
if __name__ == "__main__":
    from econ_draw import DRAW
    c.draw(DRAW); c.build(3, 13, extra={2: 1, 3: 1, 4: 1, 5: 1})
