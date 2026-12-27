"""Labs of ECEN 362. Everything runs in the page; Labs 2 and 4 use the small RISC-V simulator RV below."""
from labkit import *
from arch_core import enc, R7
P = "In the page"; T = "Tested in the page"
RI = [("Ripes (free, shows the pipeline)", "https://github.com/mortbopet/Ripes"), ("RISC-V manuals", "https://riscv.org/specifications/ratified/")]
SETUP = r"""
**Everything here works in this page.** Labs 2 and 4 have a small RISC-V simulator inside the page: you write real assembly. The other labs use short JavaScript functions.

**For a closer look:** Ripes is a free simulator that draws the pipeline and the cache for each cycle. I did not test the labs in Ripes.

The simulator knows these instructions: `add sub and or xor sll srl sra slt sltu mul div rem`, the same with an immediate (`addi andi ori xori slli srli srai slti sltiu`), `lui`, `lw lh lb lbu sw sh sb`, `beq bne blt bge bltu bgeu beqz bnez bgtz blez bgt ble`, `jal jalr j call ret`, `li mv neg not seqz snez nop`. A comment begins with `#`.
"""
RV = r"""
const REG = "zero ra sp gp tp t0 t1 t2 s0 s1 a0 a1 a2 a3 a4 a5 a6 a7 s2 s3 s4 s5 s6 s7 s8 s9 s10 s11 t3 t4 t5 t6".split(" ");
const rn = s => { s = String(s).trim(); let i = REG.indexOf(s === "fp" ? "s0" : s); if (i < 0 && /^x\d+$/.test(s)) i = +s.slice(1); if (i < 0 || i > 31) throw new Error(`unknown register "${s}"`); return i; };
const asm = src => { const I = [], L = {}; String(src).split("\n").forEach((line, ln) => { let s = line.replace(/#.*|\/\/.*/, "").trim(), m; while ((m = s.match(/^([\w.]+)\s*:\s*/))) { L[m[1]] = I.length; s = s.slice(m[0].length); } if (!s || s[0] === ".") return; const op = s.split(/\s+/)[0], a = s.slice(op.length).split(",").map(x => x.trim()).filter(x => x !== ""); I.push({ op: op.toLowerCase(), a, ln: ln + 1, s }); }); return { I, L }; };
const ALU = { add: (a, b) => a + b | 0, sub: (a, b) => a - b | 0, and: (a, b) => a & b, or: (a, b) => a | b, xor: (a, b) => a ^ b, sll: (a, b) => a << (b & 31), srl: (a, b) => a >>> (b & 31) | 0, sra: (a, b) => a >> (b & 31), slt: (a, b) => +(a < b), sltu: (a, b) => +((a >>> 0) < (b >>> 0)), mul: (a, b) => Math.imul(a, b), div: (a, b) => b === 0 ? -1 : (a / b) | 0, rem: (a, b) => b === 0 ? a : (a % b) | 0 };
const BR = { beq: (a, b) => a === b, bne: (a, b) => a !== b, blt: (a, b) => a < b, bge: (a, b) => a >= b, bltu: (a, b) => (a >>> 0) < (b >>> 0), bgeu: (a, b) => (a >>> 0) >= (b >>> 0), bgt: (a, b) => a > b, ble: (a, b) => a <= b };
function run(src, o = {}) {
  const { I, L } = asm(src), x = new Int32Array(32), M = new Uint8Array(65536), dv = new DataView(M.buffer), T = []; x[2] = 0xF000; x[1] = -4; for (const k in o.reg || {}) x[rn(k)] = o.reg[k]; for (const [a, w] of o.mem || []) w.forEach((v, i) => dv.setInt32(a + 4 * i, v, true)); for (const [a, w] of o.bytes || []) w.forEach((v, i) => dv.setUint8(a + i, v));
  let pc = o.entry ? L[o.entry] : 0, n = 0; if (pc === undefined) throw new Error(`the label "${o.entry}" is missing`);
  const lab = l => { if (!(l in L)) throw new Error(`the label "${l}" does not exist`); return L[l]; }, num = v => { const k = Number(v); if (!Number.isFinite(k)) throw new Error(`"${v}" is not a number`); return k; };
  const adr = s => { const m = String(s).match(/^(-?\w*)\s*\(\s*(\w+)\s*\)$/); if (!m) throw new Error(`"${s}" must look like 4(a0)`); const r = rn(m[2]); return [x[r] + num(m[1] || 0), r]; };
  while (pc >= 0 && pc < I.length) {
    if (++n > (o.max || 200000)) throw new Error("more than " + (o.max || 200000) + " instructions: endless loop?"); const { op, a, ln, s } = I[pc]; let next = pc + 1, rd = 0, S = [], ld = false;
    try {
      const W = (r, v) => { rd = rn(r); if (rd) x[rd] = v; }, R = r => { const i = rn(r); S.push(i); return x[i]; };
      if (ALU[op]) W(a[0], ALU[op](R(a[1]), R(a[2]))); else if (op !== "sltiu" && op.endsWith("i") && ALU[op.slice(0, -1)] && !/^(mul|div|rem|sub)i$/.test(op)) { const k = num(a[2]); if (/^s(ll|rl|ra)i$/.test(op) ? k < 0 || k > 31 : k < -2048 || k > 2047) throw new Error(`the immediate ${k} does not fit`); W(a[0], ALU[op.slice(0, -1)](R(a[1]), k)); } else if (op === "sltiu") W(a[0], ALU.sltu(R(a[1]), num(a[2])));
      else if (op === "li") W(a[0], num(a[1])); else if (op === "lui") W(a[0], num(a[1]) << 12); else if (op === "mv") W(a[0], R(a[1])); else if (op === "neg") W(a[0], -R(a[1])); else if (op === "not") W(a[0], ~R(a[1])); else if (op === "seqz") W(a[0], +(R(a[1]) === 0)); else if (op === "snez") W(a[0], +(R(a[1]) !== 0)); else if (op === "nop");
      else if (/^l[whb]u?$/.test(op)) { const [q, r] = adr(a[1]); S.push(r); if (q < 0 || q > 65532) throw new Error("the address " + q + " is outside of the memory"); if (op === "lw" && q % 4) throw new Error("the address " + q + " is not a multiple of 4"); ld = true; W(a[0], op === "lw" ? dv.getInt32(q, true) : op === "lh" ? dv.getInt16(q, true) : op === "lhu" ? dv.getUint16(q, true) : op === "lb" ? dv.getInt8(q) : dv.getUint8(q)); }
      else if (/^s[whb]$/.test(op)) { const v = R(a[0]), [q, r] = adr(a[1]); S.push(r); if (q < 0 || q > 65532) throw new Error("the address " + q + " is outside of the memory"); if (op === "sw") { if (q % 4) throw new Error("the address " + q + " is not a multiple of 4"); dv.setInt32(q, v, true); } else if (op === "sh") dv.setInt16(q, v, true); else dv.setInt8(q, v); }
      else if (BR[op]) { if (BR[op](R(a[0]), R(a[1]))) next = lab(a[2]); } else if (/^(beq|bne|bge|blt)z$|^b(gt|le)z$/.test(op)) { if (BR[op.slice(0, 3)](R(a[0]), 0)) next = lab(a[1]); }
      else if (op === "j") next = lab(a[0]); else if (op === "call") { x[1] = 4 * (pc + 1); rd = 1; next = lab(a[0]); } else if (op === "jal") { if (a.length === 1) a.unshift("ra"); W(a[0], 4 * (pc + 1)); next = lab(a[1]); } else if (op === "ret") { S.push(1); next = x[1] / 4; } else if (op === "jr") next = R(a[0]) / 4; else if (op === "jalr") { const [q, r] = /\(/.test(a[1] || "") ? adr(a[1]) : [R(a[1] || a[0]), 0]; W(a.length > 1 ? a[0] : "ra", 4 * (pc + 1)); next = q / 4; }
      else throw new Error(`unknown instruction "${op}"`);
    } catch (e) { throw new Error(`line ${ln} (${s}): ${e.message}`); }
    T.push({ pc, rd, S, ld, taken: next !== pc + 1 }); pc = next;
  }
  return { x, get: r => x[rn(r)], word: a => dv.getInt32(a, true), words: (a, k) => Array.from({ length: k }, (_, i) => dv.getInt32(a + 4 * i, true)), n, T, I };
}
const safe = f => { try { return f(); } catch (e) { return { err: e.message }; } };
const cycles = T => { let st = 0, br = 0; for (let i = 1; i < T.length; i++) { if (T[i - 1].ld && T[i - 1].rd && T[i].S.includes(T[i - 1].rd)) st++; if (T[i - 1].taken) br += 2; } return { st, br, all: T.length + 4 + st + br }; };
"""

