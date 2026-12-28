"""The live network. Routers and PCs are network namespaces of Linux, OSPF and BGP run in FRRouting, and this file is the cables, the switches,
VLAN tags, access lists, NAT, DHCP, GRE and the queues. Each frame really exists: you can open every cable in Wireshark."""
import collections, ctypes, fcntl, heapq, ipaddress, json, os, random, select, shutil, socket, struct, subprocess, threading, time
import ios
LIBC = ctypes.CDLL(None, use_errno=True); PRE = "nl-"; NET_ERRORS = {0: "network unreachable", 1: "host unreachable", 3: "port unreachable", 4: "fragmentation needed", 9: "administratively prohibited", 10: "administratively prohibited", 13: "administratively prohibited"}


def sh(*a, ok=True):
    r = subprocess.run([str(x) for x in a], capture_output=True, text=True)
    if ok and r.returncode: raise RuntimeError(" ".join(map(str, a)) + ": " + (r.stderr or r.stdout).strip())
    return r.stdout


def enter(ns):
    """This thread moves into a network namespace."""
    fd = os.open(f"/run/netns/{ns}" if ns else "/proc/1/ns/net", os.O_RDONLY)
    if LIBC.setns(fd, 0x40000000): raise OSError(ctypes.get_errno(), "setns")
    os.close(fd)


class inside:
    def __init__(s, ns): s.ns = ns
    def __enter__(s): s.old = os.open("/proc/thread-self/ns/net", os.O_RDONLY); enter(s.ns)
    def __exit__(s, *_): LIBC.setns(s.old, 0x40000000); os.close(s.old)


def tun(ns, name, tap=True):
    with inside(ns):
        fd = os.open("/dev/net/tun", os.O_RDWR | os.O_NONBLOCK); fcntl.ioctl(fd, 0x400454ca, struct.pack("16sH22x", name.encode(), (2 if tap else 1) | 0x1000)); return fd


def csum(b):
    if len(b) % 2: b += b"\0"
    s = sum(struct.unpack(f"!{len(b)//2}H", b))
    while s >> 16: s = (s & 0xffff) + (s >> 16)
    return ~s & 0xffff


def ipstr(b): return socket.inet_ntoa(bytes(b))
def ipb(s): return socket.inet_aton(str(s))


def ip4(src, dst, proto, body, ttl=64, tos=0, df=False):
    h = struct.pack("!BBHHHBBH4s4s", 0x45, tos, 20 + len(body), random.randrange(65536), 0x4000 if df else 0, ttl, proto, 0, ipb(src), ipb(dst)); return h[:10] + struct.pack("!H", csum(h)) + h[12:] + body


def fix(p):
    """New checksums of an IPv4 packet after a change."""
    n = (p[0] & 15) * 4; p[10:12] = b"\0\0"; p[10:12] = struct.pack("!H", csum(bytes(p[:n])))
    if struct.unpack("!H", p[6:8])[0] & 0x1fff: return p
    L = struct.unpack("!H", p[2:4])[0]; q = {6: 16, 17: 6, 1: 2}.get(p[9])
    if q is None: return p
    o = n + q; p[o:o + 2] = b"\0\0"; b = bytes(p[n:L]); ps = b"" if p[9] == 1 else bytes(p[12:20]) + struct.pack("!BBH", 0, p[9], L - n); p[o:o + 2] = struct.pack("!H", csum(ps + b) or 0xffff); return p


class Pkt:
    """The important fields of an IPv4 packet"""
    def __init__(s, p):
        n = (p[0] & 15) * 4; s.n, s.src, s.dst, s.proto, s.tos, s.ttl = n, ipstr(p[12:16]), ipstr(p[16:20]), p[9], p[1], p[8]; s.sp = s.dp = 0; s.flags = 0; s.type = None; s.frag = struct.unpack("!H", p[6:8])[0] & 0x1fff
        if not s.frag and len(p) >= n + 4:
            if s.proto in (6, 17): s.sp, s.dp = struct.unpack("!HH", p[n:n + 4]); s.flags = p[n + 13] if s.proto == 6 and len(p) > n + 13 else 0
            elif s.proto == 1:
                s.type = p[n]
                if s.type in (0, 8): s.sp = s.dp = struct.unpack("!H", p[n + 4:n + 6])[0]
    def name(s):
        if s.proto == 1: return "ICMP"
        if s.proto == 89: return "OSPF"
        if s.proto == 47: return "GRE"
        P = {s.sp, s.dp}
        if s.proto == 17: return "DHCP" if P & {67, 68} else "DNS" if 53 in P else "RTP" if any(16384 <= x <= 16999 for x in P) else "UDP"
        return "BGP" if 179 in P else "HTTP" if 80 in P else "HTTPS" if 443 in P else "TCP"


