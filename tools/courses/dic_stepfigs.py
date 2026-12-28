"""Pictures inside the steps of the Digital IC labs."""
from labfig import picture
from stepfig import *
import ckt
S = "dic"; V = r"= +(\S+)"; ED = "Text editor: "
def nl(n, k, cap, f, a, b, hl, notes={}, part="", com="*", **o): step(n, k, cap, part)(code(S, f"dic/{f}", a, b, hl=hl, notes=notes, com=com, title=ED + o.pop("t", f), **o))
IV = dict(drop="VCD|finish|^$")
def vv(src, dst, tb, cmds=None, **o): return lambda: run(cmds or [f"iverilog -g2012 -o sim {dst} {tb}", "vvp sim"], "dic", files=[(src, dst)], **(IV | o))
def wave(k, src, dst, tb, sigs, t0, zoom, cur=None, size=(760, 290), sol="", crop=None):
    """GTKWave with the dump of a simulation."""
    d = tempfile.mkdtemp(); shutil.copy(LABS / "dic" / src, f"{d}/{dst}"); shutil.copy(LABS / "dic" / tb, d); subprocess.run(["bash", "-c", f"iverilog -g2012 -o sim {dst} {tb} && vvp sim"], cwd=d, capture_output=True)
    open(d + "/w.gtkw", "w").write(f"[timestart] {t0}\n*{zoom} {cur or -1} " + "-1 " * 26 + "\n[signals_width] 130\n[sst_expanded] 0\n" + "\n".join(sigs) + "\n"); im = xshot(["gtkwave", "dump.vcd", "w.gtkw"], "GTKWave", size, 3, d); out(S, k, im.crop(crop) if crop else im)
# 1
step(1, 1, "The printed values of the first run. Read yours.")(ng(S, "dic/inv_vtc.sp", [V]))
step(1, 2, "The plot window. The straight line is the input. The place where it meets the output is VM.")(ngplot(S, "dic/inv_vtc.sp"))
nl(1, 3, "Change only this number. MP uses it.", "inv_vtc.sp", ".param WP", 5, [".param"], {".param": "your value"})
here(1, "b", 4)
step(1, 5, "The plot of inv_tran.sp: input and output over the time.")(ngplot(S, "dic/inv_tran.sp"))
nl(1, 6, "The same line in the second file.", "inv_tran.sp", ".param WP", 5, [".param"], {".param": "4.3u → 2u"})
# 2
step(2, 1, "The plot of nand2.sp: input A and the output.")(ngplot(S, "dic/nand2.sp"))
nl(2, 3, "The width of both NMOS transistors stands here.", "nand2.sp", "WN", 4, ["WN=1u"], {"WN=1u": "1u → 2u"})
nl(2, 4, "The two sources change their roles.", "nand2.sp", "VDD", 14, ["VA ", "VB ", "meas"], {"VA ": "DC 1.8", "VB ": "the pulse", "tphl": "v(b)", "tplh": "v(b)"})
here(2, "b", 6)
# 3
step(3, 2, "The first run. The testbench tells you at which time your output is wrong.")(term(S, vv("seq_start.v", "seq.v", "seq_tb.v"), hl=["FAIL"]))
nl(3, 3, "The two unfinished lines of the state machine, for this step and the next one.", "seq_start.v", "always @(*) begin", 9, ["S2: next", "S3: next"], com="//", t="seq.v")
nl(3, 5, "The output register at the end of the file.", "seq_start.v", "// hit is 1", 5, ["<= 1'b0;       //"], com="//", t="seq.v")
step(3, 6, "How it looks when all is right.")(term(S, vv("seq_sol.v", "seq.v", "seq_tb.v"), mask=[r"CODE\D*(\d+)"], hl=["PASS"]))
@step(3, 7, "GTKWave with dump.vcd: click on tb at the left, mark the signals, and press Append.")
def f(k): wave(k, "seq_sol.v", "seq.v", "seq_tb.v", ["@28", "tb.clk", "tb.rst_n", "tb.din", "tb.hit"], 0, -15.8)
# 4
nl(4, 1, "The ten equal parts of the wire.", "wire.sp", 1, 12, ["R1 ", "C1 "], {"R1 ": "part 1", "C1 ": "part 1"})
step(4, 3, "tw and tr are the last two lines of the output.")(ng(S, "dic/wire.sp", [V]))
here(4, "b", 4); step(4, 4, "The same in the plot window of ngspice.", "w")(ngplot(S, "dic/wire.sp"))
nl(4, 5, "RD is the resistance of the driver.", "wire.sp", "RD ", 3, ["RD "], {"RD ": "make it 5 times smaller"})
@step(4, 7, "The wire with the repeater: two halves, and a gate between them. Compute each half like one short wire, then add.")
def f(k):
    c = ckt.Ckt(U=.5); c.line([(0, 0), (1.2, 0)]); c.res((1.2, 0), (4, 0), "1 kΩ", "t"); c.line([(4, 0), (5, 0)]); c.poly([(5, .7), (5, -.7), (6.3, 0)], fc="#dbeafe"); c.line([(6.3, 0), (7.3, 0)]); c.res((7.3, 0), (10.1, 0), "1 kΩ", "t"); c.line([(10.1, 0), (11.2, 0)])
    for x in (4, 10.1): c.dot((x, 0)); c.cap((x, 0), (x, -2), "200 fF" , "r"); c.gnd((x, -2))
    c.txt((-.9, 0), "driver"); c.txt((5.6, 1.1), "repeater"); c.txt((12, 0), "output"); c.save(S, k)