lab(1, "Find where the time goes", tool=P, tested=T,
goal="Take the profile of a real-looking program, compute its CPU time, and decide with Amdahl's law which improvement is worth the money.",
hand=r"""
The program runs 4 billion instructions at 2 GHz:
| Class | Share | CPI
| ALU | 50% | 1
| Load, store | 30% | 3
| Branch | 15% | 2
| Divide | 5% | 20
$ CPI=0.5(1)+0.3(3)+0.15(2)+0.05(20)""",
steps="""
1. Compute the mean CPI and the CPU time by hand.
2. Write `cpi(mix)`. `mix` is a list of `[share, cycles]`.
3. Write `time(ic, cpi, hz)` in seconds.
4. Write `amdahl(p, s)`.
5. Run the tests.
6. Which share of the **time** do the divides need? They are only 5% of the instructions.
7. Compare three offers with your functions: a divider that is 4 times faster, a clock that is 10% faster, a cache that lowers the load/store CPI from 3 to 2.""",
code=dict(intro="`for (const [f, c] of mix) { ... }` goes through the list.", start='''
function cpi(mix) {
  let sum = 0;
  for (const [share, cycles] of mix) sum += cycles;   // TODO: weights
  return sum / mix.length;
}

function time(ic, cpi, hz) {
  return 0;            // TODO
}

function amdahl(p, s) {
  return s;            // TODO
}
''', test=r'''
const M = [[.5, 1], [.3, 3], [.15, 2], [.05, 20]];
test("mean CPI of the program is 2.7", near(cpi(M), 2.7, 1e-6), "you got " + show(cpi(M)));
test("another mix: 60% (1), 40% (2) gives 1.4", near(cpi([[.6, 1], [.4, 2]]), 1.4, 1e-6), "you got " + show(cpi([[.6, 1], [.4, 2]])));
test("time: 4e9 instructions, CPI 2.7, 2 GHz gives 5.4 s", near(time(4e9, 2.7, 2e9), 5.4, 1e-6), "you got " + show(time(4e9, 2.7, 2e9)));
test("Amdahl: 80% gets 10 times faster gives 3.571", near(amdahl(.8, 10), 3.5714, 1e-3), "you got " + show(amdahl(.8, 10)));
test("Amdahl: a part of 0% gives 1", near(amdahl(0, 100), 1, 1e-9), "you got " + show(amdahl(0, 100)));
test("Amdahl: 50% gets endlessly faster gives 2", near(amdahl(.5, 1e12), 2, 1e-3), "you got " + show(amdahl(.5, 1e12)));
const X = [], Y = []; for (let s = 1; s <= 40; s++) { X.push(s); Y.push(amdahl(.8, s)); } plot({ x: X, y: Y, xl: "how many times faster the part gets; line: speedup of the program (80%)" });
'''),
checks=r"""
num :: CPU time of the program :: 5.4 :: 1 :: s :: 4·10⁹ · 2.7 / 2·10⁹. :: IC · CPI / f.
num :: Share of the time that the divides need :: 37 :: 2 :: % :: 0.05 · 20 = 1.0 of 2.7. :: Their cycles, divided by the mean CPI.
num :: New time with a divider that is 4 times faster :: 3.9 :: 1 :: s :: CPI = 2.7 − 1.0 + 0.25 = 1.95. :: Divide needs 5 cycles.
num :: New time with the better cache (load/store CPI 2) :: 4.8 :: 1 :: s :: CPI = 2.7 − 0.3 = 2.4. :: 0.3 · 2 in place of 0.3 · 3.
mc :: Which offer is the best? :: The faster divider :: The faster clock :: The better cache :: All give the same :: 3.9 s, 4.91 s and 4.8 s.
""", fixes="""
The CPI is 6.5 :: You took the mean of the cycles without the shares.
Amdahl gives more than 1/(1 − p) :: The old part (1 − p) must stay in the denominator.
""", sol='''
function cpi(mix) {
  let sum = 0;
  for (const [share, cycles] of mix) sum += share * cycles;
  return sum;
}

function time(ic, cpi, hz) {
  return ic * cpi / hz;
}

function amdahl(p, s) {
  return 1 / ((1 - p) + p / s);
}
''', more="Profile a program of your own: in Python with `python -m cProfile`, in C with `perf`. Which function needs the most time?")