def match(r, k):
    m = lambda x, a: ((ios.num(x) ^ a[0]) & ~a[1] & 0xffffffff) == 0
    if r["proto"] != "ip" and {"tcp": 6, "udp": 17, "icmp": 1, "gre": 47, "ospf": 89}[r["proto"]] != k.proto: return False
    if not (m(k.src, r["src"]) and m(k.dst, r["dst"])): return False
    if r["sport"] and not r["sport"][0] <= k.sp <= r["sport"][1]: return False
    if r["dport"] and not r["dport"][0] <= k.dp <= r["dport"][1]: return False
    if r["est"] and not k.flags & 0x14: return False
    return "icmp" not in r or k.type == r["icmp"]


class Port:
    def __init__(s, dev, name): s.dev, s.name, s.link, s.up, s.fd = dev, name, None, True, {}; s.mac = bytes([2, 0x4e]) + os.urandom(4)
    def live(s): return bool(s.link and s.link.on and s.link.other(s).up and s.up)


class Queue:
    """What waits in front of a slow line: one priority queue and one normal queue. A packet leaves when the line is free."""
    LIMIT = 60
    def __init__(s, rate): s.busy = False; s.rate, s.free, s.prio, s.flows, s.n, s.tokens, s.last, s.count = rate, 0.0, collections.deque(), collections.OrderedDict(), 0, 0.0, 0.0, collections.Counter()
    def put(s, f, now, prio=None, fair=False):
        if prio:                                      # prio = limit in kbit/s: more than this is thrown away while the line is busy
            s.tokens = min(prio * 1000 * .1, s.tokens + (now - s.last) * prio * 1000 if s.last else 1e9); s.last = now
            if s.free > now + .002 and s.tokens < len(f) * 8: s.count["police"] += 1; return False
            s.tokens -= len(f) * 8; s.prio.append(f); s.count["prio"] += 1; return True
        if s.n >= s.LIMIT: s.count["drop"] += 1; return False
        key = f[26:38] if fair and len(f) > 38 else b""; s.flows.setdefault(key, collections.deque()).append(f); s.n += 1; s.count["normal"] += 1; return True
    def get(s):
        if s.prio: return s.prio.popleft()
        if not s.n: return None
        k = next(iter(s.flows)); q = s.flows[k]; f = q.popleft(); s.n -= 1; s.flows.move_to_end(k)
        if not q: del s.flows[k]
        return f


class Link:
    def __init__(s, net, a, b, delay=.0005, rate=None): s.net, s.a, s.b, s.on, s.delay, s.loss = net, a, b, True, delay, 0.0; a.link = b.link = s; s.q = {a: Queue(rate), b: Queue(rate)} if rate else None; s.rate = rate; s.files = []; s.name = f"{a.dev.name}-{b.dev.name}"; s.i = 0
    def other(s, p): return s.b if p is s.a else s.a
    def send(s, p, f, cls=None):
        """Frame f leaves port p."""
        if not p.live(): return
        if not s.q: return s.go(p, f)
        now = time.monotonic(); q = s.q[p]
        if not q.put(f, now, **(cls or {})): s.net.event(s, p, f, "queue full"); return
        if not q.busy: s.next(p)
    def next(s, p):
        """The line is free: the next frame goes on it."""
        q = s.q[p]; f = q.get(); q.busy = f is not None
        if not q.busy: return
        q.free = max(time.monotonic(), q.free) + (len(f) + 24) * 8 / q.rate; s.net.at(q.free, s.go, p, f); s.net.at(q.free, s.next, p)
    def go(s, p, f):
        for w in s.files: w.write(struct.pack("<IIII", int(time.time()), int(time.time() % 1 * 1e6), len(f), len(f)) + f)
        if s.loss and random.random() < s.loss: s.net.event(s, p, f, "lost"); return
        s.net.event(s, p, f); o = s.other(p); s.net.at(time.monotonic() + s.delay, s.arrive, o, f)
    def arrive(s, o, f):
        if o.live(): o.dev.receive(o, f)
    def capture(s, path):
        w = open(path, "wb", buffering=0); w.write(struct.pack("<IHHiIII", 0xa1b2c3d4, 2, 4, 0, 0, 65535, 1)); s.files.append(w)


class Device:
    def __init__(s, net, name, ports): s.net, s.name, s.ports, s.ns, s.cfg, s.taps = net, name, {p: Port(s, p) for p in ports}, PRE + name, None, {}
    def tap(s, ifname, mac, tap=True, mtu=1500):
        lin = ifname.replace("/", "-"); fd = tun(s.ns, lin, tap); s.taps[ifname] = fd; s.net.watch(fd, s, ifname)
        if tap: sh("ip", "-n", s.ns, "link", "set", lin, "address", ":".join(f"{x:02x}" for x in mac))
        sh("ip", "-n", s.ns, "link", "set", lin, "mtu", mtu, "up"); return lin
    def write(s, ifname, f):
        try: os.write(s.taps[ifname], f)
        except (OSError, KeyError): pass
    def space(s, ttl):
        sh("ip", "netns", "add", s.ns); sh("ip", "-n", s.ns, "link", "set", "lo", "up")
        with inside(s.ns):
            for k, v in (("ip_forward", 1 if s.kind == "router" else 0), ("ip_default_ttl", ttl), ("conf/all/rp_filter", 0), ("conf/default/rp_filter", 0), ("icmp_ratelimit", 0), ("conf/all/log_martians", 0), ("conf/default/arp_ignore", 1)):
                try: open(f"/proc/thread-self/net/../../sys/net/ipv4/{k}", "w").write(str(v)) if False else open(f"/proc/sys/net/ipv4/{k}", "w").write(str(v))
                except OSError: pass
    def carrier(s):
        """The operating system must see when a cable is cut."""
        for n, fd in s.taps.items():
            p = s.ports.get(n.split(".")[0])
            if p:
                try: fcntl.ioctl(fd, 0x400454e2, struct.pack("i", int(p.live())))
                except OSError: pass


