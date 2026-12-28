"""The networks of the labs and their tests. A test builds nothing: it only sends traffic and looks."""
import math, random, struct, threading, time
import ios
R3 = ["gi0/0", "gi0/1", "gi0/2"]; SW = [f"fa0/{i}" for i in range(1, 9)] + ["gi0/1", "gi0/2"]
def router(x, y, ports=R3): return dict(kind="router", ports=ports, x=x, y=y)
def switch(x, y): return dict(kind="switch", ports=SW, x=x, y=y)
def pc(x, y, look="pc", **k): return dict(kind="pc", x=x, y=y, look=look, **k)
WEB = ["tcp:80", "tcp:443"]
NETS = {
 "2": dict(title="Two offices", devices=dict(R1=router(330, 260), R2=router(620, 260), **{"PC-A": pc(100, 130), "PC-B": pc(100, 400), "PC-C": pc(880, 260)}), links=[("PC-A", "eth0", "R1", "gi0/0"), ("PC-B", "eth0", "R1", "gi0/1"), ("R1", "gi0/2", "R2", "gi0/2", dict(delay=.004)), ("R2", "gi0/0", "PC-C", "eth0")]),
 "3": dict(title="VLANs and a router on a stick", devices=dict(R1=router(480, 110), SW1=switch(480, 290), PC1=pc(230, 440), PC2=pc(730, 440)), links=[("PC1", "eth0", "SW1", "fa0/1"), ("PC2", "eth0", "SW1", "fa0/2"), ("SW1", "gi0/1", "R1", "gi0/0")]),
 "4": dict(title="OSPF square", devices=dict(R1=router(330, 150), R2=router(640, 150), R3=router(330, 370), R4=router(640, 370), PC1=pc(110, 150), PC2=pc(860, 150), PC3=pc(110, 370), PC4=pc(860, 370)), links=[("R1", "gi0/0", "R2", "gi0/0", dict(delay=.002, rate=100e6)), ("R1", "gi0/1", "R3", "gi0/0"), ("R3", "gi0/1", "R4", "gi0/0"), ("R2", "gi0/1", "R4", "gi0/1")] + [(f"PC{i}", "eth0", f"R{i}", "gi0/2") for i in (1, 2, 3, 4)]),
 "5": dict(title="A tunnel over two providers", devices=dict(**{"PC-A": pc(90, 260), "SITE-A": router(250, 260), "ISP1": router(400, 130), "ISP2": router(580, 130), "SITE-B": router(730, 260), "PC-B": pc(890, 260, serve=WEB)}), links=[("PC-A", "eth0", "SITE-A", "gi0/0"), ("SITE-A", "gi0/1", "ISP1", "gi0/0", dict(delay=.005)), ("ISP1", "gi0/1", "ISP2", "gi0/0", dict(delay=.012)), ("ISP2", "gi0/1", "SITE-B", "gi0/1", dict(delay=.005)), ("SITE-B", "gi0/0", "PC-B", "eth0")]),
 "7": dict(title="Access lists", devices=dict(R1=router(480, 120), SW1=switch(480, 280), ISP=router(690, 120), STAFF=pc(180, 330, serve=["tcp:443", "tcp:22"]), GUEST=pc(180, 460, "phone", serve=["tcp:80"]), WEB=pc(400, 470, "server", serve=["tcp:443", "tcp:80", "tcp:22"]), FILES=pc(560, 470, "server", serve=["tcp:445"]), DNS=pc(720, 440, "server", serve=["udp:53"]), INTERNET=pc(885, 120, "cloud", serve=["tcp:80", "tcp:443", "tcp:25"])), links=[("STAFF", "eth0", "SW1", "fa0/1"), ("GUEST", "eth0", "SW1", "fa0/2"), ("WEB", "eth0", "SW1", "fa0/3"), ("FILES", "eth0", "SW1", "fa0/4"), ("DNS", "eth0", "SW1", "fa0/5"), ("SW1", "gi0/1", "R1", "gi0/0"), ("R1", "gi0/1", "ISP", "gi0/0", dict(delay=.005)), ("ISP", "gi0/1", "INTERNET", "eth0", dict(delay=.008))]),
 "8": dict(title="Two calls and a download on a slow line", devices=dict(PHONE1=pc(110, 110, "phone"), PHONE2=pc(110, 270, "phone"), PC1=pc(110, 430), SW1=switch(280, 270), R1=router(430, 270), R2=router(620, 270), SW2=switch(760, 270), PHONE3=pc(900, 110, "phone"), PHONE4=pc(900, 270, "phone"), SERVER=pc(900, 430, "server", serve=["tcp:80"])), links=[("PHONE1", "eth0", "SW1", "fa0/1"), ("PHONE2", "eth0", "SW1", "fa0/2"), ("PC1", "eth0", "SW1", "fa0/3"), ("SW1", "gi0/1", "R1", "gi0/0"), ("R1", "gi0/1", "R2", "gi0/1", dict(delay=.01, rate=2e6)), ("R2", "gi0/0", "SW2", "gi0/1"), ("SW2", "fa0/1", "PHONE3", "eth0"), ("SW2", "fa0/2", "PHONE4", "eth0"), ("SW2", "fa0/3", "SERVER", "eth0")]),
 "9": dict(title="The office", devices=dict(ISP=router(700, 130), INTERNET=pc(890, 130, "cloud", serve=WEB, extra=["8.8.8.8/32"]), R1=router(470, 130), SW1=switch(470, 285), STAFF1=pc(90, 260), STAFF2=pc(90, 400), LAB1=pc(260, 440), LAB2=pc(400, 440), GUEST1=pc(560, 440, "phone"), GUEST2=pc(700, 440, "phone"), SERVER=pc(860, 330, "server", serve=["tcp:443", "tcp:445"])), links=[("STAFF1", "eth0", "SW1", "fa0/1"), ("STAFF2", "eth0", "SW1", "fa0/2"), ("LAB1", "eth0", "SW1", "fa0/3"), ("LAB2", "eth0", "SW1", "fa0/4"), ("GUEST1", "eth0", "SW1", "fa0/5"), ("GUEST2", "eth0", "SW1", "fa0/6"), ("SERVER", "eth0", "SW1", "fa0/7"), ("SW1", "gi0/1", "R1", "gi0/0"), ("R1", "gi0/1", "ISP", "gi0/0", dict(delay=.004)), ("ISP", "gi0/1", "INTERNET", "eth0", dict(delay=.008))]),
}


