from comm3_core import *
from math import gcd
ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
WORDS = "SIGNAL MODEM ROUTER PACKET CIPHER SWITCH SECRET BINARY SERVER ANTENNA CARRIER NETWORK DECODE FILTER ACCESS TOKEN".split()
caes = lambda w, k: "".join(ABC[(ABC.index(x) + k) % 26] for x in w)

# ---------------------------------------------------------------- M5
c.module(5, "Network security and cryptography", "Security & crypto", "Frenzel Ch. 15 (Internet security)", r"""
State the goals of security and name the common attacks
Use simple ciphers and explain symmetric and public-key encryption
Do small Diffie-Hellman and RSA calculations
Explain hashes, digital signatures, firewalls and VPNs
""", r"""
Shift (Caesar) cipher :: C=(P+k)\bmod26,\qquad P=(C-k)\bmod26
XOR (stream) cipher :: C=P\oplus K,\qquad P=C\oplus K
Key space :: \text{keys}=2^n
Average brute-force time :: t=\frac{2^{n-1}}{\text{keys tried per second}}
Keys for n users :: \text{symmetric}=\frac{n(n-1)}{2},\qquad\text{public-key}=2n
Diffie-Hellman exchange :: A=g^a\bmod p,\qquad B=g^b\bmod p,\qquad K=B^a\bmod p=A^b\bmod p
RSA keys :: n=pq,\qquad\varphi=(p-1)(q-1),\qquad ed\bmod\varphi=1
RSA encryption and decryption :: C=M^e\bmod n,\qquad M=C^d\bmod n
""", r"""
A network is useful because anyone can reach it, and dangerous for the same reason. Security keeps the right people in and the wrong people out.

# 5.1 Goals and threats
| Goal | Meaning | Main tool
| Confidentiality | only the right people can read it | encryption
| Integrity | nobody changed it | hash
| Availability | it works when needed | redundancy, filtering
| Authentication | the other side is who it says | passwords, certificates
| Nonrepudiation | the sender cannot deny it | digital signature

| Attack | What it does
| Virus, worm | a virus rides on a file; a worm spreads by itself
| Trojan horse | harmful code inside a useful-looking program
| Spyware | reports what the user does
| Phishing | a false message tricks a person into giving a password
| Denial of service (DoS) | floods a server so that real users cannot get in
| Man in the middle | reads or changes traffic between two parties
| Spoofing | uses a false address

# 5.2 Classical ciphers
**Plaintext** goes in, **ciphertext** comes out, and the **key** controls the change. A **substitution** cipher replaces letters. A **transposition** cipher keeps the letters and changes their order.
@Shift (Caesar) cipher
where: P = plaintext letter as a number (A = 0 … Z = 25) ; C = ciphertext letter ; k = key
ex: a shift cipher
Encrypt DATA with k = 5.
$ D=3\to8=I,\quad A=0\to5=F,\quad T=19\to24=Y,\quad A\to F
ans: IFYF. With only 25 useful keys, it is broken by trying them all.
Digital systems use XOR, because the same operation encrypts and decrypts.
@XOR (stream) cipher
If the key is random, as long as the message, and never used twice (a **one-time pad**), the cipher cannot be broken.

# 5.3 Symmetric-key encryption
Both sides share **one secret key**. It is fast, so it is used for the data itself.
| Cipher | Key (bits) | Notes
| DES | 56 | 64-bit blocks; now too weak
| 3DES | 112 or 168 | DES three times; being retired
| AES | 128, 192, 256 | 128-bit blocks; the present standard
| RC4 | 40 to 2048 | stream cipher; no longer trusted
@Key space
@Average brute-force time
ex: breaking DES
A machine tries 10⁹ keys per second. How long does a 56-bit key last on the average?
$ t&=\frac{2^{55}}{10^9}=‹2**55/1e9›\ \mathrm s=‹2**55/1e9/86400›\ \text{days}
ans: ‹sci(2**55/1e9/86400,3)› days, and far less on many machines working together. Each extra bit doubles the time.
The weak point is sharing the key safely, and the number of keys.
@Keys for n users

# 5.4 Public-key encryption
Each user has two keys. The **public key** is given to everybody. The **private key** is kept secret. What one key locks, only the other opens.
!keys | Symmetric and public-key encryption. | 600
**Diffie-Hellman** lets two people agree on a secret over an open line.
@Diffie-Hellman exchange
where: p = a prime number ; g = the base (both are public) ; a,\ b = the secret numbers of the two users
ex: Diffie-Hellman
p = 23, g = 5, a = 6, b = 15.
$ A&=5^6\bmod23=8,\qquad B=5^{15}\bmod23=19
$ K&=19^6\bmod23=2,\qquad8^{15}\bmod23=2
ans: both get K = 2, which was never sent
**RSA** depends on how hard it is to factor a large number.
@RSA keys
@RSA encryption and decryption
where: (e, n) = the public key ; (d, n) = the private key ; M = the message as a number smaller than n
ex: a toy RSA
p = 5, q = 11 and e = 3. Encrypt M = 9.
$ n&=55,\qquad\varphi=4(10)=40
$ 3d\bmod40&=1\ \Rightarrow\ d=27
$ C&=9^3\bmod55=729\bmod55=14
$ M&=14^{27}\bmod55=9
ans: C = 14. Real keys have 2048 bits or more.
Public-key methods are slow. In practice (for example in **SSL/TLS**, the lock in a browser) they are used only to exchange a symmetric **session key**, and AES then encrypts the data.

# 5.5 Hashes and signatures
A **hash** (SHA-256, or the older MD5 and SHA-1) turns a message of any length into a short fixed number. A tiny change in the message gives a completely different hash, and the message cannot be found from it.
A **digital signature** is the hash of the message encrypted with the sender's **private** key. Anyone can check it with the **public** key. A **certificate** from a trusted authority proves whose public key it is.

# 5.6 Protecting the network
- **Firewall**: lets packets in or out by rules on addresses, ports and connection state.
- **IDS / IPS**: detects or stops suspicious traffic.
- **VPN**: an encrypted tunnel through the public Internet, usually with IPsec or TLS.
- **Wi-Fi security**: WEP is broken; use WPA2 or WPA3, which use AES.
- **NAT**: hides private addresses behind one public address.
- **Physical**: fiber is harder to tap than copper or radio.

tip: Key ideas
- Symmetric: one shared key, fast. Public-key: two keys, slow.
- Encrypt with the receiver's public key; sign with your own private key.
- Each extra key bit doubles the work.
- Hash = integrity. Signature = integrity + identity.

trap:
- Encrypting with your own private key to keep a secret. Everyone has your public key.
- Finding d with mod n. It is mod φ.
- Thinking that a hash can be decrypted.
- Taking 2ⁿ as the average number of tries. It is half of that.
""", r"""
Encryption mainly protects the :: confidentiality of data :: availability of data :: bit rate :: routing :: Only someone with the key can read it.
A system in which both sides use the same key is called :: symmetric :: public-key :: asymmetric :: hashing :: DES and AES are symmetric.
To send Ana a secret message with public-key encryption, you encrypt it with :: Ana's public key :: Ana's private key :: your private key :: your public key :: Only her private key can open it.
A digital signature is made with the :: sender's private key :: sender's public key :: receiver's public key :: receiver's private key :: Anyone can check it with the sender's public key.
Which is a one-way function that gives a fixed-length result? :: Hash :: AES :: RSA :: XOR cipher :: SHA-256 always gives 256 bits.
How long is the key of DES? :: 56 bits :: 64 bits :: 128 bits :: 256 bits :: The block is 64 bits long; 8 of the key bits are parity.
Which cipher is the present standard for symmetric encryption? :: AES :: DES :: RC4 :: Caesar :: It uses 128, 192 or 256-bit keys.
An attack that floods a server so that others cannot use it is :: denial of service :: phishing :: spoofing :: a Trojan horse :: It attacks availability.
A false e-mail that tricks people into giving their password is :: phishing :: a worm :: a firewall :: a brute-force attack :: It attacks the person and not the computer.
A device that lets packets pass or not according to rules is a :: firewall :: repeater :: hub :: modem :: It looks at addresses, ports and connection state.
An encrypted tunnel through the public Internet is a :: VPN :: LAN :: DoS :: hash :: It usually uses IPsec or TLS.
The security of RSA depends on the difficulty of :: factoring a large number :: adding large numbers :: finding a hash :: guessing a password :: n = pq is public, but p and q are not.
Diffie-Hellman is used to :: agree on a secret key over an open channel :: sign documents :: compress data :: detect bit errors :: Only g, p, A and B travel on the line.
Malware that spreads by itself without attaching to a file is a :: worm :: virus :: Trojan horse :: cookie :: A virus needs a host file.
Why does TLS switch to AES after the first exchange? :: Symmetric encryption is much faster :: AES has two keys :: RSA cannot encrypt numbers :: AES needs no key :: Public-key methods only protect the session key.
""")