class PC(Device):
    kind = "pc"
    def __init__(s, net, name, serve=(), **k): super().__init__(net, name, ["eth0"]); s.serve, s.stop, s.extra = serve, [], k.get("extra", ())
    def build(s, cfg):
        s.cfg = cfg; s.space(128); s.lease = None; s.tap("eth0", s.ports["eth0"].mac)
        if cfg["ip"]: s.address(cfg["ip"], cfg["gw"])
        for a in s.extra: sh("ip", "-n", s.ns, "addr", "add", a, "dev", "lo")
        if cfg["ip6"] and s.net.v6: sh("ip", "-n", s.ns, "addr", "add", cfg["ip6"], "dev", "eth0", "nodad"); cfg["gw6"] and sh("ip", "-n", s.ns, "-6", "route", "add", "default", "via", cfg["gw6"])
        for x in s.serve: threading.Thread(target=s.server, args=x.split(":"), daemon=True).start()
    def address(s, ip, gw):
        sh("ip", "-n", s.ns, "addr", "flush", "dev", "eth0"); sh("ip", "-n", s.ns, "addr", "add", ip, "brd", "+", "dev", "eth0"); s.ip = str(ip.ip)
        if gw: sh("ip", "-n", s.ns, "route", "replace", "default", "via", gw, ok=False)
    def server(s, proto, port):
        enter(s.ns); k = socket.socket(socket.AF_INET, socket.SOCK_STREAM if proto == "tcp" else socket.SOCK_DGRAM); k.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); k.bind(("0.0.0.0", int(port))); s.stop.append(k); page = f"<h1>Hello from {s.name}</h1>" + "This page crossed your network. " * 400
        try:
            if proto == "udp":
                while True: d, a = k.recvfrom(4096); k.sendto(d, a)
            k.listen(32)
            while True:
                c, _ = k.accept()
                def one(c=c):
                    try:
                        c.settimeout(5); c.recv(2000); c.sendall(f"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\nContent-Length: {len(page)}\r\nConnection: close\r\n\r\n{page}".encode()); c.shutdown(socket.SHUT_WR); c.recv(1)
                    except OSError: pass
                    c.close()
                threading.Thread(target=one, daemon=True).start()
        except OSError: pass
    def leave(s, name, f): s.ports["eth0"].link.send(s.ports["eth0"], f)
    def receive(s, port, f):
        if len(f) > 42 and f[12:14] == b"\x08\0" and f[23] == 17 and struct.unpack("!H", f[36:38])[0] == 68: return s.dhcp_in(f[42:])
        s.write("eth0", f)
    # ---------- DHCP client ----------
    def dhcp_out(s, kind, opts=b""):
        m = s.ports["eth0"].mac; b = struct.pack("!BBBBIHH4s4s4s4s", 1, 1, 6, 0, s.xid, 0, 0x8000, *[b"\0" * 4] * 4) + m + b"\0" * 202 + b"\x63\x82\x53\x63" + bytes([53, 1, kind]) + opts + b"\xff"
        u = struct.pack("!HHHH", 68, 67, 8 + len(b), 0) + b; s.ports["eth0"].link.send(s.ports["eth0"], b"\xff" * 6 + m + b"\x08\0" + bytes(fix(bytearray(ip4("0.0.0.0", "255.255.255.255", 17, u)))))
    def dhcp(s, wait=4):
        s.xid = random.getrandbits(32); s.lease = None; t = time.time()
        while time.time() < t + wait and not s.lease:
            s.net.call(s.dhcp_out, 1); w = time.time() + 1.2
            while time.time() < w and not s.lease: time.sleep(.05)
        return s.lease
    def dhcp_in(s, b):
        if len(b) < 244 or struct.unpack("!I", b[4:8])[0] != getattr(s, "xid", None): return
        o, i = {}, 240
        while i < len(b) and b[i] != 255:
            if b[i] == 0: i += 1; continue
            o[b[i]] = b[i + 2:i + 2 + b[i + 1]]; i += 2 + b[i + 1]
        if o.get(53) == b"\2": s.dhcp_out(3, bytes([50, 4]) + b[16:20] + bytes([54, 4]) + o[54])
        elif o.get(53) == b"\5" and not s.lease:
            ip = ipaddress.ip_interface(f"{ipstr(b[16:20])}/{ios.prefix(ipstr(o[1]))}"); s.address(ip, ipstr(o[3]) if 3 in o else None); s.lease = dict(ip=ip, gw=ipstr(o[3]) if 3 in o else None, dns=ipstr(o[6]) if 6 in o else None)


