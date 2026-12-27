from kit import *
c = Course("econ", "ENSC 023", "Engineering Economics",
           "Open references: open engineering-economy course notes; BIR and BSP practice (overview)",
           "Interest, equivalence, depreciation, break-even, choice among alternatives, and decisions under risk, with Philippine pesos in all problems.", 23, "EN")
def FP(i, n): return (1 + i) ** n
def PA(i, n): return (1 - (1 + i) ** -n) / i
def FA(i, n): return ((1 + i) ** n - 1) / i
def AP(i, n): return 1 / PA(i, n)
def AF(i, n): return 1 / FA(i, n)
def PG(i, n): return (PA(i, n) - n * (1 + i) ** -n) / i
def irr(cf):
    lo, hi = -.9, 5.
    f = lambda i: sum(x / (1 + i) ** t for t, x in enumerate(cf))
    for _ in range(200): m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    return lo
ENV.update(FP=FP, PA=PA, FA=FA, AP=AP, AF=AF, PG=PG)
