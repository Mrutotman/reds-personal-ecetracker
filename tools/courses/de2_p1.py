from de2_core import *

c.module(1, "Microprocessor architecture", "Architecture", "8086 Family User's Manual, Ch. 2", r"""
Name the blocks of a computer and what each one does
Describe the registers and the two units of the 8086
Find physical addresses from segment and offset
Read the flags after an operation, and compute speed with CPI and pipelining
""", r"""
Addressable memory :: N=2^{n}\ \text{locations},\qquad n=\text{address lines}
Physical address (8086) :: PA=\text{segment}\times10_{16}+\text{offset}
Clock period :: T=\frac1f
Execution time :: t=\frac{IC\times CPI}{f}
MIPS rate :: \mathrm{MIPS}=\frac{f_{\mathrm{MHz}}}{CPI}
Time with a pipeline :: t=(k+n-1)\,T
Pipeline speedup :: S=\frac{n\,k}{k+n-1}\ \to\ k
Amdahl's law :: S=\frac{1}{(1-p)+\frac ps}
""", r"""
A **microprocessor** is a CPU on one chip. It reads instructions from memory, one after another, and carries them out. It needs memory and I/O chips around it. A **microcontroller** has the CPU, the memory and the I/O all on one chip.

# 1.1 Parts of a computer
!computer | The parts of a computer and the three buses. | 560
- **ALU**: arithmetic and logic.
- **Control unit**: decodes instructions and makes the control signals.
- **Registers**: small, very fast storage inside the CPU.
- **Memory**: programs and data. **I/O**: the link to the outside.
| Von Neumann | Harvard
| one memory for program and data | separate memories and buses
| simple, one bus | fetches code and data at the same time
| 8086, PC | AVR, PIC, DSP
**CISC** has many complex instructions of different lengths (8086). **RISC** has few simple ones, mostly one clock each, with many registers (AVR, ARM, RISC-V).

# 1.2 The fetch-execute cycle
1. **Fetch** the instruction at the address in the program counter.
2. **Decode** it.
3. **Read** the operands.
4. **Execute.**
5. **Store** the result, and go to the next instruction.
How many memory locations a processor can reach depends on its address lines.
@Addressable memory
The 8086 has 20 address lines, so 1 MB. The data bus has 16 lines, so it is a **16-bit** processor.

# 1.3 Inside the 8086
!bius | The two units of the 8086 work at the same time. | 560
- **Bus interface unit (BIU)**: makes addresses, and fetches ahead into a 6-byte **queue**.
- **Execution unit (EU)**: takes instructions from the queue and carries them out.
| Registers | Use
| AX (AH, AL) | accumulator
| BX | base address
| CX | counter
| DX | data, and I/O port address
| SI, DI | source and destination index
| SP, BP | stack pointer, base pointer
| CS, DS, SS, ES | segments: code, data, stack, extra
| IP | offset of the next instruction
| FLAGS | results and control bits

# 1.4 Segments
A 16-bit register can count only to 64 K. To reach 1 MB, the 8086 adds two registers: the segment is moved four bits (one hex digit) to the left, then the offset is added.
@Physical address (8086)
ex: segment and offset
CS = 2A00H and IP = 1C5FH.
$ 2A00_{16}\times10_{16}&=2A000_{16}
$ PA&=2A000_{16}+1C5F_{16}=2BC5F_{16}
ans: 2BC5FH
A segment is 64 KB long. Many pairs of segment and offset give the same physical address.
| Register | Goes with
| CS | IP
| SS | SP, BP
| DS | BX, SI, DI, direct address
| ES | DI in string instructions

# 1.5 Flags
| Flag | Is 1 when
| CF carry | an unsigned result does not fit (carry or borrow)
| ZF zero | the result is zero
| SF sign | the highest bit of the result is 1
| OF overflow | a **signed** result does not fit
| PF parity | the low byte has an even number of 1s
| AF auxiliary | there is a carry from bit 3 to bit 4 (used for BCD)
Control flags: **IF** (interrupts allowed), **DF** (direction of strings), **TF** (single step).
ex: flags of an addition
7AH + 19H.
$ 7A_{16}+19_{16}&=93_{16}=1001\,0011_2
CF = 0 (no carry out), ZF = 0, SF = 1, PF = 1 (four 1s), and AF = 1 (A + 9 is more than F). Two positive numbers gave a negative one, so OF = 1.
ans: 93H; CF 0, ZF 0, SF 1, PF 1, AF 1, OF 1

# 1.6 Speed
@Clock period
@Execution time
where: IC = number of instructions carried out ; CPI = average clocks per instruction ; f = clock frequency
@MIPS rate
A **pipeline** works on several instructions at once, like a car wash with stations.
@Time with a pipeline
where: k = number of stages ; n = number of instructions ; T = clock period
@Pipeline speedup
When only a part of the work gets faster, the rest sets the limit.
@Amdahl's law
where: p = part that is improved ; s = how many times faster this part becomes

tip: Key ideas
- 20 address lines: 1 MB. 16 data lines: 16-bit.
- PA: put one 0 behind the segment, then add the offset.
- CF is for unsigned numbers, OF for signed ones.
- BIU fetches, EU executes.

trap:
- Adding segment and offset without the shift.
- Doing the addition in decimal digits.
- Mixing up carry and overflow.
- Thinking that a higher clock is always faster. CPI counts too.
""", r"""
Which part of the CPU carries out arithmetic and logic? :: ALU :: Control unit :: Program counter :: Stack :: Arithmetic logic unit.
A microcontroller differs from a microprocessor because it has :: memory and I/O on the same chip :: a faster clock :: no registers :: no ALU :: A microprocessor needs outside chips.
An architecture with separate memories for program and data is :: Harvard :: Von Neumann :: CISC :: segmented :: AVR microcontrollers use it.
How much memory can the 8086 address? :: 1 MB :: 64 KB :: 16 MB :: 256 KB :: It has 20 address lines.
The instruction queue of the 8086 holds :: 6 bytes :: 4 bytes :: 16 bytes :: 64 bytes :: The 8088 has 4.
Which unit of the 8086 fetches instructions? :: Bus interface unit :: Execution unit :: ALU :: Flag register :: The BIU also makes the physical address.
Which register holds the offset of the next instruction? :: IP :: SP :: BP :: SI :: Used together with CS.
Which register is used as a counter in loops? :: CX :: AX :: DX :: BX :: LOOP decreases CX.
The top of the stack is at :: SS:SP :: DS:SI :: CS:IP :: ES:DI :: Stack segment and stack pointer.
A segment of the 8086 is at most :: 64 KB :: 1 MB :: 16 KB :: 256 bytes :: The offset has 16 bits.
Which flag shows that a signed result does not fit? :: OF :: CF :: ZF :: PF :: Overflow.
Which flag shows a borrow in an unsigned subtraction? :: CF :: SF :: OF :: AF :: Carry flag.
Which flag allows maskable interrupts? :: IF :: DF :: TF :: PF :: STI sets it and CLI clears it.
The parity flag of the 8086 is 1 when the low byte of the result has :: an even number of 1s :: an odd number of 1s :: only 0s :: a 1 in bit 7 :: Even parity.
Which is a feature of RISC? :: Few simple instructions, mostly one clock each :: Very long complex instructions :: Few registers :: Microcode for each instruction :: AVR, ARM and RISC-V are RISC.
Working on several instructions at the same time, each in another stage, is called :: pipelining :: segmentation :: polling :: multiplexing :: It raises the throughput.
The control unit :: decodes instructions and makes control signals :: stores the program :: adds numbers :: keeps the time of day :: It directs the other parts.
""")

