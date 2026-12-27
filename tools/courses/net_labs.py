"""Labs of ECEN 361. Code labs run in the page. The configurations of Labs 3 and 9 are checked as text in the page, not in Packet Tracer."""
from labkit import *
P = "In the page"; T = "Tested in the page"; PT = "Checked as text in the page. Not tested in the tool"
SETUP = r"""
**Everything here works in this page.** You write small JavaScript functions or real configuration lines, and the page tests them.

**Packet Tracer (free, needs a Cisco Networking Academy account)** is for Labs 3, 4, 7 and 9: build the same network there and paste your configuration. I did not test the labs in Packet Tracer. Models differ, so a port can have another name (for example `gi0/0/0` in place of `gi0/0`).

**Wireshark (free)** is good for Lab 1: capture your own traffic and compare it.

If JavaScript is new for you: `const a = [1, 2, 3];` is a list, `a.length` its length, `a[0]` its first item, and `return x;` gives the result.
"""
PTL = [("Packet Tracer", "https://www.netacad.com/cisco-packet-tracer"), ("Wireshark", "https://www.wireshark.org/download.html")]
T1 = r"""
if (typeof decode !== "function") { test("decode() is a function", false); return; }
const F1 = "@F1@";
const F2 = "ff ff ff ff ff ff 3c 07 54 8a e1 f2 08 06 00 01 08 00 06 04 00 01 3c 07 54 8a e1 f2 c0 a8 0a 25 00 00 00 00 00 00 c0 a8 0a 01";
const a = decode(F1.split(" ").map(x => parseInt(x, 16))) || {}, chk = (n, k, v, o) => test(n, o[k] === v, "you got " + show(o[k]) + ", expected " + show(v));
chk("destination MAC", "dstMac", "00:50:56:9c:7b:1a", a); chk("source MAC", "srcMac", "3c:07:54:8a:e1:f2", a); chk("type is IPv4 (0x0800)", "type", 0x0800, a);
chk("TTL", "ttl", 64, a); chk("source IP", "srcIp", "192.168.10.37", a); chk("destination IP", "dstIp", "93.184.215.14", a); chk("source port", "srcPort", 50412, a); chk("destination port", "dstPort", 443, a);
const b = decode(F2.split(" ").map(x => parseInt(x, 16))) || {}; chk("second frame: type is ARP (0x0806)", "type", 0x0806, b); test("second frame: no IP fields", b.dstIp === undefined, "ARP has no IPv4 header, you got " + show(b.dstIp));
""".replace("@F1@", "00 50 56 9c 7b 1a 3c 07 54 8a e1 f2 08 00 45 00 00 3c 1c 46 40 00 40 06 @CK@ c0 a8 0a 25 5d b8 d7 0e c4 ec 01 bb 3a 7f 1c 20 00 00 00 00 a0 02 fa f0 00 00 00 00 02 04 05 b4 04 02 08 0a 00 00 00 00 00 00 00 00")
def _ck(h):
    b = bytes.fromhex(h.replace(" ", "")); s = sum(b[i] * 256 + b[i + 1] for i in range(0, 20, 2))
    while s >> 16: s = (s & 65535) + (s >> 16)
    return ~s & 65535
CK = _ck("45 00 00 3c 1c 46 40 00 40 06 00 00 c0 a8 0a 25 5d b8 d7 0e"); T1 = T1.replace("@CK@", f"{CK >> 8:02x} {CK & 255:02x}")
lab(1, "Read a captured frame byte by byte", tool=P, tested=T, links=PTL,
goal="Take the raw bytes of an Ethernet frame apart, as Wireshark does.",
hand=r"""
This is the start of the captured frame:
```
00 50 56 9c 7b 1a  3c 07 54 8a e1 f2  08 00
45 00 00 3c 1c 46 40 00 40 06 .. ..
c0 a8 0a 25  5d b8 d7 0e  c4 ec 01 bb
```
Find with paper: both MAC addresses, the TTL, the protocol, both IP addresses and both ports.""",
steps="""
1. Decode the frame on paper. The Ethernet header has 14 bytes. The IP header begins with `45`.
2. Write `decode(b)`. `b` is a list of numbers, one for each byte.
3. Begin with the MAC addresses and the type.
4. Only for IPv4 (type 0x0800), read the IP header. Its length is 4 times the second hex digit of byte 14.
5. The ports come directly after the IP header.
6. Run the tests. The second frame is an ARP request.
7. Capture a frame with Wireshark on your own PC, and compare the "packet bytes" window.""",
code=dict(intro="`x.toString(16).padStart(2, \"0\")` gives two hex digits. `b.slice(0, 6)` takes the bytes 0 to 5. Two bytes make a number: `b[i] * 256 + b[i + 1]`.", start='''
const hex = x => x.toString(16).padStart(2, "0");
const mac = L => L.map(hex).join(":");

function decode(b) {
  const r = {};
  r.dstMac = mac(b.slice(0, 6));
  // TODO: srcMac, type
  // TODO: only for IPv4: ttl, srcIp, dstIp, srcPort, dstPort
  return r;
}
''', test=T1),
checks=r"""
num :: TTL of the frame :: 64 :: 0 :: :: Byte 22 of the frame is hex 40. :: Byte 8 of the IP header.
num :: Destination port :: 443 :: 0 :: :: Hex 01 BB = 256 + 187. :: The two bytes after the source port.
mc :: The destination IP is on the internet. Whose MAC address is `00:50:56:9c:7b:1a`? :: The default gateway :: The web server :: The DNS server :: Your own PC :: Another network: next hop.
mc :: The TCP flags byte is `02`. What is this packet? :: SYN: a new connection :: ACK :: FIN: the end :: RST :: Bit 1 is SYN.
mc :: The total length of the IP packet is hex `003c`. How many bytes is this? :: 60 :: 3 :: 12 :: 36 :: 3 · 16 + 12.
""", fixes="""
The MAC address has only one digit in some places :: Use `padStart(2, "0")`.
The ports are wrong, but the IP addresses are right :: The IP header has 20 bytes: the ports begin at byte 34.
ARP has IP fields :: Put the IP part inside `if (r.type === 0x0800) { ... }`.
""", sol='''
const hex = x => x.toString(16).padStart(2, "0");
const mac = L => L.map(hex).join(":");

function decode(b) {
  const r = {};
  r.dstMac = mac(b.slice(0, 6));
  r.srcMac = mac(b.slice(6, 12));
  r.type = b[12] * 256 + b[13];
  if (r.type === 0x0800) {
    const ihl = (b[14] & 15) * 4;
    r.ttl = b[14 + 8];
    r.srcIp = b.slice(26, 30).join(".");
    r.dstIp = b.slice(30, 34).join(".");
    const p = 14 + ihl;
    r.srcPort = b[p] * 256 + b[p + 1];
    r.dstPort = b[p + 2] * 256 + b[p + 3];
  }
  return r;
}
''', more="Compute the header checksum yourself: add the ten 16-bit words of the IP header, fold the carry, and invert. The result must be 0 when the header is right.")

