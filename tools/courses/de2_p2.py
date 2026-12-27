from de2_core import *

c.module(4, "I/O subsystem: ports, interrupts and DMA", "I/O, interrupts, DMA", "8086 Family User's Manual; 8255, 8259 and 8237 data sheets", r"""
Compare isolated and memory-mapped I/O
Make the control word of an 8255
Find interrupt vectors and explain what happens in an interrupt
Compare polling, interrupts and DMA
""", r"""
Address of an interrupt vector :: A=4\times\text{type}
Polling load :: \text{load}=\frac{\text{polls per second}\times\text{clocks per poll}}{f}
Interrupt load :: \text{load}=\frac{\text{interrupts per second}\times\text{clocks per interrupt}}{f}
DMA transfer time :: t=\frac{N\times\text{clocks per transfer}}{f}
Mode word of the 8255 :: 1\,|\,M_A\,M_A\,|\,A\,|\,C_U\,|\,M_B\,|\,B\,|\,C_L
Series resistor of an LED :: R=\frac{V_{OH}-V_F}{I_F}
""".replace("1\\,|\\,M_A\\,M_A\\,|\\,A\\,|\\,C_U\\,|\\,M_B\\,|\\,B\\,|\\,C_L", "T: bits D7 to D0 are 1, mode A (2 bits), A in, C upper in, mode B, B in, C lower in; for a direction bit, 1 is input and 0 is output"), r"""
Keys, displays, motors and sensors are much slower than the CPU, and they work at their own time. The I/O system makes them work together.

# 4.1 Where are the ports?
| Isolated I/O | Memory-mapped I/O
| ports have their own address space | ports use memory addresses
| only IN and OUT | any memory instruction
| control line M/IO = 0 | no special line
| all memory stays free | takes a part of memory
| 8086 | AVR, ARM, 68000
The 8086 has **64 K** port addresses. An 8-bit port number may be written in the instruction (IN AL, 60H); a 16-bit one goes in DX (IN AL, DX).

# 4.2 The 8255 parallel interface
The 8255 has 24 I/O lines in three ports, A, B and C (C is split into two halves), and one control register. A1 A0 select them: 00 is A, 01 is B, 10 is C, 11 is control.
- **Mode 0**: simple input and output.
- **Mode 1**: with handshaking on some lines of port C.
- **Mode 2**: port A works in both directions.
@Mode word of the 8255
ex: a control word
Mode 0; port A input, port B output, port C upper output, port C lower input.
$ 1\ 00\ 1\ 0\ 0\ 0\ 1_2&=91_{16}
ans: 91H is sent to the control register

# 4.3 Polling and interrupts
**Polling**: the CPU asks each device again and again, "are you ready?". It is simple, but it wastes time.
@Polling load
where: f = clock frequency of the CPU
**Interrupt**: the device calls the CPU only when it needs service.
!interrupt | What the CPU does in an interrupt. | 560
1. Finish the present instruction.
2. Push FLAGS, CS and IP on the stack; clear IF and TF.
3. Get the new IP and CS from the **vector table**.
4. Run the **interrupt service routine (ISR)**.
5. IRET takes IP, CS and FLAGS back.
@Interrupt load
The 8086 has 256 interrupt types. Each vector has 4 bytes (IP, then CS), so the table fills 00000H to 003FFH.
@Address of an interrupt vector
ex: where is the vector?
INT 21H.
$ 4\times21_{16}&=84_{16}
ans: IP is at 00084H and CS at 00086H
| Type | Cause
| 0 | divide error
| 1 | single step
| 2 | NMI
| 3 | breakpoint
| 4 | overflow (INTO)
**NMI** cannot be turned off; it is for a power failure and the like. **INTR** is **maskable**: STI turns it on, and CLI turns it off. The **8259** gives 8 interrupt inputs with priorities; eight more can be added for each 8259 in cascade (up to 64).
Good ISRs are **short**, save the registers that they use, and clear the cause of the interrupt.

# 4.4 DMA
For large blocks (disk, sound, ADC) even interrupts are too slow. In **direct memory access**, a DMA controller (8237) takes the bus and moves the data itself.
1. The device asks the DMA controller.
2. The controller raises HOLD.
3. The CPU answers with HLDA and lets go of the bus.
4. Data move between I/O and memory.
5. The controller returns the bus, and tells the end by an interrupt.
@DMA transfer time
where: N = number of transfers
**Burst mode** moves everything at once; **cycle stealing** takes one bus cycle at a time.

# 4.5 Simple devices
- **LED**: needs a resistor to limit the current.
@Series resistor of an LED
where: V_F = forward voltage of the LED ; I_F = its current
- **Switch**: needs a **pull-up** resistor, so that the open input is 1. A pressed key gives 0.
- **Debouncing**: contacts bounce for 5 to 20 ms. Wait and read again, or use an RC filter.
- **Matrix keypad**: 4 rows and 4 columns need only 8 lines for 16 keys.
- **Seven-segment display**: common cathode (1 lights a segment) or common anode (0 lights it).
- **Relay or motor**: use a transistor and a **flyback diode**, never the pin directly.

tip: Key ideas
- Vector address = 4 × type.
- Polling asks, an interrupt calls, DMA does it alone.
- 8255: D7 = 1, and 1 means input.
- Protect pins: resistor for LEDs, transistor and diode for coils.

trap:
- Multiplying the type by 4 in decimal when it is given in hex.
- Forgetting IRET: a plain RET leaves FLAGS on the stack.
- Long work inside an ISR.
- Reading a key without debouncing.
""", r"""
In isolated I/O, ports are read with :: IN :: MOV :: PUSH :: LEA :: OUT writes to them.
How many bytes does one 8086 interrupt vector have? :: 4 :: 2 :: 8 :: 1 :: Two for IP and two for CS.
Which interrupt cannot be masked? :: NMI :: INTR :: IRQ0 :: Timer interrupt :: Non-maskable interrupt.
Which instruction ends an interrupt service routine of the 8086? :: IRET :: RET :: HLT :: CLI :: It also takes FLAGS back.
What moves blocks of data without the CPU? :: DMA controller :: Interrupt controller :: Address latch :: ALU :: Direct memory access.
Which chip manages interrupt priorities for the 8086? :: 8259 :: 8255 :: 8237 :: 8284 :: The 8237 is for DMA.
Which chip is a programmable parallel interface? :: 8255 :: 8259 :: 8251 :: 8253 :: It has ports A, B and C.
What is pushed on the stack by an 8086 interrupt? :: FLAGS, CS and IP :: AX, BX and CX :: Only IP :: All registers :: Other registers must be saved by the program.
Asking each device in turn if it needs service is :: polling :: DMA :: vectoring :: debouncing :: It is simple but wastes time.
Why does a mechanical key need debouncing? :: Its contacts close and open several times :: It uses too much power :: It is too slow :: It has no ground :: For about 5 to 20 ms.
With a pull-up resistor, a pressed key to ground is read as :: 0 :: 1 :: high impedance :: a random level :: The open key gives 1.
What protects a transistor that switches a relay coil? :: A flyback diode :: A pull-up resistor :: A larger capacitor :: A latch :: It takes the current when the coil turns off.
A 4 × 4 matrix keypad needs how many lines? :: 8 :: 16 :: 4 :: 32 :: 4 rows and 4 columns.
In memory-mapped I/O :: any memory instruction can reach a port :: only IN and OUT work :: ports need no address :: memory is larger :: A port looks like a memory place.
The DMA controller asks the 8086 for the bus with :: HOLD :: INTR :: READY :: ALE :: The CPU answers with HLDA.
DMA that takes one bus cycle at a time is called :: cycle stealing :: burst mode :: polling :: foldback :: The CPU runs between the transfers.
""")
@c.t(4)
def vec_(r):
    t = r.randrange(5, 256); k = r.random() < .5; return H("Find the address of the vector (its first byte) for INT ‹hx(t,2)›.", 4 * t, [2 * t, t, 4 * t + 2, 8 * t], 5, r"\(4\times\mathrm{‹f'{t:02X}'›}_{16}\) = ‹ANS›.") if k else H("The IP part of an interrupt vector is at ‹hx(4*t,5)›. Find the interrupt type.", t, [min(255, 2 * t), t // 2, 4 * t & 255, t + 2 & 255], 2, "Divide by 4: ‹ANS›.")
@c.t(4)
def cw(r):
    a, b, u, l = [r.randrange(2) for _ in range(4)]; f = lambda x: "input" if x else "output"; v = 0x80 | a << 4 | u << 3 | b << 1 | l; return H("Find the control word of an 8255 for mode 0 with port A ‹f(a)›, port B ‹f(b)›, port C upper ‹f(u)› and port C lower ‹f(l)›.", v, [v & 0x7F, 0x80 | (1 - a) << 4 | (1 - u) << 3 | (1 - b) << 1 | (1 - l), v ^ 2, v ^ 9], 2, "The bits are 1 00 ‹a› ‹u› 0 ‹b› ‹l›, or ‹ANS›.")
@c.t(4)
def rcw(r):
    a, b, u, l = [r.randrange(2) for _ in range(4)]; v = 0x80 | a << 4 | u << 3 | b << 1 | l; f = lambda a, b: f"A {'input' if a else 'output'}, B {'input' if b else 'output'}"; return Mc("An 8255 receives the control word ‹hx(v,2)›. What are the directions of ports A and B?", [f(a, b), f(1 - a, b), f(a, 1 - b), f(1 - a, 1 - b)], "‹hx(v,2)› = ‹bn(v)›. D4 = ‹a› is for port A and D1 = ‹b› for port B; 1 means input.")
@c.t(4)
def pollq(r):
    n, k, f = r.choice([1000, 5000, 10000, 20000, 50000]), r.choice([40, 100, 200, 400]), r.choice([8, 16, 20, 50]); v = n * k / f / 1e4
    if v > 60: return pollq(r)
    w = r.random() < .5; return N(r"A device ‹'is polled' if w else 'interrupts the CPU'› ‹n› times a second, and each time takes ‹k› clocks. The CPU runs at ‹f› MHz. What part of its time is used?", v, [v / 10, 100 - v, v * 2, k / f], r"\%", r"\(\frac{‹n›(‹k›)}{‹f›\times10^6}\times100=\)‹ANS›.")
@c.t(4)
def dmaq(r):
    K, k, f = r.choice([1, 2, 4, 8, 16, 32]), r.choice([2, 4, 5]), r.choice([4, 5, 8, 10]); N_ = K * 1024; return N(r"A DMA controller moves ‹K› KB, one byte at a time, with ‹k› clocks per byte at ‹f› MHz. How long does it take?", N_ * k / f / 1e3, [N_ / f / 1e3, N_ * k / f / 8e3, N_ * 8 * k / f / 1e3, N_ * k / f / 1e3 * 1.5], "ms", r"\(\frac{‹N_›(‹k›)}{‹f›\times10^6}=\)‹ANS›.")
@c.t(4)
def ledr(r):
    V, vf, i = r.choice([(5, 2, 10), (5, 1.8, 8), (3.3, 2, 5), (5, 3.2, 10), (3.3, 1.8, 6), (5, 2.1, 15), (12, 2, 20)]); return N(r"An output pin at \(‹V›\) V drives an LED with \(V_F=‹vf›\) V. Find the series resistor for ‹i› mA.", (V - vf) / i * 1e3, [V / i * 1e3, vf / i * 1e3, (V + vf) / i * 1e3, (V - vf) / i * 500], r"\Omega", r"\(R=\frac{‹V›-‹vf›}{‹i›\times10^{-3}}=\)‹ANS›.")
@c.t(4)
def seg7(r):
    S7 = {0: 0x3F, 1: 0x06, 2: 0x5B, 3: 0x4F, 4: 0x66, 5: 0x6D, 6: 0x7D, 7: 0x07, 8: 0x7F, 9: 0x6F}; d, k = r.randrange(10), r.random() < .6; v = S7[d] if k else ~S7[d] & 0x7F; ot = [S7[x] if k else ~S7[x] & 0x7F for x in range(10) if x != d]; r.shuffle(ot); on = ', '.join('abcdefg'[i] for i in range(7) if S7[d] >> i & 1)
    return H("Bits 0 to 6 of a port drive segments a to g of a common-‹'cathode' if k else 'anode'› display (bit 7 = 0). Which byte shows the digit ‹d›?", v, [~v & 0x7F, *ot[:2]], 2, "Segments on: ‹on›. ‹'A 1 lights a segment' if k else 'A 0 lights a segment'›: ‹bn(v)› = ‹ANS›.")
c.cases(4, "Which method of I/O is best here: {}?", {"DMA": "moving 512 bytes from a disk to memory|filling a sound buffer again and again", "Interrupt": "a key that is pressed only now and then|a power-failure warning", "Polling": "a very simple program that has nothing else to do but wait for one switch", "Handshaking": "a printer and a port that must tell each other \"ready\" and \"taken\" for each byte"}, "The best fit is {k}.")
c.cases(4, "Which 8086 interrupt type is caused by this: {}?", {"Type 0": "a division by zero", "Type 1": "the trap flag is set for single stepping", "Type 2": "a signal on the NMI pin", "Type 3": "a breakpoint instruction", "Type 4": "INTO is executed with the overflow flag set"}, "It is {k}.")

# ---------------------------------------------------------------- M5
c.module(5, "Instruction set and addressing modes", "ISA & addressing", "8086 Family User's Manual, Ch. 2", r"""
Name the addressing modes and find the effective address
Group the instructions of the 8086
Predict the result of logic, shift and arithmetic instructions
Read and write numbers the way the machine stores them
""", r"""
Effective address :: EA=\text{base}+\text{index}+\text{displacement}
Physical address of data :: PA=DS\times10_{16}+EA
Little-endian word :: \text{word}=[A+1]\times100_{16}+[A]
Two's complement :: -N=\overline N+1
Range of signed numbers :: -2^{n-1}\ \text{to}\ 2^{n-1}-1
Shift left by k :: N\times2^{k}
Shift right by k :: \left\lfloor\frac{N}{2^{k}}\right\rfloor
MUL with a byte :: AX=AL\times\text{operand}
DIV with a byte :: AL=\left\lfloor\frac{AX}{\text{operand}}\right\rfloor,\quad AH=\text{remainder}
""", r"""
The **instruction set architecture (ISA)** is the contract between hardware and software: the instructions, registers, data types and addressing modes that a program may use.

# 5.1 Form of an instruction
`opcode` says what to do; the `operands` say with what. In Intel form the **destination comes first**: MOV AX, BX copies BX **into** AX. An 8086 instruction has 1 to 6 bytes.

# 5.2 Addressing modes
| Mode | Example | Where is the operand?
| Immediate | MOV AX, 1234H | in the instruction
| Register | MOV AX, BX | in a register
| Direct | MOV AX, [1234H] | at the given address
| Register indirect | MOV AX, [BX] | at the address in BX, SI, DI or BP
| Based | MOV AX, [BX+4] | base + displacement
| Indexed | MOV AX, [SI+10H] | index + displacement
| Based indexed | MOV AX, [BX+SI+2] | base + index + displacement
| Relative | JNZ NEXT | IP + a signed displacement
@Effective address
@Physical address of data
Use SS in place of DS when BP is the base.
ex: address of an operand
DS = 3000H, BX = 1200H, SI = 0040H. MOV AL, [BX+SI+08H].
$ EA&=1200_{16}+0040_{16}+08_{16}=1248_{16}
$ PA&=30000_{16}+1248_{16}=31248_{16}
ans: the byte at 31248H

# 5.3 Order of bytes
Intel processors are **little-endian**: the **low** byte is at the **low** address.
@Little-endian word
So 1234H is stored as 34H, 12H.

# 5.4 Groups of instructions
| Group | Instructions
| Data transfer | MOV, PUSH, POP, XCHG, IN, OUT, LEA
| Arithmetic | ADD, ADC, SUB, SBB, INC, DEC, MUL, DIV, CMP, NEG
| Logic | AND, OR, XOR, NOT, TEST
| Shift and rotate | SHL, SHR, SAR, ROL, ROR, RCL, RCR
| Branch | JMP, JZ, JNZ, JC, JA, JB, JG, JL, LOOP, CALL, RET
| String | MOVSB, LODSB, STOSB, CMPSB, SCASB, REP
| Control | CLC, STC, CLI, STI, HLT, NOP
**CMP** is a SUB that keeps only the flags. **TEST** is an AND that keeps only the flags. MOV does not change flags.
**After CMP:** use JA and JB for **unsigned** numbers, and JG and JL for **signed** ones.

# 5.5 Working on bits
- **AND** with 0 clears a bit. **OR** with 1 sets a bit. **XOR** with 1 flips a bit.
- XOR AX, AX is a short way to make AX zero.
Shifts multiply and divide by powers of two.
@Shift left by k
@Shift right by k
**SHR** fills with 0 (unsigned). **SAR** copies the sign bit (signed).
ex: a mask
Clear the high half of AL = B7H.
$ 1011\,0111_2\ \mathrm{AND}\ 0000\,1111_2=0000\,0111_2
ans: AND AL, 0FH gives 07H

The **carry flag** gets the last bit that was shifted out. **ROL** and **ROR** turn the bits in a circle; **RCL** and **RCR** turn them through the carry flag. SHL AX, 1 and then RCL DX, 1 shift a 32-bit number.
**Numbers larger than a register** are added in parts: ADD for the low words, then ADC for the high words, so that the carry goes along.
ex: a 32-bit sum
DX:AX = 0001 F000H and CX:BX = 0002 3000H.
$ F000_{16}+3000_{16}&=1\,2000_{16}
So AX = 2000H and CF = 1.
$ 0001_{16}+0002_{16}+1&=0004_{16}
ans: DX:AX = 0004 2000H, with ADD AX, BX and then ADC DX, CX

# 5.6 Signed numbers, MUL and DIV
@Two's complement
@Range of signed numbers
MUL and IMUL double the size of the result; DIV and IDIV give a quotient and a remainder.
@MUL with a byte
@DIV with a byte
If the quotient does not fit in AL, a **divide error** (type 0) occurs.

tip: Key ideas
- Brackets mean "the contents of memory at".
- Destination first in Intel form.
- Little-endian: low byte, low address.
- AND clears, OR sets, XOR flips.

trap:
- MOV AX, BX and MOV AX, [BX] are different.
- Two memory operands in one MOV are not allowed.
- Using JG for unsigned numbers.
- Forgetting that MUL overwrites AH (or DX).
""".replace("`opcode`", "The **opcode**").replace("`operands`", "**operands**"), r"""
Which addressing mode is MOV AX, 1234H? :: Immediate :: Direct :: Register :: Indexed :: The number itself is in the instruction.
Which addressing mode is MOV AX, [BX]? :: Register indirect :: Register :: Direct :: Immediate :: BX holds the address.
Which addressing mode is MOV AX, [1234H]? :: Direct :: Immediate :: Relative :: Based :: The address is in the instruction.
Which addressing mode is used by JNZ LOOP1? :: Relative :: Direct :: Immediate :: Based indexed :: A signed displacement is added to IP.
In Intel form, SUB AX, BX puts the result in :: AX :: BX :: both :: FLAGS only :: The destination comes first.
Little-endian means that the low byte is stored :: at the lower address :: at the higher address :: in the high half of a register :: in the stack only :: 1234H is stored as 34H, 12H.
Which instruction compares two numbers without changing them? :: CMP :: SUB :: XCHG :: NEG :: It only sets the flags.
Which instruction clears selected bits? :: AND :: OR :: XOR :: NOT :: With 0 in those places.
Which instruction flips selected bits? :: XOR :: AND :: OR :: TEST :: With 1 in those places.
Which shift is correct for dividing a signed number by 2? :: SAR :: SHR :: ROR :: RCR :: It copies the sign bit.
After MUL BL, the product is in :: AX :: AL only :: BX :: DX :: AL is multiplied by BL.
After DIV BL, the remainder is in :: AH :: AL :: DX :: BL :: The quotient is in AL.
Which jump is for unsigned "greater than"? :: JA :: JG :: JL :: JZ :: Jump if above.
Which pair is NOT allowed in one MOV of the 8086? :: Memory to memory :: Register to register :: Memory to register :: Immediate to register :: One of the operands must be a register or a number.
LEA BX, TABLE loads into BX :: the address of TABLE :: the contents of TABLE :: the size of TABLE :: the segment :: Load effective address.
With BP as a base, which segment is used? :: SS :: DS :: ES :: CS :: BP is meant for the stack.
Which instructions change no flags? :: MOV :: ADD :: AND :: CMP :: Data transfers leave the flags alone, except POPF and SAHF.
""")
@c.t(5)
def eaq(r):
    b, i, d, s = r.randrange(0x100, 0x3000, 0x10), r.randrange(0, 0x200, 4), r.choice([2, 4, 8, 0x10, 0x20]), r.randrange(0x1000, 0x9000, 0x100); ea = b + i + d; k = r.random() < .5
    return H("DS = ‹hx(s)›, BX = ‹hx(b)›, SI = ‹hx(i)›. Find the ‹'effective' if k else 'physical'› address in MOV AL, [BX+SI+‹hx(d,2)›].", ea if k else s * 16 + ea, [b + i, b + d, b + i * 2 + d] if k else [s * 16 + b + i, s + ea, s * 16 + b + d], 4 if k else 5, "EA = ‹hx(b)› + ‹hx(i)› + ‹hx(d,2)› = ‹hx(ea)›. " + ("The answer is ‹ANS›." if k else "PA = ‹hx(s*16,5)› + ‹hx(ea)› = ‹ANS›."))
@c.t(5)
def endi(r):
    a, x, y = r.randrange(0x100, 0x2000, 2), r.randrange(256), r.randrange(256); k = r.random() < .5; v = y * 256 + x
    return H("Address ‹hx(a)› holds ‹hx(x,2)› and ‹hx(a+1)› holds ‹hx(y,2)›. What is in AX after MOV AX, [‹hx(a)›]?", v, [x * 256 + y, y * 256, x], 4, "The low address goes to AL and the next one to AH: ‹ANS›.") if k else H("AX = ‹hx(v)›. After MOV [‹hx(a)›], AX, which byte is at address ‹hx(a+1)›?", y, [x, x ^ y, (x + y) & 255], 2, "The high byte is at the higher address: ‹ANS›.")
@c.t(5)
def logicq(r):
    a, m, o = r.randrange(256), r.choice([0x0F, 0xF0, 0x55, 0xAA, 0x81, 0x3C, 0x07]), r.choice(["AND", "OR", "XOR"]); f = {"AND": a & m, "OR": a | m, "XOR": a ^ m}; return H("AL = ‹hx(a,2)›. What is in AL after ‹o› AL, ‹hx(m,2)›?", f[o], [f[x] for x in f if x != o] + [~f[o] & 255], 2, "‹bn(a)› ‹o› ‹bn(m)› = ‹bn(f[o])›, or ‹ANS›.")
@c.t(5)
def shiftq(r):
    a, k = r.randrange(0x11, 0x100), r.choice([1, 2, 3, 4]); o = r.choice(["SHL", "SHR", "SAR", "ROL", "ROR"]); f = {"SHL": a << k & 255, "SHR": a >> k, "SAR": ((a - 256 if a > 127 else a) >> k) & 255, "ROL": (a << k | a >> 8 - k) & 255, "ROR": (a >> k | a << 8 - k) & 255}
    return H("AL = ‹hx(a,2)› and CL = ‹k›. What is in AL after ‹o› AL, CL?", f[o], [f[x] for x in ("SHL", "ROL", "SHR", "ROR", "SAR") if x != o], 2, "‹bn(a)› becomes ‹bn(f[o])›: ‹dict(SHL='zeros come in from the right',SHR='zeros come in from the left',SAR='the sign bit is copied',ROL='bits that leave on the left come in on the right',ROR='bits that leave on the right come in on the left')[o]›. The answer is ‹ANS›.")
@c.t(5)
def twos(r):
    n, k = r.randrange(1, 128), r.random() < .5; v = 256 - n; return H("Write −‹n› as an 8-bit two's complement number.", v, [n, 255 - n, 128 + n if n < 128 else 0], 2, "‹n› = ‹hx(n,2)›. Flip the bits and add 1: ‹ANS›.") if k else I("AL = ‹hx(v,2)›. What is its value as a signed number, without the minus sign?", n, [v, 255 - n if n < 127 else 1, abs(v - 128)], "", "The sign bit is 1. ‹256› − ‹v› = ‹n›, so AL holds −‹n›. The answer is ‹ANS›.")
@c.t(5)
def mulq(r):
    a, b = r.randrange(5, 256), r.randrange(3, 256); return H("AL = ‹hx(a,2)› and BL = ‹hx(b,2)›. What is in AX after MUL BL?", a * b, [a * b & 255, a + b, (a * b >> 8) + ((a * b & 255) << 8)], 4, "‹a› × ‹b› = ‹a*b› = ‹ANS›.")
@c.t(5)
def divq(r):
    b = r.randrange(5, 60); q, m = r.randrange(5, 200), r.randrange(b); a = b * q + m; f = lambda x, y: f"AL = {x:02X}H, AH = {y:02X}H"; return Mc("AX = ‹hx(a)› and BL = ‹hx(b,2)›. What are AL and AH after DIV BL?", [f(q, m), f(m, q), f(q + 1, m), f(q, (m + 1) % b)], "‹a› ÷ ‹b› = ‹q›, remainder ‹m›. The quotient goes to AL and the remainder to AH.")
@c.t(5)
def rang(r):
    n, k = r.choice([4, 8, 12, 16]), r.random() < .5; a, b = 2 ** (n - 1), 2 ** n; f = lambda x, y: f"{x:,} to {y:,}".replace("-", "−"); return Mc("What is the range of ‹n›-bit ‹'signed (two\\'s complement)' if k else 'unsigned'› numbers?", [f(-a, a - 1) if k else f(0, b - 1), f(-a + 1, a) if k else f(1, b), f(0, b - 1) if k else f(-a, a - 1), f(-b, b - 1)], r"There are \(2^{‹n›}=‹b›\) values" + (", half of them negative." if k else ", and the first is 0."))
c.cases(5, "Name the addressing mode of the source in {}.", {"Immediate": "MOV CX, 100|ADD AL, 5|AND BL, 0FH", "Register": "MOV DS, AX|ADD CX, DX", "Direct": "MOV AL, [2000H]|ADD BX, [0150H]", "Register indirect": "MOV AL, [SI]|ADD CX, [BX]", "Based indexed": "MOV AL, [BX+DI]|MOV DX, [BP+SI+6]", "Indexed": "MOV AL, [SI+20H]|MOV AX, [DI+100H]"}, "It is {k}.")
c.cases(5, "To which group does {} belong?", {"Data transfer": "XCHG|PUSH|LEA|IN", "Arithmetic": "ADC|DEC|CMP|NEG", "Logic": "TEST|NOT|XOR", "Shift and rotate": "SAR|RCL", "Branch": "LOOP|CALL|JNZ", "String": "MOVSB|SCASB"}, "It is in the {k} group.")

# ---------------------------------------------------------------- M6
c.module(6, "Assembly programming", "Assembly", "8086 Family User's Manual, Ch. 2", r"""
Write programs with loops, decisions and subroutines
Trace a program and give the final contents of the registers
Follow the stack through PUSH, POP, CALL and RET
Compute the time of a delay loop
""", r"""
Stack after a PUSH :: SP_{new}=SP-2
Stack after a POP :: SP_{new}=SP+2
Clocks of a loop :: n=c_{setup}+N\,c_{body}-c_{exit}
Delay time :: t=\frac nf
Loop count for a delay :: N\approx\frac{t\,f}{c_{body}}
ASCII digit :: \text{ASCII}=\text{digit}+30_{16}
Address of an array element :: A=A_0+i\times\text{size}
""", r"""
Assembly language gives one line for each machine instruction. An **assembler** changes it into machine code. It is used for start-up code, drivers and short fast parts.

# 6.1 A program and its parts
Each line has: **label: mnemonic operands ; comment**.
| Directive | Meaning
| DB, DW, DD | define a byte, a word, a double word
| EQU | gives a name to a number
| ORG | sets the address
| SEGMENT, ENDS, ASSUME | segments
| PROC, ENDP | a procedure
| END | end of the program
Directives are orders to the assembler; they make no machine code by themselves.
**Program 1.** Add ten bytes.
1. MOV SI, OFFSET LIST ; SI points to the first byte
2. MOV CX, 10 ; ten times
3. XOR AX, AX ; sum = 0
4. NEXT: ADD AL, [SI] ; add one byte
5. ADC AH, 0 ; keep the carry
6. INC SI ; next byte
7. LOOP NEXT ; CX = CX − 1; repeat while CX is not 0
@Address of an array element
where: A_0 = first address ; i = index, from 0

# 6.2 Decisions
!flow | A loop with a test, as a flowchart. | 250
**CMP** and a conditional jump make an "if".
| Meaning | Unsigned | Signed
| equal | JE (JZ) | JE (JZ)
| not equal | JNE (JNZ) | JNE (JNZ)
| greater | JA | JG
| less | JB (JC) | JL
| greater or equal | JAE (JNC) | JGE
| less or equal | JBE | JLE
**Program 2.** Find the largest of ten unsigned bytes.
1. MOV SI, OFFSET LIST
2. MOV CX, 9 ; nine comparisons
3. MOV AL, [SI] ; the first is the largest so far
4. NEXT: INC SI
5. CMP AL, [SI]
6. JAE SKIP ; AL is still the largest
7. MOV AL, [SI] ; a new largest
8. SKIP: LOOP NEXT
For signed bytes, use JGE in line 6.
Conditional jumps of the 8086 are **short**: −128 to +127 bytes.

# 6.3 The stack
The stack is **last in, first out (LIFO)**. It grows **down**.
@Stack after a PUSH
@Stack after a POP
**CALL** pushes the return address (IP; for a far call also CS), then jumps. **RET** pops it. Every PUSH needs its POP, in the **opposite** order.
ex: swap through the stack
AX = 1111H, BX = 2222H. PUSH AX, PUSH BX, POP AX, POP BX.
The last one in was 2222H, so it goes to AX. Then 1111H goes to BX.
ans: AX = 2222H, BX = 1111H, and SP is as before

**Passing data to a procedure:** in registers (fast), in memory variables, or on the stack. High-level languages use the stack, with BP as the pointer to the data.

# 6.4 Delay loops
Each instruction takes a known number of clocks. On the 8086: MOV register, number = 4; NOP = 3; DEC = 2 or 3; LOOP = 17 when it jumps and 5 when it ends.
@Clocks of a loop
where: c_{setup} = clocks before the loop ; N = times through the loop ; c_{body} = clocks each time ; c_{exit} = clocks saved the last time (17 − 5 = 12 for LOOP)
@Delay time
ex: a delay
MOV CX, 5000; L: NOP; LOOP L, at 5 MHz.
$ n&=4+5000(3+17)-12=99\,992
$ t&=\frac{99\,992}{5\times10^6}=20.0\ \mathrm{ms}
ans: 20 ms
Turned round, this gives the count for a delay that you need.
@Loop count for a delay
Delay loops keep the CPU busy. A **timer** (module 8) is better.

# 6.5 Characters and numbers
@ASCII digit
So the digit 7 is sent to a screen as 37H. Capital letters start at 41H, and small letters at 61H (20H more).
**BCD** puts one decimal digit in 4 bits. After ADD with packed BCD numbers, **DAA** corrects the result: it adds 6 to a half that is above 9 or gave a carry.

# 6.6 Good habits
- Write a comment for the purpose, not for the obvious.
- Save registers in a procedure (PUSH at the start, POP at the end).
- Use names (EQU) in place of numbers.
- Test the limits: 0, 1, the largest value.

tip: Key ideas
- LOOP uses CX, and it subtracts first.
- PUSH: SP − 2. POP: SP + 2.
- The last value pushed comes out first.
- Time = clocks ÷ frequency.

trap:
- Starting LOOP with CX = 0: it runs 65,536 times.
- Pops in the wrong order.
- A CALL without RET.
- Adding BCD numbers without DAA.
""", r"""
What does LOOP NEXT do? :: Decreases CX and jumps if it is not 0 :: Decreases AX and jumps if it is 0 :: Jumps always :: Increases CX :: CX is the counter.
The stack of the 8086 grows :: toward lower addresses :: toward higher addresses :: in both directions :: only in ROM :: PUSH lowers SP by 2.
The stack is a memory of the type :: last in, first out :: first in, first out :: random access only :: read only :: LIFO.
What does CALL put on the stack? :: The return address :: The flags :: AX :: The address of the procedure :: RET takes it back.
Which directive reserves bytes? :: DB :: EQU :: ORG :: PROC :: Define byte.
Which directive gives a name to a constant? :: EQU :: DB :: ENDS :: DW :: It uses no memory.
What changes assembly language into machine code? :: Assembler :: Compiler :: Linker :: Debugger :: A linker joins object files.
The ASCII code of the digit 5 is :: 35H :: 05H :: 45H :: 53H :: Digit + 30H.
Which instruction corrects the result of a packed BCD addition? :: DAA :: ADC :: AAD :: NEG :: Decimal adjust after addition.
LOOP starts with CX = 0. How many times does the body run? :: 65,536 :: 0 :: 1 :: 256 :: CX becomes FFFFH first.
Which jump follows CMP AX, BX to act when AX = BX? :: JE :: JNE :: JA :: JL :: Zero flag = 1.
A conditional jump of the 8086 can reach :: −128 to +127 bytes :: the whole 1 MB :: 64 KB forward only :: 16 bytes :: The displacement has 8 bits.
Directives such as DB and ORG are orders to the :: assembler :: CPU :: linker :: user :: They are not machine instructions.
Why must a procedure save the registers that it uses? :: The caller may still need them :: To make it faster :: The assembler requires it :: To free the bus :: PUSH at the start and POP at the end.
The best way to make AX zero in one short instruction is :: XOR AX, AX :: MOV AX, BX :: OR AX, AX :: CMP AX, 0 :: OR AX, AX does not change AX.
Which prefix repeats a string instruction CX times? :: REP :: LOOP :: DUP :: ORG :: For example REP MOVSB.
A program finds errors at run time step by step with a :: debugger :: linker :: loader :: compiler :: It shows registers and memory.
""")
@c.t(6)
def trace1(r):
    a, b, n = r.randrange(1, 40), r.randrange(1, 20), r.randrange(3, 12); v = (a + b * n) & 255; return H("MOV AL, ‹hx(a,2)›; MOV CX, ‹n›; L1: ADD AL, ‹hx(b,2)›; LOOP L1. What is in AL at the end?", v, [(a + b * (n - 1)) & 255, (a + b * (n + 1)) & 255, a + b], 2, "‹b› is added ‹n› times: ‹a› + ‹n›(‹b›) = ‹a+b*n› = ‹ANS›.")
@c.t(6)
def trace2(r):
    x, y, z = r.sample(range(0x1000, 0xF000, 0x111), 3); p = r.random() < .5; f = lambda v: f"{v:04X}H"; return Mc("AX = ‹f(x)›, BX = ‹f(y)›, CX = ‹f(z)›. PUSH AX; PUSH BX; PUSH CX; POP AX; POP ‹'BX' if p else 'CX'›; POP ‹'CX' if p else 'BX'›. What is in ‹'CX' if p else 'BX'›?", [f(x), f(y), f(z), "0000H"], "The stack gives back CX first, then BX, then AX. The third POP gets the old AX, ‹f(x)›.")
@c.t(6)
def spq(r):
    s, a = r.randrange(0x100, 0x2000, 2), r.randrange(4, 9); b = r.randrange(2, a); v = s - 2 * a + 2 * b; return H("SP = ‹hx(s)›. What is SP after ‹a› PUSH and ‹b› POP instructions?", v, [s + 2 * a - 2 * b, s - a + b, s - 2 * a], 4, "‹a› pushes take ‹2*a› bytes and ‹b› pops give back ‹2*b›: ‹ANS›.")
@c.t(6)
def dly(r):
    N_, k, f = r.choice([1000, 2000, 5000, 10000, 20000, 50000]), r.choice([1, 2, 3, 5]), r.choice([4, 5, 8, 10]); b = 3 * k + 17; n = 4 + N_ * b - 12
    return N(r"MOV CX, ‹N_›; L: ‹'; '.join(['NOP']*k)›; LOOP L. MOV takes 4 clocks, NOP 3, and LOOP 17 (5 at the end). Find the delay at ‹f› MHz.", n / f / 1e3, [N_ * 3 * k / f / 1e3, N_ * 17 / f / 1e3, n / f / 1e3 * 2, N_ / f / 1e3], "ms", r"\(n=4+‹N_›(‹b›)-12=‹n›\). \(t=\frac{‹n›}{‹f›\times10^6}=\)‹ANS›.")
@c.t(6)
def cntq(r):
    t, f, b = r.choice([1, 2, 5, 10, 20]), r.choice([4, 5, 8, 10]), r.choice([20, 23, 26]); v = round(t * 1e3 * f / b)
    if v > 65535: return cntq(r)
    return I("A delay loop takes ‹b› clocks each time at ‹f› MHz. About how many times must it run for ‹t› ms?", v, [v * 10, v // 10, round(t * 1e3 * b / f), v * 2], "", r"\(\frac{(‹t›\times10^{-3})(‹f›\times10^6)}{‹b›}\approx\)‹ANS›.")
@c.t(6)
def elem(r):
    a, i, s = r.randrange(0x100, 0x3000, 0x10), r.randrange(3, 40), r.choice([1, 2, 4]); return H("An array of ‹{1:'bytes',2:'words',4:'double words'}[s]› starts at offset ‹hx(a)›. Find the offset of element number ‹i› (the first one is number 0).", a + i * s, [a + (i - 1) * s, a + i, a + i * 8 if s != 8 else a, a + (i + 1) * s], 4, r"\(‹i›\times‹s›=‹i*s›\) bytes, which is ‹hx(i*s,2)›. ‹hx(a)› + ‹hx(i*s,2)› = ‹ANS›.")
@c.t(6)
def bcd(r):
    a, b = r.randrange(11, 60), r.randrange(11, 60); f = lambda n: int(str(n % 100), 16); s = f(a) + f(b) & 255; v = f(a + b); return H("AL = ‹f(a):02X›H and BL = ‹f(b):02X›H hold packed BCD numbers. What is in AL after ADD AL, BL and DAA?".replace("‹f(a):02X›H", "‹hx(f(a),2)›").replace("‹f(b):02X›H", "‹hx(f(b),2)›"), v, [s, s + 6 & 255, a + b & 255], 2, "In decimal, ‹a› + ‹b› = ‹a+b›. ADD gives ‹hx(s,2)› and DAA changes it to ‹ANS›.")
@c.t(6)
def ifq(r):
    a, b = r.sample([5, 0x20, 0x7F, 0x80, 0x9C, 0xF0, 0xFF, 1], 2); sg = lambda x: x - 256 if x > 127 else x; j, t = r.choice([("JA", a > b), ("JB", a < b), ("JG", sg(a) > sg(b)), ("JL", sg(a) < sg(b))]); u = j in ("JA", "JB")
    return Mc("AL = ‹hx(a,2)›. After CMP AL, ‹hx(b,2)›, does ‹j› jump?", ["Yes" if t else "No", "No" if t else "Yes", "Only if CF = 1 and ZF = 1", "It depends on AH"], "‹j› is for ‹'unsigned' if u else 'signed'› numbers: ‹a if u else sg(a)› and ‹b if u else sg(b)›.")
@c.t(6)
def cnt(r):
    n, k = r.choice([5, 8, 10, 12, 20]), r.choice([1, 2, 5]); m = -(-100 // k); a, b = r.choice([3, 4, 5, 10]), r.choice([4, 6, 8, 15]); return I("An outer loop runs ‹a› times. Inside it, an inner loop runs ‹b› times. How many times is an instruction in the inner loop carried out?", a * b, [a + b, a * (b - 1), (a + 1) * b], "times", r"\(‹a›\times‹b›=\)‹ANS›.")
c.cases(6, "What is this line for: {}?", {"Reserve memory": "BUF DB 20 DUP(0)|TOTAL DW ?", "Name a constant": "MAX EQU 100", "Set the address": "ORG 100H", "Call a procedure": "CALL DELAY", "Mark the end": "END START"}, "Its use: {k}.")
