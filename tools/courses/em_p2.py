from em_core import *

# ---------------------------------------------------------------- M4
c.module(4, "Coulomb's law, electric field and Gauss's law", "Coulomb & Gauss", "PUP IM Topics 2, 3; Hayt Ch. 2, 3", r"""
Find the vector force between point charges and add forces by superposition
Find the electric field of point, line, sheet, ring and volume charges
Find the total charge from a charge density
Use Gauss's law to find flux, enclosed charge and the field of symmetric charges
""", r"""
Coulomb's law :: \mathbf F_2=\frac{Q_1Q_2}{4\pi\varepsilon_0R_{12}^2}\,\mathbf a_{12},\qquad \mathbf a_{12}=\frac{\mathbf r_2-\mathbf r_1}{\lvert\mathbf r_2-\mathbf r_1\rvert}
Permittivity and Coulomb constant :: \varepsilon_0=8.854\times10^{-12}\ \mathrm{F/m}\approx\frac{10^{-9}}{36\pi},\qquad k=\frac{1}{4\pi\varepsilon_0}\approx9\times10^9\ \mathrm{N\,m^2/C^2}
Electric field intensity :: \mathbf E=\frac{\mathbf F}{Q_t}
Field of a point charge :: \mathbf E=\frac{Q}{4\pi\varepsilon_0R^2}\,\mathbf a_R
Superposition :: \mathbf E=\sum_{m=1}^{n}\frac{Q_m}{4\pi\varepsilon_0\lvert\mathbf r-\mathbf r_m\rvert^2}\,\mathbf a_m
Total charge :: Q=\int\rho_L\,dL=\int\rho_S\,dS=\int\rho_v\,dv
Infinite line charge :: \mathbf E=\frac{\rho_L}{2\pi\varepsilon_0\rho}\,\mathbf a_\rho
Finite line, on its perpendicular bisector :: E_\rho=\frac{\rho_L}{2\pi\varepsilon_0\rho}\,\frac{L}{\sqrt{L^2+\rho^2}}
Ring of charge, on its axis :: E_z=\frac{Q\,z}{4\pi\varepsilon_0(a^2+z^2)^{3/2}}
Infinite sheet of charge :: \mathbf E=\frac{\rho_S}{2\varepsilon_0}\,\mathbf a_N
Two opposite sheets :: E=\frac{\rho_S}{\varepsilon_0}\ \text{(between)},\qquad E=0\ \text{(outside)}
Electric flux density :: \mathbf D=\varepsilon_0\mathbf E
Gauss's law :: \Psi=\oint_S\mathbf D\cdot d\mathbf S=Q_{enc}
Maxwell's first equation :: \nabla\cdot\mathbf D=\rho_v
Uniform volume charge, sphere of radius a :: D_r=\frac{\rho_vr}{3}\ (r\le a),\qquad D_r=\frac{\rho_va^3}{3r^2}\ (r\ge a)
Coaxial cable :: D_\rho=\frac{a\,\rho_{Sa}}{\rho}\quad(a\lt\rho\lt b)
""", r"""
Charges push and pull on each other without touching. This module starts with the measured force law, turns it into a **field** that exists at every point, and ends with Gauss's law, which finds many fields in one line.

# 4.1 Coulomb's law
The force between two point charges grows with each charge and falls with the square of the distance. Like charges repel and unlike charges attract.
@Coulomb's law
where: \mathbf F_2 = force on charge 2 (N) ; Q_1,\ Q_2 = the charges with their signs (C) ; R_{12} = distance between them (m) ; \mathbf a_{12} = unit vector from charge 1 to charge 2
@Permittivity and Coulomb constant
The force on charge 1 is equal and opposite, \(\mathbf F_1=-\mathbf F_2\). Keep the signs of the charges in the formula; a negative product turns the vector around by itself.
ex: vector force
Q1 = 20 μC is at A(1, 2, 3) and Q2 = −50 μC is at B(3, 0, 2) m in free space. Find the force on Q2.
$ \mathbf R_{12}&=2\mathbf a_x-2\mathbf a_y-\mathbf a_z,\qquad R_{12}=3\ \mathrm m
$ F&=\frac{(20\times10^{-6})(-50\times10^{-6})}{4\pi\varepsilon_0(3)^2}=‹-1e-9*kc/9›\ \mathrm N
$ \mathbf F_2&=‹-1e-9*kc/9›\left(\frac{2\mathbf a_x-2\mathbf a_y-\mathbf a_z}{3}\right)=‹vec(-2e-9*kc/27,2e-9*kc/27,1e-9*kc/27)›\ \mathrm N
ans: ‹sci(1e-9*kc/9)› N, directed from Q2 toward Q1 (attraction)

# 4.2 Electric field intensity
Place a small positive test charge \(Q_t\) near a charge. The force per unit of test charge is the electric field intensity. It belongs to the point in space, not to the test charge.
@Electric field intensity
@Field of a point charge
where: \mathbf E = electric field intensity (V/m or N/C) ; R = distance from the charge to the point (m) ; \mathbf a_R = unit vector from the charge to the point
Fields from several charges add as **vectors**. This is superposition.
@Superposition
A quick way to work is to write \(\mathbf E=\frac{kQ\mathbf R}{R^3}\), which uses the vector \(\mathbf R\) directly and skips the unit vector.
!fieldlines | Field lines leave positive charge and end on negative charge. | 560
ex: two charges
Q1 = 4 nC is at the origin and Q2 = −3 nC is at (3, 0, 0) m. Find E at P(3, 4, 0).
$ \mathbf E_1&=\frac{k(4\times10^{-9})(3\mathbf a_x+4\mathbf a_y)}{5^3}=‹vec(kc*4e-9*3/125,kc*4e-9*4/125,0)›
$ \mathbf E_2&=\frac{k(-3\times10^{-9})(4\mathbf a_y)}{4^3}=‹vec(0,-kc*3e-9*4/64,0)›
$ \mathbf E&=‹vec(kc*4e-9*3/125,kc*4e-9*4/125-kc*3e-9*4/64,0)›\ \mathrm{V/m}
ans: the magnitude is ‹sci(hypot(kc*4e-9*3/125,kc*4e-9*4/125-kc*3e-9*4/64))› V/m

# 4.3 Charge densities and total charge
Real charge is spread along a wire, over a plate or through a volume.
| Density | Symbol | Unit | Small piece of charge
| Line | \(\rho_L\) | C/m | \(dQ=\rho_L\,dL\)
| Surface | \(\rho_S\) | C/m² | \(dQ=\rho_S\,dS\)
| Volume | \(\rho_v\) | C/m³ | \(dQ=\rho_v\,dv\)
Integrate the density to get the total.
@Total charge
ex: charge in a cylinder
Find the charge in 0 ≤ ρ ≤ 0.1 m, 0 ≤ φ ≤ π, 2 ≤ z ≤ 4 m if ρ_v = 5ρ z μC/m³.
$ Q&=\int_2^4\int_0^\pi\int_0^{0.1}5\rho z\,(\rho\,d\rho\,d\phi\,dz)
$ &=5\left(\frac{0.1^3}{3}\right)(\pi)\left(\frac{4^2-2^2}{2}\right)=‹5*.001/3*pi*6›\ \mu\mathrm C
ans: ‹sci(5*.001/3*pi*6)› μC

# 4.4 Fields of the standard charge shapes
For a spread-out charge, add the field of every small piece. Symmetry removes the components that cancel. These results are used again and again.
**Infinite line.** The field points straight away from the line and falls as \(1/\rho\), not \(1/\rho^2\).
@Infinite line charge
For a line of length 2L, a point opposite its middle sees a smaller field. As L grows, the last factor goes to 1.
@Finite line, on its perpendicular bisector
**Ring.** On the axis of a ring of radius a, the sideways parts cancel in pairs.
@Ring of charge, on its axis
**Infinite sheet.** The field is uniform: it does not depend on the distance from the sheet.
@Infinite sheet of charge
Two parallel sheets with \(+\rho_S\) and \(-\rho_S\) are a good model of a parallel-plate capacitor. The fields add between them and cancel outside.
@Two opposite sheets
| Source | Field falls as
| Dipole | \(1/r^3\)
| Point charge | \(1/r^2\)
| Infinite line | \(1/\rho\)
| Infinite sheet | constant
ex: line charge that is not on an axis
A line charge of 16 nC/m lies along y = −2, z = 5 m. Find E at P(1, 2, 3).
$ \boldsymbol\rho&=(2+2)\mathbf a_y+(3-5)\mathbf a_z=4\mathbf a_y-2\mathbf a_z,\qquad \rho=\sqrt{20}
$ \mathbf E&=\frac{\rho_L}{2\pi\varepsilon_0\rho^2}\,\boldsymbol\rho=\frac{16\times10^{-9}}{2\pi\varepsilon_0(20)}(4\mathbf a_y-2\mathbf a_z)
ans: \(\mathbf E=‹vec(0,4*16e-9/(2*pi*e0*20),-2*16e-9/(2*pi*e0*20))›\) V/m. The x coordinate of P does not matter, because the line is parallel to x.

# 4.5 Flux density and Gauss's law
**Electric flux** Ψ is measured in coulombs: a charge Q sends out exactly Q coulombs of flux. The flux density **D** is the flux per square metre. In free space it is proportional to **E**, but unlike **E** it does not depend on the material.
@Electric flux density
Gauss's law says that the flux leaving **any** closed surface equals the charge inside it. The shape of the surface and the charges outside do not matter.
@Gauss's law
where: \Psi = net flux leaving the surface (C) ; Q_{enc} = total charge inside the surface (C)
Shrink the surface to a point and divide by the volume. The result is the point form, one of Maxwell's equations.
@Maxwell's first equation
ex: flux through part of a sphere
A 60 μC charge is at the origin. Find the flux through (a) the part of r = 26 cm with 0 ≤ θ ≤ 90° and 0 ≤ φ ≤ 90°, and (b) the whole plane z = 26 cm.
$ \Psi_a&=\frac18(60)=7.5\ \mu\mathrm C
$ \Psi_b&=\frac12(60)=30\ \mu\mathrm C
ans: 7.5 μC (one eighth of a sphere) and 30 μC (half of all the lines go up)

# 4.6 Finding fields with Gauss's law
Gauss's law finds a field quickly when you can choose a surface on which **D** is either constant and normal, or parallel to the surface (no flux). Follow the same steps each time.
1. Use the symmetry to decide the direction of **D** and the variable it depends on.
2. Choose the closed surface: a sphere for spherical symmetry, a cylinder for a line or a coaxial cable, a pillbox for a sheet.
3. Write the flux as D times the area where it passes through.
4. Set it equal to the charge inside and solve for D.
!gauss | Gaussian surfaces for a point charge, a line charge and a sheet of charge. | 640
**Ball of uniform charge.** Inside, only the charge within radius r counts. Outside, the ball acts like a point charge at its centre.
@Uniform volume charge, sphere of radius a
**Coaxial cable.** The inner conductor (radius a) carries surface charge. Between the conductors the field is like that of a line charge. Inside the inner conductor and outside the grounded shield it is zero.
@Coaxial cable
!sphereD | Flux density of a uniformly charged ball: it rises linearly inside and falls as 1/r² outside. | 420
ex: shells of charge
A 0.25 μC point charge is at the centre of a sphere of radius 1 cm that carries 2 mC/m². Find D at r = 1.5 cm.
$ Q_{enc}&=0.25\times10^{-6}+(2\times10^{-3})(4\pi)(0.01)^2=‹.25e-6+2e-3*4*pi*1e-4›\ \mathrm C
$ D_r&=\frac{Q_{enc}}{4\pi(0.015)^2}=‹(.25e-6+2e-3*4*pi*1e-4)/(4*pi*.015**2)›\ \mathrm{C/m^2}
ans: ‹sci((.25e-6+2e-3*4*pi*1e-4)/(4*pi*.015**2)*1e6)› μC/m² outward

tip: Key ideas
- \(\mathbf E\) is force per unit charge. Fields of several charges add as vectors.
- Point: \(1/r^2\). Line: \(1/\rho\). Sheet: constant.
- Flux out of a closed surface equals the charge inside, whatever the shape.
- Inside a hollow shell of charge the field due to that shell is zero.

trap:
- Adding the magnitudes of forces or fields without splitting them into components.
- Using \(R^2\) under the vector \(\mathbf R\). With the full vector it must be \(R^3\).
- Counting charge outside the Gaussian surface.
- Using \(4\pi r^2\) for a line charge. The side of a cylinder is \(2\pi\rho L\).
""", r"""
The distance between two point charges is doubled. The force between them becomes :: one quarter as large :: one half as large :: twice as large :: four times as large :: Coulomb's law has \(R^2\) in the denominator.
How does the field of an infinite line charge change with distance \(\rho\) from the line? :: It falls as \(1/\rho\) :: It falls as \(1/\rho^2\) :: It is constant :: It falls as \(1/\rho^3\) :: \(E=\rho_L/(2\pi\varepsilon_0\rho)\).
How does the field of an infinite sheet of charge change with distance from the sheet? :: It does not change :: It falls as \(1/z\) :: It falls as \(1/z^2\) :: It grows with \(z\) :: \(E=\rho_S/2\varepsilon_0\) has no distance in it.
Which unit is the same as N/C? :: V/m :: C/m² :: F/m :: J/C :: Both are units of electric field intensity.
The total electric flux leaving a closed surface depends on :: the charge inside only :: the area of the surface :: the shape of the surface :: the charges outside :: This is Gauss's law: \(\Psi=Q_{enc}\).
A closed surface surrounds +5 nC and −5 nC. The net flux through it is :: zero :: 10 nC :: 5 nC :: 25 nC :: The net charge inside is zero. The field on the surface is not zero, but its flux cancels.
Electric field lines begin and end on :: positive and negative charge :: negative and positive charge :: the nearest conductor and ground :: themselves, as closed loops :: Lines leave positive charge and end on negative charge or at infinity.
What is the unit of electric flux density \(\mathbf D\)? :: C/m² :: V/m :: C/m³ :: Wb/m² :: It is flux (coulombs) per square metre.
A point charge sits at one corner of a cube. What fraction of its flux passes through the cube? :: 1/8 :: 1/6 :: 1/4 :: 1 :: Eight such cubes surround the charge completely, so each takes one eighth.
The electric field inside a hollow sphere with uniform surface charge is :: zero :: the same as at the surface :: largest at the centre :: \(\rho_S/2\varepsilon_0\) :: A Gaussian sphere inside the shell holds no charge.
Which Gaussian surface suits a long straight line charge? :: A cylinder around the line :: A sphere centred on the line :: A cube around the line :: A cone along the line :: On the side of the cylinder D is constant and normal; the ends have no flux.
Compared with the force on charge 1 due to charge 2, the force on charge 2 due to charge 1 is :: equal in size and opposite in direction :: equal in size and the same direction :: larger if charge 2 is larger :: smaller if charge 2 is larger :: The two forces form an action and reaction pair.
In \(\nabla\cdot\mathbf D=\rho_v\), what does a negative left side mean at a point? :: There is negative charge at the point :: There is no charge at the point :: The field circulates :: The material is a conductor :: Negative divergence means flux ends there, on negative charge.
The electric field on the axis of a charged ring, at its centre, is :: zero :: a maximum :: infinite :: \(\rho_L/2\varepsilon_0\) :: The contributions from opposite parts of the ring cancel. In the formula \(z=0\).
""")

