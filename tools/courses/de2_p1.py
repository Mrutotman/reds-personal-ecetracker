from de2_core import *

c.module(1, "8085 architecture: registers, ALU, control unit and flags", "8085 architecture", "Week 2. Intel 8085 data sheet; Technobyte 8085 course; syllabus reading: Godse and Godse", r"""
Tell a microprocessor from a microcontroller
Describe the registers, the ALU and the control unit of the 8085
Find the flags after an addition or a subtraction
Compute T-states, machine cycles and execution time
""", r"""
Addressable memory :: N=2^{n}\ \text{locations},\qquad n=\text{address lines}
Clock of the 8085 :: f_{CPU}=\frac{f_{crystal}}{2}
Length of a T-state :: T=\frac{1}{f_{CPU}}
Execution time :: t=(\text{number of T-states})\times T
Register pair :: HL=H\times100_{16}+L
Two's complement :: -N=\overline N+1
Range of signed numbers :: -2^{n-1}\ \text{to}\ 2^{n-1}-1
Flag register :: T: bits D7 to D0 are S, Z, –, AC, –, P, –, CY
Program status word :: T: PSW is the accumulator (high byte) together with the flags (low byte)
""", r"""
A **microprocessor** is a CPU on one chip. It reads instructions from memory, one after another, and carries them out. It needs memory and I/O chips around it. A **microcontroller** has the CPU, memory and I/O on **one** chip.
| | Microprocessor | Microcontroller
| Memory and I/O | outside | inside
| Use | general computers | one job inside a product
| Cost and power | higher | low
| Example | 8085, PC processors | STM32F4, ATmega328P

# 1.1 The 8085 at a glance
The Intel 8085 (1976) is an **8-bit** processor: its ALU and data bus have 8 bits. It is simple enough to understand completely, which is why courses still start with it.
- **16 address lines**, so 64 KB of memory
- 40 pins, one +5 V supply
- a clock generator inside, and five interrupt pins
- serial pins SID and SOD
@Addressable memory
!i8085 | Main blocks of the 8085. | 580

# 1.2 Registers
| Register | Bits | Use
| **A** (accumulator) | 8 | one operand and the result of the ALU
| B, C, D, E, H, L | 8 each | general use; pairs **BC, DE, HL** hold 16 bits
| Flags | 8 | five flags are used
| **PC** (program counter) | 16 | address of the next byte to fetch
| **SP** (stack pointer) | 16 | top of the stack
| W, Z, temporary | 8 | inside use only; the programmer cannot reach them
HL is the most important pair, because it points to memory (the operand called **M**).
@Register pair
@Program status word

# 1.3 The ALU and the flags
The **arithmetic logic unit** adds, subtracts, and does AND, OR, XOR and compare. One operand is always in A, and the result returns to A.
@Flag register
| Flag | Is 1 when
| **S** sign | bit 7 of the result is 1
| **Z** zero | the result is 00H
| **AC** auxiliary carry | there is a carry from bit 3 to bit 4 (used by DAA)
| **P** parity | the result has an **even** number of 1s
| **CY** carry | there is a carry out of bit 7, or a borrow
ex: flags of an addition
A = 9BH, and 8AH is added.
$ 9B_{16}+8A_{16}&=125_{16}
The result in A is 25H = 0010 0101. CY = 1 (carry out), Z = 0, S = 0, P = 0 (three 1s), and AC = 1 (B + A is more than F).
ans: A = 25H; S 0, Z 0, AC 1, P 0, CY 1
INR and DCR change all flags **except CY**. Data transfer instructions (MOV, MVI, LDA) change none.

# 1.4 Signed numbers
Negative numbers are stored in two's complement.
@Two's complement
@Range of signed numbers
So one byte holds −128 to +127, or 0 to 255 without a sign.

# 1.5 The control unit
The **program control unit** has the instruction register, the decoder, and the timing and control circuit. It does this again and again:
1. **Fetch**: PC goes to the address bus; the opcode comes back; PC goes up by 1.
2. **Decode**: which instruction is it?
3. **Execute**: read more bytes if needed, work, and store the result.

# 1.6 Clock, T-states and machine cycles
@Clock of the 8085
@Length of a T-state
One **T-state** is one clock period. Several T-states make a **machine cycle**, and one to five machine cycles make an **instruction cycle**.
| Machine cycle | T-states
| Opcode fetch | 4 (6 for a few instructions)
| Memory read | 3
| Memory write | 3
| I/O read | 3
| I/O write | 3
| Interrupt acknowledge | 3 or more
@Execution time
ex: time of an instruction
STA 2050H needs an opcode fetch, two memory reads (the address) and one memory write. The crystal is 6 MHz.
$ 4+3+3+3&=13\ \text{T-states}
$ T&=\frac{1}{3\ \mathrm{MHz}}=333\ \mathrm{ns}
$ t&=13(333\ \mathrm{ns})=4.33\ \mathrm{\mu s}
ans: 4.33 μs

tip: Key ideas
- 8 data bits, 16 address bits, 64 KB.
- A takes part in every ALU operation. HL points to memory.
- P = 1 for an **even** number of 1s.
- CPU clock = crystal ÷ 2.

trap:
- Using the crystal frequency as the clock.
- Thinking that INR changes the carry flag.
- Mixing up AC and CY.
- Calling the 8085 a 16-bit processor because of its address bus.
""".replace("| | Microprocessor", "| &nbsp; | Microprocessor"), r"""
The 8085 is an 8-bit processor because :: its ALU and data bus have 8 bits :: it has 8 registers :: it has 8 address lines :: it works at 8 MHz :: The address bus has 16 bits.
How much memory can the 8085 address? :: 64 KB :: 1 MB :: 16 KB :: 256 bytes :: It has 16 address lines.
Which register takes part in almost every ALU operation? :: Accumulator :: Program counter :: Stack pointer :: Register B :: The result also returns to A.
Which register pair usually points to memory? :: HL :: BC :: DE :: SP :: The operand M means the memory at the address in HL.
How many flags does the 8085 use? :: 5 :: 8 :: 3 :: 9 :: S, Z, AC, P and CY.
The parity flag of the 8085 is 1 when the result has :: an even number of 1s :: an odd number of 1s :: no 1s at all, only :: a 1 in bit 0 :: Even parity.
Which flag does INR not change? :: CY :: Z :: S :: P :: INR and DCR leave the carry flag as it is.
The clock of the 8085 is :: half of the crystal frequency :: equal to the crystal frequency :: twice the crystal frequency :: one third of the crystal frequency :: A 6 MHz crystal gives 3 MHz.
How many T-states does a normal opcode fetch take? :: 4 :: 3 :: 1 :: 13 :: Other machine cycles take 3.
Which part tells the other parts what to do and when? :: Timing and control unit :: ALU :: Accumulator :: Address latch :: It works with the instruction decoder.
PSW is made of :: the accumulator and the flags :: H and L :: PC and SP :: B and C :: Program status word.
What does the program counter hold? :: The address of the next byte to fetch :: The number of instructions :: The result of the ALU :: The top of the stack :: It goes up by itself after each fetch.
A microcontroller, compared with a microprocessor, :: has memory and I/O on the same chip :: has no ALU :: needs more outside chips :: cannot run a program :: It is meant for one job in a product.
Which flag is used by DAA for BCD work? :: AC :: S :: Z :: P :: Together with CY.
Which registers can the programmer NOT use? :: W and Z :: B and C :: H and L :: D and E :: They are temporary registers inside.
Which supply does the 8085 need? :: +5 V only :: +12 V and −5 V :: 3.3 V only :: 1.8 V :: The 8080 needed three supplies.
""")
SZ = [(1, 0x400), (2, 0x800), (4, 0x1000), (8, 0x2000), (16, 0x4000), (32, 0x8000)]
def fl85(d): return f"S={d['SF']}, Z={d['ZF']}, P={d['PF']}, CY={d['CF']}"
@c.t(1)
def flg(r):
    a, b = r.randrange(0x10, 0x100), r.randrange(0x10, 0x100); s = r.random() < .4; R, F = (sub8 if s else add8)(a, b); g = fl85; w = [{**F, "CF": 1 - F["CF"]}, {**F, "PF": 1 - F["PF"]}, {**F, "SF": 1 - F["SF"]}]
    return Mc("A = ‹hx(a,2)› and B = ‹hx(b,2)›. What are the flags after ‹'SUB' if s else 'ADD'› B?", [g(F), *map(g, w)], "A becomes ‹hx(R,2)› = ‹bn(R)›. It has ‹bin(R).count('1')› ones, so P = ‹F['PF']›. There is ‹'a' if F['CF'] else 'no'› ‹'borrow' if s else 'carry'›, so CY = ‹F['CF']›.")
