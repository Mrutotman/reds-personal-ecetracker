"""ECEN 463 Broadcast Transmission and Distribution. Run: python3 tools/courses/btx_figs.py && python3 tools/courses/btx.py && node tools/courses/make_reviewer.js btx"""
from btx_core import c
import btx_p1, btx_p2
if __name__ == "__main__":
    from btx_draw import DRAW
    c.draw(DRAW); c.build(3, 9, extra={1: 1, 2: 1, 3: 1, 4: 1})
