"""Labs of ECEN 461: GNU Radio, SPLAT!, GNU Octave, a spreadsheet. Files: tools/labs/acom. Run with GNU Radio 3.10.9, SPLAT! 1.4.2 and Octave 8.4."""
from labkit import *
Z = ziplink("acom"); GR = ("GNU Radio", "https://wiki.gnuradio.org/index.php/InstallingGR"); OC = ("GNU Octave", "https://octave.org/"); SP = ("SPLAT!", "https://www.qsl.net/kd2bd/splat.html"); RM = ("Radio Mobile Online", "https://ve2dbe.com/rmonlineinfoeng.html"); LO = ("LibreOffice", "https://www.libreoffice.org/")
SETUP = r"""
In this course you work with recordings of radio signals, with maps, and with measured data. The tools are free, and engineers really use them.

**GNU Radio** (labs 1, 3 and the project): you connect blocks on the screen, and get a real receiver. **SPLAT!** (lab 2): planning of radio links over real mountains, with a 3D view in the browser. **GNU Octave** (labs 4, 5, 8): calculation with files, almost the same language as MATLAB. **LibreOffice or Excel** (labs 6, 7).

Ubuntu or WSL: `sudo apt install gnuradio octave splat gnuplot python3-numpy multimon-ng sox`. For Windows, GNU Radio also comes with the "radioconda" installer.

**Make the recordings first:** open a terminal in the folder and type `python3 make_iq.py`. It writes four files with together 80 MB. These files are made by calculation, so everybody has the same numbers. The folder `real` has recordings from real antennas: airplanes and satellites.

The checks in the files print a **CODE** when your work is right.
"""
lab(1, "What is on the air?", tool="GNU Radio, Octave", files=(lambda D: {"planes.m": (D / "planes.m").read_text()})(ROOT / "tools/labs/acom"), time="2 hours", tested="Tested with GNU Radio 3.10.9, without a loudspeaker, and Octave 8.4", links=[Z, GR],
goal="Look at 480 kHz of the radio band in a recording, find four signals, and build a receiver for the weakest one. It sends a number to you. Then receive **a real airplane** from a real recording.",
hand=r"""
An FM signal has a deviation of 5 kHz and an audio of up to 1.5 kHz.
$ B=2(\Delta f+f_m)
Compute the bandwidth. The recording has 480,000 samples each second. After a filter you keep only each tenth sample. Which sample rate is left, and is it enough for this signal?""",
steps="""
1. Run `python3 make_iq.py`. Open `band.grc` in GNU Radio Companion, and press Execute (F6).
2. Find the four signals in the spectrum. Write down frequency, level and form. Which one is only a carrier without information?
3. Which one has two small lines at ±1 kHz? What modulation is this?
4. Add the block **Frequency Xlating FIR Filter**: decimation 10, center frequency = that of the weakest signal, taps `firdes.low_pass(1, samp_rate, 8000, 4000)`. Add an Import block: `from gnuradio.filter import firdes`.
5. Add **NBFM Receive**: audio rate and quadrature rate 48000, tau 75e-6, maximum deviation 5e3.
6. Connect it with an **Audio Sink** (48000) and a **QT GUI Frequency Sink** (type Float, bandwidth 48000).
7. You hear four pairs of tones, as on a telephone. Read both frequencies of each pair in the spectrum.
8. Find the four digits with the table: rows 697, 770, 852, 941 Hz, columns 1209, 1336, 1477 Hz.
9. Now receive the strong signal at −150 kHz. What changes in your flowgraph?
10. **Real airplanes.** The file `real/planes.bin` comes from an antenna on a roof: 0.18 seconds of 1090 MHz. Each plane sends its name, place, height and speed as short pulses (ADS-B). Open `planes.m`, and run it: `octave planes.m`. It finds no message.
11. Your work 1: the size of each sample, from I **and** Q. Your work 2: the preamble has pulses at the samples 0, 2, 7 and 9, and gaps between them. Your work 3: a bit is 1 when its first half is higher than its second half.
12. Now read the name, the place and the height of the plane. Put the place into a map: which island is it?
13. The height falls by 4250 ft in 0.18 seconds. No plane can do this. What did the person who made the file do?""",
checks=r"""
num :: The four digits (one number) :: 5926 :: 0 ::  :: 770+1336, 852+1477, 697+1336, 770+1477. :: 1 2 3 are in the row 697 Hz.
num :: Frequency of the weakest signal, from the center :: 62.5 :: 1.5 :: kHz :: The FM signal with the tones. :: Right half of the spectrum.
num :: Bandwidth of the hand example :: 13 :: 1 :: kHz :: 2 · (5 + 1.5). :: Carson's rule.
num :: Sample rate after the filter :: 48 :: 0 :: kHz :: 480/10. :: Complex samples: you can show ±24 kHz.
mc :: What is the signal at 170 kHz? :: AM: a carrier with two lines at 1 kHz distance :: FM with music :: Only noise :: A data signal :: Two sidebands.
mc :: You forget the filter and only shift the frequency. Then you keep each tenth sample. What happens? :: All other signals fold into your 48 kHz :: Nothing :: The tone is higher :: The level grows by 10 :: Aliasing: filter first.
num :: The CODE of planes.m :: 7321 :: 0 ::  :: More than 100 messages with a good CRC. :: octave planes.m, after your three changes.
num :: Number in the flight name (AMC…) :: 421 :: 0 ::  :: AMC421: a flight of Air Malta near Sicily. :: Line "plane".
mc :: The CRC has 24 bits. What is it for? :: A message with one wrong bit is thrown away, so you never see a plane at a wrong place :: It hides the name of the plane :: It makes the signal louder :: It gives the time :: Error detection.
""", fixes="""
"firdes is not defined" :: Add the Import block, or use a Low-pass Filter Taps block.
The window is empty :: `band.iq` is not in the folder where you started GNU Radio. Write the full path into the File Source.
No sound :: In WSL, the sound can be missing. Read the tones in the spectrum. The device name can stay empty.
Thousands of preambles, but no good CRC :: Look at all six gaps in "your work 2", and compare the two halves of a bit with each other, not with a fixed number.
""", sol="File Source, Throttle, Frequency Xlating FIR Filter (62500 Hz, decimation 10), NBFM Receive, Multiply Const 0.4, Audio Sink.\nThe finished flowgraph is tools/labs/acom/solutions/band.grc in the repository.\n\nplanes.m:\nm = sqrt(I .^ 2 + Q .^ 2);\nlo = max([m(i+1), m(i+3), m(i+4), m(i+5), m(i+6), m(i+8)], [], 2);\nb = (m(s + 16 + 2*k) > m(s + 17 + 2*k))';", more="With an RTL-SDR stick (about 2,000 pesos), replace the File Source by the RTL-SDR Source, and listen to a real FM station.")