@c.t(1)
def acq(r):
    a, b = r.randrange(0x10, 0x100), r.randrange(0x10, 0x100); R, F = add8(a, b); f = lambda x, y: f"A = {x:02X}H, AC = {y}"; k = F["AF"]
    return Mc("A = ‹hx(a,2)› and ‹hx(b,2)› is added. Find the new A and the auxiliary carry flag.", [f(R, k), f(R, 1 - k), f((a - b) & 255, k), f((R + 16) & 255, 1 - k)], "The low digits ‹f'{a&15:X}'› + ‹f'{b&15:X}'› ‹'give a carry to bit 4' if k else 'give no carry'›. The sum is ‹hx(a+b,3 if a+b>255 else 2)›, and A keeps the last two digits.")
@c.t(1)
def psw(r):
    a, f_ = r.randrange(256), None; S, Z, A_, P_, C_ = [r.randrange(2) for _ in range(5)]; Z = 0 if S else Z; v = S << 7 | Z << 6 | A_ << 4 | P_ << 2 | C_; return B("The flags are S = ‹S›, Z = ‹Z›, AC = ‹A_›, P = ‹P_› and CY = ‹C_›. What is in the flag register (unused bits are 0)?", v, [S << 4 | Z << 3 | A_ << 2 | P_ << 1 | C_, v ^ 0x44, v ^ 0x81], 8, "The order is S Z 0 AC 0 P 0 CY: ‹ANS›.")
TS = {"MOV B, C": (4, "one opcode fetch"), "MOV A, M": (7, "4 + 3 (memory read)"), "MVI A, 05H": (7, "4 + 3"), "LXI H, 2000H": (10, "4 + 3 + 3"), "LDA 2050H": (13, "4 + 3 + 3 + 3"), "STA 2050H": (13, "4 + 3 + 3 + 3"), "ADD B": (4, "one opcode fetch"), "ADD M": (7, "4 + 3"), "IN 01H": (10, "4 + 3 + 3 (I/O read)"), "OUT 02H": (10, "4 + 3 + 3 (I/O write)"), "JMP 2000H": (10, "4 + 3 + 3"), "MVI M, 10H": (10, "4 + 3 + 3"), "SHLD 2050H": (16, "4 + 3 + 3 + 3 + 3")}
@c.t(1)
def tst(r):
    i = r.choice(list(TS)); v, w = TS[i]; x = r.choice([4, 6, 6.144, 5, 10]); k = r.random() < .4; return I("How many T-states does ‹i› take?", v, [v + 3, v - 3 if v > 4 else 3, v + 6], "T-states", "The machine cycles are ‹w›: ‹ANS›.") if k else N(r"How long does ‹i› (‹v› T-states) take in an 8085 with a \(‹x›\) MHz crystal?", v / (x / 2), [v / x, v / (2 * x), v * x / 2 / 10, 3 * v / x], r"\mu s", r"The clock is \(\frac{‹x›}{2}=‹x/2›\) MHz. \(\frac{‹v›}{‹x/2›\times10^6}=\)‹ANS›.")