@c.t(4)
def coul(r):
    a, b, d = r.randint(2, 60), r.randint(2, 60), r.choice([.1, .2, .3, .5, .8, 1.5, 2, 3]); v = KC * a * b * 1e-12 / d ** 2
    return N(r"Two point charges of \(‹a›\ \mathrm{\mu C}\) and \(‹b›\ \mathrm{\mu C}\) are \(‹d›\) m apart in free space. Find the force between them.", v, [v * d, v / 2, v * 4 * math.pi, KC * (a + b) * 1e-12 / d ** 2, v * d * d if d != 1 else v * 3], "N", r"Coulomb's law. \(F=\frac{Q_1Q_2}{4\pi\varepsilon_0R^2}=\frac{(‹a›\times10^{-6})(‹b›\times10^{-6})}{4\pi(8.854\times10^{-12})(‹d›)^2}=\)‹ANS›.")
@c.t(4)
def coulv(r):
    u = r.choice([(1, 2, 2), (2, -1, 2), (2, 3, 6), (-2, 6, 3), (2, -2, 1), (3, -6, 2), (4, 4, -7)]); p = rv(r, 3); q = tuple(x + y for x, y in zip(p, u)); a, b = r.randint(10, 90), r.choice([-1, 1]) * r.randint(10, 90); R = mag(u); k = KC * a * b * 1e-12 / R ** 3 * 1e3; g = [k * t for t in u]
    f = lambda v: r"\(" + V(*v) + r"\ \mathrm{mN}\)"
    return Mc(r"\(Q_1=‹a›\ \mathrm{\mu C}\) is at \(‹P3(p)›\) and \(Q_2=‹b›\ \mathrm{\mu C}\) is at \(‹P3(q)›\) m in free space. Find the vector force on \(Q_2\).", [f(g), f([-t for t in g]), f([t * R for t in g]), f([t / R for t in g]), f([t / 2 for t in g])], r"\(\mathbf R_{12}=‹V(*u)›\), \(R_{12}=‹R›\) m. Use \(\mathbf F_2=\frac{kQ_1Q_2\mathbf R_{12}}{R_{12}^3}\). \(\frac{kQ_1Q_2}{R^3}=‹k›\ \mathrm{mN/m}\). Multiply each component of \(\mathbf R_{12}\) by this factor.")
@c.t(4)
def epoint(r):
    q, d = r.randint(1, 80), r.choice([5, 8, 12, 20, 25, 40, 60]); R = d / 100; v = KC * q * 1e-9 / R ** 2
    return N(r"Find the electric field intensity \(‹d›\) cm from a \(‹q›\) nC point charge in free space.", v, [KC * q * 1e-9 / R, v / 1e4, v / 2, v * 4 * math.pi, KC * q * 1e-9 / d ** 2], "V/m", r"\(E=\frac{Q}{4\pi\varepsilon_0R^2}\) with \(R=‹R›\) m. \(E=\frac{‹q›\times10^{-9}}{4\pi(8.854\times10^{-12})(‹R›)^2}=\)‹ANS›.")