lab(2, "A link over a mountain ridge", tool="SPLAT!", time="90 min", tested="Tested with SPLAT! 1.4.2. Radio Mobile is not tested", links=[Z, SP, RM],
goal="Plan a 5.8 GHz link over **real mountains**: from Redlands in California up to Big Bear Lake, with the heights that the Space Shuttle measured. The direct way is blocked, so find a place for a relay.",
hand=r"""
Transmitter 27 dBm, two dishes with 30 dBi, 1 dB of cable loss at each end. The distance is 33.3 km.
$ L_0&=92.45+20\log_{10}d+20\log_{10}f
$ P_r&=P_t+2G-2L_c-L
Compute the free-space loss, and the received level without obstacles. The receiver needs −75 dBm. How large is the margin?""",
steps="""
1. In the folder `splat`: `python3 terra.py map` writes the map of the San Bernardino Mountains for SPLAT!. The heights are real: 132 to 3492 m.
2. Look at `redlands.qth` and `bigbear.qth`: name, latitude, longitude, height of the antenna. SPLAT! counts the longitude to the west.
3. `splat -t redlands.qth -r bigbear.qth -metric -d . -p profile.png`. Open the picture, and read `REDLANDS-to-BIGBEAR.txt`.
4. Now look at it: `python3 terra.py show redlands.qth bigbear.qth`. The page shows the mountains in 3D. The red part of the ray is inside the rock.
5. Compare the free-space loss with your calculation, and with the loss of the terrain model.
6. How high must the antenna in Big Bear be, so that 60% of the first Fresnel zone is free? Would you build this?
7. Find a relay. Turn the map, and click on the ridges: the page gives you the place and the height in the form of a `.qth` file. The first good idea is Keller Peak (34.1968, 117.0498). Why does it fail?
8. Write your place into `relay.qth` (name RELAY, mast 40 m at most). The file `relay.lrp` is ready. Then `python3 terra.py show redlands.qth relay.qth bigbear.qth`.
9. Test the whole chain: `python3 terra.py check redlands.qth relay.qth bigbear.qth`. Each part needs a margin of 20 dB, and 60% of its Fresnel zone free.
10. The second part of the chain is short, and its level is very high. What do you change there?
11. Do the same for two real places near you: `README.md` shows how to load the tile of your province.""",
checks=r"""
num :: Free-space loss of the direct way :: 138.2 :: 0.2 :: dB :: 92.45 + 30.5 + 15.3. :: SPLAT! writes the same number.
rng :: Loss of the direct way in the terrain model :: 221 :: 233 :: dB :: About 227 dB: 89 dB more than in free space. :: "ITWOM Version 3.0 path loss".
num :: Antenna height in Big Bear for 60% of the Fresnel zone :: 906.8 :: 1.5 :: m :: Higher than any building. A relay is cheaper. :: Last lines of the report.
rng :: Loss from REDLANDS to a relay at 34.2229, 116.8929 :: 136 :: 141 :: dB :: About 138.2 dB: line of sight. This is Snow Summit, a real ski mountain with a road and power. :: The second report.
rng :: Received level in Big Bear from this relay :: -34 :: -28 :: dBm :: 27 + 60 − 2 − 116.2 = −31.2. :: Use the loss of the second part.
num :: Compass direction from REDLANDS to this relay :: 55.0 :: 1 :: degrees :: To point the dish. :: "Azimuth".
mc :: The path is free, but the margin falls to 5 dB each night in the hot season. What is the usual reason? :: Layers in the air bend the ray, or give a second way (multipath) :: The dish is colder :: The hill grows :: The transmitter sleeps :: Use space or frequency diversity.
num :: The CODE of your chain :: 6417 :: 0 ::  :: Both parts are free, and have 20 dB of margin. :: python3 terra.py check redlands.qth relay.qth bigbear.qth
mc :: Why does Keller Peak fail as a relay? :: Redlands sees it, but a ridge stands between it and Big Bear :: It is too low :: It is too far from Redlands :: SPLAT! has no map there :: Look at the second part of the chain.
""", fixes="""
"Longley-Rice parameters file not found" :: Each transmitter needs a file with the same name: `relay.lrp`.
The profile is flat at 0 m :: SPLAT! does not find the map. Run `python3 terra.py map` first, and use `-d .` in the same folder.
SPLAT! does not stop :: This happens with a few points (for example 34.1085, 117.2890). Stop it with Ctrl+C, and move the point by 0.002°.
The page stays empty :: The browser needs WebGL. In WSL, copy the address into the browser of Windows.
""", sol="relay.qth:\nRELAY\n34.2229\n116.8929\n30 meters\n\nREDLANDS to RELAY 32.5 km, about 138.2 dB, −53.2 dBm. RELAY to BIGBEAR 2.5 km, about 116.2 dB, −31.2 dBm: smaller dishes or less power are enough there.", more="Draw a coverage map of your relay at 433 MHz: change the frequency in `relay.lrp`, add a last line with the ERP in W, then `python3 terra.py cover relay.qth`.")