class Switch(Device):
    kind = "switch"
    def build(s, cfg):
        s.cfg, s.mac = cfg, {}
        for p in s.ports.values(): p.up = cfg.ifs[p.name]["up"]
    def receive(s, port, f):
        i = s.cfg.ifs[port.name]; tag = f[12:14] == b"\x81\0"; v = struct.unpack("!H", f[14:16])[0] & 4095 if tag else None
        if i["mode"] == "access":
            if tag: return
            v = i["vlan"]
        else:
            v = v if tag else i["native"]
            if i["allowed"] is not None and v not in i["allowed"]: return s.net.event(port.link, port.link.other(port), f, f"VLAN {v} not allowed on {port.name}")
        if v not in s.cfg.vlans: return
        f = f[:12] + f[16:] if tag else f; s.mac[(v, f[6:12])] = port; o = s.mac.get((v, f[:6]))
        for p in ([o] if o and not f[0] & 1 else s.ports.values()):
            if p is port or not p.link: continue
            j = s.cfg.ifs[p.name]
            if j["mode"] == "access": j["vlan"] == v and p.link.send(p, f)
            elif j["allowed"] is None or v in j["allowed"]: p.link.send(p, f if v == j["native"] else f[:12] + struct.pack("!HH", 0x8100, v) + f[12:])


