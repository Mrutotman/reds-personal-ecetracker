from comm3_core import *

# ---------------------------------------------------------------- M1
c.module(1, "Introduction: networks, configurations and topology", "Networks & topology", "Tomasi: Introduction to Data Communications; Frenzel Ch. 11, 12", r"""
Name the parts of a data communications circuit and the groups that make standards
Tell the circuit configurations, topologies and network sizes apart
Relate bandwidth, signal-to-noise ratio, bit rate and baud
Find transmission time, propagation time and the number of links in a network
""", r"""
Hartley's law :: I\propto B\,t
Nyquist bit rate, noiseless channel :: f_b=2B\log_2M
Shannon limit for information capacity :: I=B\log_2\!\left(1+\frac SN\right)=3.32\,B\log_{10}\!\left(1+\frac SN\right)
Bits per signalling element :: N=\log_2M,\qquad M=2^N
Baud :: \text{baud}=\frac{1}{t_s}=\frac{f_b}{N}
Transmission time :: t_t=\frac{\text{bits}}{f_b}
Propagation time :: t_p=\frac{d}{v}
Links in a full mesh :: \text{links}=\frac{n(n-1)}{2},\qquad\text{ports per station}=n-1
Links in other topologies :: \text{star}=n,\qquad\text{ring}=n
""", r"""
**Data** are facts stored in digital form. **Data communications** is moving that digital information from one place to another. Humans used it long before computers: the telegraph code of Samuel Morse (1837) was already digital.

# 1.1 The parts of a circuit
A basic two-station circuit has five parts: **source**, **transmitter**, **transmission medium**, **receiver** and **destination**. In practice the end equipment is called the **DTE** (data terminal equipment, for example a computer) and the box that connects it to the line is the **DCE** (data communications equipment, for example a modem).
!circuit | A two-station data communications circuit. | 600
A **protocol** is the set of rules for an orderly exchange. It has three parts.
- **Syntax**: the structure or format of the data.
- **Semantics**: the meaning of each group of bits, and what to do about it.
- **Timing**: when to send, and how fast.
A **connection-oriented** protocol sets up a logical link first and acknowledges the data, like a phone call. A **connectionless** protocol just sends, like a letter.

# 1.2 Standards organizations
| Group | Work
| ISO | world standards; the OSI model
| ITU-T (was CCITT) | V series (modems), X series (public data networks), I and Q series (ISDN)
| IEEE | LAN standards (802 series)
| ANSI | the United States member of ISO
| EIA / TIA | connectors and electrical interfaces, such as RS-232
| IETF, IAB, IRTF | Internet protocols, architecture and research

# 1.3 Configurations and topologies
- **Point-to-point (two-point)**: only two stations share the link.
- **Multipoint (multidrop)**: three or more stations share one link. A **primary** controls the **secondaries**.
The **physical topology** is how the cables run. The **logical topology** is how the data flow.
!topo | Five network topologies. | 640
| Topology | Strong point | Weak point
| Star | easy to add stations and to find faults | the centre is a single point of failure
| Bus | little cable | one break stops the network; collisions
| Ring | orderly access, no collisions | one broken station can stop it
| Mesh | many paths, very reliable | many cables and ports
| Hybrid | a mix fits large sites | more complex
@Links in a full mesh
@Links in other topologies
where: n = number of stations (a star also has a central device)
ex: how many cables?
Eight computers are joined in a full mesh.
$ \text{links}&=\frac{8(8-1)}{2}=28
$ \text{ports per computer}&=8-1=7
ans: 28 links and 56 ports. A star needs only 8 links.

# 1.4 Network sizes and models
| Name | Covers
| PAN | a few metres around one person
| LAN | a room, a building or a campus
| MAN | a city
| WAN | a country or several countries
| GAN | the whole world
| Backbone (BN) | joins LANs inside a building or campus
In a **peer-to-peer** network every computer can ask for and give services. In a **client/server** network a dedicated server gives the services. The usual parts are end stations, interface cards (NIC), media, repeaters and hubs (layer 1), bridges and switches (layer 2), and routers (layer 3).

# 1.5 How fast can a channel be?
Information grows with bandwidth and time.
@Hartley's law
Without noise, two signal changes fit in each cycle of bandwidth, and each change can carry more than one bit.
@Nyquist bit rate, noiseless channel
where: B = bandwidth (Hz) ; M = number of signal levels or conditions ; f_b = bit rate (bps)
@Bits per signalling element
**Baud** is the number of signal changes in a second. It equals the bit rate only when each change carries one bit.
@Baud
where: t_s = time of one signalling element (s)
Noise sets a limit that no number of levels can beat.
@Shannon limit for information capacity
where: S/N = signal-to-noise **power ratio**, not in decibels
ex: telephone channel
A voice channel has B = 2.7 kHz and S/N = 30 dB. Find the Shannon limit and the M needed to reach it.
$ \frac SN&=10^{30/10}=1000
$ I&=2700\log_2(1001)=‹2700*math.log2(1001)›\ \mathrm{bps}
$ N&=\frac{‹2700*math.log2(1001)›}{2(2700)}=4.98\ \text{bits per change}
ans: about 26.9 kbps, using about 32 conditions

# 1.6 Two kinds of delay
@Transmission time
@Propagation time
where: d = distance (m) ; v = speed in the medium (m/s), about 2×10⁸ in cable
Transmission time depends on the message and the bit rate. Propagation time depends only on distance.
ex: total time
A 1500-byte packet goes through 200 km of fiber at 10 Mbps. Take v = 2×10⁸ m/s.
$ t_t&=\frac{1500(8)}{10\times10^6}=1.2\ \mathrm{ms}
$ t_p&=\frac{200\times10^3}{2\times10^8}=1\ \mathrm{ms}
ans: the last bit arrives after 2.2 ms
**Serial** transmission sends one bit at a time on one path. **Parallel** sends all the bits of a character together on many paths. It is faster for the same clock, but it is used only over short distances.

tip: Key ideas
- Protocol = syntax + semantics + timing.
- Mesh: n(n − 1)/2 links.
- Nyquist needs M; Shannon needs S/N as a ratio.
- Bit rate = baud × bits per symbol.

trap:
- Putting decibels directly into Shannon's formula.
- Using log₁₀ in place of log₂ without the factor 3.32.
- Calling bps and baud the same thing.
- Forgetting to change bytes to bits.
""", r"""
The set of rules for an orderly exchange of data is called a :: protocol :: topology :: medium :: modem :: It defines syntax, semantics and timing.
Which part of a protocol describes the format of the data? :: Syntax :: Semantics :: Timing :: Topology :: Semantics gives the meaning of the bits.
Which organization developed the seven-layer OSI model? :: ISO :: IEEE :: EIA :: ANSI :: ISO is the International Organization for Standardization.
Which organization is responsible for the 802 series of LAN standards? :: IEEE :: ITU-T :: ISO :: EIA :: For example 802.3 (Ethernet) and 802.11 (Wi-Fi).
A link shared by three or more stations is :: multipoint :: point-to-point :: simplex :: parallel :: It is also called multidrop.
In which topology does every station connect to one central device? :: Star :: Bus :: Ring :: Mesh :: The centre is usually a switch or a hub.
Which topology gives the most alternative paths between stations? :: Mesh :: Star :: Bus :: Ring :: In a full mesh every pair has its own link.
A network that covers a city is a :: MAN :: LAN :: WAN :: PAN :: MAN is a metropolitan area network.
A computer or terminal at the end of a data circuit is called :: DTE :: DCE :: modem :: UART :: The modem or line unit is the DCE.
The number of signal changes per second on the line is the :: baud :: bit rate :: bandwidth :: throughput :: It equals the bit rate only if each change carries one bit.
According to Hartley's law, information is proportional to :: bandwidth and time :: power and distance :: bandwidth only :: signal level only :: \(I\propto B\,t\).
Which protocol type sets up a logical connection before it sends data? :: Connection-oriented :: Connectionless :: Broadcast :: Simplex :: It also acknowledges what was received.
Moving a file over a longer cable at the same bit rate changes the :: propagation time :: transmission time :: number of bits :: baud :: Transmission time depends on the message size and the bit rate.
A network in which any computer can be both client and server is :: peer-to-peer :: client/server :: a backbone :: a multidrop line :: There is no dedicated server.
""")

@c.t(1)
def mesh(r):
    n = r.randint(4, 30); k = r.random() < .6; v = n * (n - 1) / 2 if k else n * (n - 1)
    return N(r"‹n› stations are joined in a full mesh. How many ‹'links' if k else 'ports (interfaces) in all'› are needed?", v, [n * (n - 1) if k else n * (n - 1) / 2, n, n * n, n * (n + 1) / 2, n - 1], "", r"\(\text{links}=\frac{n(n-1)}{2}=\frac{‹n›(‹n-1›)}{2}=‹n*(n-1)/2›\). " + ("The answer is ‹ANS›." if k else r"Each link uses two ports. The answer is ‹ANS›."), 6)
