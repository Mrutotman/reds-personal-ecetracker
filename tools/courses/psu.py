"""ECEN 352 Advanced Power Supply System. Run: python3 tools/courses/psu_figs.py && python3 tools/courses/psu.py && node tools/courses/make_reviewer.js psu"""
from psu_core import c
import psu_p1, psu_p2
if __name__ == "__main__":
    from psu_draw import DRAW
    c.draw(DRAW); c.build(3, 9, extra={3: 1, 4: 1, 7: 1, 8: 1})