@c.t(1)
def prgt(r):
    L = r.sample(list(TS), 3); return _prgt(L, sum(TS[i][0] for i in L), r.choice([2, 2.5, 3, 3.072, 5]))
def _prgt(L, s, f):
    a, b = "; ".join(L), " + ".join(str(TS[i][0]) for i in L); return N(r"How long do these take at a clock of \(‹f›\) MHz: ‹a›?", s / f, [s / f * 2, s / f / 2, len(L) * 4 / f, s * f / 10], r"\mu s", r"T-states: ‹b› = ‹s›. \(\frac{‹s›}{‹f›\times10^6}=\)‹ANS›.")
@c.t(1)
def addrl(r):
    n = r.choice([10, 11, 12, 13, 14, 15, 16, 18, 20, 24]); k = r.random() < .5; f = lambda e: ks(2 ** e)
    return Mc("A processor has ‹n› address lines and stores one byte at each address. How much memory can it address?", [f(n), f(n - 1), f(n + 1), f(n + 2)], r"\(2^{‹n›}=‹2**n›\) bytes. This is ‹f(n)›.") if k else I("How many address lines are needed for ‹f(n)› of byte memory?", n, [n - 1, n + 1, 2 * n], "lines", r"\(2^{‹n›}=‹2**n›\), so ‹ANS›.")
@c.t(1)
def twos(r):
    n, k = r.randrange(1, 128), r.random() < .5; v = 256 - n; return H("Write −‹n› as an 8-bit two's complement number.", v, [n, 255 - n, 128 + n if n < 128 else 0], 2, "‹n› = ‹hx(n,2)›. Flip the bits and add 1: ‹ANS›.") if k else I("A = ‹hx(v,2)›. What is its value as a signed number, without the minus sign?", n, [v, 255 - n if n < 127 else 1, abs(v - 128)], "", "The sign bit is 1. ‹256› − ‹v› = ‹n›, so A holds −‹n›. The answer is ‹ANS›.")
@c.t(1)
def rang(r):
    n, k = r.choice([4, 8, 12, 16]), r.random() < .5; a, b = 2 ** (n - 1), 2 ** n; f = lambda x, y: f"{x:,} to {y:,}".replace("-", "−"); return Mc("What is the range of ‹n›-bit ‹'signed (two\\'s complement)' if k else 'unsigned'› numbers?", [f(-a, a - 1) if k else f(0, b - 1), f(-a + 1, a) if k else f(1, b), f(0, b - 1) if k else f(-a, a - 1), f(-b, b - 1)], r"There are \(2^{‹n›}=‹b›\) values" + (", half of them negative." if k else ", and the first is 0."))
c.cases(1, "Which part of the 8085 is meant: {}?", {"Accumulator": "it holds one operand and gets the result of the ALU", "Program counter": "it holds the address of the next byte to fetch", "Stack pointer": "it holds the address of the top of the stack", "Instruction decoder": "it finds out which instruction was fetched", "ALU": "it adds, subtracts and compares", "HL pair": "it points to the memory operand called M"}, "It is the {k}.")