@c.t(1)
def addn(r):
    n = r.randint(4, 20); return N(r"A full mesh has ‹n› stations. How many new links are needed to add one more station?", n, [n + 1, n - 1, n * (n - 1) / 2, 1, 2 * n], "", r"The new station must connect to every old one. The answer is ‹ANS›.")
@c.t(1)
def shan(r):
    B, s = r.choice([2.7, 3, 3.1, 4, 10, 20, 48, 200]), r.choice([10, 15, 20, 25, 30, 35, 40]); R = 10 ** (s / 10); v = B * math.log2(1 + R)
    return N(r"A channel has a bandwidth of \(‹B›\) kHz and a signal-to-noise ratio of \(‹s›\) dB. Find its Shannon capacity.", v, [B * math.log2(1 + s), B * math.log10(1 + R), 2 * v, B * s, v / 2], "kbps", r"\(\frac SN=10^{‹s/10›}=‹R›\). \(I=B\log_2(1+\frac SN)=‹B›\log_2(‹1+R›)=\)‹ANS›.")
@c.t(1)
def nyqm(r):
    B, M = r.choice([2.7, 3, 3.1, 4, 6, 10, 20]), r.choice([2, 4, 8, 16, 32, 64]); n = math.log2(M); v = 2 * B * n
    return N(r"A noiseless channel has \(B=‹B›\) kHz. Find the highest bit rate with ‹M› signal levels.", v, [B * n, 2 * B * M, 2 * B if M > 2 else 4 * B, B * M, v + 2 * B], "kbps", r"\(f_b=2B\log_2M=2(‹B›)\log_2‹M›=2(‹B›)(‹n›)=\)‹ANS›.")
@c.t(1)
def snrq(r):
    B, e = r.choice([2.7, 3, 4, 10, 20]), r.choice([3, 4, 5, 6, 7, 8]); I = B * e; R = 2 ** e - 1; v = db(R)
    return N(r"What signal-to-noise ratio does a \(‹B›\) kHz channel need for a capacity of \(‹I›\) kbps?", v, [R, 10 * math.log10(e), v / 2, 20 * math.log10(R), v + 3], "dB", r"\(\frac SN=2^{I/B}-1=2^{‹e›}-1=‹R›\). \(10\log_{10}‹R›=\)‹ANS›.")
@c.t(1)
def baudq(r):
    M, fb = r.choice([4, 8, 16, 32, 64, 256]), r.choice([1200, 2400, 4800, 9600, 14400, 19200]); n = int(math.log2(M)); k = r.random() < .5; v = fb / n if k else fb * n
    return N(r"A signal has ‹M› possible conditions. Its ‹'bit rate is' if k else 'symbol rate is'› ‹fb› ‹'bps' if k else 'baud'›. Find the ‹'baud' if k else 'bit rate'›.", v, [fb * n if k else fb / n, fb / M if k else fb * M, fb, v * 2, v / 2], "baud" if k else "bps", r"\(N=\log_2‹M›=‹n›\) bits per symbol. " + (r"\(\text{baud}=\frac{‹fb›}{‹n›}=\)‹ANS›." if k else r"\(f_b=‹fb›(‹n›)=\)‹ANS›."), 6)
@c.t(1)
def mcond(r):
    n = r.randint(2, 9); k = r.random() < .5; v = 2 ** n if k else n
    return N((r"How many different conditions are needed to send ‹n› bits with each signal change?" if k else r"How many bits does each change carry if there are ‹2**n› possible conditions?"), v, [2 * n, n * n, 2 ** (n - 1), 2 ** (n + 1)] if k else [2 ** n / 2, n + 1, n - 1, 2 * n, 2 ** n], "", r"\(M=2^N=2^{‹n›}=\)‹ANS›." if k else r"\(N=\log_2M=\log_2‹2**n›=\)‹ANS›.")
@c.t(1)
def ttim(r):
    s, u, R, ru = r.choice([(500, 1, 9600, "bps"), (1500, 1, 64000, "bps"), (1500, 1, 10e6, "bps"), (20, 1e3, 1.544e6, "bps"), (4, 1e6, 100e6, "bps"), (2, 1e6, 2.048e6, "bps"), (64, 1, 1e6, "bps"), (700, 1e6, 1e9, "bps")]); B = s * u; un = {1: "bytes", 1e3: "kB", 1e6: "MB"}[u]; v = B * 8 / R * 1e3; RR = {9600: "9600 bps", 64000: "64 kbps", 1e6: "1 Mbps", 10e6: "10 Mbps", 1.544e6: "1.544 Mbps", 100e6: "100 Mbps", 2.048e6: "2.048 Mbps", 1e9: "1 Gbps"}[R]
    return N(r"How long does it take to send ‹s› ‹un› at ‹RR›? (1 kB = 1000 bytes)", v, [v / 8, v / 64, v * 2, v * 10 / 8], "ms", r"\(t_t=\frac{‹B›(8)}{‹R›}=\)‹ANS›.")
@c.t(1)
def tpro(r):
    d, v0 = r.choice([5, 20, 100, 250, 600, 1500]), r.choice([2, 2, 3]); v = d * 1e3 / (v0 * 1e8) * 1e3
    return N(r"Find the propagation time through \(‹d›\) km of a medium in which the signal travels at \(‹v0›\times10^8\) m/s.", v, [v * 2, v / 1000, v * v0, v / v0, v * 10], "ms", r"\(t_p=\frac dv=\frac{‹d›\times10^3}{‹v0›\times10^8}=\)‹ANS›.")
@c.t(1)
def ttot(r):
    s, R, d = r.choice([500, 1000, 1250, 1500]), r.choice([1, 2, 10, 100]), r.choice([50, 100, 400, 1000, 3000]); a, b = s * 8 / (R * 1e3), d / 200; v = a + b
    return N(r"A ‹s›-byte packet is sent at ‹R› Mbps through \(‹d›\) km of fiber (\(v=2\times10^8\) m/s). When does its last bit arrive?", v, [a, b, a / 8 + b, abs(a - b), a + 2 * b], "ms", r"\(t_t=\frac{‹s›(8)}{‹R›\times10^6}=‹a›\) ms. \(t_p=\frac{‹d›\times10^3}{2\times10^8}=‹b›\) ms. The total is ‹ANS›.")
@c.t(1)
def topid(r):
    q, a, w = r.choice([("Every station is wired to a central switch.", "Star", ["Bus", "Ring", "Mesh"]), ("All stations tap into one shared cable with a terminator at each end.", "Bus", ["Star", "Ring", "Mesh"]), ("Each station connects only to its two neighbours, and data travel around a closed path.", "Ring", ["Star", "Bus", "Mesh"]), ("Every station has a direct link to each of the others.", "Mesh", ["Star", "Bus", "Ring"]), ("Several star networks are joined by one shared backbone cable.", "Hybrid (star-bus)", ["Ring", "Full mesh", "Point-to-point"])])
    return Mc("‹q› Which topology is this?", [a, *w], "The cable layout described is the ‹a.lower()› topology.")

