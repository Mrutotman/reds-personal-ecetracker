from kit import *
from aic_core import eng, E_
c = Course("instr", "ECEN 353", "Advanced Instrumentation and Control System",
           "Open references: open course notes on instrumentation and process control; ISA-5.1 symbols; IEC 61131-3 overview; PLCopen documents",
           "A hands-on course with real tools: write PLC programs in Structured Text, tune a PID loop in Octave, simulate a sensor amplifier and read Modbus with Wireshark. Eight labs and one final project.", 353, "IN")
ENV.update(eng=eng)
def ma(p): return 4 + 16 * p