class Router(Device):
    kind = "router"
    def build(s, cfg):
        s.cfg, s.nat, s.nport, s.leases, s.icmp = cfg, {}, 1024, {}, 0; s.space(255); s.daemons = []
        for p in s.ports.values(): p.up = cfg.ifs[p.name]["up"]
        for n, i in cfg.ifs.items():
            if n.startswith("tunnel") or ("." in n and i["tag"] is None): continue
            s.tap(n, s.ports[n.split(".")[0]].mac); s.addr(n, i)
        for n, i in cfg.ifs.items():
            if n.startswith("tunnel"):
                s.tap(n, None, tap=False, mtu=i["mtu"] or 1476); s.addr(n, i)
                with inside(s.ns): i["sock"] = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_RAW)
        s.carrier(); s.frr()
    def addr(s, n, i):
        lin = n.replace("/", "-")
        if i["ip"]: sh("ip", "-n", s.ns, "addr", "add", i["ip"], "brd", "+", "dev", lin)
        if s.net.v6:
            for a in i["ip6"]: sh("ip", "-n", s.ns, "addr", "add", a, "dev", lin, "nodad", ok=False)
            if s.cfg.v6: sh("ip", "netns", "exec", s.ns, "sysctl", "-qw", "net.ipv6.conf.all.forwarding=1", ok=False)
    def usable(s, n):
        p = s.ports.get(n.split(".")[0]); return (p.live() if p else True) and s.cfg.ifs[n]["up"]
    def ip_of(s, n): i = s.cfg.ifs.get(n); return str(i["ip"].ip) if i and i["ip"] else None
    # ---------- FRRouting ----------
    def frr(s):
        c = s.cfg; L = ["hostname " + s.name, "ip forwarding"]; lin = lambda p: p.replace("/", "-")
        for n, i in c.ifs.items(): L += [f"interface {lin(n)}", f" bandwidth {max(1, i['bw'] // 1000)}"] + ([" ip ospf passive"] if c.ospf and ((n in c.ospf["passive"]) or (c.ospf["all"] and n not in c.ospf.get("active", ()))) else []) + ["exit"]
        for net, hop, ad in c.static: L.append(f"ip route {net} {lin(hop)} {ad}")
        for net, hop in c.static6 if s.net.v6 else (): L.append(f"ipv6 route {net} {hop}")
        if o := c.ospf: L += ["router ospf"] + ([f" ospf router-id {o['id']}"] if o["id"] else []) + ([f" auto-cost reference-bandwidth {o['ref']}"] if o["ref"] else [" auto-cost reference-bandwidth 100"]) + [" timers throttle spf 50 200 1000"] + [f" network {a} area {b}" for a, b in o["nets"]] + ([" default-information originate"] if o["default"] else []) + ["exit"]
        if b := c.bgp: L += [f"router bgp {b['asn']}", " no bgp ebgp-requires-policy", " no bgp default ipv4-unicast" if 0 else " bgp log-neighbor-changes"] + ([f" bgp router-id {b['id']}"] if b["id"] else []) + [x for a, n in b["nb"] for x in (f" neighbor {a} remote-as {n}", f" neighbor {a} timers 3 9", f" neighbor {a} timers connect 2", f" neighbor {a} advertisement-interval 0")] + [" address-family ipv4 unicast"] + [f"  network {n}" for n in b["nets"]] + [" exit-address-family", "exit"]
        for d in (f"/etc/frr/{s.ns}", f"/var/run/frr/{s.ns}"): os.makedirs(d, exist_ok=True); shutil.chown(d, "frr", "frr")
        conf = f"/etc/frr/{s.ns}/frr.conf"; open(conf, "w").write("\n".join(L) + "\n"); shutil.chown(conf, "frr", "frr")
        for d in ["zebra", "staticd"] + ["ospfd"] * bool(c.ospf) + ["bgpd"] * bool(c.bgp): sh("ip", "netns", "exec", s.ns, f"/usr/lib/frr/{d}", "-d", "-N", s.ns, "-f", "/dev/null", "-A", "127.0.0.1", ok=False); s.daemons.append(d)
        for _ in range(40):
            r = subprocess.run(["vtysh", "-N", s.ns, "-f", conf], capture_output=True, text=True)
            if r.returncode == 0: break
            time.sleep(.1)
        s.frr_log = r.stdout + r.stderr
    def vty(s, cmd): return subprocess.run(["vtysh", "-N", s.ns, "-c", cmd], capture_output=True, text=True).stdout
    def js(s, cmd):
        try: return json.loads(s.vty(cmd + " json") or "{}")
        except ValueError: return {}
    # ---------- frames ----------
    def receive(s, port, f):
        if f[12:14] == b"\x81\0":
            v = struct.unpack("!H", f[14:16])[0] & 4095; n = next((n for n, i in s.cfg.ifs.items() if n.startswith(port.name + ".") and i["tag"] == v and i["up"]), None); f = f[:12] + f[16:]
        else: n = port.name
        if n is None or n not in s.taps: return
        if f[12:14] == b"\x08\0":
            f = s.packet_in(n, f, port)
            if f is None: return
        s.write(n, f)
    def allowed(s, name, k):
        if name not in s.cfg.acl: return True
        for r in s.cfg.acl[name]:
            if match(r, k): r["hits"] += 1; return r["permit"]
        return not s.cfg.acl[name]
    def packet_in(s, n, f, port):
        i = s.cfg.ifs[n]; p = bytearray(f[14:]); k = Pkt(p); a = i["acl"].get("in")
        if a and not s.allowed(a, k): s.net.event(port.link, port.link.other(port), f, f"blocked by {a.upper()}"); return s.refuse(n, f, k, port)
        if k.proto == 17 and k.dp == 67 and s.cfg.pools: s.dhcp(n, f, port); return None
        if i["nat"] == "outside" and s.cfg.nat:
            q = s.nat_in(n, p, k)
            if q: f = f[:14] + bytes(q); p, k = q, Pkt(q)
        if k.proto == 47:
            for t, j in s.cfg.ifs.items():
                if t.startswith("tunnel") and j["dst"] == k.src and k.dst == (s.ip_of(j["src"]) or j["src"]):
                    q = bytearray(p[k.n + 4:struct.unpack("!H", p[2:4])[0]]); s.write(t, bytes(s.clamp(q, j))); return None
        if i["mss"]: f = f[:14] + bytes(s.clamp(bytearray(f[14:]), i))
        return f
    def refuse(s, n, f, k, port):
        me = s.ip_of(n)
        if not me or time.monotonic() - s.icmp < .02 or k.dst.endswith(".255") or k.proto == 1 and k.type != 8 or k.src == "0.0.0.0": return
        s.icmp = time.monotonic(); b = bytearray(struct.pack("!BBHI", 3, 13, 0, 0) + f[14:14 + k.n + 8]); b[2:4] = struct.pack("!H", csum(bytes(b))); s.leave(n, f[6:12] + port.mac + b"\x08\0" + ip4(me, k.src, 1, bytes(b), 255), raw=True)
    def clamp(s, p, i):
        if not i["mss"] or p[0] >> 4 != 4 or p[9] != 6: return p
        n = (p[0] & 15) * 4
        if not p[n + 13] & 2: return p
        o, e = n + 20, n + (p[n + 12] >> 4) * 4
        while o < e and p[o]:
            if p[o] == 1: o += 1; continue
            if p[o] == 2 and struct.unpack("!H", p[o + 2:o + 4])[0] > i["mss"]: p[o + 2:o + 4] = struct.pack("!H", i["mss"]); return fix(p)
            o += p[o + 1]
        return p
    def leave(s, n, f, raw=False):
        """A frame from the routing system of Linux goes out at interface n."""
        i = s.cfg.ifs[n]
        if n.startswith("tunnel"):
            src = s.ip_of(i["src"]) if i["src"] and "." not in i["src"][:3] and not i["src"][0].isdigit() else i["src"]
            if src and i["dst"] and f[0] >> 4 == 4:
                try: i["sock"].sendto(ip4(src, i["dst"], 47, struct.pack("!HH", 0, 0x0800) + bytes(s.clamp(bytearray(f), i)), 255, f[1]), (i["dst"], 0))
                except OSError: pass
            return
        port = s.ports[n.split(".")[0]]
        if not port.link or not i["up"]: return
        cls = None
        if f[12:14] == b"\x08\0":
            p = bytearray(f[14:]); k = Pkt(p)
            if not raw and i["nat"] == "outside" and s.cfg.nat:
                q = s.nat_out(n, p, k)
                if q: p = q; k = Pkt(p); f = f[:14] + bytes(p)
            a = i["acl"].get("out")
            if a and not raw and not s.allowed(a, k): return s.net.event(port.link, port, f, f"blocked by {a.upper()}")
            if i["mss"]: f = f[:14] + bytes(s.clamp(bytearray(f[14:]), i))
            pol = s.cfg.policies.get(i["policy"] or s.cfg.ifs[port.name]["policy"])
            if pol:
                c = next((c for c in pol if c not in ("_cur", "class-default") and any((w == "dscp" and k.tos >> 2 == x) or (w == "acl" and x in s.cfg.acl and s.allowed(x, k)) for w, x in s.cfg.classes[c])), "class-default"); d = pol.get(c) or {}; s.net.stats[(s.name, c)] += 1
                if d.get("dscp") is not None: p = bytearray(f[14:]); p[1] = d["dscp"] << 2; f = f[:14] + bytes(fix(p))
                cls = dict(prio=d.get("priority"), fair=c == "class-default" and "class-default" in pol)
        if i["tag"] is not None: f = f[:12] + struct.pack("!HH", 0x8100, i["tag"]) + f[12:]
        port.link.send(port, f, cls)
    # ---------- NAT ----------
    def nat_out(s, n, p, k):
        me = s.ip_of(n)
        if k.src == me or not me: return None
        for r in s.cfg.nat:
            if r[0] == "static" and {"tcp": 6, "udp": 17}[r[1]] == k.proto and (r[2], r[3]) == (k.src, k.sp): s.rew(p, k, src=(s.ip_of(r[4]) or r[4], r[5])); return p
        r = next((r for r in s.cfg.nat if r[0] == "list" and r[2] == n), None)
        if not r or r[1] not in s.cfg.acl or not s.allowed(r[1], k) or k.proto not in (1, 6, 17): return None
        key = (k.proto, k.src, k.sp)
        if key not in s.nat:
            q = k.sp if not any(x == k.sp for (pr, _, _), (x, _, _) in s.nat.items() if pr == k.proto) else s.nport; s.nport += q == s.nport; s.nat[key] = (q, k.dst, k.dp)
        s.rew(p, k, src=(me, s.nat[key][0])); return p
    def nat_in(s, n, p, k):
        me = s.ip_of(n)
        if k.dst != me: return None
        for r in s.cfg.nat:
            if r[0] == "static" and {"tcp": 6, "udp": 17}[r[1]] == k.proto and (s.ip_of(r[4]) or r[4], r[5]) == (k.dst, k.dp): s.rew(p, k, dst=(r[2], r[3])); return p
        if k.proto == 1 and k.type in (3, 11):          # an error message about a translated packet
            o = k.n + 8; q = Pkt(p[o:])
            for (pr, a, sp), (x, _, _) in s.nat.items():
                if pr == q.proto and x == q.sp: p[16:20] = ipb(a); p[o + 12:o + 16] = ipb(a); w = o + q.n + (4 if pr == 1 else 0); p[w:w + 2] = struct.pack("!H", sp); return fix(p)
            return None
        for (pr, a, sp), (x, _, _) in s.nat.items():
            if pr == k.proto and x == k.dp and not (pr == 1 and k.type != 0): s.rew(p, k, dst=(a, sp)); return p
    def rew(s, p, k, src=None, dst=None):
        for v, o, q in ((src, 12, 0), (dst, 16, 2)):
            if v: p[o:o + 4] = ipb(v[0]); w = k.n + (4 if k.proto == 1 else q); p[w:w + 2] = struct.pack("!H", v[1])
        fix(p)
    # ---------- DHCP server ----------
    def dhcp(s, n, f, port):
        i = s.cfg.ifs[n]; b = f[42:]; o, x = {}, 240; me = s.ip_of(n)
        while x < len(b) and b[x] != 255:
            if b[x] == 0: x += 1; continue
            o[b[x]] = b[x + 2:x + 2 + b[x + 1]]; x += 2 + b[x + 1]
        pool = next((d for d in s.cfg.pools.values() if d["net"] and i["ip"] and i["ip"].ip in d["net"]), None); mac = bytes(b[28:34])
        if not pool or not me: return
        if mac not in s.leases:
            used = {v for v in s.leases.values()} | {int(i["ip"].ip)}; a = next((h for h in map(int, pool["net"].hosts()) if h not in used and not any(u <= h <= v for u, v in s.cfg.excluded)), None)
            if a is None: return
            s.leases[mac] = a
        a = ipb(ipaddress.IPv4Address(s.leases[mac])); kind = 2 if o.get(53) == b"\1" else 5
        op = bytes([53, 1, kind, 54, 4]) + ipb(me) + bytes([51, 4, 0, 1, 81, 128, 1, 4]) + ipb(pool["net"].netmask) + (bytes([3, 4]) + ipb(pool["gw"]) if pool["gw"] else b"") + (bytes([6, 4]) + ipb(pool["dns"]) if pool["dns"] else b"") + b"\xff"
        r = bytes([2, 1, 6, 0]) + b[4:8] + b"\0\0\x80\0" + b"\0" * 4 + a + ipb(me) + b"\0" * 4 + b[28:44] + b"\0" * 192 + b"\x63\x82\x53\x63" + op
        s.leave(n, b"\xff" * 6 + port.mac + b"\x08\0" + bytes(fix(bytearray(ip4(me, "255.255.255.255", 17, struct.pack("!HHHH", 67, 68, 8 + len(r), 0) + r)))), raw=True)


