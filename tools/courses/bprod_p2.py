from bprod_core import *

c.module(5, "Production switching and editing", "Switching & editing", "Open course notes on television production; SMPTE timecode overview", r"""
Use cuts, dissolves, wipes and keys
Explain the parts of a production switcher
Compute with timecode, also drop-frame
Plan a rundown and edit a non-linear project
""", r"""
Frames from a timecode :: F=(3600h+60m+s)\times30+f
Dropped frame numbers :: d=2\left(m-\left\lfloor\frac{m}{10}\right\rfloor\right)
Time shift of non-drop code :: \Delta=3.6\ \text{s per hour}
Dissolve :: \text{out}=(1-k)A+kB
Frames in a transition :: n=t\times f_{frame}
Back time :: t_{start}=t_{end}-t_{length}
Storage for a project :: S=\frac{R\,t}{8}
Render time :: t_r=\frac{\text{frames}}{\text{frames per second of the renderer}}
""", r"""
# 5.1 The production switcher
The **vision mixer** or **production switcher** chooses what goes on air.
!switcher | Main parts of a production switcher. | 600
| Part | Job
| **Program bus (PGM)** | the source on air now
| **Preview bus (PST)** | the next source
| **Take / Auto / T-bar** | cut, timed transition, transition by hand
| **M/E (mix/effects) bank** | makes one combined picture; large switchers have several
| Keyer | puts one picture over another
| **Downstream keyer (DSK)** | logo and titles, after all other effects
| Aux bus | any source to a monitor or recorder
The change from one picture to the next is a **transition**:
| Transition | Effect
| **Cut** | at once; most used
| **Dissolve (mix)** | one picture melts into the next; time passes
| **Wipe** | an edge moves across
| Fade | to or from black
| DVE move | the picture flies or shrinks
@Dissolve
where: A,\ B = the two pictures ; k = 0 to 1

# 5.2 Keying
- **Luma key:** the brightness decides what is transparent.
- **Chroma key:** a color decides, mostly **green** (digital cameras see green best) or blue. Light the screen evenly, keep people 2 m or more away from it, and avoid green clothes.
- **Linear key:** a separate key signal (alpha) from the graphics computer.

# 5.3 Synchronization
All sources must start their frames at the same moment. A **sync generator** sends a reference to all devices (**genlock**): black burst or tri-level sync. A **frame synchronizer** stores a frame to align a source from outside. In IP studios, **PTP** (IEEE 1588) gives the common time.
**Lip sync:** sound may be about 45 ms early to 125 ms late before most people notice; aim for much less.

# 5.4 Timecode
SMPTE timecode writes **hours:minutes:seconds:frames** for each frame.
@Frames from a timecode
where: h, m, s, f = hours, minutes, seconds and frames, at 30 frames for each second of code
Color NTSC runs at 29.97 frames per second, not 30. **Non-drop** code therefore falls behind the clock:
@Time shift of non-drop code
**Drop-frame** code (written with ;) skips the numbers 00 and 01 at each minute, but not at minutes 00, 10, 20, 30, 40 and 50. No picture is lost.
@Dropped frame numbers
where: m = full minutes since the start
ex: one hour in drop-frame
$ d&=2(60-6)=108
$ F&=108\,000-108=107\,892
ans: 107,892 frames; divided by 29.97 this is 3600 s

# 5.5 The live show
| Person | Job
| **Producer** | content and budget
| **Director** | calls the shots
| **Technical director (TD)** | works the switcher
| Floor manager | signals in the studio
| Audio engineer | sound mix
| Camera operators, graphics, prompter | as named
| Broadcast engineer | keeps all systems working
A **rundown** lists each item with its length.
@Back time
where: t_{end} = when the item must end

# 5.6 Non-linear editing (NLE)
1. **Ingest** the material and log it.
2. **Offline** edit with small **proxy** files.
3. **Conform** to the original quality (online).
4. Color grading, sound mix, titles.
5. Export and quality check.
@Storage for a project
where: R = bit rate (bits per second) ; t = seconds ; S = bytes
@Frames in a transition
@Render time
Good cuts: cut on action, keep the **180° rule** (the camera stays on one side of the action line), avoid **jump cuts**, use cutaways. A **J-cut** starts the new sound before the picture; in an **L-cut** the old sound goes on.

tip: Key ideas
- Preview, then take.
- Drop-frame drops numbers, not pictures.
- Genlock keeps all sources together.
- Edit with proxies, finish with originals.

trap:
- Green clothes in front of a green screen.
- Drop-frame numbers skipped in minute 10.
- 30 used in place of 29.97 for real time.
- Crossing the 180° line.
""", r"""
Which bus of a switcher is on air now? :: Program :: Preview :: Aux :: Intercom :: PGM.
What does the preview bus show? :: The next source :: The last source :: The transmitter output :: The audio level :: It is checked before the take.
Which transition is used most? :: Cut :: Wipe :: Fade to black :: Page turn :: Instant.
Which key uses a color to decide what is transparent? :: Chroma key :: Luma key :: Linear key :: DSK :: Mostly green.
Why is green used for chroma key? :: Digital cameras have the cleanest green signal :: Skin is green :: It is cheaper paint :: It is darker than black :: More green pixels, low noise.
What does a downstream keyer add? :: Logo and titles after all effects :: Reverb :: Color correction only :: Timecode :: The last layer.
What does genlock do? :: It lines up the frames of all sources :: It locks the doors :: It records sound :: It drops frames :: A common reference.
In drop-frame timecode, what is dropped? :: Frame numbers :: Pictures :: Sound :: Seconds :: No picture is lost.
Who operates the production switcher? :: Technical director :: Producer :: Floor manager :: Make-up artist :: TD.
Who gives hand signals to the presenter in the studio? :: Floor manager :: Audio engineer :: Editor :: Transmitter engineer :: In contact with the control room.
What is a proxy file? :: A small copy for quick editing :: A backup server :: The final master :: An audio plug-in :: Later replaced by the original.
The 180° rule keeps :: the direction of the action the same between shots :: the light at 180 lux :: the sound in phase :: the camera level :: Stay on one side of the line.
In a J-cut, :: the new sound starts before the new picture :: the picture starts first :: both cut together :: there is no sound :: The shape looks like a J on the timeline.
What does a frame synchronizer do? :: It aligns a source that has its own timing :: It raises the frame rate :: It prints frames :: It drops ads :: For feeds from outside.
Which drop-frame minute drops no numbers? :: Minute 20 :: Minute 21 :: Minute 5 :: Minute 59 :: Each tenth minute.
""")
tc = lambda F: f"{F//108000:02d}:{F//1800%60:02d}:{F//30%60:02d}:{F%30:02d}"
@c.t(5)
def tcf(r):
    h, m, s, f = r.choice([0, 0, 1]), r.randint(0, 59), r.randint(0, 59), r.randint(0, 29); v = (3600 * h + 60 * m + s) * 30 + f; t = f"{h:02d}:{m:02d}:{s:02d}:{f:02d}"; k = r.random() < .5; w = [v + 30, v - f if f else v + 60, (3600 * h + 60 * m + s) * 25 + f]; return I(r"How many frames have passed at the non-drop timecode ‹t› (30 frames per second of code)?", v, w, "frames", r"(3600·‹h› + 60·‹m› + ‹s›) × 30 + ‹f› = ‹ANS›.") if k else Mc(r"Which non-drop timecode (30 fps) is frame number ‹cm(v)›, counted from 00:00:00:00?", [t, tc(v + 30), tc(v + 300), tc(max(0, v - 900) if v > 900 else v + 900)], r"‹cm(v)› ÷ 30 = ‹v//30› s and ‹f› frames. ‹v//30› s is ‹h› h ‹m› min ‹s› s.")