# ---------------------------------------------------------------- M2
c.module(2, "Transmission modes; two-wire and four-wire circuits", "Modes & 2/4-wire", "Tomasi: The Telephone Circuit; Introduction to Data Communications", r"""
Describe simplex, half-duplex, full-duplex and full/full-duplex operation
Compare two-wire and four-wire circuits, and explain hybrids, echo suppressors and cancellers
Work with telephone power units: dBm, dBm0, dBrn, dBrnc and TLP
Find loop resistance and the cost of line turnaround
""", r"""
Dc loop resistance, copper :: R_{dc}=\frac{0.1095}{d^2}\ \Omega/\mathrm{mile}
Decibels referred to 1 mW :: \mathrm{dBm}=10\log_{10}\frac{P}{1\ \mathrm{mW}}
Reference noise :: \mathrm{dBrn}=\mathrm{dBm}+90
Level referred to the 0 TLP :: \mathrm{dBm0}=\mathrm{dBm}-\mathrm{TLP},\qquad\mathrm{dBrnc0}=\mathrm{dBrnc}-\mathrm{TLP}
Data level point :: \mathrm{DLP}=\mathrm{TLP}-13\ \mathrm{dB}
Signal-to-noise ratio in level units :: \frac SN(\mathrm{dB})=S-N\quad\text{(both in the same unit)}
Received level :: P_{out}=P_{in}-\text{losses}+\text{gains}\quad(\mathrm{dBm})
Half-duplex block time :: t=t_{block}+t_{ACK}+2t_p+2t_{ta}
Efficiency of a half-duplex exchange :: \eta=\frac{t_{block}}{t}\times100\%
Echo delay :: t_{echo}=\frac{2d}{v}
""", r"""
Two things decide how a data circuit behaves: which **directions** can be used, and how many **wires** carry them.

# 2.1 Transmission modes
| Mode | Direction | Example
| Simplex (SX) | one way only | radio and TV broadcast
| Half duplex (HDX) | both ways, but one at a time | two-way radio (push to talk)
| Full duplex (FDX) | both ways at the same time, between the same two stations | telephone
| Full/full duplex (F/FDX) | both ways at the same time, but not with the same station | one station sends to a second and receives from a third
!modes | The four transmission modes. | 560

# 2.2 Two-wire and four-wire circuits
A **two-wire** circuit has one pair: a signal lead and a return. Both directions share it. A **four-wire** circuit has two pairs, one for each direction, so it is naturally full duplex and has less interference between the directions.
| &nbsp; | Two-wire | Four-wire
| Where | local loops | trunks and private data lines
| Cost | lower | higher
| Full duplex | needs two frequency bands or echo cancelling | natural
| Amplifiers | need hybrids | simple, one for each direction
A **hybrid set** joins a two-wire loop to a four-wire trunk. It is a transformer bridge: when its balancing network matches the line, signals received on the four-wire side do not leak back into the transmit pair. A poor match gives an **echo**.
!hybrid | Hybrids join two-wire loops to a four-wire trunk. | 620
@Echo delay
where: d = one-way distance (m) ; v = speed of the signal (m/s)
- **Echo suppressor**: a voice-operated switch that opens the return path while someone talks. It makes the circuit half duplex, so it must be disabled for full-duplex data.
- **Echo canceller**: subtracts a copy of the echo. The circuit stays full duplex. It is needed when the echo delay is long.
ex: echo over a satellite
The one-way path through a geosynchronous satellite is about 75 000 km. Find the echo delay.
$ t_{echo}&=\frac{2(75\times10^6)}{3\times10^8}=0.5\ \mathrm s
ans: 0.5 s, so an echo canceller is necessary

# 2.3 The local loop
The pair from a telephone to its central office is the **local loop**. It acts like a low-pass filter. **Loading coils** (series inductors) flatten its response for voice. A code such as 22H88 means 22-gauge wire, coils every 6000 ft (H), and 88 mH each. Loading coils and **bridge taps** (unused branches) harm data signals and must be removed.
@Dc loop resistance, copper
where: d = wire diameter (inches)
The usual limits are 1300 Ω in all, and 7.5 dB.
ex: loop resistance
A loop uses 26-gauge wire (0.01594 in) and is 2 miles long.
$ R_{dc}&=\frac{0.1095}{(0.01594)^2}=‹.1095/.01594**2›\ \Omega/\mathrm{mile}
$ R&=2(‹.1095/.01594**2›)=‹.219/.01594**2›\ \Omega
ans: ‹sci(.219/.01594**2)› Ω, below the 1300 Ω limit

# 2.4 Units of level
@Decibels referred to 1 mW
@Received level
Noise is very small, so it is measured above **reference noise** (rn), which is −90 dBm. Then the readings are positive.
@Reference noise
dBrn**c** means the meter used the C-message filter, which copies how annoying each frequency is to a listener.
The **transmission level point** (TLP) tells what the level **should** be at a point. dBm0 is what the signal would measure at the zero point.
@Level referred to the 0 TLP
Data are sent 13 dB lower than voice, because data are more sensitive to distortion.
@Data level point
@Signal-to-noise ratio in level units
ex: levels at a −16 TLP
At a −16 dBm TLP the signal is −31 dBm and the noise is 22 dBrnc. Find the signal in dBm0, the noise in dBm, and S/N.
$ \text{signal}&=-31-(-16)=-15\ \mathrm{dBm0}
$ \text{noise}&=22-90=-68\ \mathrm{dBm}
$ \frac SN&=-31-(-68)=37\ \mathrm{dB}
ans: −15 dBm0, −68 dBm and 37 dB

# 2.5 Line conditioning
Private lines can be improved for data at extra cost.
- **C-type** conditioning limits attenuation distortion and envelope delay distortion (levels C1 to C5).
- **D-type** conditioning sets limits on the noise and the harmonic distortion.
The basic voice channel is called a **3002 channel**: 300 to 3000 Hz.

# 2.6 The cost of half duplex
In half duplex the line must be turned around for each acknowledgment. During the turnaround (RTS to CTS delay) nothing is sent.
@Half-duplex block time
where: t_{block},\ t_{ACK} = transmission times of the block and of the acknowledgment ; t_p = propagation time ; t_{ta} = one line turnaround
@Efficiency of a half-duplex exchange
ex: turnaround
2400-bit blocks are sent at 4800 bps. The ACK has 48 bits, each turnaround takes 50 ms, and t_p = 10 ms.
$ t_{block}&=\frac{2400}{4800}=500\ \mathrm{ms},\qquad t_{ACK}=\frac{48}{4800}=10\ \mathrm{ms}
$ t&=500+10+2(10)+2(50)=630\ \mathrm{ms}
$ \eta&=\frac{500}{630}\times100=79.4\%
ans: 79.4%. Longer blocks or a four-wire circuit would do better.

tip: Key ideas
- Four wires = one pair for each direction.
- Hybrid: two-wire to four-wire. Mismatch gives echo.
- dBrn = dBm + 90.
- dBm0 = dBm − TLP.

trap:
- Adding the TLP instead of subtracting it. Subtracting a negative number adds.
- Mixing dBm and dBrn in one S/N calculation.
- Calling a two-wire circuit half duplex by definition. Modems can make it full duplex.
- Leaving out one of the two turnarounds.
""", r"""
Which mode allows data in both directions, but only one direction at a time? :: Half duplex :: Simplex :: Full duplex :: Full/full duplex :: A push-to-talk radio is an example.
Commercial radio broadcasting is an example of :: simplex :: half duplex :: full duplex :: full/full duplex :: The listener cannot answer on the same channel.
In which mode does a station transmit to one station while receiving from another? :: Full/full duplex :: Full duplex :: Half duplex :: Simplex :: It is possible on multipoint four-wire circuits.
A device that joins a two-wire loop to a four-wire trunk is a :: hybrid set :: loading coil :: bridge tap :: line driver :: Its balancing network must match the line.
Echo on a telephone circuit is caused mainly by :: impedance mismatch at the hybrids :: too much bandwidth :: a slow modem :: loading coils :: Part of the received signal leaks into the transmit pair.
Why must echo suppressors be disabled for full-duplex data? :: They block one direction while the other is active :: They add noise :: They raise the bit rate :: They shift the frequency :: A suppressor is a voice-operated switch.
Which device removes echo without turning the circuit into half duplex? :: Echo canceller :: Echo suppressor :: Loading coil :: Equalizer :: It subtracts an estimate of the echo.
Reference noise (0 dBrn) corresponds to a power of :: −90 dBm :: 0 dBm :: −30 dBm :: 90 dBm :: That is 1 picowatt.
At any point in a system, the data level point is ____ the voice level. :: 13 dB below :: 13 dB above :: equal to :: 3 dB below :: Data signals are more sensitive to nonlinear distortion.
Loading coils on a local loop :: flatten its response for voice :: carry dial tone :: cancel echo :: raise the data rate :: They must be removed for high-speed data.
C-type line conditioning sets limits on :: attenuation distortion and envelope delay distortion :: noise and harmonic distortion :: the bit rate only :: loop resistance :: D-type covers noise and harmonic distortion.
Compared with a two-wire circuit, a four-wire circuit :: gives each direction its own pair :: carries only half duplex :: always needs hybrids at its amplifiers :: costs less :: It has less interference between the two directions.
An unused branch connected across a local loop is called a :: bridge tap :: drop wire :: loading coil :: trunk :: Reflections from its open end disturb data signals.
The basic voice-band (3002) channel passes about :: 300 to 3000 Hz :: 0 to 300 Hz :: 20 Hz to 20 kHz :: 3 to 30 kHz :: It is the standard telephone message channel.
""")

@c.t(2)
def rdc(r):
    g, d = r.choice([(19, .03589), (22, .02535), (24, .0201), (26, .01594), (18, .0403)]); m = r.choice([1.5, 2, 2.5, 3, 4]); u = .1095 / d ** 2; v = u * m
    return N(r"A local loop is \(‹m›\) miles of ‹g›-gauge copper (\(d=‹d›\) in). Find its dc loop resistance.", v, [2 * v, v / 2, .1095 / d * m, v / 4, v / m if m != 1 else 3 * v], r"\Omega", r"\(R_{dc}=\frac{0.1095}{‹d›^2}=‹u›\ \Omega/\mathrm{mile}\). \(R=‹m›(‹u›)=\)‹ANS›.")
