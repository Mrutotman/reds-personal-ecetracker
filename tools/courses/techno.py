"""ENSC 029 Technopreneurship 101. Run: python3 tools/courses/techno_figs.py && python3 tools/courses/techno.py && node tools/courses/make_reviewer.js techno"""
from techno_core import c
import techno_p1, techno_p2
if __name__ == "__main__":
    from techno_draw import DRAW
    c.draw(DRAW); c.build(5, 7, extra={3: 1, 5: 1, 7: 1, 8: 1}, n_concept=10, n_comp=8)
