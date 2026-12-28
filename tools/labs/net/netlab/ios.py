"""Reads configurations in the language of Cisco IOS. Only the commands of these labs; everything else gives the error that IOS gives."""
import ipaddress, re
IP = r"(\d+\.\d+\.\d+\.\d+)"


def port(s):
    """Short name of a port: GigabitEthernet0/0.10 -> gi0/0.10"""
    s = s.lower().replace(" ", "")
    m = re.fullmatch(r"(gigabitethernet|gig|gi|g|fastethernet|fa|f|tunnel|tu|vlan)([\d/.]+)", s)
    return ({"g": "gi", "f": "fa", "t": "tunnel", "v": "vlan"}[m[1][0]] + m[2]) if m else None


def prefix(mask): return ipaddress.ip_network(f"0.0.0.0/{mask}").prefixlen
def wild(mask): return ".".join(str(255 - int(x)) for x in mask.split("."))
def num(ip): return int(ipaddress.IPv4Address(ip))


NAMES = dict(www=80, domain=53, bootps=67, bootpc=68, ssh=22, telnet=23, ftp=21, smtp=25, https=443, ntp=123, tftp=69)
DSCP = dict(ef=46, default=0, af41=34, af31=26, af21=18, cs3=24, cs5=40)


def rule(words):
    """permit tcp 10.0.0.0 0.0.0.255 any eq 443 -> dictionary"""
    w = list(words); r = dict(permit=w.pop(0) == "permit", text=" ".join(words), hits=0, est=False, log=False)
    def addr():
        a = w.pop(0)
        if a == "any": return 0, 0xffffffff
        if a == "host": return num(w.pop(0)), 0
        return num(a), num(w.pop(0))
    def ports():
        if w and w[0] in ("eq", "gt", "lt", "range", "neq"):
            k = w.pop(0); v = lambda: (lambda x: NAMES[x] if x in NAMES else int(x))(w.pop(0)); a = v()
            return {"eq": (a, a), "gt": (a + 1, 65535), "lt": (0, a - 1)}.get(k) or (a, v())
    r["proto"] = w.pop(0)
    if r["proto"] not in ("ip", "tcp", "udp", "icmp", "gre", "ospf"): raise ValueError
    r["src"], r["sport"], r["dst"], r["dport"] = addr(), ports(), addr(), ports()
    for x in w:
        if x == "established": r["est"] = True
        elif x == "log": r["log"] = True
        elif r["proto"] == "icmp" and x in ("echo", "echo-reply"): r["icmp"] = 8 if x == "echo" else 0
        else: raise ValueError
    return r


def std(words):
    w = list(words); r = dict(permit=w.pop(0) == "permit", text=" ".join(words), hits=0, est=False, log=False, proto="ip", sport=None, dst=(0, 0xffffffff), dport=None)
    a = w.pop(0) if w else "x"
    r["src"] = (0, 0xffffffff) if a == "any" else (num(w.pop(0)), 0) if a == "host" else (num(a), num(w.pop(0)) if w else 0)
    if w: raise ValueError
    return r


