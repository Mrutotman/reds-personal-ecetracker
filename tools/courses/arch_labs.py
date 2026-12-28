"""Labs of ECEN 362: Ripes and RARS (RISC-V assembly), Icarus Verilog, Yosys, GCC. Files: tools/labs/arch. Numbers measured with Ripes 2.2.6, RARS 1.6, Icarus Verilog 12 and GCC 13."""
from labkit import *
Z = ziplink("arch"); RIP = ("Ripes", "https://github.com/mortbopet/Ripes/releases"); RW = ("Ripes in the browser", "https://ripes.me/"); IV = ("Icarus Verilog for Windows", "https://bleyer.org/icarus/")
SETUP = r"""
In this course you program a processor, look inside it, and at the end you build one.

**Ripes** (labs 1, 2, 4, 5) shows a RISC-V processor with pipeline and caches while your program runs. Download it, or use the version in the browser. Open a file with File, Load Program, "Source file", type Assembly.

**RARS** (lab 7) is a RISC-V simulator with interrupts. It is one file, and needs Java. Start it with `java -jar rars1_6.jar`.

**Icarus Verilog** (labs 3, 6 and the project) simulates hardware. Ubuntu or WSL: `sudo apt install iverilog gtkwave yosys`. You can also use EDA Playground in the browser.

**Your own computer** (project): your processor gets memory, a screen and a keyboard, and runs C programs, also a 3D game. It needs Python 3, and Verilator for full speed: `sudo apt install verilator g++ make`.

**GCC** (lab 8): `sudo apt install build-essential` in Ubuntu or WSL.

The test in each file prints a **CODE** when your work is right. Type it into the page.
"""
lab(1, "One program, four processors", tool="Ripes", time="60 min", tested="Tested with Ripes 2.2.6", links=[Z, RIP, RW],
goal="Run the same program on four different processors, compare cycles and time, and see what one missing multiplier costs.",
hand=r"""
The loop in `dot.s` has 8 instructions and runs 32 times. Around it are 10 more instructions.
$ N&=10+32\times8
$ t&=N\cdot CPI/f
Compute N, and the time on a single-cycle processor (CPI = 1) with 200 MHz.""",
steps="""
1. Do the calculation by hand.
2. Ripes: load `dot.s`. Click the chip icon, and select "Single-cycle processor" (RV32, extension M on).
3. Run it (the double arrow). Read "Execution info": cycles, retired instructions, CPI. The console shows the sum 611.
4. Do the same with "5-stage processor", "5-stage processor w/o forwarding", and the 6-stage dual-issue processor. Make a table.
5. The clock is not the same: assume 200 MHz for the single-cycle processor, and 800 MHz for the others. Compute the four times.
6. Open the pipeline diagram (table icon) for the 5-stage processor. Find one stall and one flush in the loop.
7. Load `dot_soft.s`: here a function multiplies with shift and add. Compare the cycles on the 5-stage processor.
8. Which part of the time of `dot_soft.s` disappears with a hardware multiplier? Check it with Amdahl's law.""",
checks=r"""
num :: Instructions of `dot.s` :: 266 :: 0 ::  :: 10 + 256. :: "Instrs. retired".
num :: Cycles on the 5-stage processor :: 368 :: 0.6 ::  :: One stall and one taken branch in each loop. :: Execution info.
num :: Its CPI :: 1.38 :: 1 ::  :: 368/266. :: Cycles for each instruction.
num :: Speedup in time: 5-stage with 800 MHz against single-cycle with 200 MHz :: 2.89 :: 2 ::  :: 1.33 µs/0.46 µs. The clock is 4 times faster, but the CPI is worse. :: 266/200 against 368/800.
num :: Cycles of the 5-stage processor without forwarding :: 532 :: 0.6 ::  :: It waits until the result is in the register. :: Select the other processor.
num :: How many times more cycles does `dot_soft.s` need (5-stage)? :: 29.1 :: 2 ::  :: 10697/368. :: Divide.
num :: Part of the time that the hardware multiplier removes :: 96.6 :: 1 :: % :: 1 − 368/10697. :: What is left, is 3.4%.
mc :: The dual-issue processor can start two instructions in each clock. Why is it hardly faster here? :: Most instructions need the result of the one before, and there is only one path to memory :: Its clock is slower :: It has no registers :: Ripes counts wrong :: Dependencies.
""", fixes="""
"Unknown opcode mul" :: Switch on the extension M in the processor window.
The program ends with an error at the last line :: Load the file again: the last lines must be `li a7, 10` and `ecall`.
""", sol="Cycles for dot.s: single-cycle 266, 5-stage 368, without forwarding 532, dual-issue 367.\nCycles for dot_soft.s: 6675, 10697, 14925, 11554.", more="Compile a small C program with Ripes (it needs a RISC-V GCC), and compare -O0 with -O2.")

