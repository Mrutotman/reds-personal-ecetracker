"""Pictures inside the steps of the instrumentation labs."""
from stepfig import *
import ckt
S = "instr"; ED = "Text editor: "
def co(n, k, cap, f, a, b, hl, notes={}, part="", com="(*", **o): step(n, k, cap, part)(code(S, f"instr/{f}", a, b, hl=hl, notes=notes, com=com, title=ED + f, **o))
def ws(n, k, cap, src, rects=(), crop=None, part=""): step(n, k, cap, part)(cover(S, "", src, list(rects), crop))
def flow(n, k, f, cap=None):
    @step(n, k, cap or "The way into the OpenPLC Runtime (drawing). Open http://localhost:8080 in the browser, and follow the four boxes.", "u")
    def g(name):
        c = ckt.Ckt(U=.5); B = [("Programs", f"choose {f}"), ("Upload", "give it a name"), ("Compile", "wait for\n“success”"), ("Start PLC", "then open\nMonitoring")]
        for i, (a, b) in enumerate(B):
            c.box(i * 4.1, 0, 3.2, 1.1, a, fc="#dbeafe", ec="#2563eb", bold=True); c.txt((i * 4.1 + 1.6, -.75), b, fs=10)
            if i: c.arrow((i * 4.1 - .9, .55), (i * 4.1, .55))
        c.save(S, name)
def fails(n, k, r, cap): step(n, k, cap, "m")(lambda name: sheet(S, name, [["Point name", "Type", "Location", "Value"], ["DONE", "INT", "%QW0", "…"], ["FAIL", "INT", "%QW1", str(r)], ["CODE", "INT", "%QW2", "0"]], widths=[160, 100, 140, 100], hl=("D3",)))
NAME = {3: "scale", 4: "heater", 5: "pi", 6: "conveyor", 7: "alarm", 9: "batch"}
def live(n, kb, kt, kc, b3="b3"):
    step(n, kb, f"The program writes {NAME[n]}_live.st into the folder of your file.")(term(S, [f"$ cd live", f"$ python3 plant.py {n} build", f"{NAME[n]}_live.st is ready. In the OpenPLC Runtime: Programs, upload this file, then Start PLC."], cols=64))
    here(n, b3, kt); step(n, kt, "The plant stays connected until you press Ctrl+C.", "t")(term(S, [f"$ python3 plant.py {n}", dict(zip((3, 4, 5, 6, 7, 9), ("Lab 3: Orifice flow meter", "Lab 4: Hot water tank", "Lab 5: Heat exchanger with a long pipe", "Lab 6: Conveyor", "Lab 7: Level alarm", "Lab 9: Batch tank")))[n], "Open this page in your browser:  http://localhost:8390/", "End with Ctrl+C."], cols=64))
    step(n, kc, "The panel at the right side: values, trend, the switches of the plant, and the button at the bottom. At the top right, “PLC connected” must be green.")(cover(S, "", f"il{n}", [], (1110, 0, 1440, 860)))
# 1
step(1, 2, "The printed table: one line for each point. The value at 4 bar is covered.")(octv(S, "instr/calib.m", [r"4\.0 bar .*error (\S+)"]))
step(1, 2, "The plot of calib.m: the error of each point.", "p")(octplot(S, "instr/calib.m"))
here(1, "b", 2)
co(1, 3, "Your five parts go behind these comments.", "calib.m", "% TODO 1", 6, ["TODO"], com="%", cols=74)
@step(1, 8, "The form of a certificate. Fill in your own results.")
def f(k): sheet(S, k, [["Calibration certificate", "", "", ""], ["Instrument", "pressure transmitter, 0 to 10 bar", "Serial no.", ""], ["Reference", "", "Date", ""], ["Pressure (bar)", "Output up (mA)", "Output down (mA)", "Error (% of span)"], ["0", "", "", ""], ["2", "", "", ""], ["…", "", "", ""], ["Largest error", "", "Limit 0.5 %", "pass / fail"], ["Name", "", "Signature", ""]], widths=[220, 310, 190, 180])
# 2
step(2, 2, "The printed values of the first run.")(ng(S, "instr/bridge.sp", [r"= +(\S+)"]))
co(2, 3, "R8 stands near the end of the amplifier.", "bridge.sp", "R7   o1", 3, ["R8 "], {"R8 ": "10k"}, com=";", cols=30)
co(2, 4, "The first lines of the file: here you change RG, and later Cf.", "bridge.sp", ".param dR", 3, [".param RG", ".param Cf"], com=";")
step(2, 5, "The filter over the frequency (dB, start values). The curve is still flat at 60 Hz.")(ngplot(S, "instr/bridge.sp", plots="vdb(fn)"))
# 3
co(3, 2, "The start of the test program. Each number is one test: the inputs, then what must come out.", "scale.st", "  CASE k OF", 6, ["1: SC", "4: SC"], cols=88)
flow(3, 3, "scale.st"); fails(3, 3, 1, "The page Monitoring with the start program (drawing): FAIL shows the number of the first wrong test.")
co(3, 4, "The place for SCALE.", "scale.st", "    PV : REAL;    ", 7, ["(* TODO *)", "PV := mA", "FAULT := FALSE"], cols=74)
here(3, "b", 5); co(3, 5, "The place for FLOW, and for the sum of the next step.", "scale.st", "    TOTAL : REAL", 5, ["(* TODO", "Q := Q_MAX"], cols=74, part="c")
live(3, 9, 10, 11)
# 4
co(4, 2, "ONOFF in the start file: one line, no hysteresis.", "heater.st", "    HEAT : BOOL", 8, ["(* TODO", "HEAT := PV"], cols=74); flow(4, 2, "heater.st")
@step(4, 3, "What the block does in each zone. Between the two limits, nothing changes.")
def f(k):
    c = ckt.Ckt(U=.5)
    for y, t, m, fc in ((3, "above SP + HYS", "HEAT off", "#dbeafe"), (1.5, "between", "HEAT keeps its value", "#f3f4f6"), (0, "below SP − HYS", "HEAT on, if ENABLE and the pause is over", "#ffe4d5")): c.box(0, y, 3.6, 1.3, t, fc=fc, ec="#666", r=0); c.txt((4, y + .65), m, ha="left")
    c.save(S, k)