# ---------------------------------------------------------------- M2
c.module(2, "8085 addressing modes and assembly language", "8085 assembly", "Week 2. Intel 8085 data sheet; Technobyte 8085 course; syllabus reading: Godse and Godse", r"""
Name the five addressing modes of the 8085
Use the data transfer, arithmetic, logic and branch instructions
Trace a program and follow the stack
Write loops and compute delays
""", r"""
Stack after a PUSH :: SP_{new}=SP-2
Stack after a POP :: SP_{new}=SP+2
T-states of an 8-bit delay loop :: n=7+14N-3
T-states of a 16-bit delay loop :: n=10+24N-3
Delay time :: t=\frac{n}{f_{CPU}}
Double add :: HL_{new}=HL+\text{pair}
Address of a table entry :: A=A_0+i
ASCII digit :: \text{ASCII}=\text{digit}+30_{16}
""", r"""
Assembly language gives one line for each machine instruction. The 8085 has 74 basic instructions, of **one, two or three bytes**.

# 2.1 Addressing modes
| Mode | Example | The data are
| Immediate | MVI A, 32H | in the instruction
| Register | MOV A, B | in a register
| Direct | LDA 2050H | at the address in the instruction
| Register indirect | MOV A, M | at the address in a pair (HL, BC or DE)
| Implied | CMA, RAL | known from the instruction itself
The length of an instruction depends on the data that it carries.
| Bytes | Example | Contents
| 1 | MOV A, B | opcode
| 2 | MVI A, 32H | opcode, data
| 3 | LDA 2050H | opcode, **low** byte 50H, **high** byte 20H

# 2.2 Data transfer
| Instruction | Meaning
| MOV r1, r2 | r1 gets a copy of r2
| MVI r, data | load a byte
| LXI rp, data16 | load a pair
| LDA, STA addr | A from memory, A to memory
| LDAX, STAX rp | A through BC or DE
| LHLD, SHLD addr | HL from memory, HL to memory (L first)
| XCHG | exchange HL and DE
| IN, OUT port | A from a port, A to a port

# 2.3 Arithmetic
ADD, ADC (with carry), ADI (immediate), SUB, SBB (with borrow), SUI, INR, DCR, INX, DCX, **DAD** (adds a pair to HL) and **DAA** (corrects BCD).
@Double add
INX and DCX work on a pair and change **no flags at all**. This is a famous trap in loops.
**DAA** after an addition of packed BCD: it adds 6 to a digit that is above 9 or gave a carry.

# 2.4 Logic and rotate
| Instruction | Use
| ANA, ANI | clear bits (AND with 0)
| ORA, ORI | set bits (OR with 1)
| XRA, XRI | flip bits; XRA A makes A = 0
| CMA | invert A
| CMP, CPI | compare: subtracts, but keeps only the flags
| RLC, RRC | rotate A in a circle
| RAL, RAR | rotate A through the carry
After **CMP r**: Z = 1 if A = r; CY = 1 if A is **less** than r.

# 2.5 Branches and loops
JMP; JZ, JNZ, JC, JNC, JP, JM, JPE, JPO; CALL and RET (with the same conditions); RST n; PCHL.
**Program 1.** Add five bytes that start at 2050H, and store the sum at 2060H.
1. LXI H, 2050H ; HL points to the first byte
2. MVI C, 05H ; five times
3. XRA A ; A = 0
4. NEXT: ADD M ; add one byte
5. INX H ; next address
6. DCR C ; one less
7. JNZ NEXT ; repeat until C is 0
8. STA 2060H ; store the sum
9. HLT
@Address of a table entry
where: A_0 = first address ; i = index, from 0

# 2.6 The stack and subroutines
The stack is a part of RAM that works **last in, first out**. Set it first: LXI SP, 27FFH. It grows **down**.
@Stack after a PUSH
@Stack after a POP
PUSH B stores B at SP − 1 and C at SP − 2. **CALL** pushes the address of the next instruction, and **RET** takes it back.
ex: swap through the stack
BC = 1234H and DE = 5678H. PUSH B, PUSH D, POP B, POP D.
The last pair in was 5678H, so it goes to BC. Then 1234H goes to DE.
ans: BC = 5678H and DE = 1234H

# 2.7 Delays
**Loop with one register:** MVI C, N (7 T); LOOP: DCR C (4 T); JNZ LOOP (10 T when it jumps, 7 T at the end).
@T-states of an 8-bit delay loop
**Loop with a pair:** LXI B, N (10 T); LOOP: DCX B (6 T); MOV A, B (4 T); ORA C (4 T); JNZ LOOP (10 or 7 T). MOV and ORA are needed, because DCX changes no flags.
@T-states of a 16-bit delay loop
@Delay time
ex: a delay
MVI C, FFH at 3 MHz.
$ n&=7+14(255)-3=3574
$ t&=\frac{3574}{3\times10^6}=1.19\ \mathrm{ms}
ans: 1.19 ms
@ASCII digit

tip: Key ideas
- M means the memory at HL.
- Low byte first in 3-byte instructions.
- DCR changes Z; DCX does not.
- CMP: CY = 1 when A is less.

trap:
- Testing a pair after DCX without ORA.
- Forgetting to load SP.
- Pops in the wrong order.
- Thinking that CMP changes A.
""", r"""
Which addressing mode is MVI A, 32H? :: Immediate :: Direct :: Register :: Implied :: The data byte is in the instruction.
Which addressing mode is MOV A, M? :: Register indirect :: Register :: Immediate :: Direct :: HL holds the address.
Which addressing mode is LDA 2050H? :: Direct :: Immediate :: Implied :: Register indirect :: The address is in the instruction.
Which addressing mode is CMA? :: Implied :: Direct :: Immediate :: Register indirect :: It always works on A.
How many bytes does LXI H, 2000H have? :: 3 :: 1 :: 2 :: 4 :: Opcode, low byte, high byte.
In the machine code of LDA 2050H, the byte after the opcode is :: 50H :: 20H :: 05H :: 02H :: The low byte comes first.
Which instruction makes A zero in one byte? :: XRA A :: ORA A :: CMP A :: MVI A, 00H :: MVI needs two bytes.
After CMP B, the carry flag is 1. This means that :: A is less than B :: A equals B :: A is greater than B :: B is zero :: CMP subtracts B from A.
Which instruction adds a register pair to HL? :: DAD :: ADD M :: INX :: DAA :: Double add.
Why does a loop with DCX B need MOV A, B and ORA C? :: DCX changes no flags :: DCX is too slow :: B is not a register :: To save the stack :: The OR is zero only when both B and C are 0.
Which instruction corrects a packed BCD sum? :: DAA :: DAD :: CMA :: STC :: Decimal adjust accumulator.
XCHG exchanges :: HL and DE :: A and B :: SP and HL :: BC and DE :: In one byte.
The stack of the 8085 is :: a part of RAM :: inside the CPU :: a part of ROM :: a set of 8 registers :: SP points to its top.
RAL rotates the accumulator :: left through the carry :: left in a circle, without the carry :: right through the carry :: right in a circle :: RLC does it in a circle.
What is RST 5 like? :: A one-byte CALL to 0028H :: A reset of the CPU :: A jump to 0005H :: Five NOPs :: 5 × 8 = 40 = 28H.
Which instruction stops the 8085 until an interrupt or a reset? :: HLT :: NOP :: RIM :: EI :: Halt.
""")
@c.t(2)
def rcode(r):
    a, x = r.randrange(0x1000, 0xF000), r.choice(["LDA", "STA", "JMP", "CALL", "LXI H,"]); o = {"LDA": "3A", "STA": "32", "JMP": "C3", "CALL": "CD", "LXI H,": "21"}[x]; h, l = f"{a >> 8:02X}", f"{a & 255:02X}"
    if h == l: return rcode(r)
    return Mc("The opcode of ‹x.replace(',','')› is ‹o›H. What are the three bytes of ‹x› ‹hx(a)›?", [f"{o} {l} {h}", f"{o} {h} {l}", f"{l} {h} {o}", f"{h} {l} {o}"], "The opcode comes first, then the low byte ‹l›H, then the high byte ‹h›H.")