lab(3, "Send bits through noise", tool="GNU Radio, Octave", time="60 min", tested="Tested with GNU Radio 3.10.9 and Octave 8.4", links=[Z, GR, OC],
goal="Measure the bit error rate of QPSK and 16-QAM in a running flowgraph, and compare it with the theory.",
hand=r"""
$ BER_{QPSK}=\tfrac12\,\mathrm{erfc}\sqrt{E_b/N_0}
Compute it for 6 dB (the ratio is 3.98, and erfc 1.995 = 0.00478). How many errors do you expect in one million bits?""",
steps="""
1. Open `ber.grc`. Follow the way: random bits, constellation, noise, decision, comparison.
2. Execute. Set Eb/N0 to 6 dB, wait ten seconds, and read the bit error rate.
3. Measure at 0, 2, 4, 6, 8 dB. Make a table, and draw it with a logarithmic axis.
4. Look at the noise source: why does the amplitude contain `k`, the bits in one symbol?
5. Change to 16-QAM: `k` = 4, and 16 points in the constellation. The points of one row are −3, −1, 3, 1: neighbors differ in only one bit (Gray code).
6. Measure at 6, 8, 10 dB.
7. Read the distance between both curves at BER = 0.002.
8. Run `octave ber.m`. It computes the same in another way. Compare both.""",
checks=r"""
rng :: BER of QPSK at 6 dB :: 0.0021 :: 0.0027 ::  :: Theory: 0.00239. :: Wait until the mean is stable.
rng :: BER of QPSK at 4 dB :: 0.0118 :: 0.0132 ::  :: Theory: 0.0125. :: Set the slider to 4.
rng :: BER of 16-QAM at 10 dB :: 0.0015 :: 0.0020 ::  :: Theory: 0.00175. :: k = 4 and 16 points.
rng :: Distance of the curves at BER = 0.002 :: 3.3 :: 4.2 :: dB :: About 9.9 dB against 6.2 dB. :: This is the price for twice the bits.
mc :: The error rate stays at 0.5, also without noise. What is wrong? :: One of the two bit streams is delayed, or the points have another order :: The noise is too small :: The slider is broken :: 0.5 is a good value :: 0.5 = pure chance.
mc :: Which modulation do you use on a link with rain? :: Both: 16-QAM in dry weather, QPSK in rain (adaptive modulation) :: Only 16-QAM :: Only 64-QAM :: None :: The link stays up.
""", fixes="""
The number changes all the time :: The mean needs one million bits. Wait, or raise `samp_rate`.
16-QAM is worse than the theory :: The neighbors in your list differ in two bits.
""", sol="16-QAM: k = 4, points\n[-3-3j, -3-1j, -3+3j, -3+1j, -1-3j, -1-1j, -1+3j, -1+1j,\n 3-3j, 3-1j, 3+3j, 3+1j, 1-3j, 1-1j, 1+3j, 1+1j]\nsymbol map [0, 1, ..., 15], normalization: power.", more="Add a convolutional code with the FEC blocks, and measure the coding gain.")