live(4, 7, 8, 9)
# 5
step(5, 2, "The plot of the step test in part A.")(octplot(S, "instr/pid.m", sub=[("% ---------- part B", 'if true, set(gcf,"paperunits","inches","paperposition",[0 0 6.6 4]); print("-dpng","-r130","../o.png"); exit; end\n% ---------- part B')]))
co(5, 4, "Part B: your two values.", "pid.m", "% ---------- part B", 2, ["Kp = ", "Ti = "], com="%", cols=62)
step(5, 4, "The output with the start values. Your settings must pass both lines.", "t")(octv(S, "instr/pid.m", cols=70))
here(5, "b", 7)
co(5, 9, "The start of pi.st: only a P part, and the numbers are wrong.", "pi.st", "    KP : REAL", 8, ["KP :", "TI :", "(* TODO", "OUT := 40"], cols=72)
live(5, 10, 11, 12)
# 6
@step(6, 1, "One line of a ladder diagram, with the seal-in contact WANT below START. It is only a part of the solution.")
def f(k):
    c = ckt.Ckt(U=.5)
    def no(x, y, t, nc=False): c.line([(x - .7, y), (x - .15, y)]); c.line([(x + .15, y), (x + .7, y)]); c.line([(x - .15, y - .35), (x - .15, y + .35)]); c.line([(x + .15, y - .35), (x + .15, y + .35)]); c.txt((x, y + .65), t)
    c.line([(0, -2.2), (0, 1)], lw=2.6); c.line([(11, -2.2), (11, 1)], lw=2.6); c.line([(0, 0), (.8, 0)]); no(1.5, 0, "START"); c.line([(2.2, 0), (3.3, 0)]); no(4, 0, "STOP\\_OK"); no(6.2, 0, "THERMAL\\_OK"); c.line([(4.7, 0), (5.5, 0)]); c.line([(6.9, 0), (8.6, 0)]); c.circ((9, 0), .4); c.txt((9, .75), "WANT"); c.line([(9.4, 0), (11, 0)])
    c.line([(.6, 0), (.6, -1.6), (.8, -1.6)]); no(1.5, -1.6, "WANT"); c.line([(2.2, -1.6), (2.6, -1.6), (2.6, 0)]); c.save(S, k)