@c.t(2)
def lg85(r):
    a, m, o = r.randrange(256), r.choice([0x0F, 0xF0, 0x55, 0xAA, 0x81, 0x3C, 0x07]), r.choice(["ANI", "ORI", "XRI"]); f = {"ANI": a & m, "ORI": a | m, "XRI": a ^ m}; return H("A = ‹hx(a,2)›. What is in A after ‹o› ‹hx(m,2)›?", f[o], [f[x] for x in f if x != o] + [~f[o] & 255], 2, "‹bn(a)› ‹{'ANI':'AND','ORI':'OR','XRI':'XOR'}[o]› ‹bn(m)› = ‹bn(f[o])›. The answer is ‹ANS›.")
@c.t(2)
def rot(r):
    a, k, o = r.randrange(0x11, 0x100), r.randrange(2), r.choice(["RLC", "RRC", "RAL", "RAR"]); f = {"RLC": (a << 1 | a >> 7) & 255, "RRC": (a >> 1 | a << 7) & 255, "RAL": (a << 1 | k) & 255, "RAR": a >> 1 | k << 7}; return H("A = ‹hx(a,2)› and CY = ‹k›. What is in A after ‹o›?", f[o], [f[x] for x in f if x != o] + [a << 1 & 255], 2, "‹bn(a)› becomes ‹bn(f[o])›. ‹{'RLC':'Bit 7 goes to bit 0','RRC':'Bit 0 goes to bit 7','RAL':'The old carry goes to bit 0','RAR':'The old carry goes to bit 7'}[o]›. The answer is ‹ANS›.")
@c.t(2)
def cmpq(r):
    a, b = r.choice([(r.randrange(256), r.randrange(256)) for _ in range(2)] + [(r.randrange(256),) * 2]); z, k = int(a == b), int(a < b); f = lambda z, k: f"Z = {z}, CY = {k}, and A does not change"; return Mc("A = ‹hx(a,2)› and B = ‹hx(b,2)›. What happens after CMP B?", [f(z, k), *[f(*p) for p in ((0, 0), (0, 1), (1, 0)) if p != (z, k)], f"A = {(a - b) & 255:02X}H"], "‹a› is ‹'equal to' if z else 'less than' if k else 'greater than'› ‹b›. CMP changes only the flags.")
@c.t(2)
def loopq(r):
    a, b, n = r.randrange(0, 40), r.randrange(1, 20), r.randrange(3, 12); v = (a + b * n) & 255; return H("MVI A, ‹hx(a,2)›; MVI C, ‹hx(n,2)›; L1: ADI ‹hx(b,2)›; DCR C; JNZ L1. What is in A at the end?", v, [(a + b * (n - 1)) & 255, (a + b * (n + 1)) & 255, a + b], 2, "‹b› is added ‹n› times: ‹a› + ‹n›(‹b›) = ‹a+b*n› = ‹ANS›.")
@c.t(2)
def stk(r):
    x, y, z = r.sample(range(0x1000, 0xF000, 0x111), 3); p = r.random() < .5; f = lambda v: f"{v:04X}H"; return Mc("BC = ‹f(x)›, DE = ‹f(y)›, HL = ‹f(z)›. PUSH B; PUSH D; PUSH H; POP B; POP ‹'D' if p else 'H'›; POP ‹'H' if p else 'D'›. What is in ‹'HL' if p else 'DE'›?", [f(x), f(y), f(z), "0000H"], "The stack gives back HL first, then DE, then BC. The third POP gets the old BC, ‹f(x)›.")
@c.t(2)
def spq(r):
    s, a = r.randrange(0x2000, 0x2800, 2), r.randrange(3, 8); b = r.randrange(1, a); v = s - 2 * a + 2 * b; return H("SP = ‹hx(s)›. What is SP after ‹a› PUSH and ‹b› POP instructions?", v, [s + 2 * a - 2 * b, s - a + b, s - 2 * a], 4, "‹a› pushes take ‹2*a› bytes and the pops give back ‹2*b›: ‹ANS›.")
@c.t(2)
def dly8(r):
    k = r.random() < .5; N_ = r.choice([50, 100, 150, 200, 255]) if k else r.choice([500, 1000, 5000, 10000, 20000, 50000]); f = r.choice([2, 2.5, 3, 5]); n = 7 + 14 * N_ - 3 if k else 10 + 24 * N_ - 3
    return N("‹'MVI C, '+str(N_)+'; L: DCR C; JNZ L' if k else 'LXI B, '+str(N_)+'; L: DCX B; MOV A, B; ORA C; JNZ L'›. " + r"Find the delay at \(‹f›\) MHz.", n / f / 1e3, [N_ * 4 / f / 1e3, n / f / 1e3 * 2, N_ / f / 1e3, n / f / 2e3], "ms", r"\(n=‹7 if k else 10›+‹14 if k else 24›(‹N_›)-3=‹n›\). \(t=\frac{‹n›}{‹f›\times10^6}=\)‹ANS›.")
@c.t(2)
def cnt16(r):
    t, f = r.choice([5, 10, 20, 50, 100]), r.choice([2, 3, 5]); v = round((t * 1e3 * f - 7) / 24); return I("A 16-bit delay loop (24 T-states each time) runs at ‹f› MHz. Which count gives a delay of about ‹t› ms?", v, [round(t * 1e3 * f / 14), v * 2, round(t * 1e3 / 24)] if v < 65535 else [v + 1], "", r"\(\frac{(‹t›\times10^{-3})(‹f›\times10^6)}{24}\approx\)‹ANS›.") if v < 65535 else cnt16(r)
