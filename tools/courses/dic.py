"""ECEN 451 Digital IC Design. Run: python3 tools/courses/dic_figs.py && python3 tools/courses/dic_labs.py && python3 tools/courses/dic.py && node tools/courses/make_reviewer.js dic"""
from dic_core import c
import dic_p1, dic_p2
if __name__ == "__main__": c.build(5, 7, extra={1: 1, 3: 1, 6: 1, 7: 1}, n_concept=8, n_comp=12)
