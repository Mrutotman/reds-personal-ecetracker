from comm3_core import *

# ---------------------------------------------------------------- M8
c.module(8, "LAN, MAN, WAN and GAN", "LAN to GAN", "Tomasi: Data-Link Protocols and Data Communications Networks; Frenzel Ch. 12, 21", r"""
Compare LANs, MANs, WANs and GANs, and baseband with broadband transmission
Explain CSMA/CD, token passing and CSMA/CA
Read Ethernet names and frames, and find slot time, frame time and frame rate
Tell hubs, bridges, switches, routers and gateways apart
""", r"""
Slot time of Ethernet :: t_{slot}=\frac{512}{f_b}
Smallest frame that can detect a collision :: L_{min}=2\,t_p\,f_b
Ethernet frame time :: t_f=\frac{8(F+8)}{f_b}
Largest frame rate :: \text{frames/s}=\frac{f_b}{8(F+8+12)}
Useful share of an Ethernet frame :: \eta=\frac{D}{D+38}\times100\%\qquad(D\ge46)
Collision back-off :: t=r\,t_{slot},\qquad0\le r\le2^{k}-1,\quad k=\min(n,10)
Manchester signalling rate :: \text{baud}=2f_b
Token ring access time :: t_{max}=N\,\mathrm{THT}+t_{ring}
""", r"""
Networks are named by how far they reach. The shorter the network, the faster and cheaper each bit is.

# 8.1 Four sizes
| &nbsp; | LAN | MAN | WAN | GAN
| Reach | up to a few km | a city, tens of km | a country | the world
| Owner | one group | a company or a city | carriers | many carriers
| Typical rate | 100 Mbps to 10 Gbps | to 10 Gbps | 56 kbps to 100 Gbps | varies
| Examples | Ethernet, Wi-Fi | FDDI, metro Ethernet, WiMAX | frame relay, ATM, MPLS, leased lines | the Internet, satellite networks
**Baseband** LANs put the digital signal straight on the cable, one signal at a time, both ways. **Broadband** LANs share the cable by frequency-division multiplexing, one way per channel, over longer distances.

# 8.2 Who may use the medium?
**CSMA/CD** (carrier sense, multiple access with collision detection) is the method of classic Ethernet.
1. Listen. If the line is busy, wait.
2. If it is free, send, and keep listening.
3. If a collision is heard, stop and send a short jam signal.
4. Wait a random time, then try again.
@Collision back-off
where: n = number of collisions so far ; r = random whole number ; t_{slot} = slot time
After 16 collisions the station gives up.
A station must still be sending when news of a collision comes back from the far end. This sets the smallest frame.
@Smallest frame that can detect a collision
where: t_p = one-way propagation time from end to end (with the repeaters) ; f_b = bit rate
@Slot time of Ethernet
!csma | A collision: B starts just before the signal from A arrives. | 560
**Token passing** gives each station a turn. A small frame, the **token**, goes around; only its holder may send. There are no collisions, and the longest wait is known.
@Token ring access time
where: N = number of stations ; \mathrm{THT} = token holding time ; t_{ring} = time for one trip around the ring
**CSMA/CA** (collision avoidance) is for Wi-Fi, because a radio cannot hear others while it sends. It waits a random time first, and each frame is acknowledged.
ex: smallest frame
A 10 Mbps LAN has a one-way delay of 25.6 μs.
$ L_{min}&=2(25.6\times10^{-6})(10\times10^6)=512\ \text{bits}
ans: 512 bits = 64 bytes, the Ethernet minimum

# 8.3 Ethernet
An Ethernet name has three parts: **rate – signalling – medium**.
| Name | Rate | Medium | Longest segment
| 10Base5 | 10 Mbps | thick coax | 500 m
| 10Base2 | 10 Mbps | thin coax | 185 m
| 10Base-T | 10 Mbps | 2 pairs of UTP | 100 m
| 100Base-TX | 100 Mbps | 2 pairs, Cat 5 | 100 m
| 1000Base-T | 1 Gbps | 4 pairs, Cat 5e | 100 m
| 1000Base-LX | 1 Gbps | fiber, long wavelength | 5 km
| 10GBase-T | 10 Gbps | 4 pairs, Cat 6A | 100 m
!eth | The Ethernet frame. | 640
The **MAC address** has 48 bits, written as 12 hexadecimal digits. The first 24 bits name the maker. FF-FF-FF-FF-FF-FF is the broadcast address.
@Ethernet frame time
where: F = frame size from the destination address to the FCS, 64 to 1518 bytes ; 8 = bytes of preamble and start delimiter
Between frames there is a gap of 12 byte times.
@Largest frame rate
@Useful share of an Ethernet frame
where: D = bytes of user data in the frame ; 38 = 8 preamble + 14 header + 4 FCS + 12 gap
Data shorter than 46 bytes are **padded** to 46.
10 Mbps Ethernet uses the **Manchester** code, which has a change in the middle of every bit. The clock is easy to recover, but the line changes twice per bit.
@Manchester signalling rate
ex: frames per second
How many 64-byte frames fit in 100 Mbps?
$ \frac{100\times10^6}{8(64+20)}&=148\,810
ans: 148 810 frames per second

# 8.4 Connecting devices
| Device | Layer | What it does
| Repeater, hub | 1 | repeats every bit to all ports; one collision domain
| Bridge, switch | 2 | sends a frame only to the port of its MAC address; each port is its own collision domain
| Router | 3 | joins different networks by IP address; stops broadcasts
| Gateway | up to 7 | changes protocols
A full-duplex switch port has no collisions at all. This is why modern Ethernet does not really use CSMA/CD.

# 8.5 Other LANs and wireless LANs
**Token ring** (802.5): 4 or 16 Mbps. **FDDI**: two fiber rings, 100 Mbps, up to 200 km; if one ring breaks, the other heals it.
| Wi-Fi | Band (GHz) | Highest rate
| 802.11b | 2.4 | 11 Mbps
| 802.11a | 5 | 54 Mbps
| 802.11g | 2.4 | 54 Mbps
| 802.11n | 2.4 and 5 | 600 Mbps
| 802.11ac | 5 | about 7 Gbps

# 8.6 WAN and GAN links
WANs use leased lines (T1, T3), frame relay, ATM, SONET and MPLS. A GAN joins WANs across the seas through submarine fiber and satellites. Its main limits are the long delay, different national rules, and time zones.

tip: Key ideas
- CSMA/CD: listen before and while you send.
- 512 bits = 64 bytes = one slot.
- Hub: layer 1. Switch: layer 2. Router: layer 3.
- Token passing has a known longest wait.

trap:
- Using the one-way delay for the smallest frame. It is the round trip.
- Leaving out the preamble and the gap in the frame rate.
- Thinking that the 5 in 10Base5 is a speed. It is 500 m.
- Counting collision domains of a hub per port. A hub is one domain.
""", r"""
Which access method does classic Ethernet use? :: CSMA/CD :: CSMA/CA :: Token passing :: Polling :: Stations listen and detect collisions.
Which access method does Wi-Fi use? :: CSMA/CA :: CSMA/CD :: Token passing :: TDM :: A radio cannot hear a collision while it sends.
In a token ring, a station may send only when it :: holds the token :: hears silence :: is polled by a server :: has the lowest address :: So there are no collisions.
Which device sends a frame only to the port of its destination MAC address? :: Switch :: Hub :: Repeater :: Modem :: A hub repeats it to all ports.
Which device joins networks by using IP addresses? :: Router :: Switch :: Hub :: Bridge :: It works at layer 3.
In the name 10Base-T, the T means :: twisted pair :: token :: ten :: thick coax :: 10 is the rate in Mbps, and Base means baseband.
How long is a MAC address? :: 48 bits :: 32 bits :: 64 bits :: 128 bits :: It is written as 12 hexadecimal digits.
What is the smallest Ethernet frame (from address to FCS)? :: 64 bytes :: 46 bytes :: 128 bytes :: 1518 bytes :: 46 bytes are the smallest data field.
After a collision, an Ethernet station :: waits a random time :: sends again at once :: turns itself off :: asks for the token :: The range of the random time doubles after each collision.
FDDI is a :: 100 Mbps dual fiber ring :: 10 Mbps coax bus :: wireless LAN :: satellite network :: The second ring takes over if the first one breaks.
A network that joins WANs all over the world is a :: GAN :: MAN :: LAN :: PAN :: Global area network.
In a baseband LAN :: one digital signal uses the whole cable at a time :: many channels share the cable by frequency :: a modem is needed at every station :: only voice is carried :: Broadband LANs use frequency-division multiplexing.
The Manchester code is used because :: it has a transition in every bit, so the clock can be recovered :: it halves the bandwidth :: it corrects errors :: it needs no cable :: The price is twice the signalling rate.
Each port of an Ethernet switch is a separate :: collision domain :: token :: network address :: broadcast domain by default :: All ports still share one broadcast domain.
""")

