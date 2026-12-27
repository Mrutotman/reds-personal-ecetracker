"""Writes the capture files of ECEN 361: web.pcap, gre.pcap, wifi.pcap, voip.pcap"""
import random, struct
from scapy.all import *
from scapy.contrib.mpls import MPLS
random.seed(361)
PC, GW, SRV, DNSS = "192.168.10.37", "192.168.10.1", "93.184.215.14", "192.168.10.1"; M1, M2 = "3c:07:54:8a:e1:f2", "00:50:56:9c:7b:1a"
def save(n, L):
    L.sort(key=lambda p: p.time); wrpcap(n, L); print(n, len(L))
# ---------- web.pcap: ARP, DNS, TCP, HTTP, one lost segment, one refused port ----------
L = []; T0 = 1766800000.0
def add(p, t): p.time = T0 + t; L.append(p)
up = lambda x, ttl=128: Ether(src=M1, dst=M2) / IP(src=PC, dst=x, ttl=ttl, flags="DF"); dn = lambda x, ttl=52: Ether(src=M2, dst=M1) / IP(src=x, dst=PC, ttl=ttl, flags="DF")
add(Ether(src=M1, dst="ff:ff:ff:ff:ff:ff") / ARP(op=1, hwsrc=M1, psrc=PC, pdst=GW), 0); add(Ether(src=M2, dst=M1) / ARP(op=2, hwsrc=M2, psrc=GW, hwdst=M1, pdst=PC), .0006)
add(up(DNSS) / UDP(sport=53211, dport=53) / DNS(id=0x2b1c, rd=1, qd=DNSQR(qname="lab.example.com")), .002)
add(dn(DNSS, 64) / UDP(sport=53, dport=53211) / DNS(id=0x2b1c, qr=1, rd=1, ra=1, qd=DNSQR(qname="lab.example.com"), an=DNSRR(rrname="lab.example.com", ttl=300, rdata=SRV)), .0265)
o = [("MSS", 1460), ("SAckOK", b""), ("NOP", None), ("WScale", 8)]; a, b = 1000, 7000; S = dict(sport=50412, dport=80); R = dict(sport=80, dport=50412)
add(up(SRV) / TCP(flags="S", seq=a, options=o, window=64240, **S), .030); add(dn(SRV) / TCP(flags="SA", seq=b, ack=a + 1, options=o, window=65535, **R), .078); add(up(SRV) / TCP(flags="A", seq=a + 1, ack=b + 1, window=1026, **S), .0783)
req = b"GET /big.txt HTTP/1.1\r\nHost: lab.example.com\r\nUser-Agent: lab\r\nConnection: close\r\n\r\n"; add(up(SRV) / TCP(flags="PA", seq=a + 1, ack=b + 1, window=1026, **S) / Raw(req), .0790)
q = a + 1 + len(req); add(dn(SRV) / TCP(flags="A", seq=b + 1, ack=q, window=260, **R), .127)
body = b"ECEN 361 " * 1500; body = body[:11680 - 0]; hd = b"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: 11680\r\n\r\n"; data = hd + body; seg = [data[i:i + 1460] for i in range(0, len(data), 1460)]; n = b + 1; t = .131; off = []
for k, s in enumerate(seg): off.append((n, s)); n += len(s)
for k, (sq, s) in enumerate(off):
    t += .0004 + (.048 if k in (4,) else 0)
    if k == 5: continue                                   # lost
    add(dn(SRV) / TCP(flags="PA" if k == len(off) - 1 else "A", seq=sq, ack=q, window=260, **R) / Raw(s), t)
    got = sq + len(s) if k < 5 else off[5][0]
    if k % 2 or k > 5: add(up(SRV) / TCP(flags="A", seq=q, ack=got, window=1026, **S), t + .0002)
t += .049; add(dn(SRV) / TCP(flags="A", seq=off[5][0], ack=q, window=260, **R) / Raw(off[5][1]), t); add(up(SRV) / TCP(flags="A", seq=q, ack=n, window=1026, **S), t + .0003)
add(dn(SRV) / TCP(flags="FA", seq=n, ack=q, window=260, **R), t + .001); add(up(SRV) / TCP(flags="FA", seq=q, ack=n + 1, window=1026, **S), t + .002); add(dn(SRV) / TCP(flags="A", seq=n + 1, ack=q + 1, window=260, **R), t + .050)
add(up(SRV) / TCP(flags="S", seq=500, options=o, window=64240, sport=50413, dport=8080), t + .2); add(dn(SRV) / TCP(flags="RA", seq=0, ack=501, window=0, sport=8080, dport=50413), t + .248)
save("web.pcap", L)
# ---------- gre.pcap: ping and a large packet through a GRE tunnel ----------
L = []; E = Ether(src="00:1b:0c:11:22:01", dst="00:1b:0c:11:22:02"); O = dict(src="203.0.113.2", dst="198.51.100.2"); I = dict(src="10.1.0.10", dst="10.2.0.20")
def tun(inner, t, rev=False, ttl=250): o = dict(src=O["dst"], dst=O["src"]) if rev else O; add((Ether(src=E.dst, dst=E.src) if rev else E) / IP(ttl=ttl if rev else 255, id=len(L) + 1, **o) / GRE() / inner, t)
for k in range(3):
    tun(IP(ttl=127, id=100 + k, **I) / ICMP(id=1, seq=k + 1) / Raw(b"a" * 32), k); tun(IP(ttl=127, id=300 + k, src=I["dst"], dst=I["src"]) / ICMP(type=0, id=1, seq=k + 1) / Raw(b"a" * 32), k + .036, True)