lab(2, "Write RISC-V assembly", tool="Ripes", time="90 min", tested="Tested with Ripes 2.2.6 and RARS 1.6", links=[Z, RIP, RW],
goal="Write three functions: the maximum of an array, the length of a text, and a factorial that calls itself. The test checks the results, and also your stack.",
hand=r"""
The function `fact` is called with n = 10. Each call saves `ra` and `s0` in a frame of 16 bytes.
$ depth=(n+1)\ calls
The last call (n = 0) returns at once and needs no frame. How many bytes of stack does fact(10) use?""",
steps="""
1. Write the three functions in C or in simple words first.
2. Open `func.s` in Ripes. Change only the part "your work".
3. `max`: load words with `lw`, compare with `ble` or `bge` (signed).
4. `len`: load bytes with `lbu`, stop at zero.
5. `fact`: if n = 0, return 1. Else save `ra` and `s0` on the stack, call `fact` with n − 1, multiply, restore both.
6. Run. The console says how many of the 9 tests are right.
7. Use single steps in `fact`, and look at `sp`, `ra` and the stack in the Memory tab.
8. Set a breakpoint at the last `ret`, and note the smallest value of `sp`. Is your calculation right?""",
checks=r"""
num :: The CODE :: 4172 :: 0 ::  :: All 9 tests. :: "tests passed: 9".
num :: Stack for fact(10) :: 160 :: 0 :: bytes :: 10 · 16. :: One frame for n = 10 to 1.
mc :: Your `fact` never comes back. What did you forget? :: To save ra: the inner call overwrites it :: To load the text :: To clear t0 :: To use M :: `call` writes ra.
mc :: The result is right, but test 8 fails. What is wrong? :: You changed s0 or s1 and did not restore it :: The array is too long :: The console is full :: The text has no zero :: Saved registers belong to the caller.
mc :: You use `lw` instead of `lbu` in `len`. What happens? :: It reads four letters at once, and the address is not a multiple of four in most steps :: Nothing :: It is four times faster and right :: The text becomes longer :: One letter = one byte.
""", fixes="""
The program jumps to a strange address :: `ra` or `sp` has a wrong value at `ret`. The stack must go up by the same number as down.
max gives −3 for the wrong list :: Use the signed compare, and start with the first number, not with 0.
""", sol="See solutions in the repository: tools/labs/arch/solutions/func.s\n\nfact:\n    bnez a0, fact1\n    li   a0, 1\n    ret\nfact1:\n    addi sp, sp, -16\n    sw   ra, 12(sp)\n    sw   s0, 8(sp)\n    mv   s0, a0\n    addi a0, a0, -1\n    call fact\n    mul  a0, a0, s0\n    lw   s0, 8(sp)\n    lw   ra, 12(sp)\n    addi sp, sp, 16\n    ret", more="Write `fact` with a loop, and compare the cycles.")

