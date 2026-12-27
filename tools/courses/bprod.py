"""ECEN 363 Broadcast Production Engineering. Run: python3 tools/courses/bprod_figs.py && python3 tools/courses/bprod.py && node tools/courses/make_reviewer.js bprod"""
from bprod_core import c
import bprod_p1, bprod_p2
if __name__ == "__main__":
    from bprod_draw import DRAW
    c.draw(DRAW); c.build(3, 9, extra={2: 1, 3: 1, 6: 1, 5: 1})
