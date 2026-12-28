"""What you type at a device: show commands of IOS, and the command line of a PC."""
import ipaddress, re, time
import labs
HELP = dict(router="""show ip route [ospf | bgp | static]   show ip interface brief   show ip ospf neighbor   show ip bgp
show running-config   show access-lists   show ip nat translations   show ip dhcp binding   show policy-map
ping ADDRESS   traceroute ADDRESS""", switch="show vlan brief   show interfaces trunk   show mac address-table   show running-config", pc="""ipconfig   ipconfig /renew   ping ADDRESS   ping -n 10 ADDRESS   ping -f -l 1448 ADDRESS (do not fragment, 1448 bytes)
tracert ADDRESS   web ADDRESS   https ADDRESS   ssh ADDRESS   nslookup ADDRESS   tcp ADDRESS PORT""")
nice = lambda s: re.sub(r"\b(gi|fa)(\d+)-(\d)", r"\1\2/\3", s)


def run(net, dev, cmd):
    d = net.dev.get(dev) or next((x for n, x in net.dev.items() if n.lower() == dev.lower()), None)
    if not d: return f"There is no device {dev}. Devices: {', '.join(net.dev)}"
    c = re.sub(r"\s+", " ", cmd.strip().lower())
    if not c: return ""
    if c in ("?", "help"): return HELP[d.kind]
    try: return {"router": router, "switch": switch, "pc": pc}[d.kind](net, d, c) or "% Invalid input detected. Type ? to see the commands."
    except (ValueError, IndexError): return "% Invalid input detected. Type ? to see the commands."


def address(net, a):
    if a in ("8.8.8.8",) or re.fullmatch(r"\d+(\.\d+){3}", a): return a
    for n in net.dev:
        if n.lower() == a and labs.ip(net, n): return labs.ip(net, n)
    raise ValueError


def ping_text(r):
    if isinstance(r, Exception): return str(r)
    ok = [x for x in r if x.get("ok")]; return "\n".join(x["text"] for x in r) + f"\n\nSent = {len(r)}, Received = {len(ok)}, Lost = {len(r) - len(ok)} ({100 * (len(r) - len(ok)) // len(r)}% loss)" + (f", average {sum(x['ms'] for x in ok) / len(ok):.0f} ms" if ok else "")
def trace_text(net, dev, a):
    r = net.trace(dev, a); who = labs.names(net, [x.get("from", "*") for x in r]); return f"Tracing route to {a}\n" + "\n".join(f"{i:3}  " + (f"{x.get('ms', 0):4.0f} ms  {x['from']:16} {w if w != x['from'] else ''}" if x.get("from") else "   *     " + x["text"]) for i, (x, w) in enumerate(zip(r, who), 1))


def pc(net, d, c):
    w = c.split()
    if w[0] == "ipconfig":
        if w[-1] == "/renew": l = d.dhcp(); return f"IP address {l['ip'].ip}\nMask       {l['ip'].netmask}\nGateway    {l['gw']}\nDNS        {l['dns']}" if l else "The DHCP server does not answer."
        i = d.lease or dict(ip=d.cfg["ip"], gw=d.cfg["gw"], dns=None); return (f"IP address {i['ip'].ip}\nMask       {i['ip'].netmask}\nGateway    {i['gw']}" if i["ip"] else "No address") + "\nMAC        " + ":".join(f"{x:02x}" for x in d.ports["eth0"].mac)
    if w[0] == "ping":
        n, size, df = 4, 32, "-f" in w
        if "-n" in w: n = min(200, int(w[w.index("-n") + 1]))
        if "-l" in w: size = min(8000, int(w[w.index("-l") + 1]))
        return ping_text(net.ping(d.name, address(net, w[-1]), n, size, df))
    if w[0] in ("tracert", "traceroute"): return trace_text(net, d.name, address(net, w[1]))
    port = {"web": 80, "http": 80, "https": 443, "ssh": 22, "mail": 25}.get(w[0])
    if w[0] == "tcp": port = int(w[2])
    if port:
        a = address(net, w[1])
        if w[0] in ("web", "http"): r = net.tcp(d.name, a, 80, 4, page=True); return f"HTTP/1.1 200 OK, {r['n']} bytes in {r['t']*1000:.0f} ms" if isinstance(r, dict) else "No connection."
        return f"Connected to {a} port {port}." if net.tcp(d.name, a, port) is True else f"No connection to {a} port {port}."
    if w[0] == "nslookup": a = address(net, w[1]); return "The DNS server answers." if net.udp(d.name, a, 53) is True else "No answer from the DNS server."


