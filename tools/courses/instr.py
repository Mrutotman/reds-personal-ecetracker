"""ECEN 353 Advanced Instrumentation and Control System. Run: python3 tools/courses/instr_figs.py && python3 tools/courses/instr_labs.py && python3 tools/courses/instr.py && node tools/courses/make_reviewer.js instr"""
from instr_core import c
import instr_p1, instr_p2, instr_p3
if __name__ == "__main__": c.build(5, 7, extra={2: 1, 5: 1, 6: 1, 8: 1}, n_concept=8, n_comp=12)
