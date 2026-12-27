"""Labs of ECEN 451. Numbers were measured with ngspice 42, Icarus Verilog 12 and Yosys 0.33 on tools/labs/dic/*."""
from labkit import *
D = ROOT / "tools" / "labs" / "dic"; f = lambda n: (D / n).read_text()
NG = [("EEcircuit (browser)", "https://eecircuit.com"), ("Get ngspice", "https://ngspice.sourceforge.io/download.html")]
EP = [("EDA Playground (browser)", "https://www.edaplayground.com"), ("Get the OSS CAD Suite", "https://github.com/YosysHQ/oss-cad-suite-build/releases")]
TN, TV, TY = "Tested with ngspice 42", "Tested with Icarus Verilog 12", "Tested with Yosys 0.33"
SETUP = r"""
**For the Verilog labs**, choose one way:
- **In the browser:** EDA Playground needs a free account. Put the design in the right window and the testbench in the left window. Choose Icarus Verilog as the simulator, and add `-g2012` to the compile options if it is not there. I did not test the files on that site.
- **On your computer:** install the OSS CAD Suite. It has Icarus Verilog, Yosys and GTKWave. Then type `iverilog -g2012 -o sim design.v tb.v` and `vvp sim`.

**For the ngspice labs**, use ngspice on your computer (`ngspice inv_vtc.sp`), or EEcircuit in the browser. If the browser does not accept the `.control` block, add the analysis as a dot command and read the value from the plot. I did not test the files there.

Each testbench checks your design by itself. When everything is right, it prints a **CODE**. Enter this number to finish the lab.
"""
lab(1, "Size and measure an inverter", tool="ngspice", tested=TN, links=NG, files={"inv_vtc.sp": f("inv_vtc.sp"), "inv_tran.sp": f("inv_tran.sp")},
goal="Move the switching point of an inverter to the middle, then measure its delay and its energy.",
hand=r"""
\(K_{Pn}\) = 300 and \(K_{Pp}\) = 70 µA/V², equal L, and \(W_n\) = 1 µm. For \(V_M=V_{DD}/2\), both transistors must be equally strong:
$ W_p=W_n\,\frac{K_{Pn}}{K_{Pp}}""",
steps="""
1. Run `inv_vtc.sp`. The PMOS has W = 1 µm. Note `vm`, `vil` and `vih`.
2. Look at the plot. The output and the input cross at VM.
3. Change `WP=1u` to your value from the hand calculation. Run again.
4. Compute both noise margins from the printed values.
5. Run `inv_tran.sp`. Note `tphl` and `tplh`.
6. Change `WP=4.3u` to `2u` in this file. Which delay changes most?
7. Set it back. Compute the energy of one cycle: 1.8 V times the size of `q`.""",
checks=r"""
num :: `vm` with WP = 1 µm :: 0.748 :: 1 :: V :: The PMOS is too weak, so VM is below 0.9 V. :: Use the original file.
num :: The PMOS width from "Compute first" :: 4.3 :: 3 :: µm :: 300/70 = 4.29. :: Ratio of the KP values.
num :: `vm` with WP = 4.3 µm :: 0.902 :: 1 :: V :: The middle of 1.8 V. :: Change only the `.param` line.
num :: Noise margin low with WP = 4.3 µm :: 0.659 :: 3 :: V :: VIL − VOL = 0.770 − 0.111. :: Use `vil` and `vol_`.
num :: `tplh` with WP = 2 µm (in inv_tran.sp) :: 29.2 :: 4 :: ps :: The PMOS charges the load, so a small PMOS makes the rising edge slow. It was 16 ps with 4.3 µm. :: Change WP in the second file.
num :: Energy of one cycle with WP = 4.3 µm :: 86.7 :: 4 :: fJ :: 48.2 fC × 1.8 V. The 20 fF load needs only 65 fJ. The rest goes to the drain capacitances. :: Charge times VDD.
""", fixes="""
`vih` is not found :: The curve must cross the slope −1 two times. Sweep the full range.
The output does not reach 0 V :: The source of the NMOS must be at node 0.
The delay is negative :: The trigger and the target are on the wrong edges.
""", more="Build a ring of 5 inverters, and compute the delay of one inverter from the frequency. Give one node a start value with `.ic`.")

