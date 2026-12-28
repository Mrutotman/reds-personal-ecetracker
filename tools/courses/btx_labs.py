"""Labs of ECEN 463: GNU Radio, Octave, NEC, SPLAT!, FFmpeg, spreadsheet. Files: tools/labs/btx. Run with GNU Radio 3.10.9, nec2c 1.3, SPLAT! 1.4.2, FFmpeg 6.1 and Octave 8.4."""
from labkit import *
Z = ziplink("btx"); GR = ("GNU Radio", "https://wiki.gnuradio.org/index.php/InstallingGR"); OC = ("GNU Octave", "https://octave.org/"); XN = ("xnec2c", "https://www.xnec2c.org/"); N4 = ("4nec2 (Windows)", "https://www.qsl.net/4nec2/"); SP = ("SPLAT!", "https://www.qsl.net/kd2bd/splat.html"); RM = ("Radio Mobile Online", "https://ve2dbe.com/rmonlineinfoeng.html"); FF = ("FFmpeg", "https://ffmpeg.org/download.html"); VL = ("VLC", "https://www.videolan.org/"); LO = ("LibreOffice", "https://www.libreoffice.org/")
SETUP = r"""
In this course you build the way from the studio to the listener: transmitter, antenna, coverage, cable and internet.

**GNU Radio** (lab 1) makes the FM signal. **GNU Octave** (lab 2) measures digital TV. **NEC** with xnec2c or 4nec2 (lab 3) computes antennas. **SPLAT!** (lab 4 and the project) computes coverage over real mountains, and a page shows it in 3D. **FFmpeg** and **VLC** (labs 6, 7) make transport streams and internet streams. **LibreOffice or Excel** (labs 5, 8) for the rest.

Ubuntu or WSL: `sudo apt install gnuradio octave nec2c xnec2c splat gnuplot ffmpeg python3-numpy`.

Many labs have an automatic check: `python3 check.py fm fm.iq`. When all is right, it prints a **CODE**.

**Never send without a license.** All labs stay inside your computer. `voice.wav` is a real voice from LibriSpeech (speaker 5142, CC BY 4.0). A transmitter with an antenna needs a permit of the NTC, also for a few milliwatts.
"""
lab(1, "Build an FM stereo transmitter", tool="GNU Radio", time="75 min", tested="Tested with GNU Radio 3.10.9", links=[Z, GR],
goal="Turn a mono transmitter into stereo: sum, difference, pilot tone and a suppressed carrier. The check measures deviation and channel separation like a station monitor.",
hand=r"""
FM radio: deviation 75 kHz, highest frequency of the multiplex 53 kHz.
$ B=2(\Delta f+f_m)
Compute the bandwidth by Carson. Then: L = 1 and R = 0. What are L + R and L − R? How does the receiver get R back?""",
steps="""
1. Do the calculation by hand.
2. Open `fm.grc`: two tones (left 1000 Hz, right 400 Hz) are added, and modulated. Execute, and wait until `fm.iq` is written (2 seconds).
3. `python3 check.py fm fm.iq`. Read what is missing.
4. Add a **Subtract** block: left − right.
5. Add a **Signal Source** with 38 kHz (sine), and a **Multiply** block: the difference moves to 38 kHz. The carrier itself disappears.
6. Add the **pilot**: a sine with 19 kHz and the amplitude 0.09.
7. Add all three parts, and connect the sum with the throttle.
8. Look at the baseband: 0 to 15 kHz, 19 kHz, 23 to 53 kHz. Where are your two tones now?
9. Check again. Then change the phase of the pilot by 0.5 rad. What happens to the separation?
10. Add **FM Preemphasis** in front of left and right. Why does a real station need it, and a limiter too?
11. **Send a real voice:** replace the left tone by a **Wav File Source** with `voice.wav` (48 kHz), a **Rational Resampler** (interpolation 8), and a Multiply Const of 0.6. Set the block Head to 4600000 samples. After the run, `python3 check.py listen fm.iq` works like a radio: it writes `heard.wav`. Put on headphones: on which ear is the voice, and on which one the tone?""",
checks=r"""
num :: The CODE :: 4261 :: 0 ::  :: Deviation, pilot and separation. :: check.py fm.
num :: Bandwidth by Carson :: 256 :: 0.5 :: kHz :: 2 · (75 + 53). :: Stations have 200 kHz, so the rest must be small.
num :: Lower side frequency of the left tone in the difference signal :: 37 :: 0 :: kHz :: 38 − 1. The other one is 39 kHz. :: Look at the baseband.
rng :: Peak deviation of your stereo signal :: 70 :: 75 :: kHz :: About 72.9 kHz. :: First line of the check.
mc :: Why does the station send 19 kHz and not 38 kHz? :: The place around 19 kHz is empty, so the receiver can filter it easily and double it :: 19 kHz is louder :: 38 kHz is forbidden :: The ear needs it :: At 38 kHz stands the difference signal.
mc :: A mono radio receives your stereo signal. What does it play? :: L + R: it cuts off all above 15 kHz :: Only L :: Noise :: Nothing :: Compatible.
""", fixes="""
"left and right are mixed" :: 19 kHz and 38 kHz must both be a sine with phase 0. L − R and L + R must have the same level.
"the carrier at 38 kHz must be suppressed" :: The difference signal has a DC part, or you added a constant.
The peak deviation is above 75 kHz :: Make both tones smaller: 0.45 + 0.45 + 0.09 = 0.99.
""", sol="mpx = (L + R) + (L − R) · sin(2π·38000·t) + 0.09 · sin(2π·19000·t), then Frequency Mod with the sensitivity 2π·75000/samp_rate.\nThe finished flowgraph is tools/labs/btx/solutions/fm.grc in the repository.", more="Add RDS at 57 kHz: the name of your station with 8 letters.")