@c.t(1)
def phys(r):
    s, o = r.randrange(0x1000, 0xE000, 0x10) + r.choice([0, 4, 8, 0xC]), r.randrange(0x100, 0xFFFF); v = s * 16 + o
    return H("‹r.choice(['CS and IP','DS and BX','SS and SP','DS and SI'])› hold ‹hx(s)› and ‹hx(o)›. Find the physical address.", v, [s + o, s * 16 | o if (s * 16 | o) != v else v + 0x1000, o * 16 + s, v + 0x10], 5, r"Shift the segment one hex digit: \(\mathrm{‹f'{s*16:05X}'›}_{16}\). Add \(\mathrm{‹f'{o:04X}'›}_{16}\): ‹ANS›.")
@c.t(1)
def offs(r):
    s, o = r.randrange(0x1000, 0xE000, 0x100), r.randrange(0x100, 0xFFF0); p = s * 16 + o; return H("The physical address is ‹hx(p,5)› and the segment register holds ‹hx(s)›. Find the offset.", o, [(p - s) & 0xFFFF, (p >> 4) & 0xFFFF, (o + 0x1000) & 0xFFFF], 4, r"\(\mathrm{‹f'{p:05X}'›}_{16}-\mathrm{‹f'{s*16:05X}'›}_{16}\) gives ‹ANS›.")
@c.t(1)
def addrl(r):
    n = r.choice([10, 11, 12, 13, 14, 15, 16, 18, 20, 24]); k = r.random() < .5; f = lambda e: ks(2 ** e)
    return Mc("A processor has ‹n› address lines and stores one byte at each address. How much memory can it address?", [f(n), f(n - 1), f(n + 1), f(n + 2)], r"\(2^{‹n›}=‹2**n›\) bytes. This is ‹f(n)›.") if k else I("How many address lines are needed for ‹f(n)› of byte memory?", n, [n - 1, n + 1, 2 * n], "lines", r"\(2^{‹n›}=‹2**n›\), so ‹ANS›.")