lab(2, "Write RISC-V assembly", tool=P, time="90 min", tested=T, links=RI,
goal="Write three real functions in RISC-V assembly: maximum of an array, length of a text, and a recursive factorial with the stack.",
hand=r"""
Write the C code first. For the maximum:
```
int max(int *a, int n) {      // a in a0, n in a1
  int m = a[0];
  while (n > 0) { if (*a > m) m = *a; a++; n--; }
  return m;                   // result in a0
}
```
Decide on paper which register holds what.""",
steps="""
1. Read the example `sum` in the code. It is finished.
2. Write `max`. The address of the array is in `a0`, the number of words in `a1`. The result goes to `a0`.
3. Write `strlen`: count the bytes until a byte is 0. Use `lbu` and steps of 1.
4. Write `fact` as a **recursive** function: `fact(n) = n * fact(n − 1)`, and `fact(1) = 1`.
5. For `fact`, save `ra` and `a0` on the stack before the call.
6. Run the tests. An error message gives the line number.
7. Draw the stack for `fact(3)` at its deepest point.""",
code=dict(intro="Write the assembly between the backticks. Every function begins with its label and ends with `ret`.", start='''
const PROGRAM = `
sum:                    # a0 = address, a1 = n
    li   t0, 0
s1: beqz a1, s2
    lw   t1, 0(a0)
    add  t0, t0, t1
    addi a0, a0, 4
    addi a1, a1, -1
    j    s1
s2: mv   a0, t0
    ret

max:                    # TODO
    lw   a0, 0(a0)
    ret

strlen:                 # TODO
    li   a0, 0
    ret

fact:                   # TODO: recursive, with the stack
    ret
`;
''', test=RV + r'''
if (typeof PROGRAM !== "string") { test("PROGRAM is a text", false); return; }
const f = (name, reg, o = {}) => safe(() => { const r = run(PROGRAM, { entry: name, reg, ...o }); const sp = r.get("sp"); return { v: r.get("a0"), n: r.n, sp }; }), t = (n, r, w) => test(n, r.v === w, r.err || "you got " + show(r.v) + ", expected " + w);
const A = [3, -7, 42, 19, 0, -100, 41], m = [[0x1000, A]];
t("sum of 7 numbers (given)", f("sum", { a0: 0x1000, a1: 7 }, { mem: m }), -2);
t("max of 3, -7, 42, 19, 0, -100, 41", f("max", { a0: 0x1000, a1: 7 }, { mem: m }), 42); t("max of only negative numbers", f("max", { a0: 0x2000, a1: 3 }, { mem: [[0x2000, [-5, -2, -9]]] }), -2); t("max of one number", f("max", { a0: 0x2000, a1: 1 }, { mem: [[0x2000, [8]]] }), 8);
const B = s => [[0x3000, [...s].map(c => c.charCodeAt(0)).concat(0)]]; t('strlen("RISC-V")', f("strlen", { a0: 0x3000 }, { bytes: B("RISC-V") }), 6); t("strlen of an empty text", f("strlen", { a0: 0x3000 }, { bytes: B("") }), 0);
t("fact(1)", f("fact", { a0: 1 }), 1); t("fact(5)", f("fact", { a0: 5 }), 120); const r = f("fact", { a0: 10 }); t("fact(10)", r, 3628800);
test("fact(10) gives back the stack pointer", !r.err && r.v === 3628800 && r.sp === 0xF000, r.err || (r.v !== 3628800 ? "first make the result right" : "sp is 0x" + (r.sp >>> 0).toString(16) + ", expected 0xf000"));
test("fact is recursive (it calls itself)", /fact:[\s\S]*\b(call|jal)\b[^\n]*fact/.test(PROGRAM));
'''),
checks=r"""
num :: `sum` for 7 numbers: how many instructions run (with ret)? :: 46 :: 0 :: :: 1 + 7 · 6 + 1 + 2: li, seven rounds of 6, the last beqz, mv and ret. :: Count one round first.
num :: How many bytes of stack does fact(10) need, if each call that calls again uses 16 bytes? :: 144 :: 0 :: bytes :: The calls for n = 10 down to 2 each save a frame: 9 · 16. :: fact(1) needs no frame, if you test first.
mc :: You forget to save `ra` in `fact`. What happens? :: An endless loop or a jump to a wrong place :: A wrong product only :: Nothing :: The result is 1 :: `call` overwrites ra.
mc :: Why does `strlen` need `lbu` and not `lw`? :: One character is one byte :: `lw` is slower :: Text is unsigned 32 bits :: The stack needs it :: Bytes, steps of 1.
""", fixes="""
"endless loop?" :: The counter or the address does not change, or `ra` was not saved.
"is not a multiple of 4" :: Add 4 for each word.
fact gives 1 for all numbers :: After the call, load the old `n` from the stack and multiply.
max of negative numbers gives 0 :: Start with the first element, not with 0.
""", sol='''
const PROGRAM = `
sum:                    # a0 = address, a1 = n
    li   t0, 0
s1: beqz a1, s2
    lw   t1, 0(a0)
    add  t0, t0, t1
    addi a0, a0, 4
    addi a1, a1, -1
    j    s1
s2: mv   a0, t0
    ret

max:
    lw   t0, 0(a0)      # t0 = maximum
m1: beqz a1, m3
    lw   t1, 0(a0)
    ble  t1, t0, m2
    mv   t0, t1
m2: addi a0, a0, 4
    addi a1, a1, -1
    j    m1
m3: mv   a0, t0
    ret

strlen:
    mv   t0, a0
l1: lbu  t1, 0(t0)
    beqz t1, l2
    addi t0, t0, 1
    j    l1
l2: sub  a0, t0, a0
    ret

fact:
    li   t0, 1
    ble  a0, t0, f1     # n <= 1: result 1
    addi sp, sp, -16
    sw   ra, 12(sp)
    sw   a0, 8(sp)
    addi a0, a0, -1
    call fact
    lw   t1, 8(sp)
    mul  a0, a0, t1
    lw   ra, 12(sp)
    addi sp, sp, 16
    ret
f1: li   a0, 1
    ret
`;
''', more="Write `sort` (bubble sort) for an array. Then compare your code with the output of a compiler at godbolt.org (choose a RISC-V gcc).")

lab(3, "Take floating-point numbers apart", tool=P, time="60 min", tested=T,
goal="Decode and encode IEEE 754 numbers bit by bit, and see where they lose precision.",
hand=r"""
Encode 6.5 by hand:
$ 6.5=110.1_2=1.101_2\times2^2
$ E=2+127=129
Write all 32 bits, then the 8 hex digits.""",
steps="""
1. Encode 6.5 on paper.
2. Write `decode(bits)`. `bits` is a whole number of 32 bits. Take out the sign, the exponent and the fraction with shifts and masks.
3. Handle the special cases: E = 0 and F = 0 is 0. E = 255 and F = 0 is infinity. E = 255 with another F is `NaN`.
4. Write `encode(x)` for normal numbers that fit exactly.
5. Run the tests.
6. Look at the last test: from which whole number on can a `float` not count by 1 any more?""",
code=dict(intro="`(bits >>> 23) & 0xFF` takes 8 bits out. `2 ** n` is a power. `Math.floor(Math.log2(x))` gives the exponent. Use `>>> 0` to make a result unsigned.", start='''
function decode(bits) {
  const S = bits >>> 31;
  const E = 0;               // TODO
  const F = 0;               // TODO: 23 bits
  return S ? -1 : 1;         // TODO
}

function encode(x) {
  // TODO: sign, exponent + 127, fraction * 2 ** 23
  return 0;
}
''', test=r'''
const dv = new DataView(new ArrayBuffer(4)), bits = x => (dv.setFloat32(0, x), dv.getUint32(0)), hx = v => typeof v === "number" ? "0x" + (v >>> 0).toString(16).toUpperCase().padStart(8, "0") : show(v);
for (const x of [6.5, -0.75, 1, 100.25, -1024, 2 ** -10]) test(`decode ${hx(bits(x))} gives ${x}`, decode(bits(x)) === x, "you got " + show(decode(bits(x))));
test("decode 0x00000000 gives 0", decode(0) === 0, "you got " + show(decode(0))); test("decode 0x7F800000 gives Infinity", decode(0x7F800000) === Infinity, "you got " + String(decode(0x7F800000))); test("decode 0x7FC00000 gives NaN", Number.isNaN(decode(0x7FC00000)), "you got " + String(decode(0x7FC00000)));
for (const x of [6.5, -0.75, 1, 100.25, 0.15625]) test(`encode ${x} gives ${hx(bits(x))}`, (encode(x) >>> 0) === bits(x) && typeof encode(x) === "number", "you got " + hx(encode(x)));
'''),
checks=r"""
num :: The stored exponent of 6.5 :: 129 :: 0 :: :: 2 + 127. :: Add the bias.
mc :: Which hex pattern is 6.5? :: 0x40D00000 :: 0x40A00000 :: 0xC0D00000 :: 0x41D00000 :: 0 10000001 1010000…
num :: The first positive whole number that a float cannot store exactly :: 16777217 :: 0 :: :: 2²⁴ + 1. The fraction has 23 bits and the hidden 1. :: 2 to the power (23 + 1), plus 1.
mc :: A GPS program adds 0.1 s to a float clock ten times each second. After some days the time is wrong. What is the best repair? :: Count ticks in an integer, and compute the time from it :: Add 0.10001 :: Use a faster CPU :: Round after each step :: 0.1 is not exact in binary.
mc :: What is `x === x` for x = NaN? :: false :: true :: NaN :: An error :: NaN is not equal to anything.
""", fixes="""
All results are half or double :: The hidden 1: use `1 + F / 2 ** 23`.
encode of −0.75 is negative :: Use `>>> 0` at the end.
0x00000000 gives a tiny number :: Test E = 0 and F = 0 first.
""", sol='''
function decode(bits) {
  const S = bits >>> 31;
  const E = (bits >>> 23) & 0xFF;
  const F = bits & 0x7FFFFF;
  const sign = S ? -1 : 1;
  if (E === 255) return F ? NaN : sign * Infinity;
  if (E === 0) return sign * F * 2 ** -149;
  return sign * (1 + F / 2 ** 23) * 2 ** (E - 127);
}

function encode(x) {
  if (x === 0) return 0;
  const S = x < 0 ? 1 : 0, a = Math.abs(x);
  const e = Math.floor(Math.log2(a));
  const F = (a / 2 ** e - 1) * 2 ** 23;
  return ((S << 31) | ((e + 127) << 23) | F) >>> 0;
}
''', more="Do the same for the 16-bit format of machine learning (bfloat16): 1 + 8 + 7 bits. How many digits are left?")