@c.t(5)
def cae(r):
    w, k = r.choice(WORDS), r.randint(2, 20); e = r.random() < .6; a, b = (w, caes(w, k)) if e else (caes(w, k), w)
    return Mc((r"Encrypt ‹a› with a shift cipher, \(k=‹k›\)." if e else r"‹a› was made by a shift cipher with \(k=‹k›\). Decrypt it."), [b, caes(b, 1), caes(a, -k) if e else caes(a, k), caes(b, -1), caes(b, 2)], r"Move each letter ‹k› places ‹'forward' if e else 'back'›, going round after ‹'Z' if e else 'A'›. For example, ‹a[0]› becomes ‹b[0]›.")
@c.t(5)
def caek(r):
    w, k = r.choice(WORDS), r.randint(2, 24); e = caes(w, k); return N(r"A shift cipher turns ‹w› into ‹e›. Find the key k.", k, [26 - k if k != 13 else 12, k + 1, k - 1, k + 3], "", r"‹w[0]› is letter ‹ABC.index(w[0])› and ‹e[0]› is letter ‹ABC.index(e[0])› (A = 0). \(k=(‹ABC.index(e[0])›-‹ABC.index(w[0])›)\bmod26=\)‹ANS›.")
@c.t(5)
def xorc(r):
    a, k = rb(r, 8), rb(r, 8); x = bits(int(a, 2) ^ int(k, 2), 8); n = bits(255 - int(x, 2), 8); o = bits(int(a, 2) | int(k, 2), 8); d = bits(int(a, 2) & int(k, 2), 8); e = r.random() < .5
    return Mc((r"Encrypt ‹tt(a)› with the key ‹tt(k)› and XOR." if e else r"The ciphertext ‹tt(a)› was made with the XOR key ‹tt(k)›. Find the plaintext."), [tt(x), tt(n), tt(o), tt(d), tt(flip(x, 0))], r"XOR bit by bit: equal bits give 0 and different bits give 1. The result is ‹tt(x)›. The same step encrypts and decrypts.")
@c.t(5)
def kspc(r):
    n = r.choice([8, 16, 24, 32, 40, 56]); m = r.choice([1, 2, 3, 4, 8, 10]); k = r.random() < .5; v = 2.0 ** m if k else 2.0 ** n
    return N((r"A key is made ‹m› bit‹'' if m==1 else 's'› longer. How many times harder is a brute-force attack?" if k else r"How many different keys does a ‹n›-bit key give?"), v, [2 * m if m > 2 else 8 * m, m * m if m > 4 else 16 * m, 2.0 ** (m + 1), 10.0 ** m] if k else [2 * n, n * n, 2.0 ** (n - 1), 10.0 ** (n / 4)], "", r"Each bit doubles the number of keys. \(2^{‹m if k else n›}=\)‹ANS›.")
@c.t(5)
def brut(r):
    n, R = r.choice([32, 40, 48, 56, 64]), r.choice([1e6, 1e8, 1e9, 1e10, 1e12]); s = 2.0 ** (n - 1) / R; f, u = (1, "s") if s < 600 else (3600, "h") if s < 3e5 else (86400, r"days") if s < 1e8 else (3.156e7, "years"); v = s / f
    return N(r"A machine tries \(‹R›\) keys per second. Find the average time to break a ‹n›-bit key.", v, [2 * v, v / 2, v * 10, v / 60], u, r"On the average half of the keys must be tried. \(t=\frac{2^{‹n-1›}}{‹R›}=‹s›\) s. The answer is ‹ANS›.", 3)
@c.t(5)
def nkey(r):
    n = r.randint(5, 60); k = r.random() < .6; v = n * (n - 1) / 2 if k else 2 * n
    return N(r"‹n› people want private talks in every pair. How many keys are needed in all with ‹'symmetric' if k else 'public-key'› encryption?", v, [2 * n if k else n * (n - 1) / 2, n * (n - 1), n, n * n], "", r"One key for each pair: \(\frac{‹n›(‹n-1›)}{2}=\)‹ANS›." if k else r"Each person has a public and a private key: \(2(‹n›)=\)‹ANS›.", 6)