class Net:
    def __init__(s, topo, texts):
        """topo: devices and links of a lab. texts: the configurations {name: text}"""
        s.topo, s.texts = topo, texts; s.dev, s.links, s.fds, s.heap, s.calls, s.n = {}, [], {}, [], collections.deque(), 0; s.events = collections.deque(maxlen=4000); s.eid = 0; s.stats = collections.Counter(); s.ep = select.epoll(); s.v6 = os.path.exists("/proc/sys/net/ipv6"); s.watchers = []; s.run = True; s.started = time.time()
        r, s.wake = os.pipe2(os.O_NONBLOCK); s.wfd = r; s.ep.register(r, select.EPOLLIN)
    def at(s, t, fn, *a): s.n += 1; heapq.heappush(s.heap, (t, s.n, fn, a))
    def call(s, fn, *a):
        """From another thread"""
        s.calls.append((fn, a))
        try: os.write(s.wake, b"x")
        except OSError: pass
    def watch(s, fd, dev, name): s.fds[fd] = (dev, name); s.ep.register(fd, select.EPOLLIN)
    def event(s, link, port, f, drop=None):
        t = f[16:18] if f[12:14] == b"\x81\0" else f[12:14]; o = 18 if f[12:14] == b"\x81\0" else 14; k = None
        if t == b"\x08\0": k = Pkt(f[o:]); name = k.name()
        else: name = {b"\x08\x06": "ARP", b"\x86\xdd": "IPv6"}.get(t, "other")
        s.eid += 1; e = dict(i=s.eid, t=time.monotonic(), l=link.i, d=0 if port is link.a else 1, p=name, drop=drop, tag=struct.unpack("!H", f[14:16])[0] & 4095 if o == 18 else None, src=k.src if k else "", dst=k.dst if k else "", n=len(f)); s.events.append(e)
        for w in list(s.watchers): w(link, port, f, e, k)
    def loop(s):
        while s.run:
            now = time.monotonic()
            while s.heap and s.heap[0][0] <= now: _, _, fn, a = heapq.heappop(s.heap); fn(*a); now = time.monotonic()
            while s.calls: fn, a = s.calls.popleft(); fn(*a)
            for fd, _ in s.ep.poll(max(0, min(.2, s.heap[0][0] - time.monotonic())) if s.heap else .2):
                if fd == s.wfd:
                    try: os.read(fd, 4096)
                    except OSError: pass
                    continue
                d, n = s.fds.get(fd, (None, None))
                if d is None: continue
                for _ in range(16):
                    try: f = os.read(fd, 2048)
                    except OSError: break
                    d.leave(n, f)
    def up(s):
        """Builds everything. Returns the mistakes in the configurations."""
        clean(); err = []
        for n, d in s.topo["devices"].items(): s.dev[n] = {"router": Router, "switch": Switch}[d["kind"]](s, n, d["ports"]) if d["kind"] != "pc" else PC(s, n, d.get("serve", ()), extra=d.get("extra", ()))
        for i, (a, pa, b, pb, *o) in enumerate(s.topo["links"]): l = Link(s, s.dev[a].ports[pa], s.dev[b].ports[pb], **(o[0] if o else {})); l.i = i; s.links.append(l)
        cfg = {}
        for n, d in s.dev.items():
            t = s.texts.get(n, "")
            if d.kind == "pc": cfg[n] = ios.pc(t); err += [(n, *e) for e in cfg[n]["errors"]]
            else: cfg[n] = ios.Config(n, d.kind, list(d.ports)).load(t); err += [(n, *e) for e in cfg[n].errors]
            if d.kind != "pc":
                for p in d.ports.values(): p.up = cfg[n].ifs[p.name]["up"]
        s.thread = threading.Thread(target=s.loop, daemon=True); s.thread.start()
        for n, d in s.dev.items(): d.build(cfg[n])
        for d in s.dev.values():
            d.carrier()
            if d.kind == "pc" and d.cfg["dhcp"]: threading.Thread(target=d.dhcp, daemon=True).start()
        return err
    def cable(s, name, on):
        l = s.link(name); l.on = on
        for p in (l.a, l.b): p.dev.carrier()
    def link(s, name):
        x = {y.lower() for y in name.replace("-", " ").split()}; return next((l for l in s.links if x == {l.a.dev.name.lower(), l.b.dev.name.lower()} or l.name.lower() == name.lower()), None)
    def down(s):
        s.run = False
        try: os.write(s.wake, b"x")
        except OSError: pass
        for d in s.dev.values():
            for k in getattr(d, "stop", ()): k.close()
        if hasattr(s, "thread"): s.thread.join(2)
        for fd in list(s.fds): os.close(fd)
        s.fds.clear(); clean()
    # ---------- tests from inside the network ----------
    def inside(s, dev, fn, *a, **k):
        """fn runs in a thread that lives in the device."""
        out = []
        def go():
            enter(s.dev[dev].ns)
            try: out.append(fn(*a, **k))
            except Exception as e: out.append(e)
        t = threading.Thread(target=go, daemon=True); t.start(); t.join(); r = out[0]
        if isinstance(r, Exception) and not isinstance(r, OSError): raise r
        return r
    def ping(s, dev, dst, count=4, size=32, df=False, ttl=None, wait=1.0, gap=.2, src=None): return s.inside(dev, _ping, dst, count, size, df, ttl, wait, gap, src)
    def trace(s, dev, dst, limit=12):
        r = []
        for t in range(1, limit + 1):
            a = None
            for _ in range(2):
                a = s.ping(dev, dst, 1, 32, ttl=t, wait=1)[0]
                if a.get("from"): break
            r.append(a)
            if a.get("ok") or (a.get("from") and a.get("type") == 3): break
        return r
    def tcp(s, dev, dst, port, wait=1.5, page=False):
        def go():
            k = socket.socket(); k.settimeout(wait)
            try:
                k.connect((dst, port))
                if not page: return True
                k.sendall(f"GET / HTTP/1.1\r\nHost: {dst}\r\n\r\n".encode()); b = b""; t = time.monotonic()
                while x := k.recv(65536): b += x
                return dict(n=len(b), t=time.monotonic() - t, text=b)
            except OSError as e: return False
            finally: k.close()
        return s.inside(dev, go)
    def udp(s, dev, dst, port, wait=1.0):
        def go():
            k = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); k.settimeout(wait)
            try: k.sendto(b"hello", (dst, port)); return k.recv(100) == b"hello"
            except OSError: return False
            finally: k.close()
        return s.inside(dev, go)


