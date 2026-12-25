from authoring import *
c = Course("comm3", "ECEN 303", "Communications 3: Data Communications",
           "Tomasi, Advanced Electronic Communications Systems, 6th ed.; Frenzel, Principles of Electronic Communication Systems, 4th ed.",
           "Networks and topologies, transmission modes, codes and error control, synchronization, security, OSI and TCP/IP, protocols, LANs, ISDN and broadband, multiple access.", 303, "DC")
def L(s): return r"\(" + s + r"\)"
def tt(b): return r"\(\mathtt{" + str(b) + r"}\)"
def bits(v, n): return format(v, f"0{n}b")
def rb(r, n): return "".join(r.choice("01") for _ in range(n))
def db(x): return 10 * math.log10(x)
def crc(data, gen):
    a = [int(b) for b in data] + [0] * (len(gen) - 1); g = [int(b) for b in gen]
    for i in range(len(data)):
        if a[i]: a[i:i + len(g)] = [x ^ y for x, y in zip(a[i:i + len(g)], g)]
    return "".join(map(str, a[len(data):]))
def ham(data):
    """Hamming code (even parity), check bits at positions 1, 2, 4, 8 … counted from the left."""
    n = 0
    while 2 ** n < len(data) + n + 1: n += 1
    T = len(data) + n; a = [0] * (T + 1); it = iter(data)
    for i in range(1, T + 1):
        if i & (i - 1): a[i] = int(next(it))
    for k in range(n): a[2 ** k] = sum(a[i] for i in range(1, T + 1) if i >> k & 1) % 2
    return "".join(map(str, a[1:]))
def flip(s, i): return s[:i] + ("1" if s[i] == "0" else "0") + s[i + 1:]
ENV.update(math=math, crc=crc)