@c.t(5)
def dhA(r):
    p, g = r.choice([(23, 5), (11, 2), (13, 2), (17, 3), (19, 2), (29, 2)]); a = r.randint(3, p - 3); v = pow(g, a, p)
    return N(r"In a Diffie-Hellman exchange \(p=‹p›\) and \(g=‹g›\). Ana's secret number is \(a=‹a›\). What does she send?", v, [(g * a) % p if (g * a) % p != v else v + 2, (v + 1) % p, pow(a, g, p) if pow(a, g, p) != v else v + 3, (v + 4) % p + 1], "", r"\(A=g^a\bmod p=‹g›^{‹a›}\bmod‹p›=‹g**a›\bmod‹p›=\)‹ANS›.".replace("‹g**a›", "(" + str(g ** a) + ")"))
@c.t(5)
def dhK(r):
    p, g = r.choice([(23, 5), (11, 2), (13, 2), (17, 3), (19, 2)]); a, b = r.sample(range(2, p - 2), 2); A, B = pow(g, a, p), pow(g, b, p); K = pow(B, a, p)
    if K in (1,) or B == A: return dhK(r)
    return N(r"In a Diffie-Hellman exchange with \(p=‹p›\) and \(g=‹g›\), your secret number is \(a=‹a›\) and you receive \(B=‹B›\). Find the shared key.", K, [A, (A * B) % p, B, (K + 2) % p, (K + 5) % p + 1], "", r"\(K=B^a\bmod p=‹B›^{‹a›}\bmod‹p›=\)‹ANS›.")
PQ = [(3, 11, 7), (3, 11, 3), (5, 11, 3), (5, 11, 7), (3, 7, 5), (5, 7, 5), (7, 11, 7), (3, 17, 5), (5, 13, 5), (7, 13, 5)]
@c.t(5)
def rsaC(r):
    p, q, e = r.choice(PQ); n = p * q; M = r.randint(2, min(n - 2, 14)); v = pow(M, e, n)
    if v == M: return rsaC(r)
    return N(r"An RSA public key is \(e=‹e›,\ n=‹n›\). Encrypt \(M=‹M›\).", v, [(M * e) % n, pow(M, e, (p - 1) * (q - 1)), (v + 3) % n, M, (v + 7) % n], "", r"\(C=M^e\bmod n=‹M›^{‹e›}\bmod‹n›=" + str(M ** e) + r"\bmod‹n›=\)‹ANS›.")
@c.t(5)
def rsad(r):
    p, q, e = r.choice(PQ); n, f = p * q, (p - 1) * (q - 1)
    if gcd(e, f) != 1: return rsad(r)
    d = pow(e, -1, f); 
    if d == e: return rsad(r)
    return N(r"RSA uses \(p=‹p›\), \(q=‹q›\) and \(e=‹e›\). Find the private exponent d.", d, [n - e, f - e if f - e != d else f + 1, e, d + 2, pow(e, -1, n) if gcd(e, n) == 1 else d - 1], "", r"\(\varphi=(‹p›-1)(‹q›-1)=‹f›\). Find d so that \(‹e›d\bmod‹f›=1\). \(‹e›(‹d›)=‹e*d›=‹(e*d-1)//f›(‹f›)+1\). \(d=\)‹ANS›.")
@c.t(5)
def rsaf(r):
    p, q = r.sample([3, 5, 7, 11, 13, 17, 19, 23], 2); k = r.random() < .5; v = (p - 1) * (q - 1) if k else p * q
    return N(r"RSA is set up with the primes \(p=‹p›\) and \(q=‹q›\). Find ‹chr(92)+'(\\varphi(n)'+chr(92)+')' if k else 'the modulus n'›.", v, [p * q if k else (p - 1) * (q - 1), p + q, (p + 1) * (q + 1), (p - 1) * q], "", r"\(\varphi=(‹p›-1)(‹q›-1)=\)‹ANS›." if k else r"\(n=pq=‹p›(‹q›)=\)‹ANS›.")
@c.t(5)
def trn(r):
    w = "".join(r.sample(WORDS, 2)); w = (w + "XXXX")[:12 if len(w) <= 12 else 16]; k = 4; rows = [w[i:i + k] for i in range(0, len(w), k)]; rd = lambda o: "".join(x[j] for j in o for x in rows); o = [0, 1, 2, 3]; r.shuffle(o); key = " ".join(str(o.index(i) + 1) for i in range(4))
    return Mc(r"A transposition cipher writes ‹w› in rows of 4 and reads the columns in the order ‹'-'.join(str(i+1) for i in o)›. Find the ciphertext.", [rd(o), rd(o[::-1]), rd([1, 0, 3, 2] if o != [1, 0, 3, 2] else [3, 2, 1, 0]), w[::-1], rd([2, 0, 3, 1])], r"The rows are ‹', '.join(rows)›. Read column ‹o[0]+1› downward first, then the others in order.")

