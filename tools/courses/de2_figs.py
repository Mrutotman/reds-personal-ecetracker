"""Lesson figures for ECEN 309. Run: python3 tools/courses/de2_figs.py → content/de2/fig/*.svg"""
import sys
from ckt import *
S = "de2"; FIG = {}
F = {0: (LBLUE, BLUE), 1: (LRED, RED), 2: (LYEL, ORANGE), 3: ("#dff0e0", GREEN), 4: (LGREY, GREY), 5: ("white", INK)}
def fig(f): FIG[f.__name__] = f; return f
def bx(c, x, y, w, h, t, k=0, fs=11, r=.1): c.box(x - w / 2, y - h / 2, w, h, t, fc=F[k][0], ec=F[k][1], fs=fs, r=r)
def ar(c, a, b, col=INK, lw=1.5, both=False): c.arrow(a, b, c=col, lw=lw, both=both)
def dig(c, y, P, w=1, h=.8, col=BLUE, x0=0, n=None):
    """Digital waveform: P = list of (value, length)."""
    x, L = x0, []
    for v, l in P: L += [(x, y + v * h), (x + l * w, y + v * h)]; x += l * w
    c.line(L, c=col, lw=2.1)
def busw(c, y, P, h=.8, x0=0):
    """Bus waveform: P = (label or None, length, colour)."""
    x = x0
    for t, l, k in P:
        if t is None: c.line([(x, y + h / 2), (x + l, y + h / 2)], c=GREY, lw=1.6)
        else: c.poly([(x, y + h / 2), (x + .15, y + h), (x + l - .15, y + h), (x + l, y + h / 2), (x + l - .15, y), (x + .15, y)], fc=F[k][0], ec=F[k][1], lw=1.4); c.txt((x + l / 2, y + h / 2), t, fs=10.5)
        x += l
@fig
def decode():
    c = Ckt(U=.4); bx(c, 0, 0, 2.2, 5, "CPU"); bx(c, 5.4, 1.2, 2.6, 2.7, "74LS138\ndecoder", 2)
    for i, t in enumerate(("A15", "A14", "A13")): y = 2 - .8 * i; c.line([(1.1, y), (4.1, y)], c=RED); c.txt((2.6, y + .22), t, fs=10, c=RED)
    for i, (t, a) in enumerate((("8 KB ROM", "0000H to 1FFFH"), ("8 KB RAM", "2000H to 3FFFH"), ("8 KB RAM", "4000H to 5FFFH"))):
        y = 2.3 - 2 * i; bx(c, 11.4, y, 2.6, 1.3, t, 0, 10.5); c.txt((12.95, y), a, ha="left", fs=10.5); x = 7.5 + .5 * i; yy = 2.1 - .9 * i; c.line([(6.7, yy), (x, yy), (x, y + .3), (10.1, y + .3)], c=ORANGE, lw=1.5); c.txt((7.05, yy + .2), f"Y{i}", fs=9.5)
        c.line([(9.5, -2.4), (9.5, y - .35), (10.1, y - .35)], c=BLUE, lw=2.2)
    c.line([(1.1, -2.1), (1.5, -2.1), (1.5, -2.4), (9.5, -2.4)], c=BLUE, lw=2.2); c.txt((5, -2.1), "A12 to A0, to every chip", c=BLUE, fs=10.5); c.txt((8.3, 3.1), "chip select", c=ORANGE, fs=10); c.save(S, "decode")
@fig
def uart():
    c = Ckt(U=.42); b = [1, 0, 1, 0, 0, 1, 0, 1]; L = [("idle", 1)] + [("start", 0)] + [(f"D{i}", v) for i, v in enumerate(b)] + [("stop", 1), ("idle", 1)]; w = 1.25; dig(c, 0, [(v, 1) for _, v in L], w=w, h=1.1)
    for i, (t, v) in enumerate(L): c.line([(i * w, -.1), (i * w, 1.3)], c=GREY, lw=.7, ls=":"); c.txt((i * w + w / 2, -.4), t, fs=10.5, c=RED if t in ("start", "stop") else INK); 1 <= i <= 10 and c.txt((i * w + w / 2, 1.55), str(v), fs=10.5, c="#555")
    ar(c, (w, -1), (11 * w, -1), "#555", 1.1, True); c.txt((6 * w, -1.35), "10 bits: the byte 1010 0101 = A5H, lowest bit first", fs=10.5); c.save(S, "uart")