@c.t(2)
def dbmq(r):
    k = r.random() < .5
    if k: P, u, f = r.choice([(2, "mW", 1), (5, "mW", 1), (50, "mW", 1), (.4, "mW", 1), (20, r"\mu W", 1e-3), (250, r"\mu W", 1e-3), (8, r"\mu W", 1e-3), (100, "nW", 1e-6)]); v = db(P * f); return N(r"Express \(‹P›\ \mathrm{‹u›}\) in dBm.", v, [20 * math.log10(P * f), -v, v + 30, v / 2], "dBm", r"\(10\log_{10}\frac{‹P*f›\ \mathrm{mW}}{1\ \mathrm{mW}}=\)‹ANS›.")
    d = r.choice([-20, -16, -13, -10, -7, 3, 6, 7, 10]); v = 10 ** (d / 10); return N(r"Express \(‹d›\) dBm in milliwatts.", v, [10 ** (d / 20), 1 / v, v / 2, 2 * v], "mW", r"\(P=10^{‹d›/10}=\)‹ANS›.")
@c.t(2)
def dbrn(r):
    k = r.random() < .5; x = r.choice([-84, -76, -70, -65, -58, -42, -35, -20]); v = x + 90 if k else x
    return N(r"Express a noise level of \(‹x›\) dBm in dBrn." if k else r"A noise meter reads \(‹x+90›\) dBrnc. Find the noise in dBm.", v, [-x, x - 90, v + 13, v - 3] if k else [-v, x + 180, x + 90, x + 3], "dBrn" if k else "dBm", r"Reference noise is −90 dBm. \(‹x›+90=\)‹ANS›." if k else r"\(‹x+90›-90=\)‹ANS›.")
@c.t(2)
def tlp(r):
    T, s = r.choice([-16, -10, -13, -20, -40, 7, -2]), r.choice([-2, -5, -8, -13, -15, 3]); m = T + s; k = r.random() < .6
    if k: return N(r"A signal measures \(‹m›\) dBm at a \(‹T›\) dBm TLP. Express it in dBm0.", s, [m + T, -s, m, s - 13], "dBm0", r"\(\mathrm{dBm0}=‹m›-(‹T›)=\)‹ANS›.")
    return N(r"A signal of \(‹s›\) dBm0 passes a \(‹T›\) dBm TLP. What does a meter read there?", m, [s - T, T - s if T - s != m else 1, s, m - 13], "dBm", r"\(\mathrm{dBm}=\mathrm{dBm0}+\mathrm{TLP}=‹s›+(‹T›)=\)‹ANS›.")
@c.t(2)
def snl(r):
    s, n0 = r.choice([-10, -16, -25, -31, -42]), r.choice([12, 16, 18, 22, 28, 34]); nd = n0 - 90; v = s - nd
    return N(r"At one point the signal is \(‹s›\) dBm and the noise is \(‹n0›\) dBrnc. Find the signal-to-noise ratio.", v, [s - n0, abs(s) + n0, v - 13, -(s + nd) if -(s + nd) != v else v + 6], "dB", r"\(N=‹n0›-90=‹nd›\) dBm. \(\frac SN=‹s›-(‹nd›)=\)‹ANS›.")
@c.t(2)
def dlpq(r):
    T = r.choice([-16, -10, -2, 0, 7, -20, 3, -6]); return N(r"A point has a TLP of \(‹T›\) dBm. What should a data signal measure there?", T - 13, [T + 13, T, -13 if T else -26, T - 3], "dBm", r"\(\mathrm{DLP}=\mathrm{TLP}-13=‹T›-13=\)‹ANS›.")
@c.t(2)
def hdx(r):
    b, R, a, p, t = r.choice([1024, 2048, 2400, 4096]), r.choice([2400, 4800, 9600]), r.choice([48, 80, 96]), r.choice([5, 10, 15, 25]), r.choice([25, 50, 75, 100]); tb, ta = b / R * 1e3, a / R * 1e3; T_ = tb + ta + 2 * p + 2 * t; k = r.random() < .5; v = 100 * tb / T_ if k else T_
    return N(r"On a half-duplex line, ‹b›-bit blocks are sent at ‹R› bps. The ACK has ‹a› bits, \(t_p=‹p›\) ms and each turnaround takes ‹t› ms. Find the ‹'efficiency' if k else 'time for one block and its ACK'›.", v, [100 * tb / (tb + ta + p + t), 100 * tb / (tb + ta), 100 * tb / (tb + 2 * t), v / 2] if k else [tb + ta + p + t, tb + ta, tb + ta + 2 * p + t, tb + 2 * t], r"\%" if k else "ms", r"\(t_{block}=‹tb›\) ms and \(t_{ACK}=‹ta›\) ms. \(t=‹tb›+‹ta›+2(‹p›)+2(‹t›)=‹T_›\) ms. " + (r"\(\eta=\frac{‹tb›}{‹T_›}\times100=\)‹ANS›." if k else "The answer is ‹ANS›."))
@c.t(2)
def echod(r):
    d, m, s = r.choice([(1500, "cable", 2), (3000, "fiber", 2), (4800, "microwave radio", 3), (8000, "submarine fiber", 2), (72000, "a satellite path", 3)]); v = 2 * d * 1e3 / (s * 1e8) * 1e3
    return N(r"A circuit is \(‹d›\) km long one way over ‹m› (\(v=‹s›\times10^8\) m/s). After what time does a talker hear the echo from the far end?", v, [v / 2, 2 * v, v * s, v / 10], "ms", r"The echo goes there and back. \(t=\frac{2(‹d›\times10^3)}{‹s›\times10^8}=\)‹ANS›.")
@c.t(2)
def lvl(r):
    p, a, g, b = r.choice([0, -5, -10, 3]), r.choice([6, 7.5, 12, 18]), r.choice([10, 15, 20]), r.choice([3, 5, 9, 14]); v = p - a + g - b
    return N(r"A \(‹p›\) dBm tone goes through a loop with \(‹a›\) dB loss, a \(‹g›\) dB amplifier and a trunk with \(‹b›\) dB loss. Find the received level.", v, [p + a - g + b, p - a - g - b, p - a + g + b, p + a + g - b], "dBm", r"\(‹p›-‹a›+‹g›-‹b›=\)‹ANS›.")
@c.t(2)
def loadc(r):
    S = {"A": 700, "B": 3000, "D": 4500, "H": 6000, "Y": 2130}; g, l, h = r.choice([19, 22, 24, 26]), r.choice(list(S)), r.choice([44, 66, 88]); o = [x for x in S if x != l]; s = r.sample(o, 2)
    return Mc(r"What does the cable marking ‹g›‹l›‹h› mean?", [f"{g}-gauge wire, coils every {S[l]} ft, {h} mH each", f"{h}-gauge wire, coils every {S[l]} ft, {g} mH each", f"{g}-gauge wire, coils every {S[s[0]]} ft, {h} mH each", f"{g}-gauge wire, coils every {h} ft, {S[l]} mH each"], r"The first number is the wire gauge, the letter gives the coil spacing (‹l› is ‹S[l]› ft), and the last number is the inductance in mH.")
@c.t(2)
def modid(r):
    q, a = r.choice([("A weather station only sends readings to an office.", "Simplex"), ("Two guards use walkie-talkies on one channel.", "Half duplex"), ("Two people talk on a telephone and can interrupt each other.", "Full duplex"), ("A terminal sends data to a printer server while it receives a file from another computer.", "Full/full duplex"), ("A keyboard sends characters to a computer, and nothing comes back on that wire.", "Simplex"), ("Two modems use separate frequency bands on one pair, so both send at once.", "Full duplex"), ("Two stations share a pair and must turn the line around before each reply.", "Half duplex")])
    return Mc("‹q› Which transmission mode is this?", [a] + [x for x in ("Simplex", "Half duplex", "Full duplex", "Full/full duplex") if x != a], "Look at the directions that can be used, and whether both can be active at once: ‹a.lower()›.")

