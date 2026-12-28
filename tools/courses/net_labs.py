"""Labs of ECEN 361: live network (tools/labs/net/netlab: FRRouting and Linux namespaces) and Wireshark. Capture files: tools/labs/net/gen_pcaps.py. The page also checks pasted IOS configurations."""
from labkit import *
Z = ziplink("net"); PC = "Tested in the live network with FRRouting 8.4. Not tested in Packet Tracer"; TW = "Tested with tshark 4.2 (Wireshark)"
SETUP = r"""
These labs use a **live network**, and Wireshark.

**The live network** (labs 2, 3, 4, 5, 7, 8 and the project) runs on your own computer. You write the configuration of each device in the language of **Cisco IOS**. Then FRRouting, the routing software that many providers use, speaks real OSPF and BGP, and Linux moves real packets. A page in the browser shows the devices, the moving packets, and a console for each device. You need Ubuntu, or Ubuntu inside Windows with WSL 2:
```
sudo apt install frr python3
cd net_labs/netlab
sudo python3 netlab.py 3
```
The number is the lab. Open the address that the terminal shows. Your configurations are the files in the folder `lab3`, for example `R1.cfg`. Change them in the page or with a text editor.

**The test:** press "Test my network", or type `sudo python3 netlab.py 3 check`. The test sends real traffic through your network, and prints a CODE when everything works.

It needs `sudo`, because only root may build networks. Everything stays inside your computer, and disappears when you type `quit`.

**Cisco Packet Tracer** is also possible for labs 2 to 5, 7 and the project: free with a Cisco Networking Academy account, for Windows and macOS too. The commands are the same, but there the CODE is missing, and I could not test it. Port names can differ between models.

**Wireshark** (labs 1, 5, 6 and 8): free for all computers. The capture files are in the zip. I made them with a script, so everybody has the same numbers. In the live network you can capture each cable yourself.

**On a phone:** you can read and compute, but both tools need a computer.
"""
LIVE = [Z, ("FRRouting", "https://frrouting.org/")]; code = lambda n: f"\nnum :: The CODE of `sudo python3 netlab.py {n} check` :: {dict(((2, 6153), (3, 2874), (4, 7316), (5, 9042), (7, 3581), (8, 1469), (9, 5297)))[n]} :: 0 ::  :: Your network passes all tests. :: Read the first line with FAIL."
PTL = [*LIVE, ("Packet Tracer", "https://www.netacad.com/cisco-packet-tracer")]; WS = [Z, ("Get Wireshark", "https://www.wireshark.org/download.html")]

lab(1, "Follow one web page in Wireshark", tool="Wireshark", time="60 min", tested=TW, links=WS,
goal="Open a capture of one web request, and explain every step: ARP, DNS, TCP, HTTP, a lost segment and a closed port.",
hand=r"""
This is the start of frame 8:
```
00 50 56 9c 7b 1a  3c 07 54 8a e1 f2  08 00
45 00 .. .. .. .. 40 00 80 06 .. ..
c0 a8 0a 25  5d b8 d7 0e  c4 ec 00 50
```
Find on paper: both MAC addresses, the TTL, the protocol, both IP addresses and both ports. Then open frame 8 and compare.""",
steps="""
1. Decode the bytes on paper. The Ethernet header has 14 bytes, and the IP header begins with `45`.
2. Open `web.pcap`. Say in one sentence what each of the first nine frames does.
3. Set the time display to "Seconds since previous displayed packet". How long does the DNS server need?
4. The round-trip time: time from frame 5 (SYN) to frame 6 (SYN, ACK).
5. Look at the TTL of the answers from the web server. Servers start with 64. How many routers are on the way?
6. Right click on frame 8: Follow, TCP Stream. You read the request and the page. What would you see with HTTPS?
7. Filter `tcp.analysis.flags`. One segment is missing. Which frame repeats it, and which two frames tell the server?
8. Look at the last two frames. What does the RST mean?
9. Capture your own traffic for ten seconds, and find a DNS request.""",
checks=r"""
num :: Destination port in frame 8 (`00 50`) :: 80 :: 0 ::  :: 5 · 16. :: Hexadecimal.
num :: Time of the DNS server :: 24.5 :: 2 :: ms :: Frame 4 minus frame 3. :: 26.5 − 2.0.
num :: Round-trip time to the web server :: 48 :: 2 :: ms :: Frame 6 minus frame 5. :: 78 − 30.
num :: Routers between the server and the PC :: 12 :: 0 ::  :: 64 − 52. :: TTL of frame 6.
num :: Frame number of the retransmission :: 23 :: 0 ::  :: It has the same sequence number as the missing one. :: Filter `tcp.analysis.retransmission`.
num :: Data in a full TCP segment :: 1460 :: 0 :: bytes :: 1500 − 20 − 20. :: See the MSS in the SYN.
mc :: Port 8080 answers with RST. What do you know? :: The host is reachable, but no program listens there :: The cable is broken :: A firewall drops everything silently :: DNS is wrong :: No answer at all would mean a filter.
mc :: The page is slow for one user. The capture shows many retransmissions. Where do you look? :: At the line: Wi-Fi, cable, duplex, overload :: At the DNS server :: At the browser color :: At the MAC table :: Lost packets.
""", fixes="""
The times look different :: View, Time Display Format, "Seconds Since Beginning of Capture".
You see no HTTP :: Clear the filter field at the top.
""", sol="1-2 ARP, 3-4 DNS, 5-7 TCP handshake, 8 request, 10-24 data, 23 retransmission, 20 and 22 duplicate ACKs, 25-27 close, 28-29 closed port.", more="Capture a visit to an HTTPS page. What can you still read? (Look for the server name in the Client Hello.)")

