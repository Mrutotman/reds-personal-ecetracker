"""Writes an invented landscape for SPLAT!: one square degree at 14 to 15 N, 121 to 122 E.
   python3 make_map.py      file: 14:15:238:239.sdf   (SPLAT! counts the longitude to the west)
   It is not the real ground. For real places use SRTM data and srtm2sdf."""
import numpy as np
n = 1200; lat = 14 + np.arange(n) / n; lon = 121 + (np.arange(n) + 1) / n; X, Y = np.meshgrid(lon, lat); km = lambda lo, la: ((X - lo) * 107.8, (Y - la) * 110.6)
def hill(lo, la, h, sx, sy, a=0): x, y = km(lo, la); a = np.radians(a); u, v = x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a); return h * np.exp(-(u / sx) ** 2 - (v / sy) ** 2)
z = 25 + 40 * (1 + np.sin(X * 19) * np.cos(Y * 23)) + hill(121.30, 14.40, 420, 3, 5) + hill(121.42, 14.52, 260, 1.6, 6, 40) + hill(121.62, 14.66, 700, 6, 9, 30) + hill(121.15, 14.75, 300, 8, 4) + hill(121.80, 14.25, 550, 7, 7) + hill(121.505, 14.60, 90, 1.2, 4, 40)
z = np.maximum(0, z - 60 * np.exp(-(((Y - 14.1) * 110.6) / 6) ** 2)).round().astype(int)
with open("14:15:238:239.sdf", "w") as f:
    f.write("239\n14\n238\n15\n"); f.write("\n".join(str(v) for v in z[:, ::-1].ravel()) + "\n")
print("map written, highest point:", z.max(), "m")