lab(4, "Interference between cells", tool="GNU Octave", time="60 min", tested="Tested with Octave 8.4", links=[Z, OC],
goal="Compute the map of signal and interference in a network with 19 sites, and decide: the same frequency everywhere, or three groups?",
hand=r"""
Cells with a radius of 0.5 km, groups of N = 3.
$ D&=R\sqrt{3N}
$ L&=128.1+37.6\log_{10}d
Compute the distance D between two cells with the same frequency, and the path loss at the edge of the cell.""",
steps="""
1. Do the calculation by hand.
2. Open `cells.m`. Find the sites, the places of the phones, and the power.
3. Write the path loss L for each place and each site (d is a matrix, and `log10` works on all elements).
4. Write the noise: −174 dBm/Hz, bandwidth and noise figure.
5. Write the interference in `sinr`: the sum of all other sites that use our frequency. Add powers in mW, never in dB.
6. `octave cells.m`. Compare reuse 1 and reuse 3: median, edge, and bit/s for each hertz.
7. Look at the map. Where are the bad places?
8. LTE and 5G use reuse 1. How do they help the phones at the edge?""",
checks=r"""
num :: The CODE :: 6157 :: 0 ::  :: Both maps are right. :: octave cells.m.
num :: Distance D :: 1.5 :: 0.5 :: km :: 0.5 · 3. :: √9 = 3.
num :: Path loss at 0.5 km :: 116.8 :: 0.3 :: dB :: 128.1 − 11.3. :: log 0.5 = −0.301.
num :: Median SINR with reuse 1 :: 5.6 :: 2 :: dB :: The neighbors are loud. :: First line of the output.
num :: SINR at the edge (worst 5%) with reuse 3 :: 10.5 :: 1.5 :: dB :: The next sites with our frequency are 1.5 km away. :: Second line.
mc :: Reuse 3 has a much better SINR, but carries fewer bits. Why? :: Each cell has only one third of the spectrum :: The phones are slower :: The path loss is larger :: The noise is higher :: 1.41 against 2.19 bit/s/Hz.
""", fixes="""
The SINR is above 50 dB :: The interference is missing, or the noise has no bandwidth.
"nonconformant arguments" :: rx has one column for each site. Use `.*` with the row `use(2:end)'`, and sum over dimension 2.
""", sol="other = sum(w(:, 2:end) .* use(2:end)', 2);\ns = 10 * log10(own ./ (other + n));\nL = 128.1 + 37.6 * log10(d);\nN = -174 + 10 * log10(Bw) + NF;", more="Give each site three sector antennas, and compute the map again.")