T2 = r"""
if (typeof subnet !== "function" || typeof vlsm !== "function") { test("subnet() and vlsm() are functions", false); return; }
const S = [["192.168.10.77", 26, "192.168.10.64", "192.168.10.127", 62], ["172.16.45.200", 20, "172.16.32.0", "172.16.47.255", 4094], ["10.1.1.9", 30, "10.1.1.8", "10.1.1.11", 2], ["200.100.50.130", 25, "200.100.50.128", "200.100.50.255", 126]];
for (const [i, p, n, b, h] of S) { const r = subnet(i, p) || {}; test(`${i}/${p}: network ${n}`, r.network === n, "you got " + show(r.network)); test(`${i}/${p}: broadcast ${b}, ${h} hosts`, r.broadcast === b && r.hosts === h, `you got ${show(r.broadcast)}, ${show(r.hosts)}`); }
const v = vlsm("10.1.1.0", [50, 100, 2, 25]); const w = ["10.1.1.0/25", "10.1.1.128/26", "10.1.1.192/27", "10.1.1.224/30"];
test("VLSM for 50, 100, 2 and 25 hosts (largest first)", Array.isArray(v) && v.length === 4 && v.every((x, i) => x === w[i]), "you got " + show(v) + ", expected " + show(w));
const u = vlsm("172.20.0.0", [500, 126, 127]); test("VLSM for 500, 126 and 127 hosts", Array.isArray(u) && show(u) === show(["172.20.0.0/23", "172.20.2.0/24", "172.20.3.0/25"]), "you got " + show(u));
"""
lab(2, "Write your own subnet calculator", tool=P, time="75 min", tested=T,
goal="Program the subnet rules, then let your program make a complete address plan.",
hand=r"""
Do this one on paper first: 172.16.45.200 /20.
$ \text{block}=256-240=16
Find the network and the broadcast. The third octet is the interesting one.""",
steps="""
1. Solve 172.16.45.200/20 on paper.
2. `toNum` and `toIp` are given. An address is only one number of 32 bits.
3. Write `subnet(ip, p)`. The size is \\(2^{32-p}\\). The network is the address rounded down to a multiple of the size.
4. Write `vlsm(base, needs)`: sort the needs from large to small, find the prefix for each one, and put the blocks one after the other.
5. Run the tests.
6. Use your program for a real task: your school floor with 4 rooms.""",
code=dict(intro="`Math.floor(x)` rounds down, `Math.ceil(x)` up, `Math.log2(x)` is the logarithm. `[...needs].sort((a, b) => b - a)` sorts from large to small.", start='''
const toNum = ip => ip.split(".").reduce((n, x) => n * 256 + Number(x), 0);
const toIp = n => [24, 16, 8, 0].map(s => Math.floor(n / 2 ** s) % 256).join(".");

function subnet(ip, p) {
  const size = 2 ** (32 - p);
  // TODO: network, broadcast, hosts
  return { network: ip, broadcast: ip, hosts: size };
}

function vlsm(base, needs) {
  const plan = [];
  // TODO: largest need first
  return plan;       // for example ["10.1.1.0/25", "10.1.1.128/26"]
}
''', test=T2),
checks=r"""
num :: Usable hosts in a /20 :: 4094 :: 0 :: :: 2¹² − 2. :: 32 − 20 = 12 bits.
num :: Prefix for 127 hosts :: 24 :: 0 :: :: A /25 has only 126 usable addresses. :: 127 + 2 = 129 > 128.
mc :: Why must the largest subnet be first? :: Then each block begins at a multiple of its size, without holes :: The router wants it :: It gets the fastest route :: To save time :: Alignment.
mc :: Your plan ends at 10.1.1.227 of 10.1.1.0/24. What do you do with the rest? :: Keep it as a documented reserve :: Give it to the /30 :: Delete it :: Route it to the internet :: Growth.
""", fixes="""
The network is the address itself :: `Math.floor(n / size) * size` rounds down.
/20 is wrong, but /26 is right :: Do not work with the last octet only. Use the 32-bit number.
126 hosts get a /24 :: Use `Math.ceil(Math.log2(need + 2))`.
""", sol='''
const toNum = ip => ip.split(".").reduce((n, x) => n * 256 + Number(x), 0);
const toIp = n => [24, 16, 8, 0].map(s => Math.floor(n / 2 ** s) % 256).join(".");

function subnet(ip, p) {
  const size = 2 ** (32 - p);
  const net = Math.floor(toNum(ip) / size) * size;
  return { network: toIp(net), broadcast: toIp(net + size - 1), hosts: size - 2 };
}

function vlsm(base, needs) {
  const plan = [];
  let at = toNum(base);
  for (const need of [...needs].sort((a, b) => b - a)) {
    const bits = Math.ceil(Math.log2(need + 2));
    plan.push(toIp(at) + "/" + (32 - bits));
    at += 2 ** bits;
  }
  return plan;
}
''', more="Add a function `sameNet(a, b, p)` that says if two hosts need a router between them.")

