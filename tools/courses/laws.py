"""ECEN 308 ECE Laws. Run: python3 tools/courses/laws_figs.py && python3 tools/courses/laws.py && node tools/courses/make_reviewer.js laws"""
from laws_core import c
import laws_p1, laws_p2
if __name__ == "__main__": c.build(6, 4, n_concept=12, n_comp=8)