@c.t(4)
def etwo(r):
    a, b, d, h = r.randint(1, 9), r.randint(1, 9), *r.choice([(3, 4), (4, 3), (6, 8), (5, 12), (8, 6)]); R = math.hypot(d, h); ex = KC * a * 1e-9 * d / R ** 3; ey = KC * a * 1e-9 * h / R ** 3 + KC * b * 1e-9 / h ** 2; v = math.hypot(ex, ey); e1, e2 = KC * a * 1e-9 / R ** 2, KC * b * 1e-9 / h ** 2
    return N(r"\(Q_1=‹a›\) nC is at the origin and \(Q_2=‹b›\) nC is at \((‹d›,\ 0,\ 0)\) m. Find the magnitude of \(\mathbf E\) at \((‹d›,\ ‹h›,\ 0)\).", v, [e1 + e2, math.hypot(e1, e2), abs(e1 - e2) + .01, ey, KC * (a + b) * 1e-9 / h ** 2], "V/m", r"Add the components. From \(Q_1\) (\(R=‹R›\) m): \(E_x=‹ex›\) and \(E_y=‹ey-e2›\) V/m. From \(Q_2\): \(E_y=‹e2›\) V/m. \(E=\sqrt{(‹ex›)^2+(‹ey›)^2}=\)‹ANS›.")
@c.t(4)
def eline(r):
    q, d = r.randint(2, 60), r.choice([.2, .5, .8, 1.5, 2, 3, 4, 5]); v = q * 1e-9 / (2 * math.pi * E0 * d)
    return N(r"An infinite line charge of \(‹q›\) nC/m is in free space. Find \(E\) at \(‹d›\) m from the line.", v, [v / 2, v / d if d != 1 else v * 3, q * 1e-9 / (2 * E0), v * 2 * math.pi, v / 4 / math.pi], "V/m", r"\(E=\frac{\rho_L}{2\pi\varepsilon_0\rho}=\frac{‹q›\times10^{-9}}{2\pi(8.854\times10^{-12})(‹d›)}=\)‹ANS›.")
@c.t(4)
def esheet(r):
    q = r.choice([5, 8, 12, 20, 35, 50, 80, 120, 200]); two = r.random() < .5; v = q * 1e-9 / E0 / (1 if two else 2); w = "Two infinite parallel sheets carry charge densities of \\(\\pm‹q›\\) nC/m² in free space. Find \\(E\\) between them." if two else "An infinite sheet carries \\(‹q›\\) nC/m² in free space. Find \\(E\\) at 2 m from it."
    s = (r"The fields of the two sheets add. \(E=\frac{\rho_S}{\varepsilon_0}=\)‹ANS›." if two else r"The distance does not matter. \(E=\frac{\rho_S}{2\varepsilon_0}=\)‹ANS›.")
    return N(w, v, [v / 2, v * 2, v / 4, 0, v / math.pi], "V/m", s)
@c.t(4)
def qvol(r):
    k, a, h = r.randint(2, 9), r.choice([.1, .2, .3, .5]), r.randint(1, 6); v = k * a ** 3 / 3 * 2 * math.pi * h
    return N(r"The charge density in a cylinder of radius \(‹a›\) m and height \(‹h›\) m is \(\rho_v=‹k›\rho\ \mathrm{\mu C/m^3}\). Find the total charge.", v, [k * a * math.pi * a * a * h, k * a * a / 2 * 2 * math.pi * h, v / 2, v / math.pi, k * a ** 3 * 2 * math.pi * h], r"\mu C", r"Include the \(\rho\) from the volume element. \(Q=\int_0^{‹h›}\int_0^{2\pi}\int_0^{‹a›}‹k›\rho^2\,d\rho\,d\phi\,dz=‹k›\frac{‹a›^3}{3}(2\pi)(‹h›)=\)‹ANS›.")
@c.t(4)
def shell(r):
    d = r.choice([.2, .5, 1.5, 2, 4]); a = r.randint(2, 5); b = a + r.randint(1, 5); v = d * 4 / 3 * math.pi * (b ** 3 - a ** 3) * 1e-6 * 1e6
    return N(r"A uniform charge density of \(‹d›\ \mathrm{\mu C/m^3}\) fills the shell \(‹a›\ \mathrm{cm}\lt r\lt‹b›\ \mathrm{cm}\). Find the total charge in picocoulombs.", v, [d * 4 / 3 * math.pi * (b - a) ** 3, d * 4 / 3 * math.pi * b ** 3, d * 4 * math.pi * (b ** 3 - a ** 3), d * 4 * math.pi * (b * b - a * a), v / 2], "pC", r"\(Q=\rho_v\frac{4\pi}{3}(b^3-a^3)=‹d›\times10^{-6}\left(\frac{4\pi}{3}\right)(‹b/100›^3-‹a/100›^3)=\)‹ANS›.")
@c.t(4)
def gfrac(r):
    q = r.randint(8, 96); k, t, f = r.choice([(8, r"the part of a sphere with \(0\le\theta\le90^\circ,\ 0\le\phi\le90^\circ\)", "one eighth"), (2, r"the infinite plane \(z=30\) cm", "one half"), (6, "one face of a cube centred on the charge", "one sixth"), (4, r"the part of a sphere with \(0\le\phi\le90^\circ\)", "one quarter")]); v = q / k
    return N(r"A \(‹q›\ \mathrm{\mu C}\) point charge is at the origin. How much of its flux passes through ‹t›?", v, [q, q / 3, q / (k * 2), q / (k / 2) if k > 2 else q / 5, 0], r"\mu C", r"The flux is spread evenly in all directions, and this surface catches ‹f› of it. \(\Psi=\frac{‹q›}{‹k›}=\)‹ANS›.")
@c.t(4)
def ball(r):
    p, a = r.randint(2, 90), r.randint(4, 12); ins = r.random() < .5; x = r.randint(1, a - 1) if ins else a + r.randint(1, 10); v = p * x / 100 / 3 if ins else p * a ** 3 / 3 / x ** 2 / 100
    return N(r"A ball of radius \(‹a›\) cm has a uniform charge density of \(‹p›\ \mathrm{\mu C/m^3}\). Find \(D_r\) at \(r=‹x›\) cm.", v, [p * a ** 3 / 3 / x ** 2 / 100 if ins else p * x / 300, v * 3, p * a / 300 if x != a else 0, v / 2, v * 4 * math.pi], r"\mu C/m^2", (r"The point is inside, so only the charge within \(r\) counts. \(D_r=\frac{\rho_vr}{3}=\frac{‹p›(‹x/100›)}{3}=\)‹ANS›." if ins else r"The point is outside, so all the charge counts. \(D_r=\frac{\rho_va^3}{3r^2}=\frac{‹p›(‹a/100›)^3}{3(‹x/100›)^2}=\)‹ANS›."))
@c.t(4)
def shells(r):
    q, s1, a = r.randint(1, 20), r.randint(1, 9), r.randint(1, 4); x = a + r.randint(1, 5); Q = q * 1e-7 + s1 * 1e-3 * 4 * math.pi * (a / 100) ** 2; v = Q / (4 * math.pi * (x / 100) ** 2) * 1e6
    return N(r"A \(‹q/10›\ \mathrm{\mu C}\) point charge is at the centre of a sphere of radius \(‹a›\) cm that carries \(‹s1›\ \mathrm{mC/m^2}\). Find \(D\) at \(r=‹x›\) cm.", v, [q * 1e-7 / (4 * math.pi * (x / 100) ** 2) * 1e6, s1 * 1e3 * (a / x) ** 2, Q / (4 * math.pi * (a / 100) ** 2) * 1e6, v / 2, v * (x / 100)], r"\mu C/m^2", r"Add the charge inside \(r\). \(Q_{enc}=‹q*1e-7›+(‹s1›\times10^{-3})(4\pi)(‹a/100›)^2=‹Q›\) C. \(D=\frac{Q_{enc}}{4\pi(‹x/100›)^2}=\)‹ANS›.")
@c.t(4)
def ring(r):
    q, a, z = r.randint(2, 60), r.choice([3, 4, 5, 6, 8, 10]), r.choice([3, 4, 6, 8, 12, 15]); A, Z = a / 100, z / 100; v = KC * q * 1e-9 * Z / (A * A + Z * Z) ** 1.5
    return N(r"A ring of radius \(‹a›\) cm carries \(‹q›\) nC spread evenly. Find \(E\) on its axis, \(‹z›\) cm from the centre.", v, [KC * q * 1e-9 / Z ** 2, KC * q * 1e-9 / (A * A + Z * Z), KC * q * 1e-9 * A / (A * A + Z * Z) ** 1.5 if a != z else v * 2, v / 2, KC * q * 1e-9 / A ** 2], "V/m", r"\(E=\frac{kQz}{(a^2+z^2)^{3/2}}=\frac{k(‹q›\times10^{-9})(‹Z›)}{(‹A›^2+‹Z›^2)^{3/2}}=\)‹ANS›.")