@fig
def i8085():
    c = Ckt(U=.42); c.box(-6.6, -4.3, 13.2, 8, None, fc="#fbfcfe", ec=INK); bx(c, -4.6, 2.6, 3, 1, "Accumulator A", 0, 10.5); bx(c, -1.2, 2.6, 2.6, 1, "Temporary", 4, 10.5); bx(c, 4.2, 2.6, 3.6, 1, "Instruction register", 2, 10.5); c.poly([(-5.6, .9), (-.4, .9), (-1.2, -.5), (-4.8, -.5)], fc=LRED, ec=RED); c.txt((-3, .2), "ALU", bold=True); bx(c, -3, -1.6, 3.4, .9, "Flags S Z AC P CY", 5, 10.5); bx(c, 4.2, .85, 3.6, 1.2, "Decoder, timing\nand control", 2, 10.5)
    for i, t in enumerate(("B  C", "D  E", "H  L", "SP", "PC")): c.box(2.6, -.75 - .68 * (i + 1) + .25, 3.2, .62, t, fc="white", ec=BLUE, fs=10.5, r=0)
    ar(c, (-4.6, 2.1), (-4.2, .95)); ar(c, (-1.2, 2.1), (-1.7, .95)); ar(c, (-3, -.5), (-3, -1.12)); ar(c, (4.2, 2.1), (4.2, 1.48)); c.line([(-6.1, 1.5), (-6.1, -3.1), (-3, -3.1), (-3, -2.05)], c=GREY, lw=1.3); c.line([(-5.9, 3.45), (6, 3.45)], c=RED, lw=3, z=6); c.txt((.6, 3.2), "8-bit data bus inside", c=RED, fs=9.5) if 0 else None
    [c.line([(x, 3.45), (x, 3.1)], c=RED, lw=2, z=6) for x in (-4.6, -1.2, 4.2)]
    ar(c, (6.6, .85), (8, .85)); c.txt((8.15, .85), "RD, WR, ALE,\nIO/M, …", ha="left", fs=10.5); ar(c, (5.8, -3.1), (8, -3.1)); c.txt((8.15, -3.1), "address\nA15–A0", ha="left", fs=10.5); ar(c, (6.6, 3.45), (8, 3.45), RED, both=True); c.txt((8.15, 3.45), "data D7–D0", ha="left", fs=10.5, c=RED); ar(c, (-8, .2), (-6.6, .2)); c.txt((-8.15, .2), "interrupts,\nclock, reset", ha="right", fs=10.5); c.save(S, "i8085")
@fig
def demux():
    c = Ckt(U=.42); bx(c, 0, 0, 2.6, 5, "8085", 0, 13); bx(c, 6.5, -.2, 2.4, 1.8, "74LS373\nlatch", 2)
    c.line([(1.3, 1.9), (11, 1.9)], c=BLUE, lw=3); c.txt((11.2, 1.9), "A15 to A8", ha="left", c=BLUE); c.line([(1.3, -.2), (5.3, -.2)], c="#7b3fa0", lw=3); c.txt((3.2, .2), "AD7 to AD0", c="#7b3fa0"); c.line([(7.7, -.2), (11, -.2)], c=BLUE, lw=3); c.txt((11.2, -.2), "A7 to A0", ha="left", c=BLUE); c.line([(4.3, -.2), (4.3, -2), (11, -2)], c=RED, lw=3); c.dot((4.3, -.2)); c.txt((11.2, -2), "D7 to D0", ha="left", c=RED); ar(c, (1.3, 1), (6.5, .72), GREEN, 1.6) if 0 else (c.line([(1.3, 1.05), (6.5, 1.05)], c=GREEN, lw=1.6), ar(c, (6.5, 1.05), (6.5, .7), GREEN, 1.6)); c.txt((3.2, 1.35), "ALE", c=GREEN); c.save(S, "demux")