def _ping(dst, count, size, df, ttl, wait, gap, src):
    k = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_ICMP); k.setsockopt(socket.IPPROTO_IP, 10, 2 if df else 0); k.setsockopt(socket.IPPROTO_IP, 11, 0); ident = random.randrange(1, 65536); out = []
    if src: k.bind((src, 0))
    if ttl: k.setsockopt(socket.IPPROTO_IP, socket.IP_TTL, ttl)
    for n in range(count):
        b = struct.pack("!BBHHH", 8, 0, 0, ident, n) + (b"abcdefghijklmnopqrstuvw" * (size // 23 + 1))[:size]; b = b[:2] + struct.pack("!H", csum(b)) + b[4:]; t = time.monotonic(); r = dict(ok=False, text="Request timed out.")
        try: k.sendto(b, (dst, 0))
        except OSError as e: out.append(dict(ok=False, local=True, text="Packet needs to be fragmented but DF set." if e.errno == 90 else "Destination net unreachable (no route on this device).")); time.sleep(gap); continue
        while (left := t + wait - time.monotonic()) > 0:
            if not select.select([k], [], [], left)[0]: break
            p, a = k.recvfrom(4096); h = (p[0] & 15) * 4; y, c = p[h], p[h + 1]; ms = (time.monotonic() - t) * 1000
            if y == 0 and struct.unpack("!HH", p[h + 4:h + 8]) == (ident, n): r = dict(ok=True, ms=ms, ttl=p[8], text=f"Reply from {a[0]}: bytes={size} time={ms:.0f}ms TTL={p[8]}", **{"from": a[0]}); break
            if y in (3, 11):
                q = p[h + 8:]; g = (q[0] & 15) * 4
                if len(q) >= g + 8 and q[9] == 1 and struct.unpack("!HH", q[g + 4:g + 8]) == (ident, n):
                    mtu = struct.unpack("!H", p[h + 6:h + 8])[0]; r = dict(ok=False, type=y, code=c, ms=ms, mtu=mtu if (y, c) == (3, 4) else None, text=f"Reply from {a[0]}: " + ("TTL expired in transit." if y == 11 else f"Destination {NET_ERRORS.get(c, 'unreachable')}." + (f" MTU of next hop: {mtu}" if c == 4 else "")), **{"from": a[0]}); break
        out.append(r)
        if n < count - 1: time.sleep(max(0, gap - (time.monotonic() - t)))
    k.close(); return out


def clean():
    for n in [x.split()[0] for x in sh("ip", "netns", "list", ok=False).splitlines() if x.startswith(PRE)]:
        for p in sh("ip", "netns", "pids", n, ok=False).split():
            if int(p) != os.getpid():
                try: os.kill(int(p), 9)
                except OSError: pass
        sh("ip", "netns", "del", n, ok=False)
    for d in ("/etc/frr", "/var/run/frr"):
        if os.path.isdir(d):
            for x in os.listdir(d):
                if x.startswith(PRE): shutil.rmtree(f"{d}/{x}", ignore_errors=True)