lab(2, "Measure digital TV like a field meter", tool="GNU Octave", time="75 min", tested="Tested with Octave 8.4", links=[Z, OC],
goal="Take a recording of an OFDM signal as in ISDB-T, remove the guard interval, correct the channel with the pilots, and compute the MER.",
hand=r"""
ISDB-T, mode 3, 13 segments with 384 carriers, 64-QAM, code 3/4, guard interval 1/8.
$ R=\frac{13\cdot384\cdot6\cdot\frac34\cdot\frac{188}{204}}{1008\,\mu s\,(1+\frac18)}
Compute the bit rate. How far may an echo travel with this guard interval of 126 µs?""",
steps="""
1. Do the calculation by hand.
2. `python3 make_tv.py` writes `tv.iq`: 60 symbols, mode 1 (2048 samples and 256 samples of guard), with one echo and noise.
3. Open `mer.m`. In "your work 1", take the 2048 samples **after** the guard interval.
4. In "your work 2", the channel is known only at the pilots (each third carrier). Interpolate it for all carriers with `interp1`.
5. In "your work 3", add up the power of the ideal points and the power of the errors.
6. `octave mer.m`. Look at the 64 points and at the curve of the channel. Why has the curve waves?
7. The program finds the time of the echo. How much longer is its way?
8. MER = 24 dB. ISDB-T with 64-QAM 3/4 needs about 20 dB. How large is the reserve, and what does the viewer see when it is gone?""",
checks=r"""
num :: The CODE :: 3140 :: 0 ::  :: The MER is right. :: octave mer.m.
num :: Bit rate of the hand example :: 18.26 :: 0.5 :: Mbit/s :: 13 segments. :: Mind the units: µs.
num :: MER of the recording :: 24.1 :: 2 :: dB :: Noise and interpolation. :: First number of the output.
num :: Extra way of the echo :: 3.6 :: 3 :: km :: 12 µs · 300 m/µs. :: Time by speed of light.
num :: Longest echo for 126 µs :: 37.8 :: 0.5 :: km :: 126 · 0.3. :: Longer echoes disturb.
mc :: Why can all ISDB-T transmitters of a network use the same channel? :: Their signals arrive like echoes, and the guard interval takes them if the times fit :: They send at different hours :: The antennas are small :: This is not possible :: Single frequency network.
mc :: What is "one seg"? :: The middle segment with a robust modulation, for phones :: One second of TV :: One antenna :: The first program :: 1 of 13 segments.
""", fixes="""
The MER is negative or about 0 :: The guard interval is still there, or the channel is not corrected.
The MER is about 10 dB :: One value for all carriers is too simple: use interp1.
"tv.iq" is not found :: Run `python3 make_tv.py` in the same folder.
""", sol='u = z(G + 1:end);\nH(n, :) = interp1(k(q), hp(q), k, "linear", "extrap");\nS += sum(abs(D) .^ 2);  E += sum(abs(c - D) .^ 2);', more="With an RTL-SDR stick, record a real ISDB-T channel (it sees 2.4 MHz of 6 MHz), and look at the spectrum in GNU Radio.")