# ---------------------------------------------------------------- M5
c.module(5, "Potential, energy, conductors and capacitance", "Potential & capacitance", "PUP IM Topics 4, 5; Hayt Ch. 4, 5, 7", r"""
Find the work done in moving a charge and the potential difference between two points
Find the potential of point charges, line charges and a dipole, and get E from V
Find the energy stored in a set of charges, in a field and in a capacitor
Use the current, resistance and boundary rules for conductors, and solve Laplace's equation in one dimension
""", r"""
Work to move a charge :: W=-Q\int_{init}^{final}\mathbf E\cdot d\mathbf L
Potential difference :: V_{AB}=\frac WQ=-\int_B^A\mathbf E\cdot d\mathbf L=V_A-V_B
Potential of a point charge :: V=\frac{Q}{4\pi\varepsilon_0r}\qquad(V=0\text{ at infinity})
Potential difference near a point charge :: V_{AB}=\frac{Q}{4\pi\varepsilon_0}\left(\frac1{r_A}-\frac1{r_B}\right)
Potential difference near a line charge :: V_{AB}=\frac{\rho_L}{2\pi\varepsilon_0}\ln\frac{\rho_B}{\rho_A}
Conservative property :: \oint\mathbf E\cdot d\mathbf L=0
Field from potential :: \mathbf E=-\nabla V
Dipole moment and potential :: \mathbf p=Q\mathbf d,\qquad V=\frac{\mathbf p\cdot\mathbf a_r}{4\pi\varepsilon_0r^2}=\frac{p\cos\theta}{4\pi\varepsilon_0r^2}
Dipole field :: \mathbf E=\frac{p}{4\pi\varepsilon_0r^3}(2\cos\theta\,\mathbf a_r+\sin\theta\,\mathbf a_\theta)
Energy of point charges :: W_E=\frac12\sum_{m}Q_mV_m
Energy density in a field :: w_E=\frac12\mathbf D\cdot\mathbf E=\frac12\varepsilon E^2,\qquad W_E=\int\tfrac12\varepsilon E^2\,dv
Ohm's law, point form :: \mathbf J=\sigma\mathbf E=\rho_v\mathbf v
Current and resistance :: I=\int_S\mathbf J\cdot d\mathbf S,\qquad R=\frac{L}{\sigma S}
Continuity of current :: \nabla\cdot\mathbf J=-\frac{\partial\rho_v}{\partial t}
Conductor surface :: E_t=0,\qquad D_N=\varepsilon_0E_N=\rho_S
Capacitance :: C=\frac{Q}{V}
Energy in a capacitor :: W=\tfrac12CV^2=\tfrac12QV=\frac{Q^2}{2C}
Poisson and Laplace :: \nabla^2V=-\frac{\rho_v}{\varepsilon},\qquad \nabla^2V=0\ \text{(no charge)}
""", r"""
Working with vectors is slow. The electrostatic field is conservative, so it can be described by a single scalar, the **potential**. Find the potential first and the field follows from a derivative.

# 5.1 Work and potential difference
To move a positive charge against the field you must do work. The minus sign says that you work **against** the electric force.
@Work to move a charge
Divide by the charge to get the potential difference. It is the work per coulomb to bring a charge **from B to A**.
@Potential difference
where: V_{AB} = potential of A with respect to B (V = J/C) ; B = the starting (reference) point
For a point charge the integral gives a simple result. Choosing zero potential at infinity defines the absolute potential.
@Potential of a point charge
@Potential difference near a point charge
A line charge has no usable reference at infinity, so only differences are used.
@Potential difference near a line charge
Potentials are scalars. The potential of many charges is the ordinary sum of the separate potentials.
@Conservative property
This is Kirchhoff's voltage law written for fields: going around any closed path costs no work. Surfaces of constant potential are **equipotential surfaces**. Field lines cross them at 90°, and moving along one takes no work.
ex: work through a field
E = 5x a_x + 5y a_y V/m. Find the work to move 4 C from B(1, 0, 0) to A(0, 2, 0).
$ W&=-4\left[\int_1^05x\,dx+\int_0^25y\,dy\right]
$ &=-4\left[-2.5+10\right]=-30\ \mathrm J
ans: −30 J; the field does the work. The path does not matter here, because the curl of E is zero.
ex: potential difference
Find V_AB for a 2 nC point charge, with A at 10 cm and B at 20 cm.
$ V_{AB}&=\frac{2\times10^{-9}}{4\pi\varepsilon_0}\left(\frac{1}{0.1}-\frac1{0.2}\right)=‹2e-9*kc*5›\ \mathrm V
ans: ‹sci(2e-9*kc*5)› V

# 5.2 Getting the field from the potential
The field points from high potential to low potential, opposite to the gradient.
@Field from potential
!equi | Equipotentials (dashed) and field lines (solid) of a dipole cross at right angles. | 430
ex: E from V
V = 50x²yz + 20y² V. Find E at P(1, 2, 3).
$ \mathbf E&=-(100xyz)\mathbf a_x-(50x^2z+40y)\mathbf a_y-(50x^2y)\mathbf a_z
$ \mathbf E_P&=-600\mathbf a_x-230\mathbf a_y-100\mathbf a_z\ \mathrm{V/m}
ans: the magnitude is ‹sci(sqrt(600**2+230**2+100**2))› V/m

# 5.3 The electric dipole
Two equal and opposite charges a small distance d apart form a dipole. The **dipole moment** points from the negative charge to the positive charge.
@Dipole moment and potential
@Dipole field
The total charge is zero, so the fields almost cancel far away. V falls as \(1/r^2\) and E falls as \(1/r^3\), one power faster than for a single charge.
ex: potential of a dipole
p = 6 a_z nC·m is at the origin. Find V at r = 4 m, θ = 20°.
$ V&=\frac{(6\times10^{-9})\cos20^\circ}{4\pi\varepsilon_0(4)^2}=‹6e-9*cos(radians(20))*kc/16›\ \mathrm V
ans: ‹sci(6e-9*cos(radians(20))*kc/16)› V

# 5.4 Energy in the electrostatic field
Bringing charges together takes work, and that work is stored. For a set of charges, each \(V_m\) is the potential at charge m due to all the **others**.
@Energy of point charges
The energy can also be seen as stored in the field itself.
@Energy density in a field
ex: energy of three charges
Three 2 μC charges sit at the corners of a triangle with 0.5 m sides. Find the stored energy.
$ W_E&=3\times\frac{Q^2}{4\pi\varepsilon_0R}=\frac{3(2\times10^{-6})^2(8.988\times10^9)}{0.5}=‹3*4e-12*kc/.5›\ \mathrm J
ans: ‹sci(3*4e-12*kc/.5)› J (three pairs, each counted once)

# 5.5 Current and conductors
Current density **J** is the current per square metre. In a conductor it is proportional to the field.
@Ohm's law, point form
where: \mathbf J = current density (A/m²) ; \sigma = conductivity (S/m) ; \rho_v\mathbf v = charge density times drift velocity (convection current)
@Current and resistance
Charge cannot disappear. If current flows out of a region, the charge inside must be falling.
@Continuity of current
| Material | Conductivity σ (S/m)
| Silver | \(6.17\times10^7\)
| Copper | \(5.80\times10^7\)
| Aluminum | \(3.82\times10^7\)
| Sea water | about 5
| Glass | about \(10^{-12}\)
Under static conditions a conductor obeys four rules:
- There is no field inside: \(\mathbf E=0\).
- Any charge sits on the surface.
- The whole conductor is one equipotential.
- Just outside, the field is normal to the surface.
@Conductor surface
**Method of images.** A charge at height h above a large grounded plane acts as if there were an equal and opposite charge at depth h below it. Remove the plane, keep the image, and use point charges.
!image | A charge above a grounded plane and its image. | 400

# 5.6 Capacitance
Two conductors with +Q and −Q have a voltage V between them. Their ratio depends only on the shape and the insulator.
@Capacitance
@Energy in a capacitor
The formulas for parallel plates, coaxial cables and spheres are in module 6, because they include the dielectric.
ex: charged capacitor
A 6 μF capacitor is charged with 7 mC. Find the voltage and the stored energy.
$ V&=\frac QC=\frac{7\times10^{-3}}{6\times10^{-6}}=‹7000/6›\ \mathrm V
$ W&=\tfrac12QV=\tfrac12(7\times10^{-3})(‹7000/6›)=‹.5*7e-3*7000/6›\ \mathrm J
ans: ‹sci(7000/6)› V and ‹sci(.5*7e-3*7000/6)› J

# 5.7 Poisson's and Laplace's equations
Usually you know the voltages on the conductors, not the charges. Combine \(\nabla\cdot\mathbf D=\rho_v\) with \(\mathbf E=-\nabla V\) to get an equation for V alone.
@Poisson and Laplace
Solve it, fit the constants to the known voltages, then differentiate to get E. The **uniqueness theorem** says that a solution that fits Laplace's equation and the boundary voltages is the only one.
| Geometry | Solution between the conductors
| Parallel plates | \(V=V_0\,x/d\)
| Coaxial cylinders | \(V=V_0\dfrac{\ln(b/\rho)}{\ln(b/a)}\)
| Concentric spheres | \(V=V_0\dfrac{1/r-1/b}{1/a-1/b}\)
ex: potential in a coaxial cable
a = 1 mm is at 100 V and b = 5 mm is grounded. Find V at ρ = 2 mm.
$ V&=100\,\frac{\ln(5/2)}{\ln(5/1)}=‹100*log(2.5)/log(5)›\ \mathrm V
ans: ‹sci(100*log(2.5)/log(5))› V, not the 75 V that a straight line would give

tip: Key ideas
- Potential difference is work per unit charge and does not depend on the path.
- \(\mathbf E=-\nabla V\): the field points toward lower potential.
- Potentials add as plain numbers. Fields add as vectors.
- A conductor in static equilibrium is an equipotential with zero field inside.

trap:
- Leaving out the minus sign in \(W=-Q\int\mathbf E\cdot d\mathbf L\).
- Mixing up \(V_{AB}\) and \(V_{BA}\). The second letter is the reference.
- Counting each pair of charges twice in the stored energy.
- Using \(1/r^2\) for the potential of a point charge. It is \(1/r\).
""", r"""
No work is needed to move a charge along which surface? :: An equipotential surface :: A Gaussian surface :: A surface parallel to the field lines :: The surface of an insulator :: The potential is the same everywhere on it, so \(W=Q\,\Delta V=0\).
The electric field is related to the potential by :: \(\mathbf E=-\nabla V\) :: \(\mathbf E=\nabla V\) :: \(\mathbf E=-\nabla\cdot V\) :: \(\mathbf E=\nabla\times V\) :: The field points toward decreasing potential.
How does the potential of a single point charge vary with distance? :: As \(1/r\) :: As \(1/r^2\) :: As \(1/r^3\) :: As \(\ln r\) :: The field goes as \(1/r^2\); its integral goes as \(1/r\).
Far from an electric dipole, the field \(\mathbf E\) falls as :: \(1/r^3\) :: \(1/r^2\) :: \(1/r\) :: \(1/r^4\) :: The two charges nearly cancel, so the field falls one power faster than for a single charge.
The static electric field inside a conductor is :: zero :: equal to the field outside :: equal to \(\rho_S/\varepsilon_0\) :: largest at the centre :: Free charge moves until the inside field is cancelled.
The dipole moment vector points :: from the negative charge to the positive charge :: from the positive charge to the negative charge :: perpendicular to the line joining the charges :: along the electric field between the charges :: By definition \(\mathbf p=Q\mathbf d\) with \(\mathbf d\) drawn from −Q to +Q.
What does \(\oint\mathbf E\cdot d\mathbf L=0\) express for static fields? :: Kirchhoff's voltage law :: Kirchhoff's current law :: Ohm's law :: Coulomb's law :: The voltages around a closed path add up to zero.
Where does extra charge placed on a solid conductor end up? :: On its surface :: At its centre :: Spread evenly through the volume :: Half inside and half outside :: Like charges repel and move as far apart as possible.
Just outside a conductor, the electric field is :: normal to the surface :: tangent to the surface :: zero :: parallel to the nearest edge :: A tangential part would make charge move, so it must be zero in the static case.
Laplace's equation applies where :: there is no volume charge :: the field is zero :: the material is a conductor :: the charge density is constant :: Setting \(\rho_v=0\) in Poisson's equation gives \(\nabla^2V=0\).
The voltage across a capacitor is doubled. Its stored energy becomes :: four times as large :: twice as large :: half as large :: unchanged :: \(W=\frac12CV^2\).
The continuity equation \(\nabla\cdot\mathbf J=-\partial\rho_v/\partial t\) states that :: charge is conserved :: energy is conserved :: current is always zero :: voltage is constant :: Current leaving a region equals the rate at which its charge falls.
In the method of images, a charge above a grounded plane is replaced by the charge and :: an equal and opposite charge the same distance below the plane :: an equal charge of the same sign below the plane :: an opposite charge on the plane :: a line charge along the plane :: The pair makes the plane an equipotential of 0 V, as required.
One electronvolt is the energy gained by an electron moving through :: 1 V :: 1 J :: 1 C :: 1 V/m :: \(W=QV=1.602\times10^{-19}\ \mathrm J\).
""")