lab(3, "Design an ALU and a multiplier", tool="Icarus Verilog", time="90 min", tested="Tested with Icarus Verilog 12", links=[Z, IV, ("EDA Playground", "https://www.edaplayground.com/")],
goal="Describe the arithmetic unit of a RISC-V processor in Verilog, and a multiplier that needs one clock for each bit. A test bench tries more than 3000 cases.",
hand=r"""
Compute by hand with 32 bits:
$ \mathtt{80000000_{16}}>>>4\quad(\text{with sign})
Is 80000000 (hex) smaller than 1? Answer for signed and for unsigned numbers. How many clocks does a multiplier with one bit in each clock need for 32 × 32 bits?""",
steps="""
1. Open `alu.v`. Two signals and nine operations are missing.
2. `lt` compares signed numbers: `$signed(a) < $signed(b)`. `ltu` compares without a sign.
3. The shifts use only the five low bits of b. For the shift with sign, use `>>>` with `$signed`.
4. Draw the multiplier: a 64-bit register p with b in the low half. In each clock: if p[0] = 1, add a to the high half. Then shift everything right by one. Keep the carry!
5. Write `mul` with `start`, a counter and `done`.
6. `iverilog -o t alu.v alu_tb.v` and `vvp t`. Correct the parts one after the other.
7. Look at the waves: add `$dumpfile("a.vcd"); $dumpvars;` to the test bench, and open the file in GTKWave.
8. `yosys -p "read_verilog alu.v; synth -top alu; stat"`: how many cells does it have? Now replace all shifts by zero, and compare.""",
checks=r"""
num :: The CODE :: 5208 :: 0 ::  :: 10 operations and the multiplier. :: vvp t.
mc :: 80000000 (hex), shifted right by 4 with sign :: F8000000 :: 08000000 :: 80000000 :: 00000008 :: The sign bit is copied.
num :: Clocks for the 32 steps of the multiplier :: 32 :: 0 ::  :: One bit of b in each. :: The test shows 33, because of the start clock.
mc :: `slt` of 80000000 and 1 gives 1, `sltu` gives 0. Why? :: As a signed number, 80000000 is the smallest one. Without a sign, it is very large :: The ALU is wrong :: Both must give 1 :: The shift is missing :: Same bits, other meaning.
mc :: FFFFFFFF × FFFFFFFF is wrong, all small numbers are right. What is the reason? :: The carry of the addition is lost: the sum needs 33 bits :: Too many clocks :: b has a sign :: The counter is too short :: Add with {1'b0, ...}.
""", fixes="""
The result is xxxxxxxx :: A register has no start value, or a case is missing.
sra gives the same as srl :: `$signed(a) >>> b[4:0]` must stand alone. In a mixed expression, Verilog drops the sign.
The simulation never ends :: `done` never becomes 1.
""", sol="wire [32:0] s = {1'b0, p[63:32]} + (p[0] ? {1'b0, m} : 33'b0);\nalways @(posedge clk)\n  if (start) begin m <= a; p <= {32'b0, b}; n <= 32; done <= 0; end\n  else if (n != 0) begin p <= {s, p[31:1]}; n <= n - 1; done <= (n == 1); end", more="Make the multiplier faster: two bits in each clock (radix 4).")

