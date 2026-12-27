from kit import *
from aic_core import eng, E_
c = Course("dic", "ECEN 451", "Digital IC Design",
           "Open references: open course notes on CMOS VLSI design; Icarus Verilog, Yosys and OpenLane documentation",
           "A hands-on course: size gates in ngspice, write and test Verilog, synthesize it, and find faults. Eight labs and one final project.", 451, "DG")
ENV.update(eng=eng)