lab(4, "Remove the stalls", tool=P, time="75 min", tested=T, links=RI,
goal="The page counts the cycles of a five-stage pipeline with forwarding. Change the order of the code, so that the same result needs fewer cycles.",
hand=r"""
The loop computes `c[i] = a[i] + b[i]` for 8 words. The rules of this pipeline:
- a load followed directly by its user costs 1 cycle
- a taken branch or jump costs 2 cycles
$ \text{cycles}=\text{instructions}+4+\text{stalls}
Count the stalls of **one** round of the starter.""",
steps="""
1. Count the cycles of one round by hand.
2. Run the starter. The result is right, but it needs too many cycles.
3. **Step 1:** move an `addi` between the second load and the `add`. Correct the offsets that change.
4. **Step 2:** the loop has a branch at the top and a jump at the bottom. Put one branch at the bottom only.
5. **Step 3:** unroll the loop: do two elements in one round.
6. Reach 75 cycles or fewer. The code must also work for other numbers in the arrays. The length is always 8.
7. Look at your code: which instructions are only there for the loop?""",
code=dict(intro="Inputs: `a0` = address of a, `a1` = address of b, `a2` = address of c, `a3` = 8.", start='''
const PROGRAM = `
add8:
loop: beqz a3, end
      lw   t0, 0(a0)
      lw   t1, 0(a1)
      add  t2, t0, t1
      sw   t2, 0(a2)
      addi a0, a0, 4
      addi a1, a1, 4
      addi a2, a2, 4
      addi a3, a3, -1
      j    loop
end:  ret
`;
''', test=RV + r'''
if (typeof PROGRAM !== "string") { test("PROGRAM is a text", false); return; }
const go = (A, B) => safe(() => { const r = run(PROGRAM, { entry: "add8", reg: { a0: 0x1000, a1: 0x2000, a2: 0x3000, a3: 8 }, mem: [[0x1000, A], [0x2000, B]], max: 5000 }); return { c: r.words(0x3000, 8), after: r.word(0x3020), ...cycles(r.T), n: r.n }; });
const A = [1, 2, 3, 4, 5, 6, 7, 8], B = [10, 20, 30, 40, 50, 60, 70, 80], r = go(A, B), q = go([5, -5, 9, 0, 1, 1, 1, 100], [1, 2, 3, 4, 5, 6, 7, 8]);
test("the result is right", !r.err && A.every((v, i) => r.c[i] === v + B[i]), r.err || "c = " + show(r.c)); test("other numbers work too", !q.err && show(q.c) === show([6, -3, 12, 4, 6, 7, 8, 108]), q.err || "c = " + show(q.c)); test("nothing is written behind c", !r.err && r.after === 0, r.err || "c[8] is " + r.after);
if (!r.err) { const d = `${r.n} instructions, ${r.st} load-use stalls, ${r.br} branch cycles: ${r.all} cycles`; test("step 1: not more than 104 cycles (no load-use stall)", r.all <= 104, d); test("step 2: not more than 91 cycles (one branch for each round)", r.all <= 91, d); test("step 3: not more than 75 cycles (unrolled)", r.all <= 75, d); }
'''),
checks=r"""
num :: Cycles of the starter :: 112 :: 0 :: :: 82 instructions + 4 + 8 load-use stalls + 18 for nine taken jumps. :: Read the message of a red line.
num :: Load-use stalls in one round of the starter :: 1 :: 0 :: :: `lw t1` is followed directly by `add t2, t0, t1`. :: Look for a load and its user.
num :: Speedup when you come from 112 to 63 cycles :: 1.78 :: 2 :: :: 112/63. The work is the same: 16 loads, 8 adds, 8 stores. :: Old time divided by new time.
mc :: Why is `sw t2, 0(a2)` directly after `add t2, t0, t1` no problem? :: Forwarding from the ALU :: Stores need no data :: t2 is a temporary :: The cache is fast :: No load is involved.
mc :: What is the price of unrolling a loop many times? :: Longer code, which may not fit in the instruction cache :: A wrong result :: More branches :: More data accesses :: Code size.
""", fixes="""
c is shifted by one place :: You moved `addi` in front of an access: change its offset by −4.
"nothing is written behind c" fails :: The loop runs one round too many.
Only one element of two is right after unrolling :: The second pair needs the offset 4, and the addresses grow by 8.
""", sol='''
const PROGRAM = `
add8:
loop: lw   t0, 0(a0)
      lw   t1, 0(a1)
      lw   t3, 4(a0)
      lw   t4, 4(a1)
      add  t2, t0, t1
      add  t5, t3, t4
      sw   t2, 0(a2)
      sw   t5, 4(a2)
      addi a0, a0, 8
      addi a1, a1, 8
      addi a2, a2, 8
      addi a3, a3, -2
      bnez a3, loop
      ret
`;
''', more="Unroll the loop completely. How many cycles does it need now, and what is the price?")

T5 = r"""
if (typeof simulate !== "function") { test("simulate() is a function", false); return; }
const go = (A, S, W, B) => { try { return simulate(A, S, W, B); } catch (e) { return e.message; } }, t = (n, g, w) => test(n, g === w, "you got " + show(g) + ", expected " + w);
t("the same address three times: 2 hits", go([0, 0, 0], 4, 1, 16), 2); t("four words in one block: 3 hits", go([0, 4, 8, 12], 4, 1, 16), 3); t("direct mapped: 0 and 64 fight for set 0", go([0, 64, 0, 64], 4, 1, 16), 0); t("the same with 2 ways: 2 hits", go([0, 64, 0, 64], 4, 2, 16), 2);
t("LRU: 0, 64, 0, 128, 0, 64 with 2 ways", go([0, 64, 0, 128, 0, 64], 4, 2, 16), 2);
const N = 64, row = [], col = []; for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) { row.push(4 * (N * i + j)); col.push(4 * (N * j + i)); }
const a = go(row, 32, 2, 32), b = go(col, 32, 2, 32); t("64 x 64 matrix along the rows (2 KB cache): hits", a, 3584); t("the same matrix along the columns: hits", b, 0);
const X = [], Y = []; for (let k = 2; k <= 10; k++) { X.push(k); Y.push(100 * (1 - go(col, 2 ** k, 2, 32) / 4096)); } plot({ x: X, y: Y, xl: "log2 of the number of sets; line: miss rate in % along the columns" });
"""
lab(5, "Write a cache simulator", tool=P, time="75 min", tested=T, links=RI,
goal="Program a cache with sets, ways and LRU. Then see why the order of two loops can change the speed of a program many times.",
hand=r"""
A cache has 4 sets, 1 way and 16-byte blocks. For the address 64:
$ \text{block}=\frac{64}{16}=4\qquad \text{set}=4\bmod4=0
Go through the addresses 0, 64, 0, 64 by hand. Then do the same with 2 ways.""",
steps="""
1. Do the hand example, first with 1 way, then with 2 ways.
2. Write `simulate(addresses, sets, ways, blockSize)`. It returns the number of hits.
3. For each address: block number, set, then look in this set.
4. For LRU, keep each set as a list. The block that was used last goes to the end. If the list is too long, remove the first one.
5. Run the tests. The last ones use a matrix of 64 × 64 words.
6. Look at the plot: at which cache size do the misses along the columns fall?""",
code=dict(intro="`list.indexOf(b)` gives the position or −1. `list.splice(i, 1)` removes one item, `list.push(b)` adds one at the end, `list.shift()` removes the first.", start="""
function simulate(addresses, sets, ways, blockSize) {
  const cache = [];
  for (let s = 0; s < sets; s++) cache.push([]);
  let hits = 0;
  for (const a of addresses) {
    const block = Math.floor(a / blockSize);
    // TODO: set, hit or miss, LRU
  }
  return hits;
}
""", test=T5),
checks=r"""
num :: Miss rate along the rows (32-byte blocks, 4-byte words) :: 12.5 :: 1 :: % :: One miss for 8 words: 512 of 4096. :: 1 of 8.
num :: Average access time along the rows: hit 1 ns, penalty 80 ns :: 11 :: 1 :: ns :: 1 + 0.125 · 80. :: AMAT.
num :: Average access time along the columns with the same cache :: 81 :: 1 :: ns :: Every access misses. :: Miss rate 100%.
num :: One column touches 64 blocks. How large must a 2-way cache with 32-byte blocks be to keep them all, in KB? Think about which sets they use. :: 16 :: 0 :: KB :: The rows are 256 bytes apart: 8 sets. So the 64 blocks use only 1/8 of the sets: 64 · 8 / 2 ways = 256 sets · 2 · 32 bytes. :: Look at the plot: where does the miss rate fall?
mc :: What is the cheapest repair for the slow program? :: Exchange the two loops :: Buy a larger cache :: Use `double` :: Raise the clock rate :: One line of code.
""", fixes="""
Everything is a hit after the first access :: You compare the set number and not the block number.
The LRU test fails :: After a hit, move the block to the end of the list.
Too many hits :: Remove the oldest block when the list is longer than `ways`.
""", sol="""
function simulate(addresses, sets, ways, blockSize) {
  const cache = [];
  for (let s = 0; s < sets; s++) cache.push([]);
  let hits = 0;
  for (const a of addresses) {
    const block = Math.floor(a / blockSize);
    const set = cache[block % sets];
    const i = set.indexOf(block);
    if (i >= 0) { hits++; set.splice(i, 1); }
    set.push(block);
    if (set.length > ways) set.shift();
  }
  return hits;
}
""", more="Write a matrix multiplication in C with the loop orders ijk and ikj for N = 1000, and measure the time of both.")