class Report:
    def __init__(s, say=print): s.ok, s.say = True, say
    def __call__(s, name, good, more=""):
        s.say(f"  {'PASS' if good else 'FAIL'}  {name}" + (f"   ({more})" if more else "")); s.ok &= bool(good); return bool(good)


def good(a): return bool(a) and not isinstance(a, Exception) and any(x.get("ok") for x in a)
def why(a): return str(a) if isinstance(a, Exception) else next((x["text"] for x in reversed(a) if x.get("ok")), a[-1]["text"]) if a else "no answer"
def ip(n, d): c = n.dev[d].cfg; return str(c["ip"].ip) if c["ip"] else getattr(n.dev[d], "ip", None)
def wait(fn, secs):
    t = time.time()
    while time.time() < t + secs:
        if fn(): return True
        time.sleep(.3)
    return False
def hops(n, a, b): return [x.get("from", "*") for x in n.trace(a, b)]
def names(n, h):
    """Which device owns the addresses of a trace?"""
    own = {str(i["ip"].ip): d.name for d in n.dev.values() if d.kind == "router" for i in d.cfg.ifs.values() if i["ip"]}; own.update({ip(n, d.name): d.name for d in n.dev.values() if d.kind == "pc" and ip(n, d.name)}); return [own.get(x, x) for x in h]


