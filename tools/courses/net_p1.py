from net_core import *

c.module(1, "Network architecture review: OSI and TCP/IP", "Layers and packets", "RFC 791, 793, 894, 1122", r"""
Say which layer and which device does which job
Follow a packet through switches and routers
Read the headers of a frame
Compute delay, throughput and overhead
""", r"""
Transmission delay :: t_{tx}=\frac{L}{R}
Propagation delay :: t_p=\frac{d}{v}
Total delay for one link :: t=t_{tx}+t_p+t_{queue}+t_{proc}
Bandwidth-delay product :: BDP=R\times RTT
Throughput with a window :: \text{throughput}\le\frac{W}{RTT}
Efficiency of a frame :: \eta=\frac{\text{payload}}{\text{payload}+\text{overhead}}\times100
Largest TCP segment :: MSS=MTU-20-20
IPv4 header length :: \text{bytes}=4\times IHL
""", r"""
# 1.1 The layers
| OSI | TCP/IP | Unit | Address | Device or example
| 7, 6, 5 | Application | data | name, URL | HTTP, DNS, TLS
| 4 Transport | Transport | segment | **port** | TCP, UDP, firewall
| 3 Network | Internet | packet | **IP address** | router
| 2 Data link | Link | frame | **MAC address** | switch
| 1 Physical | Link | bits | none | cable, fiber, radio
!encap | Each layer adds its own header. | 540
**Work from the bottom up when you repair:** link light, IP address, gateway, name, application.

# 1.2 What changes on the way
A PC sends to another network. The PC sees that the destination is not in its own subnet, so it sends the frame to the MAC address of the **default gateway**.
!hop | The MAC addresses change at each router. The IP addresses stay. | 540
| | Changes at each router? | Changes with NAT?
| MAC addresses | yes | yes
| TTL | yes, minus 1 | yes, minus 1
| IP addresses | no | yes, the private one
| Ports | no | often the source port
**ARP** finds the MAC address for an IP address in the same subnet. It is a broadcast: "Who has 192.168.1.1?"

# 1.3 Headers
| Header | Size | Important fields
| Ethernet | 14 bytes + 4 FCS | destination MAC, source MAC, type (`0800` IPv4, `0806` ARP, `86DD` IPv6)
| IPv4 | 20 bytes or more | TTL, protocol (1 ICMP, 6 TCP, 17 UDP), source, destination
| TCP | 20 bytes or more | ports, sequence, ACK, flags, window
| UDP | 8 bytes | ports, length
@IPv4 header length
where: IHL = the second hex digit of the header, usually 5
@Largest TCP segment
With an MTU of 1500, the MSS is 1460 bytes.
@Efficiency of a frame

# 1.4 TCP and UDP
| TCP | UDP
| connection: SYN, SYN-ACK, ACK | no connection
| repeats lost data | no repeat
| web, mail, files | voice, DNS, games
Known ports: 22 SSH, 53 DNS, 67 and 68 DHCP, 80 HTTP, 123 NTP, 161 SNMP, 443 HTTPS.
A **SYN without an answer** means: no path, or a firewall drops it. A **RST** means: the host is there, but nobody listens on this port.

# 1.5 Delay and throughput
@Transmission delay
where: L = bits of the packet ; R = bit rate of the link
@Propagation delay
where: d = distance ; v = speed, about 2 × 10⁸ m/s in fiber
@Total delay for one link
@Bandwidth-delay product
@Throughput with a window
where: W = window size ; RTT = round-trip time
ex: window 64 KB, RTT 200 ms, link 1 Gbit/s
$ \frac{65536(8)}{0.2}&=2.62\ \mathrm{Mbit/s}
ans: only 2.6 Mbit/s, on a 1 Gbit/s link. TCP needs **window scaling**.

# 1.6 First commands
| Command | Question
| `ipconfig`, `ip addr` | What is my address?
| `ping` | Does the host answer?
| `tracert`, `traceroute` | Which routers are on the path?
| `nslookup`, `dig` | Is DNS right?
| `arp -a` | Which MAC addresses do I know?
| `netstat`, `ss` | Which ports are open?

tip: Do it like this
- Same subnet: ARP for the host. Other subnet: ARP for the gateway.
- Convert bytes to bits first.
- Ping by address, then by name. The difference shows a DNS problem.

trap:
- "Ping fails, so the server is down." A firewall may block ICMP.
- MB/s mixed with Mbit/s.
- A wrong subnet mask: near hosts work, others do not.
""", r"""
You can ping 8.8.8.8, but websites do not open by name. What is wrong? :: DNS :: The cable :: The default gateway :: The MAC address :: The path is good, the name is not found.
You can ping hosts in your own subnet but nothing else. What do you check first? :: The default gateway :: The DNS server :: The web browser :: The cable :: Other networks need the gateway.
A PC has the address 169.254.12.7. What does this mean? :: It got no answer from a DHCP server :: It is a public server :: It uses IPv6 :: It is a router :: Automatic private address.
Which address in the frame does a PC use for a server in another country? :: The MAC address of the default gateway :: The MAC address of the server :: The MAC address of the DNS server :: The broadcast MAC :: Only the next hop.
Which fields does a router change in each packet (without NAT)? :: The MAC addresses and the TTL :: The IP addresses :: The TCP ports :: The payload :: New frame for each link.
What does a switch look at to forward a frame? :: The destination MAC address :: The destination IP address :: The TCP port :: The TTL :: Layer 2.
What does a switch do with a frame to an unknown MAC address? :: It sends it to all other ports :: It drops it :: It sends it to the router only :: It asks with ARP :: Flooding.
Which layer uses port numbers? :: Transport :: Network :: Data link :: Physical :: TCP and UDP.
A capture shows SYN, SYN, SYN and no answer. What is likely? :: A firewall drops the packets, or the host is off :: The port is closed, and the host answers :: The connection is open :: DNS is wrong :: No SYN-ACK and no RST.
A capture shows SYN and then RST. What does it mean? :: The host is on, but no service listens on this port :: The cable is broken :: The password is wrong :: The host is off :: Connection refused.
Which order starts a TCP connection? :: SYN, SYN-ACK, ACK :: SYN, ACK, FIN :: ACK, SYN, SYN-ACK :: SYN, RST, ACK :: Three-way handshake.
Which protocol do you choose for live voice? :: UDP :: TCP :: ARP :: FTP :: Late data are useless.
What does the traceroute command use? :: TTL values that grow by one :: Large pings :: DNS records :: MAC tables :: Each router answers "time exceeded".
What does the FCS at the end of the frame do? :: Finds bit errors :: Repairs bit errors :: Encrypts :: Gives the length :: CRC.
Many CRC errors are counted at a switch port. What do you change first? :: The cable :: The IP address :: The VLAN :: The DNS :: Physical problem.
One side is set to full duplex and the other side to half. What do you see? :: A slow link with late collisions :: No link light :: Double speed :: Wrong DNS :: Duplex mismatch.
Which port does HTTPS use? :: 443 :: 80 :: 53 :: 22 :: TLS.
Which port does SSH use? :: 22 :: 23 :: 25 :: 443 :: 23 is Telnet, not encrypted.
What does the type field `0806` in a frame mean? :: ARP :: IPv4 :: IPv6 :: VLAN tag :: 0800 is IPv4.
The first byte of an IPv4 header is `45`. How long is the header? :: 20 bytes :: 45 bytes :: 24 bytes :: 40 bytes :: 5 · 4.
A file copy over a satellite is slow, although the link is not full. Why? :: The window is smaller than the bandwidth-delay product :: The TTL is too small :: The MAC table is full :: UDP is used :: TCP waits for ACKs.
Which device splits broadcast domains? :: A router :: A hub :: An unmanaged switch :: A repeater :: Also VLANs.
What does the MTU of 1500 bytes include? :: The IP header and its data :: The Ethernet header and FCS :: Only the TCP data :: Only the FCS :: Payload of the frame.
""")
@c.t(1)
def txd(r): B_, R = r.choice([64, 512, 1500, 1500, 9000]), r.choice([(2, 2e6), (10, 1e7), (100, 1e8), (1000, 1e9)]); n_, R = R; return E_(r"How long does it take to send ‹cm(B_)› bytes on a ‹cm(n_)› Mbit/s link?", B_ * 8 / R, [B_ / R, B_ * 80 / R, B_ * 8 / R / 4], "s", r"\(\frac{‹B_›(8)}{‹n_›\times10^6}\) s. The answer is ‹ANS›.")
@c.t(1)
def ppd(r): d_ = r.choice([2, 10, 50, 100, 400, 1200, 5000]); return E_(r"Find the propagation delay of ‹cm(d_)› km of fiber. The speed is 2 × 10⁸ m/s.", d_ * 1e3 / 2e8, [d_ / 2e8, d_ * 1e3 / 3e8, d_ * 2e3 / 2e8, d_ * 1e4 / 2e8], "s", r"\(\frac{‹d_›\times10^3}{2\times10^8}\) s. The answer is ‹ANS›.")
@c.t(1)
def wnd(r): W, t = r.choice([16, 32, 64, 128, 256]), r.choice([10, 20, 50, 100, 200, 600]); v = W * 1024 * 8 / t * 1e3; return E_(r"A TCP connection has a window of ‹W› KB (1 KB = 1024 bytes) and a round-trip time of ‹t› ms. Find the highest throughput.", v, [v / 8, v / 1e3 * 100, v * 2, v / 2], "bit/s", r"\(\frac{‹W›(1024)(8)}{‹t/1000›}\) bit/s. The answer is ‹ANS›.")
@c.t(1)
def bdp(r): R, t = r.choice([10, 50, 100, 200, 1000]), r.choice([10, 20, 40, 80, 250, 600]); v = R * 1e6 * t / 1e3 / 8; return E_(r"A link has ‹cm(R)› Mbit/s and a round-trip time of ‹t› ms. How large must the TCP window be to fill the link?", v, [v * 8, v / 8, v * 4, v / 3], "B", r"\(\frac{‹R›\times10^6(‹t/1000›)}{8}\) bytes. The answer is ‹ANS›.")
@c.t(1)
def eff(r): p = r.choice([46, 100, 200, 400, 1000, 1460]); v = p / (p + 78) * 100; return N(r"A frame carries ‹p› bytes of TCP data. The overhead is 78 bytes (TCP 20, IP 20, Ethernet 18, preamble and gap 20). Find the efficiency.", v, [(1 - p / (p + 78)) * 100, p / (p + 40) * 100, p / (p + 178) * 100, 78 / p * 100], r"\%", r"\(\frac{‹p›}{‹p›+78}\times100\). The answer is ‹ANS›.")
@c.t(1)
def fdl(r): S_, R = r.choice([10, 50, 100, 700, 1500, 4000]), r.choice([10, 25, 50, 100, 300, 1000]); v = S_ * 8 / R; return N(r"How long does a file of ‹cm(S_)› MB need at ‹cm(R)› Mbit/s, without overhead?", v, [S_ / R, v * 8, v / 4, v * 10], "s", r"\(\frac{‹S_›(8)}{‹R›}\) s. The answer is ‹ANS›.")
@c.t(1)
def macq(r):
    A = ["PC1", "the router (left port)", "the router (right port)", "the server"]; k = r.randint(0, 3); left = r.random() < .5; q, a = [("destination MAC", A[1] if left else A[3]), ("source MAC", A[0] if left else A[2]), ("destination IP", A[3]), ("source IP", A[0])][k]; W = [x for x in A if x != a]; r.shuffle(W); return Mc(r"PC1 sends a packet to a server. One router is between them, without NAT. You capture the frame on the ‹'left side, between PC1 and the router' if left else 'right side, between the router and the server'›. Whose address is the ‹q›?", [f"The address of {x}" for x in (a, *W)], r"The IP addresses stay the same on the whole way. The MAC addresses belong only to this link. So it is the address of ‹a›.")
