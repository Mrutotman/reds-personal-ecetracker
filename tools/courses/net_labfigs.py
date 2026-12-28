"""Figures of the networking labs."""
from labfig import *
S = "net"
def rt(c, x, y, t): c.circ((x, y), .62, fc=LBLUE, ec=BLUE); c.txt((x, y), t, fs=10.5, bold=True); 
def sw(c, x, y, t, w=1.5): bx(c, x, y, w, .7, t, 3, 10.5)
def pc(c, x, y, t): bx(c, x, y, 1.3, .7, t, 4, 10)
lab(1, "The capture web.pcap in Wireshark: list of frames, details, and bytes.")(picture(S, "lab1", "ws1", (0, 0, 1100, 500)))
@lab(1, "What the capture contains. Time runs from top to bottom.", "b")
def f(k):
    c = Ckt(U=.42); X = (0, 4.2, 9)
    for x, t, m in zip(X, ("PC", "DNS server", "web server"), (4, 2, 3)): bx(c, x, 0, 2.4, .8, t, m, 10.5); L(c, (x, -.4), (x, -8.2), c="#999", lw=1.1)
    for y, a, b, t, k_ in ((-1, 0, 1, "name?", BLUE), (-1.6, 1, 0, "address", BLUE), (-2.6, 0, 2, "SYN", INK), (-3.2, 2, 0, "SYN, ACK", INK), (-3.8, 0, 2, "ACK", INK), (-4.6, 0, 2, "GET /big.txt", GREEN), (-5.4, 2, 0, "data, data, data", GREEN), (-6.9, 2, 0, "the lost piece again", ORANGE), (-7.7, 0, 2, "FIN: finished", INK)):
        ar(c, (X[a], y), (X[b], y - .15), k_, 1.5); c.txt(((X[a] + X[b]) / 2 if b != 2 and a != 2 else 6.6, y + .15), t, fs=10.5, c=k_)
    L(c, (9, -6.1), (5.2, -6.2), c=RED, ls="--"); c.txt((5, -6.2), "✕", c=RED, fs=14); c.txt((6.9, -5.95), "lost", c=RED, fs=10.5); c.save(S, k)
@lab(2, "The two offices. You choose the subnets.")
def f(k):
    c = Ckt(U=.42); rt(c, 3, 0, "R1"); rt(c, 9, 0, "R2"); L(c, (3.62, 0), (8.38, 0), c=RED, lw=2); c.txt((6, .35), "link: 2 hosts", c=RED, fs=10.5)
    for x, y, r, t, n in ((0, 2, 3, "LAN A", "300 hosts"), (0, -2, 3, "LAN B", "120 hosts"), (12, 0, 9, "LAN C", "50 hosts")): L(c, (x, y), (r + (-.62 if x < r else .62), 0)); sw(c, x, y, t, 1.7); c.txt((x, y + (.7 if y > 0 else -.7)), n, fs=10.5, c="#555")
    c.save(S, k)
@lab(2, "VLSM: the largest network first. Each network starts where the one before it ends.", "b")
def f(k):
    c = Ckt(U=.42); W = 12
    for a, w, t, m in ((0, .5, "LAN A", 0), (.5, .125, "LAN B", 2), (.625, .0625, "", 3), (.6875, .3125, "free", 5)): c.box(a * W, 0, w * W, 1.2, t, fc=F[m][0], ec=F[m][1], fs=10.5, r=0)
    ar(c, (7.88, -.8), (7.88, -.05), GREEN); c.txt((7.88, -1.1), "LAN C, then the link", c=GREEN, fs=10.5); [c.txt((a * W, 1.5), t, fs=10) for a, t in ((0, "start"), (1, "end"))]; c.save(S, k)
@lab(3, "Router on a stick: one cable to the router carries both VLANs.")
def f(k):
    c = Ckt(U=.42); rt(c, 5, 3.6, "R1"); sw(c, 5, 0, "SW1", 2.2); L(c, (4.9, 2.98), (4.9, .35), c=BLUE, lw=2.6); L(c, (5.1, 2.98), (5.1, .35), c=ORANGE, lw=2.6); c.txt((5.4, 1.7), "trunk: tags 10 and 20", ha="left", fs=10.5)
    for x, t, m, v in ((1, "PC1", BLUE, "VLAN 10, STAFF"), (9, "PC2", ORANGE, "VLAN 20, GUEST")): pc(c, x, -2, t); L(c, (x, -1.65), (5 + (x - 5) * .27, -.2), c=m, lw=2.4); c.txt((x, -2.75), v, c=m, fs=10.5)
    c.txt((5.9, 3.8), "gi0/0.10 and gi0/0.20", ha="left", fs=10.5, c="#555"); c.save(S, k)