def check2(n, T):
    r1, r2 = n.dev["R1"].cfg, n.dev["R2"].cfg; need = {("R1", "gi0/0"): ("LAN A", 300), ("R1", "gi0/1"): ("LAN B", 120), ("R2", "gi0/0"): ("LAN C", 50), ("R1", "gi0/2"): ("link", 2)}; import ipaddress; big = ipaddress.ip_network("172.16.40.0/22")
    for (d, p), (t, h) in need.items():
        i = n.dev[d].cfg.ifs[p]["ip"]; size = i.network.num_addresses - 2 if i else 0
        T(f"{t}: room for {h} hosts, and not larger than necessary", i and size >= h and size // 2 - 1 < h and i.network.subnet_of(big), f"{i.network}: {size} hosts" if i else f"{d} {p} has no address"); i and T(f"{t}: the gateway is the first host", int(i.ip) == int(i.network.network_address) + 1, str(i.ip))
    for a, b in (("PC-A", "PC-C"), ("PC-B", "PC-C"), ("PC-A", "PC-B")):
        r = n.ping(a, ip(n, b) or "0.0.0.1", 3); T(f"ping from {a} to {b}", good(r), why(r))
        if (a, b) == ("PC-A", "PC-C"): t = next((x["ttl"] for x in r if x.get("ok")), None) if good(r) else None; T("the answer crossed two routers", t == 126, f"TTL {t}")
    T("R2 has one summary route for LAN A and LAN B", [x[0] for x in r2.static] == ["172.16.40.0/22"], ", ".join(x[0] for x in r2.static) or "no static route")
    r = n.ping("PC-C", str(r1.ifs["gi0/2"]["ip"].ip) if r1.ifs["gi0/2"]["ip"] else "0.0.0.1", 2); T("PC-C reaches R1", good(r), why(r))


def check3(n, T):
    s = n.dev["SW1"].cfg; T("SW1: VLAN 10 is STAFF, VLAN 20 is GUEST", s.vlans.get(10) == "STAFF" and s.vlans.get(20) == "GUEST", ", ".join(f"{k} {v}" for k, v in s.vlans.items() if k > 1)); l = n.link("SW1-R1"); tags = set(); w = lambda k, p, f, e, q: tags.add(e["tag"]) if k is l and e["p"] == "ICMP" else None; n.watchers.append(w)
    for a, b, t in (("PC1", "192.168.10.1", "its gateway"), ("PC2", "192.168.20.1", "its gateway"), ("PC1", ip(n, "PC2"), "PC2, over the router")): r = n.ping(a, b, 3); T(f"ping from {a} to {t}", good(r), why(r))
    r = n.ping("PC1", ip(n, "PC2"), 1); T("the frames on the trunk have the tags 10 and 20", tags == {10, 20}, f"tags seen: {sorted(str(x) for x in tags)}"); h = names(n, hops(n, "PC1", ip(n, "PC2"))); T("the way is PC1, R1, PC2", h == ["R1", "PC2"], " > ".join(h)); n.watchers.remove(w)
    j = s.ifs["gi0/1"]; T("the trunk lets no other VLAN pass", j["mode"] == "trunk" and j["allowed"] == {10, 20}, f"allowed: {'all' if j['allowed'] is None else sorted(j['allowed'])}")


def cost(n, d, net):
    r = n.dev[d].js(f"show ip route {net}").get(net) or [{}]; x = next((a for a in r if a.get("selected") or a.get("installed")), r[0]); return x.get("protocol"), x.get("metric")


def check4(n, T):
    full = lambda d: sum("Full" in str(y.get("nbrState", y.get("state", ""))) for x in (n.dev[d].js("show ip ospf neighbor").get("neighbors") or {}).values() for y in x)
    ready = any(d.cfg.ospf and d.cfg.ospf["nets"] for d in n.dev.values() if d.kind == "router") and wait(lambda: all(full(f"R{i}") == 2 for i in (1, 2, 3, 4)), 50)
    for i in (1, 2, 3, 4): k = full(f"R{i}"); T(f"R{i} has two neighbors in the state FULL", k == 2, f"{k} found")
    if not ready: T("the other tests need all neighbors", False, "network lines? ports on? the same subnet on both ends?"); return
    wait(lambda: cost(n, "R1", "192.168.2.0/24")[1] == 40 and cost(n, "R1", "192.168.4.0/24")[1] == 30 and cost(n, "R2", "192.168.1.0/24")[1] == 40, 25); c = cost(n, "R1", "192.168.4.0/24"); T("cost from R1 to the LAN of R4", c == ("ospf", 30), f"[110/{c[1]}]"); c = cost(n, "R1", "192.168.2.0/24"); T("cost from R1 to the LAN of R2, over the long way", c == ("ospf", 40), f"[110/{c[1]}]")
    h = names(n, hops(n, "PC1", ip(n, "PC2"))); T("tracert from PC1 to PC2 goes over the fast links", h == ["R1", "R3", "R4", "R2", "PC2"], " > ".join(h)); seen = set(); L = {n.link(f"R{i}-PC{i}").i for i in (1, 2, 3, 4)}; w = lambda k, p, f, e, q: seen.add(k.name) if k.i in L and e["p"] == "OSPF" else None; n.watchers.append(w); time.sleep(11); n.watchers.remove(w); T("no OSPF packets go into the LANs", not seen, ", ".join(seen) or "listened for 11 s")
    lost = []; stop = []; T_ = threading.Thread(target=lambda: lost.extend(n.ping("PC1", ip(n, "PC3"), 60, wait=.25, gap=.25))); T_.start(); time.sleep(2); n.cable("R1-R3", False); T_.join(); n_ = sum(not x.get("ok") for x in lost); back = good(lost[-5:]); T("the cable R1-R3 is cut, and the network repairs itself", back and n_ > 0, f"about {n_ * .25:.1f} s without connection"); c = cost(n, "R1", "192.168.3.0/24"); T("new cost from R1 to the LAN of R3", c == ("ospf", 130), f"[110/{c[1]}]"); n.cable("R1-R3", True)


def check5(n, T):
    A, B = n.dev["SITE-A"], n.dev["SITE-B"]; up = lambda: any(p.startswith("198.51.100.0") for p in (A.js("show ip bgp").get("routes") or {})) and any(p.startswith("203.0.113.0") for p in (B.js("show ip bgp").get("routes") or {})); wait(up, 40); R = A.js("show ip bgp").get("routes") or {}; p = next((x.get("path") for x in R.get("198.51.100.0/30", [])), None); T("SITE-A learns 198.51.100.0/30 with the path 100 200", p == "100 200", f"path: {p}")
    priv = [d for d in ("ISP1", "ISP2") if any(k.startswith("10.") for k in (n.dev[d].js("show ip bgp").get("routes") or {}))]; T("the providers do not know your private networks", not priv, "they hear 10.x from you" if priv else "")
    seen = collections_counter(); L = n.link("ISP1-ISP2"); w = lambda k, p, f, e, q: seen.update([e["p"]]) if k is L else None; n.watchers.append(w); r = n.ping("PC-A", ip(n, "PC-B"), 4); T("ping from PC-A to PC-B", good(r), why(r)); T("between the providers you see only GRE", seen["GRE"] > 0 and not seen["ICMP"], ", ".join(f"{k}: {v}" for k, v in seen.items())); n.watchers.remove(w)
    h = hops(n, "PC-A", ip(n, "PC-B")); T("tracert shows 3 hops, the providers are hidden", len(h) == 3 and h[-1] == ip(n, "PC-B"), " > ".join(h)); r = n.ping("PC-A", ip(n, "PC-B"), 1, 1448, df=True); T("a ping with 1448 bytes and DF passes", good(r), why(r)); r = n.ping("PC-A", ip(n, "PC-B"), 1, 1449, df=True); m = r[0].get("mtu") if isinstance(r, list) else None; T("one byte more is refused, with the MTU 1476", m == 1476 or "fragmented" in why(r), why(r))
    mss = []; def_ = lambda k, p, f, e, q: mss.append(tcpmss(f[14:])) if k is n.link("SITE-B-PC-B") and q and q.proto == 6 and q.flags & 2 and q.dst == ip(n, "PC-B") else None; n.watchers.append(def_); x = n.tcp("PC-A", ip(n, "PC-B"), 80, 4, page=True); n.watchers.remove(def_); T("a web page passes the tunnel", isinstance(x, dict) and x["n"] > 5000, f"{x['n']} bytes" if isinstance(x, dict) else "no page"); v = max([y for y in mss if y] or [0]); T("the routers lower the MSS to 1436 or less", 0 < v <= 1436, f"MSS {v}")


def collections_counter(): import collections; return collections.Counter()
def tcpmss(p):
    n = (p[0] & 15) * 4; o, e = n + 20, n + (p[n + 12] >> 4) * 4
    while o < e and p[o]:
        if p[o] == 1: o += 1; continue
        if p[o] == 2: return struct.unpack("!H", p[o + 2:o + 4])[0]
        o += p[o + 1]


def check7(n, T):
    r = n.dev["GUEST"].dhcp() ; T("GUEST gets an address from DHCP, through the list", r and str(r["ip"].network) == "10.1.20.0/24", str(r["ip"]) if r else "no answer"); r or n.dev["GUEST"].address(__import__("ipaddress").ip_interface("10.1.20.55/24"), "10.1.20.1"); web, net = "10.1.30.10", "93.184.215.14"
    for name, a, k, d, p, w in (("guest asks the DNS server", "GUEST", "udp", "10.1.30.53", 53, 1), ("guest opens the school web server with HTTPS", "GUEST", "tcp", web, 443, 1), ("guest tries SSH to the web server", "GUEST", "tcp", web, 22, 0), ("guest tries the file server", "GUEST", "tcp", "10.1.30.20", 445, 0), ("guest tries a staff PC", "GUEST", "tcp", "10.1.10.7", 443, 0), ("guest opens a website with HTTPS", "GUEST", "tcp", net, 443, 1), ("guest opens a website with HTTP", "GUEST", "tcp", net, 80, 1), ("guest sends mail directly (spam)", "GUEST", "tcp", net, 25, 0), ("staff uses the file server", "STAFF", "tcp", "10.1.30.20", 445, 1), ("staff opens a website", "STAFF", "tcp", net, 443, 1), ("staff tries a guest device", "STAFF", "tcp", ip(n, "GUEST"), 80, 0)):
        x = bool(getattr(n, k)(a, d, p)) is True and getattr(n, k)(a, d, p) is True; T(f"{name}: {'allowed' if w else 'blocked'}", x == bool(w), "it passed" if x else "it did not pass")
    got = []; w = lambda k, p, f, e, q: got.append(1) if q and q.src == "10.1.10.7" and q.sp == 50123 and {k.a.dev.name, k.b.dev.name} == {"R1", "ISP"} else None; n.watchers.append(w); spoof(n, "GUEST", "10.1.10.7", net, 443); time.sleep(.6); n.watchers.remove(w); T("a guest with a false address: blocked", not got, "the false packet reached the internet" if got else "")


def spoof(n, dev, src, dst, port):
    import engine, os
    p = n.dev[dev].ports["eth0"]; r = n.dev["R1"].ports["gi0/0"].mac; b = struct.pack("!HHIIBBHHH", 50123, port, 1, 0, 0x50, 2, 65000, 0, 0); f = r + p.mac + b"\x08\0" + bytes(engine.fix(bytearray(engine.ip4(src, dst, 6, b)))); n.call(p.link.send, p, f)


# ---------- telephone calls ----------
def ulaw(x):
    s = 0x80 if x < 0 else 0; x = min(abs(int(x)), 32635) + 132; e = max(0, x.bit_length() - 8); return ~(s | e << 4 | (x >> (e + 3)) & 15) & 255
def linear(u):
    u = ~u & 255; e = (u >> 4) & 7; x = (((u & 15) << 3) + 132 << e) - 132; return -x if u & 128 else x


def call(n, a, b, port, tos, secs, voice, out):
    """G.711 in RTP, 50 packets a second. The receiver has a jitter buffer of 60 ms and writes what a person would hear."""
    import socket
    N = int(secs * 50); rec = {}; ready = threading.Event()
    def rx():
        k = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); k.bind(("0.0.0.0", port)); k.settimeout(1.5); ready.set()
        while True:
            try: d, _ = k.recvfrom(2000)
            except OSError: break
            q = struct.unpack("!H", d[2:4])[0]; rec.setdefault(q, (time.monotonic(), d[12:]))
        k.close()
    sent = {}
    def tx():
        k = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); k.setsockopt(socket.IPPROTO_IP, socket.IP_TOS, tos); k.bind(("0.0.0.0", port)); t = time.monotonic()
        for i in range(N):
            d = t + i * .02 - time.monotonic()
            if d > 0: time.sleep(d)
            sent[i] = time.monotonic(); pay = voice[(i * 160) % max(160, len(voice) - 160):][:160].ljust(160, b"\xff"); k.sendto(struct.pack("!BBHII", 0x80, 0, i, i * 160, 0x1234 + port) + pay, (ip(n, b), port))
        k.close()
    r = threading.Thread(target=lambda: n.inside(b, rx)); r.start(); ready.wait(3); n.inside(a, tx); r.join()
    lost = 1 - len(rec) / N; D = {i: rec[i][0] - sent[i] for i in rec}; first = min(D.values()) if D else 0; J = 0; last = None
    for i in sorted(D): J += (abs(D[i] - last) - J) / 16 if last is not None else 0; last = D[i]
    late = {i for i in D if D[i] > first + .060}; pcm = bytearray(); hold = b"\xff" * 160
    for i in range(N): x = rec[i][1] if i in rec and i not in late else None; pcm += x if x else b"\xff" * 160
    d = (sum(D.values()) / len(D) + .06) * 1000 if D else 999; e = (lost + len(late) / N) * 100; R = max(0, 93.2 - .024 * d - .11 * max(0, d - 177.3) - 95 * e / (e + 4.3)); mos = 1 + .035 * R + 7e-6 * R * (R - 60) * (100 - R) if R > 0 else 1.0
    out.update(lost=lost * 100, late=len(late) / N * 100, jitter=J * 1000, delay=d, mos=mos, audio=bytes(pcm))