for k, z in enumerate((1472, 1448, 1449)):
    inn = IP(ttl=127, flags="DF", id=200 + k, **I) / ICMP(id=1, seq=10 + k) / Raw(b"b" * z)
    if z == 1448: tun(inn, 4 + k); tun(IP(ttl=127, id=310, src=I["dst"], dst=I["src"]) / ICMP(type=0, id=1, seq=10 + k) / Raw(b"b" * z), 4 + k + .039, True)
    else: add(Ether(src="00:1b:0c:11:22:01", dst=M1) / IP(src="10.1.0.1", dst=I["src"], ttl=255) / ICMP(type=3, code=4, nexthopmtu=1476) / Raw(raw(inn)[:28]), 4 + k)
save("gre.pcap", L)
# ---------- wifi.pcap: beacons of a floor ----------
L = []
AP = [("PUP-STAFF", "9c:1c:12:00:00:11", 1, -48, "wpa2"), ("PUP-STUDENT", "9c:1c:12:00:00:12", 1, -49, "wpa2"), ("Cafe Free", "f4:f2:6d:33:10:05", 3, -61, "open"), ("PUP-STAFF", "9c:1c:12:00:00:21", 6, -67, "wpa2"), ("PUP-STUDENT", "9c:1c:12:00:00:22", 6, -68, "wpa2"), ("PUP-STAFF", "00:25:9c:77:01:9a", 6, -39, "open"), ("printer-setup", "a0:8c:fd:12:34:56", 11, -72, "open"), ("PUP-STAFF", "9c:1c:12:00:00:31", 36, -55, "wpa3")]
RSN2 = b"\x01\x00\x00\x0f\xac\x04\x01\x00\x00\x0f\xac\x04\x01\x00\x00\x0f\xac\x01\x00\x00"; RSN3 = b"\x01\x00\x00\x0f\xac\x04\x01\x00\x00\x0f\xac\x04\x01\x00\x00\x0f\xac\x08\xc0\x00"
fr = lambda ch: 2407 + 5 * ch if ch < 14 else 5000 + 5 * ch
for k in range(10):
    for j, (ss, mac, ch, rs, sec) in enumerate(AP):
        cap = "ESS+privacy" if sec != "open" else "ESS"; p = RadioTap(present="Channel+dBm_AntSignal", ChannelFrequency=fr(ch), ChannelFlags=0x00a0 if ch < 14 else 0x0140, dBm_AntSignal=max(-95, rs + random.choice((-1, 0, 0, 1)))) / Dot11(type=0, subtype=8, addr1="ff:ff:ff:ff:ff:ff", addr2=mac, addr3=mac, SC=k << 4) / Dot11Beacon(cap=cap, beacon_interval=100) / Dot11Elt(ID=0, info=ss.encode()) / Dot11Elt(ID=1, info=b"\x82\x84\x8b\x96\x0c\x12\x18\x24") / Dot11Elt(ID=3, info=bytes([ch]))
        if sec == "wpa2": p /= Dot11Elt(ID=48, info=RSN2)
        if sec == "wpa3": p /= Dot11Elt(ID=48, info=RSN3)
        add(p, k * .1024 + j * .004)
save("wifi.pcap", L)
# ---------- voip.pcap: two calls, one marked EF, one not ----------
L = []
def call(ssrc, sp, tos, loss, jit, src, dst, start):
    for k in range(400):
        if k in loss: continue
        d = .030 + abs(random.gauss(0, jit)); h = struct.pack(">BBHII", 0x80, 0, 1000 + k, 160 * k, ssrc)
        add(Ether(src=M2, dst=M1) / IP(src=src, dst=dst, tos=tos, ttl=60, id=k) / UDP(sport=sp, dport=sp) / Raw(h + bytes([0xd5] * 160)), start + k * .02 + d)
call(0x1111AAAA, 16384, 0xB8, {57, 201}, .0004, "10.2.0.50", "10.1.0.50", 0); call(0x2222BBBB, 16402, 0, {i for i in range(20, 400) if (i * 7) % 97 in (3, 11, 25, 40, 58)} , .012, "10.2.0.51", "10.1.0.51", .007)
save("voip.pcap", L)
