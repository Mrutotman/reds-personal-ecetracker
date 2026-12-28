"""Pictures inside the steps of the computer architecture labs. Ripes, RARS and GTKWave are the real programs."""
from stepfig import *
S = "arch"; ED = "Text editor: "
def rp(n, k, cap, src, rects=(), crop=(0, 0, 1100, 700), part=""): step(n, k, cap, part)(cover(S, "", src, list(rects), crop))
def co(n, k, cap, f, a, b, hl, notes={}, part="", com="//", **o): step(n, k, cap, part)(code(S, f"arch/{f}", a, b, hl=hl, notes=notes, com=com, title=ED + f, **o))
def te(n, k, cap, cmds, part="", mask=(), hl=(), cols=76, **o): step(n, k, cap, part)(term(S, lambda: run(cmds, "arch", **o), mask=mask, hl=hl, cols=cols))
VV = r"^$|Not enough|finish|VCD"
INFO = [(676, 481 + 31 * i, 124, 20) for i in range(4)]
# 1
rp(1, 2, "File, Load Program: choose “Source file”, then your file.", "rp_load", crop=(0, 0, 1100, 600)); rp(1, 2, "The chip icon at the top left opens the list of processors. M must have a check mark.", "rp_sel", crop=(0, 0, 1160, 700), part="b")
rp(1, 3, "After the run: the sum in the console, and “Execution info” beside it (covered here).", "rp_run", INFO)
@step(1, 4, "The table of this lab.")
def f(k): sheet(S, k, [["Processor", "cycles", "instructions", "CPI", "clock (MHz)", "time (µs)"], ["single-cycle", "", "", "", "200", ""], ["5-stage", "", "", "", "800", ""], ["5-stage w/o forwarding", "", "", "", "800", ""], ["6-stage dual-issue", "", "", "", "800", ""]], widths=[250, 100, 140, 90, 140, 120])
here(1, "b", 5)
rp(1, 6, "The pipeline diagram of dot.s. Each line is an instruction, each column a clock. A “-” is a clock in which the instruction waits.", "rp_pipe", crop=(410, 230, 1170, 690))
# 2
rp(2, 2, "The tab Editor: your program at the left, the machine instructions at the right.", "rp_func", crop=(0, 0, 1100, 460))
co(2, 2, "The part “your work” in func.s. Write above each ret.", "func.s", "# =========================== your", 14, ["# write here"], part="b", com="#")
rp(2, 6, "The first run without your work. The console counts the right tests.", "rp_frun", crop=(0, 0, 1100, 700))
rp(2, 7, "The tab Memory. With “Go to register” and sp, you jump to the stack.", "rp_mem")
rp(2, 8, "In the list “Instruction memory”, a click into the column BP sets a breakpoint. sp stands in the registers above.", "rp_frun", crop=(790, 60, 1100, 690))
# 3
co(3, 1, "alu.v: the missing parts are marked.", "alu.v", "module alu", 14, ["// your work"])
@step(3, 4, "One example with 4 bits: 6 × 5. In each clock: add a to the upper half if the last bit is 1, then shift right. After 4 clocks, p is 30.")
def f(k):
    a, b = 6, 5; p = b; R = [["clock", "last bit of p", "after the addition", "after the shift"], ["start", "", "", f"0000 {b:04b}"]]
    for i in range(4): o = p & 1; q = p + (a << 4 if o else 0); r = q >> 1; R.append([str(i + 1), str(o), f"{q >> 4:05b} {q & 15:04b}"[-10:], f"{r >> 4:04b} {r & 15:04b}"]); p = r
    assert p == 30; sheet(S, k, R, widths=[90, 160, 230, 200])
co(3, 5, "The start of the multiplier: your counter and your always block go to the marked line.", "alu.v", "module mul", 7, ["// your work"])
te(3, 6, "The first run: every line shows inputs, your result and the right result.", ["iverilog -o t alu.v alu_tb.v", "vvp t"], drop=VV, hl=["parts are right"], cols=84)
here(3, "b", 7)
te(3, 8, "The end of the Yosys report for the start file. Your finished ALU has more cells.", [('yosys -p "read_verilog alu.v; synth -top alu; stat" | grep -A12 "Number of cells" | tail -12', 'yosys -p "read_verilog alu.v; synth -top alu; stat"')], hl=["Number of cells"])
# 4
co(4, 1, "The loop of axpy.s. A load-use pair: a load, and directly after it an instruction that needs the value.", "axpy.s", "loop:", 9, [], com="#")
rp(4, 3, "How the diagram looks (here for dot.s): “-” marks the stall between lw and mul.", "rp_pipe", crop=(410, 230, 1170, 690))
rp(4, 4, "Cycles stand in “Execution info”.", "rp_run", INFO, crop=(560, 440, 1100, 700))
here(4, "b", 5)
# 5
rp(5, 2, "The tab Cache, with the numbers for this step: 5, 0 and 2 are powers of two.", "rp_cache", crop=(0, 40, 620, 700))
rp(5, 3, "Hit rate, hits and misses stand under “Statistics”.", "rp_cache", crop=(80, 60, 620, 460))
co(5, 4, "The two loops of rows.s.", "rows.s", "row:", 13, ["slli t0", "slli t1"], {"slli t0": "i · 128", "slli t1": "j · 4"}, com="#")
here(5, "b", 4)
co(5, 6, "The data of twins.s: b begins exactly 512 bytes after a.", "twins.s", ".data", 14, [".zero", "lw "], com="#")
# 6
@step(6, 2, "The five states. The memory answers one clock after the request: so there is a WAIT before each READ. The arrows for errors and large pages go from READ1 back to IDLE.")
def f(k):
    import ckt; c = ckt.Ckt(U=.5); N = ["IDLE", "WAIT1", "READ1", "WAIT0", "READ0"]
    for i, t in enumerate(N):
        c.box(i * 2.7, 0, 1.9, 1, t, fc="#dbeafe", ec="#2563eb")
        if i: c.arrow((i * 2.7 - .8, .5), (i * 2.7, .5))
    c.line([(6.3, 0), (6.3, -1), (.6, -1)], c="#c2410c"); c.arrow((.6, -1), (.6, 0), c="#c2410c"); c.txt((3.4, -1.35), "error, or a large page", c="#c2410c"); c.line([(11.7, 1), (11.7, 2), (.95, 2)]); c.arrow((.95, 2), (.95, 1)); c.txt((6.3, 2.35), "finished"); c.txt((-1, .5), "start →"); c.save(S, k)
