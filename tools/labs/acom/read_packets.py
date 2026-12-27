"""Project: reads the bits from your receiver (one bit in each byte, file bits.bin), looks for packets and checks the CRC.
   python3 read_packets.py bits.bin"""
import sys, zlib
b = bytes(x & 1 for x in open(sys.argv[1] if len(sys.argv) > 1 else "bits.bin", "rb").read())
sync = bytes(int(x) for x in f"{0x1ACFFC1D:032b}"); by = lambda p, n: bytes(int("".join(map(str, b[p + 8 * i:p + 8 * i + 8])), 2) for i in range(n))
print(len(b), "bits"); ok = found = 0; near = 0; i = 0
while i < len(b) - 48:
    e = sum(x != y for x, y in zip(b[i:i + 32], sync)) if b[i] == sync[0] or True else 32
    if e <= 1:
        found += 1; n = by(i + 32, 1)[0]; p = by(i + 32, n + 1) if i + 40 + 8 * n + 32 <= len(b) else b""; c = by(i + 40 + 8 * n, 4) if p else b"x"
        if p and zlib.crc32(p).to_bytes(4, "big") == c: ok += 1; print("  ", p[1:].decode("latin1"))
        else: print("   packet with a CRC error")
    i += 1
print(f"{found} sync words, {ok} good packets" + ("" if found else ". Check: phase, bit order, differential decoder, map"))