lab(3, "Design a Yagi antenna", tool="NEC (xnec2c or 4nec2)", time="90 min", tested="Tested with nec2c 1.3. 4nec2 is not tested", links=[Z, XN, N4],
goal="Change lengths and distances of four tubes until the antenna fits to 50 Ω, looks forward, and is deaf to the back.",
hand=r"""
The frequency is 98 MHz.
$ \lambda&=\frac{300}{f}
$ VSWR&=\frac{1+|\Gamma|}{1-|\Gamma|},\quad \Gamma=\frac{Z-50}{Z+50}
Compute λ, and the length of a dipole with 0.47 λ. Then the VSWR for Z = 35 Ω (real).""",
steps="""
1. Do the calculation by hand.
2. Open `yagi.nec` with a text editor. Each line GW is one tube: position x, and its ends in y. The second tube has the feed point.
3. Run it: `nec2c -i yagi.nec -o yagi.out`, then `python3 check.py yagi yagi.out`. Or open it in xnec2c or 4nec2, and look at the pattern in 3D.
4. The reflector (tube 1) must be a little longer than the dipole, the directors (3 and 4) shorter.
5. Change **one** value at a time, and write a table: value, impedance, gain, front to back.
6. The driven tube: its length changes mostly the reactive part (j).
7. The distance to the reflector changes the resistance and the front to back ratio.
8. The rules: VSWR 1.3 or less, 8.5 dBi or more, front to back 20 dB or more.
9. Change FR to `0 21 0 0 88 1`, and look at the VSWR from 88 to 108 MHz. How wide is the antenna?
10. Build it from aluminum tube or wire for receiving, and compare the direction of the strongest signal with a map.""",
checks=r"""
num :: The CODE :: 8537 :: 0 ::  :: VSWR, gain, front to back. :: check.py yagi.
num :: Wavelength :: 3.06 :: 0.5 :: m :: 300/98. :: Speed of light.
num :: Dipole with 0.47 λ :: 1.44 :: 1 :: m :: This is the length in our solution. :: 0.47 · 3.06.
num :: VSWR for 35 Ω :: 1.43 :: 1 ::  :: 50/35. :: For real values: the larger by the smaller.
num :: 9.25 dBi in dBd :: 7.1 :: 1 :: dBd :: − 2.15. :: A dipole has 2.15 dBi.
mc :: You mount the horizontal Yagi vertically, but the station sends horizontally. What do you receive? :: Much less, often 15 to 20 dB :: The same :: More :: Only stereo :: Polarization must fit.
""", fixes="""
"no input impedance" :: nec2c found an error in the file. Each tube needs an odd number of segments, and all values need spaces between them.
The gain is good, but the VSWR is bad :: First set the distance to the reflector (0.5 to 0.6 m), then the length of the dipole.
""", sol="Reflector 1.568 m at 0, dipole 1.440 m at 0.587, directors 1.336 m at 1.131 and 1.267 m at 2.007 m: 43.6 Ω, VSWR 1.15, 9.25 dBi, front to back 20.9 dB.", more="Put two of them above each other with 2 m of distance. How much gain do you win?")