@c.t(2)
def daaq(r):
    a, b = r.randrange(11, 60), r.randrange(11, 60); f = lambda n: int(str(n % 100), 16); p, q, s, v = f(a), f(b), f(a) + f(b) & 255, f(a + b); return H("A = ‹hx(p,2)› and B = ‹hx(q,2)› hold packed BCD numbers. What is in A after ADD B and DAA?", v, [s, s + 6 & 255, a + b & 255], 2, "In decimal, ‹a› + ‹b› = ‹a+b›. ADD gives ‹hx(s,2)›, and DAA ‹'changes it to' if s!=v else 'leaves it as'› ‹ANS›.")
@c.t(2)
def dadq(r):
    h, d = r.randrange(0x1000, 0xF000), r.randrange(0x1000, 0xF000); v = h + d & 0xFFFF; return H("HL = ‹hx(h)› and DE = ‹hx(d)›. What is in HL after DAD D?", v, [h - d & 0xFFFF, v ^ 0x100, d], 4, "‹hx(h)› + ‹hx(d)› ‹'gives a carry, and HL keeps 16 bits' if h+d>65535 else 'fits in 16 bits'›: ‹ANS›.")
@c.t(2)
def endi(r):
    a, x, y = r.randrange(0x2000, 0x2800, 2), r.randrange(256), r.randrange(256); k = r.random() < .5; v = y * 256 + x
    return H("Address ‹hx(a)› holds ‹hx(x,2)› and ‹hx(a+1)› holds ‹hx(y,2)›. What is in HL after LHLD ‹hx(a)›?", v, [x * 256 + y, y * 256, x], 4, "The low address goes to L and the next one to H: ‹ANS›.") if k else H("HL = ‹hx(v)›. After SHLD ‹hx(a)›, which byte is at address ‹hx(a+1)›?", y, [x, x ^ y, (x + y) & 255], 2, "L goes to the lower address and H to the next one: ‹ANS›.")
c.cases(2, "Name the addressing mode of {}.", {"Immediate": "ADI 05H|LXI H, 2050H|CPI 10H", "Register": "MOV D, E|ADD C|INR B", "Direct": "STA 2060H|LHLD 2050H", "Register indirect": "LDAX B|ADD M|STAX D", "Implied": "RAL|CMA|DAA"}, "It is {k}.")

