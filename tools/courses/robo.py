"""ECEN 453 Robotics Technology. Run: python3 tools/courses/robo_figs.py && python3 tools/courses/robo_labs.py && python3 tools/courses/robo.py && node tools/courses/make_reviewer.js robo"""
from robo_core import c
import robo_p1, robo_p2
if __name__ == "__main__": c.build(5, 7, extra={2: 1, 3: 1, 4: 1, 6: 1}, n_concept=8, n_comp=12)