lab(2, "Size a NAND gate", tool="ngspice", tested=TN, links=NG, files={"nand2.sp": f("nand2.sp")},
goal="See why series transistors must be wider, and find the slow input of a gate.",
hand=r"""
Two NMOS in series have twice the resistance. For the speed of the inverter with \(W_n\) = 1 µm:
$ W_{each}=2\times1\ \mu\mathrm m
The path to drive 64 unit loads from 1 unit:
$ N=\log_4 64""",
steps="""
1. Run `nand2.sp`. Input A switches, and B stays at 1.
2. Compare `tphl` with the inverter of Lab 1 (18.5 ps). It is about two times slower.
3. Change `WN=1u` to `2u`. Run again.
4. Set WN back to 1u. Now let the **lower** transistor switch: exchange the sources, so that VA is DC 1.8 and VB is the pulse. Change the two `meas` lines to v(b).
5. Compare the falling delay with step 2. It is a little slower, because the node x between the transistors must be discharged too.
6. Draw the inverter chain for 64 unit loads, with the size of each stage.""",
checks=r"""
num :: `tphl` with WN = 1 µm, A switches :: 41 :: 4 :: ps :: Two transistors in series. :: Use the original file.
num :: `tphl` with WN = 2 µm, A switches :: 22.3 :: 4 :: ps :: Close to the 18.5 ps of the inverter. The wider transistors also add capacitance. :: Change the `.param` line.
num :: How many inverters are best for a load of 64 units? :: 3 :: 0 :: :: log₄ 64 = 3. :: Stage effort 4.
num :: Size of the last inverter in this chain (the first one is 1) :: 16 :: 0 :: units :: 1, 4, 16, then the load of 64. :: Multiply by 4 for each stage.
mc :: Your critical signal arrives last. To which input of the NAND do you connect it? :: The one next to the output :: The one next to ground :: Both together :: It does not matter :: The inner node is already discharged.
""", fixes="""
The output stays at 1.8 V :: Input B must be at 1.8 V, not 0 V.
The delay is not found :: The `meas` lines must use the input that switches.
Only `tplh` changed :: You changed WP.
""", more="Build a NAND3 and a NOR3 with the same total width, and compare their delays.")

lab(3, "Write a pattern detector", tool="Icarus Verilog", time="60 min", tested=TV, links=EP, files={"seq.v (starter)": f("seq_start.v"), "seq_tb.v": f("seq_tb.v")},
goal="Finish a state machine that finds 1011 in a serial stream. Overlap is allowed: 1011011 has two of them.",
hand=r"""
Before you write code, draw the states on paper: nothing, 1, 10, 101. For each state, write the next state for input 0 and for input 1.""",
steps="""
1. Save both files. Rename the starter to `seq.v`.
2. Run it: `iverilog -g2012 -o sim seq.v seq_tb.v` and then `vvp sim`. It reports errors. That is right, because the code is not finished.
3. Finish the line of state S2.
4. Finish the line of S3. After a found pattern, the last 1 can start a new one. After 1010, the last two bits are already "10".
5. Finish the output `hit`: it must be 1 when the state is S3 and the input is 1.
6. Run again until you see PASS and a CODE.
7. Open `dump.vcd` in GTKWave. Find the first hit, and look at the four bits before it.""",
checks=r"""
num :: The CODE printed by the testbench :: 7170 :: 0 :: :: Your detector found all 14 patterns and nothing else. :: Run until it prints PASS.
mc :: In state S3 (101) the input is 0. What is the next state? :: S2, because the stream ends with 10 :: S0, start again :: S3, wait :: S1 :: 1010 ends with 10.
mc :: The state register uses `<=`. What would `=` risk? :: Races between clocked blocks in the simulation :: A slower chip :: A larger file :: Nothing in any case :: Always use <= in clocked blocks.
num :: How many flip-flops has the design with the state code of the file (3 bits) and the registered output? :: 4 :: 0 :: :: 3 for the state and 1 for hit. Synthesis may remove the unused state bit. :: Count the bits that are set in clocked blocks.
""", fixes="""
FAIL with few errors, and 1011011 is wrong :: The overlap is missing: S3 with input 1 must go to S1.
All `hit` values are x :: A register has no reset value.
`hit` is one cycle too early :: Use the registered output of the starter, not an `assign`.
""", sol=f("seq_sol.v"), more="Write the same machine with one-hot states. Then make the pattern a parameter by using a 4-bit shift register, and compare the size of both.")

