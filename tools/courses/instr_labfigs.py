"""Figures of the instrumentation labs."""
from labfig import *
S = "instr"
@lab(1, "The calibration: a known pressure goes in, and a precise meter reads the current. First up, then down.")
def f(k):
    c = Ckt(U=.42); flowrow(c, [("pressure\nstandard", 0, "0 to 10 bar"), ("transmitter", 2, "under test"), ("mA meter", 3, "4 to 20 mA")], w=3, g=1.4, h=1.3); c.save(S, k)
@lab(1, "Three kinds of error. Dashed: the ideal line.", "b")
def f(k):
    fig, A = plot(6, 2.2, n=3); x = np.linspace(0, 1, 50)
    for a, y, t in zip(A, (x + .13, x * 1.2, x + .2 * np.sin(pi * x)), ("zero error", "span error", "curve")): a.plot(x, x, c=GREY, ls="--"); a.plot(x, y, c=RED, lw=2); a.set_title(t, fontsize=11); a.set_xlim(0, 1.05); a.set_ylim(0, 1.25); bare(a)
    fig.tight_layout(); figkit.save(fig, S, k)
@lab(2, "The bridge with the strain gauge, the instrumentation amplifier with its gain resistor RG, and the RC filter.")
def f(k):
    c = Ckt(U=.42); A, B, T, G = (0, 2.2), (3.4, 2.2), (1.7, 4.4), (1.7, 0); c.res(T, A); c.res(T, B); c.res(A, G); c.res(B, G); [c.txt(p, t, fs=10.5, ha=h) for p, t, h in (((.45, 3.75), "350", "right"), ((2.95, 3.75), "350", "left"), ((.45, .6), "350 + ΔR", "right"), ((2.95, .6), "350", "left"))]; L(c, T, (1.7, 4.8)); c.term((1.7, 4.8), "5 V", "t"); c.gnd(G); c.dot(A, B); L(c, A, (-1, 2.2), (-1, 6.1), (5.2, 6.1), (5.2, 3)); ar(c, (5.2, 3), (5.9, 3)); L(c, B, (5.9, 2.2)) if 0 else (L(c, B, (4.5, 2.2), (4.5, 1.8)), ar(c, (4.5, 1.8), (5.9, 1.8)))
    c.poly([(5.9, 3.7), (5.9, 1.1), (8.3, 2.4)], fc=F[0][0], ec=BLUE); c.txt((6.8, 2.4), "gain"); L(c, (6.6, 1.5), (6.6, .5)); c.txt((6.6, .2), "RG", c=RED); c.res((8.3, 2.4), (10.8, 2.4), "10 kΩ", "t"); L(c, (10.8, 2.4), (12.2, 2.4)); c.cap((10.8, 0), (10.8, 2.4), "Cf", "r"); c.gnd((10.8, 0)); c.dot((10.8, 2.4)); c.term((12.2, 2.4), "ADC", "r"); c.save(S, k)
@lab(3, "A 4 to 20 mA signal: the range of the measurement, and the fault zones below and above it.")
def f(k):
    c = Ckt(U=.42); X = lambda i: i * .5
    for a, b, t, m in ((0, 3.6, "wire\nbreak", 1), (3.6, 4, "", 4), (4, 20, "measurement: 0% to 100%", 3), (20, 21, "", 4), (21, 24, "short", 1)): c.box(X(a), 0, X(b - a), 1.2, t, fc=F[m][0], ec=F[m][1], fs=10.5, r=0)
    [c.txt((X(v) + d, -.4), s, fs=10.5) for v, s, d in ((0, "0", 0), (3.6, "3.6", -.2), (4, "4", .25), (20, "20", -.2), (21, "21", .25))]; c.txt((X(24), -.4), "mA", fs=10.5); c.save(S, k)
@lab(3, "The orifice: the narrow place makes a pressure difference. The flow follows the square root of it.", "b")
def f(k):
    c = Ckt(U=.42); [L(c, (0, y), (6.4, y), lw=2.4) for y in (0, 2)]; [c.poly([(3, a), (3.3, a), (3.3, b), (3, b)], fc="#555") for a, b in ((0, .6), (1.4, 2))]; [ar(c, (.4, y), (2.2, y), BLUE) for y in (.5, 1, 1.5)]; ar(c, (3.6, 1), (6, 1), BLUE); [L(c, (x, 2), (x, 2.8)) for x in (2.5, 3.8)]; bx(c, 3.15, 3.2, 2.2, .8, "Δp", 2)
    x = np.linspace(0, 1, 60); c.axes(8, 12.6, -.2, 3.4, 8.2, 0, "Δp", "flow"); c.plot(8.2 + 4 * x, 2.8 * np.sqrt(x), c=RED, lw=2.4); c.save(S, k)