co(6, 3, "The place for the check of level 1.", "ptw.v", "READ1: begin", 5, ["your work"])
co(6, 6, "The place for level 0.", "ptw.v", "READ0: begin", 4, ["your work"])
te(6, 7, "The first run. Each line is one address: what you gave, and what is right.", [("iverilog -o t ptw.v ptw_tb.v"), ("vvp t")], drop=VV, head=7, cols=90)
here(6, "b", 8)
# 7
step(7, 1, "uart.s in RARS (File, Open).")(cover(S, "", "ra_edit", [], (0, 0, 1000, 720)))
co(7, 2, "The handler. Your lines go to the marked place.", "uart.s", "handler:", 5, ["# write here"], com="#")
here(7, "b", 7)
te(7, 7, "The result of the start file. In RARS it stands in the tab “Run I/O”.", [("java -jar /opt/lab/rars.jar uart.s 2>/dev/null | grep tests", "java -jar rars.jar uart.s")], part="b")
co(7, 6, "The function get.", "uart.s", "get:", 4, ["# write here"], com="#")
step(7, 8, "In the tab Execute, a check mark in the column Bkpt sets a breakpoint. The handler begins at the line “csrci uip, 1”.")(cover(S, "", "ra_asm", [], (0, 120, 1100, 430)))
# 8
SUM = lambda **o: lambda: [l for l in run([("gcc -O2 -pthread sum.c -o sum 2>/dev/null", "gcc -O2 -pthread sum.c -o sum"), "./sum"], "arch")]
step(8, 1, "The output on a computer with 2 cores. Your times are different.")(term(S, SUM(), mask=[r"(24373274)"], cols=74))
step(8, 2, "Five runs, five results: no one is right.")(term(S, lambda: run([("gcc -O2 -pthread sum.c -o sum 2>/dev/null; for i in 1 2 3 4 5; do ./sum | grep race; done", "for i in 1 2 3 4 5; do ./sum | grep race; done")], "arch"), cols=74))
here(8, "b", 2); here(8, "b2", 6)
co(8, 4, "The function that you change.", "sum.c", "/* ======= your work", 3, ["static void *good"], cols=100)
@step(8, 7, "The table for the drawing. Do not write the times of another computer.")
def f(k): sheet(S, k, [["T", "time of good (s)", "speedup"], ["1", "", "1.0"], ["2", "", ""], ["4", "", ""], ["8", "", ""]], widths=[70, 200, 140])
te(8, 8, "ThreadSanitizer finds the race, and names both places in the code.", [("sed -i 's/40000000L/400000L/' sum.c; gcc -O1 -g -pthread -fsanitize=thread sum.c -o s 2>/dev/null; setarch -R ./s 2>&1 | sed 's/(pid=.*//; s/ (BuildId.*//' | grep -m9 -E 'WARNING|Write|Read|Previous|#0'", "gcc -g -O2 -pthread -fsanitize=thread sum.c -o sum; ./sum")], hl=["WARNING"], cols=84)
# 9
te(9, 2, "The first run: no program ends yet. That is right.", ["iverilog -o t cpu.v alu.v cpu_tb.v", "vvp t"], drop=r"^$|WARNING|finish", hl=["programs run"])
co(9, 3, "Behind immI, you write the other four.", "cpu.v", "wire [31:0] immI", 1, ["// step 3"], cols=76)
co(9, 4, "The block that decides: what is written, where, and which instruction comes next.", "cpu.v", "reg [31:0] wb, next", 9, ["wr = opc", "wb = y", "next = pc"], cols=84)
te(9, 10, "The end of the first run with the start file.", [("python3 official/run.py | tail -7", "python3 official/run.py")], hl=["official tests"])
here(9, "c1", 11); here(9, "c2", 11)
co(9, 13, "The example hello.c.", "computer/src/hello.c", 1, 14, [], cols=84)
here(9, "c4", 15); here(9, "c3", 15)