class Config:
    def __init__(s, name, kind, ports):
        s.name, s.kind, s.ports, s.errors = name, kind, ports, []
        s.ifs = {p: s.new(up=kind == "switch") for p in ports}
        s.static, s.static6, s.ospf, s.bgp, s.acl, s.nat, s.pools, s.excluded, s.vlans = [], [], None, None, {}, [], {}, [], {1: "default"}
        s.v6 = False; s.classes, s.policies = {}, {}; s.host = name
    def new(s, up=False): return dict(up=up, ip=None, ip6=[], tag=None, bw=1000000, acl={}, nat=None, mtu=None, mss=None, desc="", mode="access", vlan=1, native=1, allowed=None, policy=None, src=None, dst=None, limit=None)
    def load(s, text):
        """Goes through the lines. Each mistake is kept with its line number; the other lines still count, as on a real device."""
        mode, cur = "global", None
        for n, raw in enumerate(text.splitlines(), 1):
            line = raw.split("!")[0].strip() if raw.strip().startswith("!") or " !" in raw else raw.strip()
            if not line: continue
            low = re.sub(r"\s+", " ", line.lower())
            if low in ("enable", "configure terminal", "conf t", "end", "exit", "write memory", "wr", "copy running-config startup-config"): mode = "global" if low in ("exit", "end") else mode; continue
            done = False
            try:
                if mode != "global": done = getattr(s, "_" + mode)(low, line, cur)
                if not done:
                    r = s._global(low, line)
                    if r: mode, cur = r if isinstance(r, tuple) else ("global", None); done = True
            except (ValueError, IndexError, KeyError) as e:
                s.errors.append((n, line, str(e) if str(e).startswith("%") else "% Invalid input detected")); continue
            if not done: s.errors.append((n, line, "% Invalid input detected"))
        return s
    # ---------- the modes ----------
    def _global(s, l, raw):
        w = l.split()
        if w[0] == "hostname": s.host = raw.split()[1]; return True
        if w[0] == "interface":
            p = port("".join(w[1:]))
            if not p: raise ValueError("% Invalid input detected")
            if p not in s.ifs:
                base = p.split(".")[0]
                if s.kind == "router" and "." in p and base in s.ifs: s.ifs[p] = s.new(up=True)
                elif s.kind == "router" and p.startswith("tunnel"): s.ifs[p] = s.new(up=True)
                elif s.kind == "switch" and p.startswith("vlan"): s.ifs[p] = s.new(up=True)
                else: raise ValueError(f"% {s.name} has no port {p}. Ports: {', '.join(s.ports)}")
            return "if", p
        if s.kind == "switch":
            if m := re.fullmatch(r"vlan (\d+)", l): s.vlans.setdefault(int(m[1]), f"VLAN{int(m[1]):04d}"); return "vlan", int(m[1])
            return False
        if l == "ip routing" or re.match(r"(no ip domain|no ip http|service |line |spanning)", l): return True
        if l == "ipv6 unicast-routing": s.v6 = True; return True
        if m := re.fullmatch(rf"ip route {IP} {IP} (\S+)(?: (\d+))?", l):
            hop = m[3] if re.fullmatch(IP, m[3]) else port(m[3])
            if not hop: raise ValueError
            s.static.append((str(ipaddress.ip_network(f"{m[1]}/{prefix(m[2])}")), hop, m[4] or "")); return True
        if m := re.fullmatch(r"ipv6 route (\S+/\d+) (\S+)", l): s.static6.append((str(ipaddress.ip_network(m[1])), m[2])); return True
        if m := re.fullmatch(r"router ospf (\d+)", l): s.ospf = s.ospf or dict(id=None, ref=None, nets=[], passive=set(), all=False, default=False); return "ospf", None
        if m := re.fullmatch(r"router bgp (\d+)", l): s.bgp = s.bgp or dict(asn=int(m[1]), nb=[], nets=[], id=None); return "bgp", None
        if m := re.fullmatch(r"ip access-list (extended|standard) (\S+)", l): s.acl.setdefault(m[2], []); return "acl", (m[2], m[1])
        if m := re.fullmatch(r"access-list (\d+) ((?:permit|deny) .+)", l): s.acl.setdefault(m[1], []).append((std if int(m[1]) < 100 else rule)(m[2].split())); return True
        if m := re.match(r"access-list \d+ remark|ip access-list resequence", l): return True
        if m := re.fullmatch(r"ip nat inside source list (\S+) interface (\S+) overload", l): s.nat.append(("list", m[1], port(m[2]))); return True
        if m := re.fullmatch(rf"ip nat inside source static (tcp|udp) {IP} (\d+) (?:interface (\S+)|{IP}) (\d+)", l): s.nat.append(("static", m[1], m[2], int(m[3]), port(m[4]) if m[4] else m[5], int(m[6]))); return True
        if m := re.fullmatch(rf"ip dhcp excluded-address {IP}(?: {IP})?", l): s.excluded.append((num(m[1]), num(m[2] or m[1]))); return True
        if m := re.fullmatch(r"ip dhcp pool (\S+)", l): return "pool", s.pools.setdefault(m[1], dict(net=None, gw=None, dns=None))
        if m := re.fullmatch(r"class-map (?:match-any |match-all )?(\S+)", l): return "cmap", s.classes.setdefault(m[1], [])
        if m := re.fullmatch(r"policy-map (\S+)", l): return "pmap", (m[1], s.policies.setdefault(m[1], {}))
        return False
    def _vlan(s, l, raw, v):
        if l.startswith("name "): s.vlans[v] = raw.split(None, 1)[1]; return True
        return l == "state active"
    def _if(s, l, raw, p):
        i = s.ifs[p]; m = None
        if l == "no shutdown" or l == "no shut": i["up"] = True; return True
        if l in ("shutdown", "shut"): i["up"] = False; return True
        if l.startswith("description "): i["desc"] = raw.split(None, 1)[1]; return True
        if m := re.fullmatch(rf"ip address {IP} {IP}", l):
            if "." in p and i["tag"] is None: raise ValueError("% Configuring IP routing on a LAN subinterface is only allowed if that subinterface is already configured as part of an IEEE 802.1Q vLAN.")
            if s.kind == "switch" and not p.startswith("vlan"): raise ValueError("% Invalid input detected (a port of a switch has no address)")
            a = ipaddress.ip_interface(f"{m[1]}/{prefix(m[2])}")
            if a.network.prefixlen < 31 and a.ip in (a.network.network_address, a.network.broadcast_address): raise ValueError(f"% Bad mask /{a.network.prefixlen} for address {a.ip}")
            for q, j in s.ifs.items():
                if q != p and j["ip"] and j["ip"].network.overlaps(a.network): raise ValueError(f"% {a.network.network_address} overlaps with {q}")
            i["ip"] = a; return True
        if s.kind == "switch":
            if l in ("switchport mode access", "switchport mode trunk"): i["mode"] = l.split()[-1]; return True
            if m := re.fullmatch(r"switchport access vlan (\d+)", l): i["vlan"] = int(m[1]); s.vlans.setdefault(int(m[1]), f"VLAN{int(m[1]):04d}"); return True
            if m := re.fullmatch(r"switchport trunk native vlan (\d+)", l): i["native"] = int(m[1]); return True
            if m := re.fullmatch(r"switchport trunk allowed vlan ([\d,\- ]+)", l):
                i["allowed"] = {v for x in m[1].replace(" ", "").split(",") for v in range(int(x.split("-")[0]), int(x.split("-")[-1]) + 1)}; return True
            return l in ("switchport", "spanning-tree portfast", "switchport nonegotiate", "switchport trunk encapsulation dot1q", "mls qos trust dscp")
        if m := re.fullmatch(r"encapsulation dot1q (\d+)( native)?", l):
            if "." not in p: raise ValueError
            i["tag"] = int(m[1]); return True
        if m := re.fullmatch(r"ipv6 address (\S+/\d+)", l): i["ip6"].append(str(ipaddress.ip_interface(m[1]))); return True
        if l == "ipv6 enable" or l in ("duplex auto", "speed auto", "negotiation auto", "no ip address", "ip virtual-reassembly", "keepalive"): return True
        if m := re.fullmatch(r"bandwidth (\d+)", l): i["bw"] = int(m[1]); return True
        if m := re.fullmatch(r"ip access-group (\S+) (in|out)", l): i["acl"][m[2]] = m[1]; return True
        if m := re.fullmatch(r"ip nat (inside|outside)", l): i["nat"] = m[1]; return True
        if m := re.fullmatch(r"ip mtu (\d+)", l): i["mtu"] = int(m[1]); return True
        if m := re.fullmatch(r"ip tcp adjust-mss (\d+)", l): i["mss"] = int(m[1]); return True
        if m := re.fullmatch(r"service-policy output (\S+)", l): i["policy"] = m[1]; return True
        if p.startswith("tunnel"):
            if m := re.fullmatch(r"tunnel source (\S+)", l): i["src"] = m[1] if re.fullmatch(IP, m[1]) else port(m[1]); return True
            if m := re.fullmatch(rf"tunnel destination {IP}", l): i["dst"] = m[1]; return True
            return l == "tunnel mode gre ip"
        return False
    def _ospf(s, l, raw, _):
        o = s.ospf
        if m := re.fullmatch(rf"router-id {IP}", l): o["id"] = m[1]; return True
        if m := re.fullmatch(r"auto-cost reference-bandwidth (\d+)", l): o["ref"] = int(m[1]); return True
        if m := re.fullmatch(rf"network {IP} {IP} area (\d+)", l):
            try: k = prefix(wild(m[2]))
            except ValueError: raise ValueError("% OSPF: Invalid address/mask combination (the network line needs a wildcard mask)")
            o["nets"].append((str(ipaddress.ip_network(f"{m[1]}/{k}", strict=False)), m[3])); return True
        if m := re.fullmatch(r"passive-interface (.+)", l):
            if m[1] == "default": o["all"] = True
            else:
                p = port(m[1])
                if not p: raise ValueError
                o["passive"].add(p)
            return True
        if m := re.fullmatch(r"no passive-interface (.+)", l): o["passive"].discard(port(m[1])); o.setdefault("active", set()).add(port(m[1])); return True
        if l == "default-information originate": o["default"] = True; return True
        return l == "log-adjacency-changes"
    def _bgp(s, l, raw, _):
        if m := re.fullmatch(rf"neighbor {IP} remote-as (\d+)", l): s.bgp["nb"].append((m[1], int(m[2]))); return True
        if m := re.fullmatch(rf"network {IP}(?: mask {IP})?", l): s.bgp["nets"].append(str(ipaddress.ip_network(f"{m[1]}/{prefix(m[2]) if m[2] else 24}"))); return True
        if m := re.fullmatch(rf"bgp router-id {IP}", l): s.bgp["id"] = m[1]; return True
        return l in ("bgp log-neighbor-changes", "no synchronization", "no auto-summary")
    def _acl(s, l, raw, cur):
        w = l.split()
        if w[0].isdigit(): w = w[1:]
        if w[0] == "remark": return True
        if w[0] not in ("permit", "deny"): return False
        s.acl[cur[0]].append((rule if cur[1] == "extended" else std)(w)); return True
    def _pool(s, l, raw, d):
        if m := re.fullmatch(rf"network {IP} (?:{IP}|/(\d+))", l): d["net"] = ipaddress.ip_network(f"{m[1]}/{m[3] or prefix(m[2])}"); return True
        if m := re.fullmatch(rf"default-router {IP}", l): d["gw"] = m[1]; return True
        if m := re.fullmatch(rf"dns-server {IP}.*", l): d["dns"] = m[1]; return True
        return bool(re.match(r"(lease|domain-name) ", l))
    def _cmap(s, l, raw, c):
        if m := re.fullmatch(r"match (?:ip )?dscp (\S+)", l): c.append(("dscp", DSCP[m[1]] if m[1] in DSCP else int(m[1]))); return True
        if m := re.fullmatch(r"match access-group (?:name )?(\S+)", l): c.append(("acl", m[1])); return True
        return False
    def _pmap(s, l, raw, cur):
        name, d = cur
        if m := re.fullmatch(r"class (\S+)", l):
            if m[1] != "class-default" and m[1] not in s.classes: raise ValueError(f"% class map {m[1]} not configured")
            d["_cur"] = m[1]; d[m[1]] = dict(priority=None, bw=None, dscp=None); return True
        c = d.get(d.get("_cur"))
        if c is None: return False
        if m := re.fullmatch(r"priority (\d+)", l): c["priority"] = int(m[1]); return True
        if m := re.fullmatch(r"bandwidth (\d+)", l): c["bw"] = int(m[1]); return True
        if m := re.fullmatch(r"set (?:ip )?dscp (\S+)", l): c["dscp"] = DSCP[m[1]] if m[1] in DSCP else int(m[1]); return True
        return l == "fair-queue"


def pc(text):
    """A PC: ip ADDRESS MASK GATEWAY, or: ip dhcp"""
    r = dict(dhcp=False, ip=None, gw=None, ip6=None, gw6=None, errors=[])
    for n, l in enumerate(text.splitlines(), 1):
        w = l.split("!")[0].split()
        if not w: continue
        try:
            if w == ["ip", "dhcp"]: r["dhcp"] = True
            elif w[0] == "ip": r["ip"] = ipaddress.ip_interface(f"{w[1]}/{prefix(w[2])}"); r["gw"] = w[3] if len(w) > 3 else None
            elif w[0] == "ipv6": r["ip6"] = ipaddress.ip_interface(w[1]); r["gw6"] = w[2] if len(w) > 2 else None
            else: raise ValueError
        except (ValueError, IndexError): r["errors"].append((n, l.strip(), "% Invalid input detected (use: ip ADDRESS MASK GATEWAY)"))
    return r
