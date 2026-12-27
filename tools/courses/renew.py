"""ECEN 452 Renewable Energy Systems. Run: python3 tools/courses/renew_figs.py && python3 tools/courses/renew.py && node tools/courses/make_reviewer.js renew"""
from renew_core import c
import renew_p1, renew_p2
if __name__ == "__main__":
    from renew_draw import DRAW
    c.draw(DRAW); c.build(3, 9, extra={2: 1, 3: 1, 7: 1, 4: 1})