IOS = r"""
const norm = s => String(s).toLowerCase().split("\n").map(x => x.replace(/!.*/, "").replace(/\s+/g, " ").trim()).filter(x => x && !/^(enable|configure terminal|conf t|end|exit|write memory|copy run.*)$/.test(x));
const ifn = s => s.replace(/^gigabitethernet ?/, "gi").replace(/^fastethernet ?/, "fa").replace(/^(gi|fa) /, "$1");
const parse = s => { const G = [], I = {}, V = {}, D = {}; let cur = G; for (const l of norm(s)) { let m; if ((m = l.match(/^interface (.+)$/))) { const n = ifn(m[1]); cur = I[n] = I[n] || []; } else if ((m = l.match(/^vlan (\d+)$/))) cur = V[m[1]] = V[m[1]] || []; else if ((m = l.match(/^ip dhcp pool (.+)$/))) cur = D[m[1]] = D[m[1]] || []; else if (/^(hostname|ip route|ip nat inside source|access-list|ip dhcp excluded-address|no ip domain)/.test(l)) { cur = G; G.push(l); } else cur.push(l); } return { G, I, V, D }; };
const has = (L, ...x) => !!L && x.every(y => L.includes(y));
"""
T3 = IOS + r"""
if (typeof SW1 === "undefined" || typeof R1 === "undefined") { test("SW1 and R1 are there", false); return; }
const s = parse(SW1), r = parse(R1);
test("SW1: VLAN 10 has the name STAFF", has(s.V[10], "name staff")); test("SW1: VLAN 20 has the name GUEST", has(s.V[20], "name guest"));
test("SW1: fa0/1 is an access port in VLAN 10", has(s.I["fa0/1"], "switchport mode access", "switchport access vlan 10"), "lines found: " + show(s.I["fa0/1"] || []));
test("SW1: fa0/2 is an access port in VLAN 20", has(s.I["fa0/2"], "switchport mode access", "switchport access vlan 20"), "lines found: " + show(s.I["fa0/2"] || []));
const t = s.I["gi0/1"] || [], al = (t.find(x => x.startsWith("switchport trunk allowed vlan")) || "").replace("switchport trunk allowed vlan ", "").replace(/ /g, "");
test("SW1: gi0/1 is a trunk", has(t, "switchport mode trunk"), "lines found: " + show(t)); test("SW1: the trunk allows only VLANs 10 and 20", al === "10,20" || al === "20,10", "you allow: " + (al || "all"));
test("R1: gi0/0 is on", has(r.I["gi0/0"], "no shutdown"), "a router port is off by default");
for (const v of [10, 20]) { const x = r.I["gi0/0." + v] || []; const e = x.findIndex(l => l === "encapsulation dot1q " + v), i = x.findIndex(l => l === `ip address 192.168.${v}.1 255.255.255.0`); test(`R1: gi0/0.${v} has the tag ${v}`, e >= 0, "lines found: " + show(x)); test(`R1: gi0/0.${v} has 192.168.${v}.1/24, after the tag`, i > e && e >= 0, "lines found: " + show(x)); }
"""
lab(3, "Configure VLANs and a router on a stick", tool="In the page, then Packet Tracer", time="75 min", tested=PT, links=PTL,
goal="Write the real configuration of a switch and a router. Two groups share one switch, but they talk only over the router.",
hand=r"""
Draw the network: PC1 at fa0/1 (VLAN 10), PC2 at fa0/2 (VLAN 20), and router R1 at gi0/1. Write for each PC: address, mask and gateway.
| VLAN | Name | Network | Gateway
| 10 | STAFF | 192.168.10.0/24 | 192.168.10.1
| 20 | GUEST | 192.168.20.0/24 | 192.168.20.1""",
steps="""
1. Draw the network, and write the addresses of the PCs.
2. Finish the configuration of SW1: two VLANs with names, two access ports, one trunk that allows only 10 and 20.
3. Finish R1: the physical port must be on. Each VLAN needs a subinterface with its tag, then its address.
4. Run the checks. They look for complete commands, not for short forms.
5. Build it in Packet Tracer: switch 2960, router 2911, two PCs. Paste your lines in configuration mode.
6. Ping from PC1 to its gateway, then to PC2.
7. Remove VLAN 20 from the trunk. What works now, and what does not?""",
code=dict(intro="Write IOS commands between the backticks. Write full commands, one for each line. Use the port names `fa0/1`, `fa0/2`, `gi0/1` and `gi0/0`.", start='''
const SW1 = `
vlan 10
 name STAFF
interface fa0/1
 switchport mode access
 switchport access vlan 10
`;

const R1 = `
interface gi0/0
 ip address 192.168.10.1 255.255.255.0
`;
''', test=T3),
checks=r"""
mc :: PC1 pings 192.168.20.1, and it works. PC2 does not answer PC1. What do you check? :: The address, gateway and firewall of PC2 :: The router port gi0/0 :: The trunk :: VLAN 10 :: Both gateways are reached, so the router is good.
mc :: You remove VLAN 20 from the trunk. Which ping still works? :: PC1 to 192.168.10.1 :: PC2 to 192.168.20.1 :: PC1 to PC2 :: None :: VLAN 10 is not touched.
num :: A packet goes from PC1 to PC2. How many times does it cross the cable between SW1 and R1? :: 2 :: 0 :: :: Up with tag 10, back with tag 20. :: The router is on a stick.
mc :: The link to the router has 1 Gbit/s. Both VLANs copy large files to each other. What is the limit? :: They share the one link: use a layer 3 switch :: There is no limit :: 2 Gbit/s for each :: The TTL :: The stick is the bottleneck.
""", fixes="""
"the trunk allows only VLANs 10 and 20" fails :: Add `switchport trunk allowed vlan 10,20`.
"gi0/0 is on" fails :: Write `no shutdown` under `interface gi0/0`.
The address of the subinterface is refused in the tool :: `encapsulation dot1Q 10` must come first.
""", sol='''
const SW1 = `
vlan 10
 name STAFF
vlan 20
 name GUEST
interface fa0/1
 switchport mode access
 switchport access vlan 10
interface fa0/2
 switchport mode access
 switchport access vlan 20
interface gi0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20
`;

const R1 = `
interface gi0/0
 no shutdown
interface gi0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
interface gi0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
`;
''', more="Add VLAN 99 for management: give the switch the address 192.168.99.2, and allow SSH only from there.")

