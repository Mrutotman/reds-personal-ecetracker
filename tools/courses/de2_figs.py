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
def computer():
    c = Ckt(U=.42); bx(c, 0, 0, 3, 3.4, None); c.txt((0, 1.35), "CPU", bold=True); [bx(c, 0, y, 2.4, .7, t, 5, 10.5) for y, t in ((.55, "control unit"), (-.3, "ALU"), (-1.15, "registers"))]; bx(c, 6, 1, 2.6, 1.2, "Memory", 2); bx(c, 10, 1, 2.6, 1.2, "Input,\noutput", 3)
    for y, t, col in ((-.9, "address bus", BLUE), (-1.6, "data bus", RED), (-2.3, "control bus", GREEN)):
        c.line([(2.3, y), (12, y)], c=col, lw=3); c.txt((12.2, y), t, ha="left", c=col, fs=10.5)
    c.line([(1.5, -.9), (2.3, -.9)], c=BLUE, lw=3); c.line([(1.5, -1.6), (2.3, -1.6)], c=RED, lw=3); c.line([(1.2, -1.7), (1.2, -2.3), (2.3, -2.3)], c=GREEN, lw=3)
    for x in (6, 10): [c.line([(x + d, .4), (x + d, y)], c=col, lw=2) or c.dot((x + d, y)) for d, y, col in ((-.6, -.9, BLUE), (0, -1.6, RED), (.6, -2.3, GREEN))]
    c.save(S, "computer")
@fig
def bius():
    c = Ckt(U=.42); c.box(-3, -3.1, 6, 6, None, fc="#f7f9fc", ec=BLUE); c.txt((0, 2.5), "Execution unit (EU)", bold=True, c=BLUE); bx(c, -1.45, 1.1, 2.4, 1.5, "AX BX\nCX DX", 5); bx(c, 1.45, 1.1, 2.4, 1.5, "SP BP\nSI DI", 5); bx(c, 0, -.7, 3, .9, "ALU", 0); bx(c, 0, -2.1, 3, .8, "FLAGS", 5)
    c.box(5, -3.1, 6, 6, None, fc="#fffaf0", ec=ORANGE); c.txt((8, 2.5), "Bus interface unit (BIU)", bold=True, c=ORANGE); bx(c, 8, 1.1, 4.6, 1.2, "CS DS SS ES IP", 5); bx(c, 8, -.5, 3.4, .9, "address adder Σ", 2)
    for i in range(6): c.box(6.2 + .6 * i, -2.5, .6, .7, None, fc="white", ec=INK, r=0)
    c.txt((8, -2.85), "6-byte queue", fs=10); ar(c, (6.1, -2.15), (3.1, -2.15)); c.txt((4.05, -1.75), "code", fs=10); ar(c, (9.8, -.5), (12.2, -.5)); c.txt((12.35, -.5), "20-bit\naddress", ha="left", fs=10.5); ar(c, (12.2, -2.15), (9.9, -2.15)); c.txt((12.35, -2.15), "from\nmemory", ha="left", fs=10.5); ar(c, (8, .5), (8, 0)); c.save(S, "bius")
@fig
def cycle():
    c = Ckt(U=.42); W = 2.2
    for i in range(5): c.line([(i * W, -5.3), (i * W, 1.3)], c=GREY, lw=.8, ls=":"); i < 4 and c.txt((i * W + W / 2, 1.6), f"T{i + 1}", bold=True)
    dig(c, 0, [(0, 1.46), (1, .74)] * 4); c.txt((-.3, .4), "CLK", ha="right"); dig(c, -1.4, [(0, .3), (1, 1.3), (0, 7.2)]); c.txt((-.3, -1), "ALE", ha="right"); busw(c, -2.8, [(None, .4, 0), ("address", 2, 0), (None, 2, 0), ("data in", 2.8, 2), (None, 1.6, 0)]); c.txt((-.3, -2.4), "AD15–AD0", ha="right"); dig(c, -4.2, [(1, 2.8), (0, 4.1), (1, 1.9)]); c.txt((-.3, -3.8), "RD (low = active)", ha="right"); dig(c, -5.3, [(1, 8.8)], h=.6, col=GREEN); c.txt((-.3, -4.95), "M/IO = 1", ha="right"); c.save(S, "cycle")