# ---------------------------------------------------------------- M3
c.module(3, "Data codes, error detection and correction", "Codes & errors", "Tomasi: Fundamental Concepts of Data Communications; Frenzel Ch. 11", r"""
Compare the Baudot, ASCII and EBCDIC codes and read an ASCII character
Detect errors with parity (VRC), LRC, checksum and CRC
Correct errors with ARQ and with the Hamming code
Work with bit error rate and Hamming distance
""", r"""
Characters in an n-bit code :: 2^n
Bit error rate :: \mathrm{BER}=\frac{\text{bits in error}}{\text{bits received}}
Chance of an error-free block :: P_0=(1-P_e)^n\approx1-nP_e
Vertical redundancy check (parity) :: P=b_0\oplus b_1\oplus\cdots\oplus b_6\ \text{(even)},\qquad\overline P\ \text{(odd)}
Longitudinal redundancy check :: \mathrm{LRC}_i=\text{XOR of bit }i\text{ of every character}
Checksum :: \text{checksum}=\left(\sum\text{data bytes}\right)\bmod256
Cyclic redundancy check :: \frac{G(x)}{P(x)}=Q(x)+R(x)
CRC-16 generator :: P(x)=x^{16}+x^{15}+x^2+1
Hamming bits :: 2^n\ge m+n+1
Hamming distance :: \text{detects }d_{min}-1\text{ errors},\qquad\text{corrects }\left\lfloor\frac{d_{min}-1}{2}\right\rfloor
""", r"""
Computers store letters as numbers. The table that says which number is which letter is a **code**. Lines also make mistakes, so extra bits are added to find errors and sometimes to repair them.

# 3.1 Character codes
| Code | Bits | Characters | Notes
| Baudot (Telex) | 5 | 58, with letter and figure shifts | the oldest; has no error checking
| ASCII (IA5) | 7, plus parity | 128 | nearly universal; now the first part of Unicode
| EBCDIC | 8 | 256 | IBM mainframes; no parity bit
@Characters in an n-bit code
In ASCII, digits start at 30 (hex), capital letters at 41 and small letters at 61. A small letter is its capital plus 20 (hex). Codes 00 to 1F are **control characters** such as STX, ETX, ACK, NAK, SYN and ESC.
**Bar codes** are data codes read by light. Code 39 is alphanumeric. The UPC is numeric and has a check digit.
ex: reading ASCII
Which character is 1000111?
$ 1000111_2&=47_{16}=71_{10}
$ 71-65&=6\ \Rightarrow\ \text{the 7th capital letter}
ans: G

# 3.2 Measuring errors
A **single-bit** error changes one bit in a unit. A **burst** error changes two or more bits close together.
@Bit error rate
where: \text{BER} = the measured rate ; P_e = the expected probability of a bit error
@Chance of an error-free block
ex: expected errors
How many errors are expected in 5 Mb when P_e = 10⁻⁵, and how often is a 1000-bit block good?
$ 5\times10^6(10^{-5})&=50\ \text{errors}
$ P_0&=(1-10^{-5})^{1000}=0.99
ans: 50 errors; 99% of the blocks are good

# 3.3 Detecting errors
**Redundancy checking** adds bits that can be worked out again at the receiver.
**Parity (VRC).** One bit is added to each character so that the number of 1s is even (or odd).
@Vertical redundancy check (parity)
Parity finds every **odd** number of errors, and misses every even number.
**LRC.** Parity is worked out for each bit **column** of a message. The result is sent as one extra character, the BCC.
@Longitudinal redundancy check
VRC and LRC used together can locate a single error: it lies where the bad row and the bad column cross.
!vrclrc | Parity of each character (VRC) and of each bit position (LRC) locate a single error. | 440
**Checksum.** Add the bytes and keep the low part.
@Checksum
**CRC.** Treat the message as a long binary number. Add zeros at its end, one for each check bit, then divide by the generator using XOR. The remainder is the check (BCS or FCS). The receiver divides again; a remainder of zero means no error was found.
@Cyclic redundancy check
where: G(x) = message polynomial, shifted ; P(x) = generator polynomial ; Q(x) = quotient, not used ; R(x) = remainder, sent as the check
@CRC-16 generator
CRC-16 finds all single and double errors, all odd numbers of errors, and all bursts of 16 bits or less.
ex: a small CRC
Data 110101 and generator 1011 (x³ + x + 1).
1. The generator has 4 bits, so add 3 zeros: 110101000.
2. Divide with XOR: 1101 ⊕ 1011 = 0110. Bring down the next bit and repeat.
3. The remainder is ‹crc("110101","1011")›.
ans: send 110101‹crc("110101","1011")›

# 3.4 Correcting errors
- **Symbol substitution**: put a mark in place of a bad character and let a person decide.
- **ARQ (retransmission)**: the receiver asks for the block again. It needs a return path.
- **FEC (forward error correction)**: enough extra bits are sent for the receiver to repair the error itself. It is used where a return path is slow or missing, as in space links.
**Hamming code.** Check bits stand at positions 1, 2, 4, 8 … Each covers the positions whose binary number contains it.
@Hamming bits
where: m = data bits ; n = check bits
ex: building a Hamming code
Data 1011, even parity, positions counted from the left.
$ 2^n&\ge4+n+1\ \Rightarrow\ n=3
| Position | 1 | 2 | 3 | 4 | 5 | 6 | 7
| Bit | P₁ | P₂ | 1 | P₄ | 0 | 1 | 1
$ P_1&=1\oplus0\oplus1=0\quad(3,5,7)
$ P_2&=1\oplus1\oplus1=1\quad(3,6,7)
$ P_4&=0\oplus1\oplus1=0\quad(5,6,7)
ans: 0110011
To check, work out the three parities again. Read together as P₄P₂P₁, they give the position of the wrong bit; 000 means no error.
ex: finding the bad bit
0110111 arrives. Which bit is wrong?
$ c_1&=0\oplus1\oplus1\oplus1=1\quad(1,3,5,7)
$ c_2&=1\oplus1\oplus1\oplus1=0\quad(2,3,6,7)
$ c_4&=0\oplus1\oplus1\oplus1=1\quad(4,5,6,7)
$ c_4c_2c_1&=101=5
ans: bit 5. Flip it to get 0110011.
The **Hamming distance** between two words is the number of places in which they differ. The smallest distance in a code tells its strength.
@Hamming distance

tip: Key ideas
- Parity: catches odd numbers of errors only.
- VRC works across a character, LRC down the columns.
- CRC: append zeros, divide with XOR, send the remainder.
- Hamming: check bits at the powers of 2.

trap:
- Appending as many zeros as the generator has bits. It is one fewer.
- Borrowing in CRC division. There is no borrow; use XOR.
- Counting the check bits out of \(2^n\ge m+n+1\).
- Reading the syndrome in the wrong order. P₄ is the most significant.
""", r"""
How many characters can a 7-bit code represent? :: 128 :: 64 :: 256 :: 49 :: \(2^7\).
Which code uses 5 bits per character? :: Baudot :: ASCII :: EBCDIC :: Unicode :: It needs letter and figure shifts.
Which character code was developed by IBM and uses 8 bits? :: EBCDIC :: ASCII :: Baudot :: Morse :: Extended binary-coded decimal interchange code.
A single parity bit can detect :: any odd number of errors :: any even number of errors :: all errors :: only burst errors :: Two errors leave the parity unchanged.
The check worked out for each bit position (column) of a message is the :: LRC :: VRC :: CRC :: FEC :: VRC is the parity of each character.
In a CRC, the bits sent as the check are the :: remainder of the division :: quotient :: generator :: sum of the bytes :: The quotient is thrown away.
If the CRC receiver finds a remainder of zero, then :: no error was detected :: the block must be sent again :: the generator is wrong :: exactly one error occurred :: A very small chance of an undetected error remains.
Which error-correction method needs a return channel? :: ARQ :: FEC :: Hamming code :: Convolutional coding :: The receiver must ask for the block again.
Forward error correction is preferred when :: a return path is slow or missing :: errors never happen :: bandwidth is unlimited :: the message is text only :: Space probes use it.
Check bits in the Hamming code are usually placed at positions :: that are powers of 2 :: that are odd :: that are even :: at the end only :: 1, 2, 4, 8 and so on.
An error that changes two or more bits close together is a :: burst error :: single-bit error :: parity error :: framing error :: Impulse noise is a common cause.
In ASCII, the code of a small letter differs from its capital by :: 20 hex :: 10 hex :: 01 hex :: 40 hex :: Only one bit changes.
A code with a minimum Hamming distance of 3 can correct :: 1 error :: 2 errors :: 3 errors :: 0 errors :: \(\lfloor(3-1)/2\rfloor=1\).
Which is the strongest at finding long burst errors? :: CRC :: VRC :: Single parity :: Echo checking by eye :: CRC-16 finds every burst of 16 bits or less.
""")

@c.t(3)
def asc(r):
    ch = r.choice("ABCDEFGHJKLMNPQRSTUVWXYZabcdefghjkmnpqrstuvwxyz0123456789"); o = ord(ch); k = r.random() < .5; f = lambda x: tt(bits(x % 128, 7)); g = lambda x: chr(x)
    if k: return Mc(r"What is the 7-bit ASCII code of the character ‹ch›?", [f(o), f(o + 1), f(o ^ 32), f(o - 2), f(o ^ 16)], r"‹'Capital letters start at 41' if ch.isupper() else 'Small letters start at 61' if ch.islower() else 'Digits start at 30'› hex, so ‹ch› is ‹format(o,'X')› hex, which is ‹tt(bits(o,7))›.")
    return Mc(r"Which character has the 7-bit ASCII code ‹tt(bits(o,7))›?", [g(o), g(o + 1 if ch not in "Zz9" else o - 1), g(o ^ 32) if ch.isalpha() else g(o + 17), g(o - 2 if ch not in "Aa0Bb1" else o + 3)], r"‹tt(bits(o,7))› is ‹format(o,'X')› hex. ‹'Capital letters start at 41' if ch.isupper() else 'Small letters start at 61' if ch.islower() else 'Digits start at 30'› hex.")