@lab(4, "The square. Three links are fast, one is slow. Which way does OSPF choose from R1 to LAN 2?")
def f(k):
    c = Ckt(U=.42); P_ = {1: (0, 4), 2: (7, 4), 3: (0, 0), 4: (7, 0)}
    for a, b, k_, t, p in ((1, 2, RED, "100 Mbit/s", (3.5, 4.35)), (1, 3, BLUE, "1 Gbit/s", (-.25, 2)), (3, 4, BLUE, "1 Gbit/s", (3.5, .35)), (2, 4, BLUE, "1 Gbit/s", (7.25, 2))): L(c, P_[a], P_[b], c=k_, lw=1.6 if k_ == RED else 3); c.txt(p, t, c=k_, fs=10.5, ha="right" if p[0] < 0 else "left" if p[0] > 7 else "center")
    for i, (x, y) in P_.items(): s = -1 if x == 0 else 1; L(c, (x, y), (x + s * 2.4, y)); rt(c, x, y, f"R{i}"); sw(c, x + s * 2.6, y, f"LAN {i}", 1.7)
    c.save(S, k)
@lab(5, "Two sites, two providers. The tunnel hides the providers from the LANs.")
def f(k):
    c = Ckt(U=.42); N = (("SITE-A\n65001", 0, 1), ("ISP1\n100", 3.6, 4), ("ISP2\n200", 7.2, 4), ("SITE-B\n65002", 10.8, 1)); [L(c, (a[1] + 1.05, 0), (b[1] - 1.05, 0), lw=2) for a, b in zip(N, N[1:])]; [bx(c, x, 0, 2.1, 1.1, t, m, 10.5) for t, x, m in N]
    x = np.linspace(0, 10.8, 60); c.plot(x, .55 + 1.7 * np.sin(x / 10.8 * pi), c=RED, lw=5); c.plot(x, .55 + 1.7 * np.sin(x / 10.8 * pi), c="white", lw=2.4); c.txt((5.4, 2.75), "GRE tunnel 172.31.0.0/30", c=RED, fs=10.5); [c.txt((x, -.95), t, fs=10.5, c="#555") for x, t in ((0, "10.1.0.0/24"), (10.8, "10.2.0.0/24"))]; c.save(S, k)
@lab(5, "One packet in the tunnel: the inner packet gets a second IP header.", "b")
def f(k):
    c = Ckt(U=.42); x = 0
    for w, t, m in ((2.4, "Ethernet\n14", 4), (2.4, "outer IP\n20", 1), (1.7, "GRE\n4", 1), (2.4, "inner IP\n20", 0), (3.2, "data", 3)): c.box(x, 0, w, 1.3, t, fc=F[m][0], ec=F[m][1], fs=10.5, r=0); x += w
    c.arrow((2.4, -.4), (12.1, -.4), c="#555", lw=1.1, both=True); c.txt((7.2, -.8), "at most 1500 bytes on the link", fs=10.5); c.save(S, k)
lab(6, "The capture wifi.pcap: each line is a beacon of one access point.")(picture(S, "lab6", "ws6", (0, 0, 1100, 500)))
@lab(6, "An access point on channel 6 with 20 MHz also covers its neighbors. Which channels do not touch it?", "b")
def f(k):
    c = Ckt(U=.42); X = lambda ch: (ch - 1) * 1.05
    for ch in range(1, 14):
        g = ch == 6; x = np.linspace(-2.1, 2.1, 50); y = 1.9 * np.minimum(1, 2.4 * (1 - (np.abs(x) / 2.1) ** 6)); c.plot(X(ch) + x, y, c=BLUE if g else "#cccccc", lw=2.4 if g else 1, z=4 if g else 2); c.txt((X(ch), -.35), str(ch), fs=10.5, bold=g)
    L(c, (X(1) - 2.2, 0), (X(13) + 2.2, 0), c="#444"); c.txt((X(7), -.95), "channel", fs=10.5); [c.txt((X(h), 2.2), "20 MHz", fs=10) for h in (6,)]; c.save(S, k)
@lab(7, "Traffic is checked where it enters the router: list “in” on each subinterface.")
def f(k):
    c = Ckt(U=.42); rt(c, 5.4, 0, "R1")
    for x, y, t, m in ((0, 1.7, "STAFF\n10.1.10.0/24", 0), (0, -1.7, "GUEST\n10.1.20.0/24", 2), (11, 1.7, "SERVER\n10.1.30.0/24", 3), (11, -1.7, "Internet", 4)): bx(c, x, y, 3, 1.2, t, m, 10.5); L(c, (x + (1.5 if x < 5 else -1.5), y), (5.4 + (-.5 if x < 5 else .5), y * .22))
    [(c.box(2.9, y - .3, .9, .6, "in", fc=F[1][0], ec=RED, fs=10.5)) for y in (.95, -.95)]; c.txt((3.35, 1.65), "STAFF-IN", c=RED, fs=10.5); c.txt((3.35, -1.65), "GUEST-IN", c=RED, fs=10.5); c.save(S, k)
