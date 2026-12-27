"""Writes modbus.pcap: a SCADA station polls a power meter and a drive (Modbus TCP)."""
import struct
from scapy.all import Ether, IP, TCP, Raw, wrpcap
P, t0 = [], 1766800000.0
C, S1, S2 = ("00:1b:21:3a:44:10", "10.0.10.5"), ("00:80:f4:0b:22:31", "10.0.10.20"), ("00:0c:29:71:9e:02", "10.0.10.30")
seq = {}
def pkt(a, b, sp, dp, flags, data, t):
    k = (a[1], sp, b[1], dp); q = (b[1], dp, a[1], sp); seq.setdefault(k, 1000 + len(seq) * 5000); seq.setdefault(q, 1000 + len(seq) * 5000)
    p = Ether(src=a[0], dst=b[0]) / IP(src=a[1], dst=b[1], ttl=64, id=len(P) + 1) / TCP(sport=sp, dport=dp, flags=flags, seq=seq[k], ack=seq[q] if "A" in flags else 0, window=8192)
    if data: p = p / Raw(data)
    p.time = t0 + t; P.append(p); seq[k] += len(data) + (1 if "S" in flags or "F" in flags else 0)
def con(s, sp, t): pkt(C, s, sp, 502, "S", b"", t); pkt(s, C, 502, sp, "SA", b"", t + .0006); pkt(C, s, sp, 502, "A", b"", t + .0008)
tid = 0
def ask(s, sp, unit, req, ans, t, dt=.012):
    global tid; tid += 1; m = lambda d: struct.pack(">HHHB", tid, 0, len(d) + 1, unit) + d
    pkt(C, s, sp, 502, "PA", m(req), t)
    if ans is not None: pkt(s, C, 502, sp, "PA", m(ans), t + dt)
rd = lambda a, n, f=3: struct.pack(">BHH", f, a, n); ra = lambda *r, f=3: struct.pack(">BB", f, 2 * len(r)) + b"".join(struct.pack(">H", x & 65535) for x in r)
con(S1, 49201, 0); con(S2, 49202, .05)
v = [(2304, 187, 412, 9310), (2298, 190, 418, 9310), (2311, 203, 452, 9311), (2295, 341, 751, 9311), (2301, 338, 744, 9312)]   # 0.1 V, 0.1 A, 0.1 kW, energy kWh low word
for k, (a, b, c, e) in enumerate(v):
    t = 1 + k * 2.0
    ask(S1, 49201, 1, rd(0, 3), ra(a, b, c), t)
    ask(S1, 49201, 1, rd(100, 2), ra(2, e), t + .05)
    ask(S2, 49202, 3, rd(8451, 2), ra(1500 if k < 3 else 1200, 215 - 40 * (k >= 3)), t + .1, .031)
    if k == 1: ask(S1, 49201, 1, rd(400, 4), struct.pack(">BB", 0x83, 2), t + .4)
    if k == 2: w = struct.pack(">BHH", 6, 8193, 1200); ask(S2, 49202, 3, w, w, t + .6, .028)
    if k == 3: ask(S1, 49201, 2, rd(0, 3), None, t + .7)
wrpcap("modbus.pcap", P)
