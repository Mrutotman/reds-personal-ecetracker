from kit import *
import ipaddress as ip
from aic_core import eng, E_
c = Course("net", "ECEN 361", "Advanced Networking",
           "Open references: IETF RFCs; open course notes on computer networks; Wireshark and Packet Tracer documentation",
           "A hands-on course with real tools: build networks in Cisco Packet Tracer, configure VLANs, OSPF, tunnels and access lists, and analyze captures in Wireshark. Eight labs and one final project.", 361, "NW")
ENV.update(eng=eng)
def cd(t): return f"<code>{t}</code>"
def ipr(r, pre=None):
    """Random private host address with a prefix."""
    p = pre or r.choice([25, 26, 27, 28, 29, 20, 21, 22, 23]); a = r.choice([f"192.168.{r.randint(1, 254)}.{r.randint(1, 254)}", f"172.{r.randint(16, 31)}.{r.randint(0, 254)}.{r.randint(1, 254)}", f"10.{r.randint(0, 200)}.{r.randint(0, 254)}.{r.randint(1, 254)}"])
    return ip.ip_interface(f"{a}/{p}")