@fig
def decode():
    c = Ckt(U=.4); bx(c, 0, 0, 2.2, 5, "CPU"); bx(c, 5.4, 1.2, 2.6, 2.7, "74LS138\ndecoder", 2)
    for i, t in enumerate(("A15", "A14", "A13")): y = 2 - .8 * i; c.line([(1.1, y), (4.1, y)], c=RED); c.txt((2.6, y + .22), t, fs=10, c=RED)
    for i, (t, a) in enumerate((("8 KB ROM", "0000H to 1FFFH"), ("8 KB RAM", "2000H to 3FFFH"), ("8 KB RAM", "4000H to 5FFFH"))):
        y = 2.3 - 2 * i; bx(c, 11.4, y, 2.6, 1.3, t, 0, 10.5); c.txt((12.95, y), a, ha="left", fs=10.5); x = 7.5 + .5 * i; yy = 2.1 - .9 * i; c.line([(6.7, yy), (x, yy), (x, y + .3), (10.1, y + .3)], c=ORANGE, lw=1.5); c.txt((7.05, yy + .2), f"Y{i}", fs=9.5)
        c.line([(9.5, -2.4), (9.5, y - .35), (10.1, y - .35)], c=BLUE, lw=2.2)
    c.line([(1.1, -2.1), (1.5, -2.1), (1.5, -2.4), (9.5, -2.4)], c=BLUE, lw=2.2); c.txt((5, -2.1), "A12 to A0, to every chip", c=BLUE, fs=10.5); c.txt((8.3, 3.1), "chip select", c=ORANGE, fs=10); c.save(S, "decode")
@fig
def interrupt():
    c = Ckt(U=.42); [bx(c, 0, -1.1 * i, 3.4, .8, t, 4 if i != 2 else 1, 10.5) for i, t in enumerate(("instruction 1", "instruction 2", "interrupt here", "instruction 3", "instruction 4"))]; c.txt((0, .9), "Main program", bold=True); c.txt((9, .9), "ISR", bold=True); [bx(c, 9, -1.1 * i, 3.6, .8, t, 0, 10.5) for i, t in enumerate(("save registers", "serve the device", "restore registers", "IRET"))]
    ar(c, (1.75, -2.0), (7.15, -.05), RED, 1.8); c.txt((4.0, .1), "push FLAGS, CS, IP\nget the vector", fs=10, c=RED); ar(c, (7.15, -3.3), (1.75, -3.3), GREEN, 1.8); c.txt((4.4, -3.75), "pop IP, CS, FLAGS", fs=10, c=GREEN); c.save(S, "interrupt")
@fig
def flow():
    c = Ckt(U=.42); bx(c, 0, 0, 2.2, .8, "Start", 3, r=.38); bx(c, 0, -1.7, 3.8, .95, "CX = 10, sum = 0", 0); bx(c, 0, -3.5, 3.8, .95, "add one byte, next", 0); bx(c, 0, -5.2, 3.8, .95, "CX = CX − 1", 0); c.poly([(0, -6.4), (2, -7.4), (0, -8.4), (-2, -7.4)], fc=LYEL, ec=ORANGE); c.txt((0, -7.4), "CX = 0?"); bx(c, 0, -9.6, 2.2, .8, "Stop", 3, r=.38)
    for a, b in ((-.4, -1.22), (-2.18, -3.02), (-3.98, -4.72), (-5.68, -6.4), (-8.4, -9.2)): ar(c, (0, a), (0, b))
    c.line([(2, -7.4), (3.2, -7.4), (3.2, -2.6), (.05, -2.6)], lw=1.5); c.txt((2.5, -7.1), "no", fs=10.5); c.txt((.4, -8.75), "yes", fs=10.5); c.save(S, "flow")