T4 = r"""
if (typeof lookup !== "function" || typeof distances !== "function") { test("lookup() and distances() are functions", false); return; }
const RT = [["0.0.0.0/0", "ISP"], ["10.0.0.0/8", "R2"], ["10.1.0.0/16", "R3"], ["10.1.5.0/24", "R4"], ["192.168.1.0/30", "R5"]];
for (const [i, h] of [["10.1.5.9", "R4"], ["10.1.6.9", "R3"], ["10.200.0.1", "R2"], ["8.8.8.8", "ISP"], ["192.168.1.2", "R5"], ["192.168.1.9", "ISP"]]) test(`${i} goes to ${h}`, lookup(RT, i) === h, "you got " + show(lookup(RT, i)));
test("no route gives null", lookup(RT.slice(1), "8.8.8.8") === null, "you got " + show(lookup(RT.slice(1), "8.8.8.8")));
const G = { R1: { R2: 10, R3: 1 }, R2: { R1: 10, R3: 2, R4: 1 }, R3: { R1: 1, R2: 2, R4: 10, R5: 20 }, R4: { R2: 1, R3: 10, R5: 3 }, R5: { R3: 20, R4: 3 } };
const d = distances(G, "R1") || {}, w = { R1: 0, R2: 3, R3: 1, R4: 4, R5: 7 }; for (const k of ["R2", "R3", "R4", "R5"]) test(`R1 to ${k}: cost ${w[k]}`, d[k] === w[k], "you got " + show(d[k]));
const H = { R1: { R2: 10 }, R2: { R1: 10, R4: 1 }, R3: { R4: 10, R5: 20 }, R4: { R2: 1, R3: 10, R5: 3 }, R5: { R3: 20, R4: 3 } }; test("after the link R1-R3 (and R2-R3) fails: R1 to R3 costs 21", (distances(H, "R1") || {}).R3 === 21, "you got " + show((distances(H, "R1") || {}).R3));
"""
lab(4, "Be the router: lookup and shortest path", tool=P, time="75 min", tested=T, links=PTL,
goal="Program the two things that every router does: find the longest prefix, and compute the shortest paths as OSPF does.",
hand=r"""
The network of the test:
```
R1-R2 10   R1-R3 1   R2-R3 2
R2-R4 1    R3-R4 10  R3-R5 20   R4-R5 3
```
Find the cheapest path from R1 to R5 on paper.""",
steps="""
1. Draw the network, and find the path from R1 to R5 with its cost.
2. Write `lookup(table, ip)`. For each route, test if the first bits are equal. Keep the longest prefix.
3. Write `distances(graph, start)` with Dijkstra: take the nearest router that is not finished, and try its links.
4. Run the tests.
5. The last test removes two links. OSPF does the same calculation again in a real network.
6. In Packet Tracer: build three routers in a triangle with OSPF. Look at `show ip route`, then turn off one link.""",
code=dict(intro="A route is `[\"10.1.0.0/16\", \"R3\"]`. The graph is an object: `graph.R1.R2` is the cost from R1 to R2. `Object.keys(graph)` gives all names. `Infinity` is a number too.", start='''
const toNum = ip => ip.split(".").reduce((n, x) => n * 256 + Number(x), 0);

function lookup(table, ip) {
  let best = null, bestLen = -1;
  for (const [prefix, hop] of table) {
    const [net, len] = prefix.split("/");
    // TODO: same network and longer than bestLen?
  }
  return best;
}

function distances(graph, start) {
  const dist = {}, done = {};
  for (const n of Object.keys(graph)) dist[n] = Infinity;
  dist[start] = 0;
  // TODO: Dijkstra
  return dist;
}
''', test=T4),
checks=r"""
num :: Cost of the best path from R1 to R5 :: 7 :: 0 :: :: R1, R3, R2, R4, R5: 1 + 2 + 1 + 3. :: Try the way over R2 and R4.
num :: Cost of the direct-looking path R1, R3, R5 :: 21 :: 0 :: :: 1 + 20. Fewer routers, but three times the cost. :: Add two numbers.
mc :: Why does 10.1.6.9 not go to R4? :: It is not in 10.1.5.0/24 :: R4 is off :: /24 is too long :: The metric is too high :: Third octet 6.
mc :: Both ends of a link must have the same OSPF cost. True? :: No, but different costs can make different ways there and back :: Yes, or no neighbor :: Yes, or a loop :: Only in area 0 :: Cost is set at the outgoing interface.
""", fixes="""
Everything goes to ISP :: Compare `len > bestLen`, and convert `len` to a number.
A /0 route never matches :: The size is 2³². Divide by it: `Math.floor(x / size)` is 0 for all addresses.
The program never ends :: Mark the router as done: `done[u] = true`.
""", sol='''
const toNum = ip => ip.split(".").reduce((n, x) => n * 256 + Number(x), 0);

function lookup(table, ip) {
  let best = null, bestLen = -1;
  for (const [prefix, hop] of table) {
    const [net, l] = prefix.split("/"), len = Number(l), size = 2 ** (32 - len);
    const same = Math.floor(toNum(net) / size) === Math.floor(toNum(ip) / size);
    if (same && len > bestLen) { best = hop; bestLen = len; }
  }
  return best;
}

function distances(graph, start) {
  const dist = {}, done = {};
  for (const n of Object.keys(graph)) dist[n] = Infinity;
  dist[start] = 0;
  while (true) {
    let u = null;
    for (const n of Object.keys(graph)) if (!done[n] && dist[n] < Infinity && (u === null || dist[n] < dist[u])) u = n;
    if (u === null) break;
    done[u] = true;
    for (const [v, cost] of Object.entries(graph[u])) dist[v] = Math.min(dist[v], dist[u] + cost);
  }
  return dist;
}
''', more="Also return the **next hop** for each destination. Then you have a complete routing table.")

T5 = r"""
if (typeof findMtu !== "function" || typeof plan !== "function") { test("findMtu() and plan() are functions", false); return; }
for (const m of [1500, 1476, 1420, 1400, 1337]) { let n = 0; const ping = s => { n++; if (n > 200) throw new Error("too many pings"); return s <= m; }; let r; try { r = findMtu(ping); } catch (e) { r = e.message; } test(`path MTU ${m} is found`, r === m, "you got " + show(r)); test(`  with not more than 12 pings`, n <= 12, n + " pings"); }
const p = plan(1420) || {}; test("tunnel MTU 1420: MSS 1380", p.mss === 1380, "you got " + show(p.mss)); test("tunnel MTU 1420: ping payload 1392", p.pingData === 1392, "you got " + show(p.pingData));
"""
lab(5, "Find the hidden MTU of a tunnel", tool=P, time="45 min", tested=T,
goal="\"Small pings work, but web pages hang.\" Find the largest packet that passes a VPN, with few tests, then compute the right settings.",
hand=r"""
A site-to-site tunnel adds 24 bytes for GRE and 56 bytes for IPsec:
$ MTU=1500-24-56
Then find the MSS and the data size for `ping -f -l`.""",
steps="""
1. Compute the MTU, the MSS and the ping data size by hand.
2. `ping(size)` tells you if an IP packet of this size passes. Trying all sizes is slow.
3. Write `findMtu(ping)` with a **binary search** between 576 and 1500: test the middle, then keep the right half.
4. Write `plan(mtu)`: it returns `{ mss, pingData }`.
5. Run the tests. You may use 12 pings at most.
6. Try it for real: on Windows `ping -f -l 1472 8.8.8.8`, on Linux `ping -M do -s 1472 8.8.8.8`. Go down until it passes.""",
code=dict(intro="`ping(1400)` returns `true` when a packet of 1400 bytes passes.", start='''
function findMtu(ping) {
  let size = 1500;
  while (!ping(size)) size = size - 1;   // TODO: too many pings
  return size;
}

function plan(mtu) {
  // TODO: IP header 20, TCP header 20, ICMP header 8
  return { mss: mtu, pingData: mtu };
}
''', test=T5),
checks=r"""
num :: MTU of the tunnel with GRE and IPsec :: 1420 :: 0 :: bytes :: 1500 − 80. :: Subtract both overheads.
num :: Largest ping data that fits (`-l`) :: 1392 :: 0 :: bytes :: 1420 − 20 − 8. :: IP header and ICMP header.
num :: Tests that a binary search needs for 925 possible sizes :: 10 :: 0 :: :: 2¹⁰ = 1024 is the first power above 925. :: log₂, rounded up.
mc :: Why does TCP not find this MTU by itself in many networks? :: Firewalls drop the ICMP message "fragmentation needed" :: TCP has no size :: The MTU changes every second :: The cable is too long :: Path MTU discovery black hole.
mc :: Which setting on the router repairs web pages for all users? :: `ip tcp adjust-mss 1380` :: `no shutdown` :: A larger TTL :: A static ARP entry :: The router changes the MSS in the SYN.
""", fixes="""
More than 12 pings :: You still go down by 1. Halve the range each time.
The result is 1 too small or too large :: Keep `lo` as a size that passes, and `hi` as one that does not. Stop when hi − lo = 1.
MTU 1500 is not found :: Begin with `hi = 1501`.
""", sol='''
function findMtu(ping) {
  let lo = 576, hi = 1501;      // lo passes, hi does not
  while (hi - lo > 1) {
    const mid = Math.floor((lo + hi) / 2);
    if (ping(mid)) lo = mid; else hi = mid;
  }
  return lo;
}

function plan(mtu) {
  return { mss: mtu - 40, pingData: mtu - 28 };
}
''', more="Write a shell or PowerShell script that does the same with the real ping command.")