RT = {10: "10 Mbps", 100: "100 Mbps", 1000: "1 Gbps", 10000: "10 Gbps"}
@c.t(8)
def lminq(r):
    R, d = r.choice([10, 16, 100, 1000]), r.choice([100, 200, 500, 1000, 2000, 2500]); tp = d / 200; v = 2 * tp * R
    return N(r"A CSMA/CD network runs at ‹R› Mbps over \(‹d›\) m of cable (\(v=2\times10^8\) m/s, no repeaters). Find the smallest frame that can detect a collision.", v, [v / 2, v / 8, 2 * v, v * 1.5], "bits", r"\(t_p=\frac{‹d›}{2\times10^8}=‹tp›\ \mathrm{\mu s}\). \(L=2t_pf_b=2(‹tp›)(‹R›)=\)‹ANS›.", 5)
@c.t(8)
def slotq(r):
    R = r.choice([10, 16, 100]); k = r.random() < .5; v = 512 / R if k else 512 / R / 2 * 200; 
    return N((r"Find the slot time (512 bit times) at ‹R› Mbps." if k else r"The slot time is 512 bit times. At ‹R› Mbps, what is the greatest cable distance if only cable delay counts (\(v=2\times10^8\) m/s)?"), v, [v / 2, 2 * v, v / 8, v * 1.5], r"\mu s" if k else "m", r"\(\frac{512}{‹R›\times10^6}=\)‹ANS›." if k else r"The round trip must fit in \(\frac{512}{‹R›}=‹512/R›\ \mathrm{\mu s}\), so \(t_p=‹256/R›\ \mathrm{\mu s}\). \(d=vt_p=\)‹ANS›.")
@c.t(8)
def ftim(r):
    F, R = r.choice([64, 128, 256, 512, 1024, 1518]), r.choice([10, 100, 1000]); v = 8 * (F + 8) / R
    return N(r"How long does a ‹F›-byte Ethernet frame take at ‹RT[R]›, with its 8 bytes of preamble?", v, [(F + 8) / R, 8 * F / R if F < 200 else 4 * F / R, 2 * v, 16 * (F + 20) / R * 1.2], r"\mu s", r"\(t=\frac{8(‹F›+8)}{‹R›\times10^6}=\)‹ANS›.")
@c.t(8)
def frat(r):
    F, R = r.choice([64, 128, 256, 512, 1518]), r.choice([10, 100, 1000]); v = R * 1e6 / (8 * (F + 20)); f = lambda x: L(f"{round(x):,}".replace(",", r"\,"))
    return Mc(r"Find the greatest number of ‹F›-byte frames per second at ‹RT[R]›. Count 8 bytes of preamble and a 12-byte gap.", [f(v), f(R * 1e6 / (F + 20)), f(2 * v), f(v / 2), f(v * 1.4)], r"Each frame takes the time of \(‹F›+8+12=‹F+20›\) bytes. \(\frac{‹R›\times10^6}{8(‹F+20›)}\) is ‹f(v)›.")
@c.t(8)
def ethe(r):
    D = r.choice([46, 100, 200, 500, 1000, 1500]); v = 100 * D / (D + 38)
    return N(r"An Ethernet frame carries ‹D› bytes of data. Overhead: 8 preamble, 14 header, 4 FCS and a 12-byte gap. Find the efficiency.", v, [100 * D / (D + 18) if D < 400 else 90.1, 100 * (D - 38) / D if D < 400 else 85, 100 * D / (D + 76) if D < 700 else 80, 50], r"\%", r"\(\eta=\frac{‹D›}{‹D›+38}\times100=\)‹ANS›.")
@c.t(8)
def padq(r):
    D = r.choice([1, 5, 10, 20, 28, 30, 40, 45]); return N(r"Only ‹D› byte‹'' if D==1 else 's'› of data must go in an Ethernet frame. How many bytes of padding are added?", 46 - D, [64 - D, 0, 46 - D + 18, 48 - D, 46], "", r"The data field needs at least 46 bytes. \(46-‹D›=\)‹ANS›.")
