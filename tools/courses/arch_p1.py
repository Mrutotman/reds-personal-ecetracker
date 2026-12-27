from arch_core import *

c.module(1, "Computer organization and performance", "Performance", "Open notes on computer organization", r"""
Name the parts of a computer and the steps of an instruction
Compute CPU time, CPI, MIPS and speedup
Use Amdahl's law to choose an improvement
Measure and compare programs in a fair way
""", r"""
CPU time :: t=\frac{IC\times CPI}{f}
Mean CPI :: CPI=\sum\left(\text{fraction}_i\times CPI_i\right)
MIPS :: MIPS=\frac{f}{CPI\times10^6}
Speedup :: S=\frac{t_{old}}{t_{new}}
Amdahl's law :: S=\frac{1}{(1-p)+\frac{p}{s}}
Limit of Amdahl's law :: S_{max}=\frac{1}{1-p}
Dynamic power :: P=\alpha\,C\,V^2f
Energy of a task :: E=P\,t
Geometric mean :: G=\sqrt[n]{x_1x_2\cdots x_n}
""", r"""
# 1.1 The parts
!parts | Processor, memory and input/output. | 520
Program and data are in the same memory (**von Neumann**). Most processors have two separate first-level caches for instructions and data, like a **Harvard** machine.
| Step | What happens
| Fetch | read the instruction at the address in the PC
| Decode | find the operation and read the registers
| Execute | the ALU computes
| Memory | load or store
| Write back | the result goes to a register

# 1.2 The one formula
@CPU time
where: IC = number of instructions that run ; CPI = clock cycles for each instruction ; f = clock rate
| Who changes it | IC | CPI | f
| Program, algorithm | yes | yes | no
| Compiler | yes | yes | no
| Instruction set | yes | yes | yes
| Hardware design | no | yes | yes
@Mean CPI
@MIPS
**MIPS lies.** A machine with simple instructions has a high MIPS, but it needs more instructions. Compare the **time**.
ex: 10⁹ instructions: 50% ALU (1 cycle), 30% load/store (4), 20% branch (2), at 2 GHz
$ CPI&=0.5(1)+0.3(4)+0.2(2)=2.1
$ t&=\frac{10^9(2.1)}{2\times10^9}=1.05\ \mathrm s
ans: 1.05 s

# 1.3 Speedup
@Speedup
@Amdahl's law
where: p = part of the time that gets faster ; s = how many times faster this part is
@Limit of Amdahl's law
**Make the common case fast.** A part that needs 5% of the time is not worth much work.
ex: 80% of a program gets 10 times faster
$ S&=\frac{1}{0.2+\frac{0.8}{10}}=3.57
ans: 3.57, not 10. The limit is 5.

# 1.4 Power
@Dynamic power
@Energy of a task
The clock rate stopped to grow at about 4 to 5 GHz, because of the heat. More cores came in its place. For a phone or a sensor, the **energy** for the task counts: finish fast, then sleep.

# 1.5 Measure well
- Use real programs or standard benchmarks (SPEC, CoreMark for microcontrollers).
- Run it several times. The first run fills the caches.
- Say what you measured: compiler options, input, machine.
- For ratios, use the geometric mean:
@Geometric mean
Find the slow part with a **profiler** (`perf`, `gprof`) before you change the code.

tip: Do it like this
- Write IC, CPI and f under each other, then change one.
- Measure first, optimize second.
- For Amdahl, use fractions of the **time**, not of the code lines.

trap:
- "3 GHz is faster than 2 GHz." Look at IC and CPI too.
- The mean CPI computed without weights.
- Speedup 0.8 means that it is slower.
""", r"""
CPU A has 3 GHz and CPI 2. CPU B has 2 GHz and CPI 1. Both run the same program. Which one is faster? :: B :: A :: Both are equal :: It cannot be known :: 1.5 against 2 billion instructions each second.
What does the PC register hold? :: The address of the next instruction :: The result of the ALU :: The number of programs :: The clock rate :: Program counter.
A new compiler makes 20% fewer instructions, but the CPI grows by 10%. What happens to the time? :: It falls by 12% :: It falls by 20% :: It grows by 10% :: It stays :: 0.8 · 1.1 = 0.88.
A profiler shows: 70% of the time in `sort()`, 5% in `print()`. What do you improve first? :: `sort()` :: `print()` :: Both the same :: The comments :: Common case.
You make a part 1000 times faster. It needed half of the time. What is the speedup of the program? :: About 2 :: 1000 :: 500 :: About 10 :: 1/(1 − 0.5).
Why is MIPS a bad number to compare a RISC-V and an x86 CPU? :: The instruction sets do different work in one instruction :: MIPS counts only errors :: x86 has no clock :: MIPS has no unit :: Different IC.
Why did the clock rates stop at about 5 GHz? :: Heat (power density) :: Memory got smaller :: No programs need it :: Wires got shorter :: P = CV²f.
A battery sensor can finish a task in 1 s at 10 mW or in 0.2 s at 30 mW, then it sleeps. Which one is better for the battery? :: 0.2 s at 30 mW :: 1 s at 10 mW :: Both are equal :: The slower one always :: 6 mJ against 10 mJ.
What does a benchmark need so that others trust it? :: The same program, input and compiler options, written down :: A nice color :: Only the best of 100 runs :: A secret method :: Repeatable.
The first run of a program needs 2.0 s, the next ones 1.2 s. What is the likely reason? :: Caches and disk buffers were cold :: The clock gets faster with use :: The program got shorter :: The CPI is constant :: Warm-up.
Which change lowers the CPI? :: Better branch prediction :: A longer program :: A lower voltage :: A larger screen :: Fewer lost cycles.
Which change lowers the instruction count? :: A better algorithm :: A faster clock :: A larger cache :: A better fan :: Less work.
What is the difference between response time and throughput? :: Time for one task, and tasks for each second :: They are the same :: Throughput is a voltage :: Response time is for memory only :: One user against many.
You add 4 more equal servers behind a web site. What gets better first? :: Throughput :: The CPI :: The time of a single short request on an idle server :: The instruction count :: More tasks at once.
Which mean do you use for speedups of several benchmarks? :: Geometric mean :: The largest value :: Arithmetic mean of the names :: The smallest value :: Ratios.
The voltage falls by 10%, and f stays. How does the dynamic power change? :: −19% :: −10% :: −1% :: +10% :: 0.9² = 0.81.
Which part of a computer decodes the instruction? :: Control unit :: ALU :: Cache :: Bus :: It sets the signals.
What does "stored program" mean? :: Instructions are in memory, like data :: The program is on paper :: The program cannot change :: The ALU keeps the program :: Von Neumann.
Which one is **not** in the CPU time formula? :: The size of the disk :: Instruction count :: CPI :: Clock rate :: t = IC · CPI / f.
A program waits most of the time for the disk. What helps? :: A faster disk or fewer accesses :: A faster ALU :: More registers :: A smaller CPI :: Amdahl: the disk is the common case.
Which computer has one instruction for "add memory to memory"? :: A CISC machine :: A pure load/store RISC machine :: A machine without memory :: A GPU only :: RISC-V needs lw, lw, add, sw.
What is a microcontroller compared with a desktop CPU? :: CPU, memory and I/O on one chip :: Only a faster ALU :: A CPU without registers :: A disk controller only :: For example ESP32.
What does "IPC 2" mean? :: Two instructions finish in each cycle on average :: Two cycles for each instruction :: Two cores :: 2 GHz :: IPC = 1/CPI.
""")
@c.t(1)
def cput(r): n_, cpi, f = r.choice([1, 2, 3, 5, 8]), r.choice([1.2, 1.5, 2, 2.5, 3]), r.choice([1, 1.6, 2, 2.5, 3, 4]); return N(r"A program runs ‹n_› billion instructions with a mean CPI of ‹cpi› at ‹f› GHz. Find the CPU time.", n_ * cpi / f, [n_ / (cpi * f), n_ * cpi * f, n_ * f / cpi, n_ / f], "s", r"\(\frac{‹n_›\times10^9(‹cpi›)}{‹f›\times10^9}\) s. The answer is ‹ANS›.")
@c.t(1)
def mcpi(r): a, l, b = r.choice([(50, 30, 20), (60, 25, 15), (40, 40, 20), (45, 35, 20), (55, 30, 15)]); x, y, z = 1, r.choice([2, 3, 4, 5]), r.choice([2, 3]); v = (a * x + l * y + b * z) / 100; return N(r"A program has ‹a›% ALU instructions (‹x› cycle), ‹l›% loads and stores (‹y› cycles) and ‹b›% branches (‹z› cycles). Find the mean CPI.", v, [(x + y + z) / 3, x + y + z, v / 2, 1 / v], "", r"\(‹a/100›(‹x›)+‹l/100›(‹y›)+‹b/100›(‹z›)\). The answer is ‹ANS›.")
@c.t(1)
def amd(r): p, s = r.choice([.4, .5, .6, .7, .75, .8, .9, .95]), r.choice([2, 4, 5, 8, 10, 20]); return N(r"‹round(p*100)›% of the time of a program is spent in one function. You make this function ‹s› times faster. Find the speedup of the program.", 1 / (1 - p + p / s), [s, p * s, 1 / (1 - p), 1 / (p + (1 - p) / s)], "", r"\(\frac{1}{(1-‹p›)+\frac{‹p›}{‹s›}}\). The answer is ‹ANS›.")
@c.t(1)
def amd2(r): S, p = r.choice([1.5, 2, 2.5, 3, 4]), r.choice([.6, .7, .75, .8, .9]); d_ = 1 / S - (1 - p); assert d_ > .02; s = p / d_; return N(r"A part needs ‹round(p*100)›% of the time. How many times faster must it get, so that the whole program is ‹S› times faster?", s, [S, S / p, S * (1 - p) + 1, s / 2], "", r"\[\frac1{‹S›}=(1-‹p›)+\frac{‹p›}{s}\] \(\frac{‹p›}{‹1/S›-‹1-p›}\). The answer is ‹ANS›.")
@c.t(1)
def cmpc(r):
    fa, ca, fb, cb_ = r.choice([2, 3, 4]), r.choice([1.5, 2, 2.4]), r.choice([1.5, 2, 2.5]), r.choice([1, 1.2, 1.25]); a, b = fa / ca, fb / cb_; assert abs(a / b - 1) > .05; w, l = ("A", "B") if a > b else ("B", "A"); q = max(a, b) / min(a, b); return Mc(r"CPU A has ‹fa› GHz and CPI ‹ca›. CPU B has ‹fb› GHz and CPI ‹cb_›. Both run the same instructions. Which one is faster, and by how much?", [f"{w} is {sig(q, 3)} times faster", f"{l} is {sig(q, 3)} times faster", f"{w} is {sig(q * 1.4, 3)} times faster", f"{l} is {sig(max(fa, fb) / min(fa, fb) if fa != fb else 1.4, 3)} times faster"], r"\[\frac{‹fa›}{‹ca›}=‹a›\] \[\frac{‹fb›}{‹cb_›}=‹b›\] These are billions of instructions each second. The larger one is faster.")