co(6, 2, "The inputs of the block.", "conveyor.st", "  VAR_INPUT", 5, ["STOP_OK"], cols=74)
co(6, 3, "The timer, the two edges and the memory are ready. Write your lines after TODO.", "conveyor.st", "    WARN : TON", 7, ["ES, EP", "(* TODO", "MOTOR := START"], cols=74)
here(6, "b", 5)
co(6, 7, "The numbers of the tests stand at the right, in the comments.", "conveyor.st", "  CASE k OF", 7, ["DONE := 3"], cols=96); flow(6, 7, "conveyor.st")
live(6, 9, 10, 11)
# 7
co(7, 2, "The three events in the test program.", "alarm.st", "  LEVEL := 70.0", 3, ["splash", "near the limit", "second event"], cols=78)
co(7, 3, "The block HI_ALARM: LATE is ready, the rest is your work.", "alarm.st", "    LATE : TON", 6, ["LATE", "(* TODO"], cols=80)
@step(7, 4, "One event with a dead band. The alarm begins at HI_SP, and ends only below HI_SP − BAND.")
def f(k):
    c = ckt.Ckt(U=.5); import numpy as np; x = np.linspace(0, 12, 300); y = 2.2 * np.exp(-((x - 5.6) / 2.7) ** 2) + .16 * np.sin(5 * x) + .5
    c.plot(x, y); c.line([(0, 2), (12, 2)], c="#c2410c", ls="--"); c.line([(0, 1.3), (12, 1.3)], c="#666", ls="--"); c.txt((12.2, 2), "HI\\_SP", ha="left", c="#c2410c"); c.txt((12.2, 1.3), "HI\\_SP − BAND", ha="left", c="#666")
    a = x[np.argmax(y > 2)]; b = x[len(y) - np.argmax(y[::-1] > 1.3)]; c.box(a, -.7, b - a, .55, "ACTIVE", fc="#ffe4d5", ec="#c2410c", r=0); c.save(S, k)
flow(7, 7, "alarm.st")
@step(7, 8, "The table for this step.")
def f(k): sheet(S, k, [["ACTIVE", "UNACK", "what it means", "color", "flashing?"], ["off", "off", "", "", ""], ["on", "on", "", "", ""], ["on", "off", "", "", ""], ["off", "on", "", "", ""]], widths=[100, 100, 280, 120, 120])
live(7, 9, 10, 11)
# 8
here(8, "a2", 2)
ws(8, 3, "The filter modbus, frame 7, and the open line Modbus/TCP. Open “Modbus” in the same way.", "wm7", crop=(0, 0, 1000, 600))
ws(8, 6, "Only one frame is left. It is the answer. The request has the same transaction number.", "wmx", [(26, 108, 34, 13)], crop=(0, 0, 1000, 460))
ws(8, 7, "Two frames: the write, and its confirmation. Open “Modbus” to see register and value.", "wm6", crop=(0, 0, 1000, 460))
@step(8, 10, "Three programs on one computer (drawing). Wireshark listens on the loopback interface between them.")
def f(k):
    c = ckt.Ckt(U=.5); c.box(0, 0, 3.4, 1.2, "plant.py 6", fc="#dbeafe", ec="#2563eb"); c.box(9, 0, 3.4, 1.2, "OpenPLC Runtime", fc="#dbeafe", ec="#2563eb"); c.arrow((3.4, .6), (9, .6), both=True); c.txt((6.2, .95), "Modbus, TCP port 502"); c.box(4.5, -2.4, 3.4, 1.2, "Wireshark on lo", fc="#fff1a8", ec="#d97706"); c.line([(6.2, -1.2), (6.2, .6)], ls="--"); c.save(S, k)
step(8, 11, "The panel of the plant with the button START.")(cover(S, "", "il6", [], (1110, 430, 1440, 720)))
# 9
@step(9, 1, "The states of the block. Write at each arrow the condition: this is your work.")
def f(k):
    c = ckt.Ckt(U=.5); N = ["0 idle", "1 fill", "2 heat", "3 hold", "4 drain"]
    for i, t in enumerate(N):
        c.box(i * 3, 0, 2.1, 1.1, t, fc="#dbeafe", ec="#2563eb")
        if i: c.arrow((i * 3 - .9, .55), (i * 3, .55)); c.txt((i * 3 - .45, .95), "?")
    c.line([(13.05, 1.1), (13.05, 2), (1.05, 2)]); c.arrow((1.05, 2), (1.05, 1.1)); c.txt((7, 2.35), "?"); c.box(5.6, -2.6, 2.6, 1.1, "9 fault", fc="#ffe4d5", ec="#c2410c"); c.txt((8.6, -2.05), "from every state; back to 0 only with RESET", ha="left"); c.save(S, k)
co(9, 3, "The list of rules in the file.", "batch.st", "  (* TODO:", 8, ["fault (state 9)"], cols=84)
@step(9, 5, "A table for the outputs. Fill it in before you write the lines.")
def f(k): sheet(S, k, [["STATE", "FILL", "HEAT", "MIX", "DRAIN"], ["0 idle", "", "", "", ""], ["1 fill", "", "", "", ""], ["2 heat", "", "", "", ""], ["3 hold", "", "", "", ""], ["4 drain", "", "", "", ""], ["9 fault", "", "", "", ""]], widths=[130, 110, 110, 110, 110])
flow(9, 7, "batch.st")
live(9, 11, 12, 13)