c.cases(1, "On which layer is the problem: {}?", {"Physical (layer 1)": "the link light is off", "Data link (layer 2)": "the port is in the wrong VLAN", "Network (layer 3)": "the route to the branch office is missing", "Transport (layer 4)": "a firewall blocks TCP port 443", "Application (layer 7)": "the web server answers with error 500"}, "The layer is: {k}.")
c.cases(1, "Which command do you use first: {}?", {"ping": "you want to know if the gateway answers", "tracert": "you want to see where on the path the packets stop", "nslookup": "you want to see which IP address belongs to a name", "ipconfig": "you want to see your own address, mask and gateway", "arp -a": "you want to see the MAC address of the printer in your subnet"}, "Use: {k}.")

c.module(2, "IP addressing, subnetting and IPv6", "Subnets and IPv6", "RFC 950, 1519, 1918, 4291", r"""
Find network, broadcast and hosts in your head
Plan subnets of different sizes (VLSM)
Summarize routes
Read and shorten IPv6 addresses
""", r"""
Addresses in a subnet :: 2^{32-p}
Usable hosts :: H=2^{32-p}-2
Block size :: \text{block}=256-\text{mask octet}
Number of equal subnets :: 2^{\,p_{new}-p_{old}}
Prefix for a number of hosts :: p=32-\lceil\log_2(H+2)\rceil
Wildcard mask :: \text{wildcard}=255.255.255.255-\text{mask}
IPv6 subnets of a site :: 2^{\,64-p}
""", r"""
# 2.1 The mask
The **prefix** /p says how many bits belong to the network.
@Addresses in a subnet
@Usable hosts
The first address is the **network**, and the last one is the **broadcast**.
| Prefix | Mask | Block | Usable hosts
| /24 | 255.255.255.0 | 256 | 254
| /25 | 255.255.255.128 | 128 | 126
| /26 | 255.255.255.192 | 64 | 62
| /27 | 255.255.255.224 | 32 | 30
| /28 | 255.255.255.240 | 16 | 14
| /29 | 255.255.255.248 | 8 | 6
| /30 | 255.255.255.252 | 4 | 2

# 2.2 The fast method
@Block size
1. Find the octet where the mask is not 255 or 0.
2. Compute the block size.
3. The network is the largest multiple of the block that is not above the address.
4. The broadcast is the next network minus 1.
!subnet | 192.168.10.77 /26 on the number line. | 540
ex: 192.168.10.77 /26
$ \text{block}&=256-192=64
$ 64&\le77<128
ans: network .64, broadcast .127, hosts .65 to .126

# 2.3 VLSM: subnets of different size
@Prefix for a number of hosts
@Number of equal subnets
1. Sort the needs, the **largest first**.
2. Give each one the smallest block that is large enough.
3. Begin each block directly after the last one.
| Need | Prefix | Network
| 100 hosts | /25 | 10.1.1.0
| 50 hosts | /26 | 10.1.1.128
| 25 hosts | /27 | 10.1.1.192
| link of two routers | /30 | 10.1.1.224

# 2.4 Private addresses and NAT
| Range | Prefix
| 10.0.0.0 to 10.255.255.255 | /8
| 172.16.0.0 to 172.31.255.255 | /12
| 192.168.0.0 to 192.168.255.255 | /16
Internet providers also use 100.64.0.0/10 between you and the internet (**CGNAT**). Then port forwarding from outside does not work.
**NAT overload (PAT)** lets many private hosts use one public address. The router changes the source port and remembers it.

# 2.5 Summary routes and wildcards
Four networks 10.1.4.0/24 to 10.1.7.0/24 have the same first 22 bits. So one route is enough: **10.1.4.0/22**. The start must be a multiple of the block.
@Wildcard mask
OSPF and access lists use the wildcard. For /26, it is 0.0.0.63.

# 2.6 IPv6
An address has 128 bits, in 8 groups of 4 hex digits. To shorten it:
- remove zeros at the **start** of a group
- replace **one** row of zero groups by `::`
`2001:0db8:0000:0000:0000:ff00:0042:8329` is `2001:db8::ff00:42:8329`.
| Prefix | Meaning
| `2000::/3` | global, public
| `fe80::/10` | link-local, on every interface
| `fc00::/7` | private (unique local)
| `ff00::/8` | multicast
| `::1` | this computer
There is **no broadcast** and no ARP: **neighbor discovery** (ICMPv6) does this job. Hosts can make their own address with **SLAAC**.
@IPv6 subnets of a site
where: p = prefix of the site, for example 48 or 56
A normal LAN always gets a **/64**.

tip: Do it like this
- Learn the row 128, 192, 224, 240, 248, 252.
- Sort VLSM from large to small.
- Write the plan in a table before you touch a router.

trap:
- The broadcast address given to a printer.
- /30 for three devices.
- `::` two times in one address.
""", r"""
How many usable hosts has a /27? :: 30 :: 32 :: 27 :: 62 :: 2⁵ − 2.
You need 60 hosts in one subnet. Which prefix is the best? :: /26 :: /27 :: /25 :: /28 :: 62 usable hosts.
You need 14 hosts and later 20. Which prefix do you choose? :: /27 :: /28 :: /30 :: /29 :: /28 has only 14.
Which mask belongs to /28? :: 255.255.255.240 :: 255.255.255.224 :: 255.255.255.248 :: 255.255.255.192 :: 256 − 16.
Two routers are connected by one cable. Which prefix wastes the fewest addresses (of these)? :: /30 :: /24 :: /28 :: /29 :: Two hosts.
A PC has 192.168.1.130/25 and the gateway 192.168.1.1. Why does it not reach the internet? :: The gateway is in another subnet :: The DNS is wrong :: 130 is a broadcast :: The mask must be /8 :: .130 is in .128/25.
You cannot give 10.5.5.63/26 to a printer. Why? :: It is the broadcast address :: It is the network address :: It is public :: It is a multicast address :: Block 0 to 63.
Which address is private? :: 172.20.5.1 :: 172.32.5.1 :: 192.169.1.1 :: 11.0.0.1 :: 172.16 to 172.31.
Which address is public? :: 172.40.1.1 :: 10.200.1.1 :: 192.168.77.1 :: 172.31.1.1 :: Outside of 172.16/12.
In which order do you plan VLSM? :: Largest subnet first :: Smallest subnet first :: In alphabetic order :: By building :: No holes.
Which wildcard mask fits to 10.1.1.0/24? :: 0.0.0.255 :: 255.255.255.0 :: 0.0.255.255 :: 0.0.0.0 :: The inverse of the mask.
Many PCs share one public address. Which function does this? :: PAT (NAT overload) :: ARP :: DHCP relay :: SLAAC :: Different source ports.
Your router has the WAN address 100.72.3.9. Why does port forwarding fail? :: The provider uses CGNAT :: The address is a broadcast :: The cable is too long :: Port 80 is always closed :: 100.64.0.0/10.
How do you write `2001:0db8:0000:0000:0000:0000:0000:0001` in a short form? :: `2001:db8::1` :: `2001:db8:1` :: `2001:db8::0::1` :: `21:db8::1` :: One double colon.
Which IPv6 address is wrong? :: `2001::25de::cade` :: `fe80::1` :: `::1` :: `2001:db8::ff00:42:8329` :: Two double colons.
Which IPv6 address does every interface have? :: A link-local address (fe80::) :: A global address :: A multicast address only :: ::1 on the cable :: Needed for neighbor discovery.
What replaces ARP in IPv6? :: Neighbor discovery with ICMPv6 :: Broadcast :: DHCP :: NAT :: Multicast is used.
Which prefix does a normal IPv6 LAN have? :: /64 :: /24 :: /128 :: /30 :: SLAAC needs it.
What do you lose when you block all ICMPv6? :: The network itself: neighbor discovery stops :: Only ping :: Only traceroute :: Nothing :: ICMPv6 is needed.
What does SLAAC do? :: Lets a host make its own address from the prefix of the router :: Translates IPv6 to IPv4 :: Gives a name :: Encrypts :: Router advertisement.
How many /26 subnets fit in one /24? :: 4 :: 2 :: 8 :: 26 :: 2².
A host has the wrong mask /16 in place of /24. What happens? :: It looks for hosts of other subnets with ARP and does not find them :: Nothing :: It gets a public address :: The DNS stops first :: It thinks they are local.
Which one can you summarize as 10.1.4.0/22? :: 10.1.4.0/24 to 10.1.7.0/24 :: 10.1.3.0/24 to 10.1.6.0/24 :: 10.1.4.0/24 to 10.1.11.0/24 :: 10.1.1.0/24 to 10.1.4.0/24 :: 4 networks from a multiple of 4.
""")
def pool(right, W, f=str):
    o = [f(right)]
    for w in W:
        if f(w) not in o: o.append(f(w))
    assert len(o) >= 4; return o[:4]