@fig
def cycle85():
    c = Ckt(U=.42); W = 2.2
    for i in range(5): c.line([(i * W, -6.7), (i * W, 1.3)], c=GREY, lw=.8, ls=":"); i < 4 and c.txt((i * W + W / 2, 1.6), f"T{i + 1}", bold=True)
    dig(c, 0, [(0, 1.1), (1, 1.1)] * 4); c.txt((-.3, .4), "CLK", ha="right"); dig(c, -1.4, [(1, 1.1), (0, 7.7)]); c.txt((-.3, -1), "ALE", ha="right"); busw(c, -2.8, [("high address A15–A8", 7, 0), (None, 1.8, 0)]); c.txt((-.3, -2.4), "A15–A8", ha="right"); busw(c, -4.2, [("low addr.", 2.1, 0), (None, 1.5, 0), ("opcode in", 2.6, 2), (None, 2.6, 0)]); c.txt((-.3, -3.8), "AD7–AD0", ha="right"); dig(c, -5.4, [(1, 2.5), (0, 3.6), (1, 2.7)]); c.txt((-.3, -5), "RD (low = active)", ha="right"); dig(c, -6.6, [(0, 8.8)], col=GREEN); c.txt((-.3, -6.4), "IO/M = 0", ha="right"); c.txt((3.5 * W, -5.9), "decode", fs=10, c="#555"); c.save(S, "cycle85")
@fig
def stm32():
    c = Ckt(U=.42); bx(c, 0, 2.6, 4.4, 1.3, "Cortex-M4F\n168 MHz, FPU, NVIC", 1, 11); bx(c, -5.6, 2.6, 2.8, 1.3, "Flash\n1 MB", 2); bx(c, 5.6, 2.6, 2.8, 1.3, "SRAM\n192 KB", 2); bx(c, 9.4, 2.6, 2.6, 1.3, "DMA 1, 2", 4); c.box(-7.2, .55, 18, .8, "bus matrix (AHB)", fc="#eef2f8", ec=BLUE, fs=10.5); [ar(c, (x, 1.95), (x, 1.37), both=True) for x in (-5.6, 0, 5.6, 9.4)]
    for x, t, L, k in ((-4.9, "AHB1, 168 MHz", "GPIO A to I\nclock control RCC", 3), (1.8, "APB2, 84 MHz", "TIM1, TIM8, USART1\nADC, SPI1, EXTI", 0), (8.5, "APB1, 42 MHz", "TIM2 to 7, USART2\nI²C, CAN, DAC, SPI2", 0)): c.box(x - 2.3, -1.15, 4.6, .8, t, fc=F[k][0], ec=F[k][1], fs=10.5, bold=True); c.box(x - 2.3, -2.7, 4.6, 1.5, L, fc="white", ec=F[k][1], fs=10.5); ar(c, (x, .55), (x, -.32), both=True)
    c.save(S, "stm32")
def flowrow(c, L, w=3, g=.9, h=1.2, y=0, fs=10.5):
    for i, (t, k, n) in enumerate(L): x = i * (w + g); bx(c, x, y, w, h, t, k, fs); n and c.txt((x, y - h / 2 - .4), n, fs=10, c="#555"); i < len(L) - 1 and ar(c, (x + w / 2, y), (x + w / 2 + g, y))
@fig
def tools():
    c = Ckt(U=.42); flowrow(c, [("Compiler", 0, ""), ("Assembler", 0, ""), ("Linker", 0, "linker script"), ("Flash of the\nSTM32", 2, "through ST-LINK")], g=1.5); [c.txt((x, .4), t, fs=10) for x, t in ((2.25, ".s"), (6.75, ".o"), (11.25, ".elf"))]; ar(c, (-2.9, 0), (-1.5, 0)); c.txt((-3.05, 0), "main.c", ha="right", bold=True)
    bx(c, 6.75, -3, 5.4, 1.2, "MicroPython interpreter\n(already in the flash)", 3); ar(c, (-2.9, -3), (4.05, -3)); c.txt((-3.05, -3), "main.py", ha="right", bold=True); ar(c, (9.45, -3), (12, -3)); c.txt((12.15, -3), "runs line\nby line", ha="left", fs=10.5); c.save(S, "tools")
