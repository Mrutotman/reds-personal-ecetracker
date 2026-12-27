from bprod_core import *

c.module(1, "Broadcast systems and standards", "Systems & standards", "ITU-R overviews; NTC frequency bands", r"""
Follow a program from the studio to the home
Compare AM, FM, analog TV and digital TV
Read a video format such as 1080i59.94
Compute line rates, pixels and raw bit rates
""", r"""
Wavelength :: \lambda=\frac{300}{f(\mathrm{MHz})}\ \mathrm m
Line frequency :: f_H=N_{lines}\times f_{frame}
Aspect ratio :: AR=\frac{\text{width}}{\text{height}}
Pixels in a frame :: N_p=W\times H
Raw bit rate of the picture :: R=W\,H\,f_{frame}\,b
Compression ratio :: CR=\frac{R_{raw}}{R_{coded}}
Center of a UHF TV channel :: f_c=473+6(n-14)\ \mathrm{MHz}
Viewing distance for HDTV :: D\approx3H
""", r"""
**Broadcasting** sends one program to many receivers at the same time. A broadcast engineer keeps the whole chain working: pictures and sound must arrive clean, legal and on time.

# 1.1 The broadcast chain
!chain | From the studio to the home. | 620
| Part | Job
| Studio and field (OB van, ENG) | make pictures and sound
| Production control room | choose cameras, mix sound, add graphics
| **Master control** | put programs and ads in order, watch quality
| STL (studio-transmitter link) | carry the signal to the transmitter
| Transmitter and antenna | send it to the public

# 1.2 Radio and TV bands
| Service | Band in the Philippines | Channel width
| AM radio | 535 to about 1705 kHz | 9 kHz steps
| FM radio | 88 to 108 MHz | 200 kHz
| VHF TV | channels 2 to 13 | 6 MHz
| UHF TV | channels 14 and up, from 470 MHz | 6 MHz
@Wavelength
@Center of a UHF TV channel
where: n = channel number, 14 or higher. Digital ISDB-T channels use a small extra offset of 1/7 MHz.
AM reaches far (ground wave by day, sky wave at night) but has noise. FM needs line of sight but has clean stereo sound.

# 1.3 Analog television
| Standard | Lines | Frames per second | Used in
| **NTSC** | 525 (about 480 seen) | 29.97 | Philippines, USA, Japan
| PAL | 625 (576 seen) | 25 | most of Europe and Asia
| SECAM | 625 | 25 | France, eastern Europe
@Line frequency
For NTSC: 525 × 29.97 = 15,734 Hz.
**Interlaced** scanning sends the odd lines first and then the even lines, so there are two **fields** for each frame. **Progressive** scanning sends all lines in order: better for motion, text and computers.

# 1.4 Digital formats
| Name | Pixels | Scan
| SD | 720 × 480 | 480i
| HD | 1280 × 720 | 720p
| Full HD | 1920 × 1080 | 1080i, 1080p
| UHD-1 ("4K") | 3840 × 2160 | 2160p
| UHD-2 ("8K") | 7680 × 4320 | 4320p
@Aspect ratio
Old TV is 4:3. HDTV is **16:9**. A 4:3 picture on a 16:9 screen has black bars at the sides (**pillarbox**); a wide film has bars at top and bottom (**letterbox**).
@Pixels in a frame
@Raw bit rate of the picture
where: b = bits for each pixel (24 for 8-bit RGB, 20 for 10-bit 4:2:2)
@Compression ratio
ex: why compression is needed
1920 × 1080, 29.97 frames per second, 20 bits per pixel, sent at 8 Mbps.
$ R&=1920(1080)(29.97)(20)=1.243\ \mathrm{Gbps}
$ CR&=\frac{1243}{8}=155
ans: about 155 to 1
@Viewing distance for HDTV
where: H = height of the picture. At this distance the eye just can't see single lines.

# 1.5 Digital TV standards
| Standard | Where | Modulation
| ATSC | USA, Korea | 8-VSB (ATSC 3.0: OFDM)
| DVB-T/T2 | Europe, much of Asia | OFDM
| **ISDB-T** | Japan, Brazil, **Philippines** | segmented OFDM, 13 segments
| DTMB | China | OFDM
The NTC chose ISDB-T in 2010. It allows several programs in one channel, mobile reception with one segment ("1seg"), and an emergency warning signal. In November 2026 the NTC moved the analog switch-off of Mega Manila to **15 January 2027**; dates for other places follow later. Check the NTC for the latest date.

tip: Key ideas
- 1080i59.94 = 1080 lines, interlaced, 59.94 fields = 29.97 frames.
- 16:9 for HD.
- Digital TV: more programs in the same 6 MHz.

trap:
- Fields per second taken as frames per second.
- NTSC as exactly 30 frames; it is 29.97.
- Bits and bytes.
""", r"""
Which digital TV standard did the Philippines choose? :: ISDB-T :: ATSC :: DVB-T2 :: DTMB :: NTC, 2010.
What is the aspect ratio of HDTV? :: 16:9 :: 4:3 :: 1:1 :: 21:9 :: 1920 × 1080.
How many fields are in one interlaced frame? :: 2 :: 1 :: 3 :: 4 :: Odd and even lines.
Which room puts programs and commercials in order for air? :: Master control :: Dressing room :: Green room :: Edit suite :: The last stop before the transmitter.
What does STL mean? :: Studio-transmitter link :: Standard television line :: Stereo tone level :: Signal test lamp :: It joins studio and transmitter.
The channel width of analog and digital TV in the Philippines is :: 6 MHz :: 200 kHz :: 8 MHz :: 10 kHz :: As in the USA and Japan.
Which band is used for FM radio? :: 88 to 108 MHz :: 535 to 1705 kHz :: 470 to 698 MHz :: 2.4 GHz :: VHF.
What does the letter i in 1080i mean? :: Interlaced :: Internet :: Integrated :: Improved :: Two fields.
Which analog color system was used in the Philippines? :: NTSC :: PAL :: SECAM :: MAC :: 525 lines.
Black bars at the left and right of a picture are called :: pillarbox :: letterbox :: overscan :: crawl :: 4:3 on a 16:9 screen.
ISDB-T divides its channel into :: 13 segments :: 2 fields :: 525 lines :: 8 slots :: One can serve mobile phones.
Why does AM radio reach farther at night? :: Sky wave reflection from the ionosphere :: Lower noise in the studio :: More stations are on :: The antenna is colder :: The D layer disappears.
Which scan is best for sports with fast motion at the same line count? :: Progressive :: Interlaced :: Vertical :: Analog :: No combing.
UHD-1 has how many times the pixels of Full HD? :: 4 :: 2 :: 8 :: 16 :: 3840 × 2160.
An OB van is used for :: production outside the studio :: storage of tapes only :: transmitter cooling :: audience transport :: Outside broadcast.
""")
FMT = {"720 × 480": (720, 480), "1280 × 720": (1280, 720), "1920 × 1080": (1920, 1080), "3840 × 2160": (3840, 2160)}
@c.t(1)
def wl(r):
    s, f = r.choice([("AM station at 594 kHz", .594), ("AM station at 666 kHz", .666), ("AM station at 1026 kHz", 1.026), ("AM station at 882 kHz", .882), ("FM station at 97.1 MHz", 97.1), ("FM station at 90.7 MHz", 90.7), ("FM station at 101.9 MHz", 101.9), ("UHF transmitter at 569 MHz", 569), ("UHF transmitter at 503 MHz", 503), ("microwave link at 7000 MHz", 7000)]); return N(r"Find the wavelength of an ‹s›.".replace("an ‹s›", "‹'an' if s[0] in 'AF' else 'a'› ‹s›"), 300 / f, [f / 300, 600 / f, 150 / f, 3000 / f], "m", r"\(\frac{300}{‹f›}=\)‹ANS›.")
