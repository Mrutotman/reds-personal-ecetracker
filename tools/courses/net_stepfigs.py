"""Pictures inside the steps of the networking labs. The network windows are netlab.py, the captures are Wireshark."""
from stepfig import *
import ckt
S = "net"
def nl(n, k, cap, src, rects=(), part=""): step(n, k, cap, part)(cover(S, "", f"nl_{src}", list(rects)))
def ws(n, k, cap, src, rects=(), crop=None, part=""): step(n, k, cap, part)(cover(S, "", src, list(rects), crop))
def start(n, k):
    step(n, k, "Start the program in the folder netlab. Open the address that it prints, with the key at the end.", "z")(term(S, [f"$ sudo python3 netlab.py {n}", f"The network of Lab {n} runs (0.2 s).", "", "Open this page in your browser:  http://localhost:8378/?key=…", "", "Type  DEVICE COMMAND , for example:  R1 show ip route", "Also:  reload  check  cut R1 R2  join R1 R2  capture R1 R2 file.pcap  quit", ">"], cols=76))
# 1
ws(1, 2, "One line is one frame. Click a line: the parts of the frame stand at the left, its bytes at the right.", "w1_ip0")
ws(1, 3, "View, Time Display Format, Seconds Since Previous Displayed Packet. Now each time is the pause before the frame. Your two values stand under the gray boxes.", "w1_delta", [(66, 150, 62, 13), (66, 178, 62, 13)])
ws(1, 5, "Click a frame from the server, and open “Internet Protocol Version 4”: here stands “Time to Live”.", "w1_ip")
ws(1, 6, "Follow, TCP Stream: red is the request of the PC, blue is the answer of the server.", "w1_follow")
ws(1, 7, "Type the filter into the green line, and press Enter. Only four frames are left. The frame numbers are covered here.", "w1_flags", [(34, 108 + 14 * i, 30, 12) for i in range(4)])
ws(1, 9, "Without a file, Wireshark shows a list of your network cards. Double click the one with a moving line.", "w1_start")
# 2: the addresses in these pictures are another plan, so they do not give the answer
here(2, "b", 1)
start(2, 2)
nl(2, 3, "The start file of R1 in the tab Configuration.", "2a", part="a")
nl(2, 3, "Example with other addresses (your plan is different): address, mask, and “no shutdown” for each port.", "2b", part="b")
nl(2, 3, "The same example as a picture. All cables are blue: the ports are on.", "2c", part="c")
nl(2, 4, "Click a PC, then type the ping into the line at the bottom.", "2d", [(386, 270 + 19.5 * i, 28, 16) for i in range(4)])
nl(2, 6, "The routing table of the example. C = connected, L = the own address, S = the static route.", "2e")
nl(2, 8, "Click a cable to cut it. It turns red.", "2f")
nl(2, 9, "The test at the start. Each FAIL tells you what is missing, and in brackets what the program found.", "2h")
# 3
nl(3, 2, "The network of this lab. The switch stands in the middle, the router above it.", "3a"); start(3, 2)
nl(3, 3, "The start file of SW1: one VLAN and one port are ready. Continue in the same way.", "3b")
nl(3, 4, "The start file of R1. The address stands at the physical port: this is wrong for a router on a stick.", "3c")
nl(3, 5, "How it looks when all works. The second ping goes through the router: the TTL is one smaller.", "3d")
nl(3, 6, "The two switch commands.", "3e")
here(3, "b", 7)
nl(3, 8, "The test at the start.", "3f")
# 4
nl(4, 2, "The square with all addresses. PC1 to PC4 stand behind the routers.", "4a")
nl(4, 4, "The start file of R1. Your lines go to the end.", "4b")
nl(4, 5, "Two neighbors, both Full.", "4c"); here(4, "b", 5)
nl(4, 6, "The first number in the brackets is always 110 for OSPF. The second one is the cost: compare it with yours.", "4d", [(254, 172 + 39 * i, 18, 17) for i in range(5)])
nl(4, 8, "The cable R1–R3 is cut.", "4e")
nl(4, 9, "The test at the start.", "4f")
# 5
nl(5, 2, "Two sites and two providers.", "5a")
nl(5, 3, "The start file of SITE-A.", "5b")
nl(5, 4, "The BGP table. The AS path stands at the end of each entry, here in a new line.", "5c", [(10, 406, 62, 17)])
nl(5, 5, "When the tunnel works, PC-A reaches PC-B with its private address.", "5f")
ws(5, 7, "Click a line to open it. GRE stands between two lines “Internet Protocol”.", "w5_open"); here(5, "b", 7)
here(5, "b2", 9)
# 6
ws(6, 1, "Channel and signal of the first frame, under “802.11 radio information”.", "w6_radio", crop=(0, 0, 1000, 580))
ws(6, 2, "Right click on a line, then “Apply as Column”.", "w6_col", crop=(0, 345, 440, 700))
ws(6, 3, "The menu.", "w6_menu", crop=(0, 0, 1000, 300)); ws(6, 3, "The window WLAN Traffic: one line for each access point. The channels are covered here.", "w6_x", [(606, 274 + 15 * i, 22, 13) for i in range(8)], (397, 246, 1190, 675), part="b")
@step(6, 4, "The table for this step.")
def f(k): sheet(S, k, [["SSID", "BSSID", "channel", "level (dBm)", "security"], ["PUP-STAFF", "9c:1c:12:00:00:11", "", "", ""], ["PUP-STUDENT", "9c:1c:12:00:00:12", "", "", ""], ["…", "", "", "", ""]], widths=[170, 220, 110, 140, 130])
ws(6, 5, "Open “IEEE 802.11 Wireless Management”, then “Tagged parameters”. RSN Information stands near the end.", "w6_rsn", crop=(0, 410, 1000, 800))
here(6, "b", 7)
@step(6, 8, "An example of such a plan (invented). Write level and channel at each place where you stood.")
def f(k):
    c = ckt.Ckt(U=.5)
    for x, y, w, h, t, v in ((0, 0, 4, 3, "Room 1", "−48, ch 1"), (4, 0, 4, 3, "Room 2", "−61, ch 1"), (8, 0, 3, 3, "Room 3", "−74, ch 6"), (0, 3, 6, 2.6, "Living room", "−42, ch 1"), (6, 3, 5, 2.6, "Kitchen", "−66, ch 1")):
        c.line([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]); c.txt((x + w / 2, y + h / 2 + .45), t); c.txt((x + w / 2, y + h / 2 - .45), v, bold=True)
    c.circ((1, 4.9), .28, fc="#dbeafe"); c.txt((1.9, 4.9), "router"); c.save(S, k)