lab(4, "Measure a long wire", tool="ngspice", tested=TN, links=NG, files={"wire.sp": f("wire.sp")},
goal="Compare the hand estimate of a wire delay with a simulation, and see what a repeater does.",
hand=r"""
The driver has 500 Ω. The wire has 1 kΩ and 200 fF, and the load is 10 fF:
$ t=0.69R_d(C_w+C_L)+0.38R_wC_w+0.69R_wC_L""",
steps="""
1. Open `wire.sp`. The wire is cut into 10 parts of 100 Ω and 20 fF.
2. Compute the delay by hand first.
3. Run it. `tw` is the 50% delay to the end, and `tr` is the 10 to 90% rise time.
4. Look at the plot: the middle (w5) and the end (w10) have different shapes.
5. Make the driver 5 times stronger: `RD in w0 100`. Run again. Is the delay 5 times shorter?
6. Compute the delay of a wire with twice the length: 2 kΩ and 400 fF, with the original driver.
7. Compute the same length with one repeater in the middle. The repeater has 500 Ω, 10 fF at its input, and 20 ps of its own delay.""",
checks=r"""
num :: Your hand estimate for the original wire :: 155.4 :: 3 :: ps :: 72.5 + 76 + 6.9 = 155 ps. :: Add the three terms. kΩ × fF = ps.
num :: `tw` in the simulation :: 165.9 :: 3 :: ps :: The estimate is 6% too low. That is good for a hand formula. :: Use the original file.
num :: Hand estimate for twice the length (2 kΩ, 400 fF, no repeater) :: 459 :: 3 :: ps :: 141.5 + 304 + 13.8 = 459 ps: three times more than the short wire. :: Use the same formula.
num :: Hand estimate for twice the length with one repeater in the middle :: 331 :: 4 :: ps :: Two parts of 155.4 ps and 20 ps for the repeater. :: Two short wires in a row.
mc :: With the stronger driver, the delay fell only from 166 to 106 ps. Why not by 5 times? :: The RC delay of the wire itself :: The delay of the source :: The noise :: The supply drop :: 0.38·Rw·Cw = 76 ps.
""", fixes="""
`tw` is not found :: The time window is too short for a slow wire. Raise the stop time in `tran`.
The delay is much too large :: Check the units: `20f`, not `20p`.
""", more="Find the number of repeaters with the smallest total delay for 4 kΩ and 800 fF. Make a small table with 1, 2, 3, 4 and 5 parts.")

lab(5, "Read an SRAM cell without losing the data", tool="ngspice", tested=TN, links=NG, files={"sram_read.sp": f("sram_read.sp")},
goal="Measure how much the stored 0 rises when you read a 6T cell, and choose a safe size.",
hand=r"""
The cell ratio compares the driver with the access transistor (equal L):
$ CR=\frac{W_D}{W_A}
The file has \(W_D\) = 0.6 µm and \(W_A\) = 0.3 µm.""",
steps="""
1. Open the file. Find the two inverters, the two access transistors and the two bitlines.
2. Run it. The cell stores a 0 at q. `bump` is the highest voltage of q during the read, and `t100` is the time until the bitline has moved by 100 mV.
3. Change `WA=0.3u` to `0.6u`, then to `1.2u`. Note `bump` and `t100` each time.
4. Make a table with the cell ratio, the bump and the read time.
5. Which size is fast, and which is safe? Choose one and explain it.
6. Look at the plot of blb. Why does it stay high?""",
checks=r"""
num :: `bump` with WA = 0.3 µm (cell ratio 2) :: 0.247 :: 4 :: V :: Well below the switching point of the other inverter. :: Use the original file.
num :: `bump` with WA = 1.2 µm (cell ratio 0.5) :: 0.511 :: 4 :: V :: More than two times higher. Noise or mismatch could flip the cell. :: Change WA only.
num :: `t100` with WA = 0.3 µm :: 35.8 :: 4 :: ps :: The safe cell is slower. :: Use the original file.
num :: `t100` with WA = 1.2 µm :: 19.7 :: 4 :: ps :: Faster, but less stable. :: Change WA only.
mc :: Which order of strength lets the cell read **and** write safely? :: Driver > access > pull-up :: Access > driver > pull-up :: Pull-up > access > driver :: All equal :: Read needs a strong driver, write needs a weak pull-up.
""", fixes="""
q starts at a wrong value :: Keep the `.ic` line and the word `uic` in `tran`.
The bitline does not move :: The wordline must rise. Check VWL.
`bump` is very large at t = 0 :: The start needs a short time. The file measures only after 0.25 ns.
""", more="Write test: hold bl at 0 V while q stores a 1. Find the largest pull-up width WU at which the cell still flips.")