@c.t(5)
def vab(r):
    q, a = r.randint(1, 60), r.choice([5, 10, 12, 20, 25]); b = a + r.choice([5, 10, 15, 30, 75]); v = KC * q * 1e-9 * (100 / a - 100 / b)
    return N(r"Find \(V_{AB}\) for a \(‹q›\) nC point charge in free space, with A at \(‹a›\) cm and B at \(‹b›\) cm from it.", v, [-v, KC * q * 1e-9 * 100 / (b - a), KC * q * 1e-9 * 100 / a, KC * q * 1e-9 * (1e4 / a ** 2 - 1e4 / b ** 2), v / 100], "V", r"\(V_{AB}=\frac{Q}{4\pi\varepsilon_0}\left(\frac1{r_A}-\frac1{r_B}\right)=\frac{‹q›\times10^{-9}}{4\pi\varepsilon_0}\left(\frac1{‹a/100›}-\frac1{‹b/100›}\right)=\)‹ANS›.")
@c.t(5)
def vsum(r):
    a, b = r.randint(2, 40), -r.randint(2, 40); x, y = r.choice([(3, 4), (4, 3), (6, 8), (5, 12)]); R = math.hypot(x, y); v = KC * 1e-9 * (a / R + b / y)
    if abs(v) < .3: return vsum(r)
    return N(r"\(Q_1=‹a›\) nC is at the origin and \(Q_2=‹b›\) nC is at \((‹x›,0,0)\) m. Find the potential at \((‹x›,‹y›,0)\), with zero at infinity.", v, [KC * 1e-9 * (a / R - b / y), KC * 1e-9 * (a / R ** 2 + b / y ** 2), KC * 1e-9 * (a + b) / R if a + b else v * 3, -v, KC * 1e-9 * (a / x + b / y)], "V", r"Potentials add as scalars. The distances are \(‹R›\) m and \(‹y›\) m. \(V=\frac{1}{4\pi\varepsilon_0}\left(\frac{‹a›\times10^{-9}}{‹R›}+\frac{‹b›\times10^{-9}}{‹y›}\right)=\)‹ANS›.")
@c.t(5)
def wk(r):
    a, b, q = r.randint(2, 9), r.randint(2, 9), r.randint(1, 6); p, s = (r.randint(0, 3), r.randint(0, 3)), (r.randint(0, 4), r.randint(0, 4)); I = a / 2 * (s[0] ** 2 - p[0] ** 2) + b * (s[1] - p[1]); v = -q * I
    if I == 0 or p == s: return wk(r)
    return N(r"\(\mathbf E=‹a›x\,\mathbf a_x+‹b›\,\mathbf a_y\) V/m. Find the work needed to move a \(‹q›\) C charge from \((‹p[0]›,\ ‹p[1]›)\) to \((‹s[0]›,\ ‹s[1]›)\) m.", v, [-v, -I, v * 2, -q * (a * (s[0] - p[0]) + b * (s[1] - p[1])), v / 2], "J", r"\(W=-Q\int\mathbf E\cdot d\mathbf L=-‹q›\left[\frac{‹a›}{2}(‹s[0]›^2-‹p[0]›^2)+‹b›(‹s[1]›-‹p[1]›)\right]=\)‹ANS›.")
@c.t(5)
def efv(r):
    a, b = r.randint(2, 20), r.randint(2, 20); x, y, z = rv(r, 3); g = (-2 * a * x * y, -a * x * x, -b); v = mag(g)
    return N(r"\(V=‹a›x^2y+‹b›z\) volts. Find the magnitude of \(\mathbf E\) at \(P‹P3((x,y,z))›\) m.", v, [abs(a * x * x * y + b * z) + .5, abs(sum(g)) + .1, math.hypot(g[0], g[1]), mag((g[0] / 2, g[1], g[2])), v / 2], "V/m", r"\(\mathbf E=-\nabla V=-‹2*a›xy\,\mathbf a_x-‹a›x^2\,\mathbf a_y-‹b›\,\mathbf a_z=‹V(*g)›\). \(E=\)‹ANS›.")
@c.t(5)
def dip(r):
    p, R, t = r.randint(2, 50), r.choice([.5, 1, 1.5, 2, 3, 4]), r.choice([10, 20, 30, 40, 50, 60, 70]); v = KC * p * 1e-9 * math.cos(math.radians(t)) / R ** 2
    return N(r"A dipole \(\mathbf p=‹p›\,\mathbf a_z\) nC·m is at the origin. Find \(V\) at \(r=‹R›\) m, \(\theta=‹t›^\circ\).", v, [KC * p * 1e-9 / R ** 2, KC * p * 1e-9 * math.sin(math.radians(t)) / R ** 2, v / R if R != 1 else v * 2, v * 2 * R if R != .5 else v / 3, v / 2], "V", r"\(V=\frac{p\cos\theta}{4\pi\varepsilon_0r^2}=\frac{(‹p›\times10^{-9})\cos‹t›^\circ}{4\pi\varepsilon_0(‹R›)^2}=\)‹ANS›.")
@c.t(5)
def wpts(r):
    n, q, d = r.choice([2, 3]), r.randint(2, 20), r.choice([.1, .2, .25, .4, .5, 2]); k = 1 if n == 2 else 3; v = k * KC * q * q * 1e-12 / d; t = "Two" if n == 2 else "Three"; e = "" if n == 2 else " at the corners of an equal-sided triangle"
    return N(r"‹t› point charges of \(‹q›\ \mathrm{\mu C}\) each are \(‹d›\) m apart‹e›. Find the stored energy.", v, [2 * v, v / 2, v / d if d != 1 else v * 3, v / 3 if n == 3 else v * 3, v * 1.5], "J", r"There ‹'is 1 pair' if n==2 else 'are 3 pairs'›, each counted once. \(W=‹k›\times\frac{Q^2}{4\pi\varepsilon_0R}=‹k›\times\frac{(‹q›\times10^{-6})^2}{4\pi\varepsilon_0(‹d›)}=\)‹ANS›.")