# ---------------------------------------------------------------- M3
c.module(3, "8085 hardware: memory, I/O, interrupts, DMA and buses", "8085 interfacing", "Week 3. Intel 8085, 8255, 8259 and 8237 data sheets; Technobyte 8085 course", r"""
Separate the address and data buses, and make the control signals
Design a memory decoder and find address ranges
Connect I/O with the 8255
Rank the interrupts, find their vectors, and explain DMA
""", r"""
Last address of a block :: A_{end}=A_{start}+\text{size}-1
Address lines for the decoder :: n_{dec}=16-n_{chip}
Number of chips :: \text{chips}=\frac{\text{words needed}}{\text{words per chip}}\times\frac{\text{bits needed}}{\text{bits per chip}}
Images with partial decoding :: \text{images}=2^{u}
Vector of RST n :: A=8\times n
Mode word of the 8255 :: T: bits D7 to D0 are 1, mode A (2 bits), A in, C upper in, mode B, B in, C lower in; for a direction bit, 1 is input and 0 is output
Polling or interrupt load :: \text{load}=\frac{\text{times per second}\times\text{clocks each}}{f}
DMA transfer time :: t=\frac{N\times\text{clocks per transfer}}{f}
""", r"""
Now the processor gets its surroundings: memory, ports and devices, all on the same buses.

# 3.1 The bus interface
| Bus | Lines | Direction
| Address | A15 to A8, and AD7 to AD0 in T1 | out
| Data | AD7 to AD0 in T2 and T3 | both ways
| Control | RD, WR, IO/M, ALE, READY … | mixed
The low address and the data **share** pins AD7 to AD0. In T1 they carry the address, and **ALE** pulses. A latch (**74LS373**) keeps the address when the pins change to data.
!demux | ALE and a latch separate the address from the data. | 560
A bar over a name means active low. A 74LS138 or a few gates make four control signals:
| IO/M | RD | WR | Signal
| 0 | 0 | 1 | MEMR (memory read)
| 0 | 1 | 0 | MEMW (memory write)
| 1 | 0 | 1 | IOR (I/O read)
| 1 | 1 | 0 | IOW (I/O write)
!cycle85 | Timing of an opcode fetch in the 8085. | 580
When a memory is slow, it pulls **READY** low, and the CPU adds wait states.

# 3.2 Memory interface
A chip with n address lines and m data lines is a \(2^n\times m\) chip. The **low** address lines go to the chip, and the **high** lines go to the decoder.
@Address lines for the decoder
where: n_{chip} = address lines of one chip
@Number of chips
!decode | A 74LS138 selects one of eight 8 KB blocks. | 600
@Last address of a block
ex: range of a chip
An 8 KB EPROM starts at 4000H.
$ 8\ \mathrm{KB}&=2000_{16}
$ A_{end}&=4000_{16}+2000_{16}-1=5FFF_{16}
ans: 4000H to 5FFFH
Sizes to remember: 1 KB = 400H, 2 KB = 800H, 4 KB = 1000H, 8 KB = 2000H, 16 KB = 4000H, 32 KB = 8000H.
The 8085 starts at **0000H** after a reset, so ROM must be there.
**Full decoding** uses all lines. **Partial decoding** leaves some out, so the chip appears at several places (**foldback**).
@Images with partial decoding
where: u = number of address lines that are not used
| Memory | Keeps data without power? | Notes
| SRAM | no | fast, no refresh
| DRAM | no | dense, needs refresh
| EPROM | yes | erased with ultraviolet light
| EEPROM, flash | yes | erased electrically; flash in blocks

# 3.3 Basic I/O
| I/O-mapped (isolated) | Memory-mapped
| IN and OUT only | every memory instruction
| 8-bit address: 256 input and 256 output ports | 16-bit address
| IO/M = 1 | IO/M = 0
| all 64 KB stay for memory | takes a part of memory
The **8255** gives three 8-bit ports, A, B and C. A1 A0 choose: 00 A, 01 B, 10 C, 11 control. **Mode 0** is simple I/O, **mode 1** uses handshaking, and **mode 2** makes port A bidirectional.
@Mode word of the 8255
ex: a control word
Mode 0; A input, B output, C upper output, C lower input.
$ 1\ 00\ 1\ 0\ 0\ 0\ 1_2&=91_{16}
ans: MVI A, 91H and then OUT to the control port

# 3.4 Interrupts
| Name | Priority | Vector | Maskable? | Trigger
| **TRAP** | 1 (highest) | 0024H | no | edge and level
| RST 7.5 | 2 | 003CH | yes | rising edge
| RST 6.5 | 3 | 0034H | yes | level
| RST 5.5 | 4 | 002CH | yes | level
| INTR | 5 (lowest) | from the device | yes | level
**EI** turns the maskable interrupts on, and **DI** turns them off. **SIM** sets the masks, and **RIM** reads them. What happens:
1. The CPU finishes the present instruction and turns interrupts off.
2. PC goes to the stack.
3. The CPU jumps to the vector.
4. The service routine ends with **EI** and **RET**.
**Software interrupts** RST 0 to RST 7 are one-byte calls.
@Vector of RST n
ex: vectors
RST 6: \(8\times6=48=30_{16}\). RST 6.5: \(8\times6.5=52=34_{16}\).
ans: 0030H and 0034H
The **8259** adds eight more inputs with priorities.

# 3.5 Polling, interrupts and DMA
| Method | How | Good for
| Polling | the CPU asks again and again | simple, slow systems
| Interrupt | the device calls the CPU | events that come now and then
| **DMA** | a controller (8237) moves data itself | large blocks
@Polling or interrupt load
For **DMA**, the controller raises **HOLD**; the CPU lets go of the buses and answers with **HLDA**.
@DMA transfer time
where: N = number of transfers

tip: Key ideas
- ALE: address now. Latch it.
- ROM at 0000H.
- TRAP, 7.5, 6.5, 5.5, INTR.
- RST n goes to 8n.

trap:
- Forgetting the −1 in the last address.
- Using RET without EI: no more interrupts.
- Multiplying n by 8 and forgetting to change to hex.
- Mixing up HOLD (DMA) and READY (slow memory).
""", r"""
What is ALE used for? :: To latch the low address byte :: To enable the ALU :: To reset the CPU :: To ask for an interrupt :: Address latch enable, in T1.
Which pins of the 8085 carry both address and data? :: AD0 to AD7 :: A8 to A15 :: SID and SOD :: S0 and S1 :: Time multiplexing saves pins.
IO/M = 0 and RD = 0 mean a :: memory read :: memory write :: I/O read :: I/O write :: IO/M low selects memory.
Which interrupt of the 8085 has the highest priority? :: TRAP :: RST 7.5 :: INTR :: RST 5.5 :: And it cannot be masked.
Which interrupt gets its address from the outside device? :: INTR :: TRAP :: RST 7.5 :: RST 6.5 :: It is not vectored.
The vector address of TRAP is :: 0024H :: 002CH :: 0034H :: 003CH :: 4.5 × 8 = 36 = 24H.
Which interrupt is triggered only by a rising edge? :: RST 7.5 :: RST 6.5 :: RST 5.5 :: INTR :: It is stored in a flip-flop.
Which instruction sets the interrupt masks? :: SIM :: RIM :: DI :: HLT :: RIM reads them.
How many input ports can I/O-mapped I/O have? :: 256 :: 64 K :: 8 :: 16 :: The port address has 8 bits.
After a reset, the 8085 starts at :: 0000H :: FFFFH :: 0024H :: 2000H :: So ROM must be there.
Which pins are used for DMA? :: HOLD and HLDA :: INTR and INTA :: RD and WR :: SID and SOD :: The CPU gives up the buses.
A slow memory asks for wait states with :: READY :: HOLD :: ALE :: TRAP :: When READY is low.
Which chip is a programmable parallel interface? :: 8255 :: 8259 :: 8237 :: 74LS373 :: 24 I/O lines in three ports.
Which mode of the 8255 makes port A work in both directions? :: Mode 2 :: Mode 0 :: Mode 1 :: BSR mode :: Port C gives the handshaking.
Why must an interrupt routine have EI before RET? :: Interrupts are turned off when one is accepted :: To clear the stack :: RET does not work alone :: To reset the flags :: Without EI, no maskable interrupt comes again.
Leaving some address lines out of the decoder causes :: foldback :: faster memory :: loss of data :: wait states :: The same chip answers at several addresses.
Which latch is often used to separate AD7 to AD0? :: 74LS373 :: 74LS138 :: 74LS245 :: 8255 :: The 245 is a bus transceiver.
Moving a block of data without the CPU is called :: DMA :: polling :: handshaking :: masking :: The 8237 does it.
""")
@c.t(3)
def rstn(r):
    n = r.choice([1, 2, 3, 4, 5, 6, 7, 4.5, 5.5, 6.5, 7.5]); v = int(8 * n); return H("Find the vector address of ‹'TRAP (RST 4.5)' if n==4.5 else 'RST '+f'{n:g}'›.", v, [int(4 * n), v + 8, int(str(v), 16) if int(str(v), 16) != v else v + 4, v + 0x10], 4, r"\(8\times‹n›=‹v›\), which is ‹ANS›.")