lab(4, "Remove the stalls", tool="Ripes", time="60 min", tested="Tested with Ripes 2.2.6", links=[Z, RIP, RW],
goal="Change the order of a loop and unroll it, until the five-stage pipeline needs 30% fewer cycles for the same result.",
hand=r"""
The loop in `axpy.s` has 9 instructions. A load followed at once by an instruction that needs the value costs 1 cycle. A taken branch costs 2 cycles.
$ cycles_{loop}=9+2\times1+2
Compute the cycles for 32 rounds. Which two pairs of lines cause the stalls?""",
steps="""
1. Find the two load-use pairs on paper.
2. Ripes with the 5-stage processor: load `axpy.s`, and run. Note the cycles, and the result 59580.
3. Open the pipeline diagram. Mark the stalls and the flushed instructions.
4. **First goal:** change only the order of the lines. The result must stay the same, and the program must need 660 cycles or less.
5. **Second goal:** unroll the loop: four elements in each round, with other registers and the offsets 0, 4, 8, 12. Reach 520 cycles or less.
6. Why does unrolling help? Count the instructions and the taken branches before and after.
7. Run your program on the processor without forwarding. Is your order still good there?""",
checks=r"""
num :: Cycles of the original program :: 723 :: 0.5 ::  :: 5-stage processor. :: Execution info.
rng :: Your cycles after the new order :: 600 :: 660 ::  :: 64 stalls less: 659. :: Put something useful between `lw` and the instruction that uses it.
rng :: Your cycles after unrolling :: 380 :: 520 ::  :: Our solution needs 515. :: All loads first, then mul, add, sw.
num :: Stalls that the new order removes :: 64 :: 0 ::  :: 2 in each of 32 rounds. :: 723 − 659.
mc :: Which hazard can forwarding not remove? :: A load followed at once by its use: the value comes from memory one cycle too late :: add after add :: sub after add :: Two stores :: Load-use.
mc :: What is the price of unrolling? :: A longer program: more instruction memory and cache, and code for the rest :: A slower clock :: More data memory :: Wrong results :: Think of 34 elements.
""", fixes="""
The result is not 59580 :: You moved a line over another one that it needs. Check the offsets when you move `addi s1`.
Unrolled, but not faster :: The loads still stand directly before their use.
""", sol="loop:\n    lw   t0, 0(s0)\n    lw   t1, 0(s1)\n    mul  t0, t0, s3\n    addi s0, s0, 4\n    add  t1, t1, t0\n    sw   t1, 0(s1)\n    addi s1, s1, 4\n    addi s2, s2, -1\n    bnez s2, loop\n\nUnrolled: see tools/labs/arch/solutions/axpy4.s in the repository.", more="Try the dual-issue processor. In which order can it start two instructions together?")

lab(5, "Watch a cache work", tool="Ripes", time="75 min", tested="Tested in the Ripes 2.2.6 window. The results for 2 ways, 256 lines and 8 words are computed", links=[Z, RIP],
goal="Predict the hit rate of three programs, and measure it in the cache window. Then repair the bad cases: once in the program, once in the cache.",
hand=r"""
The data cache has 32 lines with 4 words (16 bytes) each. The matrix has 32 × 32 words.
$ size=32\times16
$ hit\ rate_{rows}=\frac{4-1}{4}
Compute the size. In a walk along a column, the address grows by 128 bytes. After how many steps do you come back to the same line?""",
steps="""
1. Predict the hit rate for rows and for columns.
2. Ripes, 5-stage processor: load `rows.s`. Open the Cache tab, L1 Data Cache: 2^5 lines, 2^0 ways, 2^2 words. Run with the double arrow.
3. Note hit rate, hits and misses.
4. Change `rows.s`: go through the matrix column after column (exchange the two loops). Run again.
5. How many lines must the cache have so that the columns are good again? Try 2^8 lines.
6. Load `twins.s`: two vectors with a distance of exactly 512 bytes. Explain the result with index and tag.
7. Now use 2^4 lines and 2^1 ways: the same size, but two places for each index. What changes?
8. Take 8 words in a line (2^3) for `rows.s`. Compute first, then measure.""",
checks=r"""
num :: Size of the data in the cache :: 512 :: 0 :: bytes :: 32 · 16. :: Without tags.
num :: Hits for the rows :: 768 :: 0 ::  :: 1024 · 0.75. :: Cache tab, Hits.
num :: Hit rate for the columns :: 0 :: 0 ::  :: Each line is thrown out before you come back. :: After 4 steps, the index is the same again, and only 4 of 32 lines take 8 rows each.
num :: Hit rate for the columns with 256 lines :: 0.75 :: 0.5 ::  :: Now the whole matrix fits: 4 KiB. :: 256 · 16 bytes.
num :: Hit rate of `twins.s`, direct mapped :: 0 :: 0 ::  :: Both vectors want the same line, in turns. :: Same index, other tag.
num :: Hit rate of `twins.s` with 16 lines and 2 ways :: 0.75 :: 0.5 ::  :: Both lines can stay. :: Same size, but no more conflict.
num :: Hit rate for the rows with 8 words in a line :: 0.875 :: 0.5 ::  :: 7 of 8. :: One miss, seven hits.
mc :: The program reads a large picture column by column and is slow. What is the cheapest repair? :: Exchange the loops :: Buy a processor with more cache :: More clock :: More threads :: Free of charge.
""", fixes="""
The hit rate stays at 0 with rows :: You look at the instruction cache, or the run has not finished.
Your numbers are a little different :: Another `lw` or `sw` in your loop is counted too. Keep counters in registers.
""", sol="Columns: the outer loop counts j, the inner loop counts i. The address stays m + 128*i + 4*j.\nrows 768 of 1024, columns 0 of 1024, twins 0 of 256.", more="Transpose a 32 × 32 matrix in blocks of 4 × 4, and find the best block size.")