# ---------------------------------------------------------------- M6
def ip(v): return ".".join(str(v >> s & 255) for s in (24, 16, 8, 0))
def mask(p): return (2 ** 32 - 1) ^ (2 ** (32 - p) - 1)
LAY = {"Physical": 1, "Data link": 2, "Network": 3, "Transport": 4, "Session": 5, "Presentation": 6, "Application": 7}
c.module(6, "Layered architectures: OSI, SNA and TCP/IP", "OSI, SNA, TCP/IP", "Tomasi: Introduction to Data Communications; Frenzel Ch. 11, 15", r"""
Give the function of each OSI layer and the name of its data unit
Compare OSI with SNA and TCP/IP
Explain encapsulation and find its overhead
Work with IPv4 addresses, masks and subnets
""", r"""
Encapsulation efficiency :: \eta=\frac{\text{user data}}{\text{user data}+\text{all headers and trailers}}\times100\%
Subnet mask of prefix /p :: p\ \text{ones followed by}\ (32-p)\ \text{zeros}
Network address :: \text{network}=\text{address AND mask}
Usable hosts in a subnet :: 2^{32-p}-2
Number of subnets :: 2^{s},\qquad s=\text{borrowed bits}
Address space :: \text{IPv4: }2^{32}\approx4.3\times10^9,\qquad\text{IPv6: }2^{128}\approx3.4\times10^{38}
Fragments of a packet :: \text{fragments}=\left\lceil\frac{\text{data bytes}}{\text{MTU}-\text{IP header}}\right\rceil
""", r"""
A network is too complicated to design in one piece, so the work is cut into **layers**. Each layer serves the one above it and uses the one below it. A layer can be changed without touching the others.

# 6.1 The OSI model
!osi | The OSI, TCP/IP and SNA models side by side. | 640
| Layer | Job | Data unit | Examples
| 7 Application | services for programs and users | data | HTTP, FTP, SMTP, DNS
| 6 Presentation | format, code, compression, encryption | data | ASCII, JPEG, TLS
| 5 Session | starts, manages and ends the dialogue; log-on | data | NetBIOS, RPC
| 4 Transport | end-to-end delivery, segmenting, flow control | segment | TCP, UDP
| 3 Network | logical addresses and routing | packet | IP, ICMP; router
| 2 Data link | frames, physical addresses, error detection on one link | frame | Ethernet, HDLC; switch, bridge
| 1 Physical | bits, voltages, connectors, cables | bits | RS-232, cables; hub, repeater
From layer 1 up, a memory aid is "**P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way".
Layers 1 to 3 belong to the network. Layers 5 to 7 belong to the user. Layer 4 joins the two.
Layers with the same number in two machines are **peers**. They talk with **protocol data units** (PDUs).

# 6.2 Encapsulation
Going down, each layer puts its own **header** in front of the data (and layer 2 also adds a trailer). Going up, each layer removes one.
!encap | Encapsulation of user data in TCP, IP and Ethernet. | 600
@Encapsulation efficiency
ex: a short message
100 bytes of data go in TCP (20), IP (20) and Ethernet (18).
$ \eta&=\frac{100}{100+20+20+18}\times100=63.3\%
ans: 63.3%. With 1460 bytes of data it is 96.2%.

# 6.3 SNA
IBM's **Systems Network Architecture** (1974) came before OSI and also has seven layers: physical control, data link control (SDLC), path control, transmission control, data flow control, presentation services and transaction services. It was made for terminals around a mainframe.

# 6.4 TCP/IP
The Internet model came from the United States Department of Defense. It has four layers (some books draw five).
| TCP/IP layer | OSI layers | Protocols
| Application | 5, 6, 7 | HTTP, FTP, SMTP, DNS, Telnet
| Transport (host to host) | 4 | TCP, UDP
| Internet | 3 | IP, ICMP, ARP
| Network access | 1, 2 | Ethernet, Wi-Fi, PPP
- **TCP** is connection-oriented. It numbers the bytes, acknowledges them, sends lost ones again and controls the flow. Its header has at least 20 bytes.
- **UDP** is connectionless. It just sends. Its header has only 8 bytes, which suits voice, video and DNS.
A **port number** (16 bits) tells which program gets the data: 20/21 FTP, 22 SSH, 23 Telnet, 25 SMTP, 53 DNS, 80 HTTP, 443 HTTPS.
**ARP** finds the physical (MAC) address that belongs to an IP address. **DNS** finds the IP address that belongs to a name.

# 6.5 IPv4 addresses
An IPv4 address has 32 bits, written as four decimal numbers. The first part names the **network**, the rest names the **host**.
| Class | First number | Default prefix | Hosts in each network
| A | 1–126 | /8 | 16 777 214
| B | 128–191 | /16 | 65 534
| C | 192–223 | /24 | 254
| D | 224–239 | none | multicast
| E | 240–255 | none | experimental
Private addresses are 10.x.x.x, 172.16–31.x.x and 192.168.x.x. 127.0.0.1 is the machine itself.
A **mask** (or a prefix such as /26) shows where the network part ends.
@Subnet mask of prefix /p
@Network address
@Usable hosts in a subnet
Two addresses are lost: all host bits 0 is the network itself, and all host bits 1 is the **broadcast** address.
@Number of subnets
ex: a subnet
For 192.168.10.77/26 find the mask, the network, the broadcast address and the number of hosts.
$ \text{mask}&=255.255.255.192\quad(256-192=64\text{ addresses in a block})
$ 77&\text{ lies in the block }64\text{ to }127
$ \text{hosts}&=2^{32-26}-2=62
ans: network 192.168.10.64, broadcast 192.168.10.127, 62 hosts
@Address space
IPv6 is written as eight groups of four hexadecimal digits, for example 2001:db8::1, where :: stands for a run of zeros.
A packet that is larger than the link allows (the MTU, 1500 bytes for Ethernet) is cut into fragments.
@Fragments of a packet

tip: Key ideas
- Segment, packet, frame, bits: layers 4, 3, 2, 1.
- Switch = layer 2 (MAC). Router = layer 3 (IP).
- TCP is reliable; UDP is quick.
- Hosts = 2^(host bits) − 2.

trap:
- Forgetting to subtract the 2 reserved addresses.
- Putting encryption and compression in the application layer. They belong to presentation.
- Mixing up a MAC address (48 bits) with an IP address (32 bits).
- Counting the layers from the top. Layer 1 is physical.
""", r"""
Which OSI layer chooses the route of a packet? :: Network :: Transport :: Data link :: Session :: Routers work at layer 3.
Which OSI layer changes data formats, compresses and encrypts? :: Presentation :: Application :: Session :: Transport :: It is layer 6.
Which OSI layer gives end-to-end reliable delivery? :: Transport :: Network :: Physical :: Presentation :: TCP works here.
The data unit of the data link layer is the :: frame :: packet :: segment :: bit :: It has a header and a trailer.
A switch that uses MAC addresses works at layer :: 2 :: 1 :: 3 :: 4 :: The data link layer.
Which TCP/IP protocol is connectionless and has an 8-byte header? :: UDP :: TCP :: FTP :: HTTP :: It gives no acknowledgment.
SNA was developed by :: IBM :: the ISO :: the Department of Defense :: AT&T :: It was announced in 1974.
Which protocol finds the MAC address that belongs to an IP address? :: ARP :: DNS :: ICMP :: SMTP :: Address Resolution Protocol.
Which protocol changes a name such as www.example.com into an IP address? :: DNS :: ARP :: DHCP :: Telnet :: Domain Name System.
How long is an IPv6 address? :: 128 bits :: 32 bits :: 48 bits :: 64 bits :: IPv4 has 32 bits.
Adding a header at each layer on the way down is called :: encapsulation :: segmentation :: polling :: routing :: The receiver removes them in the opposite order.
Which OSI layer handles log-on and manages the dialogue between users? :: Session :: Transport :: Application :: Network :: It is layer 5.
Voltage levels and connectors are defined in the :: physical layer :: data link layer :: network layer :: session layer :: RS-232 is an example.
Which address of a subnet has all its host bits equal to 1? :: The broadcast address :: The network address :: The first host :: The loopback address :: It reaches every host in the subnet.
""")

@c.t(6)
def laywho(r):
    q, a = r.choice([("IP", "Network"), ("a router", "Network"), ("TCP", "Transport"), ("UDP", "Transport"), ("a switch", "Data link"), ("Ethernet framing", "Data link"), ("HDLC", "Data link"), ("RS-232", "Physical"), ("a hub", "Physical"), ("a repeater", "Physical"), ("HTTP", "Application"), ("SMTP", "Application"), ("DNS", "Application"), ("data compression", "Presentation"), ("conversion from ASCII to EBCDIC", "Presentation"), ("the log-on procedure", "Session")])
    o = [x for x in LAY if x != a]; r.shuffle(o); f = lambda x: f"{x} (layer {LAY[x]})"
    return Mc("At which OSI layer does ‹q› belong?", [f(a), *[f(x) for x in o[:3]]], "‹q[0].upper()+q[1:]› works at the ‹a.lower()› layer.")
