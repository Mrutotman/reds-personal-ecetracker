"""ECEN 462 Electronic Ancillary System. Run: python3 tools/courses/ancil_figs.py && python3 tools/courses/ancil_labs.py && python3 tools/courses/ancil.py && node tools/courses/make_reviewer.js ancil"""
from ancil_core import c
import ancil_p1, ancil_p2
if __name__ == "__main__": c.build(5, 7, extra={2: 1, 3: 1, 5: 1, 6: 1}, n_concept=8, n_comp=12)