lab(6, "Build a page table walker", tool="Icarus Verilog", time="90 min", tested="Tested with Icarus Verilog 12", links=[Z, IV],
goal="Describe the part of the MMU that reads page tables: a state machine that translates a virtual address of RISC-V Sv32, and reports page faults.",
hand=r"""
Virtual address 0x00403004, root table at page 0x80.
$ VPN_1&=va[31:22]
$ VPN_0&=va[21:12]
Compute both numbers and the offset. Then the address of the first entry: root page · 4096 + 4 · VPN₁.""",
steps="""
1. Do the calculation by hand.
2. Draw the states: IDLE, WAIT1, READ1, WAIT0, READ0. The memory needs one clock.
3. Level 1: an entry is bad if V = 0, or if W = 1 and R = 0.
4. If R or X is set, the entry is a leaf: a large page with 4 MiB. Its PPN0 must be zero. The offset has 22 bits.
5. If not, it points to the table of level 0. Read the second entry there.
6. Level 0: the entry must be good **and** a leaf. A write needs W = 1.
7. `iverilog -o t ptw.v ptw_tb.v` and `vvp t`. The test has 13 addresses, and also counts how often you read the memory.
8. How many clocks does one translation need? Why does each processor have a TLB?""",
checks=r"""
num :: The CODE :: 6934 :: 0 ::  :: All 13 addresses. :: vvp t.
num :: VPN₁ of 0x00403004 :: 1 :: 0 ::  :: Bits 31 to 22. :: 0x00400000 is one step.
num :: VPN₀ of 0x00403004 :: 3 :: 0 ::  :: Bits 21 to 12. :: The digit 3.
num :: Last three hexadecimal digits of the address of the first entry (write as a decimal number) :: 4 :: 0 ::  :: 0x80004. :: 4 · 1.
num :: Memory reads for a normal page :: 2 :: 0 ::  :: Level 1 and level 0. :: The large page needs one.
num :: A TLB hits in 99% of the cases. A miss costs 40 cycles. Average extra cost :: 0.4 :: 1 :: cycles :: 0.01 · 40. :: Without TLB: 40 each time.
mc :: A program writes to a page with W = 0 after `fork`. Is this always an error? :: No. The operating system can use the fault to copy the page now (copy on write) :: Yes, the program ends :: Yes, the memory is broken :: No, the write works :: Faults are also a tool.
""", fixes="""
The walker reads xxxxxxxx :: You take `rdata` one clock too early. READ1 comes after WAIT1.
"large page, not aligned" is wrong :: Check rdata[19:10] != 0.
"pointer in level 0" is wrong :: In level 0, an entry without R and X is a fault.
""", sol="READ1:\n  if (bad) begin fault <= 1; done <= 1; st <= IDLE; end\n  else if (leaf) begin\n    fault <= deny | (rdata[19:10] != 0); pa <= {rdata[31:20], va[21:0]}; done <= 1; st <= IDLE;\n  end else begin addr <= {rdata[31:10], va[21:12], 2'b00}; req <= 1; st <= WAIT0; end\nREAD0: begin fault <= bad | !leaf | deny; pa <= {rdata[31:10], va[11:0]}; done <= 1; st <= IDLE; end\n\nwith  bad = !v | (!r & w),  leaf = r | x,  deny = write & !w", more="Put a TLB with 4 entries in front of the walker, and count the reads again.")