@c.t(6)
def pduq(r):
    k = r.choice([("Transport", "segment"), ("Network", "packet"), ("Data link", "frame"), ("Physical", "bit")]); return Mc(r"What is the data unit of the ‹k[0].lower()› layer called?", [k[1].capitalize()] + [x.capitalize() for x in ("segment", "packet", "frame", "bit") if x != k[1]], "From layer 4 down: segment, packet, frame, bits.")
@c.t(6)
def ence(r):
    d = r.choice([40, 64, 100, 160, 200, 256, 512, 1000, 1460]); t = r.random() < .6; h = (20 if t else 8) + 20 + 18; v = 100 * d / (d + h)
    return N(r"‹d› bytes of data go in ‹'TCP (20 bytes)' if t else 'UDP (8 bytes)'›, IP (20 bytes) and Ethernet (18 bytes). Find the efficiency.", v, [100 * d / (d + 20), 100 * (d - h) / d if d > h else 100 * h / (d + h), 100 * d / (d + h + 40), 100 * d / (d + 2 * h)], r"\%", r"The headers add \(‹20 if t else 8›+20+18=‹h›\) bytes. \(\eta=\frac{‹d›}{‹d+h›}\times100=\)‹ANS›.")
@c.t(6)
def hosts(r):
    p = r.choice([16, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]); v = 2 ** (32 - p) - 2; f = lambda x: L(f"{x:,}".replace(",", r"\,"))
    return Mc(r"How many usable host addresses does a /‹p› subnet have?", [f(v), f(v + 2), f(2 ** (32 - p + 1) - 2), f(2 * (32 - p)), f(2 ** (32 - p - 1) - 2)], r"There are \(32-‹p›=‹32-p›\) host bits. \(2^{‹32-p›}-2\) is ‹f(v)›.")
@c.t(6)
def pfor(r):
    h = r.choice([5, 10, 12, 20, 25, 30, 50, 60, 100, 120, 200, 400, 500, 1000]); b = 2
    while 2 ** b - 2 < h: b += 1
    p = 32 - b; f = lambda x: f"/{x}"; return Mc(r"What is the longest prefix (smallest subnet) that still holds ‹h› hosts?", [f(p), f(p + 1), f(p - 1), f(b), f(p - 2)], r"\(2^{‹b›}-2=‹2**b-2›\ge‹h›\), but \(2^{‹b-1›}-2=‹2**(b-1)-2›\) is too few. With ‹b› host bits the prefix is /‹p›.")
@c.t(6)
def mskq(r):
    p = r.choice([9, 12, 17, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30]); return Mc(r"Write the subnet mask for the prefix /‹p›.", [ip(mask(p)), ip(mask(p + 1)), ip(mask(p - 1)), ip(mask(p) ^ (2 ** 32 - 1)), ip(mask(p - 2))], r"‹p› ones, then ‹32-p› zeros. In dotted form this is ‹ip(mask(p))›.")
@c.t(6)
def netq(r):
    p = r.choice([20, 22, 25, 26, 27, 28, 29]); a = (r.choice([10, 172, 192, 200]) << 24) | (r.choice([16, 168, 20]) << 16) | (r.randint(1, 250) << 8) | r.randint(5, 250); m = mask(p); nw = a & m; bc = nw | (m ^ (2 ** 32 - 1)); k = r.random() < .5; A = nw if k else bc; b = 2 ** (32 - p)
    if a in (nw, bc): return netq(r)
    o = [bc if k else nw, a & mask(24), (a & mask(24)) | 255, nw + b if k else bc - b, nw + 1 if k else bc - 1, bc + b]
    return Mc(r"A host has the address ‹ip(a)›/‹p›. Find the ‹'network' if k else 'broadcast'› address of its subnet.", [ip(A), *[ip(x) for x in o if x != A]], r"The mask is ‹ip(m)›. The subnet runs from ‹ip(nw)› (network) to ‹ip(bc)› (broadcast).")
@c.t(6)
def subn(r):
    p, q = r.choice([(24, 26), (24, 27), (24, 28), (16, 20), (16, 24), (8, 16), (22, 25), (20, 23), (16, 19)]); v = 2 ** (q - p)
    return N(r"A /‹p› network is divided into /‹q› subnets. How many subnets are there?", v, [2 * (q - p) if 2 * (q - p) != v else v + 2, v / 2, 2 * v, v - 2, q - p], "", r"‹q-p› bits are borrowed. \(2^{‹q-p›}=\)‹ANS›.")
@c.t(6)
def clsq(r):
    k, a, b = r.choice([("A", 1, 126), ("B", 128, 191), ("C", 192, 223), ("D", 224, 239)]); x = r.randint(a, b); s = f"{x}.{r.randint(1,250)}.{r.randint(1,250)}.{r.randint(1,250)}"
    return Mc(r"What is the class of the address ‹s›?", ["Class " + k] + ["Class " + y for y in "ABCD" if y != k], "The first number is ‹x›. Class A is 1–126, B is 128–191, C is 192–223 and D (multicast) is 224–239.")
@c.t(6)
def bdot(r):
    v = [r.randint(1, 254) for _ in range(2)]; w = [r.choice([192, 172, 10, 200]), r.choice([168, 16, 0, 20])] + v; f = lambda q: ".".join(map(str, q)); s = " ".join(tt(bits(x, 8)) for x in w)
    return Mc(r"Write the address ‹s› in dotted decimal.", [f(w), f([w[0], w[1], v[1], v[0]]), f([w[0], w[1], v[0] ^ 1, v[1]]), f([w[0], w[1], v[0], v[1] ^ 8]), f([w[0] ^ 2, w[1], v[0], v[1]])], "Change each group of 8 bits to decimal: ‹f(w)›.")
@c.t(6)
def frag(r):
    m, s = r.choice([1500, 1500, 576, 1006]), r.choice([3000, 4000, 5000, 8000, 10000]); q = m - 20; q8 = q // 8 * 8; v = math.ceil(s / q8)
    return N(r"‹s› bytes of data must cross a link with an MTU of ‹m› bytes. Each fragment carries a 20-byte IP header. How many fragments are needed?", v, [v - 1, v + 1, math.ceil(s / m) if math.ceil(s / m) != v else v + 2, v + 3], "", r"Each fragment carries \(‹m›-20=‹q›\) bytes at most‹'' if q==q8 else ' ('+str(q8)+' after rounding down to a multiple of 8)'›. \(\frac{‹s›}{‹q8›}=‹s/q8›\). Round up: ‹ANS›.")