@c.t(5)
def res(r):
    m, s = r.choice([("copper", 5.8e7), ("aluminum", 3.82e7), ("silver", 6.17e7)]); L, d = r.choice([10, 25, 50, 100, 200, 500]), r.choice([.5, 1, 1.5, 2, 3]); S = math.pi * (d / 2000) ** 2; v = L / s / S
    return N(r"Find the dc resistance of \(‹L›\) m of ‹m› wire with a diameter of \(‹d›\) mm. Use \(\sigma=‹s›\) S/m.", v, [v / 4, v * 2, v / 2, v * math.pi, v / 1000], r"\Omega", r"\(S=\pi(‹d/2›\times10^{-3})^2=‹S›\ \mathrm{m^2}\). \(R=\frac{L}{\sigma S}=\frac{‹L›}{(‹s›)(‹S›)}=\)‹ANS›.")
@c.t(5)
def rhos(r):
    E = r.choice([20, 35, 50, 80, 120, 250, 400]); v = E0 * E * 1e3 * 1e9
    return N(r"The field just outside a conductor in air is \(‹E›\) kV/m, normal to the surface. Find the surface charge density.", v, [v / 2, v * 2, v / 1000, E / 8.854, v * math.pi], "nC/m^2", r"\(\rho_S=D_N=\varepsilon_0E_N=(8.854\times10^{-12})(‹E›\times10^3)=\)‹ANS›.")
@c.t(5)
def capQ(r):
    C, V0 = r.choice([2, 4.7, 6, 10, 15, 22, 47]), r.choice([12, 24, 50, 100, 200, 400]); w = r.random() < .5; v = (.5 * C * 1e-6 * V0 ** 2 * 1e3) if w else C * V0
    return N(r"A \(‹C›\ \mathrm{\mu F}\) capacitor is charged to \(‹V0›\) V. Find the ‹'stored energy' if w else 'charge on it'›.", v, [2 * v, v / 2, v * 10, v / 10, v * 4], "mJ" if w else r"\mu C", r"\(W=\frac12CV^2=\frac12(‹C›\times10^{-6})(‹V0›)^2=\)‹ANS›." if w else r"\(Q=CV=(‹C›)(‹V0›)=\)‹ANS›.")
@c.t(5)
def lapl(r):
    a = r.choice([1, 2, 3, 4]); b = a + r.choice([3, 4, 6, 8]); x = r.randint(a + 1, b - 1); V0 = r.choice([20, 50, 100, 200, 500]); s = r.random() < .5
    v = V0 * (1 / x - 1 / b) / (1 / a - 1 / b) if s else V0 * math.log(b / x) / math.log(b / a); o = V0 * math.log(b / x) / math.log(b / a) if s else V0 * (1 / x - 1 / b) / (1 / a - 1 / b)
    return N(r"‹'Two concentric spheres' if s else 'The conductors of a coaxial cable'› have radii \(‹a›\) mm (at \(‹V0›\) V) and \(‹b›\) mm (grounded). Find the potential at a radius of \(‹x›\) mm.", v, [V0 * (b - x) / (b - a), o, V0 - v, V0 * a / x, v / 2], "V", (r"The solution of Laplace's equation for spheres. \(V=V_0\frac{1/r-1/b}{1/a-1/b}=‹V0›\frac{1/‹x›-1/‹b›}{1/‹a›-1/‹b›}=\)‹ANS›." if s else r"The solution of Laplace's equation for cylinders. \(V=V_0\frac{\ln(b/\rho)}{\ln(b/a)}=‹V0›\frac{\ln(‹b›/‹x›)}{\ln(‹b›/‹a›)}=\)‹ANS›."))
@c.t(5)
def wden(r):
    E, er = r.choice([20, 50, 100, 250, 400, 800]), r.choice([1, 2.2, 3, 4.5, 6]); v = .5 * er * E0 * (E * 1e3) ** 2
    return N(r"Find the energy density of a \(‹E›\) kV/m field in a material with \(\varepsilon_r=‹er›\).", v, [2 * v, v / er if er != 1 else v * 3, v / 1e3, .5 * er * E0 * E * 1e3, v * 4], "J/m^3", r"\(w_E=\frac12\varepsilon_r\varepsilon_0E^2=\frac12(‹er›)(8.854\times10^{-12})(‹E›\times10^3)^2=\)‹ANS›.")

