"""ECEN 304 Transmission Media and Antennas. Run: python3 tools/courses/comm4_figs.py && python3 tools/courses/comm4.py && node tools/courses/make_reviewer.js comm4"""
from comm4_core import c
import comm4_p1, comm4_p2, comm4_p3
if __name__ == "__main__":
    from comm4_draw import DRAW
    c.draw(DRAW); c.build(2, 8)