@c.t(6)
def portq(r):
    P = {"HTTP": 80, "HTTPS": 443, "SMTP": 25, "DNS": 53, "SSH": 22, "Telnet": 23, "FTP control": 21}; k = r.choice(list(P)); o = [P[x] for x in P if x != k]; return N(r"Which well-known port number does ‹k› use?", P[k], r.sample(o, 4), "", "‹k› uses port ‹ANS›.")

# ---------------------------------------------------------------- M7
def stuff(b):
    o, n = "", 0
    for x in b:
        o += x; n = n + 1 if x == "1" else 0
        if n == 5: o += "0"; n = 0
    return o
b3 = lambda v: bits(v % 8, 3)
c.module(7, "Character-oriented and bit-oriented protocols", "Link protocols", "Tomasi: Data-Link Protocols and Data Communications Networks", r"""
Explain line discipline, flow control and error control on a data link
Describe XMODEM, BSC, SDLC and HDLC frames
Read and build SDLC control fields, and use bit stuffing
Find the efficiency of stop-and-wait and sliding-window links
""", r"""
Ratio of propagation to frame time :: a=\frac{t_p}{t_f}
Stop-and-wait efficiency :: U=\frac{1}{1+2a}
Sliding-window efficiency :: U=\begin{cases}1&W\ge1+2a\\ \dfrac{W}{1+2a}&W\lt1+2a\end{cases}
Largest windows :: \text{go-back-N: }W=2^k-1,\qquad\text{selective repeat: }W=2^{k-1}
Zero-bit insertion :: \text{after five consecutive 1s insert a 0}
SDLC flag :: 01111110=\mathrm{7E}_{16}
SDLC information frame :: n_r\,(3)\;\;P/F\;\;n_s\,(3)\;\;0
SDLC supervisory frame :: n_r\,(3)\;\;P/F\;\;\text{code}\,(2)\;\;01
Effective rate with errors :: R_{eff}=f_b\,U\,(1-P_{frame})
""", r"""
The physical layer only moves bits. The **data-link protocol** makes a link reliable. It decides who may send (**line discipline**), how fast (**flow control**), and what to do about errors (**error control**).

# 7.1 Line discipline
- **ENQ/ACK**: for two stations. "Are you ready?" "Yes." Send. "End."
- **Poll/select**: for a primary with several secondaries. A **poll** asks a secondary if it has something to send. A **selection** asks if it is ready to receive.

# 7.2 Flow control and ARQ
**Stop and wait**: send one frame, then wait for its ACK. It is simple, but the line is idle while waiting.
@Ratio of propagation to frame time
@Stop-and-wait efficiency
where: t_p = one-way propagation time ; t_f = time to send one frame
**Sliding window**: up to W frames may be sent before an ACK is needed. The frames carry numbers.
@Sliding-window efficiency
!window | Stop and wait compared with a sliding window. | 600
- **Go-back-N**: after an error, send the bad frame and all later ones again.
- **Selective repeat**: send only the bad frame again. The receiver needs buffers.
With k-bit numbers the window is limited, or an old frame could be taken for a new one.
@Largest windows
ex: a satellite link
1000-bit frames at 64 kbps over a satellite (t_p = 270 ms).
$ t_f&=\frac{1000}{64\,000}=15.63\ \mathrm{ms},\qquad a=\frac{270}{15.63}=17.28
$ U&=\frac{1}{1+2(17.28)}=2.81\%\quad\text{(stop and wait)}
$ U&=\frac{7}{35.56}=19.7\%\quad(W=7)
ans: 2.8% and 19.7%. A satellite needs a window of at least 36.
Frames lost to errors must be sent again, so they take away from the rate as well.
@Effective rate with errors
where: P_{frame} = the chance that a frame has an error

# 7.3 Character-oriented protocols
The frame is read as a string of characters, and special characters (SOH, STX, ETX, ACK, NAK, EOT) control the link.
**XMODEM** (asynchronous): SOH, block number, its complement, 128 bytes of data, and a checksum byte. It uses stop and wait. YMODEM has blocks of 1024 bytes.
**BSC** (bisync, IBM): synchronous, half duplex, stop and wait.
| SYN SYN | SOH | heading | STX | text (up to 256) | ETX or ETB | BCC
| two or more | start of heading | addresses, block number | start of text | user data | end | check
BSC answers good blocks with ACK 0 and ACK 1 in turn. If the text may contain control characters by accident, **transparent** mode is used: DLE STX … DLE ETX.

# 7.4 Bit-oriented protocols: SDLC and HDLC
Here the place of the bits in the frame gives them their meaning, and not a character code. **SDLC** came from IBM; **HDLC** is the ISO version, and LAPB, LAPD and PPP came from it.
!sdlc | The SDLC frame. | 600
| Field | Bits | Use
| Flag | 8 | 01111110; marks the start and the end
| Address | 8 | the **secondary** station; FF is a broadcast, 00 is the null address
| Control | 8 | type of frame and numbers
| Information | any multiple of 8 | user data; not in every frame
| FCS | 16 | CRC-16
@SDLC flag
The flag must never appear inside the data. So the sender inserts a zero, and the receiver removes it.
@Zero-bit insertion
ex: bit stuffing
Send the data 0111111011111100.
$ &011111\,\mathbf0\,1011111\,\mathbf0\,100
ans: two zeros are inserted: 011111010111110100. The receiver drops the 0 after any five 1s.

# 7.5 The SDLC control field
Tomasi writes the bits from b₀ to b₇, left to right.
@SDLC information frame
@SDLC supervisory frame
where: n_s = number of the frame being sent ; n_r = number of the next frame expected, so it confirms all frames up to n_r − 1 ; P/F = poll bit from the primary, final bit from the secondary
| Last bits | Frame
| 0 | information (I)
| 01 | supervisory (S)
| 11 | unnumbered (U)

| Code b₄b₅ | Supervisory meaning
| 00 | RR, ready to receive
| 01 | RNR, not ready to receive
| 10 | REJ, reject: send again from n_r
Unnumbered frames set up and end the link: SNRM, UA, DISC, FRMR and others.
ex: building a control field
The primary sends frame 3, polls, and confirms frames up to 4.
$ n_r&=5=101,\qquad P=1,\qquad n_s=3=011
$ \text{field}&=101\;1\;011\;0
ans: 10110110 = B6 (hex)
With 3-bit numbers, at most 7 frames can wait for an acknowledgment.
SDLC keeps the clock alive with **NRZI (invert on zero)**: the line changes state at each 0 and stays the same at each 1. Zero insertion makes sure that a 0 comes at least every six bits.

tip: Key ideas
- n_r = the next frame I expect. It confirms everything before it.
- Five 1s, then a stuffed 0.
- Last bits: 0 = I, 01 = S, 11 = U.
- U = 1/(1 + 2a) for stop and wait.

trap:
- Reading n_r as the last frame received. It is one more.
- Stuffing after six 1s. It is after five, whatever the next bit is.
- Letting U go above 1 when the window is large.
- Using the round-trip time as t_p.
""", r"""
Which data-link function decides which station may send? :: Line discipline :: Flow control :: Error control :: Framing :: ENQ/ACK and poll/select are its two methods.
In a poll, the primary asks a secondary :: whether it has data to send :: whether it is ready to receive :: to go off line :: to change speed :: The other question is a selection.
In stop-and-wait flow control, the sender :: waits for an ACK after every frame :: sends seven frames at a time :: never waits :: sends only NAKs :: It is simple but slow on long links.
In go-back-N, after an error the sender repeats :: the bad frame and all frames after it :: only the bad frame :: all frames since the call began :: nothing :: Selective repeat sends only the bad frame.
BSC is a :: character-oriented protocol :: bit-oriented protocol :: network-layer protocol :: modulation method :: Control characters mark the parts of its frame.
SDLC is a :: bit-oriented protocol :: character-oriented protocol :: asynchronous protocol :: code for characters :: The position of a bit gives its meaning.
The SDLC flag is :: 01111110 :: 11111111 :: 10101010 :: 00000000 :: It is 7E in hexadecimal.
Why does SDLC insert a 0 after five consecutive 1s? :: So that the data cannot look like a flag :: To add parity :: To mark the end of the frame :: To raise the bit rate :: The receiver removes it.
The address in an SDLC frame is always that of the :: secondary station :: primary station :: network :: sender only :: There is only one primary, so it needs no address.
An SDLC frame whose control field ends in 01 is :: supervisory :: information :: unnumbered :: an abort :: It confirms frames or reports the status.
How many frames may be unconfirmed in SDLC with 3-bit numbers? :: 7 :: 8 :: 3 :: 1 :: With 8, n_r = 0 would be ambiguous.
What does the supervisory command RNR mean? :: Not ready to receive :: Ready to receive :: Reject :: End of transmission :: The sender must hold its information frames.
XMODEM sends its data in blocks of :: 128 bytes :: 256 bytes :: 1024 bytes :: 53 bytes :: YMODEM uses 1024 bytes.
In a BSC frame, STX marks the :: start of text :: end of text :: start of heading :: synchronization :: The text ends with ETX or ETB.
With NRZI coding as used in SDLC, the line changes state for each :: 0 :: 1 :: byte :: frame :: Zero insertion guarantees frequent changes.
""")