lab(4, "Coverage of an FM station", tool="SPLAT!", time="90 min", tested="Tested with SPLAT! 1.4.2. Radio Mobile is not tested", links=[Z, SP, RM],
goal="Put a station on a **real mountain**, compute the field strength in five real towns, and see the coverage on the mountains in 3D. Find out what helps more: power, height or another mountain.",
hand=r"""
Transmitter 1 kW, cable loss 1.2 dB, antenna 4.2 dBd.
$ ERP&=P\cdot10^{(G-L)/10}
$ E&=\sqrt{\frac{30\cdot1.64\cdot ERP}{d^2}}
Compute the ERP. Then the field in free space for 1 kW ERP at 10.7 km, in mV/m and in dBµV/m.""",
steps="""
1. Do the calculation by hand.
2. In the folder `splat`: `python3 terra.py map` writes the map: Riverside, San Bernardino and the mountains behind, with heights measured from space.
3. Read `station.qth` (Box Springs Mountain, 30 m high) and `station.lrp` (98 MHz, horizontal, 1000 W ERP).
4. For each town: `splat -t station.qth -r riverside.qth -metric -d .`, then read "Field strength" in `STATION-to-RIVERSIDE.txt`. Do the same for sanbernardino, redlands, yucaipa, crestline.
5. A town needs 66 dBµV/m for good stereo, a rural area 54. Who gets it?
6. The whole map: `python3 terra.py cover station.qth`. SPLAT! computes 1.6 million points, and the page shows them on the mountains. Turn it, and find the shadows.
7. Ten times the power: change the last line of `station.lrp` to 10000. How many dB more does each town get? Does CRESTLINE hear you now?
8. Look why: `python3 terra.py show station.qth crestline.qth`.
9. Double the height: 60 m. Which towns get more, which one almost nothing?
10. Move the station to another mountain: click on the map, take the place of the page, and compute the map again.
11. Do it for a real hill of your province: `README.md` shows how to load its tile.""",
checks=r"""
num :: ERP of the hand example :: 1995 :: 1 :: W :: 1000 · 10^0.3. :: 4.2 − 1.2 = 3 dB.
num :: Field in free space at 10.7 km for 1 kW :: 86.3 :: 0.5 :: dBµV/m :: 20.7 mV/m. :: √49200/10700 V/m.
num :: Field in RIVERSIDE with 1 kW and 30 m :: 84.3 :: 1 :: dBµV/m :: Only 2 dB less than in free space. :: "Field strength at RIVERSIDE".
num :: Towns with 66 dBµV/m or more :: 3 :: 0 ::  :: RIVERSIDE, SANBERNARDINO and REDLANDS. :: Read all five reports.
num :: Gain for ten times the power :: 10 :: 1 :: dB :: The same in every town. :: 10 log 10.
mc :: CRESTLINE gets only 7 dBµV/m, because a mountain stands between. What helps best? :: A better site, or a small second transmitter behind the mountain :: Ten times the power :: A red antenna :: More bass :: Ten times the power gives only 17 dBµV/m.
num :: Field in CRESTLINE with 1 kW from Strawberry Peak (34.2325, 117.2350, 30 m) :: 89.7 :: 1.5 :: dBµV/m :: 83 dB more, without one watt more. :: Change `station.qth`.
""", fixes="""
"No field strength" in the report :: The last line of `station.lrp` (ERP) is missing.
All heights are 0 m :: Run `python3 terra.py map` first, and use `-d .` in the same folder.
SPLAT! does not stop :: Stop it with Ctrl+C, and move the receiver by 0.002°. This happens with a few points.
""", sol="Box Springs, 1 kW, 30 m: RIVERSIDE 84.3, SANBERNARDINO 75.2, REDLANDS 72.0, YUCAIPA 57.6, CRESTLINE 6.8 dBµV/m.\nThe steep side of the San Bernardino Mountains, 1000 m high, stands between the station and Crestline.", more="Compute the field for 90% of the time instead of 50%, and explain the difference.")

lab(5, "Up to the satellite and back", tool="LibreOffice or Excel", time="60 min", tested="Numbers tested with Python", links=[Z, LO],
goal="Aim a dish at a satellite, compute its link with and without rain, and choose the modulation. The result is a sheet that works for each town.",
hand=r"""
Manila: 14.6° N, 121.0° E. The satellite stands at 146° E, so Δ = 25°.
$ \cos\gamma&=\cos\varphi\cos\Delta
$ \tan El&=\frac{\cos\gamma-0.1513}{\sin\gamma}
$ Az&=180^\circ-\arctan\frac{\tan\Delta}{\sin\varphi}
Compute elevation and azimuth.""",
steps="""
1. Do the calculation by hand.
2. Make a sheet with inputs (place, satellite, dish, frequency, EIRP) at the top, and all results below. RADIANS() and DEGREES() help.
3. Distance: d = 42,164 km · √(1 + 0.02288 − 0.3025 cos γ).
4. Free-space loss at 12.5 GHz.
5. Gain of a dish with 1.8 m and an efficiency of 65%.
6. EIRP 50 dBW, noise temperature 120 K (20.8 dBK), bandwidth 27.5 MHz: C/N = EIRP + G − T − L + 228.6 − 10 log B.
7. Rain takes 8 dB, and raises the noise by 2 dB. New C/N?
8. DVB-S2 needs about 1 dB (QPSK 1/2), 6.6 dB (8PSK 2/3), 11 dB (16APSK 3/4), 13 dB (16APSK 5/6). Which one is the fastest that still has 2 dB of reserve in the rain?
9. Copy the sheet for Baguio, Cebu and Davao. Who needs the largest elevation?
10. Look at a real dish near you with a compass app: is your formula right?""",
checks=r"""
num :: Elevation :: 56.5 :: 1 :: degrees :: cos γ = 0.877. :: High in the sky: little rain on the way.
num :: Azimuth :: 118.4 :: 1 :: degrees :: To the south-east. :: arctan(0.4663/0.2521) = 61.6°.
num :: Distance :: 36698 :: 0.5 :: km :: A little more than 35,786 km. :: Use cos γ.
num :: Free-space loss :: 205.7 :: 0.2 :: dB :: 92.45 + 91.3 + 21.9. :: km and GHz.
num :: C/N in dry weather :: 23.3 :: 1.5 :: dB :: 50 + 45.6 − 20.8 − 205.7 + 228.6 − 74.4. :: G = 45.6 dB.
num :: C/N in rain :: 13.3 :: 2.5 :: dB :: 10 dB less. :: 8 + 2.
mc :: Which one is the fastest that still has 2 dB of reserve in this rain? :: 16APSK 3/4 :: 16APSK 5/6 :: 8PSK 2/3 :: QPSK 1/2 :: 13.3 − 11 = 2.3 dB. 16APSK 5/6 has only 0.3 dB.
""", fixes="""
The angles are nonsense :: Excel uses radians: SIN(RADIANS(14.6)).
The azimuth is on the wrong side :: The satellite is in the east of Manila, so the azimuth is below 180°.
""", sol="γ = 28.7°, El 56.5°, Az 118.4°, d = 36,698 km, L = 205.7 dB, G = 45.6 dBi, C/N 23.3 dB dry and 13.3 dB in rain.", more="Add the days in March and October when the sun stands behind the satellite. How long is the interruption?")