lab(7, "An interrupt handler for a serial port", tool="RARS", time="90 min", tested="Tested with RARS 1.6", links=[Z, ("RARS", "https://github.com/TheThirdOne/rars/releases")],
goal="Write the interrupt handler and the ring buffer that stand in almost every microcontroller program.",
hand=r"""
A serial port with 115,200 bit/s sends 10 bits for each byte.
$ t_{byte}=\frac{10}{115\,200}
Compute the time between two bytes. The ring buffer has 8 places, but one stays free. How long may the main program do something else?""",
steps="""
1. Open `uart.s` in RARS. Read `send`: it writes a byte into `rxdata`, and starts an interrupt.
2. Which registers may the handler change? None. Write the saving first: `csrw t0, uscratch`, then `t0` can hold the address of `save`.
3. Take the byte, and write it to `buf[head]`. New head = (head + 1) and 7.
4. If the new head is equal to tail, the buffer is full: count in `lost`, and keep the old bytes.
5. Restore all registers. The last line is `uret`.
6. Write `get`: −1 if head = tail. Else take the byte at tail, and move tail.
7. Assemble and run. There are 7 tests.
8. Set a breakpoint in the handler, and look at the registers `uepc` and `ucause` (tab "Control and Status").
9. Compare with your microcontroller: which part does `IRAM_ATTR` or `ISR()` do for you?""",
checks=r"""
num :: The CODE :: 8261 :: 0 ::  :: All 7 tests. :: Run I/O tab.
num :: Time between two bytes :: 86.8 :: 1 :: µs :: 10/115200. :: Start, 8 data, stop.
num :: Longest pause of the main program without a loss (7 bytes) :: 608 :: 1.5 :: µs :: 7 · 86.8. :: The eighth byte is lost.
mc :: Test 3 fails, all others are right. What is the reason? :: The handler changes a register of the main program :: The buffer is too small :: The byte is wrong :: The interrupt is off :: Such errors come "sometimes" in a real product.
mc :: Why does only the handler change head, and only the main program change tail? :: Then they never write the same variable, and no lock is needed :: It saves memory :: RISC-V requires it :: It is faster to read :: One writer for each variable.
mc :: The program hangs after the first byte. What did you forget? :: To clear the interrupt bit: the handler starts again and again :: To write tail :: The text :: The stack :: `csrci uip, 1`.
""", fixes="""
"Error: unhandled exception" :: The handler itself has an error, for example a wrong address. Use single steps.
The values in `buf` are at wrong places :: Use `sb` and `lbu`, one byte for each place.
""", sol="See tools/labs/arch/solutions/uart.s in the repository.", more="Write the other direction: `put` fills a buffer, and the interrupt \"transmitter empty\" sends it.")

