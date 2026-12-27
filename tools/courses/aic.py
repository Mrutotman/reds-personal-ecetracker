"""ECEN 351 Analog IC Design. Run: python3 tools/courses/aic_figs.py && python3 tools/courses/aic_labs.py && python3 tools/courses/aic.py && node tools/courses/make_reviewer.js aic"""
from aic_core import c
import aic_p1, aic_p2
if __name__ == "__main__": c.build(5, 7, extra={2: 1, 4: 1, 5: 1, 6: 1}, n_concept=8, n_comp=12)