@c.t(1)
def fh(r):
    n_, f = r.choice([(525, 29.97), (625, 25), (1125, 29.97), (1125, 30), (1125, 25), (750, 59.94), (525, 30)]); return N(r"A video system has ‹n_› total lines and ‹f› frames per second. Find its line frequency.", n_ * f / 1e3, [n_ * f * 2 / 1e3, n_ * f / 2e3, n_ / f, n_ * f / 100], "kHz", r"\(‹n_›(‹f›)=\)‹ANS›.")
@c.t(1)
def uhf(r):
    n_ = r.randint(14, 51); v = 473 + 6 * (n_ - 14); return I(r"Find the center frequency of UHF TV channel ‹n_› (without the digital offset).", v, [v + 6, v - 6, 470 + 6 * n_], "MHz", r"\(473+6(‹n_›-14)=\)‹ANS›.")
@c.t(1)
def rawb(r):
    s = r.choice(list(FMT)); f, b = r.choice([25, 29.97, 50, 59.94]), r.choice([16, 20, 24, 30]); W, H = FMT[s]; return N(r"Find the raw bit rate of ‹s› video at ‹f› frames per second with ‹b› bits per pixel.", W * H * f * b / 1e6, [W * H * f * b / 8e6, W * H * f / 1e6, W * H * b / 1e6, W * H * f * b / 2e6], "Mbps", r"\(‹W›(‹H›)(‹f›)(‹b›)=\)‹ANS›.")
@c.t(1)
def crq(r):
    s = r.choice(list(FMT)); f, b, R = r.choice([25, 29.97, 59.94]), r.choice([16, 20, 24]), r.choice([2, 4, 6, 8, 12, 15, 25, 50]); W, H = FMT[s]; w = W * H * f * b / 1e6; return N(r"‹s› video (‹f› frames per second, ‹b› bits per pixel) is coded at ‹R› Mbps. Find the compression ratio.", w / R, [w / R / 8, W * H * f / 1e6 / R, w / R / 2, w / R * 2], "", r"Raw: \(‹W›(‹H›)(‹f›)(‹b›)=‹w›\times10^6\ \mathrm{bps}\). \(\frac{‹w›}{‹R›}=\)‹ANS›.")
@c.t(1)
def arq(r):
    (a, b), d_ = r.choice([(16, 9), (16, 9), (4, 3), (21, 9)]), r.choice([24, 32, 43, 50, 55, 65, 75, 85]); h = d_ * b / math.hypot(a, b) * 2.54; k = r.choice([0, 1, 2]); return N(r"A ‹a›:‹b› screen has a diagonal of ‹d_› inches. Find its ‹['height', 'width', 'viewing distance at 3 picture heights'][k]› in centimetres.", [h, h * a / b, 3 * h][k], [d_ * 2.54, [h * a / b, h, h][k], d_ * b / a * 2.54, [h, h * a / b, 3 * h][k] / 2.54], "cm", r"\(H=‹d_›\frac{‹b›}{\sqrt{‹a›^2+‹b›^2}}(2.54)=‹h›\ \mathrm{cm}\). The answer is ‹ANS›.")
@c.t(1)
def bars(r):
    W, H = r.choice([(1920, 1080), (1280, 720), (3840, 2160)]); k = r.random() < .5; a = r.choice([2.35, 2.39, 2.0, 1.85]); v = (W - H * 4 / 3) / 2 if k else (H - W / a) / 2; return N(r"A 4:3 picture fills the height of a ‹W› × ‹H› screen. How wide is each black bar?", v, [2 * v, H * 4 / 3, v / 2, W / 4 + 60], "px", r"The picture is \(‹H›\times\frac43=‹H*4/3›\) pixels wide. \(\frac{‹W›-‹H*4/3›}{2}=\)‹ANS›.") if k else N(r"A film with the aspect ratio ‹a›:1 fills the width of a ‹W› × ‹H› screen. How high is each black bar?", v, [2 * v, W / a, v / 2, v * 3], "px", r"The picture is \(\frac{‹W›}{‹a›}=‹W/a›\) pixels high. \(\frac{‹H›-‹W/a›}{2}=\)‹ANS›.")