@c.t(1)
def flagq(r):
    a, b = r.randrange(0x20, 0xFF), r.randrange(0x20, 0xFF); s = r.random() < .4; R, F = (sub8 if s else add8)(a, b); g = lambda d: f"CF={d['CF']}, ZF={d['ZF']}, SF={d['SF']}, OF={d['OF']}"; w = [{**F, "CF": 1 - F["CF"]}, {**F, "OF": 1 - F["OF"]}, {**F, "SF": 1 - F["SF"]}]
    return Mc("AL = ‹hx(a,2)›. What are the flags after ‹'SUB' if s else 'ADD'› AL, ‹hx(b,2)›?", [g(F), *map(g, w)], "The result is ‹hx(R,2)› (‹bn(R)›). CF: ‹'a borrow' if s and F['CF'] else 'a carry out' if F['CF'] else 'no borrow' if s else 'no carry out'›. SF is bit 7. OF: the signed result ‹'does not fit' if F['OF'] else 'fits'›.")
@c.t(1)
def psf(r):
    a, b = r.randrange(0x10, 0xFF), r.randrange(0x10, 0xFF); R, F = add8(a, b); g = lambda p, q: f"PF={p}, AF={q}"; p, q = F["PF"], F["AF"]
    return Mc("Find the parity and auxiliary carry flags after ‹hx(a,2)› + ‹hx(b,2)› in 8 bits.", [g(p, q), g(1 - p, q), g(p, 1 - q), g(1 - p, 1 - q)], "The sum is ‹hx(R,2)› = ‹bn(R)›, with ‹bin(R).count('1')› ones. The low digits ‹f'{a&15:X}'› + ‹f'{b&15:X}'› ‹'give a carry' if q else 'give no carry'›.")
@c.t(1)
def extime(r):
    n, cp, f = r.choice([2, 5, 10, 20, 50]), r.choice([1.2, 1.5, 2, 2.5, 4, 8]), r.choice([5, 8, 16, 20, 100, 200]); return N(r"A program of ‹n› million instructions runs with an average of \(‹cp›\) clocks per instruction at ‹f› MHz. Find its execution time.", n * cp / f, [n / f, n * f / cp / 1000, n / (cp * f), 2 * n * cp / f], "s", r"\(t=\frac{(‹n›\times10^6)(‹cp›)}{‹f›\times10^6}=\)‹ANS›.")
@c.t(1)
def mips(r):
    cp, f = r.choice([1.25, 1.6, 2, 2.5, 4, 5, 8]), r.choice([8, 16, 20, 80, 160, 240]); return N(r"A ‹f› MHz processor needs \(‹cp›\) clocks per instruction on average. Find its MIPS rate.", f / cp, [f * cp, f, cp / f * 100, f / cp / 2], "MIPS", r"\(\frac{‹f›}{‹cp›}=\)‹ANS›.")
@c.t(1)
def pipe(r):
    k, n, T, s = r.choice([4, 5, 6, 8]), r.choice([10, 20, 50, 100, 200]), r.choice([2, 5, 10]), r.random() < .5
    return N(r"A ‹k›-stage pipeline with a ‹T› ns clock runs ‹n› instructions without stalls. Find the total time.", (k + n - 1) * T, [n * k * T, n * T, (k + n) * T * 1.1, k * T], "ns", r"\((‹k›+‹n›-1)(‹T›)=\)‹ANS›.") if s else N(r"How many times faster is a ‹k›-stage pipeline than no pipeline, for ‹n› instructions without stalls?", n * k / (k + n - 1), [k * 1.2, n / k, (k + n - 1) / k, k / 2], "", r"\(\frac{‹n›(‹k›)}{‹k›+‹n›-1}=\)‹ANS›. The limit is ‹k›.")
@c.t(1)
def amd(r):
    p, s = r.choice([.4, .5, .6, .75, .8, .9, .95]), r.choice([2, 4, 5, 8, 10]); return N(r"\(‹p*100›\%\) of a program can be made ‹s› times faster. Find the speedup of the whole program.", 1 / (1 - p + p / s), [s, p * s, 1 / (1 - p), 1 + p], "", r"\(S=\frac{1}{‹1-p›+\frac{‹p›}{‹s›}}=\)‹ANS›.")
@c.t(1)
def segpair(r):
    s, o = r.randrange(0x1000, 0xE000, 0x10), r.randrange(0x100, 0x8000, 4); p = s * 16 + o; d = r.choice([0x10, 0x20, 0x100]); g = lambda a, b: f"{a:04X}:{b:04X}"
    return Mc("Which pair points to the same place as ‹g(s,o)›?", [g(s + d, o - d * 16) if o >= d * 16 else g(s - d, o + d * 16), g(s + d, o - d) if o >= d else g(s + d, o + d), g(s - d, o + d), g(s + d, o + d * 16)], "Both must give ‹hx(p,5)›. A change of ‹d:X› in the segment moves the address by ‹d*16:X›H.".replace("‹d:X›", f"{d:X}H").replace("‹d*16:X›H", f"{d * 16:X}H"))