@lab(4, "On-off control: heat until the upper point, then wait until the lower point. The temperature runs a little further each time.")
def f(k):
    dt = .5; T = 50.; q = 0; on = 1; R = []
    for n in range(3000): q += dt / 25 * (on - q); T += dt * (.06 * q - .0011 * (T - 28)); on = 0 if T > 61.5 else 1 if T < 58.5 else on; R.append((n * dt, T, on))
    R = np.array(R).T; fig, a = plot(5.2, 2.8, "time", "temperature"); a.plot(R[0], R[1], c=RED, lw=1.8); a.fill_between(R[0], 47.5, 47.5 + 2.4 * R[2], color=ORANGE, alpha=.6, lw=0, step="post"); [(a.axhline(v, c=GREY, ls="--", lw=1), a.text(1545, v, t, va="center", bbox=dict(fc="white", ec="none", pad=2), fontsize=10)) for v, t in ((61.5, "SP + HYS"), (58.5, "SP − HYS"))]; a.set_xlim(0, 2050); a.text(1530, 48.3, "heater", color=ORANGE, fontsize=10.5); bare(a); a.set_ylim(47.5, 65); fig.tight_layout(); figkit.save(fig, S, k)
@lab(5, "How to read a step test: dead time L, time constant T, and the size of the change.")
def f(k):
    fig, a = plot(5.2, 2.8, "time", "temperature"); t = np.linspace(-1, 6, 400); y = np.where(t > .7, 1 - np.exp(-(t - .7) / 1.3), 0); a.plot(t, y, c=RED, lw=2.2); a.plot([-1, 0, 0, 6], [-.35, -.35, -.2, -.2], c=BLUE, lw=1.8); a.text(3, -.16, "output of the controller", color=BLUE, fontsize=10)
    for f_, x, n in ((.283, .7 + 1.3 * .3327, "28.3%"), (.632, 2, "63.2%")): a.plot([-1, x, x], [f_, f_, 0], c=GREY, ls="--", lw=1); a.text(-.95, f_ + .03, n, fontsize=10); a.text(x, -.02, "t₂₈" if f_ < .5 else "t₆₃", ha="center", va="top", fontsize=10.5)
    a.annotate("", (0, .07), (.7, .07), arrowprops=dict(arrowstyle="<|-|>", color=GREEN)); a.text(.35, .11, "L", ha="center", color=GREEN, fontsize=11); bare(a); fig.tight_layout(); figkit.save(fig, S, k)
@lab(5, "The loop with your PI controller. The dead time comes from the way between heater and sensor.", "b")
def f(k):
    c = Ckt(U=.42); flowrow(c, [("setpoint", 4, None), ("PI", 2, None), ("heater", 1, None), ("pipe", 0, "dead time"), ("sensor", 3, None)], w=1.9, g=.75, h=1); L(c, (10.6, -.5), (10.6, -1.8), (2.65, -1.8)); ar(c, (2.65, -1.8), (2.65, -.5)); c.save(S, k)
@lab(6, "The conveyor and its signals.")
def f(k):
    c = Ckt(U=.42); [c.circ((x, 0), .5, fc=F[4][0]) for x in (0, 8)]; [L(c, (0, y), (8, y), lw=2.4) for y in (.5, -.5)]; [c.box(x, .55, 1, .8, None, fc=F[2][0], ec=ORANGE) for x in (1.4, 4, 6.6)]; ar(c, (2.7, 1.8), (5, 1.8), BLUE, 2); bx(c, 4.5, -1.6, 2.2, .8, "part sensor", 3, 10.5); ar(c, (4.5, -1.2), (4.5, -.55), GREEN); bx(c, 0, -1.7, 1.8, .9, "motor", 1); L(c, (0, -1.25), (0, -.5)); bx(c, 11.5, 1.6, 2.7, .75, "START", 3); bx(c, 11.5, .6, 2.7, .75, "STOP _OK", 1); bx(c, 11.5, -.4, 2.7, .75, "THERMAL _OK", 4, 10); bx(c, 11.5, -1.6, 2.7, .75, "horn", 2); c.save(S, k)
@lab(6, "The order of the start: button, horn, motor.", "b")
def f(k):
    c = Ckt(U=.42)
    for y, t, P_, m in ((2.4, "START", [(0, 1), (1, .7), (0, 10.3)], GREEN), (1.2, "horn", [(0, 1), (1, 4), (0, 7)], ORANGE), (0, "motor", [(0, 5), (1, 5.4), (0, 1.6)], RED), (-1.2, "STOP _OK", [(1, 10.4), (0, .8), (1, .8)], BLUE)): c.txt((-.3, y + .35), t, ha="right", fs=10.5); dig(c, y, P_, col=m)
    c.save(S, k)