@c.t(8)
def boff(r):
    n = r.choice([1, 2, 3, 4, 5, 6, 10, 12]); k = min(n, 10); R = r.choice([10, 100]); w = r.random() < .5; m = 2 ** k - 1; v = m if w else m * 512 / R
    return N(r"An Ethernet station at ‹R› Mbps has had ‹n› collision‹'' if n==1 else 's'› in a row with the same frame. Find the ‹'greatest number of slots' if w else 'longest time'› it may wait.", v, [v * (m + 1) / m, v * 2 + (3 if w else 90), n if w else n * 512 / R, (m // 2 if w else v / 2) if m > 1 else 5], "" if w else r"\mu s", r"\(k=\min(‹n›,10)=‹k›\). \(r_{max}=2^{‹k›}-1=‹m›\). " + ("The answer is ‹ANS›." if w else r"\(t=‹m›\left(\frac{512}{‹R›}\right)=\)‹ANS›."))
@c.t(8)
def etnm(r):
    N_ = {"10Base5": "10 Mbps, thick coax, 500 m", "10Base2": "10 Mbps, thin coax, 185 m", "10Base-T": "10 Mbps, twisted pair, 100 m", "100Base-TX": "100 Mbps, twisted pair, 100 m", "1000Base-T": "1 Gbps, four twisted pairs, 100 m", "1000Base-LX": "1 Gbps, optical fiber, long wavelength", "10GBase-T": "10 Gbps, twisted pair, 100 m"}; k = r.choice(list(N_)); o = r.sample([x for x in N_ if x != k], 3)
    return Mc("What does the Ethernet name ‹k› describe?", [N_[k], *[N_[x] for x in o]], "The number is the rate, Base means baseband, and the last part is the medium or segment length: ‹N_[k]›.")
@c.t(8)
def cdom(r):
    a, b = r.randint(2, 6), r.randint(8, 24); k = r.random() < .5; v = b if k else 1
    return N(r"‹b› computers are connected to one ‹'switch' if k else 'hub'›, one on each port. How many collision domains are there?", v, [1 if k else b, b - 1, b / 2, b + 1, 2 * b], "", "Each switch port is its own collision domain. The answer is ‹ANS›." if k else "A hub repeats everything, so all its ports share one collision domain. The answer is ‹ANS›.")
@c.t(8)
def tokn(r):
    n, t, l = r.choice([10, 20, 25, 50, 100]), r.choice([5, 8, 10]), r.choice([.1, .2, .5, 1, 2]); v = n * t + l
    return N(r"A token ring has ‹n› stations. Each may hold the token for ‹t› ms, and one trip around the ring takes \(‹l›\) ms. What is the longest time between two turns of a station?", v, [t + l, n * l + t, v / 2, n * (t + l) if l > .4 else 2 * v], "ms", r"\(‹n›(‹t›)+‹l›=\)‹ANS›.", 5)
@c.t(8)
def manc(r):
    R = r.choice([1, 2, 4, 10, 16, 20]); k = r.random() < .7; v = 2 * R if k else R
    return N(r"A LAN sends ‹R› Mbps with ‹'Manchester' if k else 'NRZ'› code. Find the greatest signalling rate on the cable.", v, [R if k else 2 * R, R / 2, 4 * R, 3 * R], "Mbaud", "Manchester has up to two changes per bit. The answer is ‹ANS›." if k else "NRZ has at most one change per bit. The answer is ‹ANS›.")
@c.t(8)
def netsz(r):
    q, a = r.choice([("The computers of one engineering laboratory", "LAN"), ("The offices of a city government, joined by its own fiber", "MAN"), ("The branches of a bank in Luzon, Visayas and Mindanao", "WAN"), ("The offices of an airline on every continent", "GAN"), ("A phone, a watch and wireless earphones", "PAN")])
    o = [x for x in ("LAN", "MAN", "WAN", "GAN", "PAN") if x != a]; r.shuffle(o); return Mc("‹q›: what kind of network is this?", [a, *o[:3]], "The area covered decides the name: ‹a›.")

# ---------------------------------------------------------------- M9
c.module(9, "ISDN, B-ISDN and broadband access", "ISDN & broadband", "Tomasi: Data-Link Protocols and Data Communications Networks; Frenzel Ch. 11, 18, 19", r"""
Compare circuit, message and packet switching
Describe ISDN channels, interfaces and reference points
Work with ATM cells and SONET rates
Compare DSL, cable, fiber and wireless access
""", r"""
Basic rate interface (BRI) :: 2B+D=2(64)+16=144\ \mathrm{kbps}\quad(192\ \mathrm{kbps\ with\ overhead})
Primary rate, North America and Japan :: 23B+D=24(64)=1536\ \mathrm{kbps}\quad(1.544\ \mathrm{Mbps})
Primary rate, Europe and most other countries :: 30B+D+\text{framing}=32(64)=2.048\ \mathrm{Mbps}
ATM cell :: 53\ \text{bytes}=5\ \text{header}+48\ \text{payload}
Cells for a message :: n=\left\lceil\frac{\text{bytes}}{48}\right\rceil
ATM efficiency :: \eta=\frac{48}{53}=90.6\%
SONET line rate :: \text{OC-}n=n(51.84)\ \mathrm{Mbps}
SONET frame :: 9\ \text{rows}\times90n\ \text{bytes in }125\ \mu\mathrm s
DMT (ADSL) rate :: f_b=N_{tones}\times b\times4000
Packet switching over k links :: t=k\,\frac{L_p}{f_b}+(P-1)\frac{L_p}{f_b}
Message switching over k links :: t=k\,\frac{L_m}{f_b}
""", r"""
The telephone network was built for voice. This module follows the change from separate voice and data networks to one digital network for everything.

# 9.1 Three ways to switch
| &nbsp; | Circuit | Message | Packet
| Path | dedicated for the whole call | none | none
| Storage in the network | no | yes, whole messages | yes, small packets
| Delay | set-up time, then constant | long | short, but varies
| Example | telephone call | telegram | the Internet, X.25
Packet switching has two kinds. In the **datagram** service each packet finds its own way and may arrive out of order. In a **virtual circuit** all packets follow a path chosen at the start.
@Message switching over k links
@Packet switching over k links
where: L_m = message length (bits) ; L_p = packet length ; P = number of packets ; k = number of links
ex: why packets win
A 1 Mb message crosses 3 links of 1 Mbps, whole or in 100 packets of 10 kb.
$ t_{message}&=3\left(\frac{10^6}{10^6}\right)=3\ \mathrm s
$ t_{packet}&=3(10)+99(10)=1020\ \mathrm{ms}
ans: 3 s against 1.02 s (headers and propagation left out)
**X.25** is the ITU-T interface between a user and a public packet network. It has three layers: physical (X.21), link (LAPB) and packet. **Frame relay** is faster, because it leaves error correction to the ends.

# 9.2 ISDN
The **integrated services digital network** gives digital service from end to end for voice, data and pictures through one standard interface.
| Channel | Rate | Use
| B (bearer) | 64 kbps | voice or data of the user
| D | 16 kbps (BRI) or 64 kbps (PRI) | signalling; also slow packets
| H0 | 384 kbps | video and fast data
| H11 | 1536 kbps | video
| H12 | 1920 kbps | video
@Basic rate interface (BRI)
@Primary rate, North America and Japan
@Primary rate, Europe and most other countries
!isdn | ISDN equipment and reference points. | 640
- **TE1**: a terminal made for ISDN. **TE2**: an older terminal; it needs a **terminal adapter** (TA).
- **NT1**: ends the line of the carrier (layer 1). **NT2**: switching at the customer, such as a PBX (to layer 3).
- **Reference points**: R (TE2–TA), S (terminal–NT2), T (NT2–NT1) and U (NT1–exchange, the two-wire loop).
ex: how many B channels?
A 384 kbps video call runs on ISDN.
$ \frac{384}{64}&=6\ \text{B channels}
ans: 6 B channels, or one H0 channel

# 9.3 Broadband ISDN and ATM
**B-ISDN** goes above the primary rate, over fiber, to 155 and 622 Mbps. It carries everything in small cells with **asynchronous transfer mode** (ATM).
@ATM cell
@Cells for a message
@ATM efficiency
Cells are small and all alike, so hardware can switch them very quickly, and voice does not wait behind long data packets. The header holds the **virtual path** (VPI) and **virtual channel** (VCI) numbers. "Asynchronous" means that a channel gets cells when it needs them and not in fixed slots.
| Adaptation layer | Traffic
| AAL1 | constant bit rate: voice, circuit emulation
| AAL2 | variable bit rate with timing: compressed video
| AAL3/4, AAL5 | data
ex: cells
How many cells carry a 1500-byte packet, and how many bits are sent?
$ n&=\left\lceil\frac{1500}{48}\right\rceil=\lceil31.25\rceil=32
$ \text{bits}&=32(53)(8)=13\,568
ans: 32 cells and 13 568 bits

# 9.4 SONET / SDH
**SONET** is the optical transport system. Its basic electrical signal is STS-1; on fiber it is OC-1. The world standard SDH starts at STM-1 = OC-3.
@SONET line rate
@SONET frame
| Optical level | Rate (Mbps) | SDH
| OC-1 | 51.84 | –
| OC-3 | 155.52 | STM-1
| OC-12 | 622.08 | STM-4
| OC-48 | 2488.32 | STM-16
| OC-192 | 9953.28 | STM-64
Three of the 90 columns of STS-1 are transport overhead.

# 9.5 Broadband access
- **Dial-up modem**: up to 56 kbps on a voice channel.
- **DSL**: uses the local loop above the voice band. **ADSL** is asymmetric: faster down than up. The rate falls quickly with distance, up to about 5.5 km. **VDSL** is faster on short loops.
- **Cable modem** (DOCSIS): shares the coax of the cable TV system.
- **Fiber (PON, FTTH)**: glass to the home; the highest rates.
- **Wireless**: LTE and 5G, WiMAX, satellite.
ADSL uses **discrete multitone** (DMT): 256 tones, 4.3125 kHz apart, each with its own QAM.
@DMT (ADSL) rate
where: N_{tones} = tones in use ; b = average bits per symbol on a tone (up to 15) ; 4000 = symbols per second
ex: ADSL downstream
200 tones carry 8 bits each.
$ f_b&=200(8)(4000)=6.4\ \mathrm{Mbps}
ans: 6.4 Mbps

tip: Key ideas
- B carries the user, D carries the signalling.
- BRI 144 kbps; PRI 1.544 or 2.048 Mbps.
- ATM: 53 = 5 + 48.
- OC-n = n × 51.84 Mbps.

trap:
- Taking D as 16 kbps in the primary rate. It is 64 kbps.
- Dividing a message by 53 to get the number of cells. Divide by 48.
- Rounding the number of cells down.
- Thinking that ADSL has the same speed both ways.
""", r"""
Which switching method keeps a dedicated path for the whole call? :: Circuit switching :: Packet switching :: Message switching :: Datagram service :: The telephone network works this way.
An ISDN B channel carries :: 64 kbps :: 16 kbps :: 56 kbps :: 144 kbps :: It is the bearer channel.
What is the main use of the ISDN D channel? :: Signalling :: Video :: Framing only :: Clock recovery :: It can also carry slow packet data.
How many bytes are in an ATM cell? :: 53 :: 48 :: 64 :: 128 :: 5 bytes of header and 48 of payload.
In ISDN, a terminal that was not made for ISDN is a :: TE2 :: TE1 :: NT1 :: NT2 :: It needs a terminal adapter.
Which ISDN reference point is the two-wire line to the exchange? :: U :: S :: T :: R :: It lies between NT1 and the central office.
B-ISDN uses which transfer mode? :: ATM :: BSC :: Token passing :: CSMA/CD :: Asynchronous transfer mode uses short fixed cells.
The A in ADSL means :: asymmetric :: analog :: asynchronous :: automatic :: Downstream is faster than upstream.
ATM cells are small and equal in size mainly so that :: switching is fast and delay is small :: no header is needed :: errors cannot happen :: only data can be carried :: Voice does not wait behind long packets.
X.25 is a standard for :: the interface to a public packet network :: local area networks :: modem modulation :: character codes :: It has a physical, a link and a packet layer.
In which packet service may packets arrive out of order? :: Datagram :: Virtual circuit :: Circuit switching :: Permanent virtual circuit :: Each datagram is routed by itself.
The first level of SDH, STM-1, equals :: OC-3 :: OC-1 :: OC-12 :: OC-48 :: Both run at 155.52 Mbps.
Which ATM adaptation layer suits constant bit rate traffic such as voice? :: AAL1 :: AAL2 :: AAL5 :: AAL3/4 :: It is also used for circuit emulation.
Which ISDN unit ends the line of the carrier at the customer's place? :: NT1 :: TE1 :: TA :: NT2 :: It works at layer 1.
""")

@c.t(9)
def isdnr(r):
    b, d, n = r.choice([(2, 16, "basic rate (2B + D)"), (23, 64, "primary rate (23B + D)"), (30, 64, "primary rate (30B + D)")]); k = r.random() < .5; v = b * 64 + d if k else b * 64
    return N(r"Find the total rate of the ‹'B and D channels' if k else 'B channels only'› of an ISDN ‹n› interface.", v, [b * 64 if k else b * 64 + d, b * 56 + d if d == 64 else 160, (b + 1) * 64 if d == 16 else (b + 2) * 64, b * 64 + (80 - d), b * 32], "kbps", r"\(‹b›(64)" + (r"+‹d›" if k else "") + r"=\)‹ANS›.", 6)
@c.t(9)
def bch(r):
    R = r.choice([128, 256, 320, 384, 512, 768, 1024, 1472]); return N(r"How many ISDN B channels are needed for ‹R› kbps?", R / 64, [R / 56, R / 16, R / 144 if R > 200 else 3, R / 64 + 1, R / 64 * 2], "", r"\(\frac{‹R›}{64}=\)‹ANS›.")
@c.t(9)
def cells(r):
    s = r.choice([100, 200, 500, 576, 1000, 1500, 4000, 9000]); n = math.ceil(s / 48); k = r.choice([0, 1]); v = [n, 100 * s / (n * 53)][k]
    return N(r"A ‹s›-byte message is sent in ATM cells. Find the ‹['number of cells','overall efficiency (message bytes over bytes sent)'][k]›.", v, [math.ceil(s / 53) if math.ceil(s / 53) != n else n + 2, n - 1, n + 1, math.ceil(s / 48 * 1.2)] if k == 0 else [90.57 if abs(v - 90.57) > 3 else 81, 100 * s / (n * 48) if abs(100 * s / (n * 48) - v) > 3 else 75, 100 - v, v / 2], "" if k == 0 else r"\%", r"\(\frac{‹s›}{48}=‹s/48›\), so ‹n› cells are needed. " + (r"The answer is ‹ANS›." if k == 0 else r"\(\eta=\frac{‹s›}{‹n›(53)}\times100=\)‹ANS›."))
@c.t(9)
def atmr(r):
    R = r.choice([1.536, 25.6, 44.21, 149.76, 599.04, 100, 10]); k = r.random() < .5; v = R * 48 / 53 if k else 424 / R
    return N(r"ATM cells fill a \(‹R›\) Mbps channel. Find the ‹'user (payload) rate' if k else 'time of one cell'›.", v, [R, R * 43 / 53, R * 5 / 53, R * 53 / 58 * .8] if k else [384 / R * .8, 53 / R, 2 * v, 848 / R * 1.2], "Mbps" if k else r"\mu s", r"\(‹R›\left(\frac{48}{53}\right)=\)‹ANS›." if k else r"\(\frac{53(8)}{‹R›\times10^6}=\)‹ANS›.")
@c.t(9)
def ocn(r):
    n = r.choice([1, 3, 9, 12, 24, 48, 192, 768]); k = r.random() < .7; v = n * 51.84 if k else n * 51.84 * 87 / 90
    return N(r"Find the ‹'line rate' if k else 'rate left after the transport overhead (3 of every 90 columns)'› of OC-‹n›.", v, [n * 155.52, n * 64, v / 2, n * 44.736 if k else n * 44.7], "Mbps", r"\(‹n›(51.84)=\)‹ANS›." if k else r"\(‹n›(51.84)\left(\frac{87}{90}\right)=\)‹ANS›.", 5)
@c.t(9)
def dmt(r):
    n, b = r.choice([20, 25, 100, 128, 150, 200, 223]), r.choice([2, 4, 6, 8, 10, 12]); v = n * b * 4000 / 1e6
    return N(r"An ADSL modem uses ‹n› tones with an average of ‹b› bits each, at 4000 symbols per second. Find its bit rate.", v, [n * 2 ** min(b, 6) * 4000 / 1e6 if 2 ** min(b, 6) != b and b > 2 else 3 * v, n * 4000 / 1e6, v / 2, n * b * 4312.5 / 1e6 * 1.3], "Mbps", r"\(f_b=‹n›(‹b›)(4000)=\)‹ANS›.")
@c.t(9)
def tonf(r):
    k = r.choice([7, 32, 38, 64, 100, 128, 200, 255]); v = k * 4.3125; return N(r"ADSL tones are 4.3125 kHz apart. Find the frequency of tone number ‹k›.", v, [k * 4, v / 2, (k + 8) * 4.3125 * 1.1, k * 8.625], "kHz", r"\(f=‹k›(4.3125)=\)‹ANS›.", 5)
@c.t(9)
def msw(r):
    L_, k, R = r.choice([1, 2, 5, 8]), r.randint(2, 5), r.choice([1, 2, 10]); P = r.choice([50, 100, 200, 500]); w = r.random() < .5; tp = L_ * 1e3 / P / R; v = k * L_ / R * 1e3 if w else (k + P - 1) * tp
    return N(r"A ‹L_› Mb message crosses ‹k› links of ‹R› Mbps with store-and-forward ‹'message switching' if w else 'packet switching, in '+str(P)+' equal packets'›. Find the total transmission time (no headers, no propagation).", v, [L_ / R * 1e3 if w or k > 9 else k * L_ / R * 1e3, k * P * tp if not w else (k + 1) * L_ / R * 1e3, k * tp, v / 2], "ms", r"\(t=‹k›\left(\frac{‹L_›}{‹R›}\right)=\)‹ANS›." if w else r"One packet takes \(\frac{‹L_*1e3/P›}{‹R›}=‹tp›\) ms. \(t=(‹k›+‹P›-1)(‹tp›)=\)‹ANS›.", 5)
@c.t(9)
def swid(r):
    q, a = r.choice([("A fixed path is set up before the talk and kept until the end.", "Circuit switching"), ("The whole telegram is stored at each office and then passed on.", "Message switching"), ("The message is cut into small numbered pieces, and each finds its own way.", "Packet switching (datagram)"), ("The message is cut into packets that all follow a path chosen at the start.", "Packet switching (virtual circuit)")])
    return Mc("‹q› Which method is this?", [a] + [x for x in ("Circuit switching", "Message switching", "Packet switching (datagram)", "Packet switching (virtual circuit)") if x != a], "This is ‹a[0].lower()+a[1:]›.")
@c.t(9)
def isdnt(r):
    P = {"TE1": "A terminal made for ISDN", "TE2": "A non-ISDN terminal", "TA": "An adapter for a non-ISDN terminal", "NT1": "The unit that ends the carrier's line (layer 1)", "NT2": "Customer switching equipment such as a PBX"}; k = r.choice(list(P)); o = r.sample([x for x in P if x != k], 3)
    return Mc("What is ‹k› in ISDN?", [P[k], *[P[x] for x in o]], "‹k›: ‹P[k][0].lower()+P[k][1:]›.")
@c.t(9)
def dlt(r):
    S, u, R, n = r.choice([(5, "MB", 56, "56 kbps dial-up"), (5, "MB", 128, "two ISDN B channels"), (25, "MB", 1544, "a T1 line"), (100, "MB", 8000, "8 Mbps ADSL"), (700, "MB", 25000, "a 25 Mbps VDSL line"), (100, "MB", 2048, "an E1 line"), (10, "MB", 1536, "a 1536 kbps H11 channel")]); t = S * 8e3 / R; f, w = (60, "min") if t > 300 else (1, "s"); v = t / f
    return N(r"How long does a ‹S› MB file take over ‹n›? (1 MB = 10⁶ bytes, no overhead)", v, [v / 8, 2 * v, v * 1.25, v / 2], w, r"\(t=\frac{‹S›\times10^6(8)}{‹R›\times10^3}=‹t›\) s. The answer is ‹ANS›.")

# ---------------------------------------------------------------- M10
c.module(10, "Multiple access: FDMA, TDMA, CDMA and WDM", "Multiple access", "Tomasi: Cellular Telephone Systems; Digital T-Carriers; Frenzel Ch. 10, 11, 19, 20", r"""
Explain how users share a band by frequency, time, code and wavelength
Find the number of channels and users in FDMA and TDMA systems
Find processing gain and capacity in CDMA, and use orthogonal codes
Relate wavelength spacing to frequency spacing in WDM
""", r"""
FDMA channels :: N=\frac{B_t-2B_g}{B_c}
TDMA users :: N=\frac{m\,(B_t-2B_g)}{B_c}
TDMA frame efficiency :: \eta=\left(1-\frac{b_{OH}}{b_T}\right)\times100\%
Rate per user in TDMA :: R_u=\frac{f_b}{m}\ \text{(with the overhead)}
Processing gain :: G_p=\frac{B_{ss}}{f_b}\approx\frac{f_{chip}}{f_b}
Signal-to-noise ratio in CDMA :: \frac{E_b}{N_0}=\frac{G_p}{N-1}
CDMA capacity :: N=1+\frac{G_p}{E_b/N_0}
CDMA capacity with voice activity and sectors :: N_s=1+\frac{G_p}{E_b/N_0}\cdot\frac1\alpha,\qquad N_{cell}=3N_s
Orthogonal codes :: \sum_ia_ib_i=0
Frequency reuse :: C=M\,(N\,k),\qquad N=i^2+ij+j^2
WDM spacing :: \Delta\lambda=\frac{\lambda^2}{c}\,\Delta f
""", r"""
**Multiplexing** joins signals that are already in one place. **Multiple access** lets users in different places share one medium, for example many phones and one base station.

# 10.1 Four ways to share
!access | FDMA, TDMA and CDMA in frequency and time. | 640
| Method | Each user gets | Strong point | Weak point
| FDMA | a frequency band, all the time | simple, no timing | guard bands; intermodulation
| TDMA | a time slot, the full band | one carrier; easy to change rates | needs synchronization and guard times
| CDMA | a code, the full band all the time | soft limit, private, resists interference | needs power control
| WDM(A) | a wavelength on a fiber | huge capacity | costly optics
**OFDMA** (LTE, Wi-Fi 6) is a mix: many narrow orthogonal carriers, given out in small blocks of frequency and time. **SDMA** reuses the band in different directions with narrow beams.

# 10.2 FDMA
@FDMA channels
where: B_t = whole band ; B_g = guard band at each edge ; B_c = width of one channel
A two-way call takes two channels: one to the base station (reverse) and one from it (forward). This is **frequency-division duplex** (FDD).
ex: an AMPS operator
An operator has 12.5 MHz in each direction, 10 kHz guard bands and 30 kHz channels.
$ N&=\frac{12.5\times10^6-2(10\times10^3)}{30\times10^3}=416
ans: 416 channels

# 10.3 TDMA
The users take turns on one carrier. Real systems use FDMA first, then TDMA on each carrier.
@TDMA users
where: m = time slots on each carrier
@Rate per user in TDMA
@TDMA frame efficiency
where: b_{OH} = overhead bits in a frame (preamble, guard, synchronization) ; b_T = all the bits in a frame
!tdma | A TDMA frame with its slots. | 600
| System | Carrier | Slots | Bit rate
| IS-54/136 | 30 kHz | 3 (6 half rate) | 48.6 kbps
| GSM | 200 kHz | 8 | 270.833 kbps
ex: GSM
GSM has 25 MHz each way, 200 kHz carriers and 8 slots. No guard band.
$ N&=\frac{8(25\times10^6)}{200\times10^3}=1000
$ R_u&=\frac{270.833}{8}=33.85\ \mathrm{kbps}
ans: 1000 users, with 33.85 kbps each before overhead

# 10.4 CDMA
Each bit is multiplied by a fast **chip** code, so the signal is spread over a wide band (direct sequence). The receiver multiplies by the same code and gets the bit back. Other users look like weak noise.
@Processing gain
where: B_{ss} = spread bandwidth ; f_{chip} = chip rate ; f_b = bit rate of the user
All users send at once, so each hears the other N − 1.
@Signal-to-noise ratio in CDMA
@CDMA capacity
People talk only part of the time (activity α ≈ 3/8 to 0.4), and antennas with three sectors hear only a third of the users.
@CDMA capacity with voice activity and sectors
ex: IS-95
The chip rate is 1.2288 Mcps, the bit rate 9.6 kbps, and E_b/N_0 = 7 dB is needed. Find the capacity of one carrier.
$ G_p&=\frac{1228.8}{9.6}=128\ (21.1\ \mathrm{dB}),\qquad10^{0.7}=5.012
$ N&=1+\frac{128}{5.012}=26.5
ans: 26 users, before voice activity and sectors are counted
**Power control** is a must: without it a near phone would cover a far one (the **near-far problem**).
**Walsh codes** are orthogonal: the sum of their products is zero, so users with different codes do not disturb each other.
@Orthogonal codes
ex: sending with codes
A has code (+1 +1 +1 +1) and sends 1. B has code (+1 −1 +1 −1) and sends 0 (−1).
$ \text{sum on the air}&=(1,1,1,1)+(-1,1,-1,1)=(0,2,0,2)
$ A:\ \frac{0+2+0+2}{4}&=+1,\qquad B:\ \frac{0-2+0-2}{4}=-1
ans: both bits come back correctly
**Frequency hopping** is another kind of spread spectrum: the carrier jumps in a pattern that only the receiver knows (Bluetooth).

# 10.5 Reusing the band: cells
A cellular system uses the same channels again in cells that are far enough apart.
@Frequency reuse
where: C = total channels in service ; M = number of clusters ; N = cells in a cluster ; k = channels in each cell ; i,\ j = whole numbers
ex: cluster size
i = 2 and j = 1, with 490 channels in the band.
$ N&=2^2+2(1)+1^2=7,\qquad k=\frac{490}{7}=70
ans: 7 cells in a cluster, 70 channels per cell

# 10.6 WDM
On a fiber, each user or stream has its own wavelength. **CWDM** has 20 nm spacing. **DWDM** has 0.8 nm (100 GHz) or less around 1550 nm.
@WDM spacing
where: \lambda = centre wavelength (m) ; c = 3×10⁸ m/s
ex: DWDM spacing
Find the wavelength spacing for 100 GHz at 1550 nm.
$ \Delta\lambda&=\frac{(1550\times10^{-9})^2}{3\times10^8}(100\times10^9)=0.801\ \mathrm{nm}
ans: 0.8 nm. Forty channels of 10 Gbps then carry 400 Gbps.

tip: Key ideas
- FDMA: by frequency. TDMA: by time. CDMA: by code. WDM: by colour.
- Processing gain = chip rate / bit rate.
- CDMA needs power control.
- Real systems combine two methods.

trap:
- Subtracting only one guard band. There are two edges.
- Putting E_b/N_0 in decibels into the capacity formula.
- Counting a two-way call as one channel when the band holds both directions.
- Taking any i and j. Only sizes such as 1, 3, 4, 7, 9, 12 fit.
""", r"""
In which access method does each user have a private frequency band all the time? :: FDMA :: TDMA :: CDMA :: CSMA :: AMPS used it with 30 kHz channels.
In which access method do users take turns in time slots on the same carrier? :: TDMA :: FDMA :: CDMA :: WDM :: GSM has 8 slots on each carrier.
In CDMA, users are separated by :: codes :: time slots :: frequencies :: cables :: All of them use the same band at the same time.
Why does CDMA need careful power control? :: A near user could cover a far user :: The codes change with power :: Batteries would explode :: Time slots would overlap :: This is the near-far problem.
Wavelength-division multiplexing is used on :: optical fiber :: coaxial cable :: twisted pair :: AM radio :: Each channel has its own colour of light.
A GSM carrier is divided into how many time slots? :: 8 :: 3 :: 24 :: 6 :: The carrier is 200 kHz wide.
The processing gain of a CDMA system is the ratio of :: chip rate to bit rate :: bit rate to chip rate :: carrier power to noise :: users to channels :: It tells how far the signal is spread.
Two codes are orthogonal if the sum of their products is :: zero :: one :: the code length :: negative :: Then they do not disturb each other.
Guard times in TDMA are needed because :: users are at different distances from the base :: the band is too wide :: codes are not orthogonal :: light travels in glass :: Bursts could overlap when they arrive.
Which system uses frequency hopping? :: Bluetooth :: AMPS :: GSM voice coding :: T1 carrier :: It jumps among 79 channels.
A cell cluster size that is NOT possible is :: 5 :: 3 :: 4 :: 7 :: N = i² + ij + j² gives 1, 3, 4, 7, 9, 12 …
The access method of LTE downlinks is :: OFDMA :: FDMA alone :: CSMA/CD :: token passing :: Users get blocks of orthogonal carriers.
Compared with multiplexing, multiple access lets :: users in different places share the medium :: only one user send :: signals be stored :: errors be corrected :: Multiplexed signals are already in one place.
Using separate bands for the two directions of a call is called :: FDD :: TDD :: SDMA :: DWDM :: Frequency-division duplex.
Dense WDM packs its channels around a wavelength of :: 1550 nm :: 650 nm :: 850 nm :: 10 μm :: Loss is lowest there, and fiber amplifiers work there.
""")

@c.t(10)
def fdma(r):
    B, g, w = r.choice([(12.5, 10, 30), (12.5, 0, 30), (25, 10, 30), (10, 50, 200), (5, 20, 25), (1.25, 5, 30), (20, 100, 200), (6, 30, 12.5)]); v = math.floor((B * 1e3 - 2 * g) / w + 1e-9)
    return N(r"A \(‹B›\) MHz band is shared by FDMA with \(‹w›\) kHz channels and a guard band of \(‹g›\) kHz at each edge. How many channels fit?", v, [math.floor(B * 1e3 / (w + g)) if g else v * 2, v // 2, math.floor(v * 1.12), math.floor(v * .8)], "", r"\(N=\frac{‹B*1e3›-2(‹g›)}{‹w›}=‹(B*1e3-2*g)/w›\). Whole channels only: ‹ANS›.", 5)
@c.t(10)
def tdma(r):
    B, w, m, n = r.choice([(25, 200, 8, "GSM"), (12.5, 30, 3, "IS-136"), (12.5, 30, 6, "half-rate IS-136"), (10, 200, 8, "GSM"), (5, 200, 8, "GSM"), (20, 200, 8, "GSM"), (15, 1728, 12, "DECT")]); v = m * math.floor(B * 1e3 / w)
    return N(r"A \(‹B›\) MHz band is divided into ‹w› kHz carriers, each with ‹m› time slots (‹n›). How many users can be served at once in one direction?", v, [v / m, v / 2, B * 1e3 / m, v * 1.5], "", r"\(\frac{‹B*1e3›}{‹w›}\to‹math.floor(B*1e3/w)›\) carriers. \(‹math.floor(B*1e3/w)›(‹m›)=\)‹ANS›.", 5)
@c.t(10)
def tdru(r):
    R, m = r.choice([(270.833, 8), (48.6, 3), (48.6, 6), (1152, 24), (120, 6), (2048, 32)]); v = R / m
    return N(r"A TDMA carrier runs at \(‹R›\) kbps with ‹m› equal slots. Find the rate of each user, with the overhead.", v, [R, v / 2, 2 * v, R / (m + 1) * .8], "kbps", r"\(\frac{‹R›}{‹m›}=\)‹ANS›.")
@c.t(10)
def tdef(r):
    b, o, m = r.choice([(114, 42.25, 8), (260, 64, 3), (116, 40, 8), (400, 60, 4), (324, 64, 6), (96, 24, 5)]); T_ = m * (b + o); v = 100 * b / (b + o)
    return N(r"Each of ‹m› slots in a TDMA frame has ‹b› data bits and \(‹o›\) overhead bits (training, tail and guard). Find the frame efficiency.", v, [100 * (b - o) / b, 100 * o / (b + o), v / 2, 100 * b / (b + 2 * o)], r"\%", r"\(b_T=‹m›(‹b›+‹o›)=‹T_›\) and \(b_{OH}=‹m›(‹o›)=‹m*o›\). \(\eta=\left(1-\frac{‹m*o›}{‹T_›}\right)\times100=\)‹ANS›.")
@c.t(10)
def pgn(r):
    R, b = r.choice([(1.2288, 9.6), (1.2288, 14.4), (3.84, 12.2), (3.84, 64), (3.84, 384), (11, 1000), (10, 20), (5, 10)]); k = r.random() < .5; G = R * 1e3 / b; v = db(G) if k else G
    return N(r"A CDMA system has a chip rate of \(‹sci(R,5)›\) Mcps and a bit rate of \(‹b›\) kbps. Find its processing gain‹' in decibels' if k else ' as a ratio'›.", v, [2 * db(G), G if G > 30 else G * 3, v / 2, v + 3] if k else [db(G), G / 2, 2 * G, R * b if abs(R * b - G) > .05 * G else 3 * G], "dB" if k else "", r"\(G_p=\frac{‹sci(R*1e3,5)›}{‹b›}=‹G›\). " + (r"\(10\log_{10}‹G›=\)‹ANS›." if k else "The answer is ‹ANS›."))
@c.t(10)
def ccap(r):
    R, b = r.choice([(1.2288, 9.6), (3.84, 12.2), (5, 10), (10, 20), (1.2288, 14.4)]); e = r.choice([5, 6, 7, 8, 10]); G = R * 1e3 / b; x = 10 ** (e / 10); v = math.floor(1 + G / x)
    return N(r"A CDMA carrier has a chip rate of \(‹sci(R,5)›\) Mcps, a bit rate of \(‹b›\) kbps, and needs \(E_b/N_0=‹e›\) dB. How many users can it serve (no sectors, always talking)?", v, [math.floor(1 + G / e) if math.floor(1 + G / e) != v else v + 5, math.floor(G), v * 2, math.floor(v / 2) + 1], "", r"\(G_p=‹G›\) and \(10^{‹e/10›}=‹x›\). \(N=1+\frac{‹G›}{‹x›}=‹1+G/x›\). Round down: ‹ANS›.", 5)
@c.t(10)
def csec(r):
    G, e, a = r.choice([128, 85.33, 256, 314.8]), r.choice([6, 7, 8]), r.choice([.375, .4, .5]); x = 10 ** (e / 10); n = 1 + G / x / a; k = r.random() < .5; v = 3 * n if k else n
    return N(r"A CDMA cell has \(G_p=‹G›\), \(E_b/N_0=‹e›\) dB and a voice activity of \(‹a›\). Find the number of users in ‹'the whole cell with three sectors' if k else 'one sector'›.", v, [n if k else 3 * n, (3 if k else 1) * (1 + G / x), (3 if k else 1) * (1 + G / x * a), v * 1.5], "", r"\(N_s=1+\frac{‹G›}{‹x›}\left(\frac{1}{‹a›}\right)=‹n›\). " + (r"\(3(‹n›)=\)‹ANS›." if k else "The answer is ‹ANS›."), 3)
W4 = [(1, 1, 1, 1), (1, -1, 1, -1), (1, 1, -1, -1), (1, -1, -1, 1)]
cs = lambda c_: "(" + ",\\ ".join(("+" if x > 0 else "") + str(x) for x in c_) + ")"
@c.t(10)
def orth(r):
    a, b = r.sample(range(4), 2); s, t = r.choice([1, -1]), r.choice([1, -1]); y = [s * p + t * q for p, q in zip(W4[a], W4[b])]; A = f"{1 if s > 0 else 0} and {1 if t > 0 else 0}"
    return Mc(r"User 1 has the code \(‹cs(W4[a])›\) and user 2 has \(‹cs(W4[b])›\). A 1 is sent as the code and a 0 as its negative. The receiver gets \(‹cs(y)›\). Which bits did users 1 and 2 send?", [A] + [x for x in ("0 and 0", "0 and 1", "1 and 0", "1 and 1") if x != A], r"Multiply by each code, add, and divide by 4. User 1: \(‹s›\). User 2: \(‹t›\). +1 is a 1 and −1 is a 0.")
@c.t(10)
def ortc(r):
    a, b, d_, e_ = r.sample(range(4), 4); f = lambda p, q: L(cs(p)) + " and " + L(cs(q)); ng = lambda w: tuple(-x for x in w); B1 = (1, 1, 1, -1); B2 = (1, 1, -1, 1)
    return Mc("Which two codes are orthogonal?", [f(W4[a], W4[b]), f(W4[a], ng(W4[a])), f(B1, W4[d_]), f(W4[e_], W4[e_])], r"Multiply the codes chip by chip and add. Only \(‹cs(W4[a])›\) and \(‹cs(W4[b])›\) give zero.")
@c.t(10)
def clus(r):
    i, j = r.choice([(1, 0), (1, 1), (2, 0), (2, 1), (3, 0), (2, 2), (3, 1), (3, 2)]); n = i * i + i * j + j * j; k = r.random() < .5; t = n * r.choice([20, 30, 45, 60]); v = n if k else t / n
    if n == 1: return clus(r)
    return N(r"A cellular system uses \(i=‹i›\) and \(j=‹j›\)‹'' if k else ' and has '+str(t)+' channels'›. Find the ‹'cluster size' if k else 'number of channels in each cell'›.", v, [i * i + j * j if j and i * i + j * j != n else n + 2, (i + j) ** 2 if j else n + 3, n + 1, n - 1] if k else [t // (n + 1), t, t // (i + j) if i + j != n else t // 2, v * 2], "", r"\(N=‹i›^2+‹i›\cdot‹j›+‹j›^2=‹n›\). " + ("The answer is ‹ANS›." if k else r"\(\frac{‹t›}{‹n›}=\)‹ANS›."))
@c.t(10)
def reus(r):
    N_, k, M = r.choice([3, 4, 7, 12]), r.choice([20, 30, 48, 57, 100]), r.choice([5, 8, 10, 20, 50]); v = M * N_ * k
    return N(r"A city is covered by ‹M› clusters of ‹N_› cells. Each cell has ‹k› channels. Find the total capacity.", v, [M * k, N_ * k, v / 2, M * N_], "channels", r"\(C=M(Nk)=‹M›(‹N_›)(‹k›)=\)‹ANS›.", 6)
@c.t(10)
def wdm(r):
    l, f = r.choice([1310, 1490, 1550, 1550]), r.choice([25, 50, 100, 200]); k = r.random() < .5; d = (l * 1e-9) ** 2 / 3e8 * f * 1e9 * 1e9; dl = float(sig(d, 3)); v = d if k else dl * 1e-9 * 3e8 / (l * 1e-9) ** 2 / 1e9
    return N((r"WDM channels near ‹l› nm are ‹f› GHz apart. Find their spacing in wavelength." if k else r"WDM channels near ‹l› nm are \(‹dl›\) nm apart. Find their spacing in frequency."), v, [2 * v, v / 2, v * 1.55, v / 10], "nm" if k else "GHz", r"\(\Delta\lambda=\frac{\lambda^2}{c}\Delta f=\frac{(‹l›\times10^{-9})^2}{3\times10^8}(‹f›\times10^9)=\)‹ANS›." if k else r"\(\Delta f=\frac{c\,\Delta\lambda}{\lambda^2}=\frac{(3\times10^8)(‹dl›\times10^{-9})}{(‹l›\times10^{-9})^2}=\)‹ANS›.", 3)
@c.t(10)
def wcap(r):
    n, R = r.choice([4, 8, 16, 32, 40, 80, 96]), r.choice([2.5, 10, 40, 100]); v = n * R; return N(r"A DWDM fiber carries ‹n› wavelengths of \(‹R›\) Gbps each. Find its total capacity.", v, [v / 2, v / 8, 2 * v, n + R], "Gbps", r"\(‹n›(‹R›)=\)‹ANS›.", 5)