# ---------------------------------------------------------------- M6
c.module(6, "Dielectric materials and boundary conditions", "Dielectrics", "PUP IM Topic 5; Hayt Ch. 5", r"""
Explain polarization and use P, D, E and susceptibility together
Find the capacitance of parallel plates, coaxial cables, spheres and a two-wire line
Combine dielectrics in series and in parallel
Apply the boundary conditions between two dielectrics and find the bending of field lines
""", r"""
Polarization :: \mathbf P=\lim_{\Delta v\to0}\frac{1}{\Delta v}\sum\mathbf p_i=\chi_e\varepsilon_0\mathbf E
Flux density in a dielectric :: \mathbf D=\varepsilon_0\mathbf E+\mathbf P=\varepsilon_r\varepsilon_0\mathbf E
Susceptibility and relative permittivity :: \varepsilon_r=1+\chi_e,\qquad \varepsilon=\varepsilon_r\varepsilon_0
Polarization from D :: P=\left(1-\frac1{\varepsilon_r}\right)D
Torque and energy of a dipole :: \mathbf T=\mathbf p\times\mathbf E,\qquad U=-\mathbf p\cdot\mathbf E
Tangential boundary condition :: E_{t1}=E_{t2},\qquad \frac{D_{t1}}{D_{t2}}=\frac{\varepsilon_1}{\varepsilon_2}
Normal boundary condition :: D_{N1}-D_{N2}=\rho_S,\qquad \rho_S=0:\ \varepsilon_1E_{N1}=\varepsilon_2E_{N2}
Refraction of field lines :: \frac{\tan\theta_1}{\tan\theta_2}=\frac{\varepsilon_{r1}}{\varepsilon_{r2}}
Parallel-plate capacitor :: C=\frac{\varepsilon_r\varepsilon_0S}{d}
Field between plates :: E=\frac Vd=\frac{\rho_S}{\varepsilon_r\varepsilon_0}
Coaxial capacitor :: C=\frac{2\pi\varepsilon_r\varepsilon_0L}{\ln(b/a)}
Spherical capacitor :: C=\frac{4\pi\varepsilon_r\varepsilon_0}{\dfrac1a-\dfrac1b}
Isolated sphere :: C=4\pi\varepsilon_0a
Two-wire line :: \frac CL=\frac{\pi\varepsilon}{\cosh^{-1}(D/2a)}\approx\frac{\pi\varepsilon}{\ln(D/a)}
Dielectrics in series :: \frac1C=\sum\frac{d_i}{\varepsilon_{ri}\varepsilon_0S}
Dielectrics in parallel :: C=\sum\frac{\varepsilon_{ri}\varepsilon_0S_i}{d}
""", r"""
An insulator has no free charge, but its bound charges can shift a little. That small shift weakens the field inside the material and lets a capacitor hold more charge.

# 6.1 Polarization
A field pulls the positive and negative parts of each atom or molecule slightly apart, which makes tiny dipoles.
- **Nonpolar** materials have no dipoles of their own. The field creates them.
- **Polar** materials (such as water) already have dipoles, pointing in random directions. The field lines them up.
The polarization **P** is the dipole moment per unit volume. In most materials it is proportional to the field.
@Polarization
where: \mathbf P = polarization (C/m²) ; \chi_e = electric susceptibility (no unit) ; \mathbf p_i = moment of one dipole (C·m)
The flux density now has two parts: one from the field and one from the material.
@Flux density in a dielectric
@Susceptibility and relative permittivity
Combining these gives a short form that needs only D and \(\varepsilon_r\).
@Polarization from D
A dipole in a uniform field feels no net force, but it feels a torque that turns it toward the field. Its energy is lowest when it points along the field.
@Torque and energy of a dipole
!polar | Dipoles in a dielectric line up with the applied field. The bound charge on the faces weakens the field inside. | 460
| Material | \(\varepsilon_r\) (typical)
| Air | 1.0006
| Teflon | 2.1
| Polyethylene | 2.26
| Glass | 4 to 7
| Mica | 5.4
| Distilled water | 80
| Barium titanate | about 1200
The **dielectric strength** is the largest field a material can take before it breaks down. For air it is about 3 MV/m.
ex: D, E and P
In a material with ε_r = 3.6, D = 285 nC/m². Find E and P.
$ E&=\frac{D}{\varepsilon_r\varepsilon_0}=\frac{285\times10^{-9}}{3.6(8.854\times10^{-12})}=‹285e-9/3.6/e0›\ \mathrm{V/m}
$ P&=\left(1-\frac{1}{3.6}\right)(285)=‹285*(1-1/3.6)›\ \mathrm{nC/m^2}
ans: ‹sci(285e-9/3.6/e0)› V/m and ‹sci(285*(1-1/3.6))› nC/m²

# 6.2 Boundary conditions
At the surface between two dielectrics, split each field into a part along the surface (t) and a part normal to it (N). A small closed loop gives the first rule; a small pillbox gives the second.
**Tangential E is continuous.**
@Tangential boundary condition
**Normal D is continuous** when there is no free charge on the surface.
@Normal boundary condition
Dividing one rule by the other gives the bending of the field lines, with the angles measured from the **normal**.
@Refraction of field lines
!bound | Field lines bend away from the normal in the material with the larger permittivity. | 420
| | Dielectric to dielectric | Dielectric to conductor
| Tangential | \(E_{t1}=E_{t2}\) | \(E_t=0\)
| Normal | \(D_{N1}=D_{N2}\) | \(D_N=\rho_S\)
ex: crossing a boundary
The plane z = 0 separates region 1 (z > 0, ε_r1 = 4) from region 2 (ε_r2 = 2). E1 = 5a_x − 2a_y + 3a_z kV/m. Find E2.
$ \mathbf E_{t2}&=\mathbf E_{t1}=5\mathbf a_x-2\mathbf a_y
$ E_{N2}&=\frac{\varepsilon_{r1}}{\varepsilon_{r2}}E_{N1}=\frac42(3)=6
$ \mathbf E_2&=5\mathbf a_x-2\mathbf a_y+6\mathbf a_z\ \mathrm{kV/m}
ans: the normal is a_z, so only the z part changes

# 6.3 Capacitance of common shapes
In every case: put ±Q on the conductors, find the field with Gauss's law, integrate to get V, and divide.
@Parallel-plate capacitor
@Field between plates
where: S = plate area (m²) ; d = plate separation (m) ; \rho_S = charge density on the plates (C/m²)
@Coaxial capacitor
@Spherical capacitor
where: a = inner radius (m) ; b = outer radius (m) ; L = length of the cable (m)
Let the outer sphere go to infinity. A single sphere still has a capacitance.
@Isolated sphere
For two parallel wires of radius a with centres D apart:
@Two-wire line
The simple form is good when D is much larger than a.
!caps | Parallel-plate, coaxial and spherical capacitors. | 620
ex: coaxial cable
RG-59 cable has a = 0.292 mm, b = 1.855 mm and ε_r = 2.25. Find the capacitance of 5 m.
$ C&=\frac{2\pi(2.25)(8.854\times10^{-12})(5)}{\ln(1.855/0.292)}=‹2*pi*2.25*e0*5/log(1.855/.292)›\ \mathrm F
ans: ‹sci(2*pi*2.25*e0*5/log(1.855/.292)*1e12)› pF

# 6.4 Capacitors with more than one dielectric
If the layers are **stacked between the plates** (the boundary is parallel to the plates), D is the same in each layer. They act like capacitors in series.
@Dielectrics in series
If the materials sit **side by side** (the boundary is normal to the plates), E is the same in each. They act like capacitors in parallel.
@Dielectrics in parallel
ex: three layers
S = 0.40 m². The layers are ε_r = 3, 1 mm; ε_r = 4, 2 mm; ε_r = 6, 2.5 mm. Find C.
$ \sum\frac{d_i}{\varepsilon_{ri}}&=\frac{1}{3}+\frac24+\frac{2.5}{6}=1.25\ \mathrm{mm}
$ C&=\frac{\varepsilon_0S}{\sum d_i/\varepsilon_{ri}}=\frac{(8.854\times10^{-12})(0.40)}{1.25\times10^{-3}}=‹e0*.4/1.25e-3›\ \mathrm F
ans: ‹sci(e0*.4/1.25e-3*1e9)› nF

trap: 
- Assuming E is the same in stacked layers. D is the same; E is larger where \(\varepsilon_r\) is smaller.
- Measuring the refraction angle from the surface. It is measured from the normal.
- Using the diameter in place of the radius. In \(\ln(b/a)\) the ratio is safe, but not in \(4\pi\varepsilon_0a\).

tip: Key ideas
- \(\mathbf D=\varepsilon_0\mathbf E+\mathbf P\). D counts only free charge.
- Tangential E and normal D cross a dielectric boundary unchanged.
- A dielectric multiplies the capacitance by \(\varepsilon_r\).
- Battery disconnected: Q is fixed. Battery connected: V is fixed.

tip: Heads-up on the PUP module
- Topic 5 prints the two-dielectric formula upside down. Its expression \(\frac{\varepsilon_{r2}d_1+\varepsilon_{r1}d_2}{\varepsilon_0\varepsilon_{r1}\varepsilon_{r2}A}\) is \(1/C\), not \(C\). A capacitance must grow with the area A.
- The dipole moment is written \(2aq\) there because the module calls the separation 2a. It is the same as \(p=Qd\).
""", r"""
Polarization \(\mathbf P\) is defined as :: dipole moment per unit volume :: charge per unit area of the plates :: flux per unit volume :: force per unit dipole :: Its unit is C·m/m³ = C/m².
A dielectric slab fills the space between capacitor plates. The capacitance :: increases by the factor \(\varepsilon_r\) :: decreases by the factor \(\varepsilon_r\) :: does not change :: increases by the factor \(\chi_e\) :: \(C=\varepsilon_r\varepsilon_0S/d\).
At the boundary between two dielectrics with no surface charge, which pair is continuous? :: Tangential E and normal D :: Tangential D and normal E :: Tangential E and tangential D :: Normal E and normal D :: These two results come from a small loop and a small pillbox.
What is the relation between susceptibility and relative permittivity? :: \(\chi_e=\varepsilon_r-1\) :: \(\chi_e=\varepsilon_r+1\) :: \(\chi_e=1/\varepsilon_r\) :: \(\chi_e=\varepsilon_r\varepsilon_0\) :: A vacuum has \(\varepsilon_r=1\) and no polarization, so \(\chi_e=0\).
The largest field an insulator can take before it conducts is its :: dielectric strength :: dielectric constant :: permittivity :: susceptibility :: Beyond it the material breaks down. For air it is about 3 MV/m.
A capacitor is charged, then disconnected from the battery. A dielectric is slid in. The voltage :: decreases :: increases :: stays the same :: becomes zero :: Q is fixed and C grows, so \(V=Q/C\) falls.
A capacitor stays connected to a battery while a dielectric is slid in. The stored energy :: increases :: decreases :: stays the same :: becomes zero :: V is fixed and C grows, so \(\frac12CV^2\) grows.
Two dielectric layers are stacked between plates, with the boundary parallel to the plates. The combination acts like :: capacitors in series :: capacitors in parallel :: a single capacitor with the average \(\varepsilon_r\) :: a resistor and a capacitor :: The same flux passes through both layers.
Which molecules have a permanent dipole moment? :: Polar molecules, such as water :: Nonpolar molecules, such as nitrogen :: Only metal atoms :: Only ionised gases :: The field turns existing dipoles in a polar material.
The energy of a dipole in an electric field is lowest when \(\mathbf p\) is :: parallel to \(\mathbf E\) :: opposite to \(\mathbf E\) :: perpendicular to \(\mathbf E\) :: at 45° to \(\mathbf E\) :: \(U=-pE\cos\theta\) is most negative at \(\theta=0\).
The torque on a dipole in a uniform field is greatest when the angle between \(\mathbf p\) and \(\mathbf E\) is :: 90° :: 0° :: 45° :: 180° :: \(T=pE\sin\theta\).
In stacked dielectric layers, the field \(\mathbf E\) is strongest in the layer with :: the smallest permittivity :: the largest permittivity :: the greatest thickness :: the largest area :: D is the same, so \(E=D/\varepsilon\) is largest where \(\varepsilon\) is smallest.
The plate separation of an air capacitor is halved. The capacitance :: doubles :: halves :: stays the same :: becomes four times as large :: \(C\propto1/d\).
""")

@c.t(6)
def pp(r):
    S, d, er = r.choice([20, 50, 80, 120, 200, 400]), r.choice([.1, .2, .5, 1, 2]), r.choice([1, 2.1, 2.26, 3.5, 5.4, 6]); v = er * E0 * S * 1e-4 / (d * 1e-3) * 1e12
    return N(r"Parallel plates of area \(‹S›\ \mathrm{cm^2}\) are \(‹d›\) mm apart with \(\varepsilon_r=‹er›\) between them. Find the capacitance.", v, [v / er if er != 1 else v * 2, v * 100, v / 10, v * 4 * math.pi, v / 2], "pF", r"\(C=\frac{\varepsilon_r\varepsilon_0S}{d}=\frac{‹er›(8.854\times10^{-12})(‹S›\times10^{-4})}{‹d›\times10^{-3}}=\)‹ANS›.")
@c.t(6)
def coax(r):
    a = r.choice([.25, .3, .5, .8, 1]); b = round(a * r.choice([3, 3.5, 4, 5, 6, 8]), 3); er, L = r.choice([1, 2.1, 2.25, 2.26, 3]), r.choice([1, 2, 5, 10, 20]); v = 2 * math.pi * er * E0 * L / math.log(b / a) * 1e12
    return N(r"A coaxial cable has \(a=‹a›\) mm, \(b=‹b›\) mm and \(\varepsilon_r=‹er›\). Find the capacitance of \(‹L›\) m.", v, [v / 2, 2 * math.pi * er * E0 * L / math.log10(b / a) * 1e12, v * 2, 2 * math.pi * er * E0 * L / (b / a) * 1e12, v / er if er != 1 else v * 3], "pF", r"\(C=\frac{2\pi\varepsilon_r\varepsilon_0L}{\ln(b/a)}=\frac{2\pi(‹er›)(8.854\times10^{-12})(‹L›)}{\ln(‹b›/‹a›)}=\)‹ANS›.")