@fig
def mcu():
    c = Ckt(U=.42); c.box(-6.2, -3.6, 12.4, 6.6, None, fc="#fbfcfe", ec=INK); bx(c, 0, 1.7, 3.2, 1.4, "AVR CPU\n32 registers", 0); bx(c, -4, 1.7, 3, 1.4, "Flash\n32 KB", 2); bx(c, 4, 2.15, 3, .75, "SRAM 2 KB", 2, 10.5); bx(c, 4, 1.25, 3, .75, "EEPROM 1 KB", 2, 10.5); c.line([(-5.6, 0), (5.6, 0)], c=RED, lw=3.5, z=6); c.txt((4.9, .3), "data bus", c=RED, fs=10); c.line([(0, 1), (0, 0)], c=RED, lw=2, z=6); [c.line([(x, y), (x, 0)], c=RED, lw=2, z=6) for x, y in ((4, .87),)]; ar(c, (-2.5, 1.7), (-1.6, 1.7))
    for i, (t, p) in enumerate((("Ports\nB, C, D", "23 pins"), ("Timers\n0, 1, 2", "PWM"), ("10-bit\nADC", "6 to 8 inputs"), ("USART,\nSPI, I²C", "serial"))): x = -4.5 + 3 * i; bx(c, x, -1.6, 2.4, 1.3, t, 3, 10.5); c.line([(x, 0), (x, -.95)], c=RED, lw=2, z=6); ar(c, (x, -2.25), (x, -4.2), both=True); c.txt((x, -4.55), p, fs=10)
    c.txt((0, -3.05), "clock, reset, watchdog, brown-out detector", fs=10, c="#555", bg="#fbfcfe"); c.save(S, "mcu")
@fig
def pwm():
    c = Ckt(U=.42); T = 3.4
    for i in range(3): c.line([(i * T, 0), ((i + 1) * T, 2.4), ((i + 1) * T, 0)], c=BLUE, lw=1.8); D = .4; c.line([(i * T, -2.2), (i * T, -1), (i * T + D * T, -1), (i * T + D * T, -2.2), ((i + 1) * T, -2.2)], c=RED, lw=2.2); c.line([(i * T + D * T, .96), (i * T + D * T, -1)], c=GREY, lw=.9, ls=":")
    c.line([(0, .96), (3 * T, .96)], c=ORANGE, lw=1.5, ls="--"); c.txt((3 * T + .2, .96), "OCR", ha="left", c=ORANGE); c.txt((3 * T + .2, 2.35), "255", ha="left", fs=10.5); c.txt((-.3, 1.2), "counter", ha="right", c=BLUE); c.txt((-.3, -1.6), "output", ha="right", c=RED); ar(c, (T, -2.6), (2 * T, -2.6), "#555", 1.1, True); c.txt((1.5 * T, -2.95), "one period", fs=10.5); c.save(S, "pwm")
@fig
def uart():
    c = Ckt(U=.42); b = [1, 0, 1, 0, 0, 1, 0, 1]; L = [("idle", 1)] + [("start", 0)] + [(f"D{i}", v) for i, v in enumerate(b)] + [("stop", 1), ("idle", 1)]; w = 1.25; dig(c, 0, [(v, 1) for _, v in L], w=w, h=1.1)
    for i, (t, v) in enumerate(L): c.line([(i * w, -.1), (i * w, 1.3)], c=GREY, lw=.7, ls=":"); c.txt((i * w + w / 2, -.4), t, fs=10.5, c=RED if t in ("start", "stop") else INK); 1 <= i <= 10 and c.txt((i * w + w / 2, 1.55), str(v), fs=10.5, c="#555")
    ar(c, (w, -1), (11 * w, -1), "#555", 1.1, True); c.txt((6 * w, -1.35), "10 bits: the byte 1010 0101 = A5H, lowest bit first", fs=10.5); c.save(S, "uart")
@fig
def vmodel():
    c = Ckt(U=.42); L = (("Requirements", "Acceptance test"), ("Architecture", "System test"), ("Module design", "Integration test"), ("Coding details", "Unit test"))
    for i, (a, b) in enumerate(L):
        x, y = -6 + 1.35 * i, -1.35 * i; bx(c, x, y, 3.2, .9, a, 0, 10.5); bx(c, -x, y, 3.4, .9, b, 3, 10.5); i < 3 and (ar(c, (x + .4, y - .45), (x + 1.1, y - .9)), ar(c, (-x - 1.1, y - .9), (-x - .4, y - .45))); c.line([(x + 1.7, y), (-x - 1.8, y)], c=GREY, lw=1, ls="--")
    bx(c, 0, -5.6, 2.8, .9, "Code", 2, 11); ar(c, (-1.6, -4.5), (-.7, -5.15)); ar(c, (.7, -5.15), (1.6, -4.5)); c.txt((0, .25), "checked against", fs=10, c="#555"); c.save(S, "vmodel")
if __name__ == "__main__":
    for n in sys.argv[1:] or FIG: FIG[n]()
    print(len(sys.argv[1:] or FIG), "figures")