@c.t(1)
def mips(r): f, x = r.choice([.1, .16, .24, 1, 2, 3]), r.choice([1.25, 1.5, 2, 2.5, 4]); return N(r"A processor has ‹f*1000› MHz and a mean CPI of ‹x›. Find its MIPS.", f * 1000 / x, [f * 1000 * x, f * 1000, x / f, f * 100 / x], "", r"\(\frac{‹f*1000›\times10^6}{‹x›\times10^6}\). The answer is ‹ANS›.")
@c.t(1)
def pwr(r): v, f = r.choice([.8, .85, .9]), r.choice([.7, .8, .9, 1]); return N(r"The supply voltage falls to ‹round(v*100)›% and the clock to ‹round(f*100)›%. Find the new dynamic power in percent of the old one.", v * v * f * 100, [v * f * 100, v ** 3 * f * 100 if f != v else v * 100, (1 - v * v * f) * 100, f * 100], r"\%", r"\(‹v›^2(‹f›)\times100\). The answer is ‹ANS›.")
@c.t(1)
def nrg(r): p1, t1, p2, t2 = r.choice([10, 20, 30]), r.choice([1, 2, 3]), r.choice([40, 50, 80]), r.choice([.2, .3, .5]); k = r.random() < .5; P_, t = (p1, t1) if k else (p2, t2); return N(r"A microcontroller needs ‹P_› mW for ‹t› s to finish a task. Find the energy.", P_ * t, [P_ / t if t != 1 else P_ * 2, P_, P_ * t * t if t != 1 else P_ / 2, P_ * t * 3.6], "mJ", r"\(‹P_›(‹t›)\) mJ. The answer is ‹ANS›.")
c.cases(1, "Which factor of the CPU time changes most: {}?", {"Instruction count": "you replace a slow sort by a fast one for a large list | the compiler removes a calculation that is not used", "CPI": "the cache misses fall by half | the branch predictor gets better", "Clock rate": "the same chip is cooled better and runs at 4.4 GHz in place of 4 GHz", "None of them": "you buy a larger monitor"}, "It is: {k}.")