lab(6, "Three programs in one stream", tool="FFmpeg, VLC", time="75 min", tested="Tested with FFmpeg 6.1. VLC is not tested here", links=[Z, FF, VL],
goal="Build a multiplex as for a cable head-end: two TV programs and one radio program, with names, numbers and a constant bit rate.",
hand=r"""
A cable channel with 6 MHz, 5.274 MBd, 256-QAM and Reed-Solomon 188/204.
$ R=5.274\cdot8\cdot\frac{188}{204}
Compute the bit rate. How many HD programs with 6 Mbit/s fit, if 5% are for tables?""",
steps="""
1. Do the calculation by hand.
2. Choose two short videos of your own, take the film of the Broadcast Production labs (`footage/bunny.mp4`), or let FFmpeg make pictures: `-f lavfi -i testsrc2=size=1280x720:rate=30:duration=20` and tones `-f lavfi -i sine=440:sample_rate=48000:duration=20`.
3. The order: 101 "Campus News" and 102 "Campus Sport" (video and sound), 103 "Campus Radio" (sound only).
4. H.264 with 2.8 Mbit/s, key frame every 2 s, AAC 128 kbit/s.
5. Programs: `-program program_num=101:title="Campus News":st=0:st=1`, and the same for the others. `st` is the number of the output stream.
6. Constant rate: `-muxrate 8M -pcr_period 40 -f mpegts mux.ts`.
7. `python3 check.py ts mux.ts`. Read the list of PIDs: which one is 0, which one 17, which one 8191?
8. Open the file in VLC, menu Playback, Program: change between the three.
9. Send it to many receivers: `ffmpeg -re -i mux.ts -map 0 -c copy -f mpegts "udp://239.1.1.1:1234?ttl=1"`. What is special about the address 239.1.1.1?
10. A cascade of 10 amplifiers, each with C/N = 60 dB: compute the C/N at the end.""",
checks=r"""
num :: The CODE :: 6074 :: 0 ::  :: Services, names, rate and clock. :: check.py ts.
num :: Bit rate of the cable channel :: 38.9 :: 0.5 :: Mbit/s :: 256-QAM has 8 bits. :: 42.2 · 0.9216.
num :: HD programs that fit :: 6 :: 0 ::  :: 36.9/6 = 6.2. :: Round down.
num :: PID of the stuffing packets :: 8191 :: 0 ::  :: They keep the rate constant. :: The largest possible number.
num :: C/N after 10 equal amplifiers with 60 dB :: 50 :: 0 :: dB :: 60 − 10 log 10. :: The noise adds.
mc :: Why does IPTV use multicast for live channels? :: Each channel goes only once over the network, however many people watch :: It is louder :: It needs no switch :: It is free :: IGMP: the switch copies it where it is wanted.
""", fixes="""
"service 101 is missing" :: The option -program stands before the output file, and needs the numbers of the **output** streams.
"must have a constant rate" :: `-muxrate 8M`. The programs together must be smaller than this.
""", sol='ffmpeg -f lavfi -i testsrc2=size=1280x720:rate=30:duration=20 -f lavfi -i testsrc=size=1280x720:rate=30:duration=20 -f lavfi -i sine=440:sample_rate=48000:duration=20 -f lavfi -i sine=880:sample_rate=48000:duration=20 -f lavfi -i sine=220:sample_rate=48000:duration=20 -map 0:v -map 2:a -map 1:v -map 3:a -map 4:a -c:v libx264 -preset veryfast -pix_fmt yuv420p -g 60 -b:v 2.8M -maxrate 2.8M -bufsize 2.8M -c:a aac -b:a 128k -program program_num=101:title="Campus News":st=0:st=1 -program program_num=102:title="Campus Sport":st=2:st=3 -program program_num=103:title="Campus Radio":st=4 -muxrate 8M -pcr_period 40 -f mpegts mux.ts', more="Look at the tables PAT, PMT and SDT with TSDuck (`tsanalyze mux.ts`).")