T6 = r"""
if (typeof level !== "function" || typeof channels !== "function") { test("level() and channels() are functions", false); return; }
for (const [d, w, v] of [[1, 0, 14 + 3 - 40.2], [10, 0, 14 + 3 - 40.2 - 30], [10, 2, 14 + 3 - 40.2 - 30 - 12], [30, 1, 14 + 3 - 40.2 - 30 * Math.log10(30) - 6]]) test(`${d} m and ${w} walls: ${v.toFixed(1)} dBm`, Math.abs(level(d, w) - v) < .1, "you got " + show(level(d, w)));
const ok = (n, P) => { const c = channels(n, P); return [Array.isArray(c) && c.length === n && c.every(x => [1, 6, 11].includes(x)), Array.isArray(c) && P.every(([a, b]) => c[a] !== c[b]), c]; };
const F = [["a row of 5 access points", 5, [[0, 1], [1, 2], [2, 3], [3, 4]]], ["a triangle", 3, [[0, 1], [1, 2], [0, 2]]], ["a floor with 9 access points", 9, [[0, 1], [1, 2], [0, 3], [1, 3], [1, 4], [2, 4], [2, 5], [3, 4], [4, 5], [3, 6], [4, 6], [4, 7], [5, 7], [5, 8], [6, 7], [7, 8]]], ["a hard one: greedy may fail here", 6, [[0, 3], [1, 3], [1, 4], [2, 4], [2, 5], [0, 5], [3, 4], [4, 5], [3, 5]]]];
for (const [t, n, P] of F) { const [a, b, c] = ok(n, P); test(t + ": only channels 1, 6 and 11", a, "you got " + show(c)); test(t + ": neighbors are different", b, "you got " + show(c)); }
const X = [], Y = []; for (let d = 1; d <= 50; d++) { X.push(d); Y.push(level(d, 1)); } plot({ x: X, y: Y, xl: "meters; line: level in dBm behind one wall" });
"""
lab(6, "Plan the Wi-Fi of a floor", tool=P, time="60 min", tested=T,
goal="Compute the signal in each room, then give every access point a channel, so that no neighbors disturb each other.",
hand=r"""
Use this simple model for 2.4 GHz inside a building:
$ P_r=14+3-40.2-30\log_{10}d-6w
where 14 dBm is the power, 3 dBi the antenna, 40.2 dB the loss at 1 m, and w the number of walls. Compute the level at 10 m behind two walls. Is it good enough for voice?""",
steps="""
1. Compute the level for 10 m and 2 walls by hand.
2. Write `level(d, w)`.
3. Write `channels(n, pairs)`. `pairs` lists the neighbors, for example `[0, 1]`. Return a list with 1, 6 or 11 for each access point.
4. First try the simple way: give each one the first channel that no neighbor has.
5. If the last test fails, try all combinations: for 9 access points, there are only 3⁹ = 19,683.
6. Look at the plot. At which distance do you cross −67 dBm behind one wall?
7. Go through your own building with a phone app that shows dBm. Compare three points with the model.""",
code=dict(intro="`Math.log10(x)` is the logarithm. `pairs.every(([a, b]) => c[a] !== c[b])` is `true` when all neighbors are different.", start='''
function level(d, w) {
  // TODO: 14 dBm + 3 dBi - path loss - walls
  return 14 + 3;
}

function channels(n, pairs) {
  const c = [];
  for (let i = 0; i < n; i++) c.push([1, 6, 11][i % 3]);  // TODO
  return c;
}
''', test=T6),
checks=r"""
num :: Level at 10 m behind two walls :: -65.2 :: 1 :: dBm :: 17 − 40.2 − 30 − 12. Good enough for voice (−67 dBm). :: log₁₀ 10 = 1.
num :: At which distance behind one wall is the level −67 dBm? :: 18.2 :: 4 :: m :: 30·log₁₀ d = 17 − 40.2 − 6 + 67 = 37.8, so d = 10^1.26. :: Solve the formula for d.
mc :: The model says −60 dBm in a full classroom, but the network is slow. What did the model not include? :: The number of users: capacity :: The antenna :: The walls :: The distance :: Airtime is shared.
mc :: Two access points on the same channel hear each other at −60 dBm. What is the better step? :: Lower the power or change a channel :: Raise the power of both :: Use channel 3 for one :: Turn off encryption :: Fewer stations in one airtime.
""", fixes="""
The level is much too low :: Multiply 30 by the logarithm of d, not by d.
"neighbors are different" fails in the last test :: Try all combinations: count from 0 to 3ⁿ − 1 and use the digits in base 3.
""", sol='''
function level(d, w) {
  return 14 + 3 - 40.2 - 30 * Math.log10(d) - 6 * w;
}

function channels(n, pairs) {
  for (let k = 0; k < 3 ** n; k++) {
    const c = [];
    for (let i = 0; i < n; i++) c.push([1, 6, 11][Math.floor(k / 3 ** i) % 3]);
    if (pairs.every(([a, b]) => c[a] !== c[b])) return c;
  }
  return null;
}
''', more="Do the same for 5 GHz with the channels 36, 40, 44 and 48, and with a loss of 46.4 dB at 1 m.")