@c.t(3)
def prio(r):
    P_ = ["TRAP", "RST 7.5", "RST 6.5", "RST 5.5", "INTR"]; L = r.sample(P_, 3); a = min(L, key=P_.index); rest = [x for x in P_ if x != a]; r.shuffle(rest); w = [x for x in L if x != a]; return Mc("‹L[0]›, ‹L[1]› and ‹L[2]› arrive at the same time, and all are allowed. Which one is served first?", [a, *w, [x for x in rest if x not in L][0]], "The order is TRAP, RST 7.5, RST 6.5, RST 5.5, INTR.")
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
def declin(r):
    n, k = r.choice([16, 20]), r.choice([2, 4, 8, 16, 32]); m = int(math.log2(k)) + 10; return I("A processor with ‹n› address lines uses ‹k› KB memory chips. How many address lines are left for the decoder?", n - m, [m, n - m + 1, n - m - 1], "lines", r"A chip uses ‹m› lines, because \(2^{‹m›}=‹2**m›\). ‹n› − ‹m› = ‹ANS›.")
@c.t(3)
def dec138(r):
    o = r.randrange(8); a = o * 0x2000; g = lambda x: f"{x * 0x2000:04X}H to {x * 0x2000 + 0x1FFF:04X}H"; w = [x for x in range(8) if x != o]; r.shuffle(w); return Mc("In a 16-bit address space, A15, A14 and A13 go to inputs C, B and A of a 74LS138. Which range selects output Y‹o›?", [g(o), *map(g, w[:3])], "Y‹o› needs A15 A14 A13 = ‹bn(o,3)›. The other 13 lines give a block of 8 KB (2000H).")
@c.t(3)
def fold(r):
    u = r.choice([1, 2, 3, 4]); return I("A memory chip is decoded with ‹u› address line‹'' if u==1 else 's'› left unused. At how many places does each byte appear?", 2 ** u, [u, 2 * u if u > 2 else 8, 2 ** u - 1 if u > 1 else 3], "", r"\(2^{‹u›}=\)‹ANS›.")
@c.t(3)
def rangeck(r):
    k, s = r.choice(SZ[1:5]); a = r.randrange(s, 0x10000 - 2 * s, s); x = r.choice([a + r.randrange(1, s), a + s + r.randrange(0, s // 2), a - 1 - r.randrange(0, s // 2)]); ok = a <= x < a + s
    return Mc("A ‹k› KB RAM starts at ‹hx(a)›. Is address ‹hx(x)› inside it?", ["Yes" if ok else "No, it is above the last address" if x >= a + s else "No, it is below the first address", *(["No, it is above the last address", "No, it is below the first address"] if ok else ["Yes", "No, it is below the first address" if x >= a + s else "No, it is above the last address"]), "Only if BHE is low"], "The range is ‹hx(a)› to ‹hx(a+s-1)›.")
@c.t(3)
def cw(r):
    a, b, u, l = [r.randrange(2) for _ in range(4)]; f = lambda x: "input" if x else "output"; v = 0x80 | a << 4 | u << 3 | b << 1 | l; return H("Find the control word of an 8255 for mode 0 with port A ‹f(a)›, port B ‹f(b)›, port C upper ‹f(u)› and port C lower ‹f(l)›.", v, [v & 0x7F, 0x80 | (1 - a) << 4 | (1 - u) << 3 | (1 - b) << 1 | (1 - l), v ^ 2, v ^ 9], 2, "The bits are 1 00 ‹a› ‹u› 0 ‹b› ‹l›, or ‹ANS›.")
@c.t(3)
def pollq(r):
    n, k, f = r.choice([1000, 5000, 10000, 20000, 50000]), r.choice([40, 100, 200, 400]), r.choice([8, 16, 20, 50]); v = n * k / f / 1e4
    if v > 60: return pollq(r)
    w = r.random() < .5; return N(r"A device ‹'is polled' if w else 'interrupts the CPU'› ‹n› times a second, and each time takes ‹k› clocks. The CPU runs at ‹f› MHz. What part of its time is used?", v, [v / 10, 100 - v, v * 2, k / f], r"\%", r"\(\frac{‹n›(‹k›)}{‹f›\times10^6}\times100=\)‹ANS›.")
@c.t(3)
def dmaq(r):
    K, k, f = r.choice([1, 2, 4, 8, 16, 32]), r.choice([2, 4, 5]), r.choice([4, 5, 8, 10]); N_ = K * 1024; return N(r"A DMA controller moves ‹K› KB, one byte at a time, with ‹k› clocks per byte at ‹f› MHz. How long does it take?", N_ * k / f / 1e3, [N_ / f / 1e3, N_ * k / f / 8e3, N_ * 8 * k / f / 1e3, N_ * k / f / 1e3 * 1.5], "ms", r"\(\frac{‹N_›(‹k›)}{‹f›\times10^6}=\)‹ANS›.")
c.cases(3, "Which 8085 pin or signal is this: {}?", {"ALE": "it tells the latch to keep the low address", "READY": "a slow memory holds it low to get more time", "HOLD": "a DMA controller asks for the buses", "TRAP": "an interrupt that cannot be masked", "INTA": "the CPU answers an INTR request", "IO/M": "it tells memory from I/O"}, "It is {k}.")