lab(7, "A stream for bad and good internet", tool="FFmpeg, VLC", time="75 min", tested="Tested with FFmpeg 6.1", links=[Z, FF, VL],
goal="Make an HLS stream with three qualities, so that a phone on the bus and a TV at home both get a picture without stops.",
hand=r"""
2,000 people listen to a web radio with 96 kbit/s for 3 hours.
$ R&=n\cdot r
$ V&=\frac{R\,t}{8}
Compute the rate at the server, and the data volume in GB.""",
steps="""
1. Do the calculation by hand.
2. Take a video with 20 s or more: your own, or `footage/bunny.mp4` from the zip of the Broadcast Production labs. A real film shows you what each rate does to grass and hair.
3. Three versions: 426 × 240 (at most 0.6 Mbit/s in the playlist), 640 × 360 (1.2), 1280 × 720 (3.2). Use `-filter_complex` with `split` and `scale`.
4. The pieces have 4 seconds, and begin at the same time in all versions: `-g 120 -keyint_min 120 -sc_threshold 0`. Why?
5. `-f hls -hls_time 4 -hls_playlist_type vod -master_pl_name master.m3u8 -var_stream_map "v:0,a:0 v:1,a:1 v:2,a:2" v%v.m3u8`.
6. Open `master.m3u8` and `v0.m3u8` with a text editor, and explain each line.
7. `python3 check.py hls master.m3u8`.
8. Start a web server: `python3 -m http.server 8000`, and open `http://localhost:8000/master.m3u8` in VLC, or on your phone in the same Wi-Fi.
9. How large is the delay of a live stream with this? Count: 3 pieces in the player, 1 in the encoder.
10. Compare with DAB+, DRM and FM: which one works after a typhoon without internet?""",
checks=r"""
num :: The CODE :: 2395 :: 0 ::  :: Sizes, rates and pieces. :: check.py hls.
num :: Rate at the server :: 192 :: 0.5 :: Mbit/s :: 2,000 · 96 kbit/s. :: Each listener gets his own copy.
num :: Data volume of the 3 hours :: 259 :: 1 :: GB :: 24 MB/s · 10,800 s. :: Divide by 8.
num :: Frames in a piece of 4 s at 30 frames each second :: 120 :: 0 ::  :: This is the value for -g. :: 4 · 30.
num :: Delay with 4 pieces :: 16 :: 0 :: s :: 4 · 4 s. Shorter pieces make it smaller. :: Step 9.
mc :: The player changes from 720p to 360p in the middle of a film. When can it do this without a gap? :: At the start of a piece, because each piece starts with a key frame :: At each frame :: Only at the end :: Never :: That is why the pieces must fit.
""", fixes="""
"the pieces do not begin at the same time" :: The encoder makes key frames at changes of the scene. Use `-sc_threshold 0`.
"the playlist promises less" :: Set maxrate and bufsize for each version.
""", sol='ffmpeg -i film.mp4 -filter_complex "[0:v]split=3[a][b][c];[a]scale=426:240[v0];[b]scale=640:360[v1];[c]scale=1280:720[v2]" -map "[v0]" -map 0:a -map "[v1]" -map 0:a -map "[v2]" -map 0:a -c:v libx264 -preset veryfast -pix_fmt yuv420p -g 120 -keyint_min 120 -sc_threshold 0 -b:v:0 350k -maxrate:v:0 380k -bufsize:v:0 700k -b:v:1 800k -maxrate:v:1 860k -bufsize:v:1 1600k -b:v:2 2500k -maxrate:v:2 2700k -bufsize:v:2 5000k -c:a aac -b:a 96k -f hls -hls_time 4 -hls_playlist_type vod -master_pl_name master.m3u8 -var_stream_map "v:0,a:0 v:1,a:1 v:2,a:2" v%v.m3u8', more="Set up Icecast on your computer, and send your own web radio inside your home network.")