T7 = r"""
if (typeof RULES === "undefined" || !Array.isArray(RULES)) { test("RULES is a list", false); return; }
const num = i => i.split(".").reduce((n, x) => n * 256 + +x, 0), inn = (i, c) => { if (c === "any") return true; let [n, p] = c.split("/"); p = p === undefined ? 32 : +p; const z = 2 ** (32 - p); return Math.floor(num(i) / z) === Math.floor(num(n) / z); };
const R = []; let bad = ""; for (const l of RULES) { const p = String(l).trim().replace(/\s+/g, " ").split(" "); if (!/^(permit|deny)$/.test(p[0]) || !/^(tcp|udp|ip)$/.test(p[1]) || p.length < 4 || p.length > 5 || [p[2], p[3]].some(x => x !== "any" && !/^\d+\.\d+\.\d+\.\d+(\/\d+)?$/.test(x))) bad = bad || String(l); R.push(p); }
test("every rule can be read", !bad, bad && "problem: " + bad); if (bad) return;
const go = (pr, s, d, q) => { for (const [a, p, x, y, port] of R) if ((p === "ip" || p === pr) && inn(s, x) && inn(d, y) && (!port || +port === q)) return a === "permit"; return false; };
const C = [["staff opens the web server (443)", "tcp", "192.168.10.20", "10.0.0.10", 443, 1], ["staff asks the DNS server", "udp", "192.168.10.20", "10.0.0.53", 53, 1], ["staff opens a website on the internet", "tcp", "192.168.10.20", "93.184.215.14", 443, 1], ["staff must not use SSH to the server", "tcp", "192.168.10.20", "10.0.0.10", 22, 0], ["the admin PC may use SSH to the server", "tcp", "192.168.10.5", "10.0.0.10", 22, 1], ["guests ask the DNS server", "udp", "192.168.20.77", "10.0.0.53", 53, 1], ["guests open a website on the internet", "tcp", "192.168.20.77", "93.184.215.14", 443, 1], ["guests must not reach the web server inside", "tcp", "192.168.20.77", "10.0.0.10", 443, 0], ["guests must not reach staff PCs", "tcp", "192.168.20.77", "192.168.10.20", 445, 0], ["guests must not send mail directly (port 25)", "tcp", "192.168.20.77", "93.184.215.14", 25, 0], ["guests get no ping to the server (ip)", "icmp", "192.168.20.77", "10.0.0.10", 0, 0], ["cameras must not reach the internet", "tcp", "192.168.30.9", "93.184.215.14", 443, 0], ["cameras send video to the recorder (554)", "tcp", "192.168.30.9", "10.0.0.20", 554, 1]];
for (const [t, p, s, d, q, w] of C) { const g = go(p, s, d, q); test(t, g === !!w, g ? "it was permitted" : "it was denied"); }
test("not more than 12 rules", R.length <= 12, R.length + " rules");
"""
lab(7, "Write a firewall rule set", tool=P, time="60 min", tested=T, links=PTL,
goal="Turn the sentences of a security policy into rules. The page sends 13 test connections through your firewall.",
hand=r"""
| Network | Address
| Staff | 192.168.10.0/24, admin PC 192.168.10.5
| Guests | 192.168.20.0/24
| Cameras | 192.168.30.0/24
| Servers | 10.0.0.0/24: web .10, recorder .20, DNS .53
Write the policy as sentences first: who may do what to whom?""",
steps="""
1. Write one sentence for each network.
2. Write the rules as text: action, protocol, source, destination, port. The port is optional.
3. The first rule that matches decides. At the end, everything else is denied.
4. Begin with special rules, then the general ones.
5. Run the tests. Repair the first red line, then run again.
6. Count your rules. Can you do it with fewer?
7. Translate two of your rules into IOS commands with wildcard masks.""",
code=dict(intro="Example: `\"permit tcp 192.168.10.0/24 10.0.0.10 443\"`. Use `any` for all addresses and `ip` for all protocols.", start='''
const RULES = [
  "permit ip 192.168.10.0/24 any",
  "permit ip 192.168.20.0/24 any",
];
''', test=T7),
checks=r"""
mc :: You put `permit tcp 192.168.20.0/24 any 443` **above** `deny ip 192.168.20.0/24 10.0.0.0/24`. What is wrong now? :: Guests reach the internal web server :: Guests lose DNS :: Guests lose the internet :: Nothing :: First match wins.
mc :: Which IOS line is the same as `permit udp 192.168.20.0/24 10.0.0.53 53`? :: `access-list 120 permit udp 192.168.20.0 0.0.0.255 host 10.0.0.53 eq 53` :: `access-list 120 permit udp 192.168.20.0 255.255.255.0 10.0.0.53 53` :: `access-list 20 permit 192.168.20.0` :: `access-list 120 permit tcp any any eq 53` :: Wildcard mask, host and eq.
mc :: Your rules are for a stateful firewall. What about the answers of the web server? :: They pass by themselves, because the connection is known :: You need a rule for each port :: They are dropped :: They need NAT :: State table.
num :: How many addresses does the wildcard 0.0.0.31 cover? :: 32 :: 0 :: :: 2⁵. :: Wildcard + 1.
""", fixes="""
Guests reach the server inside :: The deny for 10.0.0.0/24 must stand before the permit for port 443.
Guests have no DNS :: The permit for 10.0.0.53 must stand before the deny.
Cameras reach the internet :: You wrote `any` as the destination. Give only the recorder.
""", sol='''
const RULES = [
  "permit tcp 192.168.10.5 10.0.0.10 22",
  "permit tcp 192.168.10.0/24 10.0.0.10 443",
  "permit udp 192.168.10.0/24 10.0.0.53 53",
  "deny ip 192.168.10.0/24 10.0.0.0/24",
  "permit tcp 192.168.10.0/24 any 443",
  "permit udp 192.168.20.0/24 10.0.0.53 53",
  "deny ip 192.168.20.0/24 10.0.0.0/8",
  "deny ip 192.168.20.0/24 192.168.0.0/16",
  "permit tcp 192.168.20.0/24 any 443",
  "permit tcp 192.168.30.0/24 10.0.0.20 554",
];
''', more="Add a rule set for traffic that comes **from** the internet: only the web server in the DMZ may be reached, on port 443.")

