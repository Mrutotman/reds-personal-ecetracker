from dic_core import *

c.module(5, "Memory arrays", "Memory", "Open CMOS VLSI notes", r"""
Explain read and write of an SRAM cell
Size the cell for a safe read and a safe write
Compute array size, decoders and access time
Write a memory and a FIFO in Verilog
""", r"""
Bits of a memory :: B=2^{A}\times D
Row and column address :: A=A_{row}+A_{col}
Cell ratio :: CR=\frac{(W/L)_{driver}}{(W/L)_{access}}
Pull-up ratio :: PR=\frac{(W/L)_{pullup}}{(W/L)_{access}}
Bitline swing time :: t=\frac{C_{BL}\,\Delta V}{I_{read}}
Charge sharing in DRAM :: \Delta V=\frac{C_S}{C_S+C_{BL}}\left(V_S-\frac{V_{DD}}{2}\right)
Bandwidth :: BW=\text{width}\times f\times\text{transfers in a cycle}
FIFO depth :: N\ge\text{burst}\left(1-\frac{f_{read}}{f_{write}}\right)
""", r"""
# 5.1 Memory types
| Type | Cell | Keeps data without power | Use
| SRAM | 6 transistors | no | cache, registers
| DRAM | 1 transistor + 1 capacitor | no, needs **refresh** | main memory
| Flash | 1 floating-gate transistor | yes | storage, firmware
| ROM | fixed pattern | yes | constants
| Register file | flip-flops | no | small, many ports
!array | Memory array with row decoder and column multiplexer. | 500
@Bits of a memory
where: A = number of address bits ; D = bits in one word
@Row and column address
A square array is best, because long wordlines and bitlines are slow.

# 5.2 The 6T SRAM cell
!sram | Six-transistor SRAM cell. | 480
**Read:** charge both bitlines to V_DD, then open the wordline. The side with the 0 pulls its bitline down. A **sense amplifier** sees a small difference (about 100 mV).
**Read stability:** the node with the 0 rises a little during the read. It must stay below the switching point of the other inverter. So the driver must be **stronger** than the access transistor.
@Cell ratio
| Access W in the lab (driver 0.6 µm) | Cell ratio | Bump
| 0.3 µm | 2 | 0.25 V
| 0.6 µm | 1 | 0.37 V
| 1.2 µm | 0.5 | 0.51 V
**Write:** one bitline goes to 0 and must win against the pull-up PMOS. So the access transistor must be **stronger** than the pull-up.
@Pull-up ratio
Order of strength: **driver > access > pull-up**.
@Bitline swing time
where: C_{BL} = bitline capacitance ; I_{read} = cell current

# 5.3 DRAM
@Charge sharing in DRAM
where: C_S = storage capacitor ; C_{BL} = bitline capacitance ; V_S = stored voltage, 0 or V_DD
The read destroys the data, so it is written back. Leakage empties the capacitor, so each row is refreshed, usually every 64 ms.

# 5.4 Memory in Verilog
```
reg [7:0] mem [0:255];           // 256 words of 8 bits
always @(posedge clk) begin
  if (we) mem[addr] <= din;
  dout <= mem[addr];             // synchronous read
end
```
A synchronous read lets an FPGA use its **block RAM**. For a chip, a **memory compiler** makes a hard macro (OpenRAM is a free one).
@Bandwidth
A **FIFO** needs a write pointer, a read pointer and flags. With one extra pointer bit:
- **empty:** both pointers are equal
- **full:** only the extra bit is different
@FIFO depth

tip: Do it like this
- Driver > access > pull-up.
- Row and column of nearly equal size.
- Read and write at the same address: decide what comes out.

trap:
- An asynchronous read when you want block RAM.
- Full and empty both tested with equal pointers.
- 1 K of memory is 1024, not 1000.
""", r"""
How many transistors has the common SRAM cell? :: 6 :: 1 :: 2 :: 12 :: Two inverters and two access transistors.
Which memory needs refresh? :: DRAM :: SRAM :: Flash :: ROM :: The capacitor leaks.
Which memory keeps its data without power? :: Flash :: SRAM :: DRAM :: A register file :: Floating gate.
During an SRAM read, the stored 0 rises to 0.6 V. What is the danger? :: The cell may flip :: The bitline gets too fast :: The refresh stops :: The wordline opens :: Read upset.
How do you make the read safer? :: A stronger driver compared with the access transistor :: A stronger access transistor :: A stronger pull-up only :: A lower VDD :: Cell ratio.
A write fails: the old 1 stays. What do you change? :: Weaker pull-up or stronger access transistor :: Stronger pull-up :: Weaker access transistor :: Larger bitline capacitance :: Pull-up ratio.
Which order of strength is right in a 6T cell? :: Driver > access > pull-up :: Pull-up > access > driver :: Access > driver > pull-up :: All equal :: Read and write both work.
Why do sense amplifiers exist? :: To read a small bitline difference early :: To write faster :: To refresh :: To decode the address :: Speed and power.
A 1 Mbit memory is built as one long row. What is wrong? :: The wordline is very slow :: It has no decoder :: It cannot store zeros :: Nothing :: Use a nearly square array.
What does the row decoder do? :: Turns on one wordline :: Selects the bits of a word :: Amplifies the bitline :: Writes the data :: One of 2^A.
What does the column multiplexer do? :: Selects the bitlines of the wanted word :: Turns on the wordline :: Refreshes a row :: Makes the clock :: Shares sense amplifiers.
A memory has 10 address bits and 16 data bits. How many bits does it store? :: 16,384 :: 160 :: 10,240 :: 1,024 :: 1024 · 16.
Which Verilog line declares 512 words of 32 bits? :: `reg [31:0] mem [0:511];` :: `reg [511:0] mem [0:31];` :: `reg mem [31:0];` :: `wire [32] mem;` :: Word first, then the range.
Your FPGA tool builds the memory from thousands of flip-flops. What is the usual reason? :: The read is not registered (asynchronous) :: The clock is too fast :: The words are too narrow :: The file has comments :: Block RAM needs a clocked read.
A FIFO has 8 places. How many pointer bits do you use for simple full and empty flags? :: 4 :: 3 :: 8 :: 2 :: One extra bit.
In a FIFO, both pointers are equal, with the extra bit too. The FIFO is :: empty :: full :: half full :: broken :: Same position, same lap.
Why do asynchronous FIFOs use Gray-code pointers? :: Only one bit changes at a time :: They are shorter :: They are faster to add :: They save power only :: Safe across clocks.
What is the free memory compiler for open PDKs? :: OpenRAM :: Packet Tracer :: GTKWave :: Verilator :: Layout, netlist and timing.
A DRAM read is destructive. What must follow? :: Write the data back :: Erase the row :: Change VDD :: Reset the chip :: Restore.
A cell with more access strength reads faster, but :: the read bump gets larger :: the write gets impossible :: it needs refresh :: it stores two bits :: Lower cell ratio.
Which structure gives two reads and one write in the same cycle for a CPU? :: A register file with three ports :: A single-port SRAM :: Flash :: A DRAM row :: Multi-port.
What does ECC memory do? :: Corrects one wrong bit :: Doubles the speed :: Saves power :: Removes the decoder :: Extra check bits.
What does `if (we) mem[addr] <= din;` need around it? :: `always @(posedge clk)` :: `assign` :: `initial` :: `always @(*)` :: Clocked write.
""")
@c.t(5)
def msz(r): a, d_ = r.choice([6, 8, 9, 10, 11, 12, 13]), r.choice([8, 16, 32, 64]); k = r.random() < .5; w = 2 ** a; return I(r"A memory has ‹a› address lines and ‹d_› data lines. How many bits does it store?", w * d_, [a * d_, w, w * d_ // 8, w * d_ * 2], "bits", r"\(2^{‹a›}(‹d_›)\). The answer is ‹ANS›.") if k else I(r"You need ‹cm(w)› words of ‹d_› bits. How many address lines do you need?", a, [a + 1, a - 1, d_, a + 3], "", r"\(\log_2‹w›\). The answer is ‹ANS›.")
@c.t(5)
def shp(r): k_, d_ = r.choice([(12, 8), (10, 16), (14, 8), (11, 32), (13, 8), (12, 16), (8, 32)]); b = k_ + int(math.log2(d_)); row = (b + 1) // 2; col = k_ - row; assert col >= 1; return Mc(r"A memory has ‹cm(2**k_)› words of ‹d_› bits. You want a nearly square array. How do you split the address?", [f"{row} row bits and {col} column bits", f"{k_} row bits and no column bits", f"{col} row bits and {row} column bits" if col != row else f"{row - 2} row bits and {col + 2} column bits", f"{row + 1 if col > 1 else row - 1} row bits and {d_} column bits"], r"The memory has \(2^{‹b›}\) bits, so \(2^{‹row›}\) rows are nearly the root. The rest of the ‹k_› address bits selects the column.")
@c.t(5)
def btl(r): C, V, I_ = r.choice([50, 100, 200, 400]), r.choice([50, 100, 150, 200]), r.choice([20, 50, 80, 100, 200]); return E_(r"A bitline has ‹C› fF, and the cell pulls ‹I_› µA. How long does it take to change the bitline by ‹V› mV?", C * V / I_ * 1e-12, [C * V / I_ * 1e-11, C * I_ / V * 1e-12, C * V / I_ * .5e-12], "s", r"\(\frac{(‹C›\,\mathrm f)(‹V›\,\mathrm m)}{‹I_›\,\mu}\) s. The answer is ‹ANS›.")
@c.t(5)
def drm(r): s, b, V = r.choice([20, 25, 30]), r.choice([100, 150, 200, 250]), r.choice([1, 1.2, 1.8]); v = s / (s + b) * V / 2 * 1e3; return N(r"A DRAM cell has ‹s› fF and stores ‹V› V. The bitline has ‹b› fF and is precharged to ‹V/2› V. Find the change of the bitline voltage.", v, [2 * v, s / b * V * 1e3, V / 2 * 1e3], "mV", r"\(\frac{‹s›}{‹s›+‹b›}(‹V›-‹V/2›)=‹v/1e3›\) V. The answer is ‹ANS›.")
@c.t(5)
def bwd(r): w, f, d_ = r.choice([8, 16, 32, 64, 128]), r.choice([100, 200, 400, 800, 1600]), r.choice([1, 2]); v = w * f * d_ / 8000; return N(r"A memory bus is ‹w› bits wide and runs at ‹f› MHz with ‹'one transfer' if d_ == 1 else 'two transfers (DDR)'› in each cycle. Find the bandwidth.", v, [v * 8, v / 2 if d_ == 2 else v * 2, v / 8], "GB/s", r"\(\frac{‹w›}{8}(‹f›\times10^6)(‹d_›)\) bytes for each second. The answer is ‹ANS›.")
@c.t(5)
def ffd(r): b, a, d_ = r.choice([(120, 100, 50), (100, 80, 40), (64, 100, 75), (200, 100, 80), (80, 50, 40), (256, 200, 150), (100, 100, 60)]); v = b * (1 - d_ / a); assert v == int(v); return I(r"A burst of ‹b› words is written at ‹a› MHz, one word in each cycle, and read at ‹d_› MHz at the same time. Find the smallest FIFO depth.", int(v), [b, b - int(v), int(b * d_ / a) + 5, int(v) * 2], "words", r"\(‹b›\left(1-\frac{‹d_›}{‹a›}\right)\). The answer is ‹ANS›.")
c.cases(5, "What is wrong with this memory: {}?", {"Read upset": "cells flip when they are read, but not when they are only held", "Write failure": "the old value stays, although the bitline is at 0 V", "Missing refresh": "the data are right for a few milliseconds and then get lost", "Asynchronous read": "the FPGA uses 8000 flip-flops and no block RAM", "Wrong full flag": "the FIFO loses its oldest words when it gets full"}, "The problem is: {k}.")
c.cases(5, "Which memory do you choose: {}?", {"SRAM": "a cache that must answer in one cycle", "DRAM": "8 GB of main memory at a low price", "Flash": "firmware that must stay after power off", "Register file": "32 registers with two reads and one write in each cycle", "FIFO": "data that go from a fast clock to a slow clock in the same order"}, "Use: {k}.")

c.module(6, "HDL design flow (Verilog/VHDL)", "Verilog and tests", "Open Verilog notes; Icarus Verilog manual", r"""
Write combinational and clocked Verilog that can be synthesized
Read number formats, vectors and operators
Write a testbench that checks itself
Read a waveform and find a bug
""", r"""
Range of an unsigned number :: 0\ \text{to}\ 2^n-1
Range of a signed number :: -2^{n-1}\ \text{to}\ 2^{n-1}-1
Clock period in a testbench :: T=2\times\text{half period}
Counter limit for a slow tick :: N=\frac{f_{clk}}{f_{tick}}-1
Width of a sum :: n_{sum}=n+1
Width of a product :: n_{prod}=n+m
""", r"""
# 6.1 The flow
!hdl | From an idea to working hardware. | 540
**RTL** (register transfer level) describes registers and the logic between them. Always think: **which hardware does this line make?**

# 6.2 Module
```
module mux2 #(parameter W = 8) (
  input  [W-1:0] a, b,
  input          sel,
  output [W-1:0] y);
  assign y = sel ? b : a;
endmodule
```
| Verilog | VHDL
| `module` | `entity` and `architecture`
| `always @(posedge clk)` | `process(clk)` with `rising_edge(clk)`
| `<=` | `<=` for signals
| `assign` | concurrent assignment
| `case` | `case ... when`
A `wire` is driven by `assign` or by a module. A `reg` is set in an `always` block. A `reg` is **not** always a flip-flop.

# 6.3 Numbers and operators
| Code | Meaning
| `8'hA5` | 8 bits, hexadecimal A5
| `4'b10x1` | 4 bits, one unknown
| `{a, b}` | join
| `{4{a}}` | repeat 4 times
| `a[7:4]` | bits 7 to 4
| `&a`, `^a` | AND of all bits, parity
| `a && b` | logical AND (true or false)
| `===` | equal, with x and z. Only for testbenches
@Range of an unsigned number
@Range of a signed number
@Width of a sum
@Width of a product

# 6.4 What makes a latch
If a combinational block does **not** give a value in every branch, the tool must **remember** the old one: a latch.
```
always @(*) begin
  y = 8'd0;            // default first: no latch
  if (en) y = a;
end
```

# 6.5 Slow events: use an enable
Do not divide the clock with logic. Make a **tick** that is 1 for one cycle:
@Counter limit for a slow tick
```
always @(posedge clk)
  if (cnt == N) begin cnt <= 0; tick <= 1; end
  else          begin cnt <= cnt + 1; tick <= 0; end
```
ex: blink at 2 Hz changes with a 50 MHz clock
$ N&=\frac{50\,000\,000}{2}-1=24\,999\,999
ans: the counter needs 25 bits

# 6.6 Testbench
A testbench has no ports. It makes the clock and the inputs, and it **compares** the outputs by itself.
```
always #5 clk = ~clk;        // period 10
initial begin
  $dumpfile("dump.vcd"); $dumpvars(0, tb);
  a = 8'd200; b = 8'd100; #1;
  if (y !== 8'd44) $display("ERROR y=%d", y);
  $finish;
end
```
@Clock period in a testbench
Run it with free tools:
```
iverilog -g2012 -o sim design.v tb.v
vvp sim
gtkwave dump.vcd
```
Change inputs at the **falling** edge, so that they are stable at the rising edge.

tip: Do it like this
- Give each output a default value.
- Use !== in the testbench, so x counts as an error.
- Test corners: 0, maximum, overflow, reset in the middle.

trap:
- Two always blocks that drive the same signal.
- #5 delays in code for synthesis. They are ignored.
- Waveforms checked only by eye.
""", r"""
What does `assign y = sel ? b : a;` make? :: A multiplexer :: A flip-flop :: A latch :: A counter :: 2 to 1.
What is the value of `8'hA5` in decimal? :: 165 :: 105 :: 150 :: 195 :: 10·16 + 5.
What is `{4{2'b01}}`? :: `8'b01010101` :: `4'b0101` :: `8'b00001111` :: `6'b010101` :: Repeat four times.
What is `^4'b1011`? :: 1 :: 0 :: 4 :: x :: XOR of all bits: three ones.
What is `4'b1100 & 4'b1010`? :: `4'b1000` :: `4'b1110` :: `1'b1` :: `4'b0110` :: Bit by bit.
What is `4'b1100 && 4'b0010`? :: 1 (true) :: `4'b0000` :: 0 :: `4'b1110` :: Both are not zero.
Which code makes a latch? :: `always @(*) if (en) y = a;` :: `assign y = en ? a : 0;` :: `always @(posedge clk) y <= a;` :: `assign y = a & en;` :: No value for en = 0.
How do you avoid latches? :: Give a default value at the start of the block :: Use more flip-flops :: Use a slower clock :: Write `===` :: Or a full if/else and case default.
The simulation shows x on all registers for the whole time. What do you check first? :: The reset :: The file name :: The timescale :: The number of tests :: Registers start unknown.
Two `always` blocks drive the same register. The tool reports :: multiple drivers :: a latch :: a timing error :: nothing :: One signal, one block.
Your counter should count 0 to 9. Which condition resets it? :: `if (cnt == 9) cnt <= 0;` :: `if (cnt == 10) cnt <= 0;` :: `if (cnt > 9) cnt <= 1;` :: `if (cnt == 0) cnt <= 9;` :: Ten states.
Why is `#10` in a design file useless for the chip? :: Synthesis ignores delays :: It makes a delay of 10 ns always :: It is a syntax error :: It adds 10 gates :: Only for simulation.
Why does a testbench use `!==` in place of `!=`? :: It sees x and z as different :: It is faster :: It is shorter :: It works for integers only :: With x, `!=` gives x.
What does `$finish` do? :: Ends the simulation :: Ends the module :: Resets the design :: Prints the time :: System task.
Which free program shows a VCD file? :: GTKWave :: Netgen :: Magic :: Yosys :: Waveforms.
Which command compiles two files with Icarus? :: `iverilog -o sim design.v tb.v` :: `vvp design.v tb.v` :: `gtkwave design.v` :: `yosys tb.v` :: Then `vvp sim`.
An 8-bit sum `y = a + b` with 200 + 100 gives :: 44 :: 300 :: 255 :: x :: 300 − 256.
You add two 8-bit numbers and want no overflow. How wide is the result? :: 9 bits :: 8 bits :: 16 bits :: 10 bits :: One more.
You multiply 8 bits by 8 bits. How wide is the full result? :: 16 bits :: 8 bits :: 9 bits :: 64 bits :: Sum of the widths.
What is the smallest value of an 8-bit signed number? :: −128 :: −127 :: 0 :: −255 :: Two's complement.
Why do you change inputs at the falling edge in a testbench? :: So that they are stable at the rising edge :: The rising edge is forbidden :: It is faster :: To save lines :: No race.
Which block runs only once at the start of a simulation? :: `initial` :: `always` :: `assign` :: `case` :: For testbenches.
What is the VHDL word for the inside of a design? :: `architecture` :: `module` :: `always` :: `wire` :: Entity = outside.
""")
@c.t(6)
def lit(r):
    k = r.randint(0, 2); v = r.randint(20, 250); h = f"8'h{v:02X}"; b = f"8'b{v:08b}"; a, d_ = r.randint(0, 15), r.randint(0, 15)
    if k == 0: return I(r"What is the decimal value of <code>‹h›</code>?", v, [int(f"{v:08b}"[::-1], 2), v ^ 16, (v >> 4) * 10 + (v & 15)], "", r"\(‹v>>4›(16)+‹v&15›\). The answer is ‹ANS›.")
    if k == 1: return Mc(r"Which literal is the same as <code>‹b›</code>?", [f"<code>{h}</code>", *[f"<code>8'h{x:02X}</code>" for x in dict.fromkeys((v ^ 0x11, ((v & 15) << 4) | v >> 4, v ^ 0x80, v ^ 1)) if x != v][:3]], r"The left four bits give ‹h[3]›, and the right four bits give ‹h[4]›.")
    J = "{4'h%X, 4'h%X}" % (a, d_); return Mc(r"What is <code>‹J›</code>?", [f"<code>8'h{a:X}{d_:X}</code>", *[x for x in dict.fromkeys((f"<code>8'h{d_:X}{a:X}</code>", f"<code>4'h{(a + d_) % 16:X}</code>", f"<code>8'h{a + d_:02X}</code>", f"<code>4'h{a & d_:X}</code>", "<code>16'h0000</code>")) if x != f"<code>8'h{a:X}{d_:X}</code>"][:3]], r"Braces join the bits. The first item goes to the left.")
@c.t(6)
def ops(r):
    a, b = r.randint(1, 15), r.randint(1, 15); o, f = r.choice([("&", lambda: a & b), ("|", lambda: a | b), ("^", lambda: a ^ b), ("+", lambda: (a + b) % 16), ("-", lambda: (a - b) % 16)]); v = f(); T = lambda x: f"<code>4'b{x:04b}</code>"; W = [x for x in dict.fromkeys((a & b, a | b, a ^ b, (a + b) % 16, (a - b) % 16, v ^ 1, v ^ 8, v ^ 5)) if x != v][:3]; return Mc(r"All signals have 4 bits. What is the result of <code>‹f'{a:04b}'› ‹o.replace('&', '&amp;')› ‹f'{b:04b}'›</code>?", [T(v), *map(T, W)], r"The result of the operation on each bit" + (r", with the carry out of 4 bits lost," if o in "+-" else "") + r" is ‹f'{v:04b}'›.")
@c.t(6)
def tick(r):
    f, g = r.choice([12, 25, 27, 50, 100]), r.choice([1, 2, 4, 10, 100, 1000, 9600]); assert f * 10 ** 6 % g == 0 or g == 9600; n_ = round(f * 1e6 / g); k = r.random() < .6; b = math.ceil(math.log2(n_)); return I(r"The clock is ‹f› MHz. A tick must come ‹cm(g)› times a second. The counter starts at 0. At which value must it go back to 0?", n_ - 1, [n_, n_ // 2, n_ * 2 - 1, n_ + 1], "", r"\(\frac{‹f›\times10^6}{‹g›}-1\). The answer is ‹ANS›.") if k else I(r"The clock is ‹f› MHz. A tick must come ‹cm(g)› times a second. How many bits does the counter need?", b, [b - 1, b + 1, b + 4], "bits", r"\(\frac{‹f›\times10^6}{‹g›}=‹n_›\) and \(\log_2‹n_›=‹math.log2(n_)›\). Round up. The answer is ‹ANS›.")
@c.t(6)
def wdt(r): n_ = r.choice([4, 5, 6, 8, 10, 12, 16]); k = r.randint(0, 3); return [I(r"What is the largest value of an unsigned number with ‹n_› bits?", 2 ** n_ - 1, [2 ** n_, 2 ** (n_ - 1) - 1, 2 * n_], "", r"\(2^{‹n_›}-1\). The answer is ‹ANS›."), I(r"What is the largest value of a signed number with ‹n_› bits?", 2 ** (n_ - 1) - 1, [2 ** n_ - 1, 2 ** (n_ - 1), 2 ** (n_ - 2)], "", r"\(2^{‹n_-1›}-1\). The answer is ‹ANS›."), I(r"You add ‹2**r.choice([1,2,3])› unsigned numbers of ‹n_› bits. How wide must the sum be, so that it never overflows?".replace("‹2**r.choice([1,2,3])›", "8"), n_ + 3, [n_ + 1, n_ * 8, n_ + 8], "bits", r"\(‹n_›+\log_28\). The answer is ‹ANS›."), I(r"You multiply two unsigned numbers of ‹n_› bits. How wide is the full product?", 2 * n_, [n_ + 1, n_, n_ * n_], "bits", r"\(‹n_›+‹n_›\). The answer is ‹ANS›.")][k]
@c.t(6)
def hwq(r):
    Q_ = [("always @(posedge clk) q <= d;", "A D flip-flop"), ("assign y = s ? b : a;", "A multiplexer"), ("always @(*) if (en) y = a;", "A latch"), ("assign y = en ? a : 1'bz;", "A tri-state buffer"), ("always @(posedge clk) r <= {r[6:0], d};", "A shift register"), ("always @(posedge clk) n <= n + 1;", "A counter"), ("assign y = ^d;", "A parity generator"), ("assign y = (a == b);", "A comparator"), ("always @(posedge clk) if (we) m[a] <= d;", "A memory with a clocked write"), ("assign y = 4'b0001 << s;", "A decoder")]; t, a = r.choice(Q_); W = [x for _, x in Q_ if x != a]; r.shuffle(W); return Mc(r"Which hardware does this line make? ‹cb(t)›", [a, *W[:3]], r"It makes: ‹a[0].lower()+a[1:]›.")
@c.t(6)
def bug(r):
    Q_ = [("always @(*)\n  case (s)\n    2'd0: y = a;\n    2'd1: y = b;\n    2'd2: y = c;\n  endcase", "There is no value for s = 3, so it makes a latch"), ("always @(posedge clk) begin\n  b = a;\n  c = b;\nend", "Blocking assignments: b and c are the same flip-flop value"), ("reg [2:0] n;\nalways @(posedge clk)\n  if (n == 9) n <= 0;\n  else n <= n + 1;", "n has 3 bits and never reaches 9"), ("always @(posedge clk) q <= a;\nalways @(posedge clk) if (r) q <= 0;", "q is driven from two always blocks"), ("always @(a)\n  y = a & b;", "b is missing in the sensitivity list, so the simulation is wrong"), ("wire [7:0] s;\nassign s = a + b;  // a, b: 8 bits, carry needed", "The carry is lost, because s has only 8 bits"), ("always @(posedge clk)\n  #5 q <= d;", "The delay is ignored by the synthesis")]; t, a = r.choice(Q_); W = [x for _, x in Q_ if x != a]; r.shuffle(W); return Mc(r"What is the problem in this code? ‹cb(t)›", [a, *W[:3]], "‹a›.")
c.cases(6, "Which test do you need to find this bug: {}?", {"Overflow test": "the sum is wrong only for 255 + 1", "Reset in the middle": "the machine works from the start, but not after a reset during a transfer", "Back-to-back transfers": "single bytes are right, but the second of two bytes without a pause is lost", "Random test with a reference model": "you do not know where the ALU could be wrong", "Signed corner values": "the comparison fails only for −128"}, "Use: {k}.")

c.module(7, "Synthesis, place and route", "Synthesis, layout", "Yosys, OpenROAD and OpenLane documentation", r"""
Read the result of a synthesis: cells, flip-flops, latches, area
Write simple timing constraints
Name the steps from netlist to GDSII
Find and fix timing, area and routing problems
""", r"""
Cell area :: A=\sum n_i\,a_i
Utilization :: U=\frac{A_{cells}}{A_{core}}\times100
Core area :: A_{core}=\frac{A_{cells}}{U}
Rows in the core :: n=\frac{H_{core}}{h_{row}}
Clock period from slack :: T_{min}=T-WNS
Gate equivalents :: GE=\frac{A_{cells}}{A_{NAND2}}
""", r"""
# 7.1 RTL to GDSII
!rtl2gds | Steps of the digital flow. | 540
| Step | What it does | Free tool
| Synthesis | Verilog to gates of the library | Yosys
| Floorplan | size of the core, pins, macros, power grid | OpenROAD
| Placement | puts the cells in rows | OpenROAD
| Clock tree | brings the clock to all flip-flops | OpenROAD
| Routing | draws the wires | OpenROAD
| Sign-off | timing, DRC, LVS, power | OpenSTA, Magic, KLayout, Netgen
**OpenLane** and **LibreLane** run all these steps with one configuration file.

# 7.2 Synthesis with Yosys
```
read_verilog latch.v
synth -flatten -top led_ctrl
abc -g AND,OR,XOR,MUX
stat
```
Read the `stat` table like this:
| Cell name | Meaning
| `$_DFF_PN0_` | flip-flop, positive edge, active-low reset to 0
| `$_DFFE_PN0P_` | the same with an enable
| `$_DLATCH_N_` | a **latch**. Usually a mistake
| `$_MUX_`, `$_AND_` | logic
Count the flip-flops: do you expect this number? A wrong number is the fastest way to find a bug.

# 7.3 Constraints
```
create_clock -period 10 [get_ports clk]
set_input_delay 2 -clock clk [all_inputs]
set_output_delay 2 -clock clk [all_outputs]
```
The tool optimizes only what you ask for. Without a clock, there is no timing check.
**WNS** is the worst negative slack. **TNS** is the sum of all negative slacks.
@Clock period from slack
ex: a report says WNS = −0.4 ns at a period of 5 ns
$ T_{min}&=5-(-0.4)=5.4\ \mathrm{ns}
ans: it runs at 185 MHz at most

# 7.4 Area
@Cell area
@Gate equivalents
@Utilization
@Core area
Leave room for wires: a utilization of **50 to 80%** is usual. With 95%, the router fails.
@Rows in the core
where: H_{core} = height of the core ; h_{row} = height of one row of cells

# 7.5 Standard cells
All cells have the **same height**, so the power rails join. The library gives two files:
- **LIB:** function, delay, power
- **LEF:** size and pins for the router

# 7.6 When it fails
| Problem | Try
| Setup violation | pipeline, faster cells, better placement
| Hold violation | the tool adds buffers after the clock tree
| Routing congestion | lower the utilization, move pins and macros
| Antenna violation | jump to a higher metal, or add a diode
| Too much area | share operators, remove unused bits

tip: Do it like this
- Read every warning about latches and undriven nets.
- Check the number of flip-flops by hand.
- Look at the worst path first.

trap:
- "No timing problems" because no clock was defined.
- Simulation that passes with a latch inside.
- A small design with a huge multiplier that you did not see.
""", r"""
What does synthesis make? :: A netlist of gates :: A layout :: A testbench :: A waveform :: From RTL.
Which free tool does synthesis? :: Yosys :: GTKWave :: Netgen :: ngspice :: Open synthesis suite.
The report shows `$_DLATCH_N_` 8 times. What does it mean? :: You made 8 latches, probably by mistake :: You have 8 flip-flops :: 8 errors in the library :: 8 clocks :: Look for a missing default.
You wrote a 16-bit counter. How many flip-flops do you expect? :: 16 :: 8 :: 32 :: 4 :: One for each bit.
Your 32-bit register shows 0 flip-flops in the report. What is likely? :: Its output is not used, so the tool removed it :: The clock is too fast :: Registers are free :: The library is old :: Optimization.
The timing report shows no paths. What did you forget? :: `create_clock` :: The DRC :: The LEF of the pads :: `$finish` :: No constraint, no check.
WNS = −0.3 ns. What does it mean? :: The worst path is 0.3 ns too slow :: The design has 0.3 ns to spare :: Hold is perfect :: The clock is 0.3 ns :: Negative slack.
Which step decides the size of the core and the pins? :: Floorplan :: Routing :: Synthesis :: LVS :: First physical step.
In which step are buffers added for equal clock arrival? :: Clock tree synthesis :: Placement :: Floorplan :: Synthesis :: CTS.
Why are hold violations fixed after the clock tree is built? :: The real skew is known only then :: The router asks for it :: Hold depends on the period :: Buffers are cheaper then :: Before that, the clock is ideal.
The router reports many shorts at 95% utilization. What do you do? :: Make the core larger (lower utilization) :: Raise the clock :: Remove the power grid :: Add more logic :: Room for wires.
What do all standard cells of a library share? :: The same height :: The same width :: The same delay :: The same function :: Rows and rails.
Which file has the delay of a cell? :: LIB :: LEF :: GDS :: VCD :: Timing and power.
Which file has the pin positions for the router? :: LEF :: LIB :: SDC :: VCD :: Abstract view.
Which file has the clock definition? :: SDC :: GDS :: SPEF :: LEF :: Constraints.
What is an antenna violation? :: A long wire collects charge during etching and can hurt a gate :: A radio problem :: A missing pin :: A slow clock :: Fix with a jumper or a diode.
Which cells fill the empty places in the rows? :: Filler cells :: Flip-flops :: Pads :: Test cells only :: Continuous wells and rails.
Which open flow is used by Tiny Tapeout and many students? :: OpenLane / LibreLane :: Only paper :: Packet Tracer :: Multisim :: RTL to GDSII.
A chip has 12,000 µm² of cells, and a NAND2 has 4 µm². How many gate equivalents? :: 3,000 :: 48,000 :: 12,000 :: 300 :: Divide.
Your worst path goes through a 32-bit multiplier. What is the best fix? :: Pipeline the multiplier :: Add hold buffers :: Remove the clock :: Lower the utilization to 5% :: Cut the logic.
What does `synth -flatten` do? :: Removes the module borders :: Makes the die flat :: Deletes the latches :: Sets the clock :: More optimization over borders.
A post-layout check says the netlist and the layout are different. Which check was it? :: LVS :: DRC :: STA :: Synthesis :: Same circuit?
What is the last result of the flow? :: GDSII :: RTL :: SDC :: A truth table :: To the foundry.
""")
@c.t(7)
def utl(r): A, U = r.choice([4000, 9000, 12000, 20000, 36000, 50000]), r.choice([50, 60, 65, 70, 75, 80]); k = r.randint(0, 2); s = r.choice([100, 150, 200, 250, 300]); return [N(r"The cells need ‹cm(A)› µm². You want a utilization of ‹U›%. Find the core area.", A / U * 100, [A * U / 100, A * (1 + (100 - U) / 100), A], "\\mu m^2", r"\(\frac{‹A›}{‹U/100›}\) µm². The answer is ‹ANS›."), N(r"The cells need ‹cm(A)› µm². You want a square core with a utilization of ‹U›%. Find the side.", math.sqrt(A / U * 100), [math.sqrt(A), A / U, math.sqrt(A * U / 100)], "\\mu m", r"\(\sqrt{\frac{‹A›}{‹U/100›}}\) µm. The answer is ‹ANS›."), N(r"A square core of ‹s› µm holds ‹cm(round(s*s*U/100))› µm² of cells. Find the utilization.", U, [100 - U, U / 2, 100 * 100 / U], r"\%", r"\(\frac{‹round(s*s*U/100)›}{‹s›^2}\times100\). The answer is ‹ANS›.")][k]
@c.t(7)
def wns(r): T, w = r.choice([2, 2.5, 4, 5, 8, 10]), r.choice([-.1, -.25, -.4, -.5, -.8, .2, .5]); f = 1e9 / (T - w); return E_(r"The timing report shows a worst slack of ‹str(w).replace('-','−')› ns at a period of ‹T› ns. Find the highest clock frequency.", f, [1e9 / T, 1e9 / (T + w), 1e9 / abs(w)], "Hz", r"\(T_{min}=‹T›-(‹w›)=‹T-w›\) ns. The inverse is ‹ANS›.")
@c.t(7)
def ffc(r):
    a, b, d_ = r.choice([4, 8, 12, 16]), r.choice([8, 16, 32]), r.choice([3, 4, 5]); return I(r"A design has ‹'an' if a == 8 else 'a'› ‹a›-bit counter, ‹'an' if b == 8 else 'a'› ‹b›-bit output register and a one-hot state machine with ‹d_› states. How many flip-flops should the synthesis report show?", a + b + d_, [a + b, a + b + math.ceil(math.log2(d_)), a * b, a + b + d_ + 1], "flip-flops", r"\(‹a›+‹b›+‹d_›\). The answer is ‹ANS›.")
@c.t(7)
def stat(r):
    n1, n2, n3, l = r.choice([4, 8, 12, 16]), r.choice([0, 8, 16]), r.randint(10, 60), r.choice([0, 0, 1, 4, 8]); T = f"  $_AND_          {n3}\n  $_DFF_PN0_      {n1}\n" + (f"  $_DFFE_PN0P_    {n2}\n" if n2 else "") + (f"  $_DLATCH_N_     {l}\n" if l else "") + f"  $_MUX_          {n1 + 4}"; k = l and r.random() < .6; return I(r"Yosys prints this table. ‹cb(T)› How many flip-flops does the design have?", n1 + n2, [n1 + n2 + l if l else n1 + n2 + 4, n1 if n2 else n1 + n3, n1 + n2 + n3], "", r"Count the cells that begin with <code>$_DFF</code>: ‹str(n1)›‹f' + {n2}' if n2 else ''›. The answer is ‹ANS›.") if not k else Mc(r"Yosys prints this table. ‹cb(T)› What should worry you?", ["‹str(l)› latch‹'' if l == 1 else 'es'›, probably from a missing default", "The number of AND gates", "The reset of the flip-flops", "The number of multiplexers"], r"<code>$_DLATCH_N_</code> is a latch. A clocked design normally has none.")
@c.t(7)
def ge(r): a, g = r.choice([3.75, 5, 4, 1.25, 2.5]), r.choice([800, 2000, 5000, 12000, 40000]); return I(r"A block has ‹cm(round(a*g))› µm² of cells. A NAND2 has ‹a› µm². How many gate equivalents is this?", g, [round(a * g), round(a * a * g), g // 2, g * 4], "", r"\(\frac{‹round(a*g)›}{‹a›}\). The answer is ‹ANS›.")
@c.t(7)
def sdc(r): f = r.choice([50, 80, 100, 125, 200, 250, 400, 500]); T = 1000 / f; L_ = lambda x: f"<code>create_clock -period {x:g} [get_ports clk]</code>"; return Mc(r"Your clock is ‹f› MHz, and the time unit of the tool is ns. Which constraint is right?", [L_(T), L_(f), L_(T / 2), L_(T * 10)], r"\(\frac{1000}{‹f›}=‹T›\) ns.")
c.cases(7, "Which step of the flow is this: {}?", {"Synthesis": "Verilog becomes NAND gates and flip-flops", "Floorplan": "you set the core to 200 by 200 µm and place the pins", "Placement": "the cells get their positions in the rows", "Clock tree synthesis": "buffers bring the clock to 3000 flip-flops at nearly the same time", "Routing": "metal wires connect the pins of all cells", "Sign-off": "the final DRC, LVS and timing runs before the GDSII file is sent"}, "The step is: {k}.")
c.cases(7, "What do you try first: {}?", {"Pipeline the path": "the worst path goes through a long multiplier, and WNS is −2 ns", "Lower the utilization": "the router ends with 400 shorts in the middle of the core", "Add a default assignment": "the report lists latches", "Define the clock": "the timing report is empty", "Insert hold buffers": "a shift register fails the hold check after the clock tree", "Add an antenna diode": "a long metal 2 wire is connected to one small gate"}, "Try this: {k}.")

c.module(8, "Testing and design for testability", "Test and DFT", "Open VLSI test notes", r"""
Find a test vector for a stuck-at fault
Compute fault coverage, yield and defect level
Explain scan chains, BIST and JTAG
Debug a chip that does not work
""", r"""
Number of stuck-at faults :: N=2\times\text{nets}
Fault coverage :: FC=\frac{\text{faults found}}{\text{all faults}}\times100
Defect level (Williams–Brown) :: DL=1-Y^{\,1-FC}
Defects per million :: DPM=DL\times10^6
Scan test time :: t\approx\frac{(L+1)\,P+L}{f_{scan}}
Longest scan chain :: L=\frac{\text{flip-flops}}{\text{chains}}
LFSR length :: 2^n-1
""", r"""
# 8.1 Two different questions
- **Verification:** Is the **design** right? Done before fabrication, by simulation.
- **Test:** Is **this chip** made right? Done for each chip after fabrication.

# 8.2 Stuck-at faults
A defect is modelled as a net that is always 0 (**SA0**) or always 1 (**SA1**).
@Number of stuck-at faults
To find a fault, a vector must do two things:
1. **Excite** it: put the opposite value on the net.
2. **Propagate** it: let the difference reach an output.
!fault | Find input C stuck at 0 in this circuit. | 460
ex: y = (A·B) + C, with C stuck at 0
Excite: C = 1. Propagate through the OR: the other input must be 0, so A·B = 0.
$ (A,B,C)&=(0,0,1)
ans: the good chip gives 1, the bad chip gives 0
| Gate | Value that lets the fault pass on the other inputs
| AND, NAND | 1
| OR, NOR | 0
| XOR | any

# 8.3 Coverage and quality
@Fault coverage
@Defect level (Williams–Brown)
where: Y = yield ; FC = fault coverage as a decimal
@Defects per million
**ATPG** programs find the vectors automatically.

# 8.4 Scan
Flip-flops inside the chip are hard to reach. A **scan chain** joins them to one long shift register in the test mode:
!scan | Scan chain: each flip-flop gets a multiplexer. | 540
1. Shift a pattern in (scan enable = 1).
2. One normal clock: **capture** (scan enable = 0).
3. Shift the result out, while the next pattern goes in.
@Longest scan chain
@Scan test time
where: L = length of the chain ; P = number of patterns ; f_{scan} = shift clock
More chains make the test shorter.

# 8.5 Built-in self-test
The chip tests itself. An **LFSR** makes random patterns, and a **signature register** (MISR) compresses the answers to one number.
@LFSR length
Memories use **MBIST** with march patterns: write and read 0 and 1 in both directions.

# 8.6 JTAG
**IEEE 1149.1** (JTAG) puts a boundary-scan cell at each pin, so you can test the solder joints of a board. It needs four wires: **TDI, TDO, TCK, TMS**. Debuggers use the same port.

# 8.7 Bring-up of a new chip
1. Check for shorts, then switch on with a **current limit**.
2. Measure the supply current. Is it as expected?
3. Check the clock and the reset.
4. Read an ID register or toggle one pin.
5. Then test block by block, first at a **slow** clock.

tip: Do it like this
- Excite, then propagate.
- 100% stuck-at coverage is not 100% of all defects.
- Plan the test pins before the layout.

trap:
- Verification mixed up with test.
- A vector that excites a fault, but no output changes.
- Scan forgotten for a block with 20,000 flip-flops.
""", r"""
Simulation of the RTL before fabrication is :: verification :: production test :: burn-in :: binning :: Is the design right?
Checking each chip after fabrication is :: test :: verification :: synthesis :: placement :: Is this chip made right?
A net is stuck at 0. Which value must the test put on it? :: 1 :: 0 :: x :: z :: The opposite.
A fault is at one input of an AND gate. The other input must be :: 1 :: 0 :: the same as the fault :: open :: So that the fault passes.
A fault is at one input of a NOR gate. The other input must be :: 0 :: 1 :: x :: at VDD :: So that the fault passes.
A circuit has 50 nets. How many single stuck-at faults are there? :: 100 :: 50 :: 25 :: 2500 :: SA0 and SA1.
What does ATPG do? :: Finds test vectors automatically :: Places the cells :: Writes the RTL :: Measures the yield :: Automatic test pattern generation.
What does a scan chain do in the test mode? :: Joins the flip-flops to a shift register :: Doubles the clock :: Removes the reset :: Tests the package only :: Control and observe.
What does scan add to each flip-flop? :: A multiplexer at its input :: A second clock :: A latch at the output pad :: An ADC :: Scan input or normal data.
How do you make a scan test shorter? :: Use more, shorter chains :: Use one long chain :: Use fewer pins :: Use a slower clock :: Shift time.
Which part makes the patterns in a logic BIST? :: LFSR :: Decoder :: PLL :: ROM of the CPU :: Pseudo-random.
Which part compresses the answers in a BIST? :: A signature register :: A counter only :: A scan pin :: A fuse :: MISR.
How do you test the solder joints between two chips? :: Boundary scan (JTAG) :: Logic BIST :: DRC :: STA :: IEEE 1149.1.
Which JTAG pin carries data into the chip? :: TDI :: TDO :: TCK :: TMS :: Test data in.
Which JTAG pin selects the state of the controller? :: TMS :: TDI :: TDO :: VDD :: Test mode select.
A new chip draws 2 A in place of 20 mA. What do you do first? :: Switch it off and look for a short :: Raise the voltage :: Run the full test :: Raise the clock :: Protect the chip.
A chip works at 10 MHz but not at 100 MHz. What kind of problem is likely? :: Setup time (a slow path) :: Hold time :: A stuck-at fault :: A missing pad :: It depends on the clock.
A chip fails at every clock speed, also at 1 Hz. What is likely? :: A hold violation or a logic error :: A setup violation :: Jitter :: A slow wire :: Not depending on the period.
Which faults does a stuck-at test at a slow clock miss? :: Delay faults :: SA0 :: SA1 :: Shorts to ground :: Use an at-speed test.
What is burn-in? :: Running chips hot to find early failures :: Programming a fuse :: Heating the wafer for oxide :: Cleaning :: Infant mortality.
Coverage is 100% for stuck-at faults, but some bad chips still pass. Why? :: The model does not cover all defects :: The vectors are too short :: The yield is 100% :: Scan was used :: Bridges, delays.
What is speed binning? :: Sorting chips by the highest clock that works :: Throwing out all slow chips :: A type of latch :: A routing step :: Different grades.
An LFSR with 8 bits (a maximum-length one) repeats after how many states? :: 255 :: 256 :: 8 :: 128 :: Without the all-zero state.
""")
def ev(k, a, b, d_):
    return {"(A AND B) OR C": (a & b) | d_, "(A OR B) AND C": (a | b) & d_, "NOT(A AND B) AND C": (1 - (a & b)) & d_, "(A XOR B) OR C": (a ^ b) | d_, "NOT((A AND B) OR C)": 1 - ((a & b) | d_)}[k]
FN = ["(A AND B) OR C", "(A OR B) AND C", "NOT(A AND B) AND C", "(A XOR B) OR C", "NOT((A AND B) OR C)"]
@c.t(8)
def vec8(r):
    k, i, s = r.choice(FN), r.randint(0, 2), r.randint(0, 1); V = [(a, b, d_) for a in (0, 1) for b in (0, 1) for d_ in (0, 1)]; bad = lambda v: ev(k, *[s if j == i else x for j, x in enumerate(v)]); G = [v for v in V if ev(k, *v) != bad(v)]; W = [v for v in V if v not in G]; assert G and len(W) >= 3; g = r.choice(G); W = r.sample(W, 3); f = lambda v: "ABC = " + "".join(map(str, v)); n_ = "ABC"[i]; return Mc(r"The circuit is y = ‹k›. Which vector finds input ‹n_› stuck at ‹str(s)›?", [f(g), *map(f, W)], r"Input ‹n_› must be ‹str(1-s)›, and the change must reach y. The good chip gives ‹str(ev(k, *g))›, and the bad chip gives ‹str(bad(g))›.")
@c.t(8)
def fc(r): n_ = r.choice([11, 20, 40, 50, 80, 120, 250]); N_ = 2 * n_; f = round(N_ * r.choice([.6, .75, .85, .9, .95])); return N(r"A circuit has ‹n_› nets. Your vectors find ‹f› of the single stuck-at faults. Find the fault coverage.", f / N_ * 100, [f / n_ * 100, (N_ - f) / N_ * 100, f / N_ * 50], r"\%", r"There are \(2(‹n_›)=‹N_›\) faults. \(\frac{‹f›}{‹N_›}\times100\). The answer is ‹ANS›.")
@c.t(8)
def dl(r): Y, F_ = r.choice([.5, .6, .7, .8, .9]), r.choice([.8, .9, .95, .98, .99]); d_ = 1 - Y ** (1 - F_); return N(r"The yield is ‹round(Y*100)›%, and the fault coverage is ‹round(F_*100)›%. Find the defect level in defects per million (Williams–Brown).", d_ * 1e6, [(1 - F_) * 1e6, (1 - Y) * (1 - F_) * 1e6 * 2, (1 - Y ** F_) * 1e6], "", r"\(1-‹Y›^{1-‹F_›}=‹d_›\). Times \(10^6\), this is ‹ANS›.")
@c.t(8)
def scn(r): n_, k_, P, f = r.choice([2000, 5000, 10000, 20000]), r.choice([1, 2, 4, 5, 8, 10]), r.choice([100, 200, 500, 1000]), r.choice([10, 20, 50]); L_ = n_ / k_; t = ((L_ + 1) * P + L_) / (f * 1e6); assert L_ == int(L_); return E_(r"A chip has ‹cm(n_)› flip-flops in ‹k_› equal scan ‹'chain' if k_ == 1 else 'chains'›. Find the time for ‹cm(P)› patterns at ‹f› MHz.", t, [t * k_ if k_ > 1 else t * 2, t / 2, P / (f * 1e6) * 100, t * 4], "s", r"\(L=\frac{‹n_›}{‹k_›}=‹int(L_)›\). \(\frac{(‹int(L_)›+1)(‹P›)+‹int(L_)›}{‹f›\times10^6}\) s. The answer is ‹ANS›.")
@c.t(8)
def lfs(r):
    s = r.randint(1, 15); q = [(s >> i) & 1 for i in range(4)]; nx = lambda s: ((s << 1) & 15) | (((s >> 3) ^ (s >> 2)) & 1); n_ = r.choice([1, 2, 3]); x = s
    for _ in range(n_): x = nx(x)
    T = lambda v: f"<code>{v:04b}</code>"; W = [v for v in dict.fromkeys((nx(x), s, (s << n_) & 15, x ^ 1, x ^ 3, x ^ 8)) if v != x][:3]; return Mc(r"This LFSR starts at <code>‹f'{s:04b}'›</code>. ‹cb('q <= {q[2:0], q[3] ^ q[2]};')› What is q after ‹n_› ‹'clock' if n_ == 1 else 'clocks'›?", [T(x), *map(T, W)], r"In each clock, the bits move to the left, and the new right bit is q[3] XOR q[2].")
@c.t(8)
def nfl(r): n_ = r.choice([7, 11, 16, 24, 45, 100, 320]); return I(r"A circuit has ‹n_› nets. How many single stuck-at faults are in the full list?", 2 * n_, [n_, n_ * n_, 4 * n_, 2 * n_ + 2], "", r"Each net can be stuck at 0 or at 1: \(2(‹n_›)\). The answer is ‹ANS›.")
c.cases(8, "Which test method fits: {}?", {"Scan and ATPG": "find stuck-at faults in a block with 50,000 flip-flops", "Memory BIST": "test a 1 Mbit SRAM inside a chip", "Boundary scan": "find an open solder joint of a BGA package on a board", "At-speed test": "find a path that is too slow at 800 MHz", "Burn-in": "find chips that would fail in the first weeks", "Current measurement (IDDQ)": "find a short that makes a leakage current, although all outputs are right"}, "Use: {k}.")
c.cases(8, "The new chip shows this on the bench. What is the most likely cause: {}?", {"Setup violation": "it works at 20 MHz and fails at 100 MHz, and more voltage helps", "Hold violation": "it fails at every clock frequency, and cooling or voltage changes the errors", "Supply short": "the current limit trips as soon as the power is on", "Missing reset": "it starts correctly about half of the time", "No clock": "the supply current is only leakage, and no pin moves"}, "The likely cause is: {k}.")
