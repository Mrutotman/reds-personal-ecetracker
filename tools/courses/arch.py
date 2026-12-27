"""ECEN 362 Computer Systems Architecture. Run: python3 tools/courses/arch_figs.py && python3 tools/courses/arch_labs.py && python3 tools/courses/arch.py && node tools/courses/make_reviewer.js arch"""
from arch_core import c
import arch_p1, arch_p2
if __name__ == "__main__": c.build(5, 7, extra={2: 1, 4: 1, 5: 1, 7: 1}, n_concept=8, n_comp=12)