lab(5, "Track a satellite by its Doppler shift", tool="GNU Octave", time="90 min", tested="Tested with Octave 8.4 and multimon-ng 1.3", links=[Z, OC, ("Gpredict", "https://oz9aec.dk/gpredict/")],
goal="A satellite sends a tone at 437 MHz and flies over you. Find out from the recording when it was nearest, and how far away.",
hand=r"""
The satellite moves with 7,500 m/s.
$ f_d&=f_0\frac{v}{c}
$ \text{slope}&=\frac{f_0v^2}{c\,d}
Compute the largest possible Doppler shift. Then compute the slope in Hz/s when the nearest distance is 1,000 km.""",
steps="""
1. Do the calculation by hand.
2. Make the recording with `python3 make_iq.py`. The file `pass.iq` has 300 seconds.
3. In `pass.m`, find the strongest frequency in each second: spectrum with `fft` and `fftshift`, then `max`. The program already cuts the pieces.
4. Look at the picture. Explain the S form in your own words.
5. Take the straight part in the middle, and put a line through it with `polyfit`.
6. The nearest point is where the shift is 0. The distance follows from the slope.
7. `octave pass.m` must print the CODE.
8. Open `pass.iq` also in GNU Radio (File Source, sample rate 24000, waterfall). You see the same curve.
9. Install Gpredict, load the amateur satellites, and find the next pass over your home. Which one could you hear with a hand-held receiver?
10. **A real satellite.** `real/irazu.wav` is the signal of Irazú, the first satellite of Central America, as an FM receiver heard it. Listen to it: it sounds like noise, but it has 9600 bits each second. Type `multimon-ng -t wav -a FSK9600 real/irazu.wav` (first `sudo apt install multimon-ng sox`).
11. You see the call signs, and the telemetry: time, voltages (G), currents, temperatures. Read them. Then do the same with `real/tigrisat.wav`: which text does this satellite send?""",
checks=r"""
num :: The CODE :: 9035 :: 0 ::  :: Time and distance are right. :: octave pass.m.
num :: Largest possible shift :: 10.9 :: 1 :: kHz :: 437 MHz · 7500/3 · 10⁸. :: Only when it flies directly to you.
num :: Slope for 1,000 km :: 82 :: 1.5 :: Hz/s :: 437·10⁶ · 7500²/(3·10⁸ · 10⁶). :: Smaller distance, steeper curve.
rng :: Nearest distance in the recording :: 620 :: 665 :: km :: 640 km. :: From the slope of about −127 Hz/s.
mc :: At the first second, the tone is higher than 437 MHz. What does this mean? :: The satellite comes nearer :: It goes away :: It is broken :: It stands still :: Waves are pushed together.
mc :: Your receiver has a filter of 3 kHz. What do you need? :: A correction of the frequency during the pass :: A larger dish only :: More power :: Nothing :: ±10 kHz is much more than 3 kHz.
num :: First of the two voltages of Irazú (after the letter G) :: 12.80 :: 0.2 :: V :: G12.80/13.20. :: Output of multimon-ng.
mc :: The clock of Irazú says 01-01-1970. What does this tell you? :: Its computer has started again, and nobody has set the clock yet :: The satellite is from 1970 :: The receiver is wrong :: It flies back in time :: 1970 is the zero of computer time.
""", fixes="""
The curve jumps between −12000 and 12000 :: `fftshift` is missing, or the index is not changed into a frequency: `i - 1 - fs / 2`.
The distance is a little wrong :: Use only the straight part, for example |f| < 1500 Hz.
"pass.iq" is not found :: Start Octave in the folder with the recordings.
""", sol="S = abs(fftshift(fft(s, fs)));  [~, i] = max(S);  f(k) = i - 1 - fs / 2;\n\nnear = abs(f) < 1500;  p = polyfit(t(near), f(near), 1);\nt0 = -p(2) / p(1);  dmin = f0 * v ^ 2 / (c * abs(p(1))) / 1000;", more="Record a real pass: the network SatNOGS has thousands of free recordings.")