# ---------------------------------------------------------------- M2
c.module(2, "Buses and timing", "Buses & timing", "8086 Family User's Manual, Ch. 4", r"""
Tell the address, data and control buses apart
Follow the four T states of an 8086 bus cycle
Count wait states for a slow memory
Compute bus bandwidth and check fan-out
""", r"""
Bus cycle time :: t_{cycle}=(4+w)\,T
Wait states needed :: w=\left\lceil\frac{t_{acc}-t_{avail}}{T}\right\rceil
Time that memory has :: t_{avail}=3T-t_{AD}-t_{DS}
Bandwidth :: BW=\frac{\text{bytes per cycle}}{t_{cycle}}
Fan-out :: n=\min\left(\frac{I_{OL}}{I_{IL}},\frac{I_{OH}}{I_{IH}}\right)
RC delay of a bus line :: \tau=RC
Duty cycle of the 8086 clock :: D=33\%
""", r"""
A **bus** is a group of wires shared by many chips. Only one chip may drive a data line at a time. All the others must be in the **high-impedance** (tri-state) condition.

# 2.1 Three buses
| Bus | Carries | Direction
| Address | where | out of the CPU
| Data | what | both ways
| Control | when and how: RD, WR, M/IO, ALE, READY | mixed
A bar over a name, or a slash in front of it, means **active low**.

# 2.2 Multiplexed pins
To save pins, the 8086 uses AD15 to AD0 first for the address and then for data. The signal **ALE** (address latch enable) tells an outside **latch** (74LS373) to hold the address. **Buffers** (74LS245) make the data bus stronger; **DT/R** sets their direction and **DEN** turns them on.
| Pin | Meaning
| M/IO | 1: memory; 0: I/O
| RD, WR | read, write (active low)
| BHE | the high byte D15 to D8 is used (active low)
| READY | 0: memory asks for more time
| MN/MX | minimum mode (one processor) or maximum mode (several)
| HOLD, HLDA | another device asks for the bus, and gets it
**Bytes and words.** Even addresses are on D7 to D0, odd addresses on D15 to D8. A word at an **even** address takes **one** bus cycle; at an odd address it takes **two**.

# 2.3 The bus cycle
!cycle | A read cycle of the 8086. | 620
| State | Read cycle
| T1 | the address is sent; ALE pulses
| T2 | address lines change over; RD goes low
| T3 | memory puts data on the bus
| T4 | the CPU has taken the data; RD goes high
@Bus cycle time
where: T = clock period ; w = number of wait states
When READY is low, the CPU adds **wait states** (Tw) between T3 and T4.
ex: a bus cycle
The clock is 5 MHz and there is one wait state.
$ T&=\frac{1}{5\ \mathrm{MHz}}=200\ \mathrm{ns}
$ t_{cycle}&=(4+1)(200)=1000\ \mathrm{ns}
ans: 1 μs for each transfer

# 2.4 Is the memory fast enough?
From the moment the address is ready until data must be there, the memory has about three clocks, less the delays of the CPU.
@Time that memory has
where: t_{AD} = delay until the address is valid ; t_{DS} = setup time of the data
The needed wait states are rounded **up**.
@Wait states needed
where: t_{acc} = access time of the memory, with decoder and buffer delays
ex: wait states
T = 125 ns, t_AD = 60 ns, t_DS = 20 ns and t_acc = 450 ns.
$ t_{avail}&=3(125)-60-20=295\ \mathrm{ns}
$ w&=\left\lceil\frac{450-295}{125}\right\rceil=\lceil1.24\rceil=2
ans: 2 wait states

# 2.5 Speed of a bus
@Bandwidth
ex: bandwidth
An 8 MHz 8086 moves 2 bytes in each cycle of 4 clocks.
$ BW&=\frac{2}{4(125\ \mathrm{ns})}=4\ \mathrm{MB/s}
ans: 4 MB/s with no wait states
@Duty cycle of the 8086 clock
The 8284 clock generator makes this clock from a crystal of three times the frequency.

# 2.6 Loading
Each output can feed only a number of inputs.
@Fan-out
where: I_{OL},\ I_{OH} = output currents at low and high ; I_{IL},\ I_{IH} = input currents of one load
Long lines and many chips add capacitance, which slows the edges.
@RC delay of a bus line

tip: Key ideas
- T1: address and ALE. T4: end.
- Wait states are always rounded up.
- Words at even addresses need one cycle.
- Only one driver at a time.

trap:
- Forgetting the 4 clocks, and counting only the wait states.
- Rounding wait states down.
- Leaving out the decoder delay.
- Using the crystal frequency in place of the CPU clock.
""", r"""
Which bus is bidirectional? :: Data bus :: Address bus :: Clock line :: ALE :: Data goes in and out of the CPU.
What is ALE used for? :: To latch the address :: To enable the ALU :: To reset the CPU :: To ask for an interrupt :: Address latch enable, active in T1.
Which condition lets many chips share a line? :: High impedance :: Logic 1 :: Logic 0 :: Open ground :: Tri-state outputs.
A normal 8086 bus cycle takes :: 4 clocks :: 1 clock :: 2 clocks :: 8 clocks :: T1 to T4.
Wait states are put between :: T3 and T4 :: T1 and T2 :: T4 and T1 :: T2 and T3 of the next cycle :: While READY is low.
Which signal asks the 8086 for more time? :: READY low :: HOLD high :: ALE low :: RD high :: READY.
M/IO = 0 with RD = 0 means :: an I/O read :: a memory read :: a memory write :: an I/O write :: M/IO low selects I/O.
A word at an odd address takes :: two bus cycles :: one bus cycle :: three bus cycles :: no bus cycle :: The two bytes are in different words.
BHE low means that :: the high half of the data bus is used :: the bus is free :: the address is odd only :: an interrupt came :: Bus high enable.
Which chip is often used as an address latch? :: 74LS373 :: 74LS138 :: 74LS00 :: 8259 :: The 138 is a decoder.
Which pin selects minimum or maximum mode of the 8086? :: MN/MX :: M/IO :: TEST :: HOLD :: High for minimum mode.
A device that wants the bus for DMA uses :: HOLD and HLDA :: INTR and INTA :: RD and WR :: ALE and DEN :: Hold and hold acknowledge.
Which chip makes the clock of the 8086? :: 8284 :: 8255 :: 8237 :: 8251 :: It divides the crystal by 3.
What limits how many inputs an output can feed? :: Its fan-out :: Its duty cycle :: Its address :: Its parity :: Output current divided by input current.
What happens if two chips drive a line to different levels? :: Bus contention, with a large current :: The faster chip wins :: The line stays at 0 V :: Nothing :: It can damage the chips.
""")
@c.t(2)
def bcyc(r):
    f, w = r.choice([4, 5, 8, 10]), r.choice([0, 1, 2, 3]); T = 1000 / f; return N(r"An 8086 runs at ‹f› MHz with ‹w if w else 'no'› wait state‹'' if w==1 else 's'›. How long is one bus cycle?", (4 + w) * T, [4 * T if w else 2 * T, w * T if w else T, (4 + w) * T / 2, (3 + w) * T], "ns", r"\(T=\frac{1}{‹f›\ \mathrm{MHz}}=‹T›\) ns. \((4+‹w›)(‹T›)=\)‹ANS›.")