@c.t(6)
def sphc(r):
    a = r.randint(2, 10); b = a + r.randint(1, 8); er = r.choice([1, 2, 3.5, 5]); v = 4 * math.pi * er * E0 / (100 / a - 100 / b) * 1e12
    return N(r"Concentric spheres have radii of \(‹a›\) cm and \(‹b›\) cm with \(\varepsilon_r=‹er›\) between them. Find the capacitance.", v, [v / 2, 4 * math.pi * er * E0 * (b - a) / 100 * 1e12, 4 * math.pi * er * E0 * a / 100 * 1e12, v / er if er != 1 else v * 3, v * 2], "pF", r"\(C=\frac{4\pi\varepsilon_r\varepsilon_0}{1/a-1/b}=\frac{4\pi(‹er›)(8.854\times10^{-12})}{1/‹a/100›-1/‹b/100›}=\)‹ANS›.")
@c.t(6)
def pol_(r):
    er, D = r.choice([2, 2.5, 3.6, 4, 5, 6, 8]), r.randint(5, 90) * 5; w = r.random() < .5; v = D * (1 - 1 / er) if w else D * 1e-9 / er / E0
    return N(r"A dielectric with \(\varepsilon_r=‹er›\) has \(D=‹D›\ \mathrm{nC/m^2}\). Find the ‹'polarization P' if w else 'field intensity E'›.", v, [D / er, D * (er - 1), D * er, v * 2, v / 3] if w else [D * 1e-9 / E0, v * er * er, v / 2, v * (er - 1), v / er], "nC/m^2" if w else "V/m", r"\(P=\left(1-\frac1{\varepsilon_r}\right)D=\left(1-\frac1{‹er›}\right)(‹D›)=\)‹ANS›." if w else r"\(E=\frac{D}{\varepsilon_r\varepsilon_0}=\frac{‹D›\times10^{-9}}{(‹er›)(8.854\times10^{-12})}=\)‹ANS›.")
@c.t(6)
def bnd(r):
    e1, e2 = r.sample([1, 2, 3, 4, 5, 6, 8], 2); x, y, z = rv(r, 9); f = lambda v: r"\(" + V(*v) + r"\)"
    return Mc(r"The plane \(z=0\) separates dielectrics with \(\varepsilon_{r1}=‹e1›\) (\(z\gt0\)) and \(\varepsilon_{r2}=‹e2›\) (\(z\lt0\)). In region 1, \(\mathbf E_1=‹V(x,y,z)›\) kV/m. Find \(\mathbf E_2\) in kV/m.", [f((x, y, z * e1 / e2)), f((x, y, z * e2 / e1)), f((x * e1 / e2, y * e1 / e2, z)), f((x, y, z)), f((x * e2 / e1, y * e2 / e1, z))], r"The normal is \(\mathbf a_z\). The tangential part \(‹V(x,y,0)›\) does not change. Normal D is continuous, so \(E_{z2}=\frac{\varepsilon_{r1}}{\varepsilon_{r2}}E_{z1}=\frac{‹e1›}{‹e2›}(‹z›)=‹z*e1/e2›\) kV/m.")
@c.t(6)
def refr(r):
    e1, e2 = r.sample([1, 2, 2.5, 3, 4, 5, 6], 2); t = r.choice([15, 20, 25, 30, 35, 40, 50, 60]); T = math.tan(math.radians(t)); v = math.degrees(math.atan(T * e2 / e1)); s = math.sin(math.radians(t)) * e1 / e2
    return N(r"A field line meets a dielectric boundary at \(‹t›^\circ\) from the normal in medium 1 (\(\varepsilon_{r1}=‹e1›\)). Find its angle from the normal in medium 2 (\(\varepsilon_{r2}=‹e2›\)).", v, [math.degrees(math.atan(T * e1 / e2)), 90 - v, t * e2 / e1 if t * e2 / e1 < 90 else t / 2, t, math.degrees(math.asin(s)) if s < 1 else 45.5], r"^\circ", r"\(\tan\theta_2=\frac{\varepsilon_{r2}}{\varepsilon_{r1}}\tan\theta_1=\frac{‹e2›}{‹e1›}\tan‹t›^\circ=‹T*e2/e1›\). \(\theta_2=\)‹ANS›.")
@c.t(6)
def ser(r):
    S = r.choice([.02, .05, .1, .25, .4]); a, b = r.sample([2, 3, 4, 5, 6], 2); p, q = r.choice([.5, 1, 1.5, 2]), r.choice([.5, 1, 2, 3]); k = p / a + q / b; v = E0 * S / k * 1e3 * 1e12; par = E0 * S * 1e3 * 1e12 * (a / p + b / q)
    return N(r"A \(‹S›\ \mathrm{m^2}\) capacitor has two stacked layers: \(\varepsilon_{r1}=‹a›\), \(‹p›\) mm and \(\varepsilon_{r2}=‹b›\), \(‹q›\) mm. Find its capacitance.", v, [par, E0 * S * (a + b) / 2 / (p + q) * 1e15, v / 2, E0 * S / (p + q) * 1e15, 2 * v], "pF", r"The layers are in series. \(\sum\frac{d_i}{\varepsilon_{ri}}=\frac{‹p›}{‹a›}+\frac{‹q›}{‹b›}=‹k›\) mm. \(C=\frac{\varepsilon_0S}{\sum d_i/\varepsilon_{ri}}=\frac{(8.854\times10^{-12})(‹S›)}{‹k›\times10^{-3}}=\)‹ANS›.")
@c.t(6)
def parl(r):
    S1, S2, d = r.choice([20, 30, 50]), r.choice([10, 40, 60]), r.choice([.5, 1, 2]); a, b = r.sample([1, 2, 3, 4, 6], 2); v = E0 * (a * S1 + b * S2) * 1e-4 / (d * 1e-3) * 1e12; c1, c2 = a * S1, b * S2
    return N(r"Plates \(‹d›\) mm apart hold two dielectrics side by side: \(‹S1›\ \mathrm{cm^2}\) of \(\varepsilon_r=‹a›\) and \(‹S2›\ \mathrm{cm^2}\) of \(\varepsilon_r=‹b›\). Find the total capacitance.", v, [v * c1 * c2 / (c1 + c2) ** 2, E0 * (S1 + S2) * 1e-1 / d * 1e12 * (a + b), v / 2, E0 * (S1 + S2) * .1 / d * 1e12, v * 10], "pF", r"The voltage is the same, so the parts are in parallel. \(C=\frac{\varepsilon_0}{d}(\varepsilon_{r1}S_1+\varepsilon_{r2}S_2)=\frac{8.854\times10^{-12}}{‹d›\times10^{-3}}(‹a*S1+b*S2›\times10^{-4})=\)‹ANS›.")
@c.t(6)
def findk(r):
    er = r.choice([1.8, 2.2, 2.6, 3.1, 4.4, 5.2]); S, d, V0 = r.choice([.05, .1, .28, .4]), r.choice([.1, .2, .5]), r.choice([12, 24, 50, 100]); W = float(sig(.5 * er * E0 * S / (d * 1e-3) * V0 ** 2 * 1e6, 4)); v = W * 1e-6 * 2 * d * 1e-3 / (E0 * S * V0 ** 2)
    return N(r"Parallel plates of \(‹S›\ \mathrm{m^2}\), \(‹d›\) mm apart, store \(‹W›\ \mathrm{\mu J}\) at \(‹V0›\) V. Find the relative permittivity of the dielectric.", v, [v / 2, v * 2, v - 1, v + 1, v * 1.5], "", r"From the energy, \(C=\frac{2W}{V^2}=‹2*W*1e-6/V0**2›\) F. \(\varepsilon_r=\frac{Cd}{\varepsilon_0S}=\)‹ANS›.", 3)
@c.t(6)
def twow(r):
    a, D = r.choice([1, 1.5, 2, 3]), r.choice([10, 20, 30, 50, 85]); x = D * 10 / a; v = math.pi * E0 / math.acosh(x / 2) * 1e12
    return N(r"Two parallel wires of radius \(‹a›\) mm have centres \(‹D›\) cm apart in air. Find the capacitance per metre.", v, [2 * v, v / 2, 2 * math.pi * E0 / math.log(x) * 1.0005e12, math.pi * E0 / math.log10(x) * 1e12, v * math.pi], "pF/m", r"\(\frac CL=\frac{\pi\varepsilon_0}{\cosh^{-1}(D/2a)}=\frac{\pi(8.854\times10^{-12})}{\cosh^{-1}(‹x/2›)}=\)‹ANS›.")
@c.t(6)
def torq(r):
    p, E, t = r.randint(2, 40), r.choice([5, 10, 25, 40, 60]), r.choice([20, 30, 40, 50, 60, 70]); w = r.random() < .5; k = p * E; v = k * math.sin(math.radians(t)) if w else -k * math.cos(math.radians(t))
    return N(r"A dipole of \(‹p›\) nC·m makes \(‹t›^\circ\) with a \(‹E›\) kV/m field. Find the ‹'torque on it' if w else 'potential energy'›.", v, [-k * math.cos(math.radians(t)) if not w and False else k * math.cos(math.radians(t)), k, -k, k * math.sin(math.radians(t)) if not w else k * math.tan(math.radians(t)) * 1.001, v / 2], r"\mu N\,m" if w else r"\mu J", r"\(T=pE\sin\theta=(‹p›)(‹E›)\sin‹t›^\circ=\)‹ANS›. The factors nC and kV/m give micro-units." if w else r"\(U=-pE\cos\theta=-(‹p›)(‹E›)\cos‹t›^\circ=\)‹ANS›. The factors nC and kV/m give micro-units.")