@c.t(2)
def netq(r):
    h = ipr(r); n_ = h.network; k = r.random() < .5; assert h.ip not in (n_.network_address, n_.broadcast_address); s = n_.num_addresses; a = n_.network_address if k else n_.broadcast_address; W = [a + s if int(a) + s < 2 ** 32 else a - s, a + s // 2 if k else a - s // 2, n_.broadcast_address if k else n_.network_address, a + 1 if k else a - 1, h.ip]; return Mc(r"A host has the address ‹str(h)›. Find the ‹'network' if k else 'broadcast'› address.", pool(a, W), r"The subnet has ‹s› addresses and begins at ‹str(n_.network_address)›. It ends at ‹str(n_.broadcast_address)›. So the answer is ‹str(a)›.")
@c.t(2)
def hst(r): p = r.randint(20, 30); return I(r"How many usable host addresses has a /‹p› subnet?", 2 ** (32 - p) - 2, [2 ** (32 - p), 2 ** (31 - p) - 2 if p < 30 else 1, 2 ** (33 - p) - 2, 32 - p], "", r"\(2^{32-‹p›}-2\). The answer is ‹ANS›.")
@c.t(2)
def pfx(r): h = r.choice([5, 10, 12, 20, 28, 45, 60, 75, 110, 120, 200, 300, 500, 700, 1000, 1500]); b = math.ceil(math.log2(h + 2)); p = 32 - b; return Mc(r"You need ‹h› hosts in one subnet. Which is the smallest subnet that is large enough?", [f"/{p}", f"/{p + 1}", f"/{p - 1}", f"/{p + 2}" if p < 29 else f"/{p - 2}"], r"\(2^{‹b›}-2=‹2**b-2›\) hosts are enough, and \(2^{‹b-1›}-2=‹2**(b-1)-2›\) are not. So the prefix is \(32-‹b›=‹p›\).")
@c.t(2)
def msk(r): p = r.randint(17, 30); f = lambda q: str(ip.ip_network(f"0.0.0.0/{q}").netmask); w = lambda q: str(ip.ip_network(f"0.0.0.0/{q}").hostmask); k = r.random() < .5; g, o = (f, w) if k else (w, f); return Mc(r"Which ‹'subnet mask' if k else 'wildcard mask'› belongs to /‹p›?", pool(p, [p + 1 if p < 30 else p - 2, p - 1, p + 2 if p < 29 else p - 3], g), r"The network part has ‹p› bits. ‹'' if k else 'The wildcard is the inverse: 255 minus each octet of '+f(p)+'.'› So the answer is ‹g(p)›.")
@c.t(2)
def same(r):
    p = r.choice([25, 26, 27, 28]); s = 2 ** (32 - p); b = r.randrange(0, 256, s); a = b + r.randint(1, s - 2); base = f"192.168.{r.randint(1, 50)}."; W = [x for x in (b - 2, b + s + 1, b + s + 5, (b + 2 * s + 3), b - s + 2, b + 3 * s + 1) if 0 < x < 255 and not b <= x < b + s]; assert len(W) >= 3 and s > 4; g = b + 1 if a != b + 1 else b + s - 2; return Mc(r"A PC has the address ‹base›‹str(a)›/‹p›. Which address can be its default gateway?", [base + str(g), *[base + str(x) for x in W[:3]]], r"The subnet goes from ‹str(b)› to ‹str(b+s-1)›. The gateway must be a host in the same subnet.")
@c.t(2)
def vlsm(r):
    A = r.sample([100, 120, 50, 60, 25, 28, 12, 10], 3); A.sort(reverse=True); P_ = [32 - math.ceil(math.log2(x + 2)) for x in A]; assert len(set(P_)) == 3; o, st = 0, []
    for p in P_: st.append(o); o += 2 ** (32 - p)
    assert o <= 256; b = f"10.{r.randint(1, 99)}.{r.randint(1, 99)}."; i = r.randint(1, 2); f = lambda x, p: f"{b}{x}/{p}"; return Mc(r"You split ‹b›0/24 with VLSM, the largest subnet first, without holes. You need ‹A[0]›, ‹A[1]› and ‹A[2]› hosts. Which network gets the ‹A[i]› hosts?", pool((st[i], P_[i]), [(st[i], P_[i] + 1), (st[i] + 2 ** (32 - P_[i]), P_[i]), (st[i] - 2 ** (32 - P_[i]), P_[i]), (64 * i, 26), (st[i], P_[i] - 1)], lambda t: f(*t)), r"The prefixes are /‹P_[0]›, /‹P_[1]› and /‹P_[2]›. The blocks begin at ‹str(st[0])›, ‹str(st[1])› and ‹str(st[2])›. So the answer is ‹f(st[i], P_[i])›.")
@c.t(2)
def smz(r): k = r.choice([1, 2, 3]); s = r.randrange(0, 64, 2 ** k); a, b = r.randint(1, 200), f"10.{r.randint(1, 200)}."; n_ = 2 ** k; f = lambda x, p: f"{b}{x}.0/{p}"; return Mc(r"Which single route covers exactly the networks ‹b›‹str(s)›.0/24 to ‹b›‹str(s+n_-1)›.0/24?", pool((s, 24 - k), [(s, 24 - k + 1), (s, 24 - k - 1), (s + n_ - 1, 24 - k), (0, 16)], lambda t: f(*t)), r"These are ‹n_› networks: \(2^{‹k›}\). So the prefix gets ‹k› ‹'bit' if k == 1 else 'bits'› shorter: \(24-‹k›=‹24-k›\).")
@c.t(2)
def v6s(r):
    g = [0x2001, 0xdb8, r.choice([0, 0x10, 0xa]), 0, 0, 0, r.choice([0, 0x5, 0x42]), r.choice([1, 0x20, 0xff])]; a = ip.IPv6Address(sum(x << (112 - 16 * i) for i, x in enumerate(g))); s = str(a); t = a.exploded; W = [s.replace("::", ":"), s.replace("db8", "0db8").replace("::", "::0::") if s.count("::") else s, s[:-1] + ("2" if s[-1] != "2" else "3"), s.replace("2001", "21")]; return Mc(r"What is the shortest form of <code>‹t›</code>?", [cd(x) for x in pool(s, W)], r"Remove the zeros at the start of each group. Replace one row of zero groups by a double colon. The answer is <code>‹s›</code>.")
c.cases(2, "Which kind of address is this: {}?", {"Private": "192.168.44.7 | 172.19.0.5 | 10.255.1.1", "Link-local": "169.254.3.8 | fe80::1c2b", "Multicast": "224.0.0.5 | ff02::1", "Loopback": "127.0.0.1 | ::1", "Public": "8.8.8.8 | 172.50.1.1 | 2001:4860:4860::8888", "CGNAT": "100.80.4.2"}, "It is: {k}.")

c.module(3, "Switching and VLANs", "Switches and VLANs", "IEEE 802.1Q and 802.1D; vendor configuration guides", r"""
Explain how a switch learns
Configure access ports, trunks and routing between VLANs
Predict the root bridge and the blocked port
Join links with LACP and secure the ports
""", r"""
Ethernet frame with a tag :: 1518+4=1522\ \text{bytes}
VLAN numbers :: 2^{12}-2=4094
Spanning tree path cost :: \text{cost}=\sum\text{cost of the links to the root}
STP cost (802.1D-1998) :: T:100 Mbit/s = 19, 1 Gbit/s = 4, 10 Gbit/s = 2.
Bridge ID :: T:The lowest bridge ID wins. It is the priority (a multiple of 4096) and then the MAC address.
Link aggregation :: R_{total}=n\,R,\qquad R_{\text{one flow}}\le R
Links in a full mesh :: n_{links}=\frac{n(n-1)}{2}
Uplink oversubscription :: \text{ratio}=\frac{\text{ports}\times R_{port}}{R_{uplink}}
""", r"""
# 3.1 How a switch learns
1. A frame comes in. The switch writes the **source** MAC address and the port in its table.
2. It looks for the **destination** MAC address in the table.
3. Found: send it to this port only. Not found or broadcast: **flood** to all other ports of the same VLAN.
Old entries go away after about 300 s.

# 3.2 VLANs
A VLAN is a switch inside the switch: its own broadcast domain, its own subnet.
!vlan | Access ports, a trunk and a router on a stick. | 540
| Port | Carries | Tag
| **Access** | one VLAN, for a PC | no
| **Trunk** | many VLANs, between switches and to a router | yes, 802.1Q
@Ethernet frame with a tag
@VLAN numbers
The **native VLAN** goes over the trunk without a tag. It must be the same on both ends.
```
vlan 10
 name STAFF
interface range fa0/1 - 12
 switchport mode access
 switchport access vlan 10
interface gi0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20
```

# 3.3 Routing between VLANs
Two VLANs need a router, also on the same switch.
```
interface gi0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
interface gi0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
```
A **layer 3 switch** does it faster with one virtual interface (SVI) for each VLAN: `interface vlan 10`, and `ip routing`.

# 3.4 Spanning tree
A second cable between switches makes a **loop**. Broadcasts then turn around forever (**broadcast storm**). STP blocks one port.
!stp | Three switches: one port is blocked. | 460
@Bridge ID
1. The root bridge is elected. The default priority is 32768.
2. Each other switch chooses the port with the lowest cost to the root (**root port**).
3. On each link, one side is **designated**. The other port is blocked.
@Spanning tree path cost
@STP cost (802.1D-1998)
Make your strongest switch the root: `spanning-tree vlan 10 priority 4096`. **RSTP** (802.1w) reacts in about one second, the old STP in 30 to 50 s. **PortFast** is only for PCs. **BPDU guard** closes such a port if somebody plugs in a switch.

# 3.5 More bandwidth
@Links in a full mesh
@Link aggregation
where: n = number of links ; R = speed of one link
**LACP** (802.3ad) joins links. One single file copy still uses one link.
@Uplink oversubscription
For offices, up to about 20 to 1 at the access layer is usual.

# 3.6 Safe ports
- Close ports that nobody uses, and put them in an empty VLAN.
- **Port security:** allow one or two MAC addresses.
- **DHCP snooping:** only the uplink may answer as a DHCP server.
- **802.1X:** login before the port opens.

tip: Do it like this
- One VLAN = one subnet. Use the same number: VLAN 10 = 192.168.10.0/24.
- Check with `show vlan brief`, `show interfaces trunk`, `show mac address-table`.
- Set the root bridge by hand.

trap:
- The new VLAN is missing in the allowed list of the trunk.
- A PC port set as a trunk.
- An unmanaged switch with a cable from port to port.
""", r"""
Which address does a switch write in its table? :: The source MAC address of a frame :: The destination MAC address :: The source IP address :: The TCP port :: It learns from who sends.
A PC in VLAN 10 pings a PC in VLAN 20 on the same switch. No router exists. What happens? :: It fails :: It works, the switch is the same :: It works after 30 s :: It works only one way :: Different broadcast domains.
A trunk between two switches carries VLAN 10 but not the new VLAN 30. What do you check? :: The allowed VLAN list and if VLAN 30 exists on both :: The cable length :: The default gateway of the PCs :: The TTL :: `show interfaces trunk`.
What does 802.1Q add to a frame? :: A tag of 4 bytes with the VLAN number :: A new IP header :: A password :: A second FCS only :: TPID and TCI.
A frame of the native VLAN goes over a trunk. It has :: no tag :: two tags :: the tag 4095 :: a tag of 8 bytes :: Untagged.
Which port mode do you use for a PC? :: Access :: Trunk :: Routed :: Mirror :: One VLAN.
Which port mode do you use between two switches with 5 VLANs? :: Trunk :: Access :: Shutdown :: PortFast :: Many VLANs on one cable.
All lamps of a switch blink fast, and the network is dead after somebody added a cable. What is it? :: A loop with a broadcast storm :: A DNS error :: A wrong mask :: A virus in the cable :: Remove the cable.
Which switch becomes the root when all priorities are equal? :: The one with the lowest MAC address :: The newest one :: The one with the most ports :: The highest MAC address :: Lowest bridge ID.
How do you make a certain switch the root? :: Give it the lowest priority :: Give it the highest priority :: Connect it first :: Give it an IP address :: For example 4096.
What does PortFast do? :: Lets a PC port work at once, without waiting :: Doubles the speed :: Blocks loops :: Tags the frames :: Only for end devices.
Somebody plugs a small switch into a wall socket, and the port goes down. Which function did this? :: BPDU guard :: LACP :: DHCP relay :: NAT :: Error-disabled.
A user gets the address 192.168.100.5 from an unknown router in the office. Which function stops this? :: DHCP snooping :: Port mirroring :: STP :: PortFast :: Rogue DHCP server.
Two links of 1 Gbit/s are joined with LACP. How fast can one single file copy be? :: 1 Gbit/s :: 2 Gbit/s :: 0.5 Gbit/s :: 4 Gbit/s :: One flow uses one link.
What is a "router on a stick"? :: One router port with subinterfaces for many VLANs :: A small USB router :: A router without power :: A layer 2 switch :: Trunk to the router.
What does a layer 3 switch use as the gateway of VLAN 10? :: The interface `vlan 10` with an IP address :: Port 1 :: The native VLAN :: The MAC table :: SVI.
Which command shows the VLAN of each port? :: `show vlan brief` :: `show ip route` :: `show clock` :: `ping vlan` :: Access ports.
You forgot `encapsulation dot1Q 20` on gi0/0.20. What happens? :: The IP address is not accepted, or the VLAN has no gateway :: Nothing :: VLAN 10 stops :: The switch restarts :: The subinterface needs the tag.
How long does a switch keep a MAC address that sends nothing, usually? :: 300 s :: 3 s :: 24 h :: For ever :: Aging time.
Two PCs with the same MAC address are on two ports. What do you see? :: The table entry jumps between the ports :: Double speed :: Two gateways :: A blocked trunk :: MAC flapping.
Why do you put voice phones in their own VLAN? :: For priority (QoS) and separation :: Phones have no MAC address :: Phones need no IP :: To save cable :: Voice VLAN.
Which one is **not** solved by a VLAN? :: A cut cable :: Too many broadcasts :: Separation of guests :: Groups in different floors :: Physical fault.
What is a good use of a mirror (SPAN) port? :: Capture traffic with Wireshark :: Connect a printer :: Make a trunk :: Speed up a PC :: A copy of the frames.
""")
@c.t(3)
def rootq(r):
    S_ = [(r.choice([32768, 32768, 28672, 24576, 4096]), f"00{r.randint(16, 255):02X}.{r.randint(4096, 65535):04X}.{r.randint(4096, 65535):04X}") for _ in range(4)]; m = min(range(4), key=lambda i: S_[i]); t = "\n".join(f"SW{i + 1}: priority {p}, MAC {a}" for i, (p, a) in enumerate(S_)); W = [i for i in range(4) if i != m]; return Mc(r"Which switch becomes the root bridge? ‹cb(t)›", [f"SW{m + 1}", *[f"SW{i + 1}" for i in W]], r"The lowest priority wins. If it is equal, the lowest MAC address wins. So it is SW‹str(m+1)›.")
@c.t(3)
def stpc(r):
    C_ = {"100 Mbit/s": 19, "1 Gbit/s": 4, "10 Gbit/s": 2}; a, b, d_ = (r.choice(list(C_)) for _ in range(3)); x, y = C_[a], C_[b] + C_[d_]; assert x != y; g = "directly" if x < y else "over SW2"; return Mc(r"SW3 has two ways to the root SW1: a direct link with ‹a›, or over SW2 with ‹b› and then ‹d_›. Which way does spanning tree use? (Costs: 100 Mbit/s = 19, 1 Gbit/s = 4, 10 Gbit/s = 2)", [f"{'Directly' if x < y else 'Over SW2'}, cost {min(x, y)}", f"{'Over SW2' if x < y else 'Directly'}, cost {max(x, y)}", f"Both ways, cost {x + y}", f"{'Directly' if x < y else 'Over SW2'}, cost {min(x, y) + 1}"], r"The direct cost is ‹str(x)›. The way over SW2 costs \(‹C_[b]›+‹C_[d_]›=‹y›\). The lower cost wins.")
@c.t(3)
def ovs(r): n_, p, u, k = r.choice([24, 48]), r.choice([1]), r.choice([1, 2, 4, 10, 20, 40]), 0; v = n_ * p / u; return N(r"A switch has ‹n_› ports with 1 Gbit/s and an uplink of ‹u› Gbit/s. Find the oversubscription (x to 1).", v, [1 / v if v != 1 else 2, n_ * p, v / 2, v * 1.5], "", r"\(\frac{‹n_›(1)}{‹u›}\). The answer is ‹ANS›.")
@c.t(3)
def fmesh(r): n_ = r.randint(4, 14); return I(r"How many links does a full mesh of ‹n_› switches need?", n_ * (n_ - 1) // 2, [n_ * (n_ - 1), n_ - 1, n_, n_ * n_ // 2], "", r"\(\frac{‹n_›(‹n_-1›)}{2}\). The answer is ‹ANS›.")
@c.t(3)
def flood(r):
    V = {i: r.choice([10, 20]) for i in range(1, 9)}; s = r.randint(1, 8); v = V[s]; P_ = [i for i in V if V[i] == v and i != s]; assert 2 <= len(P_) <= 6; k = r.random() < .6; d_ = r.choice(P_); f = lambda L: "ports " + ", ".join(map(str, L)) if len(L) > 1 else f"port {L[0]} only"; al = [i for i in V if i != s]; o = [i for i in V if V[i] != v]; assert len(o) >= 2; t = "\n".join(f"port {i}: VLAN {V[i]}" for i in V); ok = P_ if k else [d_]; W = [al, [*P_, s] if 0 else sorted([*P_, s]), o, [d_] if k else P_]; return Mc(r"All ports are access ports. ‹cb(t)› A frame comes in at port ‹str(s)›. ‹'Its destination is a broadcast.' if k else f'Its destination MAC address is in the table at port {d_}.'› Where does the switch send it?", [f(x) for x in pool(ok, W, lambda z: str(z)) for x in [eval(x)]], r"‹'A broadcast goes to all other ports of VLAN ' + str(v) + '.' if k else 'The address is known, so the frame goes to one port only.'›")
@c.t(3)
def trk(r):
    a = sorted(r.sample([10, 20, 30, 40, 50], 3)); b = sorted(r.sample([10, 20, 30, 40, 50], 3)); g = [x for x in a if x in b]; assert 1 <= len(g) < 3; m = [x for x in a if x not in b]; f = lambda L: ("VLAN " if len(L) == 1 else "VLANs ") + ", ".join(map(str, L)); return Mc(r"The trunk port of SW1 allows VLANs ‹', '.join(map(str,a))›. The other end on SW2 allows VLANs ‹', '.join(map(str,b))›. Which traffic gets through?", pool(g, [a, b, sorted(set(a + b)), m], f), r"A VLAN must be allowed at both ends: ‹f(g)›.")
@c.t(3)
def cfgv(r):
    v, p = r.choice([10, 20, 30, 99]), r.choice(["fa0/5", "gi0/3", "fa0/12"]); k = r.random() < .5; G = [cb(f"interface {p}\n switchport mode access\n switchport access vlan {v}"), cb(f"interface {p}\n switchport mode trunk\n switchport trunk allowed vlan {v}"), cb(f"interface vlan {v}\n switchport {p}"), cb(f"vlan {p}\n name {v}")]; R = f"192.168.{v}.1 255.255.255.0"; H = [cb(f"interface gi0/0.{v}\n encapsulation dot1Q {v}\n ip address {R}"), cb(f"interface gi0/0\n switchport access vlan {v}\n ip address {R}"), cb(f"interface gi0/0.{v}\n ip address {R}"), cb(f"interface gi0/0.{v}\n encapsulation dot1Q 1\n ip address {R}")]
    return Mc(r"‹f'A PC on port {p} must be in VLAN {v}. Which configuration is right?' if k else f'A router on a stick must be the gateway of VLAN {v}. Which configuration is right?'›", G if k else H, r"‹'A PC port is an access port in one VLAN.' if k else 'The subinterface needs the tag of the VLAN before the IP address.'›")
c.cases(3, "What is the most likely cause: {}?", {"VLAN missing on the trunk": "VLAN 40 works inside each switch, but not from one switch to the other", "Loop": "the CPU of the switch is at 100%, and all lamps blink together", "Wrong access VLAN": "one PC gets an address from the guest network after it moved to another desk", "Native VLAN mismatch": "the switch reports that untagged frames of one end arrive in another VLAN", "No inter-VLAN routing": "PCs reach everything in their own VLAN, but no other VLAN"}, "The cause is: {k}.")

c.module(4, "Routing protocols: OSPF, EIGRP, BGP", "Routing", "RFC 2328, 7868, 4271", r"""
Read a routing table and find the best route
Compute OSPF costs and shortest paths
Configure static routes, OSPF and BGP basics
Find the reason for a missing neighbor
""", r"""
Longest prefix match :: T:The route with the longest prefix that contains the destination wins.
Administrative distance :: T:connected 0, static 1, eBGP 20, EIGRP 90, OSPF 110, RIP 120, iBGP 200. The lowest wins.
OSPF cost :: \text{cost}=\frac{\text{reference bandwidth}}{\text{bandwidth}}
OSPF path cost :: \text{cost}=\sum\text{cost of the outgoing interfaces}
EIGRP metric (default K values) :: M=256\left(\frac{10^7}{BW_{min}}+\sum\text{delay}\right)
EIGRP feasible successor :: RD_{neighbor}<FD
OSPF adjacencies with a DR and BDR :: 2(n-2)+1
Neighbors in a full iBGP mesh :: \frac{n(n-1)}{2}
""", r"""
# 4.1 The routing table
```
O    10.1.0.0/16   [110/20] via 192.168.1.2
S    10.1.5.0/24   [1/0]    via 192.168.1.6
C    192.168.1.0/30 is directly connected
S*   0.0.0.0/0     [1/0]    via 203.0.113.1
```
The numbers in brackets are [administrative distance / metric].
@Longest prefix match
A packet to 10.1.5.9 goes to 192.168.1.6, because /24 is longer than /16.
@Administrative distance
**Two different steps:** the distance and the metric decide **which route enters the table**. The prefix length decides **which entry is used**.

# 4.2 Static routes
```
ip route 10.20.0.0 255.255.0.0 192.168.1.2
ip route 0.0.0.0 0.0.0.0 203.0.113.1
ip route 0.0.0.0 0.0.0.0 198.51.100.1 200
```
The last line is a **floating static route**: a backup with a distance of 200. Remember the way back: the other router needs a route too.

# 4.3 OSPF
OSPF is a **link-state** protocol. Every router knows the map of its area and computes the shortest paths with Dijkstra.
@OSPF cost
The old reference is 100 Mbit/s. Then 100 Mbit/s, 1 Gbit/s and 10 Gbit/s all have cost 1. Set `auto-cost reference-bandwidth 10000` on **all** routers.
@OSPF path cost
!ospf | Shortest path from R1 to R4. | 460
```
router ospf 1
 router-id 1.1.1.1
 network 192.168.10.0 0.0.0.255 area 0
 passive-interface gi0/1
```
All areas must touch **area 0**. Neighbors need the same: area, subnet and mask, hello and dead time (10 and 40 s), MTU, authentication. The router IDs must be **different**.
On a LAN, a designated router (DR) reduces the number of adjacencies:
@OSPF adjacencies with a DR and BDR
where: n = number of routers on the LAN
| State | What it tells
| no neighbor | hello does not match, or blocked
| INIT | hello in one direction only
| EXSTART | MTU mismatch is likely
| 2WAY | normal between two routers that are not DR or BDR
| FULL | good

# 4.4 EIGRP
@EIGRP metric (default K values)
where: BW_{min} = slowest link of the path in kbit/s ; \text{delay} = sum in units of 10 µs
@EIGRP feasible successor
where: RD = distance that the neighbor reports ; FD = your own best distance
A feasible successor is a backup without a loop. It takes over at once.

# 4.5 BGP
BGP connects **autonomous systems** (AS): providers and large companies. It does not look for the fastest path. It follows **policy**.
The most used steps for the best path: highest **weight**, highest **local preference**, own route, **shortest AS path**, lowest origin, lowest **MED**, eBGP before iBGP.
| Want | Tool
| choose the way **out** | local preference
| influence the way **in** | AS path prepending, MED
@Neighbors in a full iBGP mesh
```
router bgp 65010
 neighbor 203.0.113.1 remote-as 64500
 network 198.51.100.0 mask 255.255.255.0
```
Always **filter** what you send and what you accept.

tip: Do it like this
- Search the longest prefix first, then nothing else.
- `show ip route`, `show ip ospf neighbor`, `show ip bgp summary`.
- No route back is as bad as no route.

trap:
- The wildcard mask typed as a subnet mask.
- `passive-interface` on the link to the neighbor.
- Two static default routes that point to each other: a loop until TTL is 0.
""", r"""
The table has 10.0.0.0/8, 10.1.0.0/16 and 0.0.0.0/0. Which route does a packet to 10.1.2.3 use? :: 10.1.0.0/16 :: 10.0.0.0/8 :: 0.0.0.0/0 :: All three in turn :: Longest prefix.
OSPF and a static route offer the same network with the same prefix. Which one enters the table? :: The static route :: The OSPF route :: Both :: The one with the lower metric :: Distance 1 beats 110.
OSPF offers 10.1.1.0/24, and a static route offers 10.1.0.0/16. Which one is used for 10.1.1.9? :: OSPF, because its prefix is longer :: Static, because its distance is lower :: Both in turn :: None :: Different prefixes: both are in the table.
What does "S*" in the table mean? :: A static default route :: A secure route :: A summary of OSPF :: A stopped route :: Candidate default.
The branch reaches the server's network, but no answer comes back. What is likely? :: The route back is missing :: DNS :: The TTL is 255 :: The cable is broken :: Routing works in one direction each.
Two routers do not become OSPF neighbors. Which difference is **allowed**? :: Different router IDs :: Different areas on the link :: Different hello times :: Different subnet masks :: Router IDs must be different.
Two OSPF routers hang in EXSTART. What do you check? :: The MTU :: The router ID color :: The DNS :: The BGP AS :: Database packets are too large.
OSPF treats 1 Gbit/s and 10 Gbit/s the same. Why? :: The reference bandwidth is only 100 Mbit/s :: OSPF counts hops :: The cable is copper :: The MTU is equal :: Both have cost 1.
Which area must every OSPF network have when it has more than one area? :: Area 0 :: Area 1 :: Area 100 :: Area 255 :: Backbone.
What does `passive-interface` do in OSPF? :: Announces the network but sends no hellos there :: Turns off the port :: Blocks the network :: Makes a backup :: For user LANs.
What is a floating static route? :: A backup route with a higher distance :: A route without a next hop :: A route over radio :: A route with a random metric :: It appears when the main route is gone.
How does OSPF find the best path? :: Lowest sum of the costs :: Fewest routers only :: Shortest AS path :: Lowest IP address :: Dijkstra.
What does EIGRP use as a backup without a new calculation? :: A feasible successor :: The DR :: A default route :: The MED :: Its reported distance is smaller than the FD.
Which protocol runs between internet providers? :: BGP :: OSPF :: EIGRP :: RIP :: Exterior protocol.
You have two providers and want to send most traffic **out** over provider A. What do you set? :: A higher local preference for routes from A :: A longer AS path to A :: A higher OSPF cost :: A shorter TTL :: Way out.
You want less traffic to come **in** over provider B. What do you do? :: Prepend your AS number to B :: Raise the local preference of B :: Remove DNS :: Raise the MTU :: A longer AS path is less attractive.
The BGP state is "Active" for a long time. What does it mean? :: The router tries, but there is no session :: The session works :: Routes are exchanged :: The link is fast :: Check address, AS number, TCP port 179.
Which port does BGP use? :: TCP 179 :: UDP 520 :: TCP 443 :: Protocol 89 :: OSPF is protocol 89.
Your router sends all routes of provider A to provider B. What is the danger? :: You become a transit network for the internet :: Nothing :: Faster internet for you :: The routes get shorter :: Filter outgoing routes.
Which routing protocol counts only hops? :: RIP :: OSPF :: EIGRP :: BGP :: Up to 15.
A ping between two sites shows "TTL expired in transit". What is likely? :: A routing loop :: A slow server :: A wrong password :: A full disk :: The packet goes around.
Why do large networks not use static routes only? :: They do not react when a link fails :: They are slower for each packet :: They need more bandwidth :: Routers forbid them :: No automatic change.
Which command shows the OSPF neighbors? :: `show ip ospf neighbor` :: `show vlan brief` :: `show ip nat translations` :: `show clock` :: State FULL is good.
""")
@c.t(4)
def lpm(r):
    a, b = r.randint(1, 30), r.randint(0, 250); R_ = [(f"10.{a}.0.0/16", "R2"), (f"10.{a}.{b & 240}.0/20", "R3"), (f"10.{a}.{b}.0/24", "R4"), ("0.0.0.0/0", "R5"), (f"10.0.0.0/8", "R6")]; R_ = r.sample(R_, 4); d_ = ip.ip_address(r.choice([f"10.{a}.{b}.{r.randint(1, 250)}", f"10.{a}.{(b + 40) % 256}.9", f"10.{a + 5}.3.4", f"10.{a}.{(b & 240) + (b + 3) % 16}.7"])); M_ = [(ip.ip_network(n_), h) for n_, h in R_ if d_ in ip.ip_network(n_)]; assert M_; g = max(M_, key=lambda t: t[0].prefixlen); t = "\n".join(f"{n_:<18} via {h}" for n_, h in R_); W = [h for _, h in R_ if h != g[1]]; return Mc(r"The routing table is ‹cb(t)› Where does a packet to ‹str(d_)› go?", [g[1], *W], r"These routes contain the address: ‹', '.join(str(x[0]) for x in M_)›. The longest prefix wins: ‹str(g[0])›, so the packet goes to ‹g[1]›.")
@c.t(4)
def adq(r): D = {"a static route": 1, "eBGP": 20, "EIGRP": 90, "OSPF": 110, "RIP": 120, "iBGP": 200}; s = r.sample(list(D), 4); g = min(s, key=D.get); f = lambda x: x if x[1].isupper() else x[0].upper() + x[1:]; return Mc(r"A router learns the same network with the same prefix from ‹s[0]›, ‹s[1]›, ‹s[2]› and ‹s[3]›. Which one enters the table?", [f(g), *[f(x) for x in s if x != g]], r"The lowest administrative distance wins: ‹g› has ‹str(D[g])›.")
@c.t(4)
def osc(r): ref, L_ = r.choice([1000, 10000, 100000]), r.sample([10, 100, 1000, 10000], r.choice([2, 3])); C_ = [max(1, ref // b) for b in L_]; assert all(ref >= b for b in L_); f = lambda b: f"{b} Mbit/s" if b < 1000 else f"{b // 1000} Gbit/s"; return I(r"The OSPF reference bandwidth is ‹ref//1000› Gbit/s. A path has the outgoing links ‹', '.join(map(f, L_))›. Find its cost.", sum(C_), [max(C_), sum(max(1, 100 // b) for b in L_), len(L_), min(C_)], "", r"The costs are \(‹'+'.join(map(str, C_))›\). The answer is ‹ANS›.")
@c.t(4)
def eig(r): bw, d_ = r.choice([(1544, "1.544 Mbit/s"), (10000, "10 Mbit/s"), (100000, "100 Mbit/s"), (2048, "2.048 Mbit/s")]), r.choice([100, 210, 2100, 2010, 4100]); b, n_ = bw; v = 256 * (10 ** 7 // b + d_); return I(r"The slowest link of an EIGRP path has ‹n_›. The sum of the delays is ‹d_› tens of microseconds. Find the metric (default K values, round \(10^7/BW\) down).", v, [256 * (10 ** 7 // b), 10 ** 7 // b + d_, 256 * d_, 128 * (10 ** 7 // b + d_)], "", r"\(256(‹10**7//b›+‹d_›)\). The answer is ‹ANS›.")
@c.t(4)
def dij(r):
    E = {("R1", "R2"): r.randint(1, 12), ("R1", "R3"): r.randint(1, 12), ("R2", "R4"): r.randint(1, 12), ("R3", "R4"): r.randint(1, 12), ("R2", "R3"): r.randint(1, 6)}; P_ = {"R1, R2, R4": E["R1", "R2"] + E["R2", "R4"], "R1, R3, R4": E["R1", "R3"] + E["R3", "R4"], "R1, R2, R3, R4": E["R1", "R2"] + E["R2", "R3"] + E["R3", "R4"], "R1, R3, R2, R4": E["R1", "R3"] + E["R2", "R3"] + E["R2", "R4"]}; s = sorted(P_.values()); assert s[0] < s[1]; g = min(P_, key=P_.get); t = "\n".join(f"{a}-{b}: cost {v}" for (a, b), v in E.items()); return Mc(r"OSPF runs on four routers with these links: ‹cb(t)› Which path does R1 use to reach R4?", [f"{g} (cost {P_[g]})", *[f"{p} (cost {v})" for p, v in P_.items() if p != g]], r"Add the costs of each path. The lowest sum is ‹str(P_[g])›: ‹g›.")
@c.t(4)
def fsq(r): fd = r.choice([20, 25, 30, 40]); R_ = [fd - 6, fd + 2, fd + 9, fd]; r.shuffle(R_); L_ = [r.randint(12, 25) for _ in R_]; t = "\n".join(f"{n_}: reports {a}, total over it {a + b}" for n_, a, b in zip(("R2", "R3", "R4", "R5"), R_, L_)); return Mc(r"An EIGRP router has the best distance FD = ‹fd› over R9. Other neighbors: ‹cb(t)› Which one is a feasible successor?", [g_ := f"R{R_.index(fd - 6) + 2}", *[x for x in ("R2", "R3", "R4", "R5") if x != g_]], r"The reported distance must be smaller than ‹fd›. Only ‹g_› reports less: ‹fd-6›.")
@c.t(4)
def bgpq(r):
    A = [("A", 100, [64500, 64510, 3356]), ("B", r.choice([100, 200]), [64501, 3356]), ("C", 100, [64502, 64511, 64512, 3356]), ("D", r.choice([100, 150]), [64503, 64513, 64514, 3356])]; r.shuffle(A); g = min(A, key=lambda t: (-t[1], len(t[2]))); t = "\n".join(f"over {n_}: local preference {p}, AS path {' '.join(map(str, a))}" for n_, p, a in A); return Mc(r"BGP knows four ways to the same network: ‹cb(t)› Which way is the best?", [f"Over {g[0]}", *[f"Over {x[0]}" for x in A if x[0] != g[0]]], r"First, the highest local preference wins (‹str(g[1])›). If it is equal, the shortest AS path wins. So it is ‹g[0]›.")
c.cases(4, "Which routing solution do you choose: {}?", {"Static default route": "a small shop with one router and one provider", "OSPF": "a university with 40 routers of different makers", "eBGP": "a company with its own address block and two providers", "Floating static route": "a 4G link that must take over only when the fiber fails", "Route summary": "the core router gets 256 single /24 routes from one building"}, "Use: {k}.")