@c.t(2)
def waits(r):
    f = r.choice([5, 8, 10]); T = 1000 / f; ad, ds = r.choice([50, 60, 100]), r.choice([10, 20, 30]); av = 3 * T - ad - ds; acc = r.choice([200, 250, 300, 350, 450, 600, 700]); v = max(0, math.ceil((acc - av) / T))
    return I(r"An 8086 has a \(‹T›\) ns clock period, \(t_{AD}=‹ad›\) ns and \(t_{DS}=‹ds›\) ns. A memory needs ‹acc› ns from address to data. How many wait states are needed?", v, [v + 1, max(0, math.floor((acc - av) / T)), math.ceil(acc / T)], "", r"\(t_{avail}=3(‹T›)-‹ad›-‹ds›=‹av›\) ns. " + (r"\(\frac{‹acc›-‹av›}{‹T›}=‹(acc-av)/T›\). Round up: ‹ANS›." if v else "The memory is fast enough: ‹ANS›."))
@c.t(2)
def bwq(r):
    f, w, b = r.choice([5, 8, 10, 12]), r.choice([0, 1, 2]), r.choice([1, 2, 4]); v = b * f / (4 + w); return N(r"A processor with a ‹8*b›-bit data bus runs at ‹f› MHz. A bus cycle takes 4 clocks plus ‹w if w else 'no'› wait state‹'' if w==1 else 's'›. Find the highest data rate.", v, [b * f, 8 * v, b * f / 4 if w else v / 2, v * 1.5], "MB/s", r"A cycle lasts \(\frac{‹4+w›}{‹f›}=‹(4+w)/f›\ \mathrm{\mu s}\) and moves ‹b› byte‹'' if b==1 else 's'›. \(\frac{‹b›}{‹(4+w)/f›}=\)‹ANS›.")
@c.t(2)
def fano(r):
    ol, oh, il, ih = r.choice([8, 16, 24]), r.choice([400, 800, 1000, 2600]), r.choice([.4, .8, 1.6]), r.choice([20, 40]); a, b = ol / il, oh / ih; return I(r"An output has \(I_{OL}=‹ol›\) mA and \(I_{OH}=‹oh›\ \mathrm{\mu A}\). Each input takes \(I_{IL}=‹il›\) mA and \(I_{IH}=‹ih›\ \mathrm{\mu A}\). Find the fan-out.", int(min(a, b)), [int(max(a, b)), int(min(a, b)) - 1, int(a + b)], "", r"Low: \(\frac{‹ol›}{‹il›}=‹a›\). High: \(\frac{‹oh›}{‹ih›}=‹b›\). The smaller one counts: ‹ANS›.")
@c.t(2)
def oddev(r):
    a = r.randrange(0x1000, 0x9000); n = r.choice([1, 2]); v = 1 if n == 1 or a % 2 == 0 else 2; return Mc("How many bus cycles does an 8086 need to read a ‹'byte' if n==1 else 'word'› at address ‹hx(a)›?", [str(v), str(3 - v), "3", "4"], "The address is ‹'odd' if a%2 else 'even'›. " + ("A byte always takes one cycle." if n == 1 else "A word at an even address takes one cycle, at an odd address two."))
