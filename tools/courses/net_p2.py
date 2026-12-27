from net_core import *

c.module(5, "WAN technologies and MPLS", "WAN and MPLS", "RFC 3031, 4364; provider documentation", r"""
Choose a WAN service for an office
Follow a packet through an MPLS network
Set tunnels and the right MTU
Compute link needs, backup and cost
""", r"""
Bandwidth for users :: R=n\,u\,r
Oversubscription (contention) :: R_{each}=\frac{R_{line}}{n_{active}}
MTU inside a tunnel :: MTU_{tunnel}=MTU-\text{overhead}
MPLS label entry :: 20+3+1+8=32\ \text{bits}
Largest labelled frame :: 1500+4n
Hub-and-spoke tunnels :: n-1
Full mesh tunnels :: \frac{n(n-1)}{2}
Satellite delay (geostationary) :: t\approx\frac{4(36\,000)}{300\,000}=0.48\ \mathrm s
""", r"""
# 5.1 Ways to connect sites
| Service | Good | Not so good
| Leased line, dark fiber | private, fixed speed | expensive
| Metro Ethernet | simple, fast | only in cities
| MPLS VPN | private, with service classes | price, months to install
| Fiber to the home (GPON) | cheap, fast | shared, no strong guarantee
| 4G, 5G | fast to install, good backup | changing speed, data limit
| Satellite (geostationary) | everywhere | 0.5 s or more for a round trip
| Satellite (low orbit) | 25 to 60 ms | shared, needs a free sky
@Satellite delay (geostationary)
The signal goes up and down **twice** for one round trip.
Two words of the contract: **CIR** is the guaranteed rate, and **SLA** is the promise about availability, delay and repair time.

# 5.2 How much bandwidth?
@Bandwidth for users
where: n = number of users ; u = share that is active at the same time ; r = rate for each active user
@Oversubscription (contention)
ex: 120 users, 40% active, 3 Mbit/s for each
$ R&=120(0.4)(3)=144\ \mathrm{Mbit/s}
ans: order 200 Mbit/s, with room for growth

# 5.3 MPLS
Inside an MPLS network, the routers do not look at the IP address. They look at a short **label**.
!mpls | A label is pushed, swapped and popped. | 540
| Router | Name | Work
| at the edge | LER, PE | **push** at the entry, remove at the exit
| inside | LSR, P | **swap** the label
| the last but one | PHP | **pop** the outer label
@MPLS label entry
The four parts are label, traffic class (3 bits), bottom of stack (1 bit) and TTL.
@Largest labelled frame
where: n = number of labels
An **MPLS L3VPN** uses two labels: the outer one brings the packet to the exit router, the inner one tells which customer (**VRF**) it belongs to. So two customers can both use 10.0.0.0/8.
Traffic engineering can send some traffic over a longer path that has free capacity.

# 5.4 VPN over the internet
| Type | Encrypted | Use
| GRE | no | carries multicast and routing protocols
| IPsec | yes | site to site
| SSL or WireGuard | yes | home office, phones
@Hub-and-spoke tunnels
@Full mesh tunnels
@MTU inside a tunnel
GRE needs 24 bytes, so the MTU is 1476. IPsec needs about 50 to 80 bytes. If small pings work but web pages hang, the **MTU** is the first suspect. Use `ip tcp adjust-mss 1360`.
```
ping 10.2.0.1 -f -l 1472       (Windows: do not fragment)
```
1472 bytes of data + 8 ICMP + 20 IP = 1500.

# 5.5 SD-WAN and backup
**SD-WAN** measures several cheap links and chooses the best one for each application. A central controller holds the policy.
For a real backup, the two links need **different** providers, cables and building entries. Test the switch-over, and measure how long it takes.

tip: Do it like this
- Write the needs first: users, applications, delay, availability.
- Encrypt every line that you do not own.
- Test with the largest packet.

trap:
- Two providers that rent the same cable.
- A backup link that nobody has tested for a year.
- "Up to 1 Gbit/s" read as a guarantee.
""", r"""
Small pings work through the VPN, but web pages hang. What do you check first? :: MTU and MSS :: DNS :: The VLAN :: The BGP AS :: Large packets do not fit.
What does an LSR inside an MPLS network look at? :: The label :: The destination IP address :: The MAC address of the server :: The TCP port :: Label swapping.
What does the first MPLS router do? :: Push a label :: Pop a label :: Swap a label :: Drop the TTL :: Label edge router.
Which part of an MPLS L3VPN keeps two customers with the same IP range apart? :: VRF :: NAT :: VLAN 1 :: STP :: Each has its own routing table.
How large is one MPLS label entry? :: 4 bytes :: 20 bytes :: 8 bytes :: 1 byte :: 32 bits.
Is an MPLS VPN encrypted by itself? :: No, it is only separated :: Yes, with AES :: Yes, with TLS :: Only the label :: Add IPsec if you need secrecy.
Which tunnel can carry OSPF hellos (multicast)? :: GRE :: Pure IPsec in classic mode :: A TCP port forward :: An SSH password :: Often GRE over IPsec.
Which VPN do you choose for a person with a laptop at home? :: SSL VPN or WireGuard :: MPLS :: Leased line :: Metro Ethernet :: Remote access.
Ten branches talk mostly to the head office. Which topology is the simplest? :: Hub and spoke :: Full mesh :: Ring :: Bus :: 10 tunnels, not 55.
A video call over a geostationary satellite is hard to use. What is the main reason? :: The delay :: The color :: The bandwidth is always 0 :: The MAC address :: About 0.5 s or more for a round trip.
What is the CIR? :: The guaranteed rate :: The highest rate in an ad :: The price :: The repair time :: Committed information rate.
Two "independent" lines failed together when one street was dug up. What was forgotten? :: Different cable routes :: A second router :: A lower MTU :: A larger CIR :: Path diversity.
What does SD-WAN do? :: Chooses the best link for each application :: Replaces all cables by radio :: Gives public addresses :: Makes the light faster :: Central policy.
Which access is the fastest to install as a backup? :: 4G or 5G router :: Leased line :: Dark fiber :: MPLS :: Only a SIM card.
What is GPON? :: A shared fiber with passive splitters :: A radio standard :: A routing protocol :: An encryption :: Fiber to the home.
In the last but one MPLS router, the outer label is removed. What is this called? :: Penultimate hop popping :: Label flooding :: Split horizon :: Fast reroute :: PHP.
Why must the core links of an MPLS network allow frames above 1500 bytes? :: The labels make the frame longer :: The TTL gets larger :: IPv4 needs it :: The FCS is doubled :: 4 bytes for each label.
What does an SLA of 99.9% allow for each month (30 days)? :: About 43 minutes down :: About 7 hours down :: About 4 seconds down :: 3 days down :: 0.001 · 43,200 min.
Which one do you encrypt? :: Every line over a network that is not yours :: Only Wi-Fi :: Only email :: Nothing inside MPLS :: Zero trust in the path.
What is the first step when you plan a WAN? :: List users, applications and needs :: Buy routers :: Choose the provider :: Set the MTU :: Needs first.
A PC at home gets a VPN address, but reaches no server. Internet still works. What do you check? :: The routes that the VPN pushes :: The keyboard :: The DNS of the provider :: The fiber :: Split tunnel routes.
What does traffic engineering in MPLS do? :: Sends traffic over a path that you choose :: Counts cars :: Lowers the light speed :: Removes the labels :: Uses free capacity.
Which protocol often runs between a customer router and the MPLS provider? :: BGP :: STP :: ARP only :: SMTP :: Or static routes.
""")
@c.t(5)
def bwu(r): n_, u, q = r.choice([30, 50, 80, 120, 200, 400]), r.choice([20, 25, 30, 40, 50]), r.choice([1.5, 2, 3, 4, 5]); return N(r"An office has ‹n_› users. ‹u›% are active at the same time, and each one needs ‹q› Mbit/s. Find the bandwidth.", n_ * u / 100 * q, [n_ * q, n_ * u / 100, n_ * u / 100 * q / 8, n_ * (1 - u / 100) * q if u != 50 else n_ * q * 2], "Mbit/s", r"\(‹n_›(‹u/100›)(‹q›)\) Mbit/s. The answer is ‹ANS›.")
@c.t(5)
def tun(r): n_ = r.randint(4, 25); k = r.random() < .5; return I(r"A company has ‹n_› sites. How many VPN tunnels does a ‹'full mesh' if k else 'hub-and-spoke network with one hub'› need?", n_ * (n_ - 1) // 2 if k else n_ - 1, [n_ - 1 if k else n_ * (n_ - 1) // 2, n_, n_ * (n_ - 1)], "", r"\(‹r'\frac{'+str(n_)+'('+str(n_-1)+')}{2}' if k else str(n_)+'-1'›\). The answer is ‹ANS›.")
@c.t(5)
def mtu(r): o, n_ = r.choice([(24, "GRE"), (8, "PPPoE"), (73, "IPsec"), (80, "WireGuard (with IPv6 outside)"), (50, "VXLAN")]); k = r.random() < .5; v = 1500 - o - (40 if k else 0); return I(r"A tunnel uses ‹n_› with ‹o› bytes of overhead on a line with an MTU of 1500. ‹'Which TCP MSS fits?' if k else 'Find the MTU inside the tunnel.'›", v, [1500 + o, 1500 - o if k else 1460 - o, 1460, 1500], "bytes", r"\(1500-‹o›‹'-40' if k else ''›\). ‹'The 40 bytes are the IP and TCP headers.' if k else ''› The answer is ‹ANS›.")
@c.t(5)
def lsw(r):
    L_ = r.sample(range(16, 99), 5); x = L_[0]; t = f"R1: push {x}\nR2: in {x} -> out {L_[1]}\nR2: in {L_[3]} -> out {L_[4]}\nR3: in {L_[1]} -> out {L_[2]}\nR4: in {L_[2]} -> pop"; k = r.choice([("R2 and R3", L_[1]), ("R3 and R4", L_[2]), ("R1 and R2", x)]); return Mc(r"The label tables of an MPLS path R1, R2, R3, R4, R5 are ‹cb(t)› Which label has the packet between ‹k[0]›?", [str(k[1]), *[str(v) for v in L_ if v != k[1]][:3]], r"Follow the label: R1 pushes ‹str(x)›, R2 swaps it to ‹str(L_[1])›, and R3 swaps it to ‹str(L_[2])›. So the answer is ‹str(k[1])›.")
@c.t(5)
def sla(r): a, d_ = r.choice([99, 99.5, 99.9, 99.95, 99.99]), r.choice([30, 365]); v = (1 - a / 100) * d_ * 1440; u = v < 600; return N(r"A contract promises ‹a›% availability. How long may the line be down in ‹d_› days?", v if u else v / 60, [(v if u else v / 60) * 10, (v if u else v / 60) / 10, (v if u else v / 60) / 2.4], "min" if u else "h", r"\((1-‹a/100›)(‹d_›)(‹1440 if u else 24›)\) ‹'min' if u else 'h'›. The answer is ‹ANS›.")
@c.t(5)
def lbl(r): n_ = r.choice([1, 2, 3, 4]); k = r.random() < .5; p = r.choice([1500, 1400, 1000]); return I(r"An IP packet of ‹p› bytes enters an MPLS network and gets ‹n_› ‹'label' if n_ == 1 else 'labels'›. How large is the labelled packet, without the Ethernet header?", p + 4 * n_, [p + 20 * n_, p, p + 32 * n_, p - 4 * n_, p + 8 * n_], "bytes", r"\(‹p›+4(‹n_›)\). The answer is ‹ANS›.")
c.cases(5, "Which connection do you choose: {}?", {"IPsec tunnel over fiber internet": "a small branch needs cheap, encrypted access to the head office", "Leased line": "a bank wants a fixed, private 1 Gbit/s line between two buildings", "4G or 5G router": "a construction site needs internet from tomorrow for six months", "Low-orbit satellite": "an island clinic without cable needs video calls", "MPLS VPN": "30 factories need private links with a guaranteed voice class from one provider"}, "Choose: {k}.")
c.cases(5, "Which MPLS or WAN word fits: {}?", {"VRF": "two customers use the same private addresses on one provider router", "Label swap": "a core router replaces 31 by 47 and sends the packet on", "SLA": "the provider pays money back when the line is down for more than 4 hours", "CIR": "200 Mbit/s are guaranteed, also at 8 in the evening", "PHP": "the last but one router removes the label"}, "The word is: {k}.")

c.module(6, "Wireless LANs", "Wi-Fi", "IEEE 802.11; open notes on WLAN design", r"""
Compute signal levels and range
Plan channels and access points
Explain roaming, hidden nodes and airtime
Set up safe Wi-Fi and find faults
""", r"""
Received power :: P_r=P_t+G_t-L_{path}+G_r-L_{walls}
Free-space loss :: L=20\log_{10}d_{km}+20\log_{10}f_{MHz}+32.44
Signal-to-noise ratio :: SNR=P_r-N
Milliwatt and dBm :: P_{dBm}=10\log_{10}P_{mW}
Radiated power :: EIRP=P_t-L_{cable}+G
Channel frequency in 2.4 GHz :: f=2407+5n\ \mathrm{MHz}
Channel frequency in 5 GHz :: f=5000+5n\ \mathrm{MHz}
Access points for capacity :: n_{AP}=\frac{\text{users}\times\text{devices}\times\text{activity}}{\text{active clients for each radio}}
""", r"""
# 6.1 Standards
| Name | Standard | Bands | Remark
| Wi-Fi 4 | 802.11n | 2.4 and 5 GHz | MIMO
| Wi-Fi 5 | 802.11ac | 5 GHz | 80 MHz channels
| Wi-Fi 6, 6E | 802.11ax | 2.4, 5 and 6 GHz | OFDMA, better with many users
| Wi-Fi 7 | 802.11be | 2.4, 5 and 6 GHz | 320 MHz, several links at once
The speed on the box is the sum of all radios. A real user gets **about half** of the link rate, and all users of one channel **share** the airtime.

# 6.2 Signal levels
@Milliwatt and dBm
3 dB more is two times the power. 10 dB more is ten times.
@Received power
@Free-space loss
@Radiated power
@Signal-to-noise ratio
where: N = noise floor, about −95 dBm
| Level | Good for
| −50 dBm | everything
| −67 dBm | voice and video
| −70 dBm | normal data
| −80 dBm | bad, slow
Each wall takes a part of the signal:
| Wall | Loss at 2.4 GHz, about
| Wood, glass | 3 dB
| Brick | 6 to 8 dB
| Concrete | 10 to 15 dB
| Metal, elevator | 25 dB and more
ex: 20 dBm transmitter, 3 dBi antenna, 80 dB loss over the path, 10 dB wall, phone 0 dBi
$ P_r&=20+3-80+0-10=-67\ \mathrm{dBm}
ans: just good enough for voice

# 6.3 Channels
!chan | Channels 1, 6 and 11 do not overlap. | 540
@Channel frequency in 2.4 GHz
In 2.4 GHz, use only **1, 6 and 11** with 20 MHz.
@Channel frequency in 5 GHz
In 5 GHz, there are many channels. Use 20 or 40 MHz in a building with many access points, not 160. Some channels need **DFS**: the access point must leave them when it hears a radar.
!cells | Neighbors use different channels. | 420

# 6.4 One talks, the others wait
Wi-Fi is half duplex. Each station listens before it talks (**CSMA/CA**).
- **Hidden node:** two clients do not hear each other, but the access point hears both. RTS/CTS helps.
- **Slow clients** need much airtime. Turn off the rates 1 to 11 Mbit/s.
- **Too many SSIDs:** each one sends beacons. Use four or fewer.

# 6.5 Planning
1. Make a survey: walls, users, applications.
2. Plan for **capacity**, not only for coverage.
3. Let cells overlap by 15 to 20% for roaming. All have the same SSID and security.
4. Use **less** power, about 11 to 14 dBm. A phone must be able to answer.
5. Connect each access point by cable and PoE. A mesh link over radio loses about half of the speed for each hop.
@Access points for capacity
A radio handles about 30 active clients well.

# 6.6 Safe Wi-Fi
| Method | Use
| Open | only with a portal and a separate network
| WEP, WPA | never, broken
| WPA2-Personal | small, long password
| WPA3-Personal | better, protects weak passwords
| WPA2 or WPA3-Enterprise | company: each user has an own login (802.1X, RADIUS)
Guests get their own SSID, VLAN and firewall rule: internet only, and clients cannot see each other.

tip: Do it like this
- Measure with a phone or a laptop at the desk, not under the access point.
- 5 GHz for work, 2.4 GHz for simple devices.
- Look at the channel use before you add an access point.

trap:
- Maximum power on all access points.
- Channels 1, 4, 8 and 11.
- A hidden SSID as "security".
""", r"""
Which channels do you use in 2.4 GHz? :: 1, 6 and 11 :: 1, 2 and 3 :: 1, 4, 8 and 11 :: 5 and 10 :: No overlap.
A phone shows a full signal from the hall, but nothing loads. The access point runs at full power. What is likely? :: The access point does not hear the weak phone :: DNS is too fast :: The channel is too clean :: The phone has two MAC addresses :: Power must be balanced.
How much more power is +3 dB? :: Two times :: Three times :: Ten times :: 1.3 times :: 10^0.3.
How much power is 20 dBm? :: 100 mW :: 20 mW :: 2 W :: 1 W :: 10².
Which level do you plan for voice over Wi-Fi? :: −67 dBm or better :: −85 dBm :: −95 dBm :: −100 dBm :: With good SNR.
The level is −60 dBm, and the noise is −65 dBm. How is the connection? :: Bad, the SNR is only 5 dB :: Very good, −60 is strong :: Perfect, the noise is low :: Not possible :: 25 dB is wanted for good data.
Two laptops in far corners cannot hear each other and disturb each other at the access point. What is it? :: Hidden node problem :: Roaming :: DFS :: Beamforming :: RTS/CTS helps.
A classroom has 60 students with video. One access point covers it well. Is it enough? :: No, plan for capacity with two or more radios :: Yes, coverage is enough :: Yes, at full power :: Yes, with channel 3 :: Shared airtime.
Why do you turn off the rates 1 and 2 Mbit/s? :: Slow frames use much airtime :: They are not legal :: They are encrypted :: They use 5 GHz :: Everyone waits.
A laptop stays on a far access point although a near one is there. What is it? :: Sticky client :: Rogue AP :: DFS event :: Hidden node :: The client decides about roaming.
The 5 GHz network disappears for one minute near an airport. What is likely? :: DFS: the access point heard radar and changed the channel :: A DHCP problem :: The password is old :: STP :: Use a non-DFS channel.
Which security do you choose for a company with 200 employees? :: WPA2 or WPA3-Enterprise with RADIUS :: One password for all :: WEP :: A hidden SSID :: Each user has an own login.
Is a hidden SSID a good protection? :: No, the name is still sent by the clients :: Yes, nobody can find it :: Yes, it encrypts :: Yes, it stops all attacks :: Not security.
What must a guest network be able to reach? :: Only the internet :: The printers and servers :: The switches :: The cameras :: Isolation.
Which band goes through walls better? :: 2.4 GHz :: 5 GHz :: 6 GHz :: All the same :: Lower frequency, less loss.
Which band has the most free channels in an office block? :: 6 GHz :: 2.4 GHz :: 900 MHz :: 27 MHz :: Needs new devices.
What does PoE do for an access point? :: Power over the network cable :: More antenna gain :: Encryption :: Roaming :: One cable.
A mesh access point without cable has two radio hops to the router. What happens to the speed? :: It falls to about a quarter :: It doubles :: Nothing :: It is zero :: About half for each hop on the same channel.
Which problem does OFDMA in Wi-Fi 6 reduce? :: Many clients with small packets :: Bad cables :: Wrong passwords :: Slow DNS :: Several clients share one transmission.
You add a fourth access point on channel 6 beside three others on channel 6. What happens? :: All share the same airtime, so it gets worse :: The speed is four times higher :: Nothing changes :: Channel 6 gets wider :: Co-channel interference.
How much overlap do cells need for good roaming? :: About 15 to 20% :: 0% :: 100% :: 80% :: Enough time to change.
What does an attacker do with an "evil twin"? :: Copies your SSID on his own access point :: Cuts the cable :: Changes the DNS of the provider :: Steals the antenna :: Use certificates and 802.1X.
Where do you mount a normal ceiling access point? :: On the ceiling in the open room, near the users :: Inside a metal cabinet :: Behind a concrete column :: On the floor under a table :: Free sight.
""")
@c.t(6)
def dbm(r): k = r.random() < .5; P = r.choice([1, 2, 5, 10, 25, 50, 100, 200, 500, 1000]); d_ = 10 * math.log10(P); assert P > 1; return N(r"Convert ‹P› mW to dBm.", d_, [20 * math.log10(P), P / 10, d_ + 30, d_ - 3], "dBm", r"\(10\log_{10}‹P›\) dBm. The answer is ‹ANS›.") if k else N(r"Convert ‹sig(d_)› dBm to mW.", P, [d_, 10 ** (d_ / 20), P * 2, P / 2], "mW", r"\(10^{‹d_›/10}\) mW. The answer is ‹ANS›.")
@c.t(6)
def rxp(r): Pt, G, L_, W, n_ = r.choice([14, 17, 20, 23]), r.choice([2, 3, 5]), r.choice([65, 70, 75, 80]), r.choice([3, 6, 12]), r.choice([1, 2]); v = Pt + G - L_ - W * n_; return N(r"An access point sends ‹Pt› dBm with a ‹G› dBi antenna. The path loss is ‹L_› dB, and ‹'one wall costs' if n_ == 1 else 'two walls cost'› ‹W› dB‹'' if n_ == 1 else ' each'›. The phone antenna has 0 dBi. Find the received level.", v, [v + W * n_, v + 2 * W * n_, v - 2 * G, -v], "dBm", r"\(‹Pt›+‹G›-‹L_›-‹W*n_›\) dBm. The answer is ‹ANS›.")
@c.t(6)
def fspl(r): d_, f = r.choice([5, 10, 20, 30, 50, 100]), r.choice([2437, 5180, 5500, 5745]); v = 20 * math.log10(d_ / 1000) + 20 * math.log10(f) + 32.44; return N(r"Find the free-space loss over ‹d_› m at ‹f› MHz. Use \(L=20\log_{10}d_{km}+20\log_{10}f_{MHz}+32.44\).", v, [v + 60, v / 2, v - 32.44, v + 20], "dB", r"\(20\log_{10}‹d_/1000›+20\log_{10}‹f›+32.44\) dB. The answer is ‹ANS›.")
@c.t(6)
def snr(r): N_, S_ = r.choice([-95, -92, -90, -88, -85]), r.choice([-55, -60, -65, -67, -70, -75]); return N(r"The signal is −‹-S_› dBm, and the noise is −‹-N_› dBm. Find the signal-to-noise ratio.", S_ - N_, [S_ + N_, N_ - S_, (S_ - N_) / 2, S_ / N_], "dB", r"\(‹S_›-(‹N_›)\) dB. The answer is ‹ANS›.")
@c.t(6)
def chf(r): k = r.random() < .5; n_ = r.choice([1, 3, 6, 9, 11, 13]) if k else r.choice([36, 40, 44, 48, 52, 100, 149, 157, 161]); v = 2407 + 5 * n_ if k else 5000 + 5 * n_; return I(r"Find the center frequency of channel ‹n_› in the ‹'2.4' if k else '5'› GHz band.", v, [v + 5, 2400 + 5 * n_ if k else 5000 + n_, 2407 + n_ if k and n_ > 1 else v - 20, v + 20], "MHz", r"\(‹2407 if k else 5000›+5(‹n_›)\) MHz. The answer is ‹ANS›.")
@c.t(6)
def apn(r): u, d_, a, q = r.choice([60, 90, 120, 200, 300]), r.choice([1, 1.5, 2]), r.choice([.3, .4, .5, .6]), r.choice([25, 30, 40]); x = u * d_ * a / q; v = math.ceil(x - 1e-9); return I(r"A hall has ‹u› people with ‹d_› ‹'device' if d_ == 1 else 'devices'› each. ‹round(a*100)›% are active at the same time. One radio handles ‹q› active clients. How many radios do you need?", v, [v + 2, math.ceil(u * d_ / q), max(1, v - 1), math.ceil(u / q) + 5], "", r"\(\frac{‹u›(‹d_›)(‹a›)}{‹q›}=‹x›\). Round up. The answer is ‹ANS›.")
@c.t(6)
def chpl(r):
    A = r.sample([1, 6, 11], 2); g = [x for x in (1, 6, 11) if x not in A][0]; W = [A[0], A[1], r.choice([3, 4, 8, 9])]; return Mc(r"Two neighbor access points use channels ‹str(A[0])› and ‹str(A[1])› in 2.4 GHz. Which channel does the new one between them get?", [f"Channel {x}" for x in (g, *W)], r"Only 1, 6 and 11 do not overlap. Channel ‹str(g)› is still free.")
c.cases(6, "What is the most likely Wi-Fi fault: {}?", {"Too few radios": "the signal is −50 dBm everywhere, but with 80 students nothing loads", "Too much power": "phones show full bars, but their answers do not reach the access point", "Channel overlap": "neighbors use channels 3, 5 and 8, and all are slow", "Coverage hole": "one room behind two concrete walls has −86 dBm", "Wrong VLAN on the switch port": "clients connect with a good signal but get no IP address from one access point"}, "The fault is: {k}.")

c.module(7, "Network security and firewalls", "Security", "NIST guides; RFC 2827; vendor documentation", r"""
Write and read access lists and firewall rules
Split a network into zones
Choose the right protection against an attack
Explain encryption, certificates and VPNs
""", r"""
Order of an access list :: T:The first rule that matches decides. At the end, there is an invisible "deny any".
Wildcard match :: T:A 0 bit must match, a 1 bit does not matter.
Password search space :: N=c^{\,L}
Time to try all passwords :: t=\frac{N}{r}
Entropy of a password :: H=L\log_2c
Symmetric keys for n people :: \frac{n(n-1)}{2}
Risk :: \text{risk}=\text{probability}\times\text{damage}
""", r"""
# 7.1 The three goals
**Confidentiality** (nobody else reads it), **integrity** (nobody changes it), **availability** (it works when you need it).
@Risk
| Attack | What happens | Protection
| Phishing | a false mail or page takes the password | second factor (MFA), training
| Ransomware | files are encrypted | offline backup, updates
| DoS, DDoS | too many requests | filter at the provider
| Man in the middle | somebody reads or changes the traffic | TLS, 802.1X, dynamic ARP inspection
| ARP spoofing | the attacker says "I am the gateway" | dynamic ARP inspection
| SQL injection | the web form talks to the database | prepared statements

# 7.2 Firewall types
| Type | Looks at
| Packet filter (ACL) | addresses and ports of each packet
| **Stateful** firewall | the whole connection: answers come in automatically
| Next-generation firewall | the application, user and content
| Web application firewall | HTTP requests
!zones | Inside, DMZ and outside. | 540
Public servers stand in the **DMZ**. From outside to inside, nothing is open. If the web server is hacked, the attacker is not yet inside.

# 7.3 Access lists
@Order of an access list
@Wildcard match
```
access-list 110 permit tcp 192.168.10.0 0.0.0.255 host 10.0.0.5 eq 443
access-list 110 deny   ip  192.168.10.0 0.0.0.255 10.0.0.0 0.0.0.255
access-list 110 permit ip  any any
interface gi0/0
 ip access-group 110 in
```
The parts are: action, protocol, source, destination, port.
| List | Checks | Place it
| Standard (1 to 99) | source only | near the destination
| Extended (100 to 199) | source, destination, port | near the source
**Special rules before general rules.** A `permit ip any any` on top makes all other lines useless.

# 7.4 Zones and least privilege
- Give each person and each device only what it needs.
- Separate networks: office, servers, guests, cameras and IoT, management.
- **Zero trust:** being inside is no proof. Check user and device every time.

# 7.5 Encryption
| Kind | Example | Use
| Symmetric | AES | fast, for the data
| Asymmetric | RSA, elliptic curves | key exchange, signature
| Hash | SHA-256 | integrity. It has no key
@Symmetric keys for n people
A **certificate** binds a name to a public key. A certificate authority signs it. **TLS** uses all three kinds together.

# 7.6 Passwords
@Password search space
where: c = size of the character set ; L = length
@Entropy of a password
@Time to try all passwords
where: r = tries each second
ex: 8 small letters, 10¹⁰ tries each second
$ N&=26^8=2.09\times10^{11}
$ t&=\frac{2.09\times10^{11}}{10^{10}}=21\ \mathrm s
ans: 21 seconds. With 14 letters, it is about 200 years.
**Length beats complexity.** Store passwords only as a slow, salted hash (bcrypt, Argon2).

# 7.7 Hardening a router or switch
- Change default passwords. Use SSH, not Telnet. Use SNMPv3.
- Management only from the management VLAN.
- Turn off services and ports that nobody uses.
- Send logs to a server. Set the time with NTP.
- Save the configuration, and test the restore.

tip: Do it like this
- Write rules as sentences first: who may do what to whom.
- Log what the last deny drops.
- Test with one allowed and one forbidden connection.

trap:
- The rule for the answer packets forgotten in a list without state.
- The list bound to the wrong direction (in or out).
- "any any" as a quick repair that stays for years.
""", r"""
An access list has `permit ip any any` as its first line and ten deny lines below. What is blocked? :: Nothing :: The ten lines :: Everything :: Only TCP :: First match wins.
An access list has only one line: `deny tcp any any eq 23`. What happens to web traffic? :: It is blocked too, by the invisible deny at the end :: It passes :: It is slow :: It is logged only :: Add a permit line.
Where does a public web server belong? :: In the DMZ :: In the office LAN :: In the management VLAN :: Behind the printer :: Between two zones.
Which firewall lets the answer packets in without an extra rule? :: Stateful :: Simple packet filter :: Hub :: Switch :: It remembers the connection.
An employee types his password in a false page. What would have helped most? :: A second factor (MFA) :: A longer cable :: A hidden SSID :: A faster firewall :: The password alone is not enough.
Files are encrypted by ransomware. What do you need now? :: A clean offline backup :: A new monitor :: A stronger password for the same PC :: More RAM :: Restore.
Which protocol do you use to manage a switch? :: SSH :: Telnet :: FTP :: HTTP :: Encrypted.
What does a hash protect? :: Integrity: you see a change :: Secrecy: nobody can read :: Availability :: Speed :: It is not encryption.
Which encryption is used for the large amount of data in TLS? :: Symmetric, for example AES :: Only RSA :: SHA-256 :: Base64 :: Fast.
What does a certificate prove? :: That the public key belongs to this name :: That the site has no bugs :: That the password is long :: That the server is in your country :: Signed by a CA.
The browser says "certificate name mismatch" in a café. What do you do? :: Do not log in :: Click "continue" :: Turn off TLS :: Send the password twice :: Maybe a man in the middle.
Where do you place an extended access list? :: Near the source :: Near the destination :: On a hub :: At the provider only :: Stop unwanted traffic early.
Where do you place a standard access list? :: Near the destination :: Near the source :: On every PC :: In the DNS :: It checks only the source.
Cameras from an unknown maker are in the office LAN. What is better? :: An own VLAN without internet and without access to PCs :: A new color :: A public address for each camera :: Port forwarding :: Separation.
Which attack does dynamic ARP inspection stop? :: ARP spoofing :: SQL injection :: Phishing :: Password guessing :: False gateway.
A web form shows the whole database after somebody types `' OR 1=1 --`. What is it? :: SQL injection :: DDoS :: Phishing :: Spoofed MAC :: Use prepared statements.
What makes a password much stronger? :: More length :: One capital letter at the start :: A 1 at the end :: Your birthday :: Exponential.
How do you store user passwords in a database? :: As a slow, salted hash :: In plain text :: Encrypted with Base64 :: In a public file :: bcrypt, Argon2.
What does "least privilege" mean? :: Only the rights that the job needs :: No rights for anybody :: All rights for the boss :: Rights by age :: Smaller damage.
What does an IDS do that an IPS does not do? :: Only reports, it does not block :: Blocks everything :: Encrypts :: Gives addresses :: Detection against prevention.
A guest must reach the internet but not 10.0.0.0/8. Which order is right? :: deny to 10.0.0.0/8, then permit any :: permit any, then deny to 10.0.0.0/8 :: only permit any :: only deny any :: Special before general.
You forgot to log for months, and now there was an attack. What is missing? :: Logs on a central server with the right time :: A second monitor :: A larger MTU :: OSPF :: You cannot see what happened.
Which is the best quick step for a PC that behaves like it has malware? :: Take it off the network :: Restart it three times :: Give it a new name :: Ignore it :: Isolate first.
""")
@c.t(7)
def aclq(r):
    n_ = r.randint(1, 60); s = f"192.168.{n_}."; srv = f"10.0.0.{r.randint(2, 30)}"; R_ = [("permit", "tcp", f"{s}0 0.0.0.255", f"host {srv}", 443), ("deny", "ip", f"{s}0 0.0.0.255", "10.0.0.0 0.0.0.255", None), ("permit", "ip", "any", "any", None)]; r.random() < .4 and R_.insert(0, ("deny", "ip", f"host {s}{(b := r.randint(50, 99))}", "any", None)); t = "\n".join(f"{i + 1}: {a:<6} {p:<3} {x} {y}" + (f" eq {q}" if q else "") for i, (a, p, x, y, q) in enumerate(R_)); h = r.choice([r.randint(5, 49), int(R_[0][2].split(".")[-1]) if R_[0][0] == "deny" else 7]); dst, po = r.choice([(srv, 443), (srv, 22), (srv, 80), ("8.8.8.8", 443), ("10.0.0.200", 443)])
    for i, (a, p, x, y, q) in enumerate(R_):
        sm = x == "any" or x.endswith("0.0.0.255") or x == f"host {s}{h}"; dm = y == "any" or y == f"host {dst}" or (y.startswith("10.") and dst.startswith("10.0.0."))
        if sm and dm and (q is None or q == po): break
    o = "Permitted" if a == "permit" else "Denied"; x_ = "Denied" if a == "permit" else "Permitted"; j = r.choice([k for k in range(len(R_)) if k != i]); return Mc(r"An access list has these lines: ‹cb(t)› A TCP packet goes from ‹s›‹str(h)› to ‹dst›, port ‹str(po)›. What happens?", [f"{o} by line {i + 1}", f"{x_} by line {j + 1}", f"{x_} by line {i + 1}", f"{o} by line {j + 1}"], r"Go down line by line. The first line that fits the source, the destination and the port is line ‹str(i+1)›.")
@c.t(7)
def wcd(r): p = r.choice([25, 26, 27, 28, 29]); s = 2 ** (32 - p); b = r.randrange(0, 256, s); w = s - 1; n_ = r.randint(1, 50); o = [x for x in (b - 1, b + s, b + s + 7, b - 9) if 0 <= x < 256]; assert len(o) >= 2; o = o[:2] + [(b + 128) % 256 if p > 25 else o[0]]; f = lambda x: f"10.1.{n_}.{x}"; return Mc(r"A rule has the source <code>10.1.‹str(n_)›.‹str(b)› 0.0.0.‹str(w)›</code>. Which address matches?", [f(b + r.randint(1, s - 2)), *[f(x) for x in dict.fromkeys(o + [(b + s + 20) % 256 if not b <= (b + s + 20) % 256 < b + s else (b - 20) % 256])]], r"The wildcard ‹str(w)› covers ‹str(s)› addresses: from ‹str(b)› to ‹str(b+w)›.")
@c.t(7)
def pwt(r): c_, n_ = r.choice([(10, "digits"), (26, "small letters"), (36, "small letters and digits"), (62, "letters and digits")]); L_ = r.choice([6, 7, 8, 9, 10]); q = r.choice([1e9, 1e10]); t = c_ ** L_ / q; assert 1e-3 < t < 3e9; f = lambda s: f"{s * 1e3:.3g} ms" if s < 1 else f"{s:.3g} s" if s < 120 else f"{s / 60:.3g} min" if s < 7200 else f"{s / 3600:.3g} h" if s < 172800 else f"{s / 86400:.3g} days" if s < 3e7 else f"{s / 31557600:.3g} years"; return Mc(r"A password has ‹L_› characters from ‹n_› (‹c_› kinds). An attacker tries ‹'10⁹' if q == 1e9 else '10¹⁰'› passwords each second. How long does it take to try all?", [f(t), f(t * c_), f(t / c_), f(t / 100 if c_ != 10 else t * 100)], r"\(\frac{‹c_›^{‹L_›}}{‹q›}=‹t›\) s. This is ‹f(t)›.")
@c.t(7)
def ent(r): c_, L_ = r.choice([10, 26, 36, 62, 94]), r.choice([6, 8, 10, 12, 14, 16]); v = L_ * math.log2(c_); return N(r"Find the entropy of a random password with ‹L_› characters out of ‹c_› kinds.", v, [L_ * c_, L_ * math.log10(c_), math.log2(c_), L_ * 8], "bits", r"\(‹L_›\log_2‹c_›\) bits. The answer is ‹ANS›.")
@c.t(7)
def skey(r): n_ = r.choice([5, 8, 10, 12, 20, 25, 50, 100]); k = r.random() < .5; return I(r"‹n_› people want to talk in pairs with symmetric encryption, each pair with its own key. How many keys are needed in total?", n_ * (n_ - 1) // 2, [2 * n_, n_ * (n_ - 1), n_, n_ - 1], "", r"\(\frac{‹n_›(‹n_-1›)}{2}\). With public keys, only \(2(‹n_›)=‹2*n_›\) keys are needed. The answer is ‹ANS›.")
@c.t(7)
def rord(r):
    n_ = r.randint(10, 90); g = f"192.168.{n_}.0/24"; L_ = [f"1: permit guests ({g}) to DNS server, UDP 53", f"2: deny guests ({g}) to 10.0.0.0/8", f"3: permit guests ({g}) to any, TCP 80 and 443"]; a, b, e = [x[3:] for x in L_]; f = lambda *x: cb("\n".join(f"{i + 1}: {y}" for i, y in enumerate(x))); return Mc(r"Guests (‹g›) may use the DNS server inside 10.0.0.0/8 and browse the web, but reach nothing else inside. Which order is right?", [f(a, b, e), f(b, a, e), f(e, b, a), f(a, e, b)], r"The special permit for DNS comes first, then the deny for the inside network, then the general permit.")
c.cases(7, "Which protection fits: {}?", {"MFA": "stolen passwords must not be enough to log in", "Offline backup": "ransomware must not destroy the only copy of the data", "TLS": "nobody in the café may read the login", "Guest VLAN": "visitors need internet but must not see the printers", "Port security": "a stranger plugs his laptop into a free wall socket", "Rate limit at the provider": "100 Gbit/s of false traffic fills your line"}, "Use: {k}.")
c.cases(7, "Which attack is this: {}?", {"Phishing": "a mail from 'the bank' asks for a login today", "DDoS": "10,000 computers open connections to one web server", "ARP spoofing": "two IP addresses, the gateway's too, suddenly show the same MAC address", "SQL injection": "a search field accepts a piece of database code", "Brute force": "the log shows 4,000 failed logins for 'admin' in one hour"}, "The attack is: {k}.")

c.module(8, "QoS, management and troubleshooting", "QoS and repair", "RFC 2475, 3411, 3246; ITU-T G.114", r"""
Give voice and video the right priority
Compute the bandwidth of calls and shaping
Watch a network with SNMP, syslog and flow data
Find faults in a fixed order
""", r"""
One-way delay limit for voice :: T:Delay below 150 ms, jitter below 30 ms, loss below 1%.
Bandwidth of a call :: R=(\text{payload}+\text{headers})\times8\times\text{packets per second}
Token bucket :: B(t)=\min(B_{max},\ B+r\,t)
Largest burst time :: t=\frac{B_{max}}{R-r}
Serialization delay :: t=\frac{8L}{R}
Interface use from counters :: U=\frac{(\text{octets}_2-\text{octets}_1)\times8}{\Delta t\times R}\times100
Queueing delay :: t_q=\frac{\text{queued bytes}\times8}{R}
Mean delay in a queue (M/M/1) :: t=\frac{1}{\mu-\lambda}
""", r"""
# 8.1 Why QoS?
QoS helps only when a link is **full**. It decides who waits. It does not make bandwidth.
| Traffic | Delay | Loss | Bandwidth
| Voice | sensitive | sensitive | small, steady
| Video call | sensitive | sensitive | large, bursts
| Web, files | not sensitive | TCP repeats | takes all it gets
@One-way delay limit for voice

# 8.2 The tools
1. **Classify and mark** near the source. DSCP is in the IP header.
2. **Queue:** a strict priority queue for voice, with a limit. The rest gets fair shares.
3. **Shape** (delay the excess) or **police** (drop the excess).
| Class | DSCP | Use
| EF | 46 | voice
| AF41 | 34 | video call
| AF21 | 18 | important data
| CS0 | 0 | normal
| CS1 | 8 | downloads, backup
!queue | A priority queue for voice, fair shares for the rest. | 540
@Bandwidth of a call
where: \text{headers} = 40 bytes for IP, UDP and RTP, plus 18 for Ethernet
ex: G.711, 160 bytes, 50 packets each second
$ R&=(160+58)(8)(50)=87.2\ \mathrm{kbit/s}
ans: one call needs about 87 kbit/s in each direction
A large packet in front of a voice packet makes it wait:
@Serialization delay
@Queueing delay
@Mean delay in a queue (M/M/1)
where: \mu = packets each second that the link can send ; \lambda = packets each second that arrive

# 8.3 Token bucket
Tokens fill a bucket at the rate r. A packet may go if there are enough tokens.
@Token bucket
@Largest burst time
where: R = line rate ; r = average rate ; B_{max} = size of the bucket

# 8.4 Watch the network
| Tool | Gives
| **SNMP** (UDP 161, traps 162) | counters: traffic, errors, CPU
| **Syslog** (UDP 514) | messages, level 0 (worst) to 7
| **NetFlow, sFlow** | who talks to whom
| **Wireshark** | every packet
| **NTP** | the same time everywhere
@Interface use from counters
A 32-bit counter at 1 Gbit/s starts again from zero after 34 s. Use 64-bit counters (`ifHCInOctets`).
Know the **normal** state (baseline). Without it, you cannot say what is strange.

# 8.5 Find the fault
1. Ask: what exactly, since when, who else, what was changed?
2. Repeat the fault.
3. Test from the bottom up, or begin in the middle with a ping.
4. Change **one** thing. Test. Undo it if it did not help.
5. Write down the reason and the repair.
| You see | Look at
| no link light | cable, port, PoE, shutdown
| address 169.254.x.x | DHCP, VLAN
| works by IP, not by name | DNS
| works in the subnet only | gateway, routing
| small packets work, large do not | MTU
| slow in one direction | duplex, asymmetric line, errors
| bad every day at 9 o'clock | load, backup job

tip: Do it like this
- Mark voice at the phone, trust it at the switch.
- Limit the priority queue, so that it cannot stop the rest.
- Save the configuration before each change.

trap:
- QoS on a link that is never full.
- Three changes at the same time.
- "It is always the firewall."
""", r"""
Voice is bad only when somebody uploads a large file. What helps? :: QoS with a priority queue on the upload link :: A new phone :: A longer cable :: A larger MTU :: The queue is full.
Voice calls have good bandwidth, but the voice sounds broken. Which value do you measure? :: Jitter and loss :: The TTL :: The MAC table :: The VLAN name :: Changing delay.
Which DSCP value does voice use? :: 46 (EF) :: 0 :: 8 :: 34 :: Expedited forwarding.
What is the difference between shaping and policing? :: Shaping delays the excess, policing drops it :: Shaping drops, policing delays :: Both encrypt :: No difference :: Buffer or drop.
Does QoS make a 10 Mbit/s line faster? :: No, it only decides who waits :: Yes, two times :: Yes, for all traffic :: Yes, at night :: No new bandwidth.
Why must the priority queue have a limit? :: Too much priority traffic would stop everything else :: Voice is not important :: To save memory :: To make voice slower :: Starvation.
Which one-way delay is the usual limit for good voice? :: 150 ms :: 15 ms :: 1 s :: 2 s :: ITU-T G.114.
Which tool shows which PC uses the most bandwidth? :: NetFlow :: STP :: ARP :: DHCP :: Flow records.
Which tool do you use to see why a TCP connection is slow, packet by packet? :: Wireshark :: SNMP :: Syslog :: NTP :: Retransmissions, window.
Syslog level 0 means :: the system cannot be used (emergency) :: debug :: all is fine :: information :: 0 is the worst.
Two routers log the same fault with a difference of 7 minutes. What do you repair? :: NTP :: The fault first :: The cable :: The VLAN :: The clocks are different.
Which SNMP version do you use? :: Version 3 :: Version 1 :: Version 2c with "public" :: None is safe with a password :: Encrypted, with users.
A user says "the internet is slow". What is your first question? :: What exactly, since when, and who else has it? :: Which color has the PC? :: Do you have a firewall? :: Can you buy a new PC? :: Define the problem.
One PC of 30 has no network. Where do you begin? :: At this PC: cable, port, address :: At the provider :: At the core router :: At the DNS root :: Only one is affected.
All 30 PCs of one floor have no network. Where do you begin? :: At the switch and uplink of this floor :: At each PC :: At the website :: At the keyboard :: The common part.
You changed the MTU, the DNS and a cable, and now it works. What is wrong? :: You do not know which change repaired it :: Nothing, it works :: The MTU must be 9000 :: The cable was too short :: One change at a time.
The network is slow each day at 12:00 for 20 minutes. What do you look for? :: A job that runs at this time, for example a backup :: A broken cable :: A wrong mask :: A loop :: Regular load.
An interface shows 0 errors, 98% use. What is the problem? :: The link is too small, or something fills it :: The cable is broken :: Duplex mismatch :: Wrong VLAN :: Capacity.
An interface shows 12% use and many CRC errors. What is the problem? :: Cable, plug or transceiver :: Too little bandwidth :: QoS :: OSPF :: Physical.
Why does a 32-bit traffic counter give nonsense on a 10 Gbit/s link? :: It overflows in about 3 seconds :: It counts only errors :: SNMP is too fast :: It is encrypted :: Use 64-bit counters.
What is a baseline? :: The normal values of your network :: The cable at the floor :: The lowest price :: The first VLAN :: To compare.
Where do you mark the traffic? :: As near to the source as possible :: At the receiver :: In the middle of the internet :: Nowhere :: Then the whole path can use it.
After a change, half of the company is offline. What do you do first? :: Undo the change :: Search the internet :: Make another change :: Write the report :: Rollback plan.
""")
@c.t(8)
def callb(r): p, pps, n_ = r.choice([(160, 50, "G.711"), (20, 50, "G.729"), (80, 100, "G.711 with 10 ms")]); k = r.choice([1, 10, 20, 30, 50]); v = (p + 58) * 8 * pps * k; return E_(r"A ‹n_› call sends ‹pps› packets each second with ‹p› bytes of voice. The headers have 58 bytes. Find the bandwidth of ‹'one call' if k == 1 else str(k) + ' calls'› in one direction.", v, [p * 8 * pps * k, (p + 58) * pps * k, (p + 40) * 8 * pps * k * .8, v * 2], "bit/s", r"\((‹p›+58)(8)(‹pps›)‹'' if k == 1 else f'({k})'›\) bit/s. The answer is ‹ANS›.")
@c.t(8)
def srl(r): L_, R, n_ = *r.choice([(1500, 1), (1500, 2), (1500, 10), (1500, 5), (9000, 100), (1500, .512)]), r.choice([1, 1, 5, 20]); v = L_ * 8 * n_ / (R * 1e6); return E_(r"A voice packet waits behind ‹'one packet' if n_ == 1 else str(n_) + ' packets'› of ‹L_› bytes on a ‹R› Mbit/s link. How long does it wait?", v, [v / 8, v * 2, v * 8, v / 3], "s", r"\(\frac{‹n_›(‹L_›)(8)}{‹R›\times10^6}\) s. The answer is ‹ANS›.")
@c.t(8)
def util(r): t, R, p = r.choice([10, 30, 60, 300]), r.choice([100, 1000]), r.choice([12, 25, 40, 64, 80, 95]); d_ = p / 100 * R * 1e6 * t / 8; return N(r"An interface counter grows by ‹d_/1e6› million bytes in ‹t› s. The link has ‹R› Mbit/s. How full is it?", p, [p / 8, 100 - p, p / 2, p * 1.4 if p < 65 else p * .7], r"\%", r"\(\frac{‹d_/1e6›\times10^6(8)}{‹t›(‹R›\times10^6)}\times100\). The answer is ‹ANS›.")
@c.t(8)
def tkb(r): B_, R, q = r.choice([100, 250, 500, 1000]), r.choice([100, 1000]), r.choice([10, 20, 50]); v = B_ * 1000 * 8 / ((R - q) * 1e6); return E_(r"A token bucket has ‹B_› kB and fills at ‹q› Mbit/s. The line has ‹R› Mbit/s. How long can a full burst last?", v, [B_ * 8e3 / (q * 1e6), v / 8, v * 3, B_ * 8e3 / (R * 1e6) * 1.8], "s", r"\(\frac{‹B_›\times10^3(8)}{(‹R›-‹q›)\times10^6}\) s. The answer is ‹ANS›.")
@c.t(8)
def mm1(r): R, L_, p = r.choice([2, 10, 100]), r.choice([500, 1000, 1250]), r.choice([.5, .6, .8, .9, .95]); mu = R * 1e6 / (8 * L_); v = 1 / (mu * (1 - p)); return E_(r"A ‹R› Mbit/s link carries packets of ‹L_› bytes on average. Its use is ‹round(p*100)›%. Find the mean delay in the queue and on the link (M/M/1).", v, [1 / mu, v * p, 1 / (mu * p), v * 2], "s", r"\[\mu=\frac{‹R›\times10^6}{8(‹L_›)}=‹mu›\ \mathrm{packets/s}\] \(\frac{1}{‹mu›(1-‹p›)}\) s. The answer is ‹ANS›.")
@c.t(8)
def dlb(r): a = [r.choice([10, 20, 30]), r.choice([5, 15, 25, 40]), r.choice([20, 40, 60])]; v = sum(a); lim = 150; w = "good" if v <= lim else "too long"; return N(r"A voice packet needs ‹a[0]› ms for the codec, ‹a[1]› ms on the network and ‹a[2]› ms in the jitter buffer. How much of the 150 ms limit is left?", lim - v, [v, lim - a[1], lim - a[0] - a[1], lim + v], "ms", r"\(150-(‹a[0]›+‹a[1]›+‹a[2]›)\) ms. The answer is ‹ANS›.")
c.cases(8, "Where is the fault: {}?", {"DNS": "`ping 8.8.8.8` works, `ping google.com` says 'could not find host'", "DHCP": "the PC has 169.254.33.8", "Default gateway": "the PC reaches its printer, but no other network", "MTU": "`ping -l 1200` works through the VPN, `ping -l 1472 -f` does not", "Cable or port": "the link light is off, and the port shows 'down/down'", "Firewall": "the server answers ping, but TCP 443 gets no answer from outside and works from inside"}, "The fault is: {k}.")
c.cases(8, "Which management tool do you use: {}?", {"SNMP": "you want a graph of the traffic of each port over the last month", "Syslog": "you want all error messages of 40 switches on one server", "NetFlow": "you want to know which server fills the internet line", "Wireshark": "you want to see why one login takes 9 seconds, packet by packet", "Configuration backup": "a switch broke, and the new one must have the same settings in 10 minutes"}, "Use: {k}.")