lab(8, "Read the diary of a transmitter", tool="LibreOffice or Excel", time="60 min", tested="Numbers tested with Python", links=[Z, LO],
goal="A log with 2,880 hours tells a story: water in the antenna line, and a fan that dies. Find both before the station goes silent.",
hand=r"""
Forward 3,000 W, reflected 120 W.
$ |\Gamma|&=\sqrt{\frac{P_r}{P_f}}
$ r&=\frac{\sqrt{30\cdot1.64\cdot ERP}}{28}
Compute the VSWR. Then the safe distance for the public with 3 kW ERP (28 V/m at FM frequencies, ICNIRP).""",
steps="""
1. Do the calculation by hand.
2. Open `site_log.csv`: hour, day, forward and reflected power, temperature of the heat sink, rain.
3. How many hours was the station off (forward = 0)? Compute the availability in %.
4. New column VSWR (only if the station is on). Draw it over the time.
5. Compute the mean of the first 30 days: this is the healthy value.
6. When is the VSWR above 1.5 for the first time? What was the weather on this day?
7. Look at the dry days at the end: is the line healthy again? What does this tell you about the water?
8. Draw the temperature. On which day does it begin to rise? What is the reason if the power is the same?
9. Write alarm limits for VSWR and temperature that would have warned a week before.
10. Write the work order: what is repaired first, with which tools, and how do you make the tower safe (transmitter off, lock and tag, harness, no lightning)?""",
checks=r"""
num :: VSWR of the hand example :: 1.5 :: 1 ::  :: |Γ| = 0.2. :: 1.2/0.8.
num :: Safe distance for 3 kW ERP :: 13.7 :: 1.5 :: m :: √147,600/28. In the main beam. :: Worst case, without reflection.
num :: Hours off air :: 22 :: 0 :: h :: COUNTIF(forward; 0). :: Column C.
num :: Availability :: 99.24 :: 0.05 :: % :: 2,858/2,880. :: Good stations have 99.9%.
num :: Healthy VSWR (mean of the days 1 to 30) :: 1.153 :: 0.5 ::  :: Γ about 0.071. :: Without the hours off air.
num :: First day with a VSWR above 1.5 :: 89 :: 0 ::  :: A rainy day. :: Filter the column.
num :: Day on which the temperature begins to rise :: 85 :: 1.2 ::  :: From 51 °C to 64 °C in four days: the fan. :: Mean for each day.
mc :: The VSWR is high on rainy days and lower on dry days, but each time a little worse. What is it? :: Water in a connector or in the cable, and corrosion :: A broken microphone :: Too much power :: The temperature sensor :: Open it, dry it, seal it, or change it.
""", fixes="""
#DIV/0! :: The station is off in this hour. Use IF(C2=0;"";…).
""", sol="Off: 22 h, availability 99.24%. Healthy VSWR 1.15. Above 1.5 for the first time on day 89 (rain), up to 1.81 on day 112. On dry days at the end still 1.32. The fan fails on day 85.", more="Send an alarm by e-mail or SMS from an ESP32 that reads the two detectors of the directional coupler.")