T8 = r"""
if (typeof makePolicer !== "function" || typeof usage !== "function") { test("makePolicer() and usage() are functions", false); return; }
let p = makePolicer(1000, 3000); if (typeof p !== "function") { test("makePolicer() returns a function", false); return; }
test("a burst of 3000 bytes passes at once", p(0, 1500) === true && p(0, 1500) === true); test("the next packet is dropped", p(0, 1500) === false);
test("after 1 s there are only 1000 tokens: 1500 bytes are dropped", p(1, 1500) === false); test("after 1.5 s, 1500 bytes pass", p(1.5, 1500) === true, "dropped packets must not take tokens");
test("the bucket never holds more than 3000", (() => { const q = makePolicer(1000, 3000); q(0, 100); return q(100, 3000) === true && q(100, 100) === false; })());
const q = makePolicer(125000, 20000); let ok = 0, all = 0; const X = [], Y = []; for (let k = 0; k < 4000; k++) { const t = k * .005; all += 1250; if (q(t, 1250)) ok += 1250; if (k % 100 === 99) { X.push(t); Y.push(ok * 8 / 1e6 / t); } }
test("2 Mbit/s of traffic is cut to about 1 Mbit/s", Math.abs(ok * 8 / 1e6 / 20 - 1) < .05, "average " + show(ok * 8 / 1e6 / 20) + " Mbit/s");
test("use of a link: 75 million bytes in 60 s on 100 Mbit/s is 10%", near(usage(1000, 75001000, 60, 100), 10, 1e-6), "you got " + show(usage(1000, 75001000, 60, 100)));
test("a 32-bit counter that starts again from 0", near(usage(4294000000, 74032704, 60, 100), 10, 1e-6), "you got " + show(usage(4294000000, 74032704, 60, 100)));
plot({ x: X, y: Y, xl: "seconds; line: average rate after the policer in Mbit/s" });
"""
lab(8, "Limit traffic and measure a link", tool=P, time="60 min", tested=T,
goal="Write a token bucket as a router uses it, and compute the use of a link from SNMP counters.",
hand=r"""
A policer allows 1 Mbit/s with a bucket of 20 kB. A user sends at 10 Mbit/s:
$ t=\frac{B}{R-r}=\frac{20000(8)}{(10-1)\times10^6}
Compute how long the first burst passes without loss.""",
steps="""
1. Compute the burst time by hand.
2. `makePolicer(rate, size)` returns a function. `rate` is in **bytes** each second, `size` in bytes. The bucket is full at the start.
3. The returned function gets the time and the packet size: `p(t, bytes)`. First add the new tokens (not more than `size`). Then say `true` and take the tokens, or say `false`.
4. A dropped packet takes no tokens.
5. Write `usage(c1, c2, seconds, mbit)` in percent. The counters count bytes. A 32-bit counter starts again at 4,294,967,296.
6. Run the tests, and look at the plot: the average comes down to 1 Mbit/s.""",
code=dict(intro="A function can return a function: `return (t, bytes) => { ... return true; };`. The variables outside of it keep their values.", start='''
function makePolicer(rate, size) {
  let tokens = size, last = 0;
  return (t, bytes) => {
    // TODO: add tokens for the time since the last call
    // TODO: enough tokens? take them and return true
    return true;
  };
}

function usage(c1, c2, seconds, mbit) {
  // TODO: bytes -> bits, percent, counter that starts again
  return 0;
}
''', test=T8),
checks=r"""
num :: Burst time from the hand calculation :: 17.8 :: 2 :: ms :: 160 000/9 000 000 s. :: Bytes to bits first.
num :: After how many seconds does a 32-bit byte counter start again at a full 1 Gbit/s? :: 34.4 :: 2 :: s :: 4 294 967 296 · 8/10⁹. :: Size of the counter in bits, divided by the rate.
mc :: Your monitoring asks every 5 minutes with 32-bit counters on a 1 Gbit/s link. What is the result? :: Wrong values: the counter may start again several times :: Good values :: No values :: Only errors :: Use 64-bit counters.
mc :: For voice, which one is better at the edge of a slow line? :: Shape the data and give voice a priority queue :: Police the voice :: Drop all large packets :: Raise the TTL :: Voice does not wait, data wait a little.
""", fixes="""
"after 1.5 s" fails :: Take tokens only when the packet passes, but set `last = t` always.
The bucket gets too large :: Use `Math.min(size, tokens + ...)`.
The use is negative :: If `c2 < c1`, add 4294967296 to the difference.
""", sol='''
function makePolicer(rate, size) {
  let tokens = size, last = 0;
  return (t, bytes) => {
    tokens = Math.min(size, tokens + rate * (t - last));
    last = t;
    if (tokens < bytes) return false;
    tokens -= bytes;
    return true;
  };
}

function usage(c1, c2, seconds, mbit) {
  let d = c2 - c1;
  if (d < 0) d += 4294967296;
  return d * 8 / (seconds * mbit * 1e6) * 100;
}
''', more="Change the policer to a shaper: it returns the time when the packet may go, and drops nothing.")

