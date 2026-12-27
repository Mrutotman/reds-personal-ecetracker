"""ENSC 025 Environmental Science and Engineering. Run: python3 tools/courses/envi_figs.py && python3 tools/courses/envi.py && node tools/courses/make_reviewer.js envi"""
from envi_core import c
import envi_p1, envi_p2
if __name__ == "__main__":
    from envi_draw import DRAW
    c.draw(DRAW); c.build(6, 14, n_concept=10, n_comp=10)