lab(2, "Address plan for two offices", tool="Live network (IOS, FRRouting)", time="75 min", tested=PC, links=PTL,
goal="Make a VLSM plan, build it with two routers, and connect the offices with static routes, for IPv4 and IPv6.",
hand=r"""
You get 172.16.40.0/22 for: LAN A 300 hosts, LAN B 120 hosts, LAN C 50 hosts, link R1–R2 2 hosts.
$ 2^9-2&=510\ge300\ \Rightarrow\ /23
$ 2^7-2&=126\ge120\ \Rightarrow\ /25
Write network, mask, first and last host of all four, the largest first. Gateways are always the first host.""",
steps="""
1. Make the plan as a table.
2. Start `sudo python3 netlab.py 2`, and open the page. R1 has LAN A at gi0/0 and LAN B at gi0/1. R2 has LAN C at gi0/0. The link is gi0/2 on both. All cables are red: the ports are off.
3. Give all interfaces their addresses (`ip address`, `no shutdown`), and each PC a line `ip ADDRESS MASK GATEWAY`. Load the files, until all cables are blue.
4. PC in LAN A: ping its gateway, then R2. The second one fails on the way back. Why?
5. Static routes: on R1 one route to LAN C. On R2 **one** summary route for LAN A and LAN B.
6. `show ip route`: which letters do you see? Ping from LAN A to LAN C, and look at the TTL.
7. IPv6: `ipv6 unicast-routing`, networks 2001:db8:40:a::/64, :b::/64, :c::/64 and the link 2001:db8:40:ff::/64. Add static routes, and ping again. (I could not test this IPv6 step in the live network, because my workspace has no IPv6.)
8. Click the cable between R1 and R2: now it is cut. What happens to the static route in the table? Click again to repair it.
9. Press "Test my network".""",
checks=r"""
num :: Prefix length of LAN A :: 23 :: 0 ::  :: 510 hosts. :: 254 is too small for 300.
num :: Third octet of the network of LAN B :: 42 :: 0 ::  :: LAN A takes 172.16.40.0 to 41.255. :: 172.16.42.0/25.
num :: Last octet of the network of LAN C :: 128 :: 0 ::  :: 172.16.42.128/26. :: After the /25.
num :: Last octet of the network of the link :: 192 :: 0 ::  :: 172.16.42.192/30. :: After the /26.
num :: Prefix of the best summary for LAN A and LAN B :: 22 :: 0 ::  :: 172.16.40.0/22 covers both. :: LAN C is directly connected on R2, so its longer prefix wins there.
num :: TTL that the PC in LAN A sees in the answer from LAN C (PCs start with 128) :: 126 :: 0 ::  :: Two routers. :: Each router takes 1.
mc :: The ping from LAN A to R2's link address fails at step 4, although R1 is right. Why? :: R2 has no route back to LAN A :: R1 has no gateway :: The switch is full :: The mask is too short :: Always think about the way back.
""" + code(2), fixes="""
`% 172.16.42.0 overlaps with GigabitEthernet0/0` :: Two subnets share addresses. Check the size of LAN A: /23 ends at 172.16.41.255.
The link lights are red :: `no shutdown` is missing on the router port.
The PC does not reach other networks :: Look at mask and default gateway of the PC.
""", sol="LAN A 172.16.40.0/23, gateway .40.1\nLAN B 172.16.42.0/25, gateway .42.1\nLAN C 172.16.42.128/26, gateway .42.129\nLink 172.16.42.192/30: R1 .193, R2 .194\nR1: ip route 172.16.42.128 255.255.255.192 172.16.42.194\nR2: ip route 172.16.40.0 255.255.252.0 172.16.42.193", more="Give R1 a default route to a third router (the provider). Which route does R2 need then?")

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
lab(3, "Configure VLANs and a router on a stick", tool="Live network (IOS, FRRouting)", time="75 min", tested=PC, links=PTL,
goal="Write the real configuration of a switch and a router. Two groups share one switch, but they talk only over the router.",
hand=r"""
Draw the network: PC1 at fa0/1 (VLAN 10), PC2 at fa0/2 (VLAN 20), and router R1 at gi0/1. Write for each PC: address, mask and gateway.
| VLAN | Name | Network | Gateway
| 10 | STAFF | 192.168.10.0/24 | 192.168.10.1
| 20 | GUEST | 192.168.20.0/24 | 192.168.20.1""",
steps="""
1. Draw the network, and write the addresses of the PCs.
2. Start `sudo python3 netlab.py 3`. The page shows SW1, R1 and two PCs. SW1 uses `gi0/1` for the router.
3. Write the configuration of SW1: two VLANs with names, two access ports, one trunk that allows only 10 and 20.
4. Configure R1: the physical port must be on. Each VLAN needs a subinterface with its tag, then its address.
5. Ping from PC1 to its gateway, then to PC2. The first ping can lose a packet (ARP).
6. Look at `show vlan brief`, `show interfaces trunk` and `show ip route`.
7. Watch one ping from PC1 to PC2 in the picture. On the trunk, each packet shows its VLAN tag. Then type `capture SW1 R1 trunk.pcap` in the terminal, ping again, and look at the tags in Wireshark.
8. Press "Test my network". You can also paste your lines into the box below: this check reads only the text.
9. Remove VLAN 20 from the trunk. What works now, and what does not?""",
code=dict(intro="**Paste your configuration here** between the backticks (from `show running-config`, or as you typed it). The check needs full commands, one for each line. Use the port names `fa0/1`, `fa0/2`, `gi0/1` and `gi0/0`.", start='''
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
""" + code(3), fixes="""
"the trunk allows only VLANs 10 and 20" fails :: Add `switchport trunk allowed vlan 10,20`.
"gi0/0 is on" fails :: Write `no shutdown` under `interface gi0/0`.
The address of the subinterface is refused :: `encapsulation dot1Q 10` must come first.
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


T4 = IOS + r"""
if (typeof R1 !== "string" || typeof R3 !== "string") { test("R1 and R3 are there", false); return; }
for (const [n, s, id, nets, link] of [["R1", R1, "1.1.1.1", ["10.0.12.0", "10.0.13.0", "192.168.1.0"], "gi0/0"], ["R3", R3, "3.3.3.3", ["10.0.13.0", "10.0.34.0", "192.168.3.0"], null]]) {
  const L = norm(s), all = L.join("\n"), i = L.findIndex(x => /^router ospf \d+$/.test(x)); test(n + ": OSPF process", i >= 0, "router ospf 1");
  test(n + ": router-id " + id, L.includes("router-id " + id)); test(n + ": reference bandwidth 10000", L.includes("auto-cost reference-bandwidth 10000"), "the same on all routers");
  const w = nets.map(x => L.some(y => { const m = y.match(/^network (\S+) (\S+) area 0$/); if (!m) return false; const f = a => a.split(".").reduce((p, q) => p * 256 + +q, 0), a = f(m[1]), k = f(m[2]), z = f(x); return Math.floor(a / (k + 1)) === Math.floor(z / (k + 1)); })); test(n + ": the three networks are in area 0", w.every(Boolean), nets.filter((_, j) => !w[j]).join(", ") + (w.every(Boolean) ? "" : " is missing (use a wildcard mask)"));
  test(n + ": no OSPF packets into the LAN", L.some(x => /^passive-interface (gi0\/2|gigabitethernet0\/2)$/.test(x)), "passive-interface gi0/2");
  if (link) { const p = parse(s); test(n + ": gi0/0 is a slow link of 100 Mbit/s", has(p.I["gi0/0"], "bandwidth 100000"), "bandwidth is in kbit/s"); } }
"""
lab(4, "OSPF finds the best way", tool="Live network (IOS, FRRouting)", time="90 min", tested=PC, links=PTL,
goal="Build four routers in a square, let OSPF choose the path by cost, then cut a cable and watch the network repair itself.",
hand=r"""
The square: R1–R2 with 100 Mbit/s. R1–R3, R3–R4 and R4–R2 with 1 Gbit/s. Each router has a LAN with 1 Gbit/s. The reference bandwidth is 10,000 Mbit/s.
$ cost=\frac{10\,000}{bandwidth}
Compute the cost from R1 to the LAN of R4 and to the LAN of R2, for each possible way.""",
steps="""
1. Draw the square, and do the calculation.
2. Start `sudo python3 netlab.py 4`. All addresses are ready. Links: 10.0.12.0/30 (R1 gi0/0 – R2 gi0/0), 10.0.13.0/30 (R1 gi0/1 – R3 gi0/0), 10.0.34.0/30 (R3 gi0/1 – R4 gi0/0), 10.0.24.0/30 (R2 gi0/1 – R4 gi0/1). The LAN of router n is 192.168.n.0/24 at gi0/2, with one PC.
3. On both ends of R1–R2: `bandwidth 100000`. This does not slow the link. It only changes the cost.
4. On each router: `router ospf 1`, `router-id n.n.n.n`, `auto-cost reference-bandwidth 10000`, the `network` lines with area 0, and `passive-interface gi0/2`.
5. `show ip ospf neighbor`: R1 must have two neighbors in the state FULL.
6. `show ip route ospf` on R1. Compare the numbers in brackets with your calculation: [110/cost].
7. `tracert` from the PC of R1 to the PC of R2. How many routers are on the way?
8. On PC1, start `ping -n 60 192.168.3.10`, and click the cable R1–R3 to cut it. How many pings are lost? What is the new cost? Compare: a hello packet comes every 10 s, so why is the repair so fast?
9. Press "Test my network". The box below checks the text of R1 and R3.""",
code=dict(intro="**Paste the configuration of R1 and R3** between the backticks.", start="""
const R1 = `
interface gi0/0
 ip address 10.0.12.1 255.255.255.252
router ospf 1
`;

const R3 = `
router ospf 1
`;
""", test=T4),
checks=r"""
num :: Cost from R1 to the LAN of R4 :: 30 :: 0 ::  :: 10 + 10 + 10 over R3. :: The LAN itself counts too.
num :: Cost from R1 to the LAN of R2 :: 40 :: 0 ::  :: Over R3 and R4: 4 · 10. The direct way costs 110. :: Compare both ways.
num :: Routers that `tracert` shows from PC1 to PC2 :: 4 :: 0 ::  :: R1, R3, R4, R2. :: The long way is cheaper.
num :: Cost from R1 to the LAN of R3 after the link R1–R3 is cut :: 130 :: 0 ::  :: 100 + 10 + 10 + 10. :: Over R2 and R4.
mc :: What does 110 mean in [110/30]? :: The administrative distance of OSPF :: The cost :: The number of routers :: The bandwidth :: Trust in the source of the route.
mc :: One router has the standard reference bandwidth (100 Mbit/s). What happens? :: It computes other costs, and paths can be bad or different in each direction :: OSPF stops :: Nothing :: The neighbors fall away :: All links of 100 Mbit/s and more cost 1.
""" + code(4), fixes="""
No neighbors :: Both ends must be in the same subnet and area, and the ports must be on. A passive interface makes no neighbors.
The network is missing in the table :: The `network` line uses a wildcard mask: 0.0.0.3 for a /30.
The new router-id is not used :: `clear ip ospf process`.
""", sol="""
const R1 = `
interface gi0/0
 bandwidth 100000
 ip address 10.0.12.1 255.255.255.252
 no shutdown
interface gi0/1
 ip address 10.0.13.1 255.255.255.252
 no shutdown
interface gi0/2
 ip address 192.168.1.1 255.255.255.0
 no shutdown
router ospf 1
 router-id 1.1.1.1
 auto-cost reference-bandwidth 10000
 passive-interface gi0/2
 network 10.0.12.0 0.0.0.3 area 0
 network 10.0.13.0 0.0.0.3 area 0
 network 192.168.1.0 0.0.0.255 area 0
`;

const R3 = `
interface gi0/0
 ip address 10.0.13.2 255.255.255.252
 no shutdown
interface gi0/1
 ip address 10.0.34.1 255.255.255.252
 no shutdown
interface gi0/2
 ip address 192.168.3.1 255.255.255.0
 no shutdown
router ospf 1
 router-id 3.3.3.3
 auto-cost reference-bandwidth 10000
 passive-interface gi0/2
 network 10.0.13.0 0.0.0.3 area 0
 network 10.0.34.0 0.0.0.3 area 0
 network 192.168.3.0 0.0.0.255 area 0
`;
""", more="Do the same with EIGRP and named mode, and compare the time without connection after a cut.")

lab(5, "A tunnel over the internet", tool="Live network, Wireshark", time="90 min", tested=PC, links=[*PTL, WS[1]],
goal="Connect two sites over two providers with BGP and a GRE tunnel. Then find in a capture why large packets do not pass.",
hand=r"""
GRE puts a new IP header (20 bytes) and a GRE header (4 bytes) in front of each packet. The link has an MTU of 1500.
$ MTU_{tunnel}&=1500-20-4
$ MSS&=MTU_{tunnel}-20-20
Compute both. How large may the data of a ping be (ICMP header: 8 bytes, IP header: 20 bytes)?""",
steps="""
1. Do the calculation by hand.
2. Start `sudo python3 netlab.py 5`: SITE-A (AS 65001) – ISP1 (AS 100) – ISP2 (AS 200) – SITE-B (AS 65002). Links: 203.0.113.0/30, 192.0.2.0/30, 198.51.100.0/30. LANs: 10.1.0.0/24 and 10.2.0.0/24. The addresses are ready.
3. eBGP between neighbors: `router bgp 65001`, `neighbor 203.0.113.1 remote-as 100`, `network 203.0.113.0 mask 255.255.255.252`. The same idea on all four. Do **not** announce the 10.x networks: they are private.
4. `show ip bgp` on SITE-A: read the AS path to 198.51.100.0/30.
5. Tunnel on both sites: `interface tunnel 0`, `ip address 172.31.0.1 255.255.255.252`, `tunnel source gi0/1`, `tunnel destination 198.51.100.2`. Then `ip tcp adjust-mss` with your result, and a static route for the other LAN over the tunnel.
6. `tracert` from LAN A to LAN B. How many hops do you see? Where are the providers?
7. Open `gre.pcap` in Wireshark. Open frame 1 completely: how many IP headers does it have?
8. Frames 7 to 10: three pings with "do not fragment" and different sizes. Who answers, and which MTU does he tell?
9. The same in your own network: `ping -f -l 1448 10.2.0.10` on PC-A, then 1449. In the terminal, `capture ISP1 ISP2 tunnel.pcap` records the cable between the providers.
10. GRE is not encrypted: read the letters in frame 8. What do you add in a real network?
11. Press "Test my network".""",
checks=r"""
num :: MTU of the tunnel :: 1476 :: 0 :: bytes :: 1500 − 24. :: 20 + 4.
num :: Right TCP MSS for the tunnel :: 1436 :: 0 :: bytes :: 1476 − 40. :: `ip tcp adjust-mss 1436`.
num :: Largest ping data without fragmentation :: 1448 :: 0 :: bytes :: 1476 − 28. :: This is the ping in frame 8.
num :: "MTU of next hop" in frame 7 :: 1476 :: 0 :: bytes :: The router tells it. :: ICMP type 3, code 4.
num :: Hops of `tracert` from LAN A to LAN B over the tunnel :: 3 :: 0 ::  :: SITE-A, SITE-B (tunnel address), PC. :: The providers are hidden.
num :: AS numbers in the path from SITE-A to 198.51.100.0/30 when ISP2 announces it :: 2 :: 0 ::  :: 100 200. :: Your own AS is not in the list.
mc :: Small pings work, but web pages over the tunnel hang. What is the reason? :: ICMP "fragmentation needed" is blocked, so the server never learns the smaller MTU :: DNS :: The AS path is too long :: The TTL :: Repair: adjust-mss.
""" + code(5), fixes="""
The tunnel is "up/down" :: The destination is not reachable. Ping 198.51.100.2 with the source gi0/1 first.
The tunnel goes up and down again and again :: The route to the tunnel destination goes through the tunnel itself. Use only the LAN in the static route.
BGP stays in "Active" :: Wrong AS number or address of the neighbor.
""", sol="SITE-A:\ninterface tunnel 0\n ip address 172.31.0.1 255.255.255.252\n ip tcp adjust-mss 1436\n tunnel source gi0/1\n tunnel destination 198.51.100.2\nip route 10.2.0.0 255.255.255.0 172.31.0.2", more="Add IPsec (crypto map or a tunnel protection profile), and compute the new MTU.")

lab(6, "Wi-Fi survey of a floor", tool="Wireshark, phone app", time="60 min", tested=TW, links=WS,
goal="Read a Wi-Fi capture: networks, channels, levels and security. Find the dangerous access point, and make a better channel plan. Then survey your own place.",
hand=r"""
At your desk, the wanted access point has −67 dBm. Another one on the same channel has −73 dBm.
$ SIR=P_{wanted}-P_{other}
Compute SIR. Is it enough for a video call (25 dB)? And how many channels of 20 MHz do not overlap at 2.4 GHz?""",
steps="""
1. Open `wifi.pcap`. Click a frame, and open "Radiotap Header" and "IEEE 802.11 Beacon". Find channel, signal and SSID.
2. Make columns: right click on "Antenna signal", "SSID" and "Current Channel", then "Apply as Column".
3. Menu Wireless, WLAN Traffic: the list of all networks.
4. Make a table with 8 access points: SSID, BSSID, channel, level, security.
5. Open the tag "RSN Information" of the networks. Which one uses WPA3 (SAE)?
6. One access point uses the name PUP-STAFF, but something is wrong: another maker (first half of the BSSID), no encryption, very strong. What is it?
7. The café uses channel 3. Which channels does it disturb? Where should it go?
8. **At home or at school:** install a Wi-Fi analyzer app on your phone. Walk through five rooms, and note level and channel of your network. Draw them into a floor plan.
9. Write your recommendation: channels, power, and what to do with the false access point.""",
checks=r"""
num :: SIR in the hand example :: 6 :: 0 :: dB :: −67 + 73. :: Far below 25 dB.
num :: Channels without overlap at 2.4 GHz (20 MHz) :: 3 :: 0 ::  :: 1, 6 and 11. :: 5 channels apart.
num :: Access points on channel 6 :: 3 :: 0 ::  :: Two of the school and the false one. :: Sort by channel.
num :: Channel of the network with WPA3 :: 36 :: 0 ::  :: 5 GHz. :: AKM type 8 = SAE.
rng :: Level of the false access point :: -41 :: -37 :: dBm :: About −39 dBm: it is very near. :: BSSID 00:25:9c:77:01:9a.
mc :: Why is this false access point dangerous? :: Phones connect to it by themselves because the name is the same, and it can read everything :: It is too slow :: It uses too much power :: It has no printer :: Evil twin.
mc :: Two access points on channel 1 and 3. Why is this worse than both on channel 1? :: They do not understand each other, so they do not wait and only make noise :: It is better :: Channel 3 is not allowed :: The range is smaller :: On the same channel they share the time.
""", fixes="""
You see only "Malformed" or no 802.11 :: Use a new version of Wireshark.
Your own computer shows no beacons :: Normal Wi-Fi cards hide them. You need monitor mode, or use the phone app.
""", sol="PUP-STAFF .11 ch 1, PUP-STUDENT .12 ch 1, Cafe Free ch 3 open, PUP-STAFF .21 ch 6, PUP-STUDENT .22 ch 6, PUP-STAFF 00:25:9c:77:01:9a ch 6 OPEN (evil twin), printer-setup ch 11 open, PUP-STAFF .31 ch 36 WPA3.", more="Plan the same floor with a free Wi-Fi planner (for example from Ubiquiti or Ekahau's free tools), and compare it with your measured levels.")

T7 = r"""
if (typeof R1 !== "string") { test("R1 is there", false); return; }
const L = R1.toLowerCase().split("\n").map(x => x.trim().replace(/\s+/g, " ")).filter(x => x && x !== "!"), A = {}, B = {}; let cur = null, itf = null;
for (const l of L) { let m; if ((m = l.match(/^ip access-list extended (\S+)$/))) { cur = A[m[1]] = []; itf = null; } else if ((m = l.match(/^interface (\S+)$/))) { itf = m[1].replace("gigabitethernet", "gi"); cur = null; } else if ((m = l.match(/^access-list (\d+) ((permit|deny) .+)$/))) (A[m[1]] = A[m[1]] || []).push(m[2]); else if (itf && (m = l.match(/^ip access-group (\S+) (in|out)$/))) B[itf + " " + m[2]] = m[1]; else if (cur && /^(\d+ )?(permit|deny) /.test(l)) cur.push(l.replace(/^\d+ /, "")); }
const ip = s => s.split(".").reduce((a, b) => a * 256 + +b, 0), P = { www: 80, domain: 53, bootps: 67, bootpc: 68, ssh: 22, telnet: 23, ftp: 21 };
const addr = w => { const a = w.shift(); if (a === "any") return () => true; if (a === "host") { const h = ip(w.shift()); return x => x === h; } const k = ip(w.shift() || "0.0.0.0"), n = ip(a); return x => { for (let i = 31; i >= 0; i--) { const b = 2 ** i, z = v => Math.floor(v / b) % 2; if (!z(k) && z(n) !== z(x)) return false; } return true; }; };
const prt = w => { if (w[0] === "eq") { w.shift(); const p = w.shift(), n = P[p] ?? +p; return x => x === n; } if (w[0] === "range") { w.shift(); const a = +w.shift(), b = +w.shift(); return x => x >= a && x <= b; } return () => true; };
const run = (name, c) => { for (const l of A[name] || []) { const w = l.split(" "), act = w.shift(), pr = w.shift(), s = addr(w), sp = prt(w), d = addr(w), dp = prt(w); if (w[0] === "established") { if (!c.est) continue; } if ((pr === "ip" || pr === c.p) && s(ip(c.s)) && sp(c.sp) && d(ip(c.d)) && dp(c.dp)) return [act === "permit", l]; } return [false, "the hidden deny at the end"]; };
const chk = (dir, name, c, w) => { const l = B[dir]; if (!l || !A[l]) return test(name, false, "no access list is bound to " + dir); const [g, y] = run(l, { sp: 50000, ...c }); test(name + (w ? ": allowed" : ": blocked"), g === w, "decided by: " + y); };
const G = "gi0/0.20 in", S = "gi0/0.10 in"; chk(G, "guest gets an address (DHCP)", { p: "udp", s: "0.0.0.0", sp: 68, d: "255.255.255.255", dp: 67 }, true); chk(G, "guest asks the DNS server", { p: "udp", s: "10.1.20.55", d: "10.1.30.53", dp: 53 }, true); chk(G, "guest opens the school web server with HTTPS", { p: "tcp", s: "10.1.20.55", d: "10.1.30.10", dp: 443 }, true); chk(G, "guest tries SSH to the web server", { p: "tcp", s: "10.1.20.55", d: "10.1.30.10", dp: 22 }, false); chk(G, "guest tries the file server", { p: "tcp", s: "10.1.20.55", d: "10.1.30.20", dp: 445 }, false); chk(G, "guest tries a staff PC", { p: "tcp", s: "10.1.20.55", d: "10.1.10.7", dp: 443 }, false); chk(G, "guest opens a website", { p: "tcp", s: "10.1.20.55", d: "93.184.215.14", dp: 443 }, true); chk(G, "guest opens a website with HTTP", { p: "tcp", s: "10.1.20.55", d: "93.184.215.14", dp: 80 }, true); chk(G, "guest sends mail directly (spam)", { p: "tcp", s: "10.1.20.55", d: "93.184.215.14", dp: 25 }, false); chk(G, "a guest with a false address", { p: "tcp", s: "10.1.10.7", d: "93.184.215.14", dp: 443 }, false);
chk(S, "staff uses the file server", { p: "tcp", s: "10.1.10.7", d: "10.1.30.20", dp: 445 }, true); chk(S, "staff opens a website", { p: "tcp", s: "10.1.10.7", d: "93.184.215.14", dp: 443 }, true); chk(S, "staff tries a guest device", { p: "tcp", s: "10.1.10.7", d: "10.1.20.55", dp: 80 }, false);
"""
lab(7, "Access lists for guests and staff", tool="Live network (IOS, FRRouting)", time="75 min", tested=PC, links=PTL,
goal="Turn the sentences of a security policy into extended access lists, bind them to the right place, and test them with real connections.",
hand=r"""
| Network | Address
| STAFF, gi0/0.10 | 10.1.10.0/24
| GUEST, gi0/0.20 | 10.1.20.0/24
| SERVER, gi0/0.30 | 10.1.30.0/24: web .10, files .20, DNS .53
Write the wildcard mask for a /24, for 10.0.0.0/8, and for one single host.""",
steps="""
1. Start `sudo python3 netlab.py 7`. Switch, servers, internet and DHCP are ready. At the start, a guest may do everything: try `ssh 10.1.30.10` on GUEST.
2. The policy for guests, in this order: DHCP is allowed. DNS only to 10.1.30.53. HTTPS to the web server. Nothing else in 10.0.0.0/8. Websites (80, 443) in the internet. Everything else is blocked.
3. Write it as `ip access-list extended GUEST-IN`. The source is always the guest network, except for DHCP.
4. The policy for staff: not to the guests, everything else is allowed. Only with staff addresses.
5. Bind the lists with `ip access-group … in` to the subinterface where the traffic **comes in**.
6. Test from the devices: `ping`, `web`, `https`, `ssh`. A blocked packet gets a red cross in the picture. Look at the counters with `show access-lists`.
7. Press "Test my network": it opens real connections, and sends one packet with a false address. The box below checks the same rules on paper.
8. Move the last deny line of the guests to the first place, and look again. What happens?""",
code=dict(intro="**Paste your access lists and the interfaces** between the backticks. The page reads the lists as a router does: from top to bottom, the first match wins, and a hidden deny stands at the end.", start="""
const R1 = `
interface gi0/0.20
 encapsulation dot1Q 20
 ip address 10.1.20.1 255.255.255.0
 ip access-group GUEST-IN in
ip access-list extended GUEST-IN
 permit ip any any
`;
""", test=T7),
checks=r"""
mc :: Why does the DHCP line need `any` as the source? :: The guest has no address yet: he sends from 0.0.0.0 :: DHCP uses TCP :: The server is a guest :: The router is slow :: Broadcast.
mc :: The access list has only deny lines. What passes? :: Nothing, because a hidden deny stands at the end :: Everything else :: Only ping :: Only DNS :: Every list needs a permit.
mc :: Where do you put an extended access list? :: Near the source, so that the traffic does not use the network :: Near the target :: On the switch of the server only :: On the loopback :: Standard lists go near the target.
num :: Last part of the wildcard mask of 10.1.20.0/24 :: 255 :: 0 ::  :: 0.0.0.255. :: The opposite of the mask.
mc :: A guest opens a website, and the answers come back. Why does no list block the answers? :: The list looks only at traffic that comes in from the guests :: Answers have no address :: The website is in the list :: TCP has no answers :: Direction "in".
""" + code(7), fixes="""
"no access list is bound" :: Write `ip access-group GUEST-IN in` below `interface gi0/0.20`.
The guest reaches a staff PC :: The permit for websites comes before the deny for 10.0.0.0/8, or it uses `any` too early.
A false address passes :: Use the guest network as the source, not `any`.
""", sol="""
const R1 = `
interface gi0/0.10
 encapsulation dot1Q 10
 ip address 10.1.10.1 255.255.255.0
 ip access-group STAFF-IN in
interface gi0/0.20
 encapsulation dot1Q 20
 ip address 10.1.20.1 255.255.255.0
 ip access-group GUEST-IN in
ip access-list extended GUEST-IN
 permit udp any any eq 67
 permit udp 10.1.20.0 0.0.0.255 host 10.1.30.53 eq 53
 permit tcp 10.1.20.0 0.0.0.255 host 10.1.30.10 eq 443
 deny ip any 10.0.0.0 0.255.255.255
 permit tcp 10.1.20.0 0.0.0.255 any eq 80
 permit tcp 10.1.20.0 0.0.0.255 any eq 443
ip access-list extended STAFF-IN
 permit udp any any eq 67
 deny ip any 10.1.20.0 0.0.0.255
 permit ip 10.1.10.0 0.0.0.255 any
`;
""", more="Give the guests a second web server on port 8443, and a line with `log`. Then let the staff reach it too.")

lab(8, "Why does the call sound bad?", tool="Wireshark, live network", time="90 min", tested=TW + ". Live network tested with FRRouting 8.4", links=[*WS, ("iperf3", "https://iperf.fr/")],
goal="Analyze two phone calls with the VoIP tools of Wireshark: loss, jitter and priority marks. Then repair two real calls on a slow line with QoS, and hear the difference.",
hand=r"""
G.711 sends 160 bytes of voice each 20 ms. Headers: RTP 12, UDP 8, IP 20, Ethernet 14 + 4 bytes.
$ R=\frac{(160+12+8+20+18)\times8}{0.020}
Compute the bit rate of one call in one direction. How many calls fit into 1 Mbit/s?""",
steps="""
1. Do the calculation by hand.
2. Open `voip.pcap`. Wireshark shows only UDP. Right click, "Decode As", UDP port 16384 = RTP, and the same for 16402.
3. Menu Telephony, RTP, RTP Streams. Compare both calls: packets, lost, jitter.
4. Click the bad stream, then "Analyze", and look at the graph. "Play Streams" plays it (here only silence).
5. Good values for voice: loss below 1%, jitter below 30 ms, delay below 150 ms in one direction. Does the bad call pass?
6. Open the IP header of both calls: "Differentiated Services Field". One has EF. What does the other one have?
7. Start `sudo python3 netlab.py 8`, and press "Test my network". Two calls and a large download share a line with 2 Mbit/s. The test writes `lab8/call_PHONE1.wav` and `call_PHONE2.wav`: **listen to them**. The voice is President Kennedy, 1961.
8. Write the QoS in `R2.cfg`: a class map VOICE, a policy map with a priority queue for it (how many kbit/s do two calls need?) and `fair-queue` for the rest, then `service-policy output` at gi0/1. Only one phone marks its packets with EF. For the other one, use an access list with UDP ports 16384 to 16999.
9. Test again, and listen again. Look at `show policy-map` on R2.
10. Measure your own network: `iperf3 -s` on one computer, then `iperf3 -c ADDRESS` and `iperf3 -c ADDRESS -u -b 5M` on the other one. Note the rate, the jitter and the loss, by cable and by Wi-Fi.""",
checks=r"""
num :: Bit rate of one call :: 87.2 :: 1 :: kbit/s :: 218 · 8/0.02. :: 50 packets in a second.
num :: Lost packets of the bad call :: 5.0 :: 4 :: % :: 20 of 400. :: Column "Lost".
rng :: Mean jitter of the bad call :: 7.0 :: 7.9 :: ms :: 7.4 ms. :: RTP Streams, column "Mean Jitter".
num :: DSCP number of the good call :: 46 :: 0 ::  :: EF = Expedited Forwarding. :: 0xb8/4.
num :: UDP port of the bad call :: 16402 :: 0 ::  :: 10.2.0.51. :: It has no mark.
mc :: The priority queue has no limit. What can happen? :: The voice class can take the whole line, and everything else starves :: Nothing :: The calls get worse :: The TTL ends :: LLQ needs a limit.
mc :: The line has 10 Mbit/s and 8 Mbit/s of constant load, no loss. Does QoS help? :: Hardly: QoS works when there is a queue :: Yes, it makes 20 Mbit/s :: Yes, it removes the delay of the cable :: Yes, it repairs Wi-Fi :: No queue, nothing to sort.
""" + code(8), fixes="""
The RTP menu is empty :: "Decode As" first: the capture has no call setup, so Wireshark cannot know that it is RTP.
The call is still bad after your change :: Is the policy at gi0/1 of **R2**, in the direction `output`? The download goes from the server to the PC.
iperf3 cannot connect :: The firewall of the server blocks TCP 5201.
""", sol="ip access-list extended RTP\n permit udp any any range 16384 16999\nclass-map match-any VOICE\n match dscp ef\n match access-group name RTP\npolicy-map WAN-OUT\n class VOICE\n  priority 300\n class class-default\n  fair-queue\ninterface gi0/1\n service-policy output WAN-OUT", more="Make a real call with two softphones and a free SIP server, capture it, and compare it with these numbers.")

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
lab(9, "Final project: the network of a small office", tool="Live network (IOS, FRRouting)", time="5 to 7 hours", tested=PC, links=PTL, project=True, m=8,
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
8. Start `sudo python3 netlab.py 9`. Six devices, a server and the provider wait for your switch and router. The ports: staff fa0/1 and 2, lab 3 and 4, guests 5 and 6, server 7. Give the server its fixed address in `SERVER.cfg` (the second host of its subnet).
9. Test by hand: `ipconfig /renew`, ping to the gateway, guest to server (must fail), all to the internet, `show ip nat translations`. Then press "Test my network". The box below checks the text.
10. Write two pages: plan, drawing, configuration, test table. Include one fault that you made and how you found it.""",
code=dict(intro="**Paste your configuration here.** Full IOS commands, one for each line. Example of a pool: `ip dhcp pool STAFF`, then ` network 10.20.30.0 255.255.255.128` and ` default-router 10.20.30.1`.", start='''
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
""" + code(9), fixes="""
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
if __name__ == "__main__": write("net", SETUP); pack("net")