@lab(7, "How a router reads a list: from top to bottom, the first match decides.", "b")
def f(k):
    c = Ckt(U=.42)
    for i, t in enumerate(("permit DHCP", "permit DNS to one server", "permit HTTPS to the web server", "deny all of 10.0.0.0/8", "permit web to the internet", "end of the list")): m = 1 if "deny" in t or "end" in t else 3; c.box(3, -i * .95, 6.4, .75, t, fc=F[m][0], ec=F[m][1], fs=10.5); i < 5 and ar(c, (6.2, -i * .95), (6.2, -i * .95 - .2), INK, 1.1)
    bx(c, 0, .37, 2.4, .8, "packet", 0, 10.5); ar(c, (1.2, .37), (2.95, .37)); c.txt((9.7, .4), "match? → done", ha="left", fs=10.5, c=GREEN); c.txt((9.7, -.55), "no match: next line", ha="left", fs=10.5, c="#555"); c.save(S, k)
@lab(8, "Voice packets leave every 20 ms. Different delays on the way are jitter.")
def f(k):
    c = Ckt(U=.42); D = (.5, .62, .5, None, 1.25, .7, .45, 1.0)
    for y, t in ((2, "sent"), (0, "received")): L(c, (0, y), (13, y), c="#888", lw=1.1); c.txt((-.2, y), t, ha="right", fs=10.5)
    for i, d in enumerate(D):
        x = .6 + i * 1.5; c.box(x - .2, 1.7, .4, .6, None, fc=F[0][0], ec=BLUE, r=0)
        if d is None: L(c, (x, 1.7), (x + .3, .9), c=RED, ls="--"); c.txt((x + .35, .7), "✕ lost", c=RED, fs=10.5, ha="left")
        else: L(c, (x, 1.7), (x + d, .3), c="#aaa", lw=1); c.box(x + d - .2, -.3, .4, .6, None, fc=F[3][0], ec=GREEN, r=0)
    c.arrow((.6, 2.65), (2.1, 2.65), c="#555", lw=1.1, both=True); c.txt((1.35, 2.95), "20 ms", fs=10.5); c.save(S, k)
lab(8, "The capture voip.pcap after “Decode As RTP”.", "b")(picture(S, "lab8b", "ws8", (0, 0, 1100, 330)))
@lab(9, "The office: four VLANs, one router, one line to the provider.")
def f(k):
    c = Ckt(U=.42); bx(c, 12.2, 3, 2.2, .9, "provider", 4, 10.5); rt(c, 7, 3, "R1"); L(c, (7.62, 3), (11.1, 3), c=RED, lw=2); c.txt((9.4, 3.35), "203.0.113.0/30", c=RED, fs=10.5); c.txt((6.1, 3.35), "NAT, DHCP, access list", ha="right", fs=10.5, c="#555"); sw(c, 7, .8, "SW1", 2.2); L(c, (7, 2.38), (7, 1.15), lw=3, c=BLUE); c.txt((7.25, 1.75), "trunk", ha="left", fs=10.5, c=BLUE)
    for i, (t, m) in enumerate((("staff\nVLAN 10", 0), ("lab\nVLAN 20", 3), ("guest\nVLAN 30", 2), ("server\nVLAN 40", 1))): x = 2.2 + i * 3.2; bx(c, x, -1.7, 2.6, 1.1, t, m, 10.5); L(c, (x, -1.15), (6.1 + i * .6, .45), c=F[m][1], lw=2)
    c.save(S, k)
LIVE = {2: ("a2", "The live network at the start: all cables are red, because the ports are off."), 3: ("b", "A ping from PC1 to PC2. On the trunk, each packet carries its VLAN tag, 10 or 20."), 4: ("b", "The live network with OSPF: R1 has two neighbors in the state Full."), 5: ("b2", "A ping through the tunnel: ICMP in the offices, GRE at the providers."), 7: ("b2", "A guest pings a staff PC. The router throws the packets away, and tells the guest."), 8: ("b2", "The live test: two calls (RTP) and a download (TCP) share the slow line."), 9: ("a2", "The project at the start: the devices ask for an address, and nobody answers yet.")}
for n_, (p_, t_) in LIVE.items(): lab(n_, t_, p_)(picture(S, f"lab{n_}{p_}", f"nl{n_}", (0, 0, 1360, 700)))
if __name__ == "__main__": go(S)