@c.t(2)
def xtal(r):
    f, k = r.choice([5, 8, 10, 4.77]), r.random() < .5; return N(r"An 8284 clock generator must give the 8086 a \(‹f›\) MHz clock. Find the crystal frequency.", 3 * f, [f, f / 3, 2 * f, 4 * f], "MHz", r"The 8284 divides by 3. \(3(‹f›)=\)‹ANS›.") if k else N(r"The 8086 clock is \(‹f›\) MHz with a duty cycle of 33%. How long is it high in each period?", 1000 / f / 3, [1000 / f / 2, 1000 / f, 2000 / f / 3, 500 / f / 3], "ns", r"\(T=‹1000/f›\) ns. One third of it is ‹ANS›.")
@c.t(2)
def rcb(r):
    R, C_ = r.choice([1, 2.2, 4.7, 10]), r.choice([50, 100, 150, 200, 400]); return N(r"An open-drain line has a \(‹R›\ \mathrm{k\Omega}\) pull-up and ‹C_› pF of capacitance. Find its time constant.", R * C_, [R * C_ / 10, R * C_ * 2.2, C_ / R, R * C_ / 2], "ns", r"\(\tau=RC=(‹R›\times10^3)(‹C_›\times10^{-12})=\)‹ANS›.")
c.cases(2, "In an 8086 read cycle, in which state does this happen: {}?", {"T1": "ALE pulses and the address is on the bus", "T2": "RD goes low and the address lines are released", "T3": "the memory places data on the bus", "T4": "RD returns to high and the cycle ends"}, "It is in {k}.")
c.cases(2, "What kind of bus cycle is this: {}?", {"Memory read": "M/IO = 1, RD = 0, WR = 1", "Memory write": "M/IO = 1, RD = 1, WR = 0", "I/O read": "M/IO = 0, RD = 0, WR = 1", "I/O write": "M/IO = 0, RD = 1, WR = 0"}, "It is {k}.")