T6 = r"""
if (typeof translate !== "function") { test("translate() is a function", false); return; }
const M = {}; const V = 1, R = 2, W = 4, root = 0x80; const pte = (ppn, f) => ppn * 1024 + f; M[root * 4096 + 4 * 0] = pte(0x81, V); M[root * 4096 + 4 * 768] = pte(0x82, V); M[0x81 * 4096 + 4 * 1] = pte(0x1F2, V | R | W); M[0x81 * 4096 + 4 * 2] = pte(0x0A7, V | R); M[0x81 * 4096 + 4 * 3] = pte(0x0A8, R | W); M[0x82 * 4096 + 4 * 1023] = pte(0x345, V | R | W);
let n = 0; const read = a => { n++; if (a % 4) throw new Error("the address of an entry must be a multiple of 4"); return M[a] || 0; }, go = (va, w) => { n = 0; try { return translate(va, w, read, root); } catch (e) { return e.message; } }, hx = v => typeof v === "number" ? "0x" + v.toString(16).toUpperCase() : show(v);
const t = (d, va, w, r) => { const g = go(va, w); test(d, g === r, "you got " + hx(g) + ", expected " + hx(r)); };
t("read 0x00001ABC", 0x1ABC, false, 0x1F2ABC); t("write 0x00001ABC", 0x1ABC, true, 0x1F2ABC); t("read 0x00002010 (read only page)", 0x2010, false, 0xA7010); t("write 0x00002010: not allowed", 0x2010, true, "fault"); t("read 0x00003000: V = 0", 0x3000, false, "fault"); t("read 0x00400000: no second table", 0x400000, false, "fault"); t("read 0xC03FFFFC (last page of the upper table)", 0xC03FFFFC, false, 0x345FFC);
go(0x1ABC, false); test("a good translation reads exactly 2 entries", n === 2, n + " reads");
"""
lab(6, "Translate addresses with a page table", tool=P, time="75 min", tested=T,
goal="Be the MMU: walk through the two-level page table of RISC-V Sv32, and find page faults.",
hand=r"""
Split the address 0x00001ABC into 10, 10 and 12 bits:
$ \text{VPN1}=0\qquad \text{VPN0}=1\qquad \text{offset}=\mathrm{ABC}_{16}
An entry has the frame number (PPN) in the upper bits and 10 flag bits: V is bit 0, R bit 1, W bit 2.""",
steps="""
1. Split 0xC03FFFFC by hand too. VPN1 is 768, and VPN0 is 1023.
2. Write `translate(va, write, read, root)`. `root` is the frame number of the first table. `read(address)` gives one entry of 4 bytes.
3. First entry: at `root * 4096 + 4 * vpn1`. If V = 0, return `"fault"`.
4. Its PPN is the frame of the second table. Second entry: at `ppn * 4096 + 4 * vpn0`.
5. Check V, then R for reading and W for writing.
6. The physical address is `ppn * 4096 + offset`.
7. Run the tests. Then think: how many reads would a TLB save?""",
code=dict(intro="JavaScript bit operations work with 32 signed bits. For large addresses, use `Math.floor(va / 4096)` and `va % 4096`. `entry & 1` tests the bit V.", start="""
function translate(va, write, read, root) {
  const offset = va % 4096;
  const vpn = Math.floor(va / 4096);     // 20 bits
  // TODO: vpn1, vpn0, first entry, second entry, checks
  return va;
}
""", test=T6),
checks=r"""
num :: VPN1 of the address 0xC03FFFFC :: 768 :: 0 :: :: C0 00 00 00 / 4 MB = 768. :: The upper 10 bits.
num :: How much memory does one entry of the first table cover, in MB? :: 4 :: 0 :: MB :: 1024 pages of 4 KB. :: One complete second table.
num :: A program uses 3 pages near address 0 and 2 pages near the top. How many frames do its page tables need? :: 3 :: 0 :: :: The root and two second-level tables. A flat table would need 1024. :: Count the tables.
mc :: The page is valid, but W = 0, and the program writes. Is this always an error? :: No, it can be copy on write :: Yes, always :: Yes, the disk is full :: No, the write is ignored :: The system may copy the page and continue.
mc :: Every load now needs 3 memory accesses. What brings it back to about 1? :: The TLB :: A larger page table :: More levels :: A slower clock :: It keeps the last translations.
""", fixes="""
The address is negative :: You used `<<` with a large number. Multiply by 4096.
"a good translation reads exactly 2 entries" fails :: Keep the entry in a variable, do not read it two times.
The PPN is too large :: Remove the 10 flag bits: `Math.floor(entry / 1024)`.
""", sol="""
function translate(va, write, read, root) {
  const offset = va % 4096;
  const vpn = Math.floor(va / 4096);
  const vpn1 = Math.floor(vpn / 1024), vpn0 = vpn % 1024;
  const e1 = read(root * 4096 + 4 * vpn1);
  if (!(e1 & 1)) return "fault";
  const e0 = read(Math.floor(e1 / 1024) * 4096 + 4 * vpn0);
  if (!(e0 & 1)) return "fault";
  if (write ? !(e0 & 4) : !(e0 & 2)) return "fault";
  return Math.floor(e0 / 1024) * 4096 + offset;
}
""", more="Add a TLB with 4 entries and LRU. Count the reads for a loop over 16 pages, and for a loop over 3 pages.")