lab(6, "Write an 8-bit ALU that passes 4000 tests", tool="Icarus Verilog", time="75 min", tested=TV, links=EP, files={"alu.v (starter)": f("alu_start.v"), "alu_tb.v": f("alu_tb.v")},
goal="Finish the ALU. The testbench compares it with a reference for 4000 random inputs and tells you which operation is wrong.",
hand=r"""
Subtract with an adder: \(a-b=a+\overline b+1\). The carry is then 1 when there is **no** borrow. Signed overflow happens when a and b have different signs, and the result has not the sign of a.""",
steps="""
1. Run the starter with the testbench. Every operation is wrong, because `zero` is not finished.
2. Finish `zero` first. Now add and and must be ok.
3. Add or, xor and the two shifts.
4. Add subtract, with carry and overflow.
5. Add the signed comparison. Use `$signed(a) < $signed(b)`.
6. Read the first message for each operation. It shows the inputs, your output and the expected output.
7. Continue until you see PASS and a CODE.""",
checks=r"""
num :: The CODE printed by the testbench :: 73123 :: 0 :: :: All eight operations and all flags are right. :: Run until it prints PASS.
num :: 8'h50 − 8'h70: the result in decimal, unsigned :: 224 :: 0 :: :: 80 − 112 = −32, and 256 − 32 = 224 (hex E0). :: Keep 8 bits.
mc :: In this subtraction (8'h50 − 8'h70), the carry of this ALU is :: 0, because there is a borrow :: 1, because there is a borrow :: x :: always 1 :: a < b.
mc :: 8'h70 + 8'h20 gives 8'h90. What is `ovf`? :: 1, because two positive numbers give a negative one :: 0, because the carry is 0 :: 0, because 90 is positive :: x :: 112 + 32 = 144 is above 127.
mc :: Why does the block begin with `y = 0; carry = 0; ovf = 0;`? :: So that no latch is made :: To reset the flip-flops :: To slow it down :: Verilog needs three lines :: Default values.
""", fixes="""
Only the flags are wrong :: The result is right. Look at carry and ovf in the message.
Op 111 is wrong for some inputs :: Without `$signed`, the comparison is unsigned.
The carry of subtract is always wrong :: Use 9 bits: `{1'b0, a} + {1'b0, ~b} + 1`.
""", sol=f("alu_sol.v"), more="Add a multiply operation with a 16-bit result. Then run the synthesis of Lab 7 on both versions, and compare the number of cells.")

lab(7, "Find a hidden latch with synthesis", tool="Yosys", tested=TY, links=EP, files={"latch.v": f("latch.v"), "synth.ys": f("synth.ys")},
goal="Turn Verilog into gates, read the report, and repair a mistake that the simulation does not show.",
hand=r"""
Read `latch.v` before you run anything. It has an 8-bit counter and an 8-bit output register. How many flip-flops do you expect?""",
steps="""
1. Save both files in one folder. Run `yosys synth.ys`.
2. Go to the last table, "Number of cells". Count the cells that begin with `$_DFF`.
3. Find a cell with LATCH in its name. How many are there?
4. Search the text above for the word "Latch inferred". Which signal does it name?
5. Look at the `case` in the code. Which value of `mode` is missing?
6. Add one line that repairs it: `default: pattern = 8'h00;`
7. Run again. The latches must be gone. Compare the total number of cells.""",
checks=r"""
num :: Flip-flops in the first report :: 16 :: 0 :: :: 8 for the counter (with enable) and 8 for the output. :: Add the `_DFF_` and `_DFFE_` lines.
num :: Latches in the first report :: 8 :: 0 :: :: One for each bit of `pattern`. :: Look for `$_DLATCH_N_`.
num :: Latches after the repair :: 0 :: 0 :: :: Every value of `mode` now has an answer. :: Add the default line.
mc :: Which signal became a latch? :: `pattern` :: `count` :: `led` :: `mode` :: It keeps its old value for mode = 3.
mc :: Why did a simulation with modes 0, 1 and 2 not show the problem? :: The missing case was never used :: Yosys was not installed :: Latches do not simulate :: The clock was too slow :: Always test the missing cases too.
""", fixes="""
`Can't open input file` :: Start Yosys in the folder of the files.
The cell numbers differ a little from a friend's :: Other Yosys versions optimize in another way. Flip-flops and latches stay equal.
Zero flip-flops :: The top name in `synth -top` is wrong, or the outputs are not used.
""", more="Run your ALU of Lab 6 through the same script. Then add `show` at the end of the script to see a drawing of a small module.")

