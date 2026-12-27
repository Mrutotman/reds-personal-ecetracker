"""ECEN 461 Advanced Communication System and Design. Run: python3 tools/courses/acom_figs.py && python3 tools/courses/acom_labs.py && python3 tools/courses/acom.py && node tools/courses/make_reviewer.js acom"""
from acom_core import c
import acom_p1, acom_p2
if __name__ == "__main__": c.build(5, 7, extra={2: 1, 3: 1, 4: 1, 5: 1}, n_concept=8, n_comp=12)