lab(6, "Read an OTDR trace", tool="LibreOffice or Excel", time="60 min", tested="Numbers tested with Python", links=[Z, LO],
goal="A technician sends you the measurement of a fiber line. Find the joints, the connector, a hidden mistake and the end, and say if the line is good enough.",
hand=r"""
The line has 18.7 km. The plan says: 0.21 dB/km, one splice with 0.1 dB, one connector with 0.5 dB.
$ L=0.21\cdot18.7+0.1+0.5
Compute the planned loss at 1550 nm.""",
steps="""
1. Open `otdr.csv`: distance, and level at 1310 nm and at 1550 nm.
2. Make an XY chart with lines for both columns. The falling line is the fiber.
3. Find the end: the last peak, then only noise.
4. Compute the loss for each km with SLOPE() on a part without events, for example 0.2 to 4 km.
5. Find all steps. For each: position, loss, with or without a peak. Put one line before and one after the step (SLOPE and INTERCEPT), and take the difference at the position.
6. A peak means reflection: a connector or an open end. A step without a peak is a splice or a bend.
7. Compare 1310 nm with 1550 nm at 13.6 km. A good splice has the same loss at both. What is it here?
8. Compute the whole loss at 1550 nm, and compare it with the plan. Write three sentences to the technician.""",
checks=r"""
num :: Planned loss :: 4.53 :: 1 :: dB :: 3.93 + 0.6. :: By hand.
num :: Fiber loss at 1550 nm :: 0.19 :: 3 :: dB/km :: The slope of the line. :: Without the sign.
num :: Position of the connector :: 9.8 :: 1 :: km :: It has a peak. :: The first peak after the start.
num :: End of the fiber :: 18.7 :: 0.6 :: km :: The last peak. :: After it, only noise.
num :: Loss of the event at 13.6 km at 1550 nm :: 1.1 :: 6 :: dB :: At 1310 nm only 0.12 dB. :: Difference of the two lines.
num :: Whole loss at 1550 nm :: 5.18 :: 2 :: dB :: 3.55 + 0.08 + 0.45 + 1.1. :: Fiber and three events.
mc :: What is the event at 13.6 km? :: A sharp bend: 1550 nm suffers much more than 1310 nm :: A connector :: The end :: A good splice :: Somebody bent the cable too much, for example in a closure.
""", fixes="""
The chart is one thick line :: Use the type XY (scatter) with lines and without points.
SLOPE gives a positive number :: The first argument is y (the level), the second is x (the km).
""", sol="1550 nm: fiber 0.19 dB/km, splice 4.2 km 0.08 dB, connector 9.8 km 0.45 dB, bend 13.6 km 1.1 dB, end 18.7 km. Sum 5.18 dB.\n1310 nm: fiber 0.33 dB/km, bend only 0.12 dB.", more="Real OTDRs write files with the ending .sor. Find a free viewer, and open an example.")

lab(7, "How many lines does the office need?", tool="LibreOffice or Excel", time="60 min", tested="Numbers tested with Python", links=[Z, LO],
goal="Take a list with 3,590 real-looking calls, find the busy hour, and compute the number of lines with Erlang B.",
hand=r"""
$ A&=\frac{\text{sum of all call times in the hour}}{3600}
$ B_n&=\frac{A\,B_{n-1}}{n+A\,B_{n-1}},\quad B_0=1
For A = 2 erlang, compute B₁, B₂, B₃ and B₄ by hand.""",
steps="""
1. Open `calls.csv`: start in seconds after midnight, and length in seconds.
2. Add a column with the hour: `=INT(A2/3600)`.
3. Make a table with 24 hours: number of calls with COUNTIF(), and traffic with `=SUMIF(…)/3600`.
4. Draw a chart. Which hour is the busy hour?
5. Compute the mean call time in this hour.
6. Make a column for Erlang B: n from 0 to 50, first value 1, then the formula from above. Compare n = 4 for A = 2 with your hand result.
7. How many lines does the office need for a blocking of at most 1%?
8. The company grows by 40%. How many lines now? Is it also 40% more?
9. Offer a price: one E1 has 30 channels. A SIP trunk costs by the line. What do you recommend?""",
checks=r"""
num :: B₄ for A = 2 :: 0.0952 :: 1 ::  :: 1, 0.667, 0.4, 0.2105, 0.0952. :: Step by step.
num :: The busy hour starts at :: 10 :: 0 :: o'clock :: 356 calls. :: The largest traffic.
num :: Traffic in the busy hour :: 16.47 :: 1 :: erlang :: Sum of the call times/3600. :: SUMIF.
num :: Mean call time in this hour :: 166.5 :: 1.5 :: s :: 16.47 · 3600/356. :: About 2.8 minutes.
num :: Lines for 1% blocking :: 26 :: 0 ::  :: 25 lines give 1.2%, 26 give 0.76%. :: First n with B ≤ 0.01.
num :: Lines after a growth of 40% :: 34 :: 0 ::  :: 23.05 erlang. Only 31% more lines. :: Large groups work better.
mc :: Why do you plan with the busy hour and not with the mean of the day? :: The customers feel the blocking in the busy hour :: The day has 24 hours :: It is cheaper :: Erlang did it :: At night, all lines are free.
""", fixes="""
The numbers are text :: Import the file with the comma as separator, and with English number format.
B is larger than 1 :: The formula must use B of the line above, and n of the same line.
""", sol="Hour table: =SUMIF(C:C;10;B:B)/3600 gives 16.47.\nErlang B: E2 = 1, E3 = $A$1*E2/(D3+$A$1*E2), copy down.", more="Compute the same for a call center with a queue (Erlang C).")

