from authoring import *
c = Course("em", "ECEN 301", "Electromagnetics",
           "PUP IM ECEN 30104; Hayt & Buck, Engineering Electromagnetics; Edminister; Bird",
           "Vector analysis, static electric and magnetic fields, magnetic and coupled circuits, Maxwell's equations, plane waves and transmission lines.", 301, "EM")
E0, MU0, KC, C0, ETA = 8.854e-12, 4e-7 * math.pi, 1 / (4 * math.pi * 8.854e-12), 3e8, 120 * math.pi
def mag(v): return math.sqrt(sum(x * x for x in v))
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def rv(r, k=6, n=3):
    while True:
        v = tuple(r.randint(-k, k) for _ in range(n))
        if all(v): return v
def P3(v): return "(" + ",\\ ".join(sci(x) for x in v) + ")"
def V(*a, **k): return vec(*a, **k)
def pol(z, n=4): return f"{sci(abs(z), n)}\\angle{sci(math.degrees(math.atan2(z.imag, z.real)), n)}^\\circ"