c.module(2, "Instruction set architecture", "RISC-V assembly", "RISC-V Instruction Set Manual, volume I", r"""
Read and write short RISC-V programs
Translate if, while, arrays and functions
Encode and decode an instruction
Use the stack and the calling rules
""", r"""
Register instruction :: T:`add rd, rs1, rs2` means rd = rs1 + rs2.
Load and store :: T:`lw rd, imm(rs1)` reads memory, `sw rs2, imm(rs1)` writes memory. The address is rs1 + imm.
Array address :: \text{address}=\text{base}+4\,i
Branch target :: PC_{new}=PC+\text{imm}
Range of a 12-bit immediate :: -2048\ \text{to}\ 2047
Stack frame :: T:`addi sp, sp, -16` makes room, `addi sp, sp, 16` gives it back.
R-type format :: \text{funct7}\,|\,rs2\,|\,rs1\,|\,\text{funct3}\,|\,rd\,|\,\text{opcode}
Large constant :: \text{value}=\text{lui}\times4096+\text{addi}
""", r"""
# 2.1 Registers
RISC-V is free and open. RV32I has 32 registers with 32 bits. `x0` is always 0.
| Name | Use | Who saves it?
| `zero` | always 0 | nobody
| `ra` | return address | the caller
| `sp` | stack pointer | the function gives it back unchanged
| `a0` to `a7` | arguments, and the result in `a0` | the caller
| `t0` to `t6` | temporary | the caller
| `s0` to `s11` | saved | the function that uses them
Only **loads and stores** touch the memory. All other instructions work with registers.

# 2.2 The most used instructions
@Register instruction
@Load and store
| Group | Instructions
| Arithmetic | `add`, `sub`, `addi`, `mul`
| Logic | `and`, `or`, `xor`, `andi`, `ori`
| Shift | `sll`, `srl`, `sra`, `slli`, `srli`
| Compare | `slt` (signed), `sltu` (unsigned)
| Memory | `lw`, `lh`, `lb`, `lbu`, `sw`, `sh`, `sb`
| Branch | `beq`, `bne`, `blt`, `bge`, `bltu`, `bgeu`
| Jump | `jal`, `jalr`
**Pseudo-instructions** make reading easier: `li t0, 5`, `mv t0, t1`, `j label`, `ret`, `call f`, `beqz t0, label`.
@Array address
RISC-V is **little endian**: the lowest byte comes first.

# 2.3 if and while
Branch around the block with the **opposite** condition.
```
# if (a0 < a1) a0 = a1;
    bge  a0, a1, done
    mv   a0, a1
done:
```
```
# sum = 0; for (i = 0; i < n; i++) sum += a[i];
# a0 = address of a, a1 = n
    li   t0, 0          # sum
loop:
    beqz a1, end
    lw   t1, 0(a0)
    add  t0, t0, t1
    addi a0, a0, 4      # next word
    addi a1, a1, -1
    j    loop
end:
    mv   a0, t0
```

# 2.4 Functions and the stack
@Stack frame
```
f:  addi sp, sp, -16
    sw   ra, 12(sp)
    sw   s0, 8(sp)
    ...                 # may call other functions
    lw   s0, 8(sp)
    lw   ra, 12(sp)
    addi sp, sp, 16
    ret
```
A function that calls another one must save `ra`. Otherwise it never comes back. The stack grows to **lower** addresses.
!stack | The stack before and in a function. | 440

# 2.5 Formats
Every instruction has 32 bits.
@R-type format
| Format | Use | Special
| R | add, sub | three registers
| I | addi, lw, jalr | immediate of 12 bits
| S | sw | immediate in two parts
| B | beq | distance in steps of 2 bytes
| U | lui | upper 20 bits
| J | jal | distance of 20 bits
@Range of a 12-bit immediate
@Large constant
If the lower part is above 2047, `addi` gets a negative number, and `lui` gets 1 more. `li` does this for you.
@Branch target
ex: decode 0x00C58533
Binary: 0000000 01100 01011 000 01010 0110011
$ \text{opcode}&=0110011\ (\text{R}),\quad \text{funct3}=000,\quad \text{funct7}=0
ans: `add a0, a1, a2` (x10 = x11 + x12)

tip: Do it like this
- Write C first, then translate line by line.
- Give each register a meaning in a comment.
- Test with 0, 1 and many items.

trap:
- `addi a0, a0, 1` to go to the next **word**: it must be 4.
- `ra` not saved before a call.
- `lb` used for unsigned bytes (use `lbu`).
""", r"""
What is the value of `x0` after `addi x0, x0, 5`? :: 0 :: 5 :: Unknown :: 32 :: It is always 0.
Which instruction reads a word from memory? :: `lw` :: `sw` :: `add` :: `lui` :: Load word.
The array starts at the address in `a0`. Which instruction loads `a[3]` (32-bit words)? :: `lw t0, 12(a0)` :: `lw t0, 3(a0)` :: `lw t0, 0(a3)` :: `sw t0, 12(a0)` :: 3 · 4 bytes.
How do you copy `t1` to `t0`? :: `mv t0, t1` :: `mv t1, t0` :: `lw t0, t1` :: `li t0, t1` :: The destination comes first.
A function calls itself two times and never returns. What did you forget? :: To save `ra` on the stack :: To use `mul` :: To clear `a0` :: To load `x0` :: ra is overwritten.
Which register holds the first argument of a function? :: `a0` :: `t0` :: `ra` :: `sp` :: And the result.
You need a value after a call. Where do you keep it? :: In an `s` register (saved) or on the stack :: In `t0` :: In `a7` :: In `x0` :: Temporary registers may change.
Which branch do you use to skip the block of `if (a == b)`? :: `bne` :: `beq` :: `blt` :: `jal` :: The opposite condition.
What does `slli t0, t0, 2` do? :: Multiplies by 4 :: Multiplies by 2 :: Divides by 4 :: Adds 2 :: Two places to the left.
What is the difference between `srl` and `sra`? :: `sra` keeps the sign :: `srl` keeps the sign :: `sra` is slower by design :: `srl` works to the left :: Arithmetic shift.
Can you write `addi t0, t0, 5000`? :: No, the immediate has only 12 bits :: Yes :: Only for t1 :: Only with x0 :: −2048 to 2047.
How do you load 0x12345678 into `t0`? :: `lui` and `addi` (or `li`) :: One `addi` :: One `lw t0, 0x12345678` :: Two `sw` :: Upper 20 and lower 12 bits.
How do you subtract 1? :: `addi t0, t0, -1` :: `subi t0, t0, 1` :: `dec t0` :: `sub t0, 1` :: RISC-V has no subi.
The memory at address 100 holds the bytes 78 56 34 12 (hex). What does `lw` from 100 give? :: 0x12345678 :: 0x78563412 :: 0x00000078 :: 0x21436587 :: Little endian.
The byte in memory is 0xFF. What does `lb` give? :: −1 :: 255 :: 0 :: 128 :: Sign extension. `lbu` gives 255.
Which instruction jumps and keeps the return address? :: `jal ra, f` :: `j f` :: `beq` :: `lui ra` :: Jump and link.
What does `ret` do? :: `jalr x0, 0(ra)` :: `jal x0, ra` :: `lw ra, 0(sp)` :: `addi sp, sp, 16` :: Jump to ra.
In which direction does the stack grow? :: To lower addresses :: To higher addresses :: It does not grow :: To the left disk :: `addi sp, sp, -16`.
How many registers has RV32I? :: 32 :: 16 :: 8 :: 64 :: Five bits for each number.
What is a load/store architecture? :: Only loads and stores access memory :: Every instruction accesses memory :: There are no registers :: Only the stack is used :: RISC.
Why is RISC-V interesting for a small company? :: No license fee for the instruction set :: It is the only one with registers :: It needs no compiler :: It has no manual :: Open standard.
Which extension has multiply and divide? :: M :: F :: C :: A :: RV32IM.
Your loop adds the same element again and again. What is missing? :: `addi a0, a0, 4` :: `ret` :: `lui` :: `sw` :: Go to the next word.
""")
def rv(P, X):
    X = dict(X); s32 = lambda v: (v + 2 ** 31) % 2 ** 32 - 2 ** 31; g = lambda n: 0 if n in ("zero", "x0") else X.get(n, 0)
    F_ = dict(add=lambda a, b: a + b, sub=lambda a, b: a - b, mul=lambda a, b: a * b, xor=lambda a, b: a ^ b, sll=lambda a, b: a << (b & 31), srl=lambda a, b: (a & 0xffffffff) >> (b & 31), sra=lambda a, b: a >> (b & 31), slt=lambda a, b: int(a < b)); F_["and"] = lambda a, b: a & b; F_["or"] = lambda a, b: a | b; L = {}; I_ = []
    for l in P.strip().split("\n"):
        l = l.strip()
        if ":" in l: a, l = l.split(":"); L[a.strip()] = len(I_); l = l.strip()
        l and I_.append(l.replace(",", " ").split())
    pc = n = 0
    while pc < len(I_) and n < 5000:
        o, *a = I_[pc]; pc += 1; n += 1
        if o == "li": X[a[0]] = int(a[1])
        elif o == "mv": X[a[0]] = g(a[1])
        elif o in F_: X[a[0]] = s32(F_[o](g(a[1]), g(a[2])))
        elif o[:-1] in F_ and o[-1] == "i": X[a[0]] = s32(F_[o[:-1]](g(a[1]), int(a[2])))
        elif o == "j": pc = L[a[0]]
        elif o in ("beqz", "bnez"): pc = L[a[1]] if (g(a[0]) == 0) == (o == "beqz") else pc
        else: x, y = g(a[0]), g(a[1]); pc = L[a[2]] if dict(beq=x == y, bne=x != y, blt=x < y, bge=x >= y)[o] else pc
    return X, n
