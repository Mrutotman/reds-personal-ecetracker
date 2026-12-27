"""ECEN 309 Digital Electronics 2, following the PUP syllabus. Run: python3 tools/courses/de2_figs.py && python3 tools/courses/de2.py && node tools/courses/make_reviewer.js de2"""
from de2_core import c
import de2_p1, de2_p2, de2_p3
if __name__ == "__main__":
    from de2_draw import DRAW
    c.draw(DRAW); c.build(3, 7)