T9 = IOS + r"""
if (typeof SW1 === "undefined" || typeof R1 === "undefined") { test("SW1 and R1 are there", false); return; }
const s = parse(SW1), r = parse(R1), N = [[10, "staff", "10.20.30.1 255.255.255.128", "10.20.30.0 255.255.255.128"], [20, "lab", "10.20.30.129 255.255.255.192", "10.20.30.128 255.255.255.192"], [30, "guest", "10.20.30.193 255.255.255.224", "10.20.30.192 255.255.255.224"], [40, "server", "10.20.30.225 255.255.255.240", "10.20.30.224 255.255.255.240"]];
test("SW1: the four VLANs have their names", N.every(([v, n]) => has(s.V[v], "name " + n)), "found: " + show(Object.keys(s.V)));
const tr = s.I["gi0/1"] || [], al = (tr.find(x => x.startsWith("switchport trunk allowed vlan ")) || "").replace("switchport trunk allowed vlan ", "").replace(/ /g, "").split(",").sort().join(); test("SW1: gi0/1 is a trunk for 10, 20, 30 and 40", has(tr, "switchport mode trunk") && al === "10,20,30,40", "allowed: " + al);
for (const [v, n, a] of N) { const x = r.I["gi0/0." + v] || []; test(`R1: gi0/0.${v} (${n}) has the right tag, address and mask`, has(x, "encapsulation dot1q " + v, "ip address " + a), "lines found: " + show(x)); }
test("R1: gi0/0 and gi0/1 are on", has(r.I["gi0/0"], "no shutdown") && has(r.I["gi0/1"], "no shutdown")); test("R1: gi0/1 has 203.0.113.2/30 and is the NAT outside", has(r.I["gi0/1"], "ip address 203.0.113.2 255.255.255.252", "ip nat outside"), "lines found: " + show(r.I["gi0/1"] || []));
test("R1: default route to 203.0.113.1", r.G.includes("ip route 0.0.0.0 0.0.0.0 203.0.113.1")); test("R1: NAT inside on all four subinterfaces", N.every(([v]) => has(r.I["gi0/0." + v], "ip nat inside")));
const nat = r.G.map(l => l.match(/^ip nat inside source list (\d+) interface (\S+) overload$/)).find(Boolean); test("R1: NAT overload with a list on gi0/1", !!nat && ifn(nat[2]) === "gi0/1", "expected: ip nat inside source list 1 interface gi0/1 overload"); test("R1: this list permits 10.20.30.0/24", !!nat && r.G.includes(`access-list ${nat[1]} permit 10.20.30.0 0.0.0.255`));
test("R1: DHCP pools for staff, lab and guest with network and gateway", N.slice(0, 3).every(([v, n, a, w]) => Object.values(r.D).some(L => has(L, "network " + w, "default-router " + a.split(" ")[0]))), "pools: " + show(Object.keys(r.D))); test("R1: the gateway addresses are excluded from DHCP", N.slice(0, 3).every(([v, n, a]) => r.G.some(l => l.startsWith("ip dhcp excluded-address " + a.split(" ")[0]))));
const g = (r.I["gi0/0.30"] || []).map(l => l.match(/^ip access-group (\d+) in$/)).find(Boolean); test("R1: the guest interface has an access list for incoming traffic", !!g, "expected: ip access-group 130 in");
const num = i => i.split(".").reduce((n, x) => n * 256 + +x, 0), P = { bootps: 67, domain: 53, www: 80 }; const A = r.G.filter(l => g && l.startsWith(`access-list ${g[1]} `)).map(l => { const p = l.split(" ").slice(2), take = () => { const x = p.shift(); if (x === "any") return [0, 0xffffffff]; if (x === "host") return [num(p.shift()), 0]; return [num(x), num(p.shift() || "0.0.0.0")]; }; const a = p.shift(), pr = p.shift(), S = take(), D = take(); return { a, pr, S, D, port: p[0] === "eq" ? P[p[1]] || +p[1] : 0 }; });
const m = (i, [n, w]) => ((num(i) ^ n) & ~w) === 0, go = (pr, a, b, q) => { for (const x of A) if ((x.pr === "ip" || x.pr === pr) && m(a, x.S) && m(b, x.D) && (!x.port || x.port === q)) return x.a === "permit"; return false; };
test("guest list: DHCP requests pass (UDP 67, also to 10.20.30.193)", go("udp", "0.0.0.0", "255.255.255.255", 67) && go("udp", "10.20.30.200", "10.20.30.193", 67)); test("guest list: guests do not reach staff, lab or server", A.length > 0 && !go("tcp", "10.20.30.200", "10.20.30.9", 445) && !go("tcp", "10.20.30.200", "10.20.30.140", 22) && !go("tcp", "10.20.30.200", "10.20.30.230", 443)); test("guest list: guests reach the internet", go("tcp", "10.20.30.200", "93.184.215.14", 443));
"""
lab(9, "Final project: the network of a small office", tool="In the page, then Packet Tracer", time="5 to 7 hours", tested=PT, links=PTL, project=True, m=8,
goal=r"""
Plan and configure a complete office network: one switch, one router, four VLANs, DHCP, NAT and a guest filter.
| VLAN | Name | Hosts | Address
| 10 | STAFF | 100 | from DHCP
| 20 | LAB | 50 | from DHCP
| 30 | GUEST | 25 | from DHCP, internet only
| 40 | SERVER | 10 | fixed
All addresses come from **10.20.30.0/24**. The gateway is always the **first** host of the subnet. The provider gives you 203.0.113.0/30: 203.0.113.1 is his side, 203.0.113.2 is yours (port gi0/1).""",
hand=r"""
Make the VLSM plan, the largest first. For 100 hosts:
$ 2^7-2=126\ge100\ \Rightarrow\ /25
Write network, mask, gateway and range for all four subnets.""",
steps="""
1. Write the address plan as a table.
2. Draw the network with all ports.
3. Switch: four VLANs with names, access ports for each group, and gi0/1 as a trunk for the four VLANs.
4. Router: gi0/0 with four subinterfaces (tag, address, `ip nat inside`), and gi0/1 to the provider (`ip nat outside`).
5. Router: a default route, and NAT overload with an access list.
6. Router: three DHCP pools. Exclude the gateways first.
7. Router: list 130 for the guests. Permit DHCP (UDP 67), deny 10.20.30.0/24, permit the rest. Bind it to the guest interface.
8. Run the checks until all are green.
9. Build it in Packet Tracer with 2 PCs in each VLAN, a server, and a second router as the provider. Test: address from DHCP, ping to the gateway, guest to server (must fail), all to the internet.
10. Write two pages: plan, drawing, configuration, test table. Include one fault that you made and how you found it.""",
code=dict(intro="Full IOS commands, one for each line. Example of a pool: `ip dhcp pool STAFF`, then ` network 10.20.30.0 255.255.255.128` and ` default-router 10.20.30.1`.", start='''
const SW1 = `
vlan 10
 name STAFF
interface gi0/1
 switchport mode trunk
`;

const R1 = `
interface gi0/0
 no shutdown
interface gi0/0.10
 encapsulation dot1Q 10
 ip address 10.20.30.1 255.255.255.128
 ip nat inside
ip dhcp excluded-address 10.20.30.1
ip dhcp pool STAFF
 network 10.20.30.0 255.255.255.128
 default-router 10.20.30.1
 dns-server 8.8.8.8
`;
''', test=T9),
checks=r"""
num :: Prefix of the GUEST subnet (25 hosts) :: 27 :: 0 :: :: 30 usable hosts. :: 2⁵ − 2.
num :: Last octet of the SERVER network address :: 224 :: 0 :: :: 128 + 64 + 32. :: Blocks one after the other: 0, 128, 192, …
num :: How many addresses of 10.20.30.0/24 are still free after the plan? :: 16 :: 0 :: :: 256 − 128 − 64 − 32 − 16. :: Add the four blocks.
mc :: Guests get an address, but a ping to 8.8.8.8 fails. Staff can ping it. What do you check first? :: The last line of list 130 :: The provider :: The DHCP pool of staff :: The trunk for VLAN 10 :: Only guests are affected.
mc :: `show ip nat translations` is empty, although PCs try to open websites. What is likely? :: `ip nat inside` or `ip nat outside` is missing :: The PCs are too fast :: DNS is right :: The VLAN name is wrong :: NAT needs both sides.
""", fixes="""
The guest gets no address :: The list needs `permit udp any any eq 67` before the deny.
Mask errors :: Interfaces and DHCP use the subnet mask. Access lists use the wildcard.
"NAT inside on all four" fails :: Also the server subinterface needs `ip nat inside`.
""", sol='''
const SW1 = `
vlan 10
 name STAFF
vlan 20
 name LAB
vlan 30
 name GUEST
vlan 40
 name SERVER
interface gi0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40
`;

const R1 = `
interface gi0/0
 no shutdown
interface gi0/0.10
 encapsulation dot1Q 10
 ip address 10.20.30.1 255.255.255.128
 ip nat inside
interface gi0/0.20
 encapsulation dot1Q 20
 ip address 10.20.30.129 255.255.255.192
 ip nat inside
interface gi0/0.30
 encapsulation dot1Q 30
 ip address 10.20.30.193 255.255.255.224
 ip nat inside
 ip access-group 130 in
interface gi0/0.40
 encapsulation dot1Q 40
 ip address 10.20.30.225 255.255.255.240
 ip nat inside
interface gi0/1
 ip address 203.0.113.2 255.255.255.252
 ip nat outside
 no shutdown
ip route 0.0.0.0 0.0.0.0 203.0.113.1
access-list 1 permit 10.20.30.0 0.0.0.255
ip nat inside source list 1 interface gi0/1 overload
ip dhcp excluded-address 10.20.30.1
ip dhcp excluded-address 10.20.30.129
ip dhcp excluded-address 10.20.30.193
ip dhcp pool STAFF
 network 10.20.30.0 255.255.255.128
 default-router 10.20.30.1
 dns-server 8.8.8.8
ip dhcp pool LAB
 network 10.20.30.128 255.255.255.192
 default-router 10.20.30.129
 dns-server 8.8.8.8
ip dhcp pool GUEST
 network 10.20.30.192 255.255.255.224
 default-router 10.20.30.193
 dns-server 8.8.8.8
access-list 130 permit udp any any eq 67
access-list 130 deny ip any 10.20.30.0 0.0.0.255
access-list 130 permit ip any any
`;
''', more="Add a second router with OSPF, a VPN to a branch, and SSH for the management from VLAN 40 only.")
if __name__ == "__main__": write("net", SETUP)