T7 = r"""
if (typeof makeUart !== "function") { test("makeUart() is a function", false); return; }
const mk = n => { const u = makeUart(n); if (!u || typeof u.isr !== "function" || typeof u.read !== "function" || typeof u.available !== "function") throw new Error("makeUart() must return { isr, read, available }"); return u; };
let u = mk(8); test("empty: available() is 0, read() is -1", u.available() === 0 && u.read() === -1, `you got ${show(u.available())}, ${show(u.read())}`);
u.isr(65); u.isr(66); u.isr(67); test("three bytes wait", u.available() === 3, "you got " + show(u.available())); const g = [u.read(), u.read(), u.read(), u.read()]; test("they come out in the same order", show(g) === "[65,66,67,-1]", "you got " + show(g));
u = mk(8); for (let i = 0; i < 20; i++) u.isr(i); test("size 8: 7 bytes fit, the rest is lost", u.available() === 7, "you got " + show(u.available())); const h = []; let c; while ((c = u.read()) >= 0 && h.length < 30) h.push(c); test("the oldest bytes are kept", show(h) === "[0,1,2,3,4,5,6]", "you got " + show(h)); test("lost() counts 13 bytes", typeof u.lost === "function" && u.lost() === 13, "you got " + show(u.lost && u.lost()));
u = mk(16); let ok = true, exp = 0, put = 0, s = 5; for (let k = 0; k < 5000; k++) { s = (s * 16807) % 2147483647; const w = s % 6, r = (s >> 8) % 7; for (let i = 0; i < w && u.available() < 15; i++) u.isr(put++ & 255); for (let i = 0; i < r; i++) { const v = u.read(); if (v >= 0) { if (v !== (exp & 255)) ok = false; exp++; } } } test("5000 rounds of mixed writing and reading", ok && put === exp + u.available() && put > 5000, `${put} bytes in, ${exp} out`);
if (typeof load !== "function") { test("load() is a function", false); return; } test("load: 115200 baud, 200 cycles, 80 MHz is 2.88%", near(load(115200, 200, 80e6), 2.88, 1e-6), "you got " + show(load(115200, 200, 80e6)));
"""
lab(7, "Write a UART driver with an interrupt", tool=P, time="60 min", tested=T,
goal="Write the ring buffer that sits between the receive interrupt and the main loop. It is part of almost every microcontroller project.",
hand=r"""
A UART receives 115200 baud, with 10 bits for each byte:
$ \frac{115200}{10}=11\,520\ \text{bytes each second}
The interrupt needs 200 cycles at 80 MHz. Compute the CPU load, and the time until a buffer for 127 bytes is full.""",
steps="""
1. Do the two calculations.
2. Draw a ring of 8 places. Head shows where the next byte goes, tail shows the oldest byte.
3. `isr(byte)` puts one byte in the ring. If the next head would be equal to the tail, the ring is full: count the byte as lost.
4. `read()` gives the oldest byte, or −1 when the ring is empty.
5. `available()` gives the number of bytes. Be careful when head is smaller than tail.
6. Write `load(baud, cycles, hz)` in percent.
7. Run the tests. Then look at your `isr`: does it wait or print anywhere? It must not.""",
code=dict(intro="The functions inside share `head`, `tail` and `buf`. `%` gives the remainder.", start="""
function makeUart(size) {
  const buf = new Array(size).fill(0);
  let head = 0, tail = 0, lost = 0;
  return {
    isr(byte) { buf[head] = byte; head = head + 1; },   // TODO: ring, full
    read() { return buf[tail]; },                       // TODO
    available() { return head - tail; },                // TODO
    lost() { return lost; },
  };
}

function load(baud, cycles, hz) {
  return 0;                                             // TODO: percent
}
""", test=T7),
checks=r"""
num :: CPU load of the interrupt :: 2.88 :: 1 :: % :: 11 520 · 200 / 80 000 000. :: Bytes each second times cycles.
num :: Time until 127 bytes are full :: 11 :: 2 :: ms :: 127/11 520 s. The main loop must come back earlier. :: Bytes divided by bytes each second.
mc :: The main loop has a `delay(50)`. What happens with this buffer at full speed? :: Bytes get lost :: Nothing :: The UART gets slower :: The bytes come twice :: 50 ms is longer than 11 ms.
mc :: In C, why must `head` be `volatile`? :: The interrupt changes it, and the compiler must read it again :: It is faster :: It saves RAM :: It makes `head++` safe between two cores :: Changed outside of the normal flow.
mc :: Why does one place stay free? :: Otherwise full and empty would look the same :: For the stop bit :: For the parity :: The CPU needs it :: head = tail means empty.
""", fixes="""
Bytes come out as undefined :: `head` runs out of the buffer: use `(head + 1) % size`.
available() is negative :: Use `(head - tail + size) % size`.
8 bytes fit and not 7 :: Test "full" before you write: is the **next** head equal to the tail?
""", sol="""
function makeUart(size) {
  const buf = new Array(size).fill(0);
  let head = 0, tail = 0, lost = 0;
  return {
    isr(byte) {
      const next = (head + 1) % size;
      if (next === tail) { lost++; return; }
      buf[head] = byte;
      head = next;
    },
    read() {
      if (head === tail) return -1;
      const b = buf[tail];
      tail = (tail + 1) % size;
      return b;
    },
    available() { return (head - tail + size) % size; },
    lost() { return lost; },
  };
}

function load(baud, cycles, hz) {
  return baud / 10 * cycles / hz * 100;
}
""", more="Write the same driver in C for an ESP32 or an Arduino, and test it with a long text from a PC.")

T8 = r"""
if (typeof schedule !== "function" || typeof speedup !== "function") { test("schedule() and speedup() are functions", false); return; }
const J = [["six equal tasks on 3 cores", [2, 2, 2, 2, 2, 2], 3, 4], ["one long task on 4 cores", [1, 1, 1, 1, 8], 4, 8], ["7, 6, 5, 4, 3, 2, 1 on 2 cores", [1, 2, 3, 4, 5, 6, 7], 2, 14], ["12 mixed tasks on 4 cores", [9, 1, 7, 3, 8, 2, 6, 4, 5, 5, 3, 7], 4, 16]];
for (const [d, T, n, w] of J) { let P; try { P = schedule(T.slice(), n); } catch (e) { test(d, false, e.message); continue; } const flat = Array.isArray(P) && P.length === n && P.every(Array.isArray) ? P.flat().sort((a, b) => a - b) : null; const okp = flat && show(flat) === show(T.slice().sort((a, b) => a - b)); test(d + ": every task is planned once", okp, "you returned " + show(P)); if (okp) { const m = Math.max(...P.map(L => L.reduce((a, b) => a + b, 0))); test(`  finished after ${w} s or earlier`, m <= w, m + " s: " + show(P)); } }
test("speedup: p = 0.9, 8 cores, no overhead gives 4.706", near(speedup(.9, 8, 0), 4.70588, 1e-4), "you got " + show(speedup(.9, 8, 0))); test("speedup with an overhead of 0.01 for each core: 8 cores give 3.419", near(speedup(.9, 8, .01), 3.41880, 1e-4), "you got " + show(speedup(.9, 8, .01)));
const X = [], Y = []; for (let n = 1; n <= 40; n++) { X.push(n); Y.push(speedup(.9, n, .01)); } plot({ x: X, y: Y, xl: "cores; line: speedup for p = 0.9 with overhead" });
"""
lab(8, "Share the work between cores", tool=P, time="60 min", tested=T,
goal="Plan tasks on several cores so that all cores finish at nearly the same time. Then find out why more cores can make a program slower.",
hand=r"""
90% of a program is parallel. Each core adds an overhead of 1% of the serial time:
$ S(n)=\frac{1}{(1-p)+\frac{p}{n}+0.01n}
Compute S for 8 cores. Find the n where the term \(\frac{0.9}{n}+0.01n\) is the smallest.""",
steps="""
1. Do the calculation for 8 cores.
2. Write `schedule(tasks, n)`. Return a list with n lists: the tasks of each core.
3. First take the tasks in the given order, and always give the next one to the core that is free first. Which test fails?
4. Sort the tasks from long to short before you give them out.
5. Write `speedup(p, n, o)`: `o` is the overhead for each core.
6. Look at the plot: the speedup has a maximum.
7. Compare with a real program: a video export with 1, 2, 4 and 8 threads.""",
code=dict(intro="`tasks.sort((a, b) => b - a)` sorts from long to short. Keep a list `end` with the time when each core gets free.", start="""
function schedule(tasks, n) {
  const plan = [];
  for (let i = 0; i < n; i++) plan.push([]);
  tasks.forEach((t, i) => plan[i % n].push(t));    // TODO: better
  return plan;
}

function speedup(p, n, o) {
  return n;                                        // TODO
}
""", test=T8),
checks=r"""
num :: Speedup for 8 cores with the overhead :: 3.42 :: 1 :: :: 1/(0.1 + 0.1125 + 0.08). :: Add the three parts of the denominator.
num :: The best number of cores (whole number) :: 9 :: 0 :: :: The smallest value of 0.9/n + 0.01n is near n = √90 = 9.5. n = 9 and n = 10 both give 0.19. Take the cheaper one. :: Test 8, 9, 10 and 11.
num :: Tasks of 1, 1, 1, 1 and 8 s: the shortest possible time with 100 cores :: 8 :: 0 :: s :: The long task cannot be split. :: The longest task.
mc :: Four threads add numbers to one shared total with a lock, and it is slower than one thread. What is better? :: Each thread has an own sum, and you add the four sums at the end :: Eight threads :: Two locks :: No lock :: Reduction.
mc :: You remove the lock, and the result is sometimes wrong. Why? :: Two threads read the same old value :: The CPU makes calculation errors :: The numbers are too large :: The cache is too small :: Lost update.
""", fixes="""
"every task is planned once" fails :: Return n lists, also for a core without work.
The last job needs more than 16 s :: Sort from long to short, then give each task to the core with the smallest end time.
""", sol="""
function schedule(tasks, n) {
  const plan = [], end = [];
  for (let i = 0; i < n; i++) { plan.push([]); end.push(0); }
  for (const t of [...tasks].sort((a, b) => b - a)) {
    const i = end.indexOf(Math.min(...end));
    plan[i].push(t);
    end[i] += t;
  }
  return plan;
}

function speedup(p, n, o) {
  return 1 / ((1 - p) + p / n + o * n);
}
""", more="Write a program with threads in C, Python (multiprocessing) or Java that counts prime numbers. Plot the speedup for 1 to 8 workers.")