lab(8, "Is this transmitter allowed?", tool="GNU Octave", time="60 min", tested="Tested with Octave 8.4", links=[Z, OC],
goal="Measure the bandwidth and the neighbor channel power of a transmitter from a recording. Then find the largest power that keeps the limit.",
hand=r"""
The transmitter sends 20,000 symbols each second with a roll-off of 0.25, in a channel of 25 kHz.
$ B=R_s(1+\alpha)
Compute the bandwidth. A neighbor may get at most −45 dB of your power. How many µW is this for a transmitter with 5 W?""",
steps="""
1. Do the calculation by hand.
2. Open `mask.m`. The program already computes the spectrum P(f). The sum of all lines is 1.
3. The 99% bandwidth: add the lines from the left (`cumsum`), and find the frequencies with 0.5% and 99.5%.
4. The neighbor channels: add the power from +12.5 to +37.5 kHz, and from −37.5 to −12.5 kHz. Compare with your own channel, in dB.
5. `octave mask.m` must print the CODE. Is the limit of 45 dB kept?
6. The reason is the amplifier: it is driven too hard. Make new recordings with less input: `python3 make_iq.py 0.45`, then 0.40.
7. Which of the values 0.55, 0.50, 0.45, 0.40, 0.35 is the largest that keeps 45 dB? How many dB of power do you lose?
8. Read the technical rules of the NTC for one real radio service. Note channel width, power, and the limit for the neighbor channel.
9. Write a test report with one page: device, method, results, passed or not.""",
checks=r"""
num :: The CODE :: 2849 :: 0 ::  :: Both measurements are right. :: With the normal recording (0.55).
num :: Bandwidth by hand :: 25 :: 0 :: kHz :: 20 · 1.25. :: It just fits.
num :: Measured 99% bandwidth :: 22.1 :: 1.5 :: kHz :: A little smaller than 25 kHz. :: The edges have little power.
num :: Neighbor channel, normal recording :: 39 :: 1.5 :: dB :: 6 dB too bad. :: Second number of the output.
num :: Largest input of the list that keeps 45 dB :: 0.40 :: 0 ::  :: 46.3 dB. With 0.45 it is 44.0 dB. :: Step 7.
num :: Allowed power in the neighbor channel for 5 W :: 158 :: 1 :: µW :: 5 W · 10^(−4.5). :: 45 dB = 31,623.
mc :: Where does the power in the neighbor channels come from? :: The amplifier is not linear and makes new frequencies (intermodulation) :: From the antenna :: From the receiver :: From the clock :: Back-off or predistortion helps.
""", fixes="""
The bandwidth is 100 times too small :: `find` gives an index, not a frequency. Use `f(find(…, 1))`.
The CODE does not come after step 6 :: The CODE is for the normal recording. Make it again without a number.
""", sol="q = cumsum(P);\nobw = f(find(q >= 0.995, 1)) - f(find(q >= 0.005, 1));\nown = sum(P(abs(f) <= B/2));\nup = sum(P(abs(f - B) <= B/2)); down = sum(P(abs(f + B) <= B/2));\naclr = 10 * log10(own / max(up, down));", more="Add a digital predistortion: change the input so that amplifier and correction together are a straight line.")

