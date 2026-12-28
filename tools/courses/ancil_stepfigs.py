"""Pictures inside the steps of the ancillary systems labs. LibreCAD, Audacity, Node-RED and LibreOffice are the real programs."""
from stepfig import *
import ckt
S = "ancil"; ED = "Text editor: "; LC = (0, 0, 1182, 640)
def sh(n, k, cap, src, crop=None, rects=(), part=""): step(n, k, cap, part)(cover(S, "", src, list(rects), crop))
def co(n, k, cap, f, a, b, hl, notes={}, part="", com="//", **o): step(n, k, cap, part)(code(S, f"ancil/{f}", a, b, hl=hl, notes=notes, com=com, title=ED + os.path.basename(f), **o))
def te(n, k, cap, cmds, part="", mask=(), hl=(), cols=84, **o): step(n, k, cap, part)(term(S, lambda: run(cmds, "ancil", **o), mask=mask, hl=hl, cols=cols))
def bld(n, k, plan, cap="The program prints an address. Open it in the browser."): step(n, k, cap, "w")(term(S, [f"$ python3 building/walk.py {plan}", "Open this page in your browser:  http://localhost:8450/", "End with Ctrl+C."], cols=64))
DEMO = f"cp {SHOTS}/demo_school.dxf school.dxf; "   # one detector here and there: an example, not the answer
# 1
sh(1, 1, "school.dxf after Auto Zoom (the button with four arrows). The plan stands at the left, the list of symbols beside it.", "lc_1", LC)
sh(1, 2, "The Layer List. A click on the eye hides a layer. A click on the name makes it the current layer.", "lc_fire", (880, 290, 1182, 545)); here(1, "b", 2)
sh(1, 3, "Tools, Info, Distance Point to Point. Then click two corners: the length appears in the command line.", "lc_info", LC)
sh(1, 4, "Tools, Dimension, Horizontal or Vertical. Click both ends, then the place for the number.", "lc_dim", LC)
@step(1, 7, "An example of a title block. It stands in the lower right corner of the sheet.")
def f(k): sheet(S, k, [["Project", "School, ground floor", "Drawing no.", "E-01"], ["Title", "Fire alarm", "Scale", "1:100"], ["Name", "", "Date", ""], ["Revision", "A: first issue", "Sheet", "1 of 1"]], widths=[110, 260, 140, 110])
sh(1, 8, "The menu File with Print Preview.", "lc_file", (0, 0, 700, 420))
bld(1, 9, "school.dxf"); here(1, "b3", 9)
# 2
sh(2, 2, "FIRE is the current layer: its name is blue, and the color box at the top left is red.", "lc_fire", LC)
sh(2, 3, "An example with one single detector in 101 and one in the canteen. The block list has all symbols: select SMOKE, press the insert button, and click into the plan.", "lc_demo", LC)
sh(2, 3, "The Block List with the devices.", "lc_blk", (880, 285, 1182, 545), part="b")
te(2, 7, "The answer for the example with two detectors: each line tells you the room and one bad place.", [(DEMO + "python3 check.py fire school.dxf", "python3 check.py fire school.dxf")], cols=88)
here(2, "b", 8)
@step(2, 9, "The form of the matrix. Put a cross where the cause starts the effect.")
def f(k): sheet(S, k, [["Cause", "horns", "message at the panel", "call the guard", "stop the air condition"], ["smoke detector", "", "", "", ""], ["heat detector", "", "", "", ""], ["pull station", "", "", "", ""], ["broken wire", "", "", "", ""]], widths=[170, 90, 230, 160, 240])
sh(2, 10, "“Reach of the detectors” in the example: green floor is protected, red floor is too far away.", "wk_cov", (0, 41, 1440, 880)); here(2, "b3", 10)
te(2, 11, "The beginning of a fire drill for the example.", [(DEMO + "python3 building/walk.py school.dxf drill 2>/dev/null | head -7", "python3 building/walk.py school.dxf drill")], cols=88)
# 3
sh(3, 2, "The block CAMERA hangs at the mouse. Above the plan you can write the angle.", "lc_i1", LC)
sh(3, 3, "After the click, the camera stays in the drawing. This place in the middle of the corridor is wrong: it does not see an exit.", "lc_i2", LC); here(3, "b", 4)
te(3, 6, "The answer without a camera.", ["python3 check.py cctv school.dxf"])
bld(3, 8, "school.dxf"); here(3, "b3", 8)
# 4
@step(4, 2, "The first arrows of the drawing. The rest is your work: when is the alarm forced, and when is it held?")
def f(k):
    c = ckt.Ckt(U=.5)
    for x, y, t, m in ((0, 0, "locked", "#dbeafe"), (5.4, 0, "unlocked", "#dbeafe"), (10.8, 0, "open", "#dbeafe"), (0, -3, "forced alarm", "#ffe4d5"), (10.8, -3, "held alarm", "#ffe4d5")): c.box(x, y, 2.8, 1.1, t, fc=m, ec="#444")
    c.arrow((2.8, .8), (5.4, .8)); c.txt((4.1, 1.15), "good card"); c.arrow((5.4, .3), (2.8, .3)); c.txt((4.1, -.05), "5 s"); c.arrow((8.2, .55), (10.8, .55)); c.txt((9.5, .9), "door opens"); c.txt((1.4, -1.2), "?"); c.txt((12.2, -1.2), "?"); c.save(S, k)