# ---------------------------------------------------------------- M3
c.module(3, "Memory subsystem and address decoding", "Memory & decoding", "8086 Family User's Manual, Ch. 4", r"""
Compare the kinds of memory chips
Find the size of a chip and the number of chips for a memory
Design a decoder and find the address range of a chip
Explain foldback, cache and refresh
""", r"""
Size of a memory chip :: \text{bits}=2^{n}\times m
Number of chips :: \text{chips}=\frac{\text{words needed}}{\text{words per chip}}\times\frac{\text{bits needed}}{\text{bits per chip}}
Last address of a block :: A_{end}=A_{start}+\text{size}-1
Address lines for the decoder :: n_{dec}=n_{CPU}-n_{chip}
Images with partial decoding :: \text{images}=2^{u}
Average access time with a cache :: t_{avg}=h\,t_c+(1-h)\,t_m
Refresh interval of a row :: t_{row}=\frac{t_{refresh}}{\text{rows}}
""", r"""
The memory system must answer at the right address, and only there. That is the work of the **address decoder**.

# 3.1 Kinds of memory
| Type | Keeps data without power? | Notes
| SRAM | no | flip-flop cell (6 transistors); fast; cache
| DRAM | no | one transistor and one capacitor; dense; needs **refresh**
| Mask ROM | yes | written in the factory
| EPROM | yes | erased with ultraviolet light
| EEPROM | yes | erased electrically, byte by byte
| Flash | yes | erased in blocks; program memory, SSD
A chip with n address lines and m data lines is a \(2^n\times m\) chip.
@Size of a memory chip
**Pins:** address, data, chip select **CS** (or CE), output enable **OE** and write enable **WE**, mostly active low.

# 3.2 Building a larger memory
Chips side by side give more **bits**. Chips one after another give more **words**.
@Number of chips
ex: how many chips?
A 64 K × 16 memory from 16 K × 8 chips.
$ \frac{64}{16}\times\frac{16}{8}&=4\times2=8
ans: 8 chips, in 4 rows of 2

# 3.3 Address decoding
The **low** address lines go to every chip. The **high** lines go to the decoder, which selects one chip.
!decode | A 74LS138 selects one of eight 8 KB blocks. | 600
@Address lines for the decoder
where: n_{CPU} = address lines of the processor ; n_{chip} = address lines of one chip
The **74LS138** has 3 inputs (C, B, A), 8 active-low outputs and 3 enable inputs (one active high, two active low).
The range of a block goes from its first address (all low lines 0) to its last (all low lines 1).
@Last address of a block
ex: range of a chip
An 8 KB EPROM starts at 4000H.
$ 8\ \mathrm{KB}&=2000_{16}
$ A_{end}&=4000_{16}+2000_{16}-1=5FFF_{16}
ans: 4000H to 5FFFH
Sizes to remember: 1 KB = 400H, 2 KB = 800H, 4 KB = 1000H, 8 KB = 2000H, 16 KB = 4000H, 32 KB = 8000H, 64 KB = 10000H.
**Design steps.** 1) Write each block with its first and last address. 2) Write both in binary. 3) The lines that change inside the block go to the chip. 4) The lines that stay the same select the chip.
ex: design a decoder
A 16-bit processor needs 16 KB of RAM at 8000H.
$ 16\ \mathrm{KB}&=4000_{16}
$ \text{first}&=8000_{16}=1000\,0000\,0000\,0000_2
$ \text{last}&=BFFF_{16}=1011\,1111\,1111\,1111_2
The lines A13 to A0 change, so they go to the chip. A15 = 1 and A14 = 0 stay the same.
ans: CS (active low) = NAND of A15 and the inverse of A14

- **Full decoding** uses every address line: one address for each place.
- **Partial decoding** leaves some lines out: cheaper, but the same chip appears at several places (**foldback**, images).
@Images with partial decoding
where: u = number of address lines that are not used
In the 8086, memory is made of **two banks**: even (selected by A0 = 0) and odd (selected by BHE = 0). ROM must be at the top (it starts at FFFF0H after reset), and RAM at the bottom, for the interrupt vectors.

# 3.4 Refresh
The charge of a DRAM cell leaks. Each row must be read and written back in time, often every 64 ms.
@Refresh interval of a row

# 3.5 Cache
A small and fast **cache** keeps copies of what was used recently. It works because programs use the same places again soon (**temporal locality**) and places near them (**spatial locality**).
@Average access time with a cache
where: h = hit ratio ; t_c = time on a hit ; t_m = time on a miss
ex: a cache
h = 0.95, t_c = 5 ns and t_m = 80 ns.
$ t_{avg}&=0.95(5)+0.05(80)=8.75\ \mathrm{ns}
ans: 8.75 ns, close to the speed of the cache

tip: Key ideas
- Low lines to the chip, high lines to the decoder.
- End = start + size − 1.
- An unused line doubles the number of images.
- More bits: side by side. More words: one after another.

trap:
- Forgetting the −1 in the last address.
- Using 1000 in place of 1024.
- Mixing up bits and bytes.
- Putting ROM where the reset address is not covered.
""", r"""
Which memory needs refresh? :: DRAM :: SRAM :: Flash :: EPROM :: The charge of its capacitor leaks.
Which memory is erased with ultraviolet light? :: EPROM :: EEPROM :: Flash :: SRAM :: Through a quartz window.
Which memory is mostly used as cache? :: SRAM :: DRAM :: Flash :: Mask ROM :: It is the fastest.
Which memory can be erased byte by byte? :: EEPROM :: Flash :: EPROM :: Mask ROM :: Flash is erased in blocks.
Which address lines go to the decoder? :: The high ones :: The low ones :: All of them :: None :: The low lines select a place inside the chip.
The 74LS138 is a :: 3-to-8 decoder :: 4-to-16 decoder :: octal latch :: 8-bit buffer :: Its outputs are active low.
Partial decoding causes :: foldback (several addresses for one place) :: faster memory :: loss of data :: more decoder chips :: Lines that are not used can be 0 or 1.
After reset, the 8086 fetches its first instruction from :: FFFF0H :: 00000H :: 0FFFFH :: 10000H :: CS = FFFFH and IP = 0000H.
What must be at the low end of 8086 memory? :: RAM for the interrupt vectors :: The boot ROM :: The I/O ports :: Nothing :: The vector table is at 00000H to 003FFH.
Which bank of the 8086 is selected by A0 = 0? :: Even bank :: Odd bank :: Both banks :: ROM bank :: BHE selects the odd bank.
To get more bits in each word, chips are placed :: in parallel, side by side :: one after another in address :: in series with the decoder :: on different buses :: They share the chip select.
A DRAM cell is made of :: one transistor and one capacitor :: six transistors :: two inverters :: a floating gate :: So it is small and dense.
Programs often use the same data again soon. This is :: temporal locality :: spatial locality :: foldback :: refresh :: It is one reason why a cache works.
A memory chip that is not selected has its data pins in :: high impedance :: logic 0 :: logic 1 :: an unknown state :: So that others may use the bus.
Which pin makes a memory chip put data on the bus? :: OE :: WE :: BHE :: ALE :: Output enable, with the chip selected.
""")
SZ = [(1, 0x400), (2, 0x800), (4, 0x1000), (8, 0x2000), (16, 0x4000), (32, 0x8000)]
@c.t(3)
def endad(r):
    k, s = r.choice(SZ); a = r.randrange(0, 0x10000 - s, s); v = a + s - 1; return H("A ‹k› KB memory starts at ‹hx(a)›. Find its last address.", v, [a + s, a + s // 2 - 1, a + 2 * s - 1, a + k * 1000 - 1], 4, "‹k› KB = ‹hx(s)›. ‹hx(a)› + ‹hx(s)› − 1 gives ‹ANS›.")
@c.t(3)
def sizeq(r):
    k, s = r.choice(SZ); a = r.randrange(0, 0x10000 - s, s); f = lambda x: f"{x:g} KB"; return Mc("A chip answers from ‹hx(a)› to ‹hx(a+s-1)›. What is its size?", [f(k), f(k / 2), f(2 * k), f(4 * k)], "‹hx(a+s-1)› − ‹hx(a)› + 1 = ‹hx(s)› = ‹s› bytes.")
@c.t(3)
def chipn(r):
    a, b, w = r.choice([8, 16, 32]), r.choice([1, 2, 4, 8]), r.choice([1, 4, 8]); W = a * b; m = r.choice([x for x in (8, 16, 32) if x >= w]); v = b * m // w
    return I("How many ‹a› K × ‹w› chips are needed for a ‹W› K × ‹m› memory?", v, [b if m // w > 1 else 2 * v, m // w if b > 1 else 4 * v, b + m // w], "chips", r"\(\frac{‹W›}{‹a›}\times\frac{‹m›}{‹w›}=‹b›\times‹m//w›=\)‹ANS›.")
@c.t(3)
def chipb(r):
    n, m = r.choice([10, 11, 12, 13, 14, 15, 16]), r.choice([1, 4, 8, 16]); f = lambda x: f"{x // 1024} Kbit"; v = 2 ** n * m; return Mc("A memory chip has ‹n› address lines and ‹m› data line‹'' if m==1 else 's'›. What is its capacity?", [f(v), f(v * 2), f(v * 4), f(v * 8)], r"\(2^{‹n›}\times‹m›=‹v›\) bits. This is ‹f(v)›.")
@c.t(3)
def declin(r):
    n, k = r.choice([16, 20]), r.choice([2, 4, 8, 16, 32]); m = int(math.log2(k)) + 10; return I("A processor with ‹n› address lines uses ‹k› KB chips. How many address lines are left for the decoder?", n - m, [m, n - m + 1, n - m - 1], "lines", r"A chip uses ‹m› lines, because \(2^{‹m›}=‹2**m›\). ‹n› − ‹m› = ‹ANS›.")
@c.t(3)
def dec138(r):
    o = r.randrange(8); a = o * 0x2000; g = lambda x: f"{x * 0x2000:04X}H to {x * 0x2000 + 0x1FFF:04X}H"; w = [x for x in range(8) if x != o]; r.shuffle(w); return Mc("In a 16-bit address space, A15, A14 and A13 go to inputs C, B and A of a 74LS138. Which range selects output Y‹o›?", [g(o), *map(g, w[:3])], "Y‹o› needs A15 A14 A13 = ‹bn(o,3)›. The other 13 lines give a block of 8 KB (2000H).")
@c.t(3)
def fold(r):
    u = r.choice([1, 2, 3, 4]); return I("A memory chip is decoded with ‹u› address line‹'' if u==1 else 's'› left unused. At how many places does each byte appear?", 2 ** u, [u, 2 * u if u > 2 else 8, 2 ** u - 1 if u > 1 else 3], "", r"\(2^{‹u›}=\)‹ANS›.")
@c.t(3)
def cach(r):
    h, a, b = r.choice([.8, .9, .92, .95, .98]), r.choice([1, 2, 5, 10]), r.choice([50, 60, 80, 100, 120]); return N(r"A cache has a hit ratio of \(‹h›\). A hit takes ‹a› ns and a miss ‹b› ns. Find the average access time.", h * a + (1 - h) * b, [h * b + (1 - h) * a, (a + b) / 2, a + b, h * a], "ns", r"\(‹h›(‹a›)+‹1-h›(‹b›)=\)‹ANS›.")
@c.t(3)
def refr(r):
    t, n = r.choice([(64, 4096), (64, 8192), (16, 1024), (32, 4096), (2, 128)]); return N(r"A DRAM has ‹n› rows that must all be refreshed within ‹t› ms. How often must a row be refreshed, if the work is spread evenly?", t * 1000 / n, [t / n, t * 1e3 / n * 2, n / t, t * 1e3 / n / 4], r"\mu s", r"\(\frac{‹t›\ \mathrm{ms}}{‹n›}=\)‹ANS›.")
@c.t(3)
def rangeck(r):
    k, s = r.choice(SZ[1:5]); a = r.randrange(s, 0x10000 - 2 * s, s); x = r.choice([a + r.randrange(1, s), a + s + r.randrange(0, s // 2), a - 1 - r.randrange(0, s // 2)]); ok = a <= x < a + s
    return Mc("A ‹k› KB RAM starts at ‹hx(a)›. Is address ‹hx(x)› inside it?", ["Yes" if ok else "No, it is above the last address" if x >= a + s else "No, it is below the first address", *(["No, it is above the last address", "No, it is below the first address"] if ok else ["Yes", "No, it is below the first address" if x >= a + s else "No, it is above the last address"]), "Only if BHE is low"], "The range is ‹hx(a)› to ‹hx(a+s-1)›.")
