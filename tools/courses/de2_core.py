from authoring import *
import sys
c = Course("de2", "ECEN 309", "Digital Electronics 2: Microprocessor and Microcontroller Systems and Design",
           "PUP course syllabus, weeks 2 to 17; Intel 8085 data sheet; Technobyte 8085 course; syllabus reading: Brown, Discovering the STM32 Microcontroller; ST RM0090",
           "The 8085 and its assembly language, memory, I/O, interrupts and DMA; the ARM Cortex-M4 and STM32F4; tools, GPIO, timers, ADC and DAC, UART, SPI, I²C, CAN and RTOS.", 309, "MC")
def hx(x, d=4): return f"{int(x):0{d}X}H"
def bn(x, d=8): return f"{int(x):0{d}b}"
def _ch(fmt, v, wrongs, m):
    ch = [fmt(v)]
    for w in [*wrongs, v + 1, v ^ 0x10, v + 0x100, v ^ 1, v ^ 3, v + 7]:
        if 0 <= w < m and fmt(w) not in ch: ch.append(fmt(w))
    return ch[:4]
def H(q, v, wrongs, d, sol):
    """Computed item with a hexadecimal answer of d digits."""
    f = sys._getframe(1); loc = dict(f.f_locals); LAST["v"] = loc; ch = _ch(lambda x: hx(x, d), v, wrongs, 16 ** d); loc["ANS"] = f"<span class='ans'>{hx(v, d)}</span>"
    return ("mcq", fill(q, f.f_globals, loc), ch, usol(fill(sol, f.f_globals, loc)))
def B(q, v, wrongs, d, sol):
    f = sys._getframe(1); loc = dict(f.f_locals); LAST["v"] = loc; ch = _ch(lambda x: bn(x, d), v, wrongs, 2 ** d); loc["ANS"] = f"<span class='ans'>{bn(v, d)}</span>"
    return ("mcq", fill(q, f.f_globals, loc), ch, usol(fill(sol, f.f_globals, loc)))
def I(q, v, wrongs, unit, sol):
    """Computed item with a whole-number answer."""
    f = sys._getframe(1); loc = dict(f.f_locals); LAST["v"] = loc; u = lambda x: f"{int(x):,}" + (f" {unit}" if unit else ""); ch = [u(v)]
    for w in [*wrongs, v + 1, v * 2, v + 2, v + 8, v // 2]:
        if w >= 0 and w == int(w) and u(w) not in ch: ch.append(u(w))
    loc["ANS"] = f"<span class='ans'>{u(v)}</span>"; return ("mcq", fill(q, f.f_globals, loc), ch[:4], usol(fill(sol, f.f_globals, loc)))
def ks(x): return f"{x // 1048576} MB" if x >= 1048576 and x % 1048576 == 0 else f"{x // 1024} KB" if x >= 1024 else f"{x} bytes"
def flags(r, bits, cy=0, ov=0, ac=0): m = 1 << bits; r %= m; return dict(CF=int(cy), ZF=int(r == 0), SF=r >> bits - 1, OF=int(ov), PF=int(bin(r & 255).count("1") % 2 == 0), AF=int(ac))
def add8(a, b): return (a + b) & 255, flags(a + b, 8, a + b > 255, (~(a ^ b) & (a ^ (a + b))) & 128, (a & 15) + (b & 15) > 15)
def sub8(a, b): return (a - b) & 255, flags(a - b, 8, a < b, ((a ^ b) & (a ^ (a - b))) & 128, (a & 15) < (b & 15))
ENV.update(hx=hx, bn=bn, ks=ks)