@c.t(2)
def run1(r):
    a, b = r.randint(2, 20), r.randint(2, 20); T_ = r.choice([f"li   t0, {a}\nli   t1, {b}\nslli t2, t0, {r.randint(1, 3)}\nsub  a0, t2, t1", f"li   t0, {a}\nli   t1, {b}\nadd  t0, t0, t1\nadd  t1, t0, t0\naddi a0, t1, -{r.randint(1, 9)}", f"li   t0, {a}\nli   t1, {b}\nslt  t2, t0, t1\naddi a0, t2, 7", f"li   t0, {a * 8}\nli   t1, 12\nand  t2, t0, t1\nor   a0, t2, zero", f"li   t0, {a}\nmv   t1, t0\naddi t0, t0, {b}\nsub  a0, t0, t1", f"li   t0, {a * 16}\nsrli t1, t0, {r.randint(2, 4)}\naddi a0, t1, 1"]); v = rv(T_, {})[0]["a0"]; W = [v + 1, v * 2 if v else 4, v - 1, a + b, a, v + 4]; return Mc(r"What is in <code>a0</code> after this code? ‹cb(T_)›", [str(x).replace("-", "−") for x in [v, *[w for i, w in enumerate(W) if w != v and w not in W[:i]][:3]]], r"Follow the registers line by line. The result is ‹str(v)›.")
@c.t(2)
def run2(r):
    n_, k, s = r.randint(3, 8), r.choice([1, 2, 3, 5]), r.choice(["add  t0, t0, t1", f"addi t0, t0, {r.randint(2, 6)}", "slli t0, t0, 1"]); i0 = 1 if "slli" in s else 0; T_ = f"      li   t0, {i0}\n      li   t1, {n_}\nloop: beqz t1, end\n      {s}\n      addi t1, t1, -1\n      j    loop\nend:  mv   a0, t0"; X, n = rv(T_, {}); v = X["a0"]; q = r.random() < .6; ans, W = (v, [v + n_, v - 1, v * 2, v + 1]) if q else (n, [n - n_, n + 4, n_, n - 1, 6 * n_]); return Mc(r"‹cb(T_)› ‹'What is in <code>a0</code> at the end?' if q else 'How many instructions run in total? (Count li and mv as one.)'›", [str(x) for x in [ans, *[w for i, w in enumerate(W) if w != ans and w not in W[:i]][:3]]], r"The loop runs ‹str(n_)› times. ‹'The result is ' + str(v) + '.' if q else f'Two instructions before the loop, 4 in each round, then the last beqz and mv: 2 + 4({n_}) + 2 = {n}.'›")
@c.t(2)
def arrq(r): b, i = r.choice([0x1000, 0x2000, 0x10010000, 0x100, 0x3f0]), r.randint(3, 40); s = r.choice([4, 4, 1, 2, 8]); f = lambda x: cd(f"0x{x:X}"); return Mc(r"An array of ‹{1:'bytes',2:'16-bit numbers',4:'32-bit words',8:'64-bit numbers'}[s]› begins at ‹f(b)›. What is the address of the element with index ‹i›?", pool(b + s * i, [b + i if s != 1 else b + 4 * i, b + s * (i + 1), b + s * (i - 1), b + 2 * s * i], f), r"\(‹s›(‹i›)=‹s*i›\), which is ‹f(s*i)›. Add the base address.")
@c.t(2)
def encq(r):
    k = r.choice(["add", "sub", "and", "or", "addi", "lw"]); x = lambda: r.randint(5, 15); rd, a, b, m = x(), x(), x(), r.choice([4, 8, 12, 16, 20, 100]); n_ = lambda i: R7[i]; T_ = lambda k, rd, a, b, m: cd(f"{k} {n_(rd)}, {m}({n_(a)})") if k == "lw" else cd(f"{k} {n_(rd)}, {n_(a)}, {m if k == 'addi' else n_(b)}"); assert len({rd, a, b}) == 3; w = enc(k, rd, a, b, m); B_ = f"{w:032b}"; I_ = k in ("addi", "lw"); s = f"{B_[:12]} {B_[12:17]} {B_[17:20]} {B_[20:25]} {B_[25:]}" if I_ else f"{B_[:7]} {B_[7:12]} {B_[12:17]} {B_[17:20]} {B_[20:25]} {B_[25:]}"
    o = {"add": "sub", "sub": "add", "and": "or", "or": "and", "addi": "lw", "lw": "addi"}[k]; return Mc(r"Decode this instruction: ‹cb(s)›", pool((k, rd, a, b, m), [(k, a, rd, b, m), (o, rd, a, b, m), (k, rd, b, a, m) if not I_ else (k, rd, a, b, m + 4), (k, rd + 1, a, b, m)], lambda t: T_(*t)), r"The last 7 bits are the opcode ‹B_[25:]›. rd = x‹str(rd)› is <code>‹n_(rd)›</code>, and rs1 = x‹str(a)› is <code>‹n_(a)›</code>.")
@c.t(2)
def ctr(r):
    Q_ = [("if (a0 != 0) a0 = 1;", "beqz a0, end\nli   a0, 1\nend:", ["bnez a0, end\nli   a0, 1\nend:", "li   a0, 1\nbeqz a0, end\nend:", "beqz a0, end\nli   a0, 0\nend:"]), ("a0 = a0 * 8;", "slli a0, a0, 3", ["slli a0, a0, 8", "addi a0, a0, 8", "srli a0, a0, 3"]), ("a0 = a[1] + a[2];   // a1 = address of a", "lw   t0, 4(a1)\nlw   t1, 8(a1)\nadd  a0, t0, t1", ["lw   t0, 1(a1)\nlw   t1, 2(a1)\nadd  a0, t0, t1", "sw   t0, 4(a1)\nsw   t1, 8(a1)\nadd  a0, t0, t1", "add  a0, 4(a1), 8(a1)"]), ("if (a0 < a1) a0 = a1;", "bge  a0, a1, end\nmv   a0, a1\nend:", ["blt  a0, a1, end\nmv   a0, a1\nend:", "bge  a0, a1, end\nmv   a1, a0\nend:", "mv   a0, a1\nbge  a0, a1, end\nend:"]), ("a[0] = 7;   // a1 = address of a", "li   t0, 7\nsw   t0, 0(a1)", ["li   t0, 7\nlw   t0, 0(a1)", "sw   7, 0(a1)", "li   a1, 7\nsw   a1, 0(t0)"]), ("a0 = a0 & 15;", "andi a0, a0, 15", ["ori  a0, a0, 15", "slli a0, a0, 15", "andi a0, a0, 4"]), ("a0 = -a0;", "sub  a0, zero, a0", ["sub  a0, a0, zero", "xori a0, a0, 1", "addi a0, a0, -1"])]; q, a, W = r.choice(Q_); return Mc(r"Translate this C line to RISC-V: ‹cb(q)›", [cb(a), *map(cb, W)], r"Check each choice with a small number. Only the first one here gives the right result: ‹cb(a)›".replace("Only the first one here gives", "Only this one gives"))