@c.t(1)
def nprog(r):
    T, h, s = r.choice([(16.85, 8, 2), (14.04, 6, 1.5), (18.25, 9, 2.5), (16.85, 6, 2), (18.25, 8, 3), (19.39, 10, 2)]); m = r.choice([1, 2]); v = int((T - m * h) // s)
    if v < 1: return nprog(r)
    return I(r"A digital channel carries \(‹T›\) Mbps. It has ‹m› HD ‹'program' if m==1 else 'programs'› of ‹h› Mbps ‹'' if m==1 else 'each'›. How many SD programs of \(‹s›\) Mbps still fit?", v, [v + 1, int(T // s), max(0, v - 1)], "programs", r"The rest is \(‹T›-‹m›(‹h›)=‹T-m*h›\ \mathrm{Mbps}\). ‹round(T-m*h,2)› ÷ ‹s› = ‹(T-m*h)/s›, rounded down: ‹ANS›.")
c.cases(1, "Which part of the broadcast chain is this: {}?", {"Master control": "the place where commercials are put into the program|the last check before the transmitter", "Production control room": "the director chooses cameras here", "STL": "a microwave link from the studio to the hill with the antenna", "OB van": "a truck with a switcher at a basketball game", "ENG crew": "a reporter with a camera on a news story"}, "It is the {k}.")

c.module(2, "Audio production: microphones, consoles, acoustics", "Audio production", "Open course notes on audio engineering and acoustics", r"""
Choose and place microphones
Work with dB, dBu, dBV, dBFS and headroom
Set gain, EQ and dynamics on a console
Compute reverberation time and room modes
""", r"""
Sound pressure level :: L=20\log_{10}\frac{p}{20\ \mu\mathrm{Pa}}
Level at a distance :: L_2=L_1-20\log_{10}\frac{d_2}{d_1}
Voltage level in dBu :: L_u=20\log_{10}\frac{V}{0.775}
Voltage level in dBV :: L_V=20\log_{10}V
Sum of equal sources :: L=L_1+10\log_{10}n
Output of a microphone :: V=S\cdot p
Reverberation time (Sabine) :: RT_{60}=\frac{0.161\,V}{A}
Total absorption :: A=\sum S_i\,\alpha_i
Room mode :: f=\frac{n\,c}{2L}
Three-to-one rule :: d_{between}\ge3\,d_{source}
Sound delay :: t=\frac{d}{343}
Gain reduction of a compressor :: \text{out}=T+\frac{\text{in}-T}{ratio}
""", r"""
Viewers forgive a poor picture for a short time, but they leave when the sound is bad.

# 2.1 Sound levels
@Sound pressure level
where: p = sound pressure in pascals; 1 Pa is 94 dB
@Level at a distance
@Sum of equal sources
where: n = number of equal, independent sources
@Sound delay
where: d = distance in metres. A speaker delay of more than about 30 ms is heard as an echo.

# 2.2 Microphones
| Type | How | Use
| **Dynamic** (moving coil) | coil in a magnet | loud sound, stage, interviews outside; tough
| **Condenser** | capacitor, needs 48 V **phantom power** | studio voice, detail
| Ribbon | thin metal strip | warm sound; delicate
| Electret lavalier | tiny condenser on the shirt | news, talk shows
| Shotgun | interference tube | booms, field sound
The **polar pattern** tells from where a microphone takes sound:
| Pattern | Picks up
| Omnidirectional | all directions
| **Cardioid** | mostly the front; least from behind
| Supercardioid, hypercardioid | narrower front, a little from behind
| Bidirectional (figure 8) | front and back, not the sides
!patterns | Polar patterns of microphones. | 560
@Output of a microphone
where: S = sensitivity (mV/Pa)
**Proximity effect:** directional microphones get more bass when they are very close.
@Three-to-one rule
Two microphones that hear the same voice with a small delay make a hollow sound (**comb filter**); this rule keeps it small.

# 2.3 Electric levels
@Voltage level in dBu
@Voltage level in dBV
| Level | Value
| Microphone | about −60 to −40 dBu
| Professional line | **+4 dBu** (1.23 V)
| Consumer line | −10 dBV (0.316 V)
| Digital full scale | 0 dBFS; nothing can go above it
**Balanced** lines (XLR, TRS) use two signal wires and a shield; noise that is equal on both wires cancels. **Headroom** is the space between the normal level and clipping. Broadcast tone is often at **−20 dBFS**.
**VU meters** show the average, peak meters show the peaks, and **LUFS** meters show loudness as we hear it.

# 2.4 The console
!console | One channel of an audio console. | 620
- **Gain (trim):** first set a healthy level without clipping.
- **High-pass filter:** cuts rumble below about 80 Hz.
- **Equalizer (EQ):** cut what disturbs before you boost.
- **Compressor:** makes loud parts softer; a **limiter** has a ratio of 10:1 or more.
- **Aux send:** to monitors and effects. **Bus:** a group of channels. **Fader:** the level in the mix.
@Gain reduction of a compressor
where: T = threshold (dB) ; ratio = for example 4 for 4:1, for input levels above T
A **mix-minus** is a mix without the caller's own voice, so the caller hears no echo.

# 2.5 Room acoustics
@Reverberation time (Sabine)
where: V = room volume (m³) ; A = total absorption (m² sabins)
@Total absorption
where: S_i = area of each surface ; \alpha_i = its absorption coefficient, 0 to 1
| Room | RT₆₀
| Voice booth, radio studio | 0.2 to 0.4 s
| TV studio | 0.4 to 0.7 s
| Concert hall | 1.8 to 2.2 s
@Room mode
where: c = 343 m/s ; L = length between two parallel walls ; n = 1, 2, 3 …
Avoid rooms with equal sides, because their modes fall together.
ex: a radio studio
6 × 5 × 3 m, wanted RT₆₀ of 0.3 s.
$ V&=90\ \mathrm{m^3}
$ A&=\frac{0.161(90)}{0.3}=48.3\ \mathrm{m^2}
ans: 48.3 sabins on 126 m² of surfaces: an average α of 0.38

tip: Key ideas
- Twice the distance: −6 dB. Twice the sources: +3 dB.
- +4 dBu = 1.23 V.
- Condenser microphones need phantom power.
- More absorption, shorter reverberation.

trap:
- 10 log for pressure and voltage; use 20 log.
- Letting digital audio reach 0 dBFS.
- Too many open microphones.
- Curing bad placement with EQ.
""", r"""
Which microphone needs phantom power? :: Condenser :: Dynamic moving coil :: Passive ribbon :: Carbon :: 48 V.
Which pattern takes sound mostly from the front? :: Cardioid :: Omnidirectional :: Figure 8 :: Spherical :: Heart shape.
Which microphone is best for a loud drum or an outdoor interview? :: Dynamic :: Ribbon :: Laboratory condenser :: Contact pickup :: It is tough.
Professional line level is :: +4 dBu :: −10 dBV :: −60 dBu :: 0 dBFS :: 1.23 V.
In digital audio, the highest possible level is :: 0 dBFS :: +4 dBu :: +20 dBFS :: −20 dBFS :: Above it the signal clips.
What does a balanced line cancel? :: Noise that is equal on both wires :: The music :: High frequencies :: The gain :: Common-mode rejection.
What is a mix-minus? :: The full mix without the listener's own voice :: A mix with less bass :: A mono mix :: The mix of the last show :: To prevent echo for a caller.
A limiter is a compressor with :: a very high ratio :: a ratio of 1:1 :: no threshold :: more reverb :: 10:1 or more.
The proximity effect makes a voice :: richer in bass :: thinner :: louder at 10 kHz only :: delayed :: At a very short distance.
RT60 is the time for sound to fall by :: 60 dB :: 6 dB :: 60% :: 3 dB :: After the source stops.
What makes the reverberation time shorter? :: More absorbing surfaces :: Harder walls :: A larger volume :: Glass windows :: RT = 0.161 V/A.
Comb filtering comes from :: two copies of a sound with a small delay :: too much gain :: phantom power :: a dirty fader :: Some frequencies cancel.
Which meter shows loudness as people hear it? :: LUFS meter :: Ohmmeter :: Lux meter :: Peak meter only :: Used for broadcast loudness.
Which console control is set first? :: Input gain :: Main fader :: Reverb :: Pan :: A healthy level without clipping.
A radio voice studio should have a reverberation time of about :: 0.3 s :: 2 s :: 5 s :: 0.01 s :: Clear and close speech.
""")
@c.t(2)
def splp(r):
    p = r.choice([.002, .01, .02, .05, .1, .2, .5, 1, 2, 10]); k = r.random() < .5; L_ = 20 * math.log10(p / 20e-6); return N(r"Find the sound pressure level of \(‹p›\) Pa.", L_, [L_ / 2, 20 * math.log10(p / 2e-6), L_ - 6, 20 * math.log10(p) + 60 if p != .001 else 50], "dB", r"\(20\log\frac{‹p›}{20\times10^{-6}}=\)‹ANS›.") if k else N(r"A condenser microphone has 20 mV/Pa. Find its output for a sound level of ‹round(L_)› dB.", 20 * 20e-6 * 10 ** (round(L_) / 20), [20 * 20e-6 * 10 ** (round(L_) / 10) if L_ < 50 else 20 * 20e-6 * 10 ** (round(L_) / 20) * 5, 20 * 20e-6 * 10 ** (round(L_) / 20) / 2, 20 * 20e-6 * 10 ** (round(L_) / 20) * 2, 20 * 20e-6 * 10 ** (round(L_) / 20) / 10], "mV", r"\(p=20\times10^{-6}\times10^{‹round(L_)›/20}=‹20e-6*10**(round(L_)/20)›\) Pa. Multiplied by 20 mV/Pa, this is ‹ANS›.")
@c.t(2)
def dst(r):
    a, b, L_ = r.choice([.2, .5, 1, 2]), r.choice([1, 2, 4, 5, 8, 10]), r.choice([70, 75, 80, 85, 90, 94]); 
    if a == b: return dst(r)
    d_ = 20 * math.log10(b / a); return N(r"A voice has ‹L_› dB at \(‹a›\) m. Find its level at ‹b› m (open space).", L_ - d_, [L_ - d_ / 2, L_ + d_ if abs(d_) > 2 else L_, L_ * a / b, L_ - d_ - 9], "dB", r"\(‹L_›-20\log\frac{‹b›}{‹a›}=\)‹ANS›.")
@c.t(2)
def dbu(r):
    v = r.choice([.001, .0025, .01, .05, .1, .316, .775, 1, 1.23, 2, 5]); k = r.random() < .5; L_ = 20 * math.log10(v / .775) if k else 20 * math.log10(v)
    if abs(L_) < 1: return dbu(r)
    return N(r"Find the level of \(‹v›\) V in ‹'dBu' if k else 'dBV'›.", L_, [L_ / 2, 20 * math.log10(v) if k and abs(20 * math.log10(v)) > .5 else 20 * math.log10(v / .775) if abs(20 * math.log10(v / .775)) > .5 else L_ + 10, L_ + 12, -L_], "dBu" if k else "dBV", r"\(20\log\frac{‹v›}{‹'0.775' if k else '1'›}=\)‹ANS›.")
@c.t(2)
def rts(r):
    a, b, h = r.choice([5, 6, 8, 10, 12, 15]), r.choice([4, 5, 7, 8, 10]), r.choice([3, 3.5, 4, 5, 6]); V = a * b * h; k = r.random() < .5; A = round(V * .161 / r.choice([.25, .3, .4, .5, .7, 1])); T = r.choice([.25, .3, .4, .5, .6]); return N(r"A studio of ‹a› × ‹b› × \(‹h›\) m has a total absorption of ‹A› m² sabins. Find its reverberation time.", .161 * V / A, [V / A * .049, .161 * A / V * 10, .161 * V / A * 2, .161 * V / A / 2], "s", r"\(V=‹V›\ \mathrm{m^3}\). \(\frac{0.161(‹V›)}{‹A›}=\)‹ANS›.") if k else N(r"A studio of ‹a› × ‹b› × \(‹h›\) m must have a reverberation time of ‹T› s. Find the needed absorption.", .161 * V / T, [.161 * V * T, V / T * .049, .161 * V / T * 2, .161 * V / T / 2], r"m^2", r"\(V=‹V›\ \mathrm{m^3}\). \(\frac{0.161(‹V›)}{‹T›}=\)‹ANS›.")
@c.t(2)
def mode(r):
    L_, n_ = r.choice([2.5, 3, 3.5, 4, 5, 6, 7, 8]), r.choice([1, 1, 2, 3]); return N(r"Find the ‹{1:'first',2:'second',3:'third'}[n_]› mode between two parallel walls that are \(‹L_›\) m apart (c = 343 m/s).", n_ * 343 / 2 / L_, [n_ * 343 / L_, n_ * 343 / 4 / L_, 343 / 2 / L_ * (n_ + 1), n_ * 34.3 / L_], "Hz", r"\(\frac{‹n_›(343)}{2(‹L_›)}=\)‹ANS›.")
@c.t(2)
def cmpq(r):
    T, R, x = r.choice([-10, -12, -15, -18, -20, -24]), r.choice([2, 3, 4, 5, 8, 10]), r.choice([4, 6, 8, 10, 12, 15]); i = T + x; v = T + x / R; return N(r"A compressor has a threshold of ‹T› dB and a ratio of ‹R›:1. Find the output for an input of ‹i› dB.", v, [i / R, T, i - x / R if R != 2 else i, T - x / R], "dB", r"The input is ‹x› dB above the threshold. \(‹T›+\frac{‹x›}{‹R›}=\)‹ANS›.") if abs(v) > .5 and abs(i) > .5 else cmpq(r)
@c.t(2)
def sumq(r):
    n_, L_ = r.choice([2, 3, 4, 5, 8, 10, 20]), r.choice([60, 65, 70, 72, 75, 80]); return N(r"One singer makes ‹L_› dB at a microphone. How loud are ‹n_› equal singers?", L_ + 10 * math.log10(n_), [L_ + 20 * math.log10(n_), L_ * n_, L_, L_ + n_ + 12], "dB", r"\(‹L_›+10\log‹n_›=\)‹ANS›.", )
@c.t(2)
def dly(r):
    d_ = r.choice([3.43, 6, 10, 12, 17, 20, 25, 30, 34.3, 50]); return N(r"A second loudspeaker stands \(‹d_›\) m in front of the main loudspeakers. Which delay brings the two sounds together (343 m/s)?", d_ / 343 * 1e3, [d_ * 3.43, d_ / 343 * 2e3, d_ / 343 * 500, d_ / 30], "ms", r"\(\frac{‹d_›}{343}=\)‹ANS›.")
@c.t(2)
def absq(r):
    a, b, d_, x, y = r.choice([20, 30, 40, 60]), r.choice([30, 50, 80, 100]), r.choice([20, 30, 40, 60]), r.choice([.6, .7, .8, .9]), r.choice([.05, .1, .2, .3]); A = a * x + b * y + d_ * .05; return N(r"A studio has ‹a› m² of acoustic panels (α = ‹x›), ‹b› m² of walls (α = ‹y›) and ‹d_› m² of hard floor (α = 0.05). Find the total absorption.", A, [a + b + d_, a * x, (a + b + d_) * (x + y + .05) / 3, A * 2], r"m^2", r"\(‹a›(‹x›)+‹b›(‹y›)+‹d_›(0.05)=\)‹ANS›.")
c.cases(2, "Which microphone fits best: {}?", {"Shotgun microphone": "voices in a film scene, with the microphone out of the picture", "Lavalier microphone": "a news reader who must have free hands", "Dynamic cardioid microphone": "a singer on a loud stage", "Large-diaphragm condenser": "a voice-over in a quiet booth", "Bidirectional microphone": "two people who sit face to face with one microphone"}, "The best fit is the {k}.")

c.module(3, "Video fundamentals: cameras, lighting, signals", "Video, cameras, lighting", "Open course notes on video engineering; ITU-R BT.601 and BT.709 overviews", r"""
Explain how a camera makes a color signal
Work with f-stops, focal length and angle of view
Set up three-point lighting and white balance
Read a waveform monitor and a vectorscope
""", r"""
Luma, standard definition :: Y=0.299R+0.587G+0.114B
Luma, high definition :: Y=0.2126R+0.7152G+0.0722B
Color difference signals :: C_B\propto B-Y,\quad C_R\propto R-Y
f-number :: N=\frac{f}{D}
Change of light between two f-stops :: \text{stops}=2\log_2\frac{N_2}{N_1}
Angle of view :: \theta=2\tan^{-1}\frac{w}{2f}
Mired value :: M=\frac{10^6}{T}
Light at a distance :: E=\frac{I}{d^2}
Bits per pixel with subsampling :: b=\text{depth}\times\{3,\ 2,\ 1.5\}
Hyperfocal distance :: H=\frac{f^2}{N\,c}
""", r"""
# 3.1 The camera
!camera | Signal path of a three-chip camera. | 600
Light goes through the lens, optical filters and a **prism**, which splits it into red, green and blue for three sensors. Cheaper cameras use one sensor with a color mosaic (**Bayer** pattern).
| Control | Changes
| **Iris (f-stop)** | light and depth of field
| **Shutter** | exposure time and motion blur
| **Gain (dB)** | brightness, but also noise; +6 dB = one stop
| **ND filter** | less light without a change of color
| White balance | makes white look white

# 3.2 Lens
@f-number
where: f = focal length ; D = diameter of the opening
Stops: f/1.4, 2, 2.8, 4, 5.6, 8, 11, 16. Each step **halves** the light.
@Change of light between two f-stops
@Angle of view
where: w = width of the image sensor
A long lens has a narrow view and a small **depth of field**. Depth of field also gets smaller with a larger opening and a shorter distance.
@Hyperfocal distance
where: c = circle of confusion. Focus here, and everything from H/2 to infinity looks sharp.

# 3.3 Color signals
The eye sees brightness more sharply than color, so TV sends **luma** Y and two color difference signals.
@Luma, standard definition
@Luma, high definition
where: R, G, B = values from 0 to 1 after gamma correction
@Color difference signals
@Bits per pixel with subsampling
where: \text{depth} = bits per sample; the factor is 3 for **4:4:4**, 2 for **4:2:2** (studio), 1.5 for **4:2:0** (home delivery)
!subs | Color sampling: which pixels keep their own color. | 560
ex: a yellow bar
R = 1, G = 1, B = 0 in HD.
$ Y&=0.2126+0.7152=0.928
ans: 92.8% brightness; blue alone has only 7.2%

# 3.4 Test instruments
| Instrument | Shows
| **Waveform monitor** | brightness: black at 0, white at 100 (IRE or %)
| **Vectorscope** | color: angle = hue, distance = saturation
| Color bars | known signal to set up the chain
| Picture monitor | the picture; must be calibrated
In 8-bit video, black is code **16** and white **235**; in 10-bit video, 64 and 940.

# 3.5 Lighting
| Light | Job
| **Key** | main light, about 45° to the side and above
| **Fill** | softens the shadows, opposite to the key
| **Back** | separates the person from the background
| Background | lights the set
!threep | Three-point lighting, seen from above. | 460
@Light at a distance
where: I = intensity (candela) ; E = lux
The color of light is given as a temperature:
| Source | Color temperature
| Candle | 1900 K
| Tungsten studio lamp | **3200 K**
| Daylight | **5600 K**
| Cloudy sky | 6500 to 7500 K
@Mired value
where: T = color temperature in kelvin. A color filter shifts light by a fixed number of mireds.
Judge a lamp also by its **CRI** or TLCI: 90 or more is good for skin. Key-to-fill ratios: 2:1 for news, 4:1 or more for drama.

tip: Key ideas
- Each full stop: two times the light.
- +6 dB of gain = one stop.
- 3200 K inside, 5600 K outside.
- Waveform for brightness, vectorscope for color.

trap:
- A larger f-number taken as a larger opening.
- Mixing daylight and tungsten without filters.
- High gain in place of more light.
- Trusting an uncalibrated monitor.
""", r"""
Going from f/2.8 to f/4 makes the light :: half :: double :: one quarter :: the same :: One stop.
Which light softens the shadows of the key light? :: Fill light :: Back light :: Background light :: Practical lamp :: On the other side of the camera.
Which light separates a person from the background? :: Back light :: Key light :: Fill light :: House light :: From behind and above.
The color temperature of studio tungsten light is :: 3200 K :: 5600 K :: 1900 K :: 9300 K :: Warm.
The color temperature of daylight is about :: 5600 K :: 3200 K :: 2000 K :: 10,000 K :: Bluer.
Which instrument shows hue and saturation? :: Vectorscope :: Waveform monitor :: Lux meter :: Multimeter :: Angle and distance.
Which instrument shows the brightness of a video signal? :: Waveform monitor :: Vectorscope :: VU meter :: Spectrum analyzer :: 0 to 100.
Which color contributes most to luma? :: Green :: Blue :: Red :: Magenta :: 0.7152 in HD.
Which sampling is usual in studio HD? :: 4:2:2 :: 4:1:1 :: 4:0:0 :: 1:1:1 :: Half the color samples.
Which sampling is usual for home delivery? :: 4:2:0 :: 4:4:4 :: 4:2:2 :: 8:8:8 :: One quarter of the color samples.
An ND filter :: lowers the light without a change of color :: makes the picture bluer :: raises the gain :: removes reflections :: Neutral density.
A long focal length gives :: a narrow view :: a wide view :: more depth of field :: more light always :: Telephoto.
A gain of +6 dB makes the video signal :: 2 times larger :: 6 times larger :: 4 times larger :: half :: One stop.
Which makes the depth of field larger? :: A higher f-number :: A longer lens :: A shorter distance :: A larger opening :: A small opening.
In 8-bit video, black and white are at the codes :: 16 and 235 :: 0 and 100 :: 64 and 940 :: 1 and 256 :: Limited range.
A cinematic, dramatic look uses a key-to-fill ratio that is :: high :: 1:1 :: zero :: negative :: Dark shadows.
""")
FS = [1.4, 2, 2.8, 4, 5.6, 8, 11, 16, 22]
@c.t(3)
def lumq(r):
    s, k = r.choice([("SD", (.299, .587, .114)), ("HD", (.2126, .7152, .0722))]); R, G, B = [r.choice([0, .2, .4, .5, .6, .75, .8, 1]) for _ in range(3)]
    if len({R, G, B}) < 2: return lumq(r)
    k2 = (.299, .587, .114) if s == "HD" else (.2126, .7152, .0722); f = lambda k: k[0] * R + k[1] * G + k[2] * B; return N(r"A pixel has R = ‹R›, G = ‹G› and B = ‹B›. Find its luma in ‹s› (‹'BT.601' if s=='SD' else 'BT.709'›).", f(k), [f(k2), (R + G + B) / 3, k[0] * B + k[1] * G + k[2] * R, f(k) / 2], "", r"\(‹k[0]›(‹R›)+‹k[1]›(‹G›)+‹k[2]›(‹B›)=\)‹ANS›.")
@c.t(3)
def fst(r):
    i, j = r.sample(range(9), 2); d_ = j - i; a, b = FS[i], FS[j]; v = 2.0 ** -d_; return Mc(r"The iris goes from f/‹a› to f/‹b›. What happens to the light?", [f"It becomes {2**abs(d_)} times {'smaller' if d_ > 0 else 'larger'}", f"It becomes {2**abs(d_)} times {'larger' if d_ > 0 else 'smaller'}", f"It becomes {abs(d_) if abs(d_) > 2 else abs(d_) + 2} times {'smaller' if d_ > 0 else 'larger'}", f"It becomes {2**(abs(d_)+1)} times {'smaller' if d_ > 0 else 'larger'}"], r"This is ‹abs(d_)› ‹'stop' if abs(d_)==1 else 'stops'›. Each stop is a factor of 2: \(2^{‹abs(d_)›}=‹2**abs(d_)›\).")
@c.t(3)
def aov(r):
    w, f = r.choice([(8.8, "2/3-inch"), (4.8, "1/3-inch"), (6.4, "1/2-inch"), (36, "full-frame"), (13.2, "1-inch")]); F_ = r.choice([4, 8, 10, 16, 24, 35, 50, 85, 100]); v = 2 * math.degrees(math.atan(w / 2 / F_)); return N(r"A camera has a ‹f› sensor (‹w› mm wide) and a ‹F_› mm lens. Find the horizontal angle of view.", v, [v / 2, 2 * math.degrees(math.atan(w / F_)), math.degrees(math.atan(w / F_)) * .8, v * 1.5], r"^\circ", r"\(2\tan^{-1}\frac{‹w›}{2(‹F_›)}=\)‹ANS›.")
@c.t(3)
def fno(r):
    f, N_ = r.choice([10, 24, 35, 50, 85, 100, 200]), r.choice([1.4, 2, 2.8, 4, 5.6, 8]); k = r.random() < .5; D = f / N_; return N(r"A ‹f› mm lens is set to f/‹N_›. Find the diameter of its opening.", D, [f * N_, N_ / f * 100, D / 2, D * 1.41], "mm", r"\(\frac{‹f›}{‹N_›}=\)‹ANS›.") if k else N(r"A ‹f› mm lens has an opening of \(‹D›\) mm. Find its f-number.", N_, [1 / N_, N_ * 2, N_ / 2, N_ * 1.41], "", r"\(\frac{‹f›}{‹D›}=\)‹ANS›.")
@c.t(3)
def mird(r):
    a, b = r.choice([(3200, 5600), (5600, 3200), (3200, 4300), (5600, 6500), (2800, 3200), (6500, 5600), (4300, 5600), (3000, 5600)]); k = r.random() < .4; v = 1e6 / b - 1e6 / a; return N(r"Find the mired value of ‹a› K.", 1e6 / a, [a / 1e3 * 10, 1e7 / a, 1e6 / a / 2, 1e6 / a * 1.5], "mired", r"\(\frac{10^6}{‹a›}=\)‹ANS›.") if k else N(r"A filter must change light from ‹a› K to ‹b› K. Find its mired shift.", v, [-v, (b - a) / 10, 1e6 / b, v * 2], "mired", r"\(\frac{10^6}{‹b›}-\frac{10^6}{‹a›}=\)‹ANS›.")
@c.t(3)
def luxq(r):
    I_, d_ = r.choice([2000, 5000, 8000, 12000, 20000, 30000]), r.choice([2, 2.5, 3, 4, 5, 6]); k = r.random() < .5; E = I_ / d_ / d_; e2 = r.choice([1.5, 2, 3]); return N(r"A studio lamp has ‹cm(I_)› cd toward the presenter at \(‹d_›\) m. Find the illuminance.", E, [I_ / d_, E / 2, E * 2, I_ / d_ ** 3], "lux", r"\(\frac{‹I_›}{‹d_›^2}=\)‹ANS›.") if k else N(r"A lamp gives \(‹E›\) lux at \(‹d_›\) m. Find the illuminance when it moves to \(‹d_*e2›\) m.", E / e2 ** 2, [E / e2, E * e2, E * e2 ** 2, E / e2 ** 2 / 2], "lux", r"\(‹E›\left(\frac{‹d_›}{‹d_*e2›}\right)^2=\)‹ANS›.")
@c.t(3)
def sbs(r):
    s, k = r.choice([("4:4:4", 3), ("4:2:2", 2), ("4:2:0", 1.5)]); b = r.choice([8, 10, 12]); W, H = r.choice([(1920, 1080), (1280, 720), (3840, 2160), (720, 480)]); return N(r"How large is one ‹W› × ‹H› frame with ‹b›-bit ‹s› sampling?", W * H * b * k / 8 / 1e6, [W * H * b * k / 1e6, W * H * b * (3 if k != 3 else 1.5) / 8 / 1e6, W * H * b / 8 / 1e6, W * H * b * k / 16 / 1e6], "MB", r"One pixel needs \(‹b›(‹k›)=‹b*k›\) bits. \(\frac{‹W›(‹H›)(‹b*k›)}{8}=\)‹ANS›.")
@c.t(3)
def hyp(r):
    f, N_, c_ = r.choice([(24, 8, .03), (35, 8, .03), (50, 11, .03), (10, 5.6, .011), (16, 8, .015), (50, 5.6, .03), (24, 11, .03), (35, 16, .03)]); v = f * f / N_ / c_ / 1e3; return N(r"A ‹f› mm lens is at f/‹N_›, with a circle of confusion of ‹c_› mm. Find the hyperfocal distance.", v, [v / 2, f / N_ / c_ / 100, v * 2, v / f * 10], "m", r"\(\frac{‹f›^2}{‹N_›(‹c_›)}=\)‹ANS›.")
@c.t(3)
def lvc(r):
    p, b = r.choice([10, 20, 25, 40, 50, 60, 70, 75, 90]), r.choice([8, 10]); lo, hi = (16, 235) if b == 8 else (64, 940); v = round(lo + (hi - lo) * p / 100); return I(r"In ‹b›-bit video, black is ‹lo› and white is ‹hi›. Which code is a ‹p›% level (nearest)?", v, [round(p / 100 * (2 ** b - 1)), round((hi - lo) * p / 100), round(hi * p / 100)], "", r"\(‹lo›+(‹hi›-‹lo›)(‹p/100›)\approx\)‹ANS›.")
c.cases(3, "Which control solves it: {}?", {"ND filter": "too much sunlight, but the background must stay blurred", "White balance": "a white shirt looks orange", "Higher shutter speed": "a fast ball is a blurred line", "Fill light": "one half of the face is black", "Polarizing filter": "reflections on a glass window"}, "Use the {k}.")

c.module(4, "Studio design and facilities", "Studio design", "Open course notes on studio acoustics, lighting and electrical design", r"""
Plan the rooms of a TV or radio station
Reach a low noise level with isolation and quiet air
Compute lighting power, current and cooling
Design clean power and grounding
""", r"""
Mass law for a wall :: TL=20\log_{10}(f\,m)-47
Noise that gets through :: L_{in}=L_{out}-TL
Lighting power :: P=p\cdot A
Current of the lighting load :: I=\frac{P}{V\,PF}
Three-phase current :: I=\frac{P}{\sqrt3\,V_L\,PF}
Cooling load in tons :: TR=\frac{P_{heat}}{3.517}
Air flow for cooling :: q=\frac{Q}{1.2\,\Delta T}
Air speed in a duct :: v=\frac{q}{A}
Weight on the grid :: W_{total}=n(w_{lamp}+w_{clamp})
Loss of a coaxial cable :: L=\frac{a\,l}{100}
""", r"""
# 4.1 Rooms of a station
!plan | Rooms of a small television station. | 560
| Room | Needs
| **Studio** | high ceiling, quiet, flat floor, lighting grid
| **Control room (gallery)** | monitors, switcher, audio console, intercom
| Equipment room (**CAR**, central apparatus room) | racks, cooling, clean power
| Master control | playout, monitoring, 24 hours
| Edit suites, voice booth | quiet, calibrated monitors
| Make-up, storage, scene dock | wide doors, near the studio
A good TV studio has 4 to 6 m or more under the **grid**, so lamps stay out of the picture. The floor must be very smooth for moving cameras. A **cyclorama** is a curved wall with no visible corners.

# 4.2 Quiet rooms
| Curve | Place
| NC-15 to 20 | recording, radio drama
| **NC-20 to 25** | TV and radio studios
| NC-30 to 35 | control rooms, offices
@Mass law for a wall
where: f = frequency (Hz) ; m = mass of one square metre of the wall (kg/m²)
Twice the mass gives only **+6 dB**. Better: two separate walls with air and mineral wool between them, a **floating floor**, and a **sound lock** (two doors with a small room between them). Seal every gap: a tiny hole spoils a heavy wall.
@Noise that gets through
**Isolation** (keeping noise out) needs mass and air gaps. **Absorption** (less echo inside) needs soft, porous material. Foam does not stop noise from the street.

# 4.3 Lighting power
@Lighting power
where: p = power for one square metre: 300 to 500 W/m² with tungsten, 50 to 100 W/m² with LED ; A = area of the set
@Current of the lighting load
@Three-phase current
where: V_L = line voltage
@Weight on the grid
Dimmers cut the waveform and make noise, so lighting gets its own transformer and its own cables, far from audio cables. Lamps are controlled with **DMX512**.

# 4.4 Cooling
Nearly all electric power in a studio becomes heat. A person adds about 100 to 130 W.
@Cooling load in tons
where: P_{heat} = total heat (kW)
@Air flow for cooling
where: Q = heat in watts ; q = air in L/s ; \Delta T = temperature difference of the air
@Air speed in a duct
Air must move **slowly** (below about 2 to 2.5 m/s near the studio) through large, lined ducts, or it makes noise.
ex: a news studio
LED lights 6 kW, cameras and monitors 3 kW, 10 people at 120 W.
$ P&=6+3+1.2=10.2\ \mathrm{kW}
$ TR&=\frac{10.2}{3.517}=2.9
ans: about 3 tons, plus the heat through the walls

# 4.5 Power, ground and cables
- **Technical power:** separate circuits, UPS for control rooms, generator for the whole station.
- **Star ground:** all grounds meet at one point, so no hum loops appear.
- Audio and power cables cross at 90° and do not run side by side.
- **Loss of a cable** grows with length and frequency:
@Loss of a coaxial cable
where: a = loss for 100 m at the given frequency (dB) ; l = length (m)
| Signal | Usual cable limit
| 3G-SDI | about 100 m of good 75 Ω coax
| 12G-SDI | about 50 to 70 m
| Gigabit Ethernet | 100 m of Cat 5e or 6
| Fiber | many kilometres
**Intercom** (talkback) connects director, cameras, sound and lights. **Tally** lamps show which camera is on air.

tip: Key ideas
- Isolation needs mass; absorption needs soft material.
- LED light needs about one fifth of the power and cooling.
- Slow air is quiet air.
- One ground point.

trap:
- Foam against street noise.
- Forgetting the heat of people and monitors.
- Lights and audio on the same circuit.
- A sprinkler or lift motor next to the studio.
""", r"""
What stops street noise best? :: Heavy, sealed double walls :: Thin foam :: Curtains :: Paint :: Mass and air gap.
What does soft, porous material on the walls do? :: It shortens the echo in the room :: It blocks trucks outside :: It cools the room :: It grounds the equipment :: Absorption.
A curved background wall without visible corners is a :: cyclorama :: grid :: tally :: gallery :: Often white, blue or green.
What does the tally lamp show? :: Which camera is on air :: The room temperature :: The sound level :: The fire exit :: Red light on the camera.
What is CAR in a station? :: Central apparatus room :: Camera assistant room :: Car park :: Control of audio reverb :: Racks and cooling.
Doubling the mass of a wall improves its isolation by about :: 6 dB :: 3 dB :: 20 dB :: 60 dB :: Mass law.
A usual noise criterion for a TV studio is :: NC-20 to 25 :: NC-50 :: NC-60 to 70 :: NC-0 :: Very quiet.
Why should studio air move slowly? :: To avoid noise :: To save gas :: To cool less :: To move the scenery :: Large lined ducts.
Which protocol controls studio lights? :: DMX512 :: RS-170 :: AES3 :: Dante :: 512 channels in one universe.
Why use a star ground? :: To avoid hum loops :: To raise the voltage :: To save copper :: To dim the lights :: One ground point.
What is a sound lock? :: Two doors with a small room between them :: A locked mixer :: A noise gate :: A soundproof camera :: Noise does not enter.
Where do the lamps of a TV studio hang? :: From the lighting grid :: On the console :: Under the floor :: On the antenna :: 4 to 6 m high.
Which light needs the least power for the same brightness? :: LED :: Tungsten :: Candle :: Halogen :: Also less cooling.
The director talks to the camera operators over the :: intercom :: program audio :: STL :: teleprompter :: Also called talkback.
A teleprompter lets the presenter :: read the text while looking at the lens :: hear the director :: change the lights :: zoom the camera :: A half-mirror in front of the lens.
""")
@c.t(4)
def mass(r):
    m, f = r.choice([10, 25, 50, 100, 200, 400]), r.choice([125, 250, 500, 1000]); v = 20 * math.log10(m * f) - 47
    if v < 8: return mass(r)
    return N(r"A wall has ‹m› kg/m². Estimate its transmission loss at ‹f› Hz with the mass law.", v, [v + 47, 10 * math.log10(m * f), v + 12, v / 2], "dB", r"\(20\log(‹f›\times‹m›)-47=\)‹ANS›.")
@c.t(4)
def nin(r):
    a, t, g = r.choice([75, 80, 85, 90, 95]), r.choice([40, 45, 50, 55, 60]), r.choice([20, 25, 30]); k = r.random() < .5; return N(r"There are ‹a› dB outside a studio, and the wall has a transmission loss of ‹t› dB. Find the level inside.", a - t, [a + t, a, t, (a - t) / 2], "dB", r"\(‹a›-‹t›=\)‹ANS›.") if k else N(r"There are ‹a› dB outside. Inside, the studio needs ‹g› dB. Find the needed transmission loss.", a - g, [a + g, a, g, (a - g) / 2], "dB", r"\(‹a›-‹g›=\)‹ANS›.")
@c.t(4)
def lpw(r):
    a, b, p = r.choice([6, 8, 10, 12, 15]), r.choice([5, 6, 8, 10]), r.choice([60, 80, 100, 300, 400]); P_ = a * b * p / 1e3; V, pf = 230, r.choice([.9, .95, 1]); k = r.choice([0, 1, 2]); return [N(r"A set of ‹a› m × ‹b› m is lit with ‹p› W/m². Find the lighting power.", P_, [a * b * p / 1e2, (a + b) * p / 1e3, P_ / 2, P_ * 2], "kW", r"\(‹a›(‹b›)(‹p›)=\)‹ANS›."), N(r"Studio lights take \(‹P_›\) kW at 230 V (one phase) with a power factor of ‹pf›. Find the current.", P_ * 1e3 / V / pf, [P_ * 1e3 / V * pf if pf < 1 else P_ * 5, P_ * 1e3 / V / math.sqrt(3), P_ * 1e3 / 110, P_ / V * 100], "A", r"\(\frac{‹P_›\times10^3}{230(‹pf›)}=\)‹ANS›."), N(r"Studio lights take \(‹P_›\) kW from a balanced three-phase line of 400 V with a power factor of ‹pf›. Find the line current.", P_ * 1e3 / math.sqrt(3) / 400 / pf, [P_ * 1e3 / 400 / pf, P_ * 1e3 / 3 / 400 / pf, P_ * 1e3 * math.sqrt(3) / 400, P_ * 1e3 / math.sqrt(3) / 230 / pf * 2], "A", r"\(\frac{‹P_›\times10^3}{\sqrt3(400)(‹pf›)}=\)‹ANS›.")][k]
@c.t(4)
def coolq(r):
    a, b, n_ = r.choice([4, 6, 10, 15, 20, 30]), r.choice([2, 3, 5]), r.choice([5, 10, 20, 50]); P_ = a + b + n_ * .12; return N(r"A studio has ‹a› kW of lights, ‹b› kW of equipment and ‹n_› people (120 W each). Find the cooling in tons of refrigeration (1 TR = 3.517 kW).", P_ / 3.517, [P_, (a + b) / 3.517 if n_ >= 20 else P_ * 3.517, a / 3.517 * .7, P_ / 12], "TR", r"\(‹a›+‹b›+‹n_›(0.12)=‹P_›\) kW. \(\frac{‹P_›}{3.517}=\)‹ANS›.")
@c.t(4)
def airq(r):
    Q_, d_, A = r.choice([5, 8, 10, 15, 20]), r.choice([8, 10, 12]), r.choice([.3, .4, .5, .8, 1]); q = Q_ * 1e3 / 1.2 / d_; k = r.random() < .5; return N(r"Air that is ‹d_› °C cooler than the studio must carry away ‹Q_› kW. Find the air flow.", q, [Q_ * 1e3 * 1.2 / d_, Q_ * 1e3 / d_, q / 2, q * 3.517], "L/s", r"\(\frac{‹Q_›\times10^3}{1.2(‹d_›)}=\)‹ANS›.") if k else N(r"\(‹q›\) L/s of air flow through a duct of ‹A› m². Find the air speed.", q / 1e3 / A, [q / 1e3 * A if A != 1 else q / 500, q / 100 / A, q / 1e3 / A / 2, q / 1e3 / A * 3], "m/s", r"\(\frac{‹q/1e3›}{‹A›}=\)‹ANS›.")
@c.t(4)
def grid(r):
    n_, a, b, L_ = r.choice([8, 12, 20, 30, 40]), r.choice([4, 6, 8, 12]), r.choice([1, 1.5, 2]), r.choice([250, 400, 500]); k = r.random() < .5; v = n_ * (a + b); m = int(L_ // (a + b)); return N(r"‹n_› lamps of ‹a› kg hang on clamps of \(‹b›\) kg. Find the weight on the grid.", v, [n_ * a, n_ * a + b, v / 2, v * 1.5], "kg", r"\(‹n_›(‹a›+‹b›)=\)‹ANS›.") if k else I(r"A lighting pipe may carry ‹L_› kg. How many lamps of ‹a› kg with clamps of ‹b› kg can hang on it?", m, [m + 1, int(L_ // a), m - 3], "lamps", r"‹L_› ÷ ‹a+b› = ‹L_/(a+b)›, rounded down: ‹ANS›.")
@c.t(4)
def cabl(r):
    a, l = r.choice([18, 20, 23, 27, 30]), r.choice([25, 40, 60, 80, 90]); mx = r.choice([20, 30, 40]); k = r.random() < .5; return N(r"A coaxial cable loses ‹a› dB in 100 m at the SDI frequency. Find the loss of ‹l› m.", a * l / 100, [a * 100 / l, a * l / 1000, a * l / 50, a], "dB", r"\(\frac{‹a›(‹l›)}{100}=\)‹ANS›.") if k else N(r"A receiver can equalize ‹mx› dB. The cable loses ‹a› dB in 100 m. Find the longest cable.", mx / a * 100, [a / mx * 100, mx * a / 10, mx / a * 50, mx / a * 200], "m", r"\(\frac{‹mx›}{‹a›}(100)=\)‹ANS›.")
@c.t(4)
def ledsv(r):
    a, b, h, t = r.choice([10, 20, 30]), r.choice([2, 4, 5, 6]), r.choice([1000, 1500, 2000, 3000]), r.choice([10, 11, 12]); return N(r"A studio changes from ‹a› kW of tungsten light to ‹b› kW of LED light. The lights run ‹cm(h)› h a year at ₱‹t› per kWh. Find the saving in a year, in thousand pesos (without cooling).", (a - b) * h * t / 1e3, [a * h * t / 1e3, b * h * t / 1e3, (a - b) * h / 1e3, (a - b) * h * t / 2e3], "thousand\\ pesos", r"\((‹a›-‹b›)(‹h›)(‹t›)=\)‹ANS›.")
c.cases(4, "Which room or part is this: {}?", {"Sound lock": "two heavy doors with a small space between them", "Cyclorama": "the curved green wall behind the presenter", "Central apparatus room": "racks with servers, routers and cooling", "Lighting grid": "pipes under the ceiling that carry the lamps", "Production control room": "the director sits in front of a wall of monitors", "Voice booth": "a tiny, very quiet room for one speaker"}, "It is the {k}.")