def wav(path, data):
    p = struct.pack(f"<{len(data)}h", *[linear(x) for x in data])
    open(path, "wb").write(b"RIFF" + struct.pack("<I", 36 + len(p)) + b"WAVEfmt " + struct.pack("<IHHIIHH", 16, 1, 1, 8000, 16000, 2, 16) + b"data" + struct.pack("<I", len(p)) + p)


def calls(n, secs=12, load=True, folder=None):
    import os, socket
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voice.ul"); voice = open(f, "rb").read() if os.path.exists(f) else bytes(ulaw(9000 * math.sin(2 * math.pi * 440 * i / 8000)) for i in range(16000)); stop = threading.Event(); got = [0]
    def down():
        k = socket.socket(); k.settimeout(2)
        try:
            k.connect((ip(n, "SERVER"), 9000))
            while not stop.is_set(): x = len(k.recv(65536)); got[0] += x
        except OSError: pass
        k.close()
    def serve():
        k = socket.socket(); k.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); k.bind(("0.0.0.0", 9000)); k.listen(9); k.settimeout(1)
        def one(c):
            try:
                while not stop.is_set(): c.send(b"x" * 16000)
            except OSError: pass
            c.close()
        while not stop.is_set():
            try: c, _ = k.accept(); c.settimeout(3); threading.Thread(target=one, args=(c,), daemon=True).start()
            except OSError: pass
        k.close()
    th = []
    if load: th = [threading.Thread(target=lambda: n.inside("SERVER", serve))]; th[0].start(); time.sleep(.4); th += [threading.Thread(target=lambda: n.inside("PC1", down)) for _ in range(6)]; [t.start() for t in th[1:]]; time.sleep(2.5)
    g0, t0 = got[0], time.time(); a, b = {}, {}; c = [threading.Thread(target=call, args=(n, "PHONE3", "PHONE1", 16384, 0xb8, secs, voice, a)), threading.Thread(target=call, args=(n, "PHONE4", "PHONE2", 16402, 0, secs, voice, b))]; [t.start() for t in c]; [t.join() for t in c]; rate = (got[0] - g0) * 8 / (time.time() - t0) / 1000; stop.set(); [t.join() for t in th]
    if folder: wav(os.path.join(folder, "call_PHONE1.wav"), a["audio"]); wav(os.path.join(folder, "call_PHONE2.wav"), b["audio"])
    return a, b, rate