@c.t(2)
def btg(r): pc, k = r.choice([0x100, 0x400, 0x1000, 0x2010]), r.choice([-16, -12, -8, 12, 16, 24, 40]); f = lambda x: cd(f"0x{x:X}"); return Mc(r"A <code>beq</code> at address ‹f(pc)› has the immediate ‹str(k).replace('-','−')›. The branch is taken. What is the next PC?", pool(pc + k, [pc + 4, pc + k + 4, pc - k, pc + 4 * k], f), r"The distance is counted from the branch itself: ‹f(pc)› ‹'+' if k > 0 else '−'› ‹str(abs(k))› = ‹f(pc+k)›.")
@c.t(2)
def lui(r): u, l = r.randint(1, 0xFFF), r.choice([0x123, 0x7FF, 0x010, 0x345, 0x678]); h = r.random() < .4; l = l if not h else r.choice([0x800, 0xABC, 0xFFF, 0x901]); v = u * 4096 + l; U = u + (l > 2047); L_ = l - 4096 if l > 2047 else l; f = lambda a, b: cb(f"lui  t0, 0x{a:X}\naddi t0, t0, {b}"); return Mc(r"Which two instructions load 0x‹f'{v:X}'› into <code>t0</code>?", [f(U, L_), f(U + 1 if l <= 2047 else u, L_), f(l, u if u < 2048 else 5), f(U, L_ + 1 if L_ != 2047 else L_ - 1)], r"The lower 12 bits are 0x‹f'{l:03X}'›. ‹'This is above 2047, so addi gets ' + str(l-4096) + ', and lui gets 1 more.' if l > 2047 else 'This fits in addi as a positive number.'›")
c.cases(2, "Which register do you use: {}?", {"a0": "the result of a function", "ra": "the address where the function goes back to", "sp": "the address of the last item on the stack", "s1": "a loop counter that must survive a call", "t0": "a value that you need only for the next two lines", "zero": "you want to compare with 0"}, "Use: {k}.")

c.module(3, "Arithmetic and the datapath", "Numbers and datapath", "IEEE 754; open notes on computer arithmetic", r"""
Work with two's complement and detect overflow
Encode and decode floating-point numbers
Explain how hardware adds, multiplies and divides
Follow an instruction through the datapath
""", r"""
Two's complement value :: x=-b_{n-1}2^{n-1}+\sum_{i=0}^{n-2}b_i2^i
Negative of a number :: -x=\overline x+1
Overflow of an addition :: V=c_{n}\oplus c_{n-1}
Ripple-carry delay :: t=n\,t_{carry}
Single-precision number :: x=(-1)^S\,(1.F)_2\times2^{E-127}
Machine epsilon (single) :: \varepsilon=2^{-23}\approx1.19\times10^{-7}
Clock period of a single-cycle CPU :: T\ge t_{PC}+t_{I}+t_{reg}+t_{ALU}+t_{D}+t_{setup}
Fixed point (Qm.n) :: x=\frac{\text{integer}}{2^n}
""", r"""
# 3.1 Integers
@Two's complement value
@Negative of a number
**Carry** tells about unsigned numbers. **Overflow** tells about signed numbers: two numbers with the same sign give a result with the other sign.
@Overflow of an addition
where: c_n = carry out ; c_{n-1} = carry into the sign bit
ex: 8 bits, 100 + 50
$ 0110\,0100+0011\,0010&=1001\,0110
ans: this is −106 for signed numbers: overflow. For unsigned, 150 is right.

# 3.2 Adders and multipliers
@Ripple-carry delay
A **carry-lookahead** or prefix adder needs only about log₂ n steps.
Subtract = add the inverted number with a carry-in of 1. So the ALU needs only one adder.
| Operation | Typical cycles
| add, and, shift | 1
| multiply | 3 to 4, pipelined
| divide | 10 to 40, not pipelined
A shift is faster than a multiply by a power of two. For division, compilers multiply by the reciprocal when they can.

# 3.3 Floating point (IEEE 754)
!float | Single precision: 1 + 8 + 23 bits. | 540
@Single-precision number
where: S = sign ; E = stored exponent ; F = fraction
ex: encode −6.25
$ 6.25&=110.01_2=1.1001_2\times2^2
$ E&=2+127=129=1000\,0001_2
ans: 1 10000001 1001000…0 = `0xC0C80000`
| E | F | Meaning
| 0 | 0 | zero (+0 and −0)
| 0 | not 0 | very small number (subnormal)
| 255 | 0 | infinity
| 255 | not 0 | NaN, "not a number"
@Machine epsilon (single)
So a `float` has about **7** decimal digits, a `double` about **16**.
- 0.1 is not exact in binary. Never test floats with `==`.
- Adding a tiny number to a huge one may change nothing.
- The order of additions can change the result.

# 3.4 Fixed point
Small microcontrollers have no floating-point unit. Use integers with a scale:
@Fixed point (Qm.n)
Q15 multiplies like this: `(a * b) >> 15`, with a 32-bit product.

# 3.5 The datapath
!datapath | Single-cycle datapath, simplified. | 560
| Instruction | ALU does | Memory | Register write
| `add` | rs1 + rs2 | no | yes, from ALU
| `lw` | rs1 + imm | read | yes, from memory
| `sw` | rs1 + imm | write | no
| `beq` | rs1 − rs2 | no | no
@Clock period of a single-cycle CPU
The slowest instruction (`lw`) sets the clock for all. This is why real processors use a **pipeline**.

tip: Do it like this
- For overflow, look only at the three sign bits.
- For floats, write 1.xxx × 2ⁿ first.
- Check with a converter or `struct.pack` in Python.

trap:
- The hidden 1 forgotten.
- Exponent without the bias of 127.
- Mean of two integers as (a + b)/2: it can overflow. Use a + (b − a)/2.
""", r"""
What is the 8-bit two's complement pattern of −1? :: 1111 1111 :: 1000 0001 :: 0000 0001 :: 1111 1110 :: Invert 1 and add 1.
You add two positive `int` numbers and get a negative one. What is it? :: Overflow :: Carry only :: Underflow :: NaN :: Sign changed.
Can an addition of a positive and a negative number overflow? :: No :: Yes, always :: Only with carry :: Only in 32 bits :: The result is between them.
Why does `0.1 + 0.2 == 0.3` give false? :: 0.1 and 0.2 are not exact in binary :: The compiler has a bug :: The ALU is too hot :: 0.3 is NaN :: Rounding.
How do you compare two floats? :: `fabs(a - b) < tolerance` :: `a == b` :: `a = b` :: As strings :: Use a tolerance.
What does 1.0/0.0 give in IEEE 754? :: Infinity :: 0 :: The program always stops :: 1 :: E = 255, F = 0.
What does 0.0/0.0 give? :: NaN :: 0 :: 1 :: Infinity :: Not a number.
How many decimal digits can you trust in a `float`? :: About 7 :: About 16 :: About 3 :: 23 :: 2⁻²³.
A timer adds 0.1 s in a `float` for days. What happens? :: The error grows, and the time gets wrong :: Nothing :: It becomes an integer :: It overflows at 127 :: Count integer ticks.
Which adder is faster for 64 bits? :: Carry-lookahead (prefix) :: Ripple-carry :: Half adder :: Both are equal :: log₂ n steps.
How does the ALU subtract? :: Adds the inverted number with a carry-in of 1 :: Uses a second memory :: Divides :: Shifts to the right :: a + b' + 1.
Which operation is the slowest? :: Integer division :: Addition :: AND :: Shift :: Often 10 to 40 cycles.
What is the fastest way to divide an unsigned number by 16? :: Shift right by 4 :: Divide instruction :: Subtract 16 times :: Shift left by 4 :: 2⁴.
Which instruction sets the clock period of a single-cycle CPU? :: `lw` :: `add` :: `beq` :: `jal` :: It uses all parts.
What does the ALU do for `sw`? :: Adds the base and the offset :: Compares two numbers :: Nothing :: Multiplies :: Address.
Which control signal is on only for loads? :: Memory read and "memory to register" :: Register write only :: Branch :: ALU subtract :: Data come from memory.
Why does the sign extension exist? :: A 12-bit immediate must become 32 bits with the same value :: To make numbers positive :: To save power :: For the clock :: −4 stays −4.
A microcontroller has no FPU. How do you filter a signal fast? :: Fixed-point arithmetic :: Double precision :: Strings :: Division in each step :: Integers with a scale.
In Q15, what is 0x4000? :: 0.5 :: 1 :: 0.25 :: 16384 :: 16384/32768.
What is `(low + high) / 2` in a binary search with large indexes? :: A possible overflow :: Always right :: A float :: A division by zero :: low + (high − low)/2.
What does the exponent bias do? :: Allows negative exponents with an unsigned field :: Makes numbers random :: Adds precision :: Stores the sign :: E − 127.
1.0e8 + 1.0 in single precision gives :: 1.0e8 :: 1.00000001e8 exactly :: 0 :: NaN :: Only 7 digits.
Which flag tells an unsigned addition that the result is too large? :: Carry :: Overflow :: Zero :: Negative :: Carry out.
""")
@c.t(3)
def tcv(r): n_ = r.choice([8, 8, 8, 12]); x = r.randint(2 ** (n_ - 1), 2 ** n_ - 1); b = f"{x:0{n_}b}"; b = " ".join(b[i:i + 4] for i in range(0, n_, 4)); v = x - 2 ** n_; return Mc(r"What is the value of the ‹n_›-bit two's complement number <code>‹b›</code>?", [str(y).replace("-", "−") for y in pool(v, [x, v + 1, -(x - 2 ** (n_ - 1)), -x, v - 1], int)], r"The sign bit is 1. The unsigned value is ‹x›, so the value is \(‹x›-2^{‹n_›}=‹v›\).")
@c.t(3)
def ovf(r):
    a, b = r.randint(-128, 127), r.randint(-128, 127); s = a + b; o = not -128 <= s <= 127; assert abs(a) > 20 and abs(b) > 20 and (o or r.random() < .5); w = (s + 128) % 256 - 128; f = lambda x: str(x).replace("-", "−"); return Mc(r"An 8-bit signed adder computes ‹f(a)› + (‹f(b)›). What is the result?", [f"{f(w)}, {'overflow' if o else 'no overflow'}", f"{f(w)}, {'no overflow' if o else 'overflow'}", f"{f(s) if o else f(w + 1)}, no overflow", f"{f(w + 128 if w < 0 else w - 128)}, overflow"], r"The exact sum is ‹s›. The range is −128 to 127. ‹'So it overflows, and 256 is added or subtracted.' if o else 'It fits.'›")