lab(9, "Final project: build a digital receiver", m=8, project=True, tool="GNU Radio, SPLAT!", time="6 to 10 hours", tested="Tested with GNU Radio 3.10.9", links=[Z, GR, SP],
goal="""The weather station on the hill sends packets with QPSK. You have a recording with noise, a wrong frequency and an unknown clock. Build the receiver, read the messages, and plan the real link.

| Signal | Value
| Sample rate | 200 kHz
| Symbol rate | 25,000 each second (8 samples)
| Pulse | root raised cosine, roll-off 0.35
| Coding | differential: 00 = +0°, 01 = +90°, 11 = +180°, 10 = +270°
| Packet | 1ACFFC1D, length, text, CRC-32""",
hand=r"""
$ R_b&=2R_s
$ B&=R_s(1+0.35)
Compute the bit rate and the bandwidth. The receiver has a noise figure of 5 dB and needs an SNR of 13 dB. Compute the sensitivity. Why does the station send only the **change** of the phase?""",
steps="""
1. Do the calculations by hand.
2. Open `packet.grc`, and look at spectrum and symbols. Nothing is visible yet.
3. **Level:** Multiply Const with 5.
4. **Matched filter:** Root Raised Cosine Filter: symbol rate 25000, alpha 0.35, 88 taps.
5. **Clock:** Symbol Sync: detector Gardner, 8 samples for each symbol, loop bandwidth 0.045, output 1 sample.
6. **Frequency and phase:** Costas Loop: order 4, loop bandwidth 0.0628. Now you must see four points.
7. **Decision:** Constellation Decoder (QPSK). Then the block Map changes the number of the point into the quadrant: `[2, 3, 1, 0]`.
8. **Difference:** Differential Decoder with modulus 4, then Map `[0, 1, 3, 2]` (Gray code).
9. **Bits:** Unpack K Bits (2), then File Sink `bits.bin`. Switch off "Repeat" in the File Source.
10. `python3 read_packets.py bits.bin` shows the messages. Count the good packets.
11. Take out one block after the other (filter, Costas Loop), and note what happens. This is the best part of your report.
12. **Link:** the station is on the relay mountain of Lab 2, your house in Redlands. Choose power and antennas at 433 MHz (allowed power: look at the NTC rules), and prove a margin of 20 dB with SPLAT!.
13. Report: block diagram, pictures before and after the receiver, table with step 11, link calculation, two improvements.""",
checks=r"""
num :: The CODE in the messages :: 7743 :: 0 ::  :: The third message. :: read_packets.py.
num :: Good packets in the recording :: 8 :: 0 ::  :: Four messages, two times. :: The last line of the output.
num :: Bit rate :: 50 :: 0 :: kbit/s :: 2 bits in each symbol. :: 2 · 25,000.
num :: Bandwidth :: 33.75 :: 0.5 :: kHz :: 25 · 1.35. :: Roll-off.
num :: Sensitivity (noise bandwidth 25 kHz) :: -112 :: 0.6 :: dBm :: −174 + 44 + 5 + 13. :: 10 log 25000 = 44.
mc :: The four points turn slowly as a circle. Which part is missing? :: The Costas Loop: the frequency is a little wrong :: The matched filter :: The CRC :: The differential decoder :: Frequency error = turning.
mc :: After the Costas Loop, the picture can be turned by 90°. Why do you still read the messages? :: Only the difference of two symbols counts :: The CRC turns it back :: This never happens :: The filter removes it :: That is why the coding is differential.
""", fixes="""
0 sync words :: Check both maps, the modulus 4, and the order of the blocks: Map, Differential Decoder, Map.
Sync words, but CRC errors :: Too many bit errors: gain, filter (roll-off, symbol rate), or loop bandwidth.
`bits.bin` is empty :: Wait until the recording is finished, and use "Unbuffered: On".
""", sol="File Source (no repeat), Throttle, Multiply Const 5, Root Raised Cosine Filter (88 taps, 0.35), Symbol Sync (Gardner, 8), Costas Loop (0.0628, order 4), Constellation Decoder (QPSK), Map [2, 3, 1, 0], Differential Decoder (4), Map [0, 1, 3, 2], Unpack K Bits (2), File Sink.\n\nThe finished flowgraph is tools/labs/acom/solutions/packet.grc in the repository. Open it only after your own try.", more="Build the transmitter too, and send your own message through the air with two SDR boards or, for a test, through a cable with 40 dB of attenuation.")
if __name__ == "__main__": write("acom", SETUP); pack("acom", shared={"splat": "terra"})