def router(net, d, c):
    w = c.split(); c = c.replace("sh ", "show ", 1) if w[0] == "sh" else c
    if w[0] == "ping": return ping_text(net.ping(d.name, address(net, w[1]), 5, 100))
    if w[0] in ("traceroute", "tracert"): return trace_text(net, d.name, address(net, w[1]))
    if m := re.fullmatch(r"show ip route(?: (ospf|bgp|static|connected))?", c):
        L, R = [], d.js("show ip route"); C = dict(connected="C", ospf="O", static="S", bgp="B", kernel="K")
        for n, x in sorted(R.items(), key=lambda t: ipaddress.ip_network(t[0])):
            for r in x:
                if not r.get("selected") or (m[1] and r["protocol"] != m[1]): continue
                for i, h in enumerate(h for h in r["nexthops"] if h.get("active", True)):
                    L.append(f"{C.get(r['protocol'], '?')}    {n:20}" + (f" is directly connected, {nice(h.get('interfaceName', ''))}" if r["protocol"] == "connected" else f" [{r['distance']}/{r['metric']}] via {h.get('ip', '')}, {r.get('uptime', '')}, {nice(h.get('interfaceName', ''))}"))
                    if r["protocol"] == "connected":
                        a = d.cfg.ifs.get(nice(h.get("interfaceName", "")), {}).get("ip"); a and L.append(f"L    {str(a.ip) + '/32':20} is directly connected, {nice(h['interfaceName'])}")
        return "Codes: C connected, L local, S static, O OSPF, B BGP. In brackets: [administrative distance/cost]\n\n" + "\n".join(L)
    if c == "show ip ospf neighbor":
        L = ["Neighbor ID     State           Address         Interface"]
        for i, x in (d.js(c).get("neighbors") or {}).items(): L += [f"{i:15} {y.get('nbrState', y.get('state', '')):15} {y.get('ifaceAddress', y.get('address', '')):15} {nice(y.get('ifaceName', '').split(':')[0])}" for y in x]
        return "\n".join(L)
    if c in ("show ip bgp", "show ip bgp summary"): return nice(d.vty(c).strip()) or "% BGP not active"
    if c == "show ip interface brief": return "Interface        IP-Address       Status                 Protocol\n" + "\n".join(f"{n:16} {str(i['ip'].ip) if i['ip'] else 'unassigned':16} {'up' if i['up'] else 'administratively down':22} {'up' if d.usable(n) else 'down'}" for n, i in d.cfg.ifs.items())
    if c in ("show running-config", "show run"): return net.texts.get(d.name, "")
    if c in ("show access-lists", "show ip access-lists"): return "\n".join(f"IP access list {n}\n" + "\n".join(f"    {10 * k} {r['text']}" + (f" ({r['hits']} matches)" if r["hits"] else "") for k, r in enumerate(L, 1)) for n, L in d.cfg.acl.items()) or "No access lists"
    if c == "show ip nat translations": return "Pro  Inside global          Inside local           Outside\n" + "\n".join(f"{ {1: 'icmp', 6: 'tcp', 17: 'udp'}[p]:4} {str(d.ip_of(next(r[2] for r in d.cfg.nat if r[0] == 'list'))) + ':' + str(q):22} {a + ':' + str(s):22} {x}:{y}" for (p, a, s), (q, x, y) in list(d.nat.items())[-30:])
    if c == "show ip dhcp binding": return "IP address       Hardware address\n" + "\n".join(f"{str(ipaddress.IPv4Address(a)):16} {':'.join(f'{x:02x}' for x in m)}" for m, a in d.leases.items())
    if c.startswith("show policy-map"): return "\n".join(f"Policy {n}\n" + "\n".join(f"    Class {k}: {net.stats[(d.name, k)]} packets" + (f", priority {v['priority']} kbit/s" if v["priority"] else "") for k, v in p.items() if k != "_cur") for n, p in d.cfg.policies.items()) or "No policies"


def switch(net, d, c):
    s = d.cfg
    if c in ("show vlan", "show vlan brief"): return "VLAN Name                 Ports\n" + "\n".join(f"{v:<4} {n:20} {', '.join(p for p, i in s.ifs.items() if i['mode'] == 'access' and i['vlan'] == v)}" for v, n in sorted(s.vlans.items()))
    if c == "show interfaces trunk": return "Port      Mode     Native   VLANs allowed\n" + "\n".join(f"{p:9} on       {i['native']:<8} {'1-4094' if i['allowed'] is None else ','.join(map(str, sorted(i['allowed'])))}" for p, i in s.ifs.items() if i["mode"] == "trunk")
    if c in ("show mac address-table", "show mac-address-table"): return "Vlan  Mac Address        Ports\n" + "\n".join(f"{v:<5} {':'.join(f'{x:02x}' for x in m)}  {p.name}" for (v, m), p in d.mac.items())
    if c in ("show running-config", "show run"): return net.texts.get(d.name, "")
