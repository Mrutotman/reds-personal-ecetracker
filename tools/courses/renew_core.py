from kit import *
c = Course("renew", "ECEN 452", "Renewable Energy Systems",
           "Open references: open course notes on solar, wind and hydro power; RA 9513 (Renewable Energy Act of 2008); DOE and ERC overviews",
           "A hands-on course with real tools: design solar roofs in SAM, blades in XFOIL, water pipes in EPANET, cells and inverters in ngspice, and a hybrid plant for an island in Octave. Eight labs and one final project.", 452, "RN")
def crf(i, n): return i * (1 + i) ** n / ((1 + i) ** n - 1)
ENV.update(crf=crf)
