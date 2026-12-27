"""ENSC 024 Engineering Management. Run: python3 tools/courses/mgmt_figs.py && python3 tools/courses/mgmt.py && node tools/courses/make_reviewer.js mgmt"""
from mgmt_core import c
import mgmt_p1, mgmt_p2
if __name__ == "__main__":
    from mgmt_draw import DRAW
    c.draw(DRAW); c.build(5, 7, extra={3: 1, 6: 1, 7: 1, 8: 1}, n_concept=10, n_comp=8)
