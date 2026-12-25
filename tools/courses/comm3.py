"""ECEN 303 Data Communications. Run: python3 tools/courses/comm3_figs.py && python3 tools/courses/comm3.py && node tools/courses/make_reviewer.js comm3"""
from comm3_core import c
import comm3_p1, comm3_p2, comm3_p3
if __name__ == "__main__":
    from comm3_draw import DRAW
    c.draw(DRAW); c.build(2, 8)