# 5
nl(5, 1, "The netlist of the cell.", "sram_read.sp", ".param", 11, ["WA"], {"MD1": "inverter 1", "MU1": "inverter 1", "MD2": "inverter 2", "MU2": "inverter 2", "MA1": "access", "MA2": "access", "CBL ": "bitline", "CBLB": "bitline"})
step(5, 2, "The three results of the read.")(ng(S, "dic/sram_read.sp", [r"(?:bump|t100) +" + V]))
here(5, "b", 2)
nl(5, 3, "WA is the width of both access transistors.", "sram_read.sp", ".param", 2, [".param"], {".param": "change WA"})
@step(5, 4, "The table for this lab. The cell ratio is the width of the driver divided by WA.")
def f(k): sheet(S, k, [["WA (µm)", "cell ratio", "bump (V)", "t100 (ps)"], ["0.3", "", "", ""], ["0.6", "", "", ""], ["1.2", "", "", ""]], widths=[130, 160, 160, 160])
step(5, 6, "The plot window of the read, with both sides of the cell.")(ngplot(S, "dic/sram_read.sp"))
# 6
step(6, 1, "The first run: for each operation, the testbench shows the first mistake.")(term(S, vv("alu_start.v", "alu.v", "alu_tb.v", head=9), cols=84))
nl(6, 2, "The last lines of the module.", "alu_start.v", "default: y", 6, ["assign zero"], com="//", t="alu.v")
nl(6, 3, "Here you add one line for each operation.", "alu_start.v", "case (op)", 9, ["TODO: the other"], com="//", t="alu.v")
step(6, 6, "How to read a message: the inputs, then your output, then the right answer.")(term(S, lambda: ["op 001 a=92 b=92: y=00 z=0 c=0 v=0, expected y=00 z=1 c=1 v=0", "   ^      ^    ^    ^ your output            ^ right answer", "   |      inputs", "   operation (subtract)"], cols=84, hl=["op 001"]))
# 7
step(7, 1, "Yosys works through the script and prints a long report.")(term(S, lambda: run(["yosys synth.ys"], "dic", head=14, drop=r"^$|^ [|/\\]")))
YT = lambda: ["…"] + [l for l in run(["yosys synth.ys"], "dic", drop="^$")][-16:-3]
step(7, 2, "The last table of the report: name of the cell at the left, number at the right.")(term(S, YT, mask=[r"\$_DL?[FA]\S+ +(\d+)"], hl=["$_D"]))
step(7, 4, "The sentence that you search for. In your report, it names the signal.")(term(S, lambda: [l for l in run(["yosys synth.ys"], "dic", keep="atch inferred")][:3], cols=62, mask=[r"\\led_ctrl\.\\(\w+)"], hl=["atch inferred"]))
here(7, "b", 4)
nl(7, 5, "The case of the design. mode has two bits, so there are four values.", "latch.v", "always @(*)", 6, ["case (mode)"], com="//")
# 8
step(8, 1, "The first run.")(term(S, vv("fault.v", "x.v", "", ["iverilog -g2012 -o sim fault.v", "vvp sim"]), mask=[r"coverage (\d+)"], hl=["coverage"]))
nl(8, 2, "The six lines that describe the circuit.", "fault.v", "assign", 8, ["assign"], com="//")
nl(8, 4, "Write your vectors here, one line for each.", "fault.v", "task vectors", 7, ["TODO"], com="//")
# 9
step(9, 4, "The start code sends nothing: the testbench waits, and gives up.")(term(S, vv("uart_start.v", "uart_tx.v", "uart_tb.v"), hl=["FAIL"]))
nl(9, 3, "The start file. Everything between the comment and endmodule is your work.", "uart_start.v", 1, 17, ["TODO", "assign ready", "tx <= 1'b1"], com="//", t="uart_tx.v")
@step(9, 5, "The beginning of one byte in GTKWave. Put the cursor on the first edge of tx, then hold the middle button and drag: the time between both stands at the top.")
def f(k): wave(k, "uart_sol.v", "uart_tx.v", "uart_tb.v", ["@28", "tb.clk", "tb.valid", "tb.ready", "tb.tx"], 1600000, -19.2)