@fig
def nvic(): c = Ckt(U=.42); flowrow(c, [("Key on PC13", 4, "falling edge"), ("EXTI line 13", 2, "pending flag"), ("NVIC", 1, "priority"), ("Cortex-M4", 0, "saves 8 registers"), ("Handler", 3, "clears the flag")], w=2.7, g=.7); c.save(S, "nvic")
@fig
def timer():
    c = Ckt(U=.42); flowrow(c, [("Prescaler\nPSC", 2, ""), ("Counter\nCNT", 0, ""), ("Auto-reload\nARR", 4, "")], g=1.6); ar(c, (-3, 0), (-1.5, 0)); c.txt((-3.1, 0), "f_TIM", ha="right"); c.txt((2.3, .4), "f_CNT", fs=10); ar(c, (10.7, 0), (12.2, 0)); c.txt((12.35, 0), "update:\ninterrupt, DMA", ha="left", fs=10.5); c.txt((6.9, .4), "equal?", fs=10); bx(c, 4.6, -2.6, 3, 1.2, "Compare\nCCR1 to 4", 1); ar(c, (4.6, -.6), (4.6, -2), both=True); ar(c, (6.1, -2.4), (8.2, -2.4)); c.txt((8.35, -2.4), "PWM output", ha="left", fs=10.5); ar(c, (1, -2.6), (3.1, -2.6)); c.txt((.85, -2.6), "input\ncapture", ha="right", fs=10.5); c.save(S, "timer")
@fig
def pwm32():
    c = Ckt(U=.42); T = 3.4
    for i in range(3): D = .4; c.line([(i * T, 0), ((i + 1) * T, 2.4), ((i + 1) * T, 0)], c=BLUE, lw=1.8); c.line([(i * T, -2.2), (i * T, -1), (i * T + D * T, -1), (i * T + D * T, -2.2), ((i + 1) * T, -2.2)], c=RED, lw=2.2); c.line([(i * T + D * T, .96), (i * T + D * T, -1)], c=GREY, lw=.9, ls=":")
    c.line([(0, .96), (3 * T, .96)], c=ORANGE, lw=1.5, ls="--"); c.txt((3 * T + .2, .96), "CCR", ha="left", c=ORANGE); c.txt((3 * T + .2, 2.35), "ARR", ha="left", fs=10.5); c.txt((-.3, 1.2), "CNT", ha="right", c=BLUE); c.txt((-.3, -1.6), "output", ha="right", c=RED); ar(c, (T, -2.6), (2 * T, -2.6), "#555", 1.1, True); c.txt((1.5 * T, -2.95), "ARR + 1 counts", fs=10.5); c.save(S, "pwm32")
@fig
def adcchain():
    c = Ckt(U=.42); flowrow(c, [("Sensor", 4, ""), ("Amplifier", 0, ""), ("Low-pass\nfilter", 2, "no aliases"), ("Sample\nand hold", 0, ""), ("ADC", 1, "")], w=2.4, g=.7); y = -3.4; [bx(c, 12.4 - 4.1 * i, y, 2.9, 1.2, t, k) for i, (t, k) in enumerate((("Processor", 0), ("DAC or PWM", 1), ("Low-pass\nfilter", 2), ("Speaker,\nmotor", 4)))]; ar(c, (12.4, -.6), (12.4, -2.8)); [ar(c, (12.4 - 4.1 * i - 1.45, y), (12.4 - 4.1 * i - 2.65, y)) for i in range(3)]; c.txt((12.6, -1.6), "numbers", ha="left", fs=10); c.save(S, "adcchain")
