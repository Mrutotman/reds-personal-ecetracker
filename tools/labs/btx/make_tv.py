"""Makes tv.iq: 60 symbols of a digital TV signal (OFDM as in ISDB-T, mode 1, guard interval 1/8), with noise and one echo.
   python3 make_tv.py       needs Python with numpy"""
import numpy as np
r = np.random.default_rng(463); N, G, K = 2048, 256, 1405; fs = 512e6 / 63; k = np.arange(K); lv = np.array([-7, -5, -3, -1, 1, 3, 5, 7]) / np.sqrt(42)
s = np.ones(11, int); prbs = []
for i in range(K): prbs.append(s[-1]); b = s[-1] ^ s[8]; s = np.r_[b, s[:-1]]
P = (1 - 2 * np.array(prbs)) * 4 / 3; out = []
for n in range(60):
    X = lv[r.integers(0, 8, K)] + 1j * lv[r.integers(0, 8, K)]; p = (k % 12 == 3 * (n % 4)) | (k == K - 1); X[p] = P[p]
    F = np.zeros(N, complex); F[(k - 702) % N] = X; t = np.fft.ifft(F) * N / np.sqrt(K); out.append(np.r_[t[-G:], t])
x = np.concatenate(out); d = 97; y = x + .34 * np.exp(1j * 1.1) * np.r_[np.zeros(d), x[:-d]]; p = np.mean(abs(x) ** 2); y = y * .3 * np.exp(.7j); y += (r.normal(size=len(y)) + 1j * r.normal(size=len(y))) * np.sqrt(p * .09 * N / K * 10 ** -2.7 / 2)
y.astype(np.complex64).tofile("tv.iq"); print("tv.iq:", len(y), "samples,", 60, "symbols")