def show_call(c): return f"MOS {c['mos']:.1f}, lost {c['lost']:.1f}%, too late {c['late']:.1f}%, jitter {c['jitter']:.1f} ms, delay {c['delay']:.0f} ms"
def check8(n, T, folder=None):
    a, b, rate = calls(n, 12, True, folder); r = n.dev["R2"].cfg; i = r.ifs["gi0/1"]; p = r.policies.get(i["policy"]) or {}; T("R2 has a policy at the output to the slow line", bool(p), i["policy"] or "service-policy is missing"); q = [(c, d) for c, d in p.items() if isinstance(d, dict) and d.get("priority")]; T("one class has a priority queue with a limit of at most 660 kbit/s", len(q) == 1 and q[0][1]["priority"] <= 660, ", ".join(f"{c}: {d['priority']} kbit/s" for c, d in q) or "no priority command")
    T("call to PHONE1 (marked EF) sounds good", a["mos"] >= 4.0, show_call(a)); T("call to PHONE2 (no mark) sounds good", b["mos"] >= 4.0, show_call(b)); T("the download still works", rate > 900, f"{rate:.0f} kbit/s")


def check9(n, T):
    P = {"STAFF": ("10.20.30.0/25", ["STAFF1", "STAFF2"]), "LAB": ("10.20.30.128/26", ["LAB1", "LAB2"]), "GUEST": ("10.20.30.192/27", ["GUEST1", "GUEST2"])}
    for g, (net, D) in P.items():
        L = [n.dev[d].dhcp() for d in D]; T(f"{g}: both devices get an address from DHCP", all(L) and all(str(x["ip"].network) == net for x in L) and L[0]["ip"] != L[1]["ip"], ", ".join(str(x["ip"]) if x else "no answer" for x in L))
    for d in ("STAFF1", "LAB1", "GUEST1", "SERVER"): r = n.ping(d, "8.8.8.8", 3); T(f"{d} reaches the internet", good(r), why(r))
    seen = set(); L = n.link("R1-ISP"); w = lambda k, p, f, e, q: seen.add(q.src) if k is L and q and p is L.a else None; n.watchers.append(w); x = n.tcp("STAFF1", "93.184.215.14", 443); y = n.tcp("GUEST1", "93.184.215.14", 80); n.watchers.remove(w); T("staff and guest open a website", x is True and y is True); T("outside, only the address 203.0.113.2 is visible (NAT)", seen == {"203.0.113.2"}, ", ".join(sorted(seen)))
    s = ip(n, "SERVER")
    if not s: T("the server has its fixed address", False, "write the line  ip ADDRESS MASK GATEWAY  in SERVER.cfg"); return
    T("staff opens the server", n.tcp("STAFF1", s, 443) is True); T("a guest cannot open the server", n.tcp("GUEST1", s, 443) is False); T("a guest cannot reach a staff PC", not good(n.ping("GUEST1", getattr(n.dev["STAFF1"], "ip", None) or "10.20.30.10", 2))); T("a guest cannot reach the lab", not good(n.ping("GUEST2", getattr(n.dev["LAB1"], "ip", "10.20.30.140"), 2)))


CHECK = {"2": check2, "3": check3, "4": check4, "5": check5, "7": check7, "8": check8, "9": check9}
CODE = {"2": 6153, "3": 2874, "4": 7316, "5": 9042, "7": 3581, "8": 1469, "9": 5297}