@fig
def spi():
    c = Ckt(U=.42); w = 1.2; b, m = [1, 0, 1, 1, 0, 0, 1, 0], [0, 1, 1, 0, 1, 0, 0, 1]; dig(c, 1.6, [(1, .6), (0, 8 * w + .9), (1, .9)]); c.txt((-.3, 2), "CS", ha="right"); dig(c, 0, [(0, 1.2)] + [(1, w / 2), (0, w / 2)] * 8 + [(0, 1.2)]); c.txt((-.3, .4), "SCK", ha="right")
    for y, t, B, col in ((-1.6, "MOSI", b, RED), (-3.2, "MISO", m, GREEN)): dig(c, y, [(0, .6)] + [(v, w) for v in B] + [(0, 1.8)], col=col); c.txt((-.3, y + .4), t, ha="right"); [c.txt((1.2 + w * i, y - .35), str(v), fs=10, c="#555") for i, v in enumerate(B)]
    [c.line([(1.2 + w * i, .8), (1.2 + w * i, -3.2)], c=GREY, lw=.8, ls=":") for i in range(8)]; c.txt((5.4, -4.05), "each bit is read at the rising edge of SCK", fs=10.5, c="#555"); c.save(S, "spi")
@fig
def i2c():
    c = Ckt(U=.42); X = 0
    for t, w, k in (("S", .7, 3), ("7-bit address", 3.4, 2), ("W", .7, 1), ("ACK", 1.1, 4), ("data, 8 bits", 3.2, 0), ("ACK", 1.1, 4), ("data, 8 bits", 3.2, 0), ("ACK", 1.1, 4), ("P", .7, 3)): c.box(X, 0, w, 1.1, t, fc=F[k][0], ec=F[k][1], fs=10.5, r=0); X += w
    c.txt((.35, 1.45), "START", fs=10); c.txt((X - .35, 1.45), "STOP", fs=10); c.txt((X / 2, -.5), "grey: sent by the slave; all others: by the master", fs=10.5, c="#555"); c.save(S, "i2c")
@fig
def can():
    c = Ckt(U=.42); X = 0
    for t, w, k, n in (("SOF", .9, 3, "1"), ("Identifier", 2.7, 1, "11"), ("RTR IDE r0", 2.3, 4, "3"), ("DLC", 1.1, 2, "4"), ("Data", 3.2, 0, "0 to 64"), ("CRC", 1.6, 2, "16"), ("ACK", 1.1, 4, "2"), ("EOF", 1.2, 3, "7"), ("pause", 1.3, 5, "3")): c.box(X, 0, w, 1.1, t, fc=F[k][0], ec=F[k][1], fs=10, r=0); c.txt((X + w / 2, -.35), n, fs=10); X += w
    c.txt((X / 2, -.95), "number of bits", fs=10.5, c="#555"); c.save(S, "can")
@fig
def states():
    c = Ckt(U=.42); P = dict(Ready=(0, 0, 3), Running=(7, 0, 1), Blocked=(7, -3.6, 2), Suspended=(0, -3.6, 4)); [bx(c, x, y, 2.9, 1.2, t, k, 11.5, .4) for t, (x, y, k) in P.items()]
    ar(c, (1.45, .25), (5.55, .25)); c.txt((3.5, .6), "chosen by the scheduler", fs=10); ar(c, (5.55, -.25), (1.45, -.25)); c.txt((3.5, -.6), "preempted", fs=10); ar(c, (7, -.6), (7, -3)); c.txt((7.2, -1.8), "waits for time\nor an event", ha="left", fs=10); ar(c, (5.55, -3.2), (1.0, -.6)); c.txt((4.3, -1.75), "event or time out", fs=10, bg="white"); ar(c, (-.4, -.6), (-.4, -3), both=True); c.txt((-.6, -1.8), "suspend,\nresume", ha="right", fs=10); c.save(S, "states")
if __name__ == "__main__":
    for n in sys.argv[1:] or FIG: FIG[n]()
    print(len(sys.argv[1:] or FIG), "figures")