@lab(7, "A noisy level near its limit. Without delay and dead band, each crossing makes a new alarm.")
def f(k):
    r = np.random.default_rng(8); t = np.linspace(0, 10, 500); n = np.convolve(r.normal(0, 1, 509), np.ones(10) / 10, "valid"); y = 78 + 12 / (1 + np.exp(-(t - 2.2) * 2)) - 13 / (1 + np.exp(-(t - 8) * 3)) + 3.2 * n[:500]; fig, a = plot(5.2, 2.8, "time", "level"); a.plot(t, y, c=BLUE, lw=1.3); a.axhline(90, c=RED, ls="--"); a.axhline(85, c=GREEN, ls="--"); a.text(-3.3, 90.5, "HI_SP", color=RED, fontsize=10.5); a.text(-3.3, 85.5, "HI_SP − BAND", color=GREEN, fontsize=10.5); s = np.where((y[1:] > 90) & (y[:-1] <= 90))[0]; a.plot(t[s], y[s] * 0 + 90, "v", c=RED, ms=6); a.set_xlim(-3.4, 10.2); bare(a); fig.tight_layout(); figkit.save(fig, S, k)
@lab(8, "The network of the plant. All three talk Modbus over the same switch.")
def f(k):
    c = Ckt(U=.42); bx(c, 5, 0, 2.4, .8, "switch", 4); [(bx(c, x, y, 3, 1, t, m, 10.5), L(c, (x, y + (-.5 if y > 0 else .5)), (5 + (x - 5) * .2, .4 if y > 0 else -.4))) for x, y, t, m in ((5, 2, "SCADA station", 0), (1.4, -2, "power meter", 3), (8.6, -2, "motor drive", 1))]; bx(c, 11, 0, 2.4, .9, "Wireshark", 2, 10.5); L(c, (6.2, 0), (9.8, 0), c=GREY, ls="--"); c.save(S, k)
lab(8, "The capture modbus.pcap in Wireshark.", "a2")(picture(S, "lab8a2", "wsm", (0, 0, 1100, 470)))
@lab(9, "The batch tank with its valves and sensors.")
def f(k):
    c = Ckt(U=.42); c.poly([(3, 0), (8, 0), (8, 5), (3, 5)], fc="white", lw=2.6); c.poly([(3.08, .08), (7.92, .08), (7.92, 3.3), (3.08, 3.3)], fc="#cfe2f7", ec="#cfe2f7"); L(c, (5.5, 6), (5.5, 1.2), lw=2.2, z=5); L(c, (4.6, 1.2), (6.4, 1.2), lw=4, z=5); bx(c, 5.5, 6.3, 1.9, .7, "mixer", 4, 10.5); L(c, (0, 4.4), (3, 4.4), lw=2.4); L(c, (8, .6), (11, .6), lw=2.4)
    for x, y, t in ((1.4, 4.4, "fill valve"), (9.6, .6, "drain valve")): c.poly([(x - .4, y + .3), (x + .4, y - .3), (x + .4, y + .3), (x - .4, y - .3)], fc="white", z=6); c.txt((x, y + .5), t, fs=10.5, va="bottom")
    c.w([(3.5 + i * .25, .5 + .25 * (i % 2)) for i in range(5)], lw=2.2, z=6) if 0 else L(c, *[(6.6 + i * .2, .45 + .3 * (i % 2)) for i in range(6)], c=RED, lw=2.2, z=6); c.txt((5.6, .55), "heater", c=RED, fs=10.5, ha="right"); [(c.circ((9.6, y), .45, fc=F[2][0], ec=ORANGE), c.txt((9.6, y), t, fs=10.5), L(c, (8, y), (9.15, y)), c.txt((10.2, y), n, ha="left", fs=10.5)) for y, t, n in ((4.2, "L", "level"), (2.6, "T", "temperature"))]; c.save(S, k)
lab(3, "The live plant of this lab. The orifice sits between two flanges, and the reference meter stands behind it. The start program already runs in the PLC, and its flow is wrong.", "b3")(picture(S, "lab3b3", "il3"))
lab(4, "The live hot water tank. The element glows, and it stays hot for a while after the contactor goes off.", "b3")(picture(S, "lab4b3", "il4"))
lab(5, "The live heat exchanger. The valve is at the left, the sensor far away at the right: this is the dead time.", "b3")(picture(S, "lab5b3", "il5"))
lab(6, "The live conveyor with a real light barrier, push buttons and motor protection. Click the buttons on the panel, or beside it.", "b3")(picture(S, "lab6b3", "il6"))
lab(7, "The live tank. The surface moves, and the start program makes an alarm for each wave.", "b3")(picture(S, "lab7b3", "il7"))
lab(9, "The live batch tank with pump, mixer, heater, two valves and the panel of the operator.", "b3")(picture(S, "lab9b3", "il9"))
if __name__ == "__main__": go(S)
