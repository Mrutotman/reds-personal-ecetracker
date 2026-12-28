"""Pictures inside the steps of the advanced communications labs."""
from stepfig import *
import ckt
S = "acom"; ED = "Text editor: "
def sh(n, k, cap, src, crop=None, rects=(), part=""): step(n, k, cap, part)(cover(S, "", src, list(rects), crop))
def co(n, k, cap, f, a, b, hl, notes={}, part="", com="%", **o): step(n, k, cap, part)(code(S, f"acom/{f}", a, b, hl=hl, notes=notes, com=com, title=ED + os.path.basename(f), **o))
def te(n, k, cap, cmds, part="", mask=(), hl=(), cols=76, **o): step(n, k, cap, part)(term(S, lambda: run(cmds, "acom", **o), mask=mask, hl=hl, cols=cols))
IQ = "python3 make_iq.py >/dev/null; "
def spl(cmds, pre="", **o): return lambda: run([(f"cd splat; python3 ../terra/terra.py map >/dev/null 2>&1; {pre}{a}", b) for a, b in cmds], "acom", **o)
def run(cmd, cwd, **o):   # terra.py lies beside acom in the ZIP file
    import stepfig as s; c = [(x, x) if isinstance(x, str) else x for x in ([cmd] if isinstance(cmd, str) else cmd)]; return s.run([(f"ln -sfn {LABS}/terra terra; " + a, b) for a, b in c], cwd, **o)
# 1
sh(1, 1, "GNU Radio Companion with band.grc. The triangle in the bar above starts the flowgraph.", "gb_0", (0, 0, 1100, 560))
here(1, "b", 2)
sh(1, 4, "Ctrl+F opens the search at the right. A double click on the name puts the block into the drawing. Then a double click on the block opens its settings.", "gb_1b", (0, 0, 1100, 560))
sh(1, 6, "The receiver when all is connected (with a small volume block before the sinks). The frequency is covered: it is your result of step 2.", "gs1", (462, 330, 1260, 565), [(588, 441, 44, 17)])
te(1, 10, "The start file finds no message.", [("octave --no-gui planes.m", "octave planes.m")], drop="X11|GUI|^$"); here(1, "b2", 11)
co(1, 11, "The three places for your work.", "planes.m", "% --- your work 1", 6, ["your work 1", "m = abs", "your work 2", "lo = m"], part="c", cols=92)
# 2
step(2, 1, "The answer of terra.py: the area and the lowest and highest point.")(term(S, spl([("python3 ../terra/terra.py map | tail -1", "python3 terra.py map")], drop="^$")))
co(2, 2, "One place in one file: name, latitude, longitude to the west, height of the antenna.", "splat/redlands.qth", 1, 4, [], cols=40)
@step(2, 3, "profile.png from SPLAT!: the ground between the two places, seen from Big Bear.")
def f(k): im = Image.open(f"{SHOTS}/profile.png").convert("RGB"); out(S, k, im)
step(2, 3, "The important lines of the report (values covered).", "t")(term(S, spl([("splat -t redlands.qth -r bigbear.qth -metric -d . -p profile.png >/dev/null 2>&1; grep -a -A6 'Summary' REDLANDS-to-BIGBEAR.txt | tail -6", "cat REDLANDS-to-BIGBEAR.txt")]), mask=[r": ([\d.]+) dB"]))
here(2, "b", 4)
step(2, 7, "Keller Peak as a relay: the first part is good, the second part is blocked.")(term(S, spl([("python3 ../terra/terra.py check redlands.qth relay.qth bigbear.qth", "python3 terra.py check redlands.qth relay.qth bigbear.qth")], "printf 'RELAY\\n34.1968\\n117.0498\\n30 meters\\n' > relay.qth; "), cols=84, hl=["RELAY to BIGBEAR: 14"]))
@step(2, 8, "The form of relay.qth. The dots are your place.")
def f(k): code(S, "", 1, 4, text="RELAY\n34.….\n116.….\n30 meters", title=ED + "relay.qth")(k)
# 3
sh(3, 2, "The running flowgraph at 6 dB: four clouds. The bit error rate is covered.", "r_ber", (0, 70, 620, 740), [(20, 295, 66, 18)])
@step(3, 3, "The table for your measurements.")
def f(k): sheet(S, k, [["Eb/N0 (dB)", "QPSK", "16-QAM"], ["0", "", "—"], ["2", "", "—"], ["4", "", "—"], ["6", "", ""], ["8", "", ""], ["10", "—", ""]], widths=[150, 150, 150])
sh(3, 5, "The changed blocks: k = 4, and a constellation object of the type “Variable Constellation” with your own points.", "gs3", (180, 85, 760, 290))
here(3, "b", 5)
te(3, 8, "The table of ber.m for QPSK. The value at 4 dB and 6 dB is covered.", [("octave --no-gui ber.m", "octave ber.m")], mask=[r"= +[46] dB   measured (\S+)", r"= +[46] dB .*theory (\S+)"], drop="X11|GUI|^$|M = 16")
# 4
co(4, 2, "Places of the sites, and the points of the cell.", "cells.m", "R = 0.5;", 7, ["B = [0 0]", "d = max"], cols=92)
co(4, 3, "The path loss and the noise: two lines after the function.", "cells.m", "L = 0 * d", 1, ["L = 0", "N = -174"], cols=92)
co(4, 5, "The interference inside the function.", "cells.m", "% ================= your work", 3, ["other = 0", "s = 10"], cols=92)
te(4, 6, "The first run with the start file.", [("octave --no-gui cells.m", "octave cells.m")], drop="X11|GUI|^$")
@step(4, 7, "An example map with one single neighbor at the right side (not your result): the color shows the SINR, and the bad places lie next to the neighbor.")
def f(k):
    import numpy as np; import matplotlib.pyplot as plt; R = .5; g = np.linspace(-R, R, 301); X, Y = np.meshgrid(g, g); i = (abs(X) < R * 3 ** .5 / 2) & (abs(Y) + abs(X) / 3 ** .5 < R); w = lambda x: 10 ** (-(128.1 + 37.6 * np.log10(np.maximum(.02, np.hypot(X - x, Y)))) / 10); Z = np.where(i, 10 * np.log10(w(0) / w(3 ** .5 * R)), np.nan)
    fig, a = plt.subplots(figsize=(4.4, 3.1)); m = a.pcolormesh(X, Y, np.clip(Z, -2, 30), cmap="viridis", shading="auto", rasterized=True); a.set_aspect("equal"); a.set_xlabel("km"); a.set_ylabel("km"); fig.colorbar(m, label="SINR (dB)"); fig.tight_layout(); fig.savefig(f"/tmp/{k}.png", dpi=170); plt.close(fig); out(S, k, Image.open(f"/tmp/{k}.png"))