@c.t(5)
def tca(r):
    a, l = r.randint(300, 60000), r.randint(200, 20000); k = r.random() < .5; x, y = tc(a), tc(l); v = a + l; z = tc(v); return Mc(r"A clip starts at ‹x› and is ‹y› long (non-drop, 30 fps). At which timecode does the next clip start?", [z, tc(v + 1), tc(v + 30), tc(v + 1800)], r"Add frames first, with 30 frames = 1 s: ‹z›.") if k else Mc(r"A clip starts at ‹x› and the next one at ‹z› (non-drop, 30 fps). How long is the clip?", [y, tc(l + 1), tc(l + 30), tc(l + 1800)], r"Subtract, and borrow 30 frames for one second: ‹y›.")
@c.t(5)
def dropn(r):
    m = r.choice([5, 9, 10, 12, 20, 25, 30, 45, 60, 90, 120]); v = 2 * (m - m // 10); return I(r"How many frame numbers are skipped in ‹m› minutes of drop-frame timecode, counted from 00:00:00;00?", v, [2 * m, m - m // 10, 2 * (m // 10) + v * 2], "", r"2 × (‹m› − ‹m//10›) = ‹ANS›. The numbers are kept at each tenth minute.")
@c.t(5)
def drift(r):
    m = r.choice([5, 10, 15, 20, 30, 45, 60, 90, 120]); v = m * 60 * (1 - 29.97 / 30); return N(r"A tape has non-drop timecode at 29.97 frames per second. By how much is the code behind the clock after ‹m› minutes?", v, [v * 2, m * .03, v / 2, m / 10], "s", r"The code loses 3.6 s in each hour. \(3.6\left(\frac{‹m›}{60}\right)=\)‹ANS›.")
@c.t(5)
def dis(r):
    a, b, k = r.choice([20, 40, 60, 80, 90, 100]), r.choice([10, 30, 50, 70]), r.choice([.1, .2, .25, .3, .4, .6, .75, .8]); return N(r"A dissolve goes from picture A to picture B. A pixel is ‹a›% in A and ‹b›% in B. Find its level when k = ‹k›.", (1 - k) * a + k * b, [k * a + (1 - k) * b, (a + b) / 2, k * b, (1 - k) * a], r"\%", r"\((1-‹k›)(‹a›)+‹k›(‹b›)=\)‹ANS›.")
@c.t(5)
def bkt(r):
    h, e = r.choice([18, 19, 20, 21]), r.choice([0, 30]); a = [r.randint(1, 5) * 60 + r.choice([0, 15, 30, 45]) for _ in range(3)]; t = h * 3600 + e * 60 - sum(a); f = lambda t: f"{t//3600:02d}:{t//60%60:02d}:{t%60:02d}"; g = lambda t: f"{t//60}:{t%60:02d}"; A, B, C_ = map(g, a); E_ = f(h * 3600 + e * 60); return Mc(r"The last three items of a show are ‹A›, ‹B› and ‹C_› long (min:s). The show must end at ‹E_›. When must the first of them start?", [f(t), f(t + 60), f(t - 60), f(t + 30)], r"Together they take ‹g(sum(a))›. ‹E_› − ‹g(sum(a))› = ‹f(t)›.")
@c.t(5)
def stg(r):
    R, t = r.choice([25, 50, 100, 145, 220, 330]), r.choice([10, 20, 30, 45, 60, 90, 120]); v = R * 1e6 * t * 60 / 8 / 1e9; return N(r"How much storage does ‹t› minutes of ‹R› Mbps video need?", v, [v * 8, v / 8, v / 2, v * 2], "GB", r"\(\frac{(‹R›\times10^6)(‹t*60›)}{8}=\)‹ANS›.")
@c.t(5)
def rnd(r):
    t, f, s = r.choice([2, 5, 10, 22, 30, 45]), r.choice([24, 25, 30, 60]), r.choice([8, 12, 15, 40, 90, 120]); v = t * 60 * f / s / 60; return N(r"An edited program is ‹t› minutes long at ‹f› frames per second. The computer renders ‹s› frames each second. Find the render time.", v, [t * s / f if s != f else t * 2, v * 2, v / 2, t], "min", r"\(‹t*60›(‹f›)=‹t*60*f›\) frames. \(\frac{‹t*60*f›}{‹s›(60)}=\)‹ANS›.")
c.cases(5, "Which tool or term fits: {}?", {"Chroma key": "the weather map behind the presenter", "Downstream keyer": "the station logo over all pictures", "Frame synchronizer": "a satellite feed that is not in time with the studio", "Dissolve": "a slow change that shows that time has passed", "Cutaway": "a short shot of the crowd to hide a jump in an interview"}, "The answer is: {k}.")

c.module(6, "Digital formats, compression and storage", "Formats & storage", "Open course notes on digital audio and video; ITU-R BS.1770 and EBU R 128 overviews", r"""
Compute audio and video data rates
Explain intra-frame and inter-frame compression
Choose codecs and containers for each step
Plan storage, transfer and archive
""", r"""
PCM audio bit rate :: R=f_s\,b\,n
Dynamic range of digital audio :: DR=6.02b+1.76\ \text{dB}
SDI bit rate :: R=N_{samples/line}\,N_{lines}\,f_{frame}\cdot2\cdot10
Recording time :: t=\frac{8\,C}{R}
Transfer time :: t=\frac{8\,S}{R_{net}\,\eta}
Usable capacity of RAID 5 and 6 :: C=(n-p)\,C_{disk}
Average bits of a GOP :: \bar B=\frac{B_I+n_PB_P+n_BB_B}{n}
Loudness correction :: G=L_{target}-L_{measured}
Bits per pixel after coding :: bpp=\frac{R}{W\,H\,f}
""", r"""
# 6.1 Digital audio
@PCM audio bit rate
where: f_s = sampling rate: **48 kHz** for video, 44.1 kHz for CD ; b = bits per sample, 16 or 24 ; n = channels
@Dynamic range of digital audio
**AES3** carries two channels on one cable. **MADI** carries up to 64. Audio over IP: Dante, AES67.
| Codec | Usual rate for stereo
| MP3 | 128 to 320 kbps
| AAC | 96 to 256 kbps
| HE-AAC | 32 to 64 kbps, used in ISDB-T
| Dolby Digital (AC-3) 5.1 | 384 to 448 kbps

# 6.2 Uncompressed video: SDI
| Interface | Rate | Carries
| SD-SDI | 270 Mbps | 480i, 576i
| **HD-SDI** | 1.485 Gbps | 720p, 1080i
| **3G-SDI** | 2.97 Gbps | 1080p60
| 12G-SDI | 11.88 Gbps | 2160p60
@SDI bit rate
where: N_{samples/line} = total luma samples in a line, blanking included (2200 for 1080-line video at 30 or 60 Hz) ; N_{lines} = total lines (1125) ; 2 = one color sample for each luma sample ; 10 = bits
SDI also carries 16 channels of audio and timecode. New stations use **SMPTE ST 2110**: video, audio and data as separate IP streams.

# 6.3 How compression works
1. **Prediction** finds what is already known: from the same frame or from other frames with **motion vectors**.
2. A **transform** (DCT) changes blocks of pixels into frequencies.
3. **Quantization** throws away fine detail. This is the lossy step.
4. **Entropy coding** packs the numbers.
| Frame | Uses | Size
| **I** | only itself | largest
| **P** | an earlier frame | medium
| **B** | earlier and later frames | smallest
!gop | A group of pictures with 12 frames. | 600
A **GOP** goes from one I frame to the next.
@Average bits of a GOP
where: B_I,\ B_P,\ B_B = bits of each frame type ; n_P,\ n_B = how many of them ; n = all frames in the GOP
Long GOP: small files, but harder to edit, and errors last longer. **All-intra:** large files, easy to edit.
| Codec | Use
| MPEG-2 | old DTV and DVD
| **H.264 / AVC** | DTV, cameras, web
| **H.265 / HEVC** | UHD; about half the rate of H.264
| ProRes, DNxHR, XAVC-I | editing
| AV1, VVC | streaming, new
@Bits per pixel after coding
A **container** (MXF, MP4, MOV, TS) holds video, audio and metadata; the **codec** is how they are coded. **MXF** is usual in stations.
**Generation loss:** each new lossy encoding adds errors.

# 6.4 Loudness
Ads must not be louder than the program. Loudness is measured in **LUFS (LKFS)** by ITU-R BS.1770.
| Rule | Target
| EBU R 128 (Europe) | −23 LUFS
| ATSC A/85 (USA) | −24 LKFS
| Music and video streaming | about −14 LUFS
@Loudness correction
where: G = change of gain in dB

# 6.5 Storage
@Recording time
where: C = capacity in bytes ; R = bits per second
@Transfer time
where: S = file size in bytes ; R_{net} = speed of the network ; \eta = part that is really used, 0.6 to 0.9
| RAID | Protects against
| 0 | nothing; only fast
| 1 | mirror: one disk
| **5** | one disk (one disk of parity)
| **6** | two disks
@Usable capacity of RAID 5 and 6
where: n = disks ; p = 1 for RAID 5, 2 for RAID 6
RAID is **not a backup**. The **3-2-1 rule**: three copies, on two kinds of media, one of them in another place. **LTO tape** is cheap and lasts long for archives. A **MAM** (media asset management) system finds material by its **metadata**.
ex: one day of a channel
50 Mbps, 24 hours.
$ S&=\frac{(50\times10^6)(86\,400)}{8}=5.4\times10^{11}\ \text{bytes}
ans: 540 GB for each day

tip: Key ideas
- 48 kHz × 24 bits × 2 = 2.304 Mbps.
- I large, P medium, B small.
- Codec ≠ container.
- RAID is not a backup.

trap:
- MB and Mb mixed up.
- Lossy files coded again and again.
- Peak level taken for loudness.
- One copy of the archive.
""", r"""
Which sampling rate is standard for audio with video? :: 48 kHz :: 44.1 kHz :: 8 kHz :: 22 kHz :: Professional video.
Which frame type can be decoded alone? :: I :: P :: B :: None :: Intra.
Which frame type is usually the smallest? :: B :: I :: P :: All are equal :: Uses frames before and after.
Which step of video compression really loses information? :: Quantization :: Entropy coding :: Motion search :: Transform :: Fine detail is removed.
What is MXF? :: A container for professional media :: A codec :: A microphone :: A tape :: Material Exchange Format.
HD-SDI has a rate of :: 1.485 Gbps :: 270 Mbps :: 11.88 Gbps :: 100 Mbps :: 3G is double.
Which codec needs about half the rate of H.264? :: H.265 :: MPEG-2 :: MJPEG :: PCM :: HEVC.
What does RAID 6 survive? :: Two failed disks :: No failed disk :: All disks failing :: A fire in the building :: Two parity disks.
Loudness of programs is measured in :: LUFS :: volts :: lux :: IRE :: ITU-R BS.1770.
Why is a long-GOP file harder to edit? :: Many frames depend on others :: It has no sound :: It is uncompressed :: It has no metadata :: The editor must decode a whole group.
What does the 3-2-1 rule say? :: Three copies, two kinds of media, one off-site :: Three editors, two cameras, one director :: Three disks for two shows :: Three lights :: For safe archives.
SMPTE ST 2110 is about :: professional media over IP networks :: film projectors :: AM radio :: wall thickness :: Separate streams.
What is generation loss? :: Errors that grow with each new lossy encoding :: A power failure :: Loss of old viewers :: Cable loss :: Keep the original.
What does MAM software do? :: It organizes media with metadata :: It mixes sound :: It cools servers :: It sends satellite signals :: Media asset management.
Which is best for a cheap long-term archive? :: LTO tape :: SD card :: RAM :: USB stick :: Lasts for decades on the shelf.
""")
@c.t(6)
def pcm(r):
    f, b, n_ = r.choice([32, 44.1, 48, 96]), r.choice([16, 20, 24]), r.choice([1, 2, 6, 8]); v = f * b * n_ / 1e3; return N(r"Find the bit rate of ‹n_›-channel PCM audio at \(‹f›\) kHz with ‹b› bits.", v, [v / 8, v / n_ if n_ > 1 else v * 2, v * 8, f * n_ / 10], "Mbps", r"\((‹f›\times10^3)(‹b›)(‹n_›)=\)‹ANS›.")
@c.t(6)
def recd(r):
    C_, R = r.choice([32, 64, 128, 256, 512, 1000, 2000]), r.choice([8, 25, 35, 50, 100, 220, 440]); v = C_ * 8e3 / R / 60; return N(r"How many minutes of ‹R› Mbps video fit on a ‹C_› GB card?", v, [v / 8, C_ * 1e3 / R / 60 * 2, v * 2, v / 2], "min", r"\(\frac{8(‹C_›\times10^9)}{‹R›\times10^6}=‹v*60›\) seconds. This is ‹ANS›.")
@c.t(6)
def trf(r):
    S, R, e = r.choice([20, 50, 100, 250, 500, 800]), r.choice([.1, 1, 10]), r.choice([60, 70, 80, 90]); v = S * 8 / (R * e / 100) / 60; nm = {.1: "100 Mbps", 1: "1 Gbps", 10: "10 Gbps"}[R]; return N(r"A ‹S› GB file goes over a ‹nm› network that reaches ‹e›% of its speed. Find the transfer time.", v, [v / 8, S * 8 / R / 60, S * 8 / R * e / 100 / 60, v * 2], "min", r"\(\frac{8(‹S›\times10^9)}{‹R*1e9›(‹e/100›)}=‹v*60›\) seconds. This is ‹ANS›.")
@c.t(6)
def raid(r):
    n_, C_, (l, p) = r.choice([4, 5, 6, 8, 12, 16]), r.choice([2, 4, 8, 12, 16, 20]), r.choice([("RAID 5", 1), ("RAID 6", 2)]); return I(r"A server has ‹n_› disks of ‹C_› TB in ‹l›. Find the usable capacity.", (n_ - p) * C_, [n_ * C_, (n_ - 3 + p) * C_, n_ * C_ // 2], "TB", r"(‹n_› − ‹p›) × ‹C_› = ‹ANS›.")
@c.t(6)
def gopq(r):
    i, p, b = r.choice([(800, 300, 100), (1000, 400, 150), (1200, 500, 200), (600, 200, 80), (900, 300, 120)]); nP, nB = r.choice([(3, 8), (4, 10), (3, 11), (1, 4), (2, 6)]); n_ = 1 + nP + nB; T = i + nP * p + nB * b; k = r.random() < .5; v = T / n_; return N(r"A GOP has one I frame of ‹i› kbit, ‹nP› P frames of ‹p› kbit and ‹nB› B frames of ‹b› kbit. Find the average size of a frame.", v, [(i + p + b) / 3, T / 3, T / (n_ - 1) * 1.4, T / n_ / 2], "kbit", r"\(\frac{‹i›+‹nP›(‹p›)+‹nB›(‹b›)}{‹n_›}=\)‹ANS›.") if k else N(r"A GOP has one I frame of ‹i› kbit, ‹nP› P frames of ‹p› kbit and ‹nB› B frames of ‹b› kbit. Find the bit rate at 30 frames per second.", v * 30 / 1e3, [T * 30 / 1e3, (i + p + b) / 3 * 30 / 1e3, v * 30 / 8e3, T / 1e3], "Mbps", r"The mean frame has \(\frac{‹T›}{‹n_›}=‹v›\) kbit. \(‹v›(30)=\)‹ANS›.")
@c.t(6)
def ludq(r):
    m, t, nm = r.choice([-16, -18, -19.5, -20, -27, -28, -30]), *r.choice([(-23, "EBU R 128"), (-24, "ATSC A/85"), (-14, "a streaming service")]); v = t - m; return N(r"A program measures ‹m› LUFS. The target of ‹nm› is ‹t› LUFS. Find the needed gain change.", v, [-v, t + m, v / 2, v * 2], "dB", r"\(‹t›-(‹m›)=\)‹ANS›.")
@c.t(6)
def bppq(r):
    (W, H), f, R = r.choice([(1920, 1080), (1280, 720), (3840, 2160), (720, 480)]), r.choice([25, 30, 50, 60]), r.choice([2, 5, 8, 15, 25]); v = R * 1e6 / W / H / f; return N(r"‹W› × ‹H› video at ‹f› frames per second is coded at ‹R› Mbps. How many bits are used for one pixel?", v, [v * 8, v / 8, v / 2, v * f], "", r"\(\frac{‹R›\times10^6}{‹W›(‹H›)(‹f›)}=\)‹ANS›.")
@c.t(6)
def sdiq(r):
    s, l, f, nm = r.choice([(2200, 1125, 30, "1080 lines at 30 frames"), (2200, 1125, 60, "1080 lines at 60 frames"), (2640, 1125, 25, "1080 lines at 25 frames"), (1650, 750, 60, "720 lines at 60 frames"), (4400, 2250, 60, "2160 lines at 60 frames"), (858, 525, 29.97, "NTSC (13.5 MHz luma)"), (2750, 1125, 24, "1080 lines at 24 frames")]); v = s * l * f * 20 / 1e9; return N(r"SDI for ‹nm› per second has ‹s› luma samples per line and ‹l› lines in total, with 10-bit 4:2:2. Find its bit rate.".replace(" frames› per second", "") if 0 else r"A 10-bit 4:2:2 SDI signal has ‹s› luma samples in each line and ‹l› lines in each frame, blanking included, at ‹f› frames per second. Find its bit rate.", v, [v / 2, v * .8, v * 1.5, v / 10], "Gbps", r"\(‹s›(‹l›)(‹f›)(20)=\)‹ANS›.")
@c.t(6)
def arcq(r):
    h, R, d_, k_ = r.choice([4, 6, 8, 12, 24]), r.choice([15, 25, 50, 100]), r.choice([30, 90, 365]), r.choice([1, 2, 3]); v = h * 3600 * R * 1e6 / 8 * d_ * k_ / 1e12; return N(r"A station records ‹h› hours a day at ‹R› Mbps and keeps ‹k_› ‹'copy' if k_==1 else 'copies'› for ‹d_› days. How much storage is needed?", v, [v * 8, v / k_ if k_ > 1 else v / 2, v / 24 * 10, v * 2], "TB", r"\(\frac{‹h*3600›(‹R›\times10^6)}{8}(‹d_›)(‹k_›)=\)‹ANS›.")
c.cases(6, "What is this: {}?", {"Codec": "H.265|AAC", "Container": "MXF|MP4", "Interface": "3G-SDI|AES3", "Storage": "LTO tape|a RAID 6 array", "Loudness target": "−23 LUFS"}, "It is: {k}.")

c.module(7, "Master control and automation", "Master control", "Open course notes on playout and station operations", r"""
Read a playlist and an as-run log
Compute break lengths, timing and catch-up
Design redundancy and compute availability
Handle alarms, emergency warnings and silence
""", r"""
Program time in a slot :: t_{program}=t_{slot}-t_{breaks}
Number of spots in a break :: n=\left\lfloor\frac{t_{break}}{t_{spot}}\right\rfloor
Availability of one device :: A=\frac{MTBF}{MTBF+MTTR}
Devices in series :: A=A_1A_2\cdots
Two devices in parallel :: A=1-(1-A_1)(1-A_2)
Time off air in a year :: t=(1-A)\,8760\ \mathrm h
Crosspoints of a router :: X=\text{inputs}\times\text{outputs}
Speed change to fit a slot :: k=\frac{t_{program}}{t_{slot}}
Total delay of a chain :: t=\sum t_i
""", r"""
**Master control** is the last place that sees the signal before the transmitter. Everything the public sees passes here.

# 7.1 What master control does
!mcr | Signal flow in a playout center. | 620
- Play the **playlist**: programs, commercials, plugs, station ID.
- Add logo, crawl, captions and rating symbols.
- Watch picture, sound and transmitter; keep the **as-run log**, which is the proof for advertisers.
- React to failures and to **emergency warnings**.
| List | Made by | Shows
| **Traffic log** | traffic department | what should play, with ads
| **Playlist** | automation | what will play, to the frame
| **As-run log** | automation | what really played

# 7.2 Automation
The automation system starts servers, switches the router and triggers graphics.
| Start type | Meaning
| **Fixed (hard) time** | starts exactly at the given time
| **Follow (sequence)** | starts when the item before it ends
| Manual | the operator starts it, for live shows
**Channel in a box:** server, switcher, graphics and audio in one computer. **Cloud playout** does the same in a data center.
@Program time in a slot
@Number of spots in a break
@Speed change to fit a slot
where: k = playing speed; up to about 1.03 to 1.05 is hardly noticed when the pitch is corrected

# 7.3 The router
A **routing switcher** connects any input to any output.
@Crosspoints of a router
Large stations use IP switches in its place.

# 7.4 No black, no silence
@Availability of one device
@Devices in series
@Two devices in parallel
@Time off air in a year
| Method | Meaning
| **Main and backup** | two servers play the same list; an automatic changeover switch chooses
| **N + 1** | one spare for several channels
| UPS and generator | the UPS holds until the generator runs
| Disaster recovery site | a second playout in another place
**Silence and black detectors** give an alarm after some seconds.
ex: why a backup pays
One server has an availability of 0.995.
$ t_1&=(1-0.995)(8760)=43.8\ \mathrm h
$ t_2&=(1-0.995)^2(8760)=0.219\ \mathrm h
ans: from 44 hours to 13 minutes a year

# 7.5 Delay and emergency
@Total delay of a chain
Digital processing, satellite (about 0.25 s for one hop) and coding (1 to several seconds) add up. Live callers must turn down their TV set. A **profanity delay** of 5 to 10 seconds lets the operator cut bad words.
**EWBS**, the emergency warning system of ISDB-T, can switch on receivers and show alerts for typhoons, earthquakes and tsunamis by area code.
**Monitoring wall (multiviewer):** many pictures on one screen with level meters and alarms. Always watch the **off-air** signal, because it proves that the transmitter really works.

tip: Key ideas
- Traffic plans, automation plays, as-run proves.
- Series lowers availability; parallel raises it.
- Off-air monitoring is the final check.

trap:
- One power supply for both servers.
- A backup that was never tested.
- A hard start without filler before it.
- Adding availabilities in place of multiplying.
""", r"""
What is the as-run log? :: The record of what really played :: The plan for next week :: The list of crew :: The transmitter manual :: Proof for advertisers.
Which department prepares the log of commercials? :: Traffic :: Make-up :: Engineering :: News gathering :: Between sales and master control.
An item with a fixed time :: starts exactly at that time :: starts after the item before it :: never starts :: is always live :: Hard start.
What is a station ID? :: A short item that names the station :: An employee card :: The transmitter power :: A camera number :: Often at the hour.
Two servers in parallel make the availability :: higher :: lower :: zero :: unchanged :: Both must fail.
What does a changeover switch do? :: It takes the backup when the main signal fails :: It changes the program title :: It turns the antenna :: It mixes sound :: Automatic.
Which monitor proves that the transmitter works? :: Off-air monitor :: Preview monitor :: Edit monitor :: Phone screen :: A receiver at the station.
What does EWBS do? :: It sends emergency warnings to receivers :: It measures loudness :: It edits video :: It sells ads :: Part of ISDB-T.
What is a profanity delay for? :: To cut bad words before they go on air :: To save power :: To align cameras :: To sell more ads :: 5 to 10 s.
A device that puts many pictures on one screen is a :: multiviewer :: teleprompter :: frame store :: vectorscope :: For the monitoring wall.
What is "channel in a box"? :: Playout, graphics and switching in one computer :: A packed transmitter :: A set-top box :: A lens case :: Integrated playout.
A silence detector gives an alarm when :: there is no sound for some seconds :: the sound is stereo :: the logo is missing :: the ad is long :: Dead air.
In a chain of devices in series, the availability is :: the product of all :: the sum of all :: the largest one :: always 1 :: Each must work.
A follow event starts when :: the item before it ends :: the clock strikes 12 :: the operator leaves :: the UPS starts :: Sequence.
Why must backup systems be tested regularly? :: A hidden fault would show only in an emergency :: To use energy :: To make noise :: It is not needed :: Plan a test on air.
""")
g_ = lambda t: f"{t//60}:{t%60:02d}"
@c.t(7)
def slot(r):
    s, n_, b, o = r.choice([30, 60, 90, 120]), r.choice([2, 3, 4, 5, 6]), r.choice([90, 120, 150, 180]), r.choice([30, 45, 60]); v = s * 60 - n_ * b - o
    if v < s * 35: return slot(r)
    return Mc(r"A slot of ‹s› minutes has ‹n_› commercial breaks of ‹g_(b)› (min:s) and ‹o› s for station ID and plugs. How long may the program be?", [g_(v), g_(v + o), g_(v + b), g_(v - 60)], r"‹s›:00 − ‹n_› × ‹g_(b)› − 0:‹o if o<60 else '60'› = ‹g_(v)›.")
@c.t(7)
def spots(r):
    b, a, e, k_ = r.choice([90, 120, 150, 180, 240]), r.choice([15, 30, 45]), r.choice([1, 2, 3]), r.choice([10, 20, 50, 100]); k = r.random() < .5; v = b // 15 - e * (a // 15); n_ = b // a; return I(r"A break of ‹b› s already has ‹e› ‹'spot' if e==1 else 'spots'› of ‹a› s. How many 15-second spots still fit?", v, [v + 1, b // 15, max(0, v - 1)], "spots", r"‹b› − ‹e› × ‹a› = ‹b-e*a› s. ‹b-e*a› ÷ 15 = ‹ANS›.") if k and v > 0 else N(r"A break has ‹n_› spots of ‹a› s, and each spot costs ₱‹k_› thousand. The show has 4 such breaks. Find the income.", 4 * n_ * k_, [n_ * k_, 4 * k_, 4 * n_ * k_ / 2, 4 * n_ * k_ * a / 60 if a != 30 else 4 * n_ * k_ * 1.5], "thousand\\ pesos", r"\(4(‹n_›)(‹k_›)=\)‹ANS›.")
@c.t(7)
def avs(r):
    a, b, d_ = r.choice([.99, .995, .998, .999]), r.choice([.98, .99, .995, .999]), r.choice([.99, .997, .999]); k = r.random() < .5; v = a * b * d_ if k else 1 - (1 - a) * (1 - b); return N(r"Three devices in series have availabilities of ‹a›, ‹b› and ‹d_›. How many hours a year is the chain off air?", (1 - v) * 8760, [(1 - min(a, b, d_)) * 8760, (1 - a) * (1 - b) * (1 - d_) * 8760, (1 - v) * 4380, (1 - v) * 8760 * 2], "h", r"\(A=‹a›(‹b›)(‹d_›)=‹round(v,5)›\). \((1-‹round(v,5)›)(8760)=\)‹ANS›.") if k else N(r"Two servers with availabilities of ‹a› and ‹b› work in parallel. How many minutes a year are both down?", (1 - v) * 8760 * 60, [(1 - a * b) * 8760 * 60, (1 - max(a, b)) * 8760 * 60, (1 - v) * 8760, (1 - v) * 8760 * 120], "min", r"\((1-‹a›)(1-‹b›)=‹1-v›\). \(‹1-v›(8760)(60)=\)‹ANS›.")
@c.t(7)
def av1(r):
    a, b = r.choice([2000, 5000, 10000, 20000, 50000]), r.choice([1, 2, 4, 8, 24]); v = b / (a + b) * 100; return N(r"A playout server fails once in ‹cm(a)› h of work and needs ‹b› h for a repair. For what percent of the time is it down?", v, [b / a * 1000, 100 / a, v / 2, v * 3], r"\%", r"\(1-A=\frac{‹b›}{‹a›+‹b›}=‹v/100›\). In percent, this is ‹ANS›.")
@c.t(7)
def rtr(r):
    a, b = r.choice([16, 32, 64, 72, 128, 144]), r.choice([16, 32, 64, 72, 128]); c_ = r.choice([1, 1, 2]); return I(r"A router has ‹a› inputs and ‹b› outputs‹'' if c_==1 else ' for video and the same again for audio'›. How many crosspoints does it have?", a * b * c_, [a + b, a * a if a != b else a * b * 4, a * b * c_ // 2], "", r"‹a› × ‹b›‹'' if c_==1 else ' × 2'› = ‹ANS›.")
@c.t(7)
def spd(r):
    s, x = r.choice([1320, 1560, 2580, 2700, 3000, 5400]), r.choice([1.01, 1.02, 1.03, 1.04, .98, .99]); p = round(s * x); A, B = g_(p), g_(s); return N(r"A program of ‹A› (min:s) must fit into ‹B›. Find the playing speed in percent.", p / s * 100, [s / p * 100 - 5, abs(p - s), (p / s - 1) * 100 if p > s else 50, 200 - s / p * 80], r"\%", r"\(\frac{‹p›\ \mathrm s}{‹s›\ \mathrm s}\times100=\)‹ANS›.")
@c.t(7)
def dlyc(r):
    a, b, h, d_ = r.choice([.5, 1, 1.5, 2]), r.choice([.4, .8, 1, 1.2]), r.choice([1, 2]), r.choice([0, 5, 7]); v = a + b + h * .25 + d_; return N(r"A live signal has \(‹a›\) s of coding delay, \(‹b›\) s of decoding delay, ‹h› satellite ‹'hop' if h==1 else 'hops'› (0.25 s each)‹'' if d_==0 else f' and a {d_} s profanity delay'›. Find the total delay.", v, [a + b + d_, v - b, v + .25 * h + 1, v / 2], "s", r"\(‹a›+‹b›+‹h›(0.25)‹'' if d_==0 else '+'+str(d_)›=\)‹ANS›.")
@c.t(7)
def upg(r):
    P_, E, e, g = r.choice([3, 5, 8, 10, 20]), r.choice([1, 2, 4, 5, 10]), r.choice([90, 95]), r.choice([10, 15, 20, 30]); v = E * e / 100 / P_ * 60; return N(r"Master control takes ‹P_› kW. The UPS battery stores ‹E› kWh, and the inverter has ‹e›%. How long does it hold?", v, [E / P_ * 60 * 1.25, P_ / E * 60 if P_ != E else 30, v / 2, v * 2], "min", r"\(\frac{‹E›(‹e/100›)}{‹P_›}(60)=\)‹ANS›.")
c.cases(7, "Which list or system is this: {}?", {"As-run log": "it proves to the advertiser that the spot was aired", "Traffic log": "the sales and scheduling plan with all commercials", "EWBS": "it can switch on receivers before a tsunami", "Multiviewer": "one screen with 16 pictures and level meters", "Changeover switch": "it goes to the backup server by itself"}, "It is the {k}.")

c.module(8, "Broadcast rules and regulations", "Rules & regulations", "1987 Constitution; Act 3846; EO 546; RA 8370; RA 10905; RA 9006; PD 1986; KBP code (overview)", r"""
Name the agencies and what each one controls
List what a station needs before it goes on air
Apply the rules on children, captions, elections and content
Read call signs and airtime limits
""", r"""
Child-friendly airtime :: t\ge0.15\,t_{day}
Election airtime on television :: T:120 minutes for each national candidate or party; 60 minutes for local candidates (RA 9006, for each station)
Election airtime on radio :: T:180 minutes for national candidates; 90 minutes for local candidates (RA 9006, for each station)
Ownership of mass media :: T:100% Filipino (Constitution, Article XVI, Section 11)
Franchise :: T:Given by Congress; at most 50 years (Constitution, Article XII, Section 11)
Call sign areas :: T:DW, DZ = Luzon; DY = Visayas; DX = Mindanao
Field strength in dB :: E_{dB\mu}=20\log_{10}\frac{E}{1\ \mu\mathrm{V/m}}
""", r"""
The radio spectrum belongs to the public. Whoever uses it for broadcasting gets a **privilege**, not a right, and has duties to the public. This module gives the main ideas; always read the current text of a law before you act on it.

# 8.1 What a station needs
!permit | Steps from the franchise to the air. | 600
1. A **franchise** from Congress (a law).
2. A **permit to purchase and possess** transmitters, and a **construction permit** from the NTC.
3. Clearance for the antenna height from **CAAP** (civil aviation), and local building permits.
4. Installation by licensed ECEs, then an NTC inspection.
5. A **station license**, which is renewed.
@Franchise
@Ownership of mass media
**Act No. 3846** (Radio Control Law, 1931) says that nobody may work a radio station without a franchise and a license. **EO 546** (1979) created the **NTC**.

# 8.2 Who controls what
| Agency | Controls
| **Congress** | franchises
| **NTC** | frequencies, power, licenses, technical standards
| **MTRCB** (PD 1986) | review and rating of TV programs and films
| **KBP** | self-regulation of its member stations: program and ad rules
| **ASC** (Ad Standards Council) | screening of advertisements
| **NCCT** | children's television
| **COMELEC** | election airtime
| FDA, DTI | claims about food, medicine and products
| Optical Media Board | discs and other optical media
The MTRCB gives each TV program a rating:
| MTRCB rating for TV | Meaning
| **G** | for all
| **PG** | parents should guide children
| **SPG** | strong parental guidance: language, violence, sex, horror, drugs

# 8.3 Children and captions
**RA 8370** (Children's Television Act of 1997) asks each network to give at least **15%** of its daily airtime to child-friendly programs.
@Child-friendly airtime
**RA 10905** (2016) asks TV stations and producers to give a **closed captions** option for their programs. Late-night hours, very short ads and cases of heavy cost are among its exemptions.

# 8.4 Elections
**RA 9006** (Fair Election Act) limits airtime.
@Election airtime on television
@Election airtime on radio
The COMELEC writes detailed rules for each election. Surveys must name who paid for them.

# 8.5 Content and private life
| Law | Idea for broadcasters
| Constitution, Art. III Sec. 4 | freedom of speech and of the press
| Revised Penal Code | **libel** and slander
| **RA 4200** | no secret recording of private talks (anti-wiretapping)
| **RA 8293** | copyright: music, films, photos need a license
| **RA 10173** | personal data must be protected
| **RA 10175** | cybercrime, also online libel
| RA 9211 | no tobacco ads on TV, radio and other mass media
| RA 7610 and related laws | don't show the identity of child victims
Music on air needs a license from the rights holders, usually through **FILSCAP** for composers.

# 8.6 Technical duties
- Stay on the assigned **frequency**, **power** and **hours**.
- Give the **call sign** regularly.
- Keep a **station log**.
- Employ the ECEs and technicians that the rules ask for.
- Help the government in disasters and carry emergency warnings.
@Call sign areas
where: DZ, DW = examples: DZBB, DWLS
@Field strength in dB
where: E = field strength in μV/m
ex: how much child-friendly airtime?
A station is on air for 20 hours a day.
$ t&=0.15(20)=3\ \mathrm h
ans: at least 3 hours

tip: Key ideas
- Congress gives the franchise; the NTC gives the frequency and license.
- MTRCB rates; KBP self-regulates.
- 100% Filipino ownership of mass media.
- 15% for children.

trap:
- Mixing up the NTC and the MTRCB.
- Using popular music without a license.
- Showing the face of a child victim.
- Old numbers: check COMELEC and NTC circulars.
""", r"""
Who gives a broadcast franchise in the Philippines? :: Congress :: NTC :: KBP :: MTRCB :: It is a law.
Which agency assigns frequencies and licenses stations? :: NTC :: MTRCB :: COMELEC :: DTI :: National Telecommunications Commission.
Which agency rates television programs? :: MTRCB :: NTC :: CAAP :: FILSCAP :: PD 1986.
How much of a Philippine mass media company may foreigners own? :: None :: 40% :: 49% :: 60% :: The Constitution wants 100% Filipino ownership.
How much daily airtime does RA 8370 ask for child-friendly shows? :: 15% :: 5% :: 25% :: 50% :: Children's Television Act.
Which law asks for closed captions on TV? :: RA 10905 :: RA 8370 :: RA 9211 :: RA 4200 :: 2016.
Which law forbids secret recording of private talks? :: RA 4200 :: RA 9006 :: RA 8293 :: RA 10905 :: Anti-Wiretapping Act.
Which law sets airtime limits for candidates? :: RA 9006 :: RA 7925 :: RA 9292 :: RA 8370 :: Fair Election Act.
Which group is a self-regulating association of broadcasters? :: KBP :: NTC :: CAAP :: DICT :: Kapisanan ng mga Brodkaster ng Pilipinas.
Which law is the old Radio Control Law? :: Act No. 3846 :: RA 9292 :: PD 1986 :: RA 10173 :: 1931.
Who must clear the height of an antenna tower for aircraft? :: CAAP :: MTRCB :: COMELEC :: KBP :: Civil Aviation Authority.
Where is a station with the call sign DXDB? :: Mindanao :: Luzon :: Visayas :: Manila only :: DX.
Where is a station with the call sign DYRC? :: Visayas :: Mindanao :: Luzon :: Palawan only :: DY.
What does SPG mean? :: Strong parental guidance :: Special program group :: Sports program guide :: Station power gain :: MTRCB rating.
Which collecting society licenses the music of composers? :: FILSCAP :: NTC :: ASC :: NCCT :: For public performance.
The Constitution calls broadcasting on public airwaves a matter where the franchise lasts at most :: 50 years :: 10 years :: 25 years :: 99 years :: Article XII, Section 11.
""")
@c.t(8)
def child(r):
    a, b = r.choice([5, 6, 0]), r.choice([22, 23, 24, 1, 2]); h = (b - a) % 24 or 24; v = .15 * h * 60; T = r.choice([60, 90, 120, 150]); s = lambda x: f"{x:02d}:00"; return N(r"A TV station is on air from ‹s(a)› to ‹s(b % 24)›. How much child-friendly airtime does RA 8370 ask for each day?", v, [.15 * h, .1 * h * 60, .25 * h * 60, .85 * h * 60 / 2], "min", r"The station is on air for ‹h› h. \(0.15(‹h›)(60)=\)‹ANS›.")
@c.t(8)
def elec(r):
    m, (w, a, b) = r.choice([("television", "TV"), ("radio", "radio")]), r.choice([("a senator candidate", 120, 180), ("a mayor candidate", 60, 90), ("a presidential candidate", 120, 180), ("a governor candidate", 60, 90)]); L = a if m[1] == "TV" else b; s, n_ = r.choice([15, 30, 60]), r.choice([20, 40, 50, 60, 80, 100]); u = s * n_ / 60
    if u >= L: return elec(r)
    v = int((L - u) * 60 // s); return I(r"By RA 9006, ‹w› may use ‹L› minutes on each ‹m[1]› station. ‹n_› spots of ‹s› s were aired. How many more spots of the same length are allowed?", v, [L * 60 // s, v + n_ // 2, L * 60 // s - n_ // 2], "spots", r"‹L› min = ‹L*60› s, so ‹L*60//s› spots are allowed in total. ‹L*60//s› − ‹n_› = ‹ANS›.")
@c.t(8)
def fdb(r):
    v = r.choice([54, 60, 65, 70, 74, 80, 88, 94, 100]); k = r.random() < .5; E = 10 ** (v / 20) / 1e3; return N(r"A station must give ‹v› dBμV/m in a town. Find the field strength.", E, [10 ** (v / 10) / 1e6, E * 10, E / 2, E * 2], "mV/m", r"\(10^{‹v›/20}=‹E*1e3›\ \mathrm{\mu V/m}\). This is ‹ANS›.") if k else N(r"A field strength of \(‹E›\) mV/m was measured. Find it in dBμV/m.", v, [v / 2, 20 * math.log10(E) + 30, v + 20, v - 10], "dB\\mu V/m", r"\(20\log_{10}(‹E*1e3›)=\)‹ANS›.")
@c.t(8)
def call(r):
    p, a = r.choice([("DZ", "Luzon"), ("DW", "Luzon"), ("DY", "Visayas"), ("DX", "Mindanao")]); s = p + "".join(r.choice("ABCDEFGHJKLMNPRST") for _ in range(2)); k = r.random() < .5; q = {"Luzon": "Baguio|Naga|Laoag|Legazpi|Dagupan", "Visayas": "Cebu City|Iloilo City|Tacloban|Bacolod", "Mindanao": "Davao City|Zamboanga City|Cagayan de Oro|General Santos"}[a]; t = r.choice(q.split("|")); g = {"Luzon": "DZ or DW", "Visayas": "DY", "Mindanao": "DX"}; return Mc(r"A radio station has the call sign ‹s›. In which part of the country is it?", [a] + [x for x in ("Luzon", "Visayas", "Mindanao") if x != a] + ["Outside the Philippines"], r"‹p› is used in ‹a›.") if k else Mc(r"With which letters does the call sign of a station in ‹t› start?", [g[a]] + [x for y, x in g.items() if y != a] + ["KD or WN"], r"‹t› is in ‹a›, so the call sign starts with ‹g[a]›.")
@c.t(8)
def adm(r):
    h, m, s = r.choice([1, 2, 3, 4]), r.choice([10, 12, 15, 18]), r.choice([15, 30, 45, 60]); u = r.choice([10, 20, 30, 40]); T = h * m; v = T * 60 // s - u
    if v < 1: return adm(r)
    return I(r"The rules of a station allow ‹m› minutes of ads in each hour. A show of ‹h› ‹'hour' if h==1 else 'hours'› already has ‹u› spots of ‹s› s. How many more such spots fit?", v, [T * 60 // s, v + u // 2, v + m], "spots", r"‹h› × ‹m› = ‹T› min = ‹T*60› s, or ‹T*60//s› spots. ‹T*60//s› − ‹u› = ‹ANS›.")
@c.t(8)
def cum(r):
    h, p = r.choice([18, 19, 20, 22, 24]), [r.choice([30, 45, 60, 90]) for _ in range(3)]; T = sum(p); need = .15 * h * 60; ok = T >= need; return Mc(r"A TV station works ‹h› hours a day. Its child-friendly shows take ‹p[0]›, ‹p[1]› and ‹p[2]› minutes. Does it meet the 15% of RA 8370?", [f"Yes, {T} min are enough" if ok else f"No, {T} min are not enough", f"No, {T} min are not enough" if ok else f"Yes, {T} min are enough", "The law has no number", "Only news programs count"], r"The law asks for \(0.15(‹h›)(60)=‹need›\ \mathrm{min}\). The shows take ‹T› min.")
c.cases(8, "Who is in charge: {}?", {"NTC": "a station causes interference to its neighbor|a new FM station needs a frequency", "MTRCB": "a TV drama needs a rating", "Congress": "a company wants a franchise for a TV network", "COMELEC": "a candidate used too many minutes of airtime", "CAAP": "a new tower stands near an airport", "Ad Standards Council": "a commercial needs screening before it airs"}, "It is the {k}.")
c.cases(8, "Which law is broken: {}?", {"RA 4200 (Anti-Wiretapping)": "a reporter records a private phone call in secret and airs it", "RA 8293 (Intellectual Property Code)": "a station plays a film without a license", "RA 9211 (Tobacco Regulation)": "a radio station airs a cigarette ad", "RA 10173 (Data Privacy)": "a show reads the home address and medical record of a texter on air", "RA 9006 (Fair Election Act)": "a station sells a candidate three times the allowed airtime"}, "It is {k}.")
