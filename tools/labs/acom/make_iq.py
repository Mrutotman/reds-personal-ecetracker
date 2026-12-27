"""Makes the recordings for the labs. You need only Python with numpy (GNU Radio brings both).
   python3 make_iq.py          files: band.iq, pass.iq, tx.iq, packet.iq  (complex 32-bit float)
   python3 make_iq.py 0.40     the same, but the amplifier of lab 8 gets a smaller input (0.55 is the normal value)
"""
import sys
import numpy as np
rng = np.random.default_rng(461)
noise = lambda n, p: (rng.normal(size=n) + 1j * rng.normal(size=n)) * np.sqrt(p / 2)
def save(name, x, fs): x.astype(np.complex64).tofile(name); print(f"{name}: {len(x)} samples, {fs/1000:g} kS/s, {len(x)/fs:g} s")

# ---------- lab 1: 480 kS/s of the radio band with four signals ----------
fs = 480000; T = 6; t = np.arange(fs * T) / fs
def tones(keys):                                    # telephone keys, 0.4 s each and 0.35 s of silence
    R = dict(zip("123456789*0#", [(r, c) for r in (697, 770, 852, 941) for c in (1209, 1336, 1477)])); a = np.zeros(len(t)); s = .5
    for k in keys: m = (t >= s) & (t < s + .4); a[m] = sum(np.sin(2 * np.pi * f * t[m]) for f in R[k]) * .5; s += .75
    return a
fm = lambda a, dev: np.exp(2j * np.pi * dev * np.cumsum(a) / fs)
mix = lambda x, f: x * np.exp(2j * np.pi * f * t)
music = .5 * np.sin(2 * np.pi * 440 * t) + .3 * np.sin(2 * np.pi * 660 * t * (1 + .1 * np.floor(t * 2) % 3 / 3))
x = .30 * mix(fm(music, 5000), -150000) + .02 * mix(fm(tones("5926"), 5000), 62500) + .10 * mix((1 + .5 * np.sin(2 * np.pi * 1000 * t)), 170000) + .25 * mix(np.ones(len(t)), -37500)
save("band.iq", x + noise(len(t), 1e-5 * fs / 12500), fs)

# ---------- lab 5: beacon of a satellite that flies over you ----------
fs = 24000; T = 300; t = np.arange(fs * T) / fs - 140; f0, v, d = 437.0e6, 7500.0, 640e3
rr = v * v * t / np.sqrt(d * d + (v * t) ** 2); f = -f0 * rr / 2.99792458e8
a = d / np.sqrt(d * d + (v * t) ** 2)
save("pass.iq", a * np.exp(2j * np.pi * np.cumsum(f) / fs) * .05 + noise(len(t), .02), fs)

# ---------- lab 8: a transmitter with 25 kHz channel and a bad amplifier ----------
def rrc(sps, a, span=11):
    n = np.arange(-span * sps, span * sps + 1) / sps; h = np.zeros(len(n))
    for i, u in enumerate(n):
        if u == 0: h[i] = 1 + a * (4 / np.pi - 1)
        elif abs(abs(4 * a * u) - 1) < 1e-9: h[i] = a / np.sqrt(2) * ((1 + 2 / np.pi) * np.sin(np.pi / 4 / a) + (1 - 2 / np.pi) * np.cos(np.pi / 4 / a))
        else: h[i] = (np.sin(np.pi * u * (1 - a)) + 4 * a * u * np.cos(np.pi * u * (1 + a))) / (np.pi * u * (1 - (4 * a * u) ** 2))
    return h / np.sqrt(np.sum(h * h))
fs = 200000; sps = 10; s = (rng.integers(0, 2, 20000) * 2 - 1 + 1j * (rng.integers(0, 2, 20000) * 2 - 1)) / np.sqrt(2)
u = np.zeros(len(s) * sps, complex); u[::sps] = s; y = np.convolve(u, rrc(sps, .25), "same") * np.sqrt(sps); D = float(sys.argv[1]) if len(sys.argv) > 1 else .55; y = D * y; y = y / (1 + np.abs(y) ** 4) ** .25
save("tx.iq", y + noise(len(y), 1e-7), fs)

# ---------- project: packets with QPSK, frequency error and noise ----------
import zlib
def bits(b): return np.unpackbits(np.frombuffer(b, np.uint8))
def packet(txt): p = bytes([len(txt)]) + txt.encode(); return b"\x55" * 24 + bytes.fromhex("1acffc1d") + p + zlib.crc32(p).to_bytes(4, "big")
T = ["ECEN 461: hello from the other side of the valley", "The battery has 12.6 V, the wind is weak", "CODE 7743 - your receiver works", "Temperature 24.5 C, all systems good"]
fs = 200000; sps = 8; b = np.concatenate([np.concatenate([bits(packet(m)), rng.integers(0, 2, 64)]) for m in T * 2]); b = np.concatenate([rng.integers(0, 2, 2000), b, rng.integers(0, 2, 1000)])
q = b[::2] * 2 + b[1::2]; ph = np.cumsum(np.array([0, 1, 3, 2])[q]) % 4; s = np.exp(1j * (np.pi / 4 + np.pi / 2 * ph))    # differential, Gray: 00 +0, 01 +90, 11 +180, 10 +270 degrees
u = np.zeros(len(s) * sps, complex); u[::sps] = s; y = np.convolve(u, rrc(sps, .35), "same") * np.sqrt(sps); n = np.arange(len(y)); y = np.interp(n * 1.00003 + .37, n, y.real) + 1j * np.interp(n * 1.00003 + .37, n, y.imag)
save("packet.iq", y * np.exp(2j * np.pi * 730 * n / fs + 1j) * .2 + noise(len(y), .04 * sps / 10 ** 1.3), fs)