lab(8, "Catch every stuck-at fault", tool="Icarus Verilog", tested=TV, links=EP, files={"fault.v": f("fault.v")},
goal="Find a small set of test vectors that detects all 22 stuck-at faults of a circuit with six NAND gates.",
hand=r"""
The circuit has 11 nets:
$ N=2\times11=22\ \text{faults}
To find "net 2 stuck at 1", net 2 must be 0, and the change must reach an output.""",
steps="""
1. Run `fault.v`. Two vectors are already there. The program lists the faults that are not found.
2. Draw the circuit from the six `assign` lines. Nets 0 to 4 are the inputs a to e. Nets 9 and 10 are the outputs.
3. Take one fault of the list. Excite it, then make a path to an output. Write the vector (bits: e d c b a).
4. Add it with `apply(5'b.....);` and run again. One vector often finds many faults.
5. Continue until the coverage is 22 of 22.
6. Now try to use fewer vectors. Remove one, and look if the coverage stays.""",
checks=r"""
num :: How many faults do the two vectors 00000 and 11111 find? :: 13 :: 0 :: :: 13 of 22 = 59%. :: Run the original file.
num :: Coverage of your final set, in percent :: 100 :: 0 :: % :: All 22 faults. :: The list of faults must be empty.
num :: The smallest number of vectors that gives 100% :: 4 :: 0 :: :: For example 00000, 01010, 01110 and 10101. No set of three works. :: Look for vectors that find many faults at once.
mc :: A fault is at one input of a NAND gate. What do you need at the other input? :: 1 :: 0 :: The same value as the fault :: Nothing :: A 0 would fix the output at 1.
""", fixes="""
A vector finds nothing new :: The fault is excited, but another gate blocks it. Put 1 on the other NAND inputs of the path.
A compile error in the task :: Write `apply(5'b01010);` with a semicolon.
""", sol="""
  task vectors;
    begin
      apply(5'b00000);
      apply(5'b01010);
      apply(5'b01110);
      apply(5'b10101);
    end
  endtask""", more="Write an LFSR that makes the vectors. How many clocks does it need for 100% coverage?")

lab(9, "Final project: a UART transmitter", tool="Icarus Verilog + Yosys", time="4 to 6 hours", tested=TV, links=EP, files={"uart_tx.v (starter)": f("uart_start.v"), "uart_tb.v": f("uart_tb.v")}, project=True, m=6,
goal=r"""
Design a small, complete block that a real chip could use: it sends bytes on one wire.
| Specification | Value
| Format | 1 start bit (0), 8 data bits with the lowest bit first, 1 stop bit (1)
| Bit time | `DIV` clocks (a parameter, 16 in the test)
| Interface | `valid` and `ready`: a byte is taken when both are 1
| Line at rest | 1
| Style | one clock, an asynchronous active-low reset, no latches""",
hand=r"""
For a real clock of 50 MHz and 115200 baud:
$ DIV=\frac{f_{clk}}{\text{baud}}
Round to a whole number, and compute the error of the baud rate.""",
steps="""
1. Draw the frame of the byte 8'h53 on paper, with the time of each bit.
2. Draw the hardware: a clock counter, a bit counter and a shift register.
3. Write the code. Keep all registers in one or two clocked blocks.
4. Run the testbench until you see PASS. It has its own receiver and sends 40 bytes, some without a pause.
5. Look at one byte in GTKWave. Measure the start bit.
6. Run the synthesis script of Lab 7 on your design. There must be no latch.
7. Count the flip-flops by hand, and compare with the report.
8. Write one page: block diagram, waveform, number of cells, and what you would change.
9. Optional: put it on an FPGA board, or prepare it for Tiny Tapeout.""",
checks=r"""
num :: The CODE printed by the testbench :: 68652 :: 0 :: :: All 40 bytes were received correctly. :: Run until it prints PASS.
num :: DIV for 50 MHz and 115200 baud :: 434 :: 0 :: :: 50 000 000 / 115 200 = 434.03. The error is below 0.01%. :: Round to the nearest whole number.
num :: How long is one frame of 10 bits at 115200 baud? :: 86.8 :: 1 :: µs :: 10 / 115200 s. :: Ten bit times.
mc :: The receiver reads each bit in the middle. How large may the total error of the baud rate be, about? :: About 5% :: About 50% :: 0.001% :: There is no limit :: After 9.5 bits, the error must stay below half a bit.
""", fixes="""
FAIL: timeout after 0 bytes :: `ready` never gets 1, or tx never goes to 0.
Each byte is reversed :: Send the lowest bit first.
The first byte is right, the next ones are wrong :: Look at the change from the stop bit to the next start bit. Each bit needs exactly DIV clocks.
Received values are x :: You read `data` after the clock edge where it was taken. Save it in the shift register.
""", sol=f("uart_sol.v"), more="Write the receiver too, connect both in a loop, and send all 256 bytes.")
if __name__ == "__main__": write("dic", SETUP)