@c.t(3)
def fdec(r): v = r.choice([-1, 1]) * (1 + r.choice([0, .5, .25, .75, .125, .625])) * 2 ** r.randint(-3, 6); h = struct.unpack(">I", struct.pack(">f", v))[0]; B_ = f"{h:032b}"; s = f"{B_[0]} {B_[1:9]} {B_[9:]}"; e = int(B_[1:9], 2); return N(r"Which number is this single-precision pattern? <code>‹s›</code>", v, [-v, v * 2, v / 2, (abs(v) - 2 ** (e - 127) if abs(v) != 2 ** (e - 127) else abs(v) * 4)], "", r"\[E-127=‹e›-127=‹e-127›\] The fraction gives \(1.F=‹abs(v)/2**(e-127)›\), and the sign bit is ‹B_[0]›. \(‹'-' if v < 0 else ''›‹abs(v)/2**(e-127)›\times2^{‹e-127›}\). The answer is ‹ANS›.")
@c.t(3)
def fenc(r): v = r.choice([-1, 1]) * (1 + r.choice([0, .5, .25, .75, .125, .375])) * 2 ** r.randint(-2, 6); h = lambda x: cd(f"0x{struct.unpack('>I', struct.pack('>f', x))[0]:08X}"); e = int(math.floor(math.log2(abs(v)))); return Mc(r"Which single-precision pattern is ‹str(v).replace('-','−')›?", pool(v, [-v, v * 2, v / 2, v * 1.5], h), r"\(‹abs(v)›=‹abs(v)/2**e›\times2^{‹e›}\), so \(E=‹e›+127=‹e+127›\). The sign bit is ‹'1' if v < 0 else '0'›.")
@c.t(3)
def scp(r): P_ = [r.choice([.03, .05]), r.choice([.2, .25, .3]), r.choice([.1, .15]), r.choice([.1, .2, .25]), r.choice([.25, .3, .35]), r.choice([.02, .05])]; v = sum(P_); return N(r"A single-cycle CPU has these delays in ns: PC ‹P_[0]›, instruction memory ‹P_[1]›, register read ‹P_[2]›, ALU ‹P_[3]›, data memory ‹P_[4]›, setup ‹P_[5]›. Find the highest clock rate.", 1e3 / v, [1e3 / (v - P_[4]), 1e3 / max(P_), v * 1e3, 1e3 / v / 5], "MHz", r"\[T=‹'+'.join(map(str,P_))›=‹v›\ \mathrm{ns}\] \(\frac{1000}{‹v›}\) MHz. The answer is ‹ANS›.")
@c.t(3)
def q15(r): n_ = r.choice([8, 12, 15]); x = r.choice([.25, .375, .5, .625, .75, -.25, -.5, -.125]); i = int(x * 2 ** n_); k = r.random() < .5; return I(r"Write ‹str(abs(x))› as a fixed-point integer with ‹n_› fraction bits.", abs(i), [abs(i) * 2, abs(i) // 2, 2 ** n_, abs(i) + 1], "", r"\(‹abs(x)›(2^{‹n_›})\). The answer is ‹ANS›.") if k else N(r"A fixed-point number has ‹n_› fraction bits. The integer is ‹str(i).replace('-','−')›. Find its value.", x, [x * 2, x / 2, i, -x], "", r"\(\frac{‹i›}{2^{‹n_›}}\). The answer is ‹ANS›.")
@c.t(3)
def rng(r): n_ = r.choice([8, 12, 16, 24]); k = r.randint(0, 2); v = [2 ** (n_ - 1) - 1, 2 ** n_ - 1, 2 ** (n_ - 1)][k]; return I([r"What is the largest signed number with ‹n_› bits?", r"What is the largest unsigned number with ‹n_› bits?", r"The smallest signed number with ‹n_› bits is −x. Find x."][k], v, [2 ** n_, 2 ** (n_ - 1) if k != 2 else 2 ** (n_ - 1) - 1, 2 ** n_ - 1 if k != 1 else 2 ** (n_ - 1) - 1, 2 ** (n_ - 2)], "", [r"\(2^{‹n_-1›}-1\). The answer is ‹ANS›.", r"\(2^{‹n_›}-1\). The answer is ‹ANS›.", r"\(2^{‹n_-1›}\). The answer is ‹ANS›."][k])
c.cases(3, "What is the reason: {}?", {"Integer overflow": "a counter of steps suddenly shows −32768", "Rounding of floats": "adding 0.1 ten times does not give exactly 1", "Lost digits": "1.0e9 + 5 gives 1.0e9 in single precision", "Division by zero": "the program shows 'inf'", "Integer division": "1/2 gives 0 in C"}, "The reason is: {k}.")

c.module(4, "Pipelining and hazards", "Pipeline", "Open notes on computer organization", r"""
Draw the pipeline of a short program
Find data, control and structural hazards
Count stalls with and without forwarding
Reorder code and compute the real CPI
""", r"""
Cycles of a pipeline without stalls :: n=k+(N-1)
Speedup of an ideal pipeline :: S=\frac{Nk}{k+N-1}\to k
CPI with stalls :: CPI=1+\text{stalls for each instruction}
Load-use stalls :: \text{stalls}=f_{load}\times f_{use}\times1
Branch penalty :: \text{stalls}=f_{branch}\times m\times\text{penalty}
Pipeline clock :: T=\max(t_{stage})+t_{register}
Two-bit predictor :: T:Four states: strongly not taken, weakly not taken, weakly taken, strongly taken. Two wrong guesses change the prediction.
""", r"""
# 4.1 The idea
Work like a laundry: wash, dry and fold at the same time for different loads.
!pipe | Five stages: one instruction can finish in each cycle. | 540
| Stage | Work
| IF | fetch the instruction
| ID | decode, read registers
| EX | ALU
| MEM | data memory
| WB | write the register
@Cycles of a pipeline without stalls
where: k = number of stages ; N = number of instructions
@Speedup of an ideal pipeline
@Pipeline clock
A pipeline does not make **one** instruction faster. It finishes more instructions in each second.

# 4.2 Data hazards
```
add  t0, t1, t2
sub  t3, t0, t4      # needs t0 at once
```
**Forwarding** brings the result from the ALU output directly to the next ALU input. No stall.
```
lw   t0, 0(a0)
add  t1, t0, t2      # load-use: one stall, even with forwarding
```
The data come from the memory only at the end of MEM. So a **load-use hazard** costs 1 cycle.
| Distance to the user | Without forwarding | With forwarding, after ALU | With forwarding, after load
| next instruction | 2 stalls | 0 | 1
| one between | 1 stall | 0 | 0
| two between | 0 | 0 | 0
(The register file writes in the first half of the cycle and reads in the second half.)
**Repair by reordering:** put a useful instruction between the load and its user.

# 4.3 Control hazards
A branch is decided late. The instructions behind it are perhaps wrong and are thrown away (**flush**).
@Branch penalty
where: f_{branch} = share of branches ; m = share of wrong guesses
@Two-bit predictor
Loops are easy: a two-bit predictor is wrong only at the end. Random data are hard. A modern CPU guesses more than 95% right, and a wrong guess costs 10 to 20 cycles.

# 4.4 The real CPI
@CPI with stalls
@Load-use stalls
ex: 25% loads, 40% of them with a user directly behind, 15% branches, 20% wrong, penalty 2
$ CPI&=1+0.25(0.4)(1)+0.15(0.2)(2)=1.16
ans: 16% slower than the ideal pipeline

# 4.5 Structural hazards and more
Two instructions want the same part at the same time, for example one single memory for code and data. Repair: separate caches, or more parts.
**Superscalar** CPUs start several instructions in each cycle. **Out-of-order** CPUs let later instructions go first when their data are ready. Only the real dependency (**read after write**) stays. Register renaming removes the others.

tip: Do it like this
- Draw the table: rows are instructions, columns are cycles.
- Look for `lw` followed directly by its user.
- Measure with `perf stat -e branch-misses`.

trap:
- "Five stages make it five times faster." Stalls and the slowest stage limit it.
- Forwarding does not repair a load-use hazard completely.
- `sw` also reads two registers.
""", r"""
What is the CPI of an ideal pipeline with 5 stages? :: 1 :: 5 :: 0.2 :: 4 :: One instruction finishes in each cycle.
Does a pipeline make a single instruction faster? :: No, it raises the throughput :: Yes, 5 times :: Yes, 2 times :: Only loads :: Latency stays or grows.
Which hazard stays even with full forwarding? :: Load-use :: ALU result to the next ALU instruction :: ALU result to `sw` data :: None :: One stall.
Which hazard is this: `add t0,t1,t2` then `sub t3,t0,t4`? :: Data hazard (read after write) :: Control hazard :: Structural hazard :: No hazard :: Needs t0.
Which hazard comes from a `beq`? :: Control hazard :: Data hazard only :: Structural hazard :: None :: The next PC is not known.
One memory port serves fetch and load in the same cycle. Which hazard is it? :: Structural hazard :: Data hazard :: Control hazard :: Page fault :: Two want one part.
What can a compiler do against a load-use stall? :: Move a useful instruction between them :: Remove the load :: Use a slower clock :: Add a branch :: Scheduling.
What does the CPU do with wrong instructions after a wrong guess? :: Throws them away (flush) :: Runs them later :: Writes them to disk :: Runs them twice :: No result is written.
A loop runs 100 times. How often is a two-bit predictor wrong for its branch, after warm-up? :: About once in each run of the loop :: 50 times :: 99 times :: Never, for any loop :: At the exit.
`if (data[i] > 128)` is fast for sorted data and slow for random data. Why? :: Branch prediction :: Cache size :: Overflow :: Virtual memory :: Sorted data give long runs.
How can you avoid a hard branch in code? :: Use arithmetic or a conditional move :: Use more loops :: Use recursion :: Add a print :: Branchless code.
The five stages need 200, 150, 250, 300 and 100 ps. What sets the clock? :: The 300 ps stage :: The 100 ps stage :: The mean :: The sum :: Slowest stage.
Why not use 100 stages? :: Register overhead and a large branch penalty :: The chip would be too cold :: Instructions have only 32 bits :: The PC is too small :: Diminishing returns.
What does out-of-order execution do? :: Starts instructions whose data are ready :: Runs the program backward :: Mixes two programs :: Skips loads :: Uses waiting time.
Which dependency is real and cannot be removed by renaming? :: Read after write :: Write after write :: Write after read :: Read after read :: The value is needed.
Two instructions write the same register, and nobody reads the first value. Which method removes the conflict? :: Register renaming :: Forwarding :: A stall :: A flush :: Write after write.
A superscalar CPU has a CPI of 0.5. What does this mean? :: Two instructions finish in each cycle on average :: Half of the instructions are lost :: It is slower :: The clock is halved :: IPC = 2.
`lw t0,0(a0)` then `sw t0,0(a1)`. Is a stall needed with full forwarding (MEM to MEM)? :: No :: Yes, 2 :: Yes, 3 :: Yes, 5 :: The data are needed only in MEM.
How does the hardware detect a load-use hazard? :: The load's rd equals rs1 or rs2 of the next instruction :: By the clock :: By the PC being odd :: By a parity bit :: Compare register numbers.
What is a bubble? :: A cycle in which a stage does nothing useful :: An error in the cache :: A type of register :: A heat problem :: NOP.
Which part keeps the values between two stages? :: Pipeline registers :: The cache :: The disk :: The PC only :: IF/ID, ID/EX ...
An interrupt comes in the middle of a pipeline. What must be true? :: All older instructions are finished, younger ones have no effect :: All are lost :: Nothing, it can stop anywhere :: The cache is empty :: Precise interrupt.
Which tool shows the pipeline of RISC-V code step by step? :: Ripes :: Wireshark :: GTKWave without files :: Packet Tracer :: A visual simulator.
""")
def stl(P, fw):
    """Stalls of a 5-stage pipeline. P = list of (op, rd, [sources]); returns stalls."""
    t, W, s = 0, {}, 0
    for i, (o, rd, S_) in enumerate(P):
        e = t + 1 if i else 1; need = max([W[x] for x in S_ if x in W and x != "zero"], default=0); e2 = max(e, need); s += e2 - e; t = e2
        if rd: W[rd] = (e2 + (2 if o == "lw" else 1)) if fw else e2 + 3
    return s
def ptx(P): return "\n".join(f"{o:<4} {rd}, 0({S_[0]})" if o == "lw" else f"{o:<4} {rd}, {', '.join(S_)}" for o, rd, S_ in P)
@c.t(4)
def cyc(r): k, n_ = r.choice([5, 5, 6, 8, 10]), r.choice([10, 20, 50, 100, 1000]); return I(r"A pipeline has ‹k› stages and no stalls. How many cycles do ‹n_› instructions need?", k + n_ - 1, [k * n_, n_, n_ + k, n_ - 1], "", r"\(‹k›+(‹n_›-1)\). The answer is ‹ANS›.")
@c.t(4)
def spd(r): S_ = r.sample([100, 120, 150, 180, 200, 220, 250, 300], 5); g = r.choice([10, 20, 25]); T = max(S_) + g; k = r.random() < .5; return N(r"The five stages need ‹', '.join(map(str,S_))› ps. A pipeline register adds ‹g› ps. ‹'Find the clock period of the pipeline.' if k else 'How many times faster is the ideal pipeline than a single-cycle CPU (no register, the sum of all stages)?'›", T if k else sum(S_) / T, [sum(S_), sum(S_) / 5 + g, min(S_) + g, max(S_)] if k else [5, sum(S_) / max(S_), T / sum(S_), 4], "ps" if k else "", r"\[T=‹max(S_)›+‹g›=‹T›\ \mathrm{ps}\] ‹'' if k else r'\(\frac{'+str(sum(S_))+'}{'+str(T)+r'}\).'› The answer is ‹ANS›.")
@c.t(4)
def stq(r):
    R_ = ["t0", "t1", "t2", "t3", "t4", "t5"]; P = []; last = None
    for i in range(4): o = r.choice(["add", "sub", "lw", "lw"] if i < 3 else ["add", "sub"]); rd = r.choice([x for x in R_ if x != last]); a = last if last and r.random() < .75 else r.choice(["a0", "a1"]); P.append((o, rd, [a] if o == "lw" else [a, r.choice(["a2", "a3"])])); last = rd
    fw = r.random() < .6; v = stl(P, fw); w = stl(P, not fw); assert v + w > 0; return I(r"A five-stage pipeline runs this code ‹'with full forwarding' if fw else 'without forwarding (write in the first half of WB, read in the second half of ID)'›. How many stall cycles are needed? ‹cb(ptx(P))›", v, [w, v + 1, v + 2, abs(v - 1), 4], "", r"‹'Only a load followed directly by its user costs 1 stall.' if fw else 'The next instruction waits 2 cycles for a result, and with one instruction between them it waits 1 cycle.'› The answer is ‹ANS›.")
@c.t(4)
def cpis(r): L_, u, b, m, p = r.choice([20, 25, 30]), r.choice([30, 40, 50]), r.choice([10, 15, 20]), r.choice([5, 10, 20, 30]), r.choice([2, 3, 10, 15]); v = 1 + L_ * u / 1e4 + b * m * p / 1e4; return N(r"‹L_›% of the instructions are loads, and ‹u›% of them have a load-use stall of 1 cycle. ‹b›% are branches, ‹m›% of them are predicted wrong, and this costs ‹p› cycles. Find the CPI.", v, [v - 1, 1 + L_ / 100 + b * p / 100, 1 + b * m * p / 1e4 if b * m * p > L_ * u * .6 else 1 + L_ * u / 1e4 * 3, 1 + (L_ * u + b * m) / 1e4 + p / 10], "", r"\(1+‹L_/100›(‹u/100›)(1)+‹b/100›(‹m/100›)(‹p›)\). The answer is ‹ANS›.")
@c.t(4)
def pr2(r):
    s, Q_ = r.randint(0, 3), "".join(r.choice("TTTNN") for _ in range(r.choice([6, 7, 8]))); x, w = s, 0
    for ch in Q_: w += (x >= 2) != (ch == "T"); x = min(3, x + 1) if ch == "T" else max(0, x - 1)
    n_ = ["strongly not taken", "weakly not taken", "weakly taken", "strongly taken"][s]; return I(r"A two-bit predictor starts in the state <b>‹n_›</b>. The branch does this (T = taken, N = not taken): <code>‹' '.join(Q_)›</code>. How many guesses are wrong?", w, [w + 1, w + 2, Q_.count("N"), Q_.count("T"), abs(w - 1)], "", r"Move one state for each branch, and compare the guess with the result. The answer is ‹ANS›.")
@c.t(4)
def reo(r):
    a, b = r.sample([0, 4, 8, 12], 2); G = f"lw   t0, {a}(a0)\nlw   t1, {b}(a0)\naddi a0, a0, 16\nadd  t2, t0, t1"; H = [f"lw   t0, {a}(a0)\naddi a0, a0, 16\nlw   t1, {b}(a0)\nadd  t2, t0, t1", f"lw   t1, {b}(a0)\nlw   t0, {a}(a0)\nadd  t2, t0, t1\naddi a0, a0, 16", f"lw   t0, {a}(a0)\nadd  t2, t0, t1\nlw   t1, {b}(a0)\naddi a0, a0, 16"]; Q_ = f"lw   t0, {a}(a0)\nlw   t1, {b}(a0)\nadd  t2, t0, t1\naddi a0, a0, 16"; return Mc(r"This code has one load-use stall with forwarding. ‹cb(Q_)› Which order has no stall and the same result?", [cb(G), *map(cb, H)], r"The <code>addi</code> goes between the second load and the <code>add</code>. It must stay behind both loads, because it changes their base address.")
@c.t(4)
def nst(r): N_, k, x = r.choice([1, 2, 5]), r.choice([1.1, 1.16, 1.25, 1.4, 1.6]), r.choice([1, 2, 2.5, 3]); return N(r"An ideal pipeline would need ‹N_/x› s for ‹N_› billion instructions at ‹x› GHz. Stalls raise the CPI to ‹k›. Find the real time.", N_ * k / x, [N_ / x, N_ / (x * k), N_ / x + k - 1, N_ * k], "s", r"\(\frac{‹N_›\times10^9(‹k›)}{‹x›\times10^9}\) s. The answer is ‹ANS›.")
c.cases(4, "Which hazard or effect is this: {}?", {"Load-use hazard": "`lw t0,0(a0)` and then `add t1,t0,t0`", "Control hazard": "the CPU does not yet know if `bne` is taken", "Structural hazard": "a divide unit is busy, and the next `div` must wait", "Hazard solved by forwarding": "`add t0,t1,t2` and then `xor t3,t0,t4`", "No hazard": "`add t0,t1,t2` and then `sub t3,t4,t5`"}, "It is: {k}.")