# machine code for the project
r_ = {n: i for i, n in enumerate(R7)}
def A(op, *a):
    g = lambda x: r_[x]
    if op in ("slli", "srli"): return a[2] << 20 | g(a[1]) << 15 | (1 if op == "slli" else 5) << 12 | g(a[0]) << 7 | 0x13
    if op == "jalr": return (a[2] & 0xfff) << 20 | g(a[1]) << 15 | g(a[0]) << 7 | 0x67
    if op == "lw": return enc("lw", g(a[0]), g(a[2]), 0, a[1])
    if op == "sw": return enc("sw", 0, g(a[2]), g(a[0]), a[1])
    if op in ("beq", "bne", "blt", "bge"): return enc(op, 0, g(a[0]), g(a[1]), a[2])
    if op in ("jal", "lui"): return enc(op, g(a[0]), 0, 0, a[1])
    if op in ("addi", "slti", "xori", "ori", "andi"): return enc(op, g(a[0]), g(a[1]), 0, a[2])
    return enc(op, g(a[0]), g(a[1]), g(a[2]))
Z = "zero"
PR = {
 "alu": [A("addi", "t0", Z, 100), A("addi", "t1", Z, -7), A("add", "a0", "t0", "t1"), A("sub", "a1", "t0", "t1"), A("and", "a2", "t0", "t1"), A("or", "a3", "t0", "t1"), A("xor", "a4", "t0", "t1"), A("slt", "a5", "t1", "t0"), A("sll", "a6", "t0", "a5"), A("sra", "a7", "t1", "a5"), A("srl", "s2", "t1", "a5"), A("addi", Z, Z, 5), A("lui", "s3", 0x12345), A("addi", "s3", "s3", 0x678), A("andi", "s4", "t1", 15), A("ori", "s5", "t0", 3), A("xori", "s6", "t0", -1), A("slti", "s7", "t1", 0), A("slli", "s8", "t0", 4), A("srli", "s9", "t0", 2)],
 "mem": [A("addi", "t0", Z, 0x400), A("addi", "t1", Z, 77), A("sw", "t1", 0, "t0"), A("sw", "t0", 8, "t0"), A("lw", "a0", 0, "t0"), A("lw", "a1", 8, "t0"), A("addi", "t0", "t0", 16), A("sw", "t1", -4, "t0"), A("lw", "a2", -4, "t0")],
 # sum 1..10
 "sum": [A("addi", "a0", Z, 0), A("addi", "t0", Z, 10), A("beq", "t0", Z, 16), A("add", "a0", "a0", "t0"), A("addi", "t0", "t0", -1), A("jal", Z, -12)],
 # max of 6 words at 0x400
 "max": [A("addi", "a1", Z, 0x400), A("addi", "a2", Z, 6), A("lw", "a0", 0, "a1"), A("lw", "t1", 0, "a1"), A("bge", "a0", "t1", 8), A("add", "a0", "t1", Z), A("addi", "a1", "a1", 4), A("addi", "a2", "a2", -1), A("bne", "a2", Z, -20)],
 # main calls f twice, f(a0) = a0 * a0 by adding; result 144 + 25
 "call": [A("addi", "a0", Z, 12), A("jal", "ra", 28), A("add", "s0", "a0", Z), A("addi", "a0", Z, 5), A("jal", "ra", 16), A("add", "s1", "a0", Z), A("add", "a0", "s0", "s1"), A("jal", Z, 32), A("addi", "t0", "a0", 0), A("addi", "t1", Z, 0), A("add", "t1", "t1", "a0"), A("addi", "t0", "t0", -1), A("blt", Z, "t0", -8), A("add", "a0", "t1", Z), A("jalr", Z, "ra", 0)],
}
JP = "const PR = {" + ",".join(f"{k}: [{', '.join('0x%08X' % w for w in v)}]" for k, v in PR.items()) + "};\n"
T9 = JP + r"""
if (typeof step !== "function") { test("step() is a function", false); return; }
const REG = "zero ra sp gp tp t0 t1 t2 s0 s1 a0 a1 a2 a3 a4 a5 a6 a7 s2 s3 s4 s5 s6 s7 s8 s9 s10 s11 t3 t4 t5 t6".split(" ");
const go = (k, data = [], max = 3000) => { const P = PR[k], M = new Int32Array(1024); data.forEach((v, i) => M[256 + i] = v); const x = new Int32Array(32), cpu = { pc: 0, x, fetch: a => P[a / 4] >>> 0, load: a => { if (a % 4 || a < 0 || a > 4092) throw new Error("bad address " + a); return M[a / 4]; }, store: (a, v) => { if (a % 4 || a < 0 || a > 4092) throw new Error("bad address " + a); M[a / 4] = v; } }; let n = 0; try { while (cpu.pc >= 0 && cpu.pc < P.length * 4) { if (++n > max) throw new Error(`the program does not end (pc = ${cpu.pc})`); step(cpu); } } catch (e) { return { err: `${e.message}, at pc = ${cpu.pc}, instruction 0x${(P[cpu.pc / 4] >>> 0).toString(16).padStart(8, "0")}` }; } return { g: r => x[REG.indexOf(r)], M, n }; };
let r = go("alu"); if (r.err) test("the ALU program runs", false, r.err); else { test("the ALU program runs", true); for (const [g, w, d] of [["a0", 93, "add: 100 + (−7)"], ["a1", 107, "sub: 100 − (−7)"], ["a2", 100 & -7, "and"], ["a3", 100 | -7, "or"], ["a4", 100 ^ -7, "xor"], ["a5", 1, "slt (signed)"], ["a6", 200, "sll"], ["a7", -4, "sra keeps the sign"], ["s2", 2147483644, "srl fills with 0"], ["zero", 0, "x0 stays 0"], ["s3", 0x12345678, "lui and addi"], ["s4", 9, "andi"], ["s5", 103, "ori"], ["s6", -101, "xori"], ["s7", 1, "slti"], ["s8", 1600, "slli"], ["s9", 25, "srli"]]) test(d, r.g(g) === w, "you got " + r.g(g) + ", expected " + w); }
r = go("mem"); test("lw and sw, also with a negative offset", !r.err && r.g("a0") === 77 && r.g("a1") === 0x400 && r.g("a2") === 77, r.err || show([r.g("a0"), r.g("a1"), r.g("a2")]));
r = go("sum"); test("loop with beq and jal: 1 + 2 + ... + 10 = 55", !r.err && r.g("a0") === 55, r.err || "you got " + show(r.g("a0"))); r = go("max", [4, -9, 31, 7, 30, -50]); test("maximum of an array with bge and bne: 31", !r.err && r.g("a0") === 31, r.err || "you got " + show(r.g("a0")));
r = go("call"); test("two function calls with jal and jalr: 144 + 25 = 169", !r.err && r.g("a0") === 169, r.err || "you got " + show(r.g("a0")));
"""
lab(9, "Final project: build a RISC-V processor in software", tool=P, time="5 to 8 hours", tested=T, links=RI, project=True, m=4,
goal=r"""
Write a program that runs real RISC-V machine code. It fetches a 32-bit word, decodes it, and executes it, as the hardware does. At the end, five programs run on **your** processor.
| Format | Bits, from the highest to the lowest
| R | funct7 (7), rs2 (5), rs1 (5), funct3 (3), rd (5), opcode (7)
| I | imm[11:0], rs1, funct3, rd, opcode
| S | imm[11:5], rs2, rs1, funct3, imm[4:0], opcode
| B | imm[12], imm[10:5], rs2, rs1, funct3, imm[4:1], imm[11], opcode
| U | imm[31:12], rd, opcode
| J | imm[20], imm[10:1], imm[11], imm[19:12], rd, opcode
The needed instructions and their codes are in this table.
| Opcode | Instructions (funct3)
| `0x33` | add, sub (0), sll (1), slt (2), xor (4), srl, sra (5), or (6), and (7). funct7 = 32 for sub and sra
| `0x13` | addi (0), slli (1), slti (2), xori (4), srli (5), ori (6), andi (7)
| `0x03` | lw (2)
| `0x23` | sw (2)
| `0x63` | beq (0), bne (1), blt (4), bge (5)
| `0x6F`, `0x67` | jal, jalr
| `0x37` | lui""",
hand=r"""
Decode this word on paper before you write code:
```
0x00A28293
```
Write opcode, rd, funct3, rs1 and the immediate. What does it do?""",
steps="""
1. Decode the word by hand.
2. Read the starter: it takes the fields out and runs only `addi`.
3. Add the other instructions of opcode 0x13, then 0x33. Run the tests after each group.
4. Add `lui`, then `lw` and `sw`. The immediate of `sw` is in two parts.
5. Add the branches. Build the immediate bit by bit, with the sign. A taken branch sets `cpu.pc = pc + imm`.
6. Add `jal` and `jalr`. They write pc + 4 to rd.
7. Keep `x0` at 0: set `x[0] = 0` at the end of each step.
8. Extend it: count cycles for a five-stage pipeline (Lab 4), and print the CPI of the five programs.
9. Write two pages: a drawing of the datapath, a table of the instructions, the CPI, and one bug that you found.""",
code=dict(intro="`cpu.x` is a list of 32 signed numbers of 32 bits. `cpu.fetch(pc)`, `cpu.load(address)` and `cpu.store(address, value)` access the memory. In JavaScript, `>> 20` keeps the sign and `>>> 20` does not.", start="""
function step(cpu) {
  const x = cpu.x, pc = cpu.pc;
  const w = cpu.fetch(pc) | 0;          // signed 32 bits
  const op = w & 0x7F;
  const rd = (w >> 7) & 31, f3 = (w >> 12) & 7;
  const rs1 = (w >> 15) & 31, rs2 = (w >> 20) & 31;
  const f7 = w >>> 25;
  const immI = w >> 20;                 // with sign
  let next = pc + 4;

  if (op === 0x13) {
    if (f3 === 0) x[rd] = x[rs1] + immI;
    else throw new Error("not finished: opcode 0x13, funct3 " + f3);
  }
  // TODO: 0x33, 0x37, 0x03, 0x23, 0x63, 0x6F, 0x67
  else throw new Error("unknown opcode 0x" + op.toString(16));

  x[0] = 0;
  cpu.pc = next;
}
""", test=T9),
checks=r"""
mc :: What is `0x00A28293`? :: addi t0, t0, 10 :: addi t0, t0, 40 :: add t0, t0, a0 :: lw t0, 10(t0) :: opcode 0x13, rd = 5, rs1 = 5, immediate = 10.
num :: The immediate of `0xFE000EE3` (beq x0, x0) in bytes :: -4 :: 0 :: :: imm[12] = 1, imm[11] = 1, imm[10:5] = 111111, imm[4:1] = 1110. :: Put the bits together, then subtract 8192.
mc :: A program in the memory changes an instruction that is already in the pipeline. What does RISC-V need then? :: `fence.i` :: `sw` two times :: A new PC :: Nothing :: The instruction cache can hold the old one.
mc :: Your processor runs all five programs. What is still missing for an operating system? :: Privileged modes, interrupts and virtual memory :: More colors :: A faster `add` :: A larger PC only :: Modules 6 and 7.
""", fixes="""
Branches jump to a wrong place :: Bit 11 of the B immediate is bit 7 of the word. Bit 12 is bit 31.
`srl` gives a negative number :: Use `>>>` and then `| 0`.
The loop never ends :: The immediate has lost its sign. Begin with `(w >> 31) << 12`.
`call` program is wrong :: Read `x[rs1]` in jalr before you write `x[rd]`.
""", sol="""
function step(cpu) {
  const x = cpu.x, pc = cpu.pc;
  const w = cpu.fetch(pc) | 0;
  const op = w & 0x7F;
  const rd = (w >> 7) & 31, f3 = (w >> 12) & 7;
  const rs1 = (w >> 15) & 31, rs2 = (w >> 20) & 31;
  const f7 = w >>> 25;
  const immI = w >> 20;
  const immS = ((w >> 25) << 5) | rd;
  const immB = ((w >> 31) << 12) | (((w >> 7) & 1) << 11) | (((w >> 25) & 63) << 5) | (((w >> 8) & 15) << 1);
  const immJ = ((w >> 31) << 20) | (((w >> 12) & 255) << 12) | (((w >> 20) & 1) << 11) | (((w >> 21) & 1023) << 1);
  const a = x[rs1], b = x[rs2];
  let next = pc + 4;

  const alu = (f, p, q, alt) => {
    switch (f) {
      case 0: return alt ? p - q : p + q;
      case 1: return p << (q & 31);
      case 2: return p < q ? 1 : 0;
      case 4: return p ^ q;
      case 5: return alt ? p >> (q & 31) : (p >>> (q & 31)) | 0;
      case 6: return p | q;
      case 7: return p & q;
    }
    throw new Error("unknown funct3 " + f);
  };

  if (op === 0x13) x[rd] = alu(f3, a, immI, f3 === 5 && f7 === 32);
  else if (op === 0x33) x[rd] = alu(f3, a, b, f7 === 32);
  else if (op === 0x37) x[rd] = w & 0xFFFFF000;
  else if (op === 0x03 && f3 === 2) x[rd] = cpu.load(a + immI);
  else if (op === 0x23 && f3 === 2) cpu.store(a + immS, b);
  else if (op === 0x63) {
    const take = f3 === 0 ? a === b : f3 === 1 ? a !== b : f3 === 4 ? a < b : a >= b;
    if (take) next = pc + immB;
  } else if (op === 0x6F) { x[rd] = pc + 4; next = pc + immJ; }
  else if (op === 0x67) { next = (a + immI) & ~1; x[rd] = pc + 4; }
  else throw new Error("unknown opcode 0x" + op.toString(16));

  x[0] = 0;
  cpu.pc = next;
}
""", more="Write the same processor in Verilog. The ALU and the state machine of the Digital IC course are a good start.")
if __name__ == "__main__": write("arch", SETUP)