# 7
nl(7, 1, "The network: a guest, the staff, three servers, and the internet.", "7a"); nl(7, 1, "At the start, the guest even reaches SSH.", "7b", part="b")
nl(7, 3, "The start file of R1. The list GUEST-IN still permits everything.", "7c")
here(7, "b", 2)
nl(7, 6, "The guest after the work: ping and SSH are blocked, HTTPS works.", "7d"); here(7, "b2", 6)
nl(7, 6, "The counters with the start list. Each line counts its packets.", "7h", part="c")
nl(7, 7, "The test at the start. PASS is green, FAIL is red.", "7f")
# 8
ws(8, 2, "Right click on a frame, then “Decode As…”.", "w8_ctx"); ws(8, 2, "The window “Decode As”. Double click the last word (none), and choose RTP. Press + for the second port.", "w8_dec", crop=(405, 230, 1165, 700), part="b")
ws(8, 3, "Telephony, RTP, RTP Streams: two lines, one for each call. Move the bar at the bottom to the right: there stand lost packets and jitter.", "w8_x", crop=(395, 268, 1200, 640))
here(8, "b", 3)
here(8, "b2", 7); nl(8, 7, "The test at the start: both calls sound bad.", "8b")
nl(8, 8, "The start file of R2.", "8a")
step(8, 10, "iperf3 on one computer that talks with itself. Between two computers, your numbers are much smaller.")(term(S, lambda: iperf(), cols=70))
def iperf():
    p = subprocess.Popen(["iperf3", "-s", "-1"], stdout=subprocess.DEVNULL); time.sleep(1); L = run(["iperf3 -c 127.0.0.1 -t 4"], "net"); p.wait(); return L
# 9
nl(9, 3, "The start file of the switch: one VLAN is ready, three are missing.", "9a")
nl(9, 4, "The start file of the router. The part for STAFF is ready, and shows you the form for the other three.", "9b")
nl(9, 8, "Six devices without an address, a server, and the provider.", "9c")
nl(9, 9, "A staff PC when all works: address from DHCP, then a ping and a website in the internet.", "9g"); nl(9, 9, "The NAT table of R1 after this.", "9h", part="b")
nl(9, 9, "The test at the start.", "9f", part="c")