lab(9, "Final project: a radio station for the valley", m=8, project=True, tool="SPLAT!, NEC, GNU Radio", time="8 to 12 hours", tested="Tested with SPLAT! 1.4.2, nec2c 1.3 and GNU Radio 3.10.9", links=[Z, SP, XN, GR],
goal="""The university gets a license for 98.0 MHz with at most 3 kW ERP. Four sites are for rent. Find the right one, design the way from the studio to the antenna, and prove that five towns can hear you.

| Site | Place | Rent for a month
| S1 | Box Springs Mountain, 33.9617, 117.2802 | ₱40,000
| S2 | Strawberry Peak, 34.2325, 117.2350 | ₱90,000
| S3 | Snow Summit, 34.2229, 116.8929 | ₱75,000
| S4 | Crafton Hills, 34.0337, 117.0920 | ₱35,000

The mountains and towns are real, only the rents are invented. Needed field: 66 dBµV/m in RIVERSIDE, SANBERNARDINO, REDLANDS, CRESTLINE and HESPERIA. The antenna may be 60 m high at most.""",
hand=r"""
The transmitter has 1.5 kW. The cable has 80 m with 0.7 dB for 100 m, and 0.3 dB for connectors and filter.
$ ERP=P\cdot10^{(G-L)/10}
Compute the loss. Which antenna gain (dBd) do you need for 3 kW ERP?""",
steps="""
1. Do the calculation by hand.
2. Lab 4 has all files. For each site, write `station.qth`, and 3000 W into `station.lrp`.
3. Compute all five towns for all four sites. Make a table with 20 numbers.
4. Choose the site. Put the five reports into one folder, and run `python3 check.py station folder`.
5. How low can the antenna be? How small can the power be? Give each town at least 0.5 dB of reserve. Then answer: is the license for 3 kW needed at all?
6. Show the coverage in 3D: `python3 terra.py cover station.qth`. The town YUCAIPA lies in a shadow. Plan a small second transmitter at S4 for it.
7. **Antenna:** design one bay (a dipole, or a Yagi if one direction is enough) with NEC, and stack it for the gain you need.
8. **Studio link:** the studio is in REDLANDS. Plan a link to the site at 950 MHz or 7 GHz: distance, Fresnel zone, level, margin.
9. **Signal:** use your stereo flowgraph from Lab 1 with real music, and check the deviation with the limiter.
10. **Site:** power supply with generator and UPS, air conditioner, lightning protection and earth (below 5 Ω), fence with the safe distance from Lab 8, lamp on the tower.
11. **Money:** investment, and the cost of one month: rent, electricity (transmitter with 65% efficiency, 24 hours), people.
12. **Papers:** list the permits (NTC, CAAP for the height, local government), with the present rules and the date.
13. Report with ten pages, one drawing of the whole chain with all levels, and a test plan for the first day on air.""",
checks=r"""
num :: The CODE :: 9713 :: 0 ::  :: Site, height, power and five towns. :: check.py station.
num :: Loss of cable, connectors and filter :: 0.86 :: 1 :: dB :: 0.56 + 0.3. :: 80 m of 100 m.
num :: Antenna gain for 3 kW ERP :: 3.87 :: 1.5 :: dBd :: 3.01 + 0.86. :: 3 kW/1.5 kW = 3 dB.
num :: Power from the grid with an efficiency of 65% :: 2.31 :: 1 :: kW :: 1.5/0.65. :: Without the air conditioner.
num :: Number of the right site (1 to 4) :: 2 :: 0 ::  :: It stands on the edge: it sees the valley in the south and the desert in the north. S3 is 600 m higher, but behind the edge. :: Table with 20 numbers.
mc :: The most expensive site needs the least power. How do you decide? :: Compare the cost of ten years: rent, electricity, transmitters, and who can hear you :: Always the cheapest rent :: Always the highest site :: By the view :: Life cycle cost.
num :: Smallest ERP at the right site (60 m) that still gives RIVERSIDE 66 dBµV/m :: 102 :: 6 :: W :: 80.7 − 66 = 14.7 dB less than 3 kW. :: 3000/10^(1.47).
num :: Smallest ERP of a second transmitter at S4 (30 m) for 66 dBµV/m in YUCAIPA :: 56 :: 7 :: W :: 1 kW gives 78.5 dBµV/m. :: 12.5 dB less than 1 kW.
""", fixes="""
"the site is not one of the four" :: Copy the numbers of the table. SPLAT! counts the longitude to the west, so they have no minus sign.
"no report STATION-to-…" :: The name in the first line of `station.qth` must be STATION.
RIVERSIDE is suddenly weak :: With a low antenna, the top of the mountain itself is in the way. Go higher than 20 m.
""", sol="S2, 60 m, 3 kW: RIVERSIDE 80.7, SANBERNARDINO 87.8, REDLANDS 85.2, CRESTLINE 94.7, HESPERIA 84.2 dBµV/m.\nWith 25 m it still works, with 18 m RIVERSIDE has only 58.9. S1 does not reach Crestline and Hesperia, S3 not Riverside and San Bernardino, S4 none of the five.", more="Add a small second transmitter for a valley without reception, on the same frequency, and plan the delay between both.")
if __name__ == "__main__": write("btx", SETUP); pack("btx", shared={"splat": "terra"})