lab(8, "Four threads, one counter", tool="GCC (C, pthreads)", time="60 min", tested="Tested with GCC 13 on Linux, 2 cores", links=[Z],
goal="See a race condition on your own computer, repair it with a lock, and then make it fast.",
hand=r"""
A program needs 8 s. 90% can run in parallel.
$ S=\frac{1}{(1-p)+p/n}
Compute the speedup with 4 cores, and with any number of cores.""",
steps="""
1. `gcc -O2 -pthread sum.c -o sum` and `./sum`. The program counts large numbers in an array of 40 million bytes.
2. Run it five times. The line "race" shows another result each time. Explain it with load, add and store.
3. The line "lock" is right. How much slower is it than one thread?
4. Change `good`: each thread counts alone in a local variable, and adds it once at the end, with the lock.
5. Run again. You need the right result, and 5 times the speed of the lock.
6. The line "neighbors" uses four counters side by side in one cache line. Give each counter its own line: add `char pad[56];`. What changes on your computer?
7. Change T to 1, 2, 4, 8, and draw the speed of `good` over the number of threads. Where does it end, and why?
8. `gcc -O2 -pthread -fsanitize=thread sum.c`: the tool finds the race for you. Use a smaller N.""",
checks=r"""
num :: The CODE :: 3356 :: 0 ::  :: Right and fast. :: Printed at the end.
num :: Right result of the count :: 24373274 :: 0 ::  :: The first line of the output. :: All threads together must give this.
num :: Speedup with 4 cores, p = 0.9 :: 3.08 :: 1 ::  :: 1/(0.1 + 0.225). :: Amdahl.
num :: Largest possible speedup, p = 0.9 :: 10 :: 1 ::  :: 1/0.1. :: Without end of cores.
mc :: Why does `total++` lose counts? :: It has three steps: load, add, store. Two threads can load the same old value :: The variable is too short :: The array is wrong :: The cores have other clocks :: Not atomic.
mc :: Each thread has its own counter, but the counters are neighbors in memory. Why can this be slow? :: They are in the same cache line, and the line moves from core to core :: The lock is missing :: The counters are wrong :: Memory has one port :: False sharing.
""", fixes="""
"race" gives the right result :: You have one core only, or the work is too small. Make N larger.
"undefined reference to pthread_create" :: Add -pthread.
The result of `good` is too large :: `total` is added inside the loop and again at the end.
""", sol="static void *good(void *p) {\n  long id = (long)p, n = 0;\n  for (long i = from(id); i < from(id + 1); i++) if (data[i] > 99) n++;\n  pthread_mutex_lock(&mu); total += n; pthread_mutex_unlock(&mu);\n  return 0;\n}", more="Write the same with OpenMP in one line: `#pragma omp parallel for reduction(+:n)`.")

