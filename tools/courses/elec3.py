"""ECEN 310 Electronics 3. Run: python3 tools/courses/elec3_figs.py && python3 tools/courses/elec3.py && node tools/courses/make_reviewer.js elec3"""
from elec3_core import c
import elec3_p1, elec3_p2, elec3_p3
if __name__ == "__main__":
    from elec3_draw import DRAW
    c.draw(DRAW); c.build(3, 9, extra={1: 1, 2: 1, 3: 1, 5: 1})