@c.t(7)
def stfq(r):
    b = r.choice(["0", "1", "01", "10", "00"]) + "1" * r.choice([5, 6, 7]) + r.choice(["0", "00", "010"]) + "1" * r.choice([2, 5, 6]) + r.choice(["0", "01", "1"]); s = stuff(b); o6 = b.replace("111111", "1111110"); o = [b, o6, s + "0", b.replace("11111", "111110", 1) if b.replace("11111", "111110", 1) != s else "0" + s, flip(s, len(s) - 1)]
    return Mc(r"Apply SDLC zero-bit insertion to ‹tt(b)›.", [tt(s), *[tt(x) for x in o if x != s]], r"Insert a 0 after each run of five 1s. The result is ‹tt(s)›, which is ‹len(s)-len(b)› bit‹'' if len(s)-len(b)==1 else 's'› longer.")
@c.t(7)
def dstf(r):
    b = r.choice(["0", "10", "00"]) + "1" * r.choice([5, 6]) + r.choice(["0", "01"]) + "1" * r.choice([5, 6, 7]) + r.choice(["0", "01"]); s = stuff(b); n = s.count("1") 
    return Mc(r"An SDLC receiver gets ‹tt(s)› between the flags. Remove the inserted zeros.", [tt(b), tt(s), tt(s.replace("0", "", 1)), tt(s.replace("111110", "11111", 1)) if s.replace("111110", "11111", 1) != b else tt(b + "0"), tt(b[:-1])], r"Drop the 0 that follows each run of five 1s. The data are ‹tt(b)›.")
@c.t(7)
def ctlI(r):
    a, b, p = r.randint(0, 7), r.randint(0, 7), r.randint(0, 1)
    if a == b: return ctlI(r)
    f = lambda x, q, y, e="0": tt(b3(x) + str(q) + b3(y) + e); lst = (b - 1) % 8
    return Mc(r"A primary sends information frame ‹a›, ‹'polls' if p else 'does not poll'› the secondary, and confirms its frames through ‹lst›. Write the SDLC control field, \(b_0\) to \(b_7\).", [f(b, p, a), f(a, p, b), f(lst, p, a), f(b, 1 - p, a), f(b, p, a, "1")], r"\(n_r=‹lst›+1\to‹b›=‹b3(b)›\), \(P=‹p›\), \(n_s=‹a›=‹b3(a)›\), and the last bit is 0 for an information frame.".replace("‹b3(b)›", b3(b)).replace("‹b3(a)›", b3(a)))
@c.t(7)
def ctlR(r):
    t = r.choice("ISU"); a, b, p, q = r.randint(0, 7), r.randint(0, 7), r.randint(0, 1), r.choice([("00", "RR"), ("01", "RNR"), ("10", "REJ")])
    if t == "I": w, A = b3(b) + str(p) + b3(a) + "0", f"Information frame {a}; expects frame {b} next"; o = [f"Information frame {b}; expects frame {a} next" if a != b else f"Information frame {(a+1)%8}; expects frame {b} next", f"Supervisory RR; expects frame {b} next", "An unnumbered frame"]; e = "The last bit is 0, so this is an information frame. The first three bits are n<sub>r</sub>, and bits b<sub>4</sub> to b<sub>6</sub> are n<sub>s</sub>."
    elif t == "S": w, A = b3(b) + str(p) + q[0] + "01", f"Supervisory {q[1]}; expects frame {b} next"; z = [x for x in ("RR", "RNR", "REJ") if x != q[1]]; o = [f"Supervisory {z[0]}; expects frame {b} next", f"Supervisory {z[1]}; expects frame {b} next", f"Information frame {b}"]; e = "The last two bits are 01, so this is a supervisory frame. The code " + q[0] + " means " + q[1] + ", and the first three bits are n<sub>r</sub>."
    else: w, A = r.choice([("10010011", "Unnumbered: SNRM"), ("01010011", "Unnumbered: DISC"), ("01100011", "Unnumbered: UA")]); o = [f"Information frame {int(w[4:7],2)}", f"Supervisory RR; expects frame {int(w[:3],2)} next", f"Supervisory REJ; expects frame {int(w[:3],2)} next"]; e = "The last two bits are 11, so this is an unnumbered frame."
    return Mc(r"What does the SDLC control field ‹tt(w)› (\(b_0\) to \(b_7\)) mean?", [A, *o], e)