@c.t(3)
def pbit(r):
    ch = r.choice("ACDEGHKLMRSTVWYZbdfgkmprsw"); b = bits(ord(ch), 7); n1 = b.count("1"); ev = r.random() < .5; p = n1 % 2 if ev else 1 - n1 % 2; f = lambda q, x=b: tt(str(q) + x)
    return Mc(r"The character ‹ch› is ‹tt(b)› in ASCII. Add ‹'even' if ev else 'odd'› parity as the leftmost bit.", [f(p), f(1 - p), f(p, flip(b, 6)), f(1 - p, flip(b, 0))], r"The code has ‹n1› ones. For ‹'even' if ev else 'odd'› parity the total must be ‹'even' if ev else 'odd'›, so the parity bit is ‹p›.")
@c.t(3)
def pdet(r):
    n = r.randint(1, 6); ok = n % 2; return Mc(r"Noise changes exactly ‹n› bit‹'' if n==1 else 's'› in a character that has one parity bit. What happens?", ["The error is detected" if ok else "The error is not detected", "The error is not detected" if ok else "The error is detected", "The error is detected and corrected", "The parity bit is always destroyed"], r"Parity detects only an odd number of errors, and ‹n› is ‹'odd' if ok else 'even'›.")
@c.t(3)
def lrcq(r):
    w = r.sample("ABCDEFGHJKLMNOPQRSTUVWXYZ", 3); v = [ord(x) for x in w]; x = v[0] ^ v[1] ^ v[2]; f = lambda t: tt(bits(t % 128, 7))
    return Mc(r"Find the LRC (even parity) of the message ‹''.join(w)›. The 7-bit codes are ‹tt(bits(v[0],7))›, ‹tt(bits(v[1],7))› and ‹tt(bits(v[2],7))›.", [f(x), f(127 - x), f(sum(v)), f(x ^ 1), f(x ^ 8)], r"XOR the three codes, one column at a time. An even number of 1s gives 0. The result is ‹f(x)›.")
@c.t(3)
def crcq(r):
    g = r.choice(["1011", "1101", "1001", "10011", "11001", "10101"]); d = "1" + rb(r, r.choice([5, 6, 7])); R = crc(d, g); n = len(g) - 1; o = [bits((int(R, 2) + k) % 2 ** n, n) for k in (1, 3, 5, 2)]
    return Mc(r"Find the CRC of the data ‹tt(d)› for the generator ‹tt(g)›.", [tt(R), *[tt(x) for x in o]], r"Add ‹n› zeros: ‹tt(d+'0'*n)›. Divide by ‹tt(g)› with XOR (no borrows). The remainder is ‹tt(R)›, so ‹tt(d+R)› is sent.")
@c.t(3)
def crcr(r):
    g = r.choice(["1011", "1101", "10011", "11001"]); d = "1" + rb(r, 6); R = crc(d, g); bad = r.random() < .5; s = d + R; t = flip(s, r.randint(0, len(s) - 1)) if bad else s; a = ("An error: the remainder is not zero", "No error detected: the remainder is zero"); rem = "".join(map(str, [int(x) for x in crc(t[:len(d)], g)])); chk = bits(int(rem, 2) ^ int(t[len(d):], 2), len(g) - 1)
    return Mc(r"The word ‹tt(t)› arrives (the last ‹len(g)-1› bits are the CRC). The generator is ‹tt(g)›. What does the receiver decide?", [a[0] if bad else a[1], a[1] if bad else a[0], "An error: the quotient is not zero", "Nothing: a CRC can be checked only by the sender"], r"Divide the whole word by ‹tt(g)› with XOR. The remainder is ‹tt(chk)›.")
@c.t(3)
def hamn(r):
    m = r.choice([4, 5, 7, 8, 11, 12, 16, 20, 26, 32, 48, 57, 64]); n = 1
    while 2 ** n < m + n + 1: n += 1
    return N(r"How many Hamming bits are needed to correct a single error in ‹m› data bits?", n, [n + 1, n - 1, n + 2, math.ceil(m / 2) if abs(m / 2 - n) > .6 else n + 3, m], "", r"\(2^n\ge m+n+1\). For \(n=‹n›\): \(‹2**n›\ge‹m+n+1›\). For \(n=‹n-1›\): \(‹2**(n-1)›\lt‹m+n›\). The answer is ‹ANS›.")
@c.t(3)
def hame(r):
    d = rb(r, 4); h = ham(d); o = [flip(h, 0), flip(h, 1), flip(h, 3), flip(flip(h, 0), 3)]; r.shuffle(o)
    return Mc(r"Encode the data ‹tt(d)› with a 7-bit Hamming code: even parity, check bits at positions 1, 2 and 4 counted from the left.", [tt(h), *[tt(x) for x in o]], r"The data go to positions 3, 5, 6 and 7. \(P_1\) checks 3, 5, 7 and equals ‹h[0]›. \(P_2\) checks 3, 6, 7 and equals ‹h[1]›. \(P_4\) checks 5, 6, 7 and equals ‹h[3]›.")
@c.t(3)
def hamp(r):
    d = rb(r, 4); h = ham(d); i = r.randint(1, 7); t = flip(h, i - 1); s = [int(x) for x in t]; c1, c2, c4 = s[0] ^ s[2] ^ s[4] ^ s[6], s[1] ^ s[2] ^ s[5] ^ s[6], s[3] ^ s[4] ^ s[5] ^ s[6]
    return N(r"The 7-bit Hamming word ‹tt(t)› arrives (even parity, check bits at 1, 2 and 4, positions counted from the left). One bit is wrong. Which position?", i, [8 - i if i != 4 else 5, i + 1 if i < 7 else 1, i - 1 if i > 1 else 3, (i + 3) % 7 + 1], "", r"\(c_1=‹c1›\) (1, 3, 5, 7), \(c_2=‹c2›\) (2, 3, 6, 7), \(c_4=‹c4›\) (4, 5, 6, 7). \(c_4c_2c_1=‹c4›‹c2›‹c1›_2=\)‹ANS›.")
@c.t(3)
def chks(r):
    b = [r.randint(20, 255) for _ in range(4)]; S_ = sum(b); v = S_ % 256; h = lambda x: tt(format(x % 256, "02X"))
    if v < 3: return chks(r)
    return Mc(r"Find the 8-bit checksum (sum modulo 256) of the bytes ‹h(b[0])›, ‹h(b[1])›, ‹h(b[2])› and ‹h(b[3])› (hex).", [h(v), h(v + 1), h(256 - v), h(b[0] ^ b[1] ^ b[2] ^ b[3]) if (b[0] ^ b[1] ^ b[2] ^ b[3]) != v else h(v + 16), h(v + 32)], r"In decimal the sum is \(‹b[0]›+‹b[1]›+‹b[2]›+‹b[3]›=‹S_›\). \(‹S_›\bmod256=‹v›\), which is ‹h(v)› hex.")
@c.t(3)
def berq(r):
    e, k = r.choice([1e-3, 1e-4, 1e-5, 1e-6, 1e-7]), r.random() < .5
    if k: R, t = r.choice([9.6e3, 64e3, 1.544e6, 10e6]), r.choice([10, 30, 60, 300]); v = e * R * t; return N(r"A link runs at \(‹R/1e3›\) kbps with a bit error probability of \(‹e›\). How many errors are expected in ‹t› s?", v, [v / 8, v * 10, v / 10, e * R], "", r"\(‹R›(‹t›)(‹e›)=\)‹ANS›.")
    a, b = r.choice([3, 5, 12, 40]), r.choice([1e5, 5e5, 2e6, 1e7]); return N(r"‹a› bits are wrong out of \(‹b›\) received. Find the bit error rate.", a / b, [b / a, a / b * 8, a / b / 10, a / b * 10], "", r"\(\mathrm{BER}=\frac{‹a›}{‹b›}=\)‹ANS›.")
@c.t(3)
def blk(r):
    n, e = r.choice([500, 1000, 2000, 4096, 12000]), r.choice([1e-4, 2e-5, 5e-5, 1e-5]); v = 100 * (1 - e) ** n
    return N(r"The bit error probability is \(‹e›\). What percentage of ‹n›-bit blocks arrive without an error?", v, [100 - v, v * .9, v * .8, v / 2], r"\%", r"\(P_0=(1-P_e)^n=(1-‹e›)^{‹n›}=\)‹ANS›.")
@c.t(3)
def hdst(r):
    a = rb(r, 8); k = r.randint(2, 6); i = r.sample(range(8), k); b = a
    for j in i: b = flip(b, j)
    return N(r"Find the Hamming distance between ‹tt(a)› and ‹tt(b)›.", k, [8 - k if k != 4 else 3, k + 1, k - 1, abs(a.count('1') - b.count('1')) if abs(a.count('1') - b.count('1')) != k else k + 2], "", r"Count the positions that differ. XOR gives ‹tt(bits(int(a,2)^int(b,2),8))›, with ‹ANS› ones.")