co(4, 3, "The first part of your work.", "door/door.h", "// ================= your work 1", 7, ["facility = 0"], cols=88)
co(4, 4, "The second part: the four rules stand in the comments.", "door/door.h", "// write here", 7, ["// write here", "if (grant)"], cols=88)
te(4, 5, "The first run with the start file.", [("cd door; g++ test.cpp -o test", "g++ test.cpp -o test"), ("cd door; ./test | head -9", "./test")], hl=["wrong"], cols=64)
@step(4, 7, "The parts of the circuit in diagram.json (drawing). In Wokwi, click + for a new file, or paste the text into the tab with the same name.")
def f(k):
    c = ckt.Ckt(U=.5); c.box(5, -5.2, 3, 5.9, "ESP32", fc="#1f2937", ec="#111", c="white", bold=True)
    for i, (t, m) in enumerate((("CARD", "#22c55e"), ("EXIT", "#3b82f6"), ("FIRE", "#ef4444"), ("RESET", "#ffffff"))): y = -.2 - i * 1.1; c.circ((1.2, y), .36, fc=m, ec="#333"); c.txt((-.3, y), t); c.line([(1.56, y), (5, y)], c="#666")
    c.box(.7, -4.85, 1, .45, "", fc="#ddd", ec="#333"); c.txt((-.7, -4.6), "door contact"); c.line([(1.7, -4.6), (5, -4.6)], c="#666")
    for y, t, m in ((-.8, "LOCK", "#facc15"), (-2.6, "ALARM", "#ef4444")): c.res((8, y), (10.4, y), "220 Ω", "t"); c.circ((10.8, y), .4, fc=m, ec="#333"); c.txt((12, y), t)
    c.save(S, k)
# 5
sh(5, 1, "Audacity: right click on the numbers beside the wave, and choose “Logarithmic (dB)”.", "au_sc", (0, 0, 1100, 480)); sh(5, 1, "Now the sound dies along a straight line.", "au_db", (0, 0, 1100, 320), part="b")
here(5, "b", 4)
sh(5, 5, "The menu Analyze with Plot Spectrum.", "au_an", (0, 0, 1100, 320)); sh(5, 6, "Effect, EQ and Filters, Notch Filter.", "au_no", (0, 0, 1100, 370))
# 6
sh(6, 3, "An example: three sockets at the lower wall of the office (blue triangles), and a rack in the corner of 101. Your plan needs more sockets, and a better place for the rack.", "lc_demo", LC)
here(6, "b", 7)
te(6, 5, "The answer for this example.", [(DEMO + "python3 check.py data school.dxf", "python3 check.py data school.dxf")], cols=88)
bld(6, 9, "school.dxf"); sh(6, 9, "“Data cables” in the example. Each socket gets its own way from the rack.", "wk_cab", (0, 41, 1440, 880))
# 7
step(7, 1, "The two commands. Node-RED runs until you press Ctrl+C.")(term(S, ["$ npm install -g node-red", "$ node-red", "Welcome to Node-RED", "…", "[info] Server now running at http://127.0.0.1:1880/"], cols=64))
sh(7, 2, "The menu at the top right: Import. Then “select a file to import”.", "nr_menu", (0, 0, 1320, 560)); here(7, "a2", 2)
sh(7, 3, "The debug node “each minute” hangs at the first output (above) of the hall. It is in the palette at the left.", "nr2", (205, 40, 1000, 190))
sh(7, 4, "The way of the light: two Switch nodes, two Change nodes.", "nr2", (205, 40, 1400, 470)); sh(7, 4, "The settings of the second Switch node: a double click on the node opens them. Each line has its own output.", "nr_sw", (880, 50, 1420, 590), part="b")
@step(7, 5, "Hysteresis: the fan starts at the upper line, and stops only at the lower line.")
def f(k):
    import numpy as np; c = ckt.Ckt(U=.5); x = np.linspace(0, 13, 400); y = 1.6 - 1.45 * np.cos(x / 13 * 4 * np.pi) ; on = []; s = False
    for v in y: s = True if v > 2.4 else False if v < .8 else s; on.append(s)
    c.plot(x, y); c.line([(0, 2.4), (13, 2.4)], c="#c2410c", ls="--"); c.line([(0, .8), (13, .8)], c="#666", ls="--"); c.txt((13.2, 2.4), "900 ppm", ha="left", c="#c2410c"); c.txt((13.2, .8), "650 ppm", ha="left"); st = None
    for i, v in enumerate(on + [False]):
        if v and st is None: st = x[i]
        if not v and st is not None: e = x[min(i, 399)]; c.box(st, -1.2, e - st, .7, "fan on", fc="#dbeafe", ec="#2563eb", r=0); st = None
    c.save(S, k)
# 8
sh(8, 2, "The import window of LibreOffice: tick “Evaluate formulas”.", "c_imp", (0, 0, 900, 700)); sh(8, 3, "The table after the import. Click a cell, and its formula stands in the bar above.", "c_boq", (0, 0, 990, 540))
@step(8, 6, "Three columns more for the real prices.")
def f(k): sheet(S, k, [["Item", "Supplier A", "Supplier B", "Source, date"], ["Smoke detector with base", "₱ …", "₱ …", "web page or offer, day"], ["Horn with strobe", "₱ …", "₱ …", ""], ["…", "", "", ""]], widths=[260, 130, 130, 260])
# 9
here(9, "b3", 6); here(9, "a2", 7)
@step(9, 2, "The beginning of the table.")
def f(k): sheet(S, k, [["Room", "size (m)", "use", "smoke", "heat", "horn", "sockets", "speakers"], ["Waiting", "", "people wait", "", "—", "", "", ""], ["Office", "", "", "", "—", "", "", ""], ["Pantry", "", "cooking", "—", "", "", "", ""], ["…", "", "", "", "", "", "", ""]], widths=[110, 110, 140, 85, 85, 85, 100, 110])
te(9, 3, "The answer for the empty plan: one line for each room.", ["python3 check.py fire clinic.dxf"], head=9, cols=88)