@c.t(7)
def sawu(r):
    n, R, tp = r.choice([1000, 2000, 4000, 8000]), r.choice([9.6, 56, 64, 128, 1000]), r.choice([5, 10, 20, 50, 270]); tf = n / R; a = tp / tf; v = 100 / (1 + 2 * a)
    return N(r"‹n›-bit frames are sent at \(‹R›\) kbps with stop and wait. The one-way propagation time is ‹tp› ms. Find the efficiency.", v, [100 / (1 + a), 100 * a / (1 + 2 * a) if abs(a - 1) > .05 else 20, 100 / (2 * a) if 2 * a > 1.05 else 99, 100 / (1 + 4 * a)], r"\%", r"\(t_f=\frac{‹n›}{‹R›\times10^3}=‹tf›\) ms and \(a=\frac{‹tp›}{‹tf›}=‹a›\). \(U=\frac{1}{1+2(‹a›)}=\)‹ANS›.")
@c.t(7)
def swu(r):
    W, a = r.choice([2, 3, 4, 7, 15, 31, 127]), r.choice([.5, 1, 2, 4, 5, 10, 17, 25, 50]); f = W >= 1 + 2 * a; v = 100 if f else 100 * W / (1 + 2 * a)
    return N(r"A sliding-window link has \(W=‹W›\) and \(a=‹a›\). Find its efficiency (no errors).", v, [100 / (1 + 2 * a), 100 * W / (1 + a) if W < 1 + a else 100 * W / (1 + 2 * a) if f and W > 1.05 * (1 + 2 * a) else 80, 100 if not f else 95, 50 * W / (1 + 2 * a) if W < 1 + 2 * a else 50], r"\%", r"\(1+2a=‹1+2*a›\). " + ("The window is larger than this, so the line is always busy. U is ‹ANS›." if f else r"\(U=\frac{‹W›}{‹1+2*a›}=\)‹ANS›."))
@c.t(7)
def winm(r):
    k = r.randint(2, 8); g = r.random() < .6; v = 2 ** k - 1 if g else 2 ** (k - 1)
    return N(r"Frames carry ‹k›-bit sequence numbers. Find the largest window for ‹'go-back-N' if g else 'selective repeat'›.", v, [2 ** k, 2 ** (k - 1) if g else 2 ** k - 1, 2 * k + 1 if 2 * k + 1 != v else 3 * k, k], "", r"\(2^{‹k›}-1=\)‹ANS›." if g else r"\(2^{‹k›-1}=\)‹ANS›.")
@c.t(7)
def winn(r):
    n, R, tp = r.choice([1000, 2000, 4000, 8000]), r.choice([64, 128, 512, 1000, 2000]), r.choice([10, 25, 50, 270]); a = tp / (n / R); v = math.ceil(1 + 2 * a - 1e-9)
    if v < 3: return winn(r)
    return N(r"‹n›-bit frames go at ‹R› kbps over a link with \(t_p=‹tp›\) ms. What is the smallest window that keeps the line busy?", v, [math.ceil(1 + a), math.ceil(4 * a) + 1, v - 2 if v > 3 else 9, math.ceil(a / 2) + 1], "", r"\(t_f=‹n/R›\) ms and \(a=‹a›\). \(W\ge1+2a=‹1+2*a›\), so \(W=\)‹ANS›.")
@c.t(7)
def ackq(r):
    x = r.randint(0, 7); k = r.random() < .5; l = (x - 1) % 8
    return N((r"An SDLC station returns \(n_r=‹x›\). What is the number of the last frame it confirms?" if k else r"An SDLC station has received frames through number ‹l› correctly. What \(n_r\) does it send?"), l if k else x, [x if k else l, (x + 1) % 8, (x + 2) % 8, (x + 4) % 8], "", r"\(n_r\) is the number of the **next** frame expected. The answer is ‹ANS› (numbers go from 0 to 7 and start again).".replace("**next**", "next"))
@c.t(7)
def xmod(r):
    b, h = r.choice([(128, 4), (1024, 5)]); n = r.choice([2, 5, 8, 16, 40]); T_ = math.ceil(n * 1024 / b); k = r.random() < .5; v = 100 * b / (b + h) if k else T_
    return N(r"‹'XMODEM' if b==128 else 'YMODEM'› sends ‹b› data bytes in each block with ‹h› bytes of overhead. ‹'Find the efficiency of one block (without the waiting time).' if k else 'How many blocks does a '+str(n)+' KB file need? (1 KB = 1024 bytes)'›", v, [100 * (b - h) / b if b == 128 else 97.0 if False else 90, 100 * h / (b + h), 100 * b / (b + 8 * h), 50] if k else [n, T_ / 2, T_ * 2, math.ceil(n * 1024 * 8 / b)], r"\%" if k else "", r"\(\frac{‹b›}{‹b›+‹h›}\times100=\)‹ANS›." if k else r"\(\frac{‹n›(1024)}{‹b›}=\)‹ANS›.")
@c.t(7)
def reff(r):
    R, U, n, e = r.choice([64, 128, 512, 1544, 2048]), r.choice([.5, .6, .8, .9, 1]), r.choice([1000, 2000, 4000, 8000]), r.choice([1e-4, 5e-5, 2e-5]); pf = 1 - (1 - e) ** n; v = R * U * (1 - pf)
    return N(r"A ‹R› kbps link has \(U=‹U›\), ‹n›-bit frames and a bit error probability of \(‹e›\). Bad frames are sent again. Find the effective rate.", v, [R * U, R * (1 - pf) if U < .95 else R * pf, R * U * pf, R * U * (1 - n * e) if abs((1 - n * e) - (1 - pf)) > .05 else v / 2], "kbps", r"\(P_{frame}=1-(1-‹e›)^{‹n›}=‹pf›\). \(R=‹R›(‹U›)(1-‹pf›)=\)‹ANS›.")
@c.t(7)
def nrzi(r):
    d = rb(r, 8); s, o = "1", ""
    for x in d:
        if x == "0": s = "0" if s == "1" else "1"
        o += s
    t, q = "1", ""
    for x in d:
        if x == "1": t = "0" if t == "1" else "1"
        q += t
    return Mc(r"Encode ‹tt(d)› in NRZI as used by SDLC (invert on zero). The line was at 1.", [tt(o), tt(q), tt(bits(255 - int(o, 2), 8)), tt(d), tt(flip(o, 7))], r"Change the line state at each 0 and keep it at each 1. The line follows ‹tt(o)›.")