@c.t(3)
def dmin(r):
    d = r.randint(3, 9); k = r.random() < .5; v = (d - 1) // 2 if k else d - 1
    return N(r"A code has a minimum Hamming distance of ‹d›. How many errors in a word can it always ‹'correct' if k else 'detect'›?", v, [d - 1 if k else (d - 1) // 2, d, d // 2 if d // 2 != v else v + 2, v + 1], "", r"\(\lfloor\frac{‹d›-1}{2}\rfloor=\)‹ANS›." if k else r"\(d_{min}-1=‹d›-1=\)‹ANS›.")

# ---------------------------------------------------------------- M4
c.module(4, "Synchronization and network components", "Sync & components", "Tomasi: Fundamental Concepts of Data Communications; Digital T-Carriers and Multiplexing", r"""
Compare asynchronous and synchronous formats and find their efficiency
Explain what the UART, line control unit and front-end processor do
Read the RS-232 interface: signals, levels and noise margin
Compare multiplexers and concentrators, and size a multiplexed line
""", r"""
Asynchronous efficiency :: \eta=\frac{\text{data bits}}{\text{start + data + parity + stop bits}}\times100\%
Characters per second :: \text{cps}=\frac{f_b}{\text{bits per character frame}}
Synchronous efficiency :: \eta=\frac{\text{data bits}}{\text{data + overhead bits}}\times100\%
UART receive clock :: f_{RCP}=16\,f_b
Sampling error of the start bit :: t_{error}\le\frac{1}{16f_b}
Allowed clock difference :: \Delta\lt\frac{0.5}{\text{bits from start to stop}}
RS-232 noise margin :: \mathrm{NM}=\lvert V_{driver}\rvert-\lvert V_{terminator}\rvert
Synchronous TDM line rate :: f_{line}=n\,f_{ch}+\text{overhead}
T1 line rate :: (24\times8+1)\,\text{bits}\times8000=1.544\ \mathrm{Mbps}
Statistical multiplexing :: n=\frac{f_{line}}{f_{ch}\times\text{activity}}
""", r"""
A receiver must know three things: when each **bit** happens (clock or bit synchronization), where each **character** starts (character synchronization), and where each **block** starts (frame synchronization).

# 4.1 Asynchronous format
Each character is framed by itself: one **start bit** (0), the data bits, an optional parity bit, and one or more **stop bits** (1). The idle line is a 1, so the start bit always makes a 1-to-0 change that wakes the receiver.
!async | One asynchronous character frame. | 560
@Asynchronous efficiency
@Characters per second
ex: a 7-bit character
1 start, 7 data, 1 parity and 2 stop bits at 1200 bps.
$ \text{frame}&=1+7+1+2=11\ \text{bits}
$ \eta&=\frac{7}{11}\times100=63.6\%
$ \text{cps}&=\frac{1200}{11}=109.1
ans: 63.6% and 109 characters per second

# 4.2 Synchronous format
A whole block is sent without gaps, after two or more **SYN** characters (or a flag). The transmitter and receiver use the same clock, usually recovered from the data by the modem.
@Synchronous efficiency
| &nbsp; | Asynchronous | Synchronous
| Overhead | on every character | on every block
| Clock | not sent; both sides are only close | shared or recovered
| Best for | keyboards, short bursts | large blocks, high speed
ex: overhead of a block
A block has 256 data characters and 7 overhead characters, 8 bits each.
$ \eta&=\frac{256}{263}\times100=97.3\%
ans: 97.3%, far better than asynchronous

# 4.3 The UART
A **UART** changes parallel data from the computer into the serial asynchronous format, and back. It adds and checks start, stop and parity bits, and reports three faults: **parity error**, **framing error** (no stop bit where one should be) and **overrun** (the last character was not read in time).
The receiver samples the line 16 times per bit. When it sees a 0, it waits 7 more clocks; if the line is still 0, this is a real start bit and not noise. It then samples each bit near its centre.
@UART receive clock
@Sampling error of the start bit
Both ends have their own clocks. The error grows bit by bit and must stay below half a bit by the stop bit.
@Allowed clock difference
ex: UART numbers
A UART receives 10-bit frames at 9600 bps.
$ f_{RCP}&=16(9600)=153.6\ \mathrm{kHz}
$ t_{error}&\le\frac{1}{153\,600}=6.51\ \mu\mathrm s
$ \Delta&\lt\frac{0.5}{10}=5\%
ans: 153.6 kHz, 6.51 μs and 5%
A **USRT** does the same for synchronous data, and a **USART** can do both.

# 4.4 Between the computer and the line
!lcu | A host computer, its front-end processor and remote terminals. | 640
- **Line control unit (LCU)**: serves the line: serial-parallel conversion, error checking, adding control characters, and polling. It directs the traffic.
- **Front-end processor (FEP)**: a small computer that does the LCU work for a large host at the central site, so that the host is free to process data.
- **Cluster controller**: the LCU for a group of terminals at the remote site.
- **Modem**: changes digital signals to a form that suits an analog line, and back.

# 4.5 The RS-232 interface
RS-232 (V.24/V.28) joins a DTE and a DCE with up to 25 wires, about 15 m, at up to about 20 kbps.
| Pin (DB-25) | Name | From
| 2 | TD, transmit data | DTE
| 3 | RD, receive data | DCE
| 4 | RTS, request to send | DTE
| 5 | CTS, clear to send | DCE
| 6 | DSR, data set ready | DCE
| 7 | SG, signal ground | none
| 8 | RLSD (CD), carrier detect | DCE
| 20 | DTR, data terminal ready | DTE
| 22 | RI, ring indicator | DCE

| &nbsp; | Driver output | Terminator input
| Logic 1 (mark), OFF | −5 to −15 V | −3 to −25 V
| Logic 0 (space), ON | +5 to +15 V | +3 to +25 V
Between −3 and +3 V the state is not defined.
@RS-232 noise margin
ex: noise margin
A driver gives ±9 V.
$ \mathrm{NM}&=9-3=6\ \mathrm V
ans: 6 V
RS-449 and RS-530 use balanced circuits (RS-422), and are faster and longer. USB and Ethernet have replaced them in most equipment.

# 4.6 Multiplexers and concentrators
A **multiplexer** puts several channels on one line. In **synchronous TDM** each channel owns a time slot, used or not.
@Synchronous TDM line rate
The T1 carrier is the classic example: 24 voice channels of 8 bits and one framing bit, 8000 times a second.
@T1 line rate
A **statistical multiplexer** gives slots only to channels that have data, so more channels fit on the line. Each piece must then carry an address.
@Statistical multiplexing
A **concentrator** is smarter: it stores data, changes speed and code, checks errors, and sends to the host on fewer lines. In a multiplexer the capacity in equals the capacity out. In a concentrator the input can be greater.
ex: statistical multiplexer
2400 bps terminals are active 20% of the time. How many can share 19.2 kbps?
$ n&=\frac{19\,200}{2400(0.20)}=40
ans: 40 on the average, against 8 with synchronous TDM

tip: Key ideas
- Start bit = 0, stop bit = 1, idle = 1.
- UART clock = 16 × bit rate.
- RS-232: logic 1 is negative.
- TDM: fixed slots. Statistical TDM: slots on demand.

trap:
- Counting the parity bit as data in the efficiency.
- Taking a positive RS-232 voltage as a logic 1.
- Forgetting the T1 framing bit (1.536 is not 1.544 Mbps).
- Treating bps and characters per second as the same.
""", r"""
In asynchronous transmission, the start bit is always a :: logic 0 :: logic 1 :: parity bit :: copy of the first data bit :: The idle line is a 1, so the start bit makes a change.
Synchronous transmission marks the start of a block with :: SYN characters or a flag :: a start bit before each character :: a stop bit :: a parity bit :: There are no start and stop bits.
A UART converts data between :: parallel and serial form :: analog and digital form :: ASCII and EBCDIC :: two-wire and four-wire form :: It also handles start, stop and parity bits.
A UART reports a framing error when :: no stop bit is found where one is expected :: the parity is wrong :: a character was not read in time :: the line is idle :: The third case is an overrun.
Why does a UART receiver sample 16 times per bit? :: To find the centre of each bit and reject noise :: To raise the bit rate 16 times :: To send 16 bits at once :: To add parity :: It checks the start bit again after 7 clocks.
Which device handles the communications work for a large host computer? :: Front-end processor :: UART :: Repeater :: Terminator :: It relieves the host of line control.
On an RS-232 data line, a logic 1 is a :: negative voltage :: positive voltage :: zero voltage :: high impedance :: From −5 to −15 V at the driver.
Which RS-232 signal does the DTE raise to ask for permission to send? :: RTS :: CTS :: RI :: DSR :: The DCE answers with CTS.
In synchronous TDM, a channel with nothing to send :: still uses its time slot :: gives its slot to another channel :: raises the line rate :: is disconnected :: That is why statistical TDM is more efficient.
How does a concentrator differ from a simple multiplexer? :: It stores and processes data, and its input capacity can exceed its output :: It works only with analog signals :: It has only one input :: It never checks errors :: A multiplexer only interleaves channels.
Which format has the lower overhead for long messages? :: Synchronous :: Asynchronous :: Both are the same :: Neither has overhead :: Its overhead is added once per block.
A computer connected to a modem is a :: DTE :: DCE :: LCU :: UART :: The modem is the DCE.
How many voice channels does a T1 carrier hold? :: 24 :: 30 :: 32 :: 12 :: The European E1 holds 30 voice channels.
RS-232 received voltages between −3 V and +3 V are :: undefined :: logic 1 :: logic 0 :: the idle state :: This gap gives protection against noise.
""")

@c.t(4)
def aeff(r):
    d, p, s = r.choice([5, 7, 8]), r.choice([0, 1]), r.choice([1, 1.5, 2]); T_ = 1 + d + p + s; v = 100 * d / T_
    return N(r"An asynchronous frame has 1 start bit, ‹d› data bits, ‹'one parity bit' if p else 'no parity bit'› and \(‹s›\) stop bit‹'' if s==1 else 's'›. Find its efficiency.", v, [100 * (d + p) / T_ if p else 100 * d / (d + s), 100 * d / (d + 1), 100 - v, 100 * (T_ - 1) / T_], r"\%", r"The frame has \(1+‹d›+‹p›+‹s›=‹T_›\) bits. \(\eta=\frac{‹d›}{‹T_›}\times100=\)‹ANS›.")
@c.t(4)
def acps(r):
    R, d, p, s = r.choice([300, 1200, 2400, 9600, 19200, 115200]), r.choice([7, 8]), r.choice([0, 1]), r.choice([1, 2]); T_ = 1 + d + p + s; v = R / T_
    return N(r"How many characters per second does a \(‹R›\) bps asynchronous link carry with 1 start, ‹d› data, ‹p› parity and ‹s› stop bit‹'' if s==1 else 's'›?", v, [R / d, R / 8 if d != 8 else R / (T_ + 1), R / (T_ - 1), R * T_ / 100], "", r"Each character takes \(1+‹d›+‹p›+‹s›=‹T_›\) bits. \(\frac{‹R›}{‹T_›}=\)‹ANS›.")
@c.t(4)
def seff(r):
    n, o = r.choice([64, 128, 256, 512, 1024]), r.randint(5, 14); v = 100 * n / (n + o); k = r.random() < .5; R = r.choice([2400, 4800, 9600, 56000]); t = (n + o) * 8 / R * 1e3
    if k: return N(r"A synchronous block has ‹n› data characters and ‹o› overhead characters (SYN, STX, ETX, BCC and so on). Find its efficiency.", v, [100 * (n - o) / n, 100 * o / (n + o), 100 * n / (n + 2 * o), v / 2], r"\%", r"\(\eta=\frac{‹n›}{‹n›+‹o›}\times100=\)‹ANS›.")
    return N(r"A synchronous block has ‹n› data characters and ‹o› overhead characters of 8 bits. How long does it take at ‹R› bps?", t, [n * 8 / R * 1e3 if o / n > .06 else t * 1.25, t / 8, t * 2, (n + o) * 10 / R * 1e3], "ms", r"\(t=\frac{(‹n›+‹o›)(8)}{‹R›}=\)‹ANS›.")
@c.t(4)
def uclk(r):
    R = r.choice([300, 1200, 2400, 4800, 9600, 19200, 38400, 115200]); k = r.random() < .5; v = 16 * R / 1e3 if k else 1e6 / (16 * R)
    return N(r"A UART receives data at \(‹R›\) bps. Find ‹'its receive clock frequency' if k else 'the largest error in locating the start bit'› (clock 16 times the bit rate).", v, [R / 1e3, 8 * R / 1e3, R / 16 / 1e3, 32 * R / 1e3] if k else [1e6 / R, 1e6 / (8 * R), 1e6 / (32 * R), 16e6 / R], "kHz" if k else r"\mu s", r"\(f=16(‹R›)=\)‹ANS›." if k else r"One clock period: \(\frac{1}{16(‹R›)}=\)‹ANS›.")
@c.t(4)
def drift(r):
    n = r.choice([8, 9, 10, 11, 12]); v = 50 / n; return N(r"An asynchronous frame is ‹n› bits long. By what percentage may the receiver clock differ before the last bit is sampled wrongly?", v, [100 / n, 50 / (n + 8), n, 25 / n], r"\%", r"The sampling point may move by at most half a bit over ‹n› bits. \(\frac{0.5}{‹n›}\times100=\)‹ANS›.")
@c.t(4)
def nmar(r):
    V = r.choice([5, 6, 7, 8, 9, 10, 12, 15]); return N(r"An RS-232 driver produces \(\pm‹V›\) V. Find the noise margin.", V - 3, [V, V + 3, V - 5 if V > 5 else 1, 2 * V, 3 if V != 6 else 4], "V", r"The terminator needs at least 3 V. \(\mathrm{NM}=‹V›-3=\)‹ANS›.")
@c.t(4)
def rslv(r):
    V = r.choice([-12, -9, -6, -4, -2, 1, 2, 4, 5, 8, 11, 14]); a = "Logic 1 (mark)" if V <= -3 else "Logic 0 (space)" if V >= 3 else "Undefined"
    return Mc(r"An RS-232 receiver sees \(‹V›\) V on a data line. What does it mean?", [a] + [x for x in ("Logic 1 (mark)", "Logic 0 (space)", "Undefined", "Idle line with a parity error") if x != a], "Below −3 V is a logic 1, above +3 V is a logic 0, and the space between them is undefined.")
@c.t(4)
def rspin(r):
    P = {"TD": ("transmit data", 2, "DTE"), "RD": ("receive data", 3, "DCE"), "RTS": ("request to send", 4, "DTE"), "CTS": ("clear to send", 5, "DCE"), "DSR": ("data set ready", 6, "DCE"), "DTR": ("data terminal ready", 20, "DTE"), "RI": ("ring indicator", 22, "DCE")}; k = r.choice(list(P)); n, p, s = P[k]; f = lambda a, b: f"Pin {a}, driven by the {b}"; o = "DCE" if s == "DTE" else "DTE"; q = r.choice([x[1] for x in P.values() if x[1] != p])
    return Mc(r"On an RS-232 DB-25 connector, where is ‹k› (‹n›)?", [f(p, s), f(p, o), f(q, s), f(q, o)], "‹k› is on pin ‹p›. The ‹s› drives it.")
@c.t(4)
def tdmr(r):
    n, R, o = r.choice([4, 6, 8, 12, 16]), r.choice([1.2, 2.4, 4.8, 9.6, 64]), r.choice([0, 2, 5, 10]); v = n * R * (1 + o / 100)
    return N(r"A synchronous TDM multiplexer joins ‹n› channels of \(‹R›\) kbps‹'' if o==0 else ' and adds '+str(o)+'% for synchronization'›. Find the line rate.", v, [n * R * (1 + o / 100) / 2, n * R if o > 3 else n * R * 1.25, R, (n + 1) * R * 1.5, (n - 1) * R], "kbps", r"\(‹n›(‹R›)‹'' if o==0 else '('+sci(1+o/100)+')'›=\)‹ANS›.")
@c.t(4)
def tfrm(r):
    n, b, x = r.choice([(24, 8, 1), (32, 8, 0), (12, 8, 4), (48, 8, 2), (30, 8, 16)]); v = (n * b + x) * 8000 / 1e6
    return N(r"A PCM multiplexer takes ‹b› bits from each of ‹n› channels and adds ‹x if x else 'no'› overhead bit‹'' if x==1 else 's'› per frame. It sends 8000 frames per second. Find the line rate.", v, [n * b * 8000 / 1e6 if x / (n * b) > .04 else v * 1.25, v / 8, (n + x) * b * 8000 / 1e6 if x > 1 else v * 2, v / 2], "Mbps", r"One frame has \(‹n›(‹b›)+‹x›=‹n*b+x›\) bits. \(‹n*b+x›(8000)=\)‹ANS›.")
@c.t(4)
def smux(r):
    R, L_, a = r.choice([1200, 2400, 4800, 9600]), r.choice([9.6, 19.2, 56, 64, 128]), r.choice([10, 20, 25, 40, 50]); v = L_ * 1e3 / (R * a / 100); 
    if v < 3 or v != int(v): return smux(r)
    return N(r"‹R› bps terminals are active ‹a›% of the time. On the average, how many can share a \(‹L_›\) kbps line through a statistical multiplexer?", v, [L_ * 1e3 / R, v / 2, v * (100 - a) / 100, 2 * v], "", r"On the average each needs \(‹R›(‹a/100›)=‹R*a/100›\ \mathrm{bps}\). \(\frac{‹L_*1e3›}{‹R*a/100›}=\)‹ANS›.")
