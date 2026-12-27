"""ECEN 361 Advanced Networking. Run: python3 tools/courses/net_figs.py && python3 tools/courses/net_labs.py && python3 tools/courses/net.py && node tools/courses/make_reviewer.js net"""
from net_core import c
import net_p1, net_p2
if __name__ == "__main__": c.build(5, 7, extra={2: 1, 4: 1, 7: 1, 8: 1}, n_concept=8, n_comp=12)