lab(9, "Final project: build your own RISC-V processor", m=8, project=True, tool="Icarus Verilog, Verilator, Yosys", time="8 to 12 hours", tested="Tested with Icarus Verilog 12, Verilator 5.020, Yosys 0.33 and nextpnr 0.6. The right results come from RARS 1.6. The FPGA file was simulated after synthesis, but not loaded into a real board", links=[Z, IV, ("RISC-V manual", "https://riscv.org/specifications/ratified/")],
goal="""Build a processor in Verilog that runs real RISC-V programs: all RV32I instructions for calculation, memory and jumps, one in each clock. Use your own ALU from Lab 3. Then pass the official tests, play a 3D game on your processor, and fit it into a real FPGA.

| Program | It needs
| 1 registers | addi, add, shifts, compare, then lui and sw
| 2 memory | lw, lh, lb, lhu, lbu, sw, sh, sb, auipc
| 3 sort | branches
| 4 recursion | jal, jalr, stack
| 5 CRC-32 | all together""",
hand=r"""
Draw the datapath first: PC, instruction memory, registers, ALU, data memory, and the multiplexers between them. Then make this table for each type of instruction: which input does the ALU get, what goes to the register, what is the next PC?

Decode by hand: `0xff9ff06f`. Which instruction is it, and how far does it jump?""",
steps="""
1. Draw the datapath, and fill the table.
2. Put your finished `alu.v` into the folder. Start: `iverilog -o t cpu.v alu.v cpu_tb.v`, then `vvp t`. The warnings about "Not enough words" are normal.
3. Write the four other immediate values. Compare them with the pictures in the RISC-V manual.
4. **Program 1:** `lui`, `sw`, and the correction for `srai`. Now you see the first "ok".
5. **Program 2:** loads and stores for bytes and half words. Shift the data by 8 · address[1:0], and set `we`.
6. **Program 3:** six branches with only three comparisons: the lowest bit of funct3 turns the answer around.
7. **Program 4:** `jal` and `jalr` write pc + 4.
8. **Program 5:** `auipc`, and all together.
9. If something is wrong: `vvp t +wave=3` writes `cpu.vcd`. Open it in GTKWave, and compare the PC with single steps in RARS.
10. **Official tests:** `python3 official/run.py`. These 41 programs come from RISC-V International. They find errors that the five programs do not see. A second CODE comes when all are right.
11. **Your computer:** `python3 computer/computer.py`, then open http://localhost:8393/. Your processor draws a picture. Then press "Maze", and walk with the arrows. Put the clock to 5 Hz, and read the instructions one by one.
12. How many instructions does one picture of the maze need? How many pictures can your processor make at 10 MHz?
13. **Your own program in C:** take `computer/src/hello.c` as an example, and start `python3 computer/computer.py my.c`.
14. Synthesis: `yosys -p "read_verilog cpu.v alu.v; synth -flatten -top cpu; stat"`. How many flip-flops do you have, and where are they?
15. **A real chip:** `sh fpga/build.sh` fits your processor into an iCE40-HX8K. Read the number of logic cells and the largest clock, and open `chip.svg`: which part needs the most place?
16. Write one page: datapath, results, number of cells, and what you would change for a pipeline.""",
checks=r"""
num :: The CODE :: 7490 :: 0 ::  :: All 5 programs. :: vvp t.
num :: How far does `0xff9ff06f` jump? (bytes, with sign) :: -8 :: 0 ::  :: jal x0, −8. :: The immediate bits are mixed: 20, 10 to 1, 11, 19 to 12.
num :: Instructions of program 4 (recursion) :: 4648 :: 0.1 ::  :: One in each clock. :: The test bench shows it.
num :: Result of the CRC-32 program, first two hexadecimal digits as a decimal number :: 203 :: 0 ::  :: CBF43926: the known check value. :: CB = 12 · 16 + 11.
rng :: Flip-flops in Yosys (all `DFF` cells together) :: 1020 :: 1090 ::  :: 32 · 32 for the registers and 32 for the PC. A few can disappear. :: Our design has 1055.
mc :: Why can this processor not have a high clock? :: One clock must be long enough for the longest way: instruction memory, registers, ALU, data memory, register :: It has too many registers :: Verilog is slow :: The ALU has no carry :: This is the reason for the pipeline.
num :: The CODE of the official tests :: 3940 :: 0 ::  :: 41 of 41. :: python3 official/run.py.
rng :: Instructions for one picture of the maze, at the start, in thousands :: 330 :: 430 ::  :: About 370,000. :: The text output shows it after 100 pictures. Do not move.
num :: The picture of "hello" needs 177.8 million instructions. How long does this take on a real chip with 1.5 million instructions each second? :: 118.5 :: 2 :: s :: 177.8/1.5. :: Two minutes: now you know why processors have caches, pipelines and multipliers.
rng :: Logic cells of your processor in the iCE40-HX8K (ICESTORM_LC, with memory control) :: 3000 :: 5500 ::  :: Our design needs 3907 of 7680. :: The end of build.sh.
mc :: Look at `chip.svg`. Which part needs the most logic cells? :: The registers and the multiplexers that read them :: The adder of the ALU :: The program counter :: The LEDs :: 32 registers with 32 bits, and two of them are read at the same time.
""", fixes="""
Program 1 gives a result, but a wrong one :: Compare each register with RARS. Often: `srai`, or a write to x0.
No result, and the PC runs away :: A jump or a branch is missing, or an immediate has a wrong sign.
Program 2 is wrong :: `lb` and `lh` must copy the sign. `sb` must move the data to the right byte.
"FAIL case 5" in the official tests :: Open the source of this test on GitHub, and look for the test case with this number: it shows the instruction, the two values and the right result.
The screen of the computer stays black :: First make all official tests right. The programs use every instruction.
The result has x :: A register was read before it was written. Set all registers to 0 at reset.
""", sol="Open only after your own try: tools/labs/arch/solutions/cpu.v in the repository. The idea of the branches:\n\nwire take = (f3[2:1] == 2'b00 ? a == b : f3[2:1] == 2'b10 ? lt : ltu) ^ f3[0];", more="Load `fpga/top.bin` into an iCE40-HX8K board: a running light means that the CRC-32 is right. Or cut the processor into two pipeline stages, and compare the largest clock.")
if __name__ == "__main__": write("arch", SETUP); pack("arch")