# 5
te(5, 2, "The recordings are made in a few seconds.", [("python3 make_iq.py", "python3 make_iq.py")], cols=60)
co(5, 3, "The place for your spectrum: s is one second of the signal.", "pass.m", "for k = 1:T", 5, ["f(k) = 0"], cols=92)
here(5, "b", 4)
co(5, 5, "The three values of the second part.", "pass.m", "your work 2", 3, ["p = [1 0]", "t0 = 0", "dmin = 0"], cols=92)
te(5, 7, "The start file.", [(IQ + "octave --no-gui pass.m", "octave pass.m")], drop="X11|GUI|^$", cols=88)
te(5, 10, "The first lines of multimon-ng: raw data of the satellite as numbers and letters.", [("multimon-ng -q -t wav -a FSK9600 real/irazu.wav 2>/dev/null | head -8", "multimon-ng -t wav -a FSK9600 real/irazu.wav")], cols=84, mask=[r"G,?\s*([\d.]+)"])
# 6
sh(6, 1, "otdr.csv in LibreOffice: three columns. In the bar above you see how a cell with SLOPE() looks (here for 1310 nm, 0.2 to 4 km).", "c_otdr", (0, 0, 1000, 500))
sh(6, 2, "Mark the three columns, then Insert, Chart, XY (Scatter), Lines only. Here only the first kilometers.", "c_otdr2", (0, 0, 990, 550)); here(6, "b", 5)
# 7
sh(7, 2, "The new column C with the hour. Copy the cell down to the last line.", "c_calls", (0, 0, 990, 440))
sh(7, 3, "The table at the right: hour, calls, traffic. The $ signs keep the ranges in place when you copy.", "c_calls2", (0, 0, 990, 440)); here(7, "b", 4)
sh(7, 6, "The column for Erlang B with A = 2. Each line uses the line above it.", "c_erl", (0, 0, 990, 470), [(122, 281, 160, 25)])
# 8
co(8, 3, "The two lines for your work. P and f are ready above them.", "mask.m", "P /= sum(P)", 5, ["obw = 0", "aclr = 0"], cols=92)
@step(8, 4, "The three ranges of this step: your own channel in blue, the two neighbors in orange.")
def f(k):
    c = ckt.Ckt(U=.5); s = 5 / 37.5
    for a, b, t, m in ((-37.5, -12.5, "neighbor", "#ffe4d5"), (-12.5, 12.5, "own channel", "#dbeafe"), (12.5, 37.5, "neighbor", "#ffe4d5")): c.box(a * s, 0, 25 * s, 1.3, t, fc=m, ec="#555", r=0)
    for x in (-37.5, -12.5, 12.5, 37.5): c.txt((x * s, -.4), f"{x:+g}".replace("-", "−"))
    c.txt((6.2, -.4), "kHz"); c.save(S, k)
te(8, 5, "The start file.", [(IQ + "octave --no-gui mask.m", "octave mask.m")], drop="X11|GUI|^$")
te(8, 6, "Make a new recording, then run mask.m again.", [("python3 make_iq.py 0.45", "python3 make_iq.py 0.45")], cols=60)
# 9
sh(9, 2, "The start file while it runs: the signal is weak, and the symbols are one cloud.", "r_pkt", (0, 0, 1000, 545))
sh(9, 3, "The new block, with its value.", "gs9", (620, 190, 800, 290)); sh(9, 4, "Behind it, the matched filter.", "gs9", (630, 180, 975, 340)); sh(9, 5, "The clock recovery. Only the output “out” is used.", "gs9", (990, 160, 1300, 345))
sh(9, 6, "The Costas Loop. “out” goes to the picture of the symbols and to the next step.", "gs9", (5, 325, 500, 545)); sh(9, 6, "The symbols now: four clear points.", "r_pkts", (500, 0, 1000, 545), part="b")
sh(9, 7, "Decision and map.", "gs9", (320, 470, 645, 545)); sh(9, 8, "Difference and Gray code.", "gs9", (675, 470, 985, 560)); sh(9, 9, "From numbers to bits, and into the file.", "gs9", (985, 440, 1305, 550))
here(9, "b", 11)
step(9, 10, "Two of the messages in the recording.")(term(S, ["$ python3 read_packets.py bits.bin", "8114 bits", "   ECEN 461: hello from the other side of the valley", "   The battery has 12.6 V, the wind is weak", "   …"], cols=60))
sh(5, 9, "Gpredict: the map, and at the top right the time of the next pass. First set your own place under Edit, Preferences.", "gp", (450, 137, 1152, 862))
