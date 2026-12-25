from em_core import *

# ---------------------------------------------------------------- M7
c.module(7, "Steady magnetic fields: Biot-Savart and Ampere's law", "Steady magnetic field", "PUP IM Topic 6; Hayt Ch. 8", r"""
Find the magnetic field of a straight wire, a loop and a finite wire with the Biot-Savart law
Use Ampere's circuital law for wires, coaxial cables, sheets, solenoids and toroids
Relate H, B and magnetic flux, and find the flux through a surface
Explain why magnetic field lines have no ends, and use the vector and scalar potentials
""", r"""
Biot-Savart law :: d\mathbf H=\frac{I\,d\mathbf L\times\mathbf a_R}{4\pi R^2}
Infinite straight wire :: \mathbf H=\frac{I}{2\pi\rho}\,\mathbf a_\phi
Finite straight wire :: \mathbf H=\frac{I}{4\pi\rho}(\sin\alpha_2-\sin\alpha_1)\,\mathbf a_\phi
Circular loop, on its axis :: \mathbf H=\frac{Ia^2}{2(a^2+z^2)^{3/2}}\,\mathbf a_z,\qquad H_{centre}=\frac{I}{2a}
Ampere's circuital law :: \oint\mathbf H\cdot d\mathbf L=I_{enc}
Ampere's law, point form :: \nabla\times\mathbf H=\mathbf J
Solid wire of radius a :: H_\phi=\frac{I\rho}{2\pi a^2}\ (\rho\le a),\qquad H_\phi=\frac{I}{2\pi\rho}\ (\rho\ge a)
Coaxial cable, in the shield :: H_\phi=\frac{I}{2\pi\rho}\,\frac{c^2-\rho^2}{c^2-b^2}\qquad(b\lt\rho\lt c)
Infinite current sheet :: \mathbf H=\tfrac12\mathbf K\times\mathbf a_N
Solenoid and toroid :: H=\frac{NI}{d}\ \text{(long solenoid)},\qquad H_\phi=\frac{NI}{2\pi\rho}\ \text{(toroid)}
Flux density :: \mathbf B=\mu_0\mathbf H,\qquad \mu_0=4\pi\times10^{-7}\ \mathrm{H/m}
Magnetic flux :: \Phi=\int_S\mathbf B\cdot d\mathbf S
Gauss's law for magnetism :: \oint_S\mathbf B\cdot d\mathbf S=0,\qquad \nabla\cdot\mathbf B=0
Flux beside a long wire :: \Phi=\frac{\mu_0I\,l}{2\pi}\ln\frac{\rho_2}{\rho_1}
Vector magnetic potential :: \mathbf B=\nabla\times\mathbf A,\qquad \mathbf A=\int\frac{\mu_0I\,d\mathbf L}{4\pi R}
Scalar magnetic potential :: \mathbf H=-\nabla V_m\qquad(\mathbf J=0)
""", r"""
Charges at rest make an electric field. Charges that move at a steady rate, a direct current, make a **steady magnetic field**. The two laws in this module mirror the two of module 4: Biot-Savart is like Coulomb's law, and Ampere's law is like Gauss's law.
| Electric | Magnetic
| Coulomb's law, field of a small charge | Biot-Savart law, field of a small current element
| Gauss's law, closed surface | Ampere's law, closed path
| E (V/m), D (C/m²) | H (A/m), B (T = Wb/m²)
| Lines start and end on charge | Lines close on themselves

# 7.1 Biot-Savart law
A short piece of current \(I\,d\mathbf L\) produces a small field that falls as \(1/R^2\). The cross product makes the field perpendicular to both the current and the line to the point.
@Biot-Savart law
where: d\mathbf H = field of the small element (A/m) ; I\,d\mathbf L = current times its length vector (A·m) ; \mathbf a_R = unit vector from the element to the point ; R = distance (m)
Adding all the elements of an infinitely long straight wire gives circles around the wire.
@Infinite straight wire
**Right-hand rule:** point the thumb along the current; the fingers curl in the direction of **H**.
!wire | The field of a long wire circles the current. A dot marks current out of the page and a cross marks current into the page. | 430
For a wire of finite length, measure the angles at the point, from the perpendicular to each end.
@Finite straight wire
An end that lies below the foot of the perpendicular has a negative angle. For an infinite wire, \(\alpha_2=90^\circ\) and \(\alpha_1=-90^\circ\), which brings back the first formula.
On the axis of a circular loop, the sideways parts cancel.
@Circular loop, on its axis
ex: square loop
A square loop with 0.2 m sides carries 5 A. Find H at its centre.
$ \rho&=0.1\ \mathrm m,\qquad \alpha_2=45^\circ,\ \alpha_1=-45^\circ
$ H_{side}&=\frac{5}{4\pi(0.1)}(2\sin45^\circ)=‹5/(4*pi*.1)*sqrt(2)›\ \mathrm{A/m}
$ H&=4H_{side}=‹4*5/(4*pi*.1)*sqrt(2)›\ \mathrm{A/m}
ans: ‹sci(4*5/(4*pi*.1)*sqrt(2))› A/m, normal to the loop

# 7.2 Ampere's circuital law
The line integral of **H** around any closed path equals the current that passes through it.
@Ampere's circuital law
As with Gauss's law, pick a path on which H is constant and along the path, or else perpendicular to it. The point form says that current is what makes H circulate.
@Ampere's law, point form
**Solid wire.** Inside, only the part of the current within radius ρ counts. H rises linearly, reaches its peak at the surface, then falls as \(1/\rho\).
@Solid wire of radius a
!solidH | Field of a solid wire against distance from its centre. | 400
**Coaxial cable.** The inner conductor (radius a) carries I and the shield (from b to c) carries it back. Between them the field is that of a single wire. Inside the shield it drops, and outside the cable it is zero.
@Coaxial cable, in the shield
**Current sheet.** A flat sheet carrying **K** amperes per metre of width makes a uniform field on each side.
@Infinite current sheet
**Solenoid and toroid.** N turns wrapped on a long tube of length d give a nearly uniform field inside. Bent into a ring, the coil becomes a toroid and keeps all of its field inside.
@Solenoid and toroid
!coils | Field inside a solenoid and inside a toroid. | 520
ex: field inside a coaxial cable
a = 2 mm, b = 7 mm, c = 8 mm, I = 10 A. Find H at ρ = 1 mm, 5 mm and 7.5 mm.
$ H(1\ \mathrm{mm})&=\frac{10(0.001)}{2\pi(0.002)^2}=‹10*.001/(2*pi*4e-6)›\ \mathrm{A/m}
$ H(5\ \mathrm{mm})&=\frac{10}{2\pi(0.005)}=‹10/(2*pi*.005)›\ \mathrm{A/m}
$ H(7.5\ \mathrm{mm})&=\frac{10}{2\pi(0.0075)}\cdot\frac{8^2-7.5^2}{8^2-7^2}=‹10/(2*pi*.0075)*(64-56.25)/15›\ \mathrm{A/m}
ans: about ‹sci(10*.001/(2*pi*4e-6),3)›, ‹sci(10/(2*pi*.005),3)› and ‹sci(10/(2*pi*.0075)*(64-56.25)/15,3)› A/m

# 7.3 Flux density and magnetic flux
In free space the flux density is proportional to H.
@Flux density
where: \mathbf B = magnetic flux density (T, or Wb/m²) ; \mathbf H = magnetic field intensity (A/m) ; \mu_0 = permeability of free space
@Magnetic flux
Isolated magnetic poles have never been found. Every line that enters a closed surface also leaves it.
@Gauss's law for magnetism
A common problem is the flux through a rectangle of length l lying beside a long wire, between distances \(\rho_1\) and \(\rho_2\).
@Flux beside a long wire
ex: flux beside a wire
A wire carries 30 A. Find the flux through a rectangle 0.5 m long that reaches from 2 cm to 10 cm from the wire.
$ \Phi&=\frac{(4\pi\times10^{-7})(30)(0.5)}{2\pi}\ln\frac{10}{2}=‹mu0*15/(2*pi)*log(5)›\ \mathrm{Wb}
ans: ‹sci(mu0*15/(2*pi)*log(5)*1e6)› μWb

# 7.4 Magnetic potentials
Because \(\nabla\cdot\mathbf B=0\), B can always be written as the curl of another vector, the **vector magnetic potential** A (Wb/m). It points along the current that makes it, which often makes the integral easier than Biot-Savart.
@Vector magnetic potential
Where there is no current, a **scalar magnetic potential** \(V_m\) (amperes) can be used in the same way as V. Unlike V, it can have many values at one point, because each trip around a current adds I.
@Scalar magnetic potential
ex: field from a vector potential
A = −(ρ²/4) a_z Wb/m. Find B at ρ = 2 m.
$ \mathbf B&=\nabla\times\mathbf A=-\frac{\partial A_z}{\partial\rho}\,\mathbf a_\phi=\frac{\rho}{2}\,\mathbf a_\phi
ans: 1 a_φ T

tip: Key ideas
- Straight wire: \(I/2\pi\rho\). Centre of a loop: \(I/2a\). They differ by a factor of π.
- Ampere's law needs only the current **inside** the path.
- Magnetic field lines are closed loops, so the net flux out of any closed surface is zero.
- H depends on the current. B also depends on the material.

trap:
- Mixing the formulas for the wire and the loop.
- Using the full current inside a solid conductor. Use the fraction \(\rho^2/a^2\).
- Forgetting the current in the shield of a coaxial cable. Outside, the total is zero.
- Measuring α from the wire. It is measured from the perpendicular.
""", r"""
The magnetic field lines around a long straight current are :: circles around the wire :: straight lines away from the wire :: lines parallel to the wire :: spirals along the wire :: The cross product in Biot-Savart gives the \(\mathbf a_\phi\) direction.
What is the unit of magnetic field intensity \(\mathbf H\)? :: A/m :: Wb/m² :: H/m :: T :: From Ampere's law, H times a length gives amperes.
\(\nabla\cdot\mathbf B=0\) means that :: isolated magnetic poles do not exist :: the magnetic field is zero :: the magnetic field is conservative :: there is no current :: Lines of B never start or end, so nothing acts as a source.
Ampere's circuital law relates the line integral of \(\mathbf H\) to :: the current enclosed by the path :: the charge enclosed by the path :: the flux through the path :: the total current in the circuit :: \(\oint\mathbf H\cdot d\mathbf L=I_{enc}\).
The magnetic field outside an ideal coaxial cable with equal and opposite currents is :: zero :: \(I/2\pi\rho\) :: \(I/\pi\rho\) :: uniform :: The net current inside an outside path is \(I-I=0\).
Which law is the magnetic counterpart of Coulomb's law? :: Biot-Savart law :: Ampere's law :: Faraday's law :: Lenz's law :: Both give the field of a small source and fall as \(1/R^2\).
Where is H largest for a solid round wire with uniform current? :: At the surface :: At the centre :: Far from the wire :: It is the same everywhere :: It rises linearly inside and falls as \(1/\rho\) outside.
The field inside an ideal long solenoid is :: uniform and along the axis :: zero :: circular around the axis :: strongest at the winding :: \(H=NI/d\) does not depend on the position inside.
Point your right thumb along a current. Your fingers curl in the direction of :: \(\mathbf H\) :: the force on the wire :: \(\mathbf E\) :: \(\mathbf J\) :: This is the right-hand rule for a straight wire.
The vector magnetic potential is defined so that :: \(\mathbf B=\nabla\times\mathbf A\) :: \(\mathbf B=-\nabla\mathbf A\) :: \(\mathbf B=\nabla\cdot\mathbf A\) :: \(\mathbf A=\nabla\times\mathbf B\) :: The divergence of a curl is zero, so \(\nabla\cdot\mathbf B=0\) holds by itself.
The scalar magnetic potential can be used only where :: there is no current density :: there is no flux :: the material is iron :: the field is uniform :: \(\mathbf H=-\nabla V_m\) needs \(\nabla\times\mathbf H=0\), so \(\mathbf J=0\).
Two long parallel wires carry equal currents in the same direction. At the midpoint between them, H is :: zero :: twice the field of one wire :: equal to the field of one wire :: along the wires :: The two fields are equal and opposite there.
The current in a circular loop is doubled and its radius is doubled. H at the centre :: stays the same :: doubles :: becomes four times as large :: halves :: \(H=I/2a\).
""")

@c.t(7)
def hwire(r):
    I, d = r.randint(2, 60), r.choice([1, 2, 4, 5, 8, 10, 15, 20]); b = r.random() < .5; h = I / (2 * math.pi * d / 100); v = MU0 * h * 1e6 if b else h
    return N(r"A long straight wire carries \(‹I›\) A in air. Find ‹'B' if b else 'H'› at \(‹d›\) cm from it.", v, [v * math.pi, v / 2, 2 * v, v / 100, v / math.pi], r"\mu T" if b else "A/m", r"\(B=\frac{\mu_0I}{2\pi\rho}=\frac{(4\pi\times10^{-7})(‹I›)}{2\pi(‹d/100›)}=\)‹ANS›." if b else r"\(H=\frac{I}{2\pi\rho}=\frac{‹I›}{2\pi(‹d/100›)}=\)‹ANS›.")
@c.t(7)
def hloop(r):
    I, a = r.randint(1, 30), r.choice([2, 4, 5, 8, 10, 12, 15]); z = r.choice([0, 0, 3, 5, 6, 9]); A, Z = a / 100, z / 100; v = I * A * A / (2 * (A * A + Z * Z) ** 1.5)
    return N(r"A circular loop of radius \(‹a›\) cm carries \(‹I›\) A. Find \(H\) ‹'at its centre' if z==0 else 'on its axis, \\('+str(z)+'\\) cm from the centre'›.", v, [I / (2 * math.pi * A), 2 * v, v / 2, I / (2 * A) if z else I / (4 * math.pi * A), I / (2 * math.hypot(A, Z)) if z else I / A * 1.5], "A/m", r"\(H=\frac{I}{2a}=\frac{‹I›}{2(‹A›)}=\)‹ANS›." if z == 0 else r"\(H=\frac{Ia^2}{2(a^2+z^2)^{3/2}}=\frac{‹I›(‹A›)^2}{2(‹A›^2+‹Z›^2)^{3/2}}=\)‹ANS›.")
@c.t(7)
def hsq(r):
    I, s = r.randint(1, 30), r.choice([.1, .2, .3, .4, .5, 1]); v = 2 * math.sqrt(2) * I / (math.pi * s)
    return N(r"A square loop with \(‹s›\) m sides carries \(‹I›\) A. Find \(H\) at its centre.", v, [v / 4, I / s, v / math.sqrt(2), v / 2, 4 * I / (2 * math.pi * s / 2)], "A/m", r"Each side is a finite wire with \(\rho=‹s/2›\) m and angles of \(\pm45^\circ\). \(H=4\times\frac{I}{4\pi\rho}(2\sin45^\circ)=4\times\frac{‹I›}{4\pi(‹s/2›)}(1.414)=\)‹ANS›.")
@c.t(7)
def hin(r):
    I, a = r.randint(5, 60), r.choice([2, 3, 4, 5, 6]); x = r.randint(1, a - 1); v = I * x / 1000 / (2 * math.pi * (a / 1000) ** 2)
    return N(r"A solid wire of radius \(‹a›\) mm carries \(‹I›\) A spread evenly. Find \(H\) at \(‹x›\) mm from its centre.", v, [I / (2 * math.pi * x / 1000), I / (2 * math.pi * a / 1000), v * a / x if x * x != a else v * 3, v / 2, v * x / a], "A/m", r"Only the current inside \(\rho\) counts. \(H=\frac{I\rho}{2\pi a^2}=\frac{‹I›(‹x/1000›)}{2\pi(‹a/1000›)^2}=\)‹ANS›.")
@c.t(7)
def hcoax(r):
    I, b = r.randint(5, 40), r.randint(5, 9); d = b + r.randint(2, 3); x = b + 1; k = (d * d - x * x) / (d * d - b * b); h = I / (2 * math.pi * x / 1000); v = h * k
    return N(r"A coaxial cable carries \(‹I›\) A, returning in a shield from \(b=‹b›\) mm to \(c=‹d›\) mm. Find \(H\) at \(\rho=‹x›\) mm.", v, [h, h * (1 - k), 0, h * (d - x) / (d - b), v / 2], "A/m", r"The point is inside the shield, where part of the return current is enclosed. \(H=\frac{I}{2\pi\rho}\cdot\frac{c^2-\rho^2}{c^2-b^2}=\frac{‹I›}{2\pi(‹x/1000›)}\cdot\frac{‹d›^2-‹x›^2}{‹d›^2-‹b›^2}=\)‹ANS›.")
@c.t(7)
def sol(r):
    n, L, I = r.choice([200, 400, 500, 800, 1200, 1500]), r.choice([20, 25, 40, 50, 80]), r.choice([.2, .5, 1.5, 2, 3, 5]); v = MU0 * n * I / (L / 100) * 1e3
    return N(r"A long air-core solenoid has \(‹n›\) turns in \(‹L›\) cm and carries \(‹I›\) A. Find \(B\) inside.", v, [v / 2, v * L / 100, v / 1000 * n / 10, v * 2, v / math.pi], "mT", r"\(B=\frac{\mu_0NI}{d}=\frac{(4\pi\times10^{-7})(‹n›)(‹I›)}{‹L/100›}=\)‹ANS›.")
@c.t(7)
def tor(r):
    n, R, I = r.choice([200, 300, 500, 800, 1000]), r.choice([5, 8, 10, 12, 15]), r.choice([.5, 1, 2, 2.5, 4]); v = n * I / (2 * math.pi * R / 100)
    return N(r"A toroid of mean radius \(‹R›\) cm has \(‹n›\) turns carrying \(‹I›\) A. Find \(H\) at the mean radius.", v, [v / 2, v * math.pi, v / n, n * I / (R / 100) * 1.001, v / 100], "A/m", r"\(H=\frac{NI}{2\pi\rho}=\frac{‹n›(‹I›)}{2\pi(‹R/100›)}=\)‹ANS›.")
@c.t(7)
def flx(r):
    I, a, L = r.randint(5, 60), r.randint(1, 5), r.choice([.2, .5, 1, 1.5, 2]); b = a * r.choice([2, 3, 4, 5]) + r.randint(0, 2); v = MU0 * I * L / (2 * math.pi) * math.log(b / a) * 1e6
    return N(r"A long wire carries \(‹I›\) A. Find the flux through a rectangle \(‹L›\) m long, parallel to the wire, from \(‹a›\) cm to \(‹b›\) cm away.", v, [MU0 * I * L / (2 * math.pi) * (b - a) / a * 1e6, 2 * v, v / 2, MU0 * I * L / (2 * math.pi) * math.log10(b / a) * 1e6, v * math.pi], r"\mu Wb", r"B changes with distance, so integrate. \(\Phi=\frac{\mu_0Il}{2\pi}\ln\frac{\rho_2}{\rho_1}=\frac{(4\pi\times10^{-7})(‹I›)(‹L›)}{2\pi}\ln\frac{‹b›}{‹a›}=\)‹ANS›.")
@c.t(7)
def ampJ(r):
    k, a = r.randint(2, 50), r.choice([.01, .02, .05, .1, .2]); x = a * 2; I = k * 2 * math.pi * a ** 3 / 3; v = I / (2 * math.pi * x)
    return N(r"\(\mathbf J=‹k›\rho\,\mathbf a_z\) kA/m² for \(\rho\lt‹a›\) m and zero outside. Find \(H\) at \(\rho=‹x›\) m.", v * 1000, [k * a * math.pi * a * a / (2 * math.pi * x) * 1000, v * 2000, v * 500, k * x * x / 3 * 1000, v * 3000], "A/m", r"\(I_{enc}=\int_0^{2\pi}\int_0^{‹a›}(‹k›\times10^3\rho)\,\rho\,d\rho\,d\phi=‹I*1000›\) A. \(H=\frac{I_{enc}}{2\pi\rho}=\frac{‹I*1000›}{2\pi(‹x›)}=\)‹ANS›.")
@c.t(7)
def twoI(r):
    a, b = r.sample(range(4, 40, 2), 2); d = r.choice([4, 6, 10, 20]); same = r.random() < .5; k = 1 / (2 * math.pi * d / 200); v = abs(a - b) * k if same else (a + b) * k
    return N(r"Parallel wires \(‹d›\) cm apart carry \(‹a›\) A and \(‹b›\) A in ‹'the same direction' if same else 'opposite directions'›. Find \(H\) midway between them.", v, [(a + b) * k if same else abs(a - b) * k, v / 2, a * k, b * k, v * 2], "A/m", r"Between the wires the two fields ‹'oppose' if same else 'add'›. \(H=\frac{‹abs(a-b) if same else a+b›}{2\pi(‹d/200›)}=\)‹ANS›.")
@c.t(7)
def finw(r):
    I, d, L = r.randint(2, 40), r.choice([3, 4, 5, 6, 8]), r.choice([3, 4, 6, 8, 12, 15]); s = L / math.hypot(d, L); v = I / (4 * math.pi * d / 100) * s
    return N(r"A straight wire \(‹L›\) cm long carries \(‹I›\) A. Find its contribution to \(H\) at \(‹d›\) cm from one end, measured perpendicular to the wire.", v, [2 * v, I / (2 * math.pi * d / 100), I / (4 * math.pi * d / 100), I / (4 * math.pi * d / 100) * d / math.hypot(d, L) if d != L else v / 3, v / 2], "A/m", r"At the end, \(\alpha_1=0\) and \(\sin\alpha_2=\frac{‹L›}{\sqrt{‹d›^2+‹L›^2}}=‹s›\). \(H=\frac{I}{4\pi\rho}\sin\alpha_2=\frac{‹I›}{4\pi(‹d/100›)}(‹s›)=\)‹ANS›.")

# ---------------------------------------------------------------- M8
c.module(8, "Magnetic materials, forces and inductance", "Forces & inductance", "PUP IM Topic 6; Hayt Ch. 9", r"""
Find the force on a moving charge and on a current-carrying wire, and the force between wires
Find the torque on a loop and its magnetic moment
Classify magnetic materials and use M, B, H and permeability together
Apply the magnetic boundary conditions, and find inductance and stored energy
""", r"""
Lorentz force :: \mathbf F=Q(\mathbf E+\mathbf v\times\mathbf B)
Radius of a charge's path :: r=\frac{mv}{QB}
Force on a current element :: d\mathbf F=I\,d\mathbf L\times\mathbf B
Force on a straight wire :: \mathbf F=I\mathbf L\times\mathbf B,\qquad F=BIL\sin\theta
Force between parallel wires :: \frac FL=\frac{\mu_0I_1I_2}{2\pi d}
Magnetic moment :: \mathbf m=NIS\,\mathbf a_N
Torque on a loop :: \mathbf T=\mathbf m\times\mathbf B,\qquad T=NBIS\sin\theta
Magnetization :: \mathbf M=\chi_m\mathbf H,\qquad \mathbf B=\mu_0(\mathbf H+\mathbf M)
Permeability :: \mu=\mu_0\mu_r,\qquad \mu_r=1+\chi_m,\qquad \mathbf B=\mu\mathbf H
Curie's law :: \chi_m=\frac{C}{T}\quad\text{(paramagnetic)}
Magnetic boundary conditions :: B_{N1}=B_{N2},\qquad H_{t1}-H_{t2}=K
Bending of magnetic lines :: \frac{\tan\theta_1}{\tan\theta_2}=\frac{\mu_{r1}}{\mu_{r2}}
Self-inductance :: L=\frac{N\Phi}{I}
Inductance of a solenoid or toroid :: L=\frac{\mu N^2S}{l}
Inductance of a coaxial cable :: \frac Ll=\frac{\mu_0}{2\pi}\ln\frac ba
Inductance of a two-wire line :: \frac Ll\approx\frac{\mu_0}{\pi}\ln\frac Da
Magnetic energy :: W=\tfrac12LI^2,\qquad w_H=\tfrac12BH=\frac{B^2}{2\mu}
""", r"""
A magnetic field pushes on moving charge. That push runs every motor and loudspeaker. This module covers the force, how materials change the field, and how a coil stores energy in it.

# 8.1 Force on a moving charge
An electric force acts on any charge. A magnetic force acts only on a charge that **moves**, and it is always perpendicular to the velocity. Together they are the Lorentz force.
@Lorentz force
where: \mathbf v = velocity of the charge (m/s) ; \mathbf B = magnetic flux density (T)
Because the magnetic force is perpendicular to the motion, it does no work. It turns the charge but never speeds it up. In a uniform field the path is a circle.
@Radius of a charge's path
ex: magnetic force on a charge
Q = 18 nC moves at 5×10⁶ m/s in the direction 0.6a_x + 0.75a_y + 0.3a_z in B = −3a_x + 4a_y + 6a_z mT. Find the magnetic force.
$ \mathbf a_v\times\mathbf B&=(0.75\cdot6-0.3\cdot4)\mathbf a_x+(0.3\cdot(-3)-0.6\cdot6)\mathbf a_y+(0.6\cdot4-0.75\cdot(-3))\mathbf a_z
$ &=3.3\mathbf a_x-4.5\mathbf a_y+4.65\mathbf a_z\ \mathrm{mT},\qquad\text{length }‹sqrt(3.3**2+4.5**2+4.65**2)›
$ F&=(18\times10^{-9})(5\times10^6)(‹sqrt(3.3**2+4.5**2+4.65**2)›\times10^{-3})=‹.09*sqrt(3.3**2+4.5**2+4.65**2)*1e-3›\ \mathrm N
ans: ‹sci(.09*sqrt(3.3**2+4.5**2+4.65**2)*1e3)› μN

# 8.2 Force on wires and loops
A current is moving charge, so a wire in a field also feels a force.
@Force on a current element
@Force on a straight wire
Each of two parallel wires sits in the field of the other. Currents in the **same** direction attract; opposite currents repel. (Charges behave the other way round.)
@Force between parallel wires
A loop in a uniform field feels no net force, but it does feel a torque. Its strength is described by the magnetic moment, which points along the normal given by the right-hand rule.
@Magnetic moment
@Torque on a loop
!torque | The forces on opposite sides of a loop form a couple that turns its moment m toward B. | 400
ex: power line
A line carries 2100 A at 60° to the earth's field of 7.5×10⁻⁵ T. Find the force on 120 m.
$ F&=BIL\sin\theta=(7.5\times10^{-5})(2100)(120)\sin60^\circ=‹7.5e-5*2100*120*sin(pi/3)›\ \mathrm N
ans: ‹sci(7.5e-5*2100*120*sin(pi/3))› N

# 8.3 Magnetic materials
Electrons orbit and spin, so each atom is a tiny current loop with a magnetic moment. The **magnetization** M is the total moment per unit volume.
@Magnetization
where: \mathbf M = magnetization (A/m) ; \chi_m = magnetic susceptibility (no unit)
@Permeability
| Type | \(\mu_r\) | Behaviour | Examples
| Diamagnetic | slightly below 1 | weakly repelled | copper, silver, gold, bismuth, silicon
| Paramagnetic | slightly above 1 | weakly attracted | aluminum, platinum, manganese
| Ferromagnetic | hundreds to 100 000 | domains line up; strong; has hysteresis | iron, nickel, cobalt, Permalloy
| Antiferromagnetic | about 1 | neighbouring moments are equal and opposite, so they cancel | chromium, manganese oxide
| Ferrimagnetic | large | opposite but unequal moments; high resistance | ferrites
Heating disturbs the alignment. A paramagnet weakens as the temperature rises, and a ferromagnet becomes paramagnetic above its **Curie temperature**.
@Curie's law
Ferromagnets do not follow a straight line between B and H. Their **hysteresis loop** is traced below.
!hyst | Hysteresis loop. B lags H; the area is the energy lost per cycle in each cubic metre. | 430
- **Residual flux density (remanence)** \(B_r\): the B left when H returns to zero. The ability to keep it is **retentivity**.
- **Coercive force** \(H_c\): the reverse H needed to bring B back to zero.
- **Soft** materials have thin loops and small losses (transformers). **Hard** materials have wide loops (permanent magnets).
**Weber's theory** pictures a magnet as many tiny molecular magnets lined up. The modern **domain theory** explains the same thing with electron spins that line up in regions called domains.

# 8.4 Magnetic boundary conditions
These are the reverse of the electric ones: normal **B** and tangential **H** cross the boundary.
@Magnetic boundary conditions
where: K = surface current density on the boundary (A/m), usually zero
@Bending of magnetic lines
ex: crossing into iron
z = 0 separates region 1 (μ_r1 = 4) from region 2 (μ_r2 = 8), with no surface current. B1 = 2a_x + 6a_z mT. Find B2.
$ B_{z2}&=B_{z1}=6\ \mathrm{mT}
$ B_{x2}&=\frac{\mu_{r2}}{\mu_{r1}}B_{x1}=\frac84(2)=4\ \mathrm{mT}
ans: \(\mathbf B_2=4\mathbf a_x+6\mathbf a_z\) mT

# 8.5 Inductance and energy
Inductance is the flux linkage per ampere. Like capacitance, it depends only on the shape and the material.
@Self-inductance
@Inductance of a solenoid or toroid
where: S = cross-section area (m²) ; l = length of the magnetic path; for a toroid it is \(2\pi\rho_0\) (m)
@Inductance of a coaxial cable
@Inductance of a two-wire line
These leave out the small flux inside the wires, which adds \(\mu_0/8\pi=0.05\ \mathrm{\mu H/m}\) for each wire at low frequency.
@Magnetic energy
ex: iron ring
A ring has a mean radius of 20 cm, a 3 cm × 3 cm section, μ_r = 800 and 350 turns. Find L.
$ L&=\frac{\mu_0\mu_rN^2S}{2\pi\rho_0}=\frac{(4\pi\times10^{-7})(800)(350)^2(9\times10^{-4})}{2\pi(0.20)}=‹mu0*800*350**2*9e-4/(2*pi*.2)›\ \mathrm H
ans: ‹sci(mu0*800*350**2*9e-4/(2*pi*.2)*1e3)› mH

tip: Key ideas
- The magnetic force is perpendicular to both v and B, and does no work.
- Same-direction currents attract.
- Inductance grows with the **square** of the turns.
- Normal B and tangential H are continuous.

trap:
- Forgetting that the cross product order sets the direction. For a negative charge, reverse it.
- Using the diameter where the formula needs the radius.
- Writing the boundary rules the electric way (tangential B is **not** continuous).
- Taking θ in the torque from the plane of the loop. It is measured from the normal.
""", r"""
A magnetic force can change a charge's :: direction but not its speed :: speed but not its direction :: speed and direction :: charge :: The force is perpendicular to the velocity, so it does no work.
Two parallel wires carry current in the same direction. They :: attract each other :: repel each other :: feel no force :: rotate around each other :: Each wire's force points toward the other wire.
Materials with a relative permeability slightly less than 1 are :: diamagnetic :: paramagnetic :: ferromagnetic :: ferrimagnetic :: Their induced moments oppose the applied field.
Aluminum and platinum, with \(\mu_r\) slightly above 1, are :: paramagnetic :: diamagnetic :: ferromagnetic :: antiferromagnetic :: They are weakly attracted to a magnet.
What is the unit of magnetization \(\mathbf M\)? :: A/m :: Wb :: H/m :: T·m :: It is magnetic moment (A·m²) per volume (m³), the same unit as H.
The reverse field intensity needed to bring B back to zero is the :: coercive force :: remanence :: saturation field :: retentivity :: On the hysteresis loop it is \(H_c\), where the curve crosses the H axis.
The flux density that stays when the magnetizing force is removed is the :: remanence :: coercivity :: reluctance :: permeability :: It is \(B_r\) on the hysteresis loop.
The area inside a hysteresis loop represents :: energy lost per cycle in each unit volume :: the maximum flux density :: the inductance :: the permeability :: B times H has the unit J/m³.
At a boundary between two magnetic materials with no surface current, which pair is continuous? :: Normal B and tangential H :: Tangential B and normal H :: Normal B and normal H :: Tangential B and tangential H :: They follow from \(\nabla\cdot\mathbf B=0\) and Ampere's law.
The number of turns of a coil is doubled with everything else fixed. Its inductance :: becomes four times as large :: doubles :: halves :: stays the same :: \(L\propto N^2\).
In which materials do equal neighbouring moments line up in opposite directions and cancel? :: Antiferromagnetic :: Ferrimagnetic :: Ferromagnetic :: Paramagnetic :: In ferrimagnetic materials the opposite moments are unequal, so some field is left.
Which material suits a transformer core? :: Soft magnetic material with a thin loop :: Hard magnetic material with a wide loop :: Diamagnetic material :: Material with a large coercive force :: A thin loop means small hysteresis loss.
The product of current and area of a loop, directed along its normal, is the :: magnetic dipole moment :: magnetic torque :: magnetization :: magnetic flux :: \(\mathbf m=IS\,\mathbf a_N\), in A·m².
Above its Curie temperature a ferromagnetic material becomes :: paramagnetic :: diamagnetic :: a stronger magnet :: superconducting :: Heat destroys the alignment of the domains.
""")

@c.t(8)
def fq(r):
    q, s, B, t = r.randint(2, 60), r.randint(1, 9), r.choice([.05, .1, .2, .5, .8]), r.choice([30, 40, 50, 60, 70]); v = q * s * B * math.sin(math.radians(t)) * 1e-3 * 1e3
    return N(r"A \(‹q›\) nC charge moves at \(‹s›\times10^6\) m/s at \(‹t›^\circ\) to a \(‹B›\) T field. Find the magnetic force on it.", v, [q * s * B, q * s * B * math.cos(math.radians(t)), v / 2, v * 1000, v / B], "mN", r"\(F=QvB\sin\theta=(‹q›\times10^{-9})(‹s›\times10^6)(‹B›)\sin‹t›^\circ=\)‹ANS›.")
@c.t(8)
def lor(r):
    q = r.randint(1, 5); vv, B, E = rv(r, 5), rv(r, 3), rv(r, 9); x = cross(vv, B); g = [q * (e + k) for e, k in zip(E, x)]; f = lambda v: r"\(" + V(*v) + r"\ \mathrm N\)"
    if sum(1 for t in g if t) < 2: return lor(r)
    return Mc(r"\(Q=‹q›\) C moves with \(\mathbf v=‹V(*vv)›\) m/s in \(\mathbf E=‹V(*E)›\) V/m and \(\mathbf B=‹V(*B)›\) T. Find the total force.", [f(g), f([q * (e - k) for e, k in zip(E, x)]), f([q * k for k in x] if any(x) else (1, 1, 1)), f([q * e for e in E]), f([e + k for e, k in zip(E, x)] if q > 1 else [2 * t for t in g])], r"\(\mathbf v\times\mathbf B=‹V(*x)›\). \(\mathbf E+\mathbf v\times\mathbf B=‹V(*[e+k for e,k in zip(E,x)])›\). Multiply by \(Q=‹q›\) to get \(\mathbf F=‹V(*g)›\) N.")
@c.t(8)
def fwire(r):
    B, I, L, t = r.choice([.05, .1, .25, .4, .8, 1.2]), r.randint(2, 40), r.choice([.2, .5, 1, 2, 4]), r.choice([30, 45, 60, 90]); v = B * I * L * math.sin(math.radians(t))
    return N(r"A \(‹L›\) m wire carrying \(‹I›\) A makes \(‹t›^\circ\) with a \(‹B›\) T field. Find the force on it.", v, [B * I * L * math.cos(math.radians(t)) if t not in (45, 90) else 2 * v, B * I / L if L != 1 else v * 3, v / 2, B * I * L * (1 if t != 90 else 1.5), v * 4 * math.pi], "N", r"\(F=BIL\sin\theta=(‹B›)(‹I›)(‹L›)\sin‹t›^\circ=\)‹ANS›.")
@c.t(8)
def fpar(r):
    a, b, d = r.randint(5, 80), r.randint(5, 80), r.choice([1, 2, 5, 10, 20, 25]); v = MU0 * a * b / (2 * math.pi * d / 100) * 1e3
    return N(r"Two long parallel wires \(‹d›\) cm apart carry \(‹a›\) A and \(‹b›\) A. Find the force on each metre.", v, [v / 2, 2 * v, v / (d / 100) , v / 10, v * math.pi], "mN/m", r"\(\frac FL=\frac{\mu_0I_1I_2}{2\pi d}=\frac{(4\pi\times10^{-7})(‹a›)(‹b›)}{2\pi(‹d/100›)}=\)‹ANS›.")
@c.t(8)
def rad(r):
    p = r.random() < .5; m, nm = (1.673e-27, "proton") if p else (9.109e-31, "electron"); s, B = r.randint(2, 40), r.choice([.01, .02, .05, .1, .2, .5]); v = m * s * 1e5 / (1.602e-19 * B) * 1e3
    return N(r"‹'A' if p else 'An'› ‹nm› (\(m=‹m›\) kg, \(\lvert Q\rvert=1.602\times10^{-19}\) C) enters a \(‹B›\) T field at \(‹s›\times10^5\) m/s, perpendicular to it. Find the radius of its path.", v, [2 * v, v / 2, v * B, v / (2 * math.pi), v * 10], "mm", r"The magnetic force turns the particle, \(QvB=mv^2/r\). \(r=\frac{mv}{QB}=\frac{(‹m›)(‹s›\times10^5)}{(1.602\times10^{-19})(‹B›)}=\)‹ANS›.")
@c.t(8)
def tq(r):
    n, I, a, b, B, t = r.choice([1, 10, 20, 50, 100]), r.choice([.5, 1, 2, 5]), r.choice([5, 8, 10, 20]), r.choice([4, 6, 10, 15]), r.choice([.1, .2, .5, .8]), r.choice([30, 50, 60, 90]); k = n * I * a * b * 1e-4 * B; v = k * math.sin(math.radians(t))
    return N(r"A \(‹n›\)-turn coil of \(‹a›\ \mathrm{cm}\times‹b›\ \mathrm{cm}\) carries \(‹I›\) A in a \(‹B›\) T field. Its normal makes \(‹t›^\circ\) with the field. Find the torque.", v, [k * math.cos(math.radians(t)) if t != 90 else 2 * k, v / n if n > 1 else 3 * v, v * 100, k * 1.5, v / 2], "N\\,m", r"\(T=NBIS\sin\theta=(‹n›)(‹B›)(‹I›)(‹a*b*1e-4›)\sin‹t›^\circ=\)‹ANS›.")
@c.t(8)
def mags(r):
    mr, H = r.choice([1.5, 2, 5, 20, 50, 200, 800]), r.choice([50, 80, 120, 200, 400, 600]); w = r.random() < .5; v = (mr - 1) * H if w else MU0 * mr * H * 1e3
    return N(r"A linear magnetic material has \(\mu_r=‹mr›\) and \(H=‹H›\) A/m. Find its ‹'magnetization M' if w else 'flux density B'›.", v, [mr * H, H / mr, (mr + 1) * H, H, v * 2] if w else [MU0 * H * 1e3, MU0 * (mr - 1) * H * 1e3, v / 2, v * 4 * math.pi, MU0 * (mr + 1) * H * 1e3], "A/m" if w else "mT", r"\(M=\chi_mH=(\mu_r-1)H=(‹mr-1›)(‹H›)=\)‹ANS›." if w else r"\(B=\mu_0\mu_rH=(4\pi\times10^{-7})(‹mr›)(‹H›)=\)‹ANS›.")
@c.t(8)
def mb(r):
    a, b = r.sample([1, 2, 3, 4, 5, 8, 10], 2); x, y, z = rv(r, 9); f = lambda v: r"\(" + V(*v) + r"\)"
    return Mc(r"The plane \(z=0\) separates \(\mu_{r1}=‹a›\) (\(z\gt0\)) from \(\mu_{r2}=‹b›\), with no surface current. \(\mathbf B_1=‹V(x,y,z)›\) mT. Find \(\mathbf B_2\) in mT.", [f((x * b / a, y * b / a, z)), f((x * a / b, y * a / b, z)), f((x, y, z * a / b)), f((x, y, z)), f((x, y, z * b / a))], r"Normal B is continuous, so \(B_{z2}=‹z›\) mT. Tangential H is continuous, so tangential B is multiplied by \(\frac{\mu_{r2}}{\mu_{r1}}=\frac{‹b›}{‹a›}\). This gives \(\mathbf B_2=‹V(x*b/a,y*b/a,z)›\) mT.")
@c.t(8)
def Lsol(r):
    n, d, L, mr = r.choice([200, 400, 500, 1000, 1500]), r.choice([1, 2, 3, 4]), r.choice([10, 20, 25, 50]), r.choice([1, 1, 50, 75, 200]); S = math.pi * (d / 200) ** 2; v = MU0 * mr * n * n * S / (L / 100) * 1e3
    return N(r"A solenoid is \(‹L›\) cm long and \(‹d›\) cm in diameter, with \(‹n›\) turns and \(\mu_r=‹mr›\). Find its inductance.", v, [v / n, 4 * v, v / 2, v / math.pi, v / (4 if mr == 1 else mr)], "mH", r"\(S=\pi(‹d/200›)^2=‹S›\ \mathrm{m^2}\). \(L=\frac{\mu_0\mu_rN^2S}{l}=\frac{(4\pi\times10^{-7})(‹mr›)(‹n›)^2(‹S›)}{‹L/100›}=\)‹ANS›.")
@c.t(8)
def Lcoax(r):
    a = r.choice([.265, .3, .5, .8, 1]); b = round(a * r.choice([3, 3.5, 4, 5, 6]), 3); v = MU0 / (2 * math.pi) * math.log(b / a) * 1e6
    return N(r"A nonmagnetic coaxial cable has \(a=‹a›\) mm and \(b=‹b›\) mm. Find its external inductance per metre.", v, [2 * v, v / 2, MU0 / (2 * math.pi) * math.log10(b / a) * 1e6, MU0 / (2 * math.pi) * b / a * 1e6, v / math.pi], r"\mu H/m", r"\(\frac Ll=\frac{\mu_0}{2\pi}\ln\frac ba=(2\times10^{-7})\ln\frac{‹b›}{‹a›}=\)‹ANS›.")
@c.t(8)
def Wl(r):
    n, I, ph = r.choice([100, 200, 400, 1200]), r.choice([.5, 1, 2, 5, 6]), r.choice([.5, 1, 2, 4, 10]); L = n * ph * 1e-3 / I; w = r.random() < .5; v = .5 * n * ph * 1e-3 * I if w else L
    return N(r"A coil of \(‹n›\) turns carries \(‹I›\) A and each turn links \(‹ph›\) mWb. Find ‹'the energy stored' if w else 'its inductance'›.", v, [2 * v, v / 2, v / n, v * I if I != 1 else v * 3, v * 1000], "J" if w else "H", r"\(L=\frac{N\Phi}{I}=\frac{‹n›(‹ph›\times10^{-3})}{‹I›}=‹L›\) H. \(W=\frac12LI^2=\)‹ANS›." if w else r"\(L=\frac{N\Phi}{I}=\frac{‹n›(‹ph›\times10^{-3})}{‹I›}=\)‹ANS›.")

# ---------------------------------------------------------------- M9
c.module(9, "Magnetic circuits and coupled circuits", "Magnetic & coupled circuits", "PUP IM Topics 7, 8; Bird Ch. 7, 11, 24; Alexander & Sadiku Ch. 13", r"""
Solve series and parallel magnetic circuits, including an air gap, with mmf, flux and reluctance
Read a B-H curve and explain hysteresis and eddy-current losses
Find mutual inductance and the coupling coefficient, and use the dot convention
Solve coupled circuits, linear transformers and ideal transformers
""", r"""
Magnetomotive force :: F_m=NI
Magnetizing force :: H=\frac{NI}{l}
Reluctance :: S=\frac{l}{\mu_0\mu_rA}
Ohm's law for magnetic circuits :: \Phi=\frac{F_m}{S},\qquad B=\frac{\Phi}{A}
Series magnetic circuit :: NI=\sum H_il_i=\Phi\sum S_i
Parallel paths :: \Phi=\Phi_1+\Phi_2,\qquad H_1l_1=H_2l_2
Core losses :: P_h=k_hfB_m^{n}\ (n\approx1.6),\qquad P_e=k_ef^2B_m^2t^2
Pull of an air gap :: F=\frac{B^2A}{2\mu_0}
Induced voltage in a coil :: v=N\frac{d\Phi}{dt}=L\frac{di}{dt}
Mutual voltage :: v_2=M\frac{di_1}{dt},\qquad M=\frac{N_2\Phi_{12}}{I_1}
Coupling coefficient :: k=\frac{M}{\sqrt{L_1L_2}},\qquad 0\le k\le1
Coils in series :: L_{aid}=L_1+L_2+2M,\qquad L_{opp}=L_1+L_2-2M
Coils in parallel :: L_{eq}=\frac{L_1L_2-M^2}{L_1+L_2\mp2M}
Energy in coupled coils :: w=\tfrac12L_1i_1^2+\tfrac12L_2i_2^2\pm Mi_1i_2
Reflected impedance :: Z_{in}=R_1+j\omega L_1+Z_R,\qquad Z_R=\frac{\omega^2M^2}{R_2+j\omega L_2+Z_L}
Ideal transformer :: n=\frac{N_2}{N_1}=\frac{V_2}{V_1}=\frac{I_1}{I_2}
Impedance matching :: Z_{in}=\frac{Z_L}{n^2}
Transformer EMF equation :: E=4.44fN\Phi_m
Transformer efficiency :: \eta=\frac{P_{out}}{P_{out}+P_{Fe}+P_{Cu}}
""", r"""
Iron guides magnetic flux much as copper guides current. This lets us solve motors, relays and transformer cores with a circuit instead of a field problem.

# 9.1 The magnetic circuit
A coil of N turns carrying I amperes drives flux around a core. Its driving force is the **magnetomotive force** (mmf). Spread along the path, it gives the magnetizing force.
@Magnetomotive force
@Magnetizing force
The core opposes the flux with its **reluctance**.
@Reluctance
where: l = mean length of the path (m) ; A = cross-section area (m²) ; \mu_r = relative permeability of the core
@Ohm's law for magnetic circuits
| Electric circuit | Magnetic circuit
| emf E (V) | mmf \(F_m=NI\) (A, or ampere-turns)
| current I (A) | flux Φ (Wb)
| resistance \(R=l/\sigma A\) | reluctance \(S=l/\mu A\) (A/Wb, or 1/H)
| conductance | permeance
Two differences matter. Nothing actually flows in a magnetic circuit, so holding a steady flux uses no energy. Also, \(\mu_r\) changes with B, so S is not a constant.
!core | A core with a coil and an air gap, and its equivalent circuit. | 560
ex: ring core
An iron ring has a mean length of 40 cm, an area of 4 cm² and μ_r = 1000. A coil of 200 turns carries 1.5 A. Find the flux.
$ S&=\frac{0.40}{(4\pi\times10^{-7})(1000)(4\times10^{-4})}=‹.4/(mu0*1000*4e-4)›\ \mathrm{A/Wb}
$ \Phi&=\frac{NI}{S}=\frac{300}{‹.4/(mu0*1000*4e-4)›}=‹300/(.4/(mu0*1000*4e-4))›\ \mathrm{Wb}
ans: ‹sci(300/(.4/(mu0*1000*4e-4))*1e3)› mWb, so B = ‹sci(300/(.4/(mu0*1000*4e-4))/4e-4)› T

# 9.2 Series and parallel magnetic circuits
Parts in series carry the same flux, and their mmfs add.
@Series magnetic circuit
An **air gap** has \(\mu_r=1\), so even a 1 mm gap can need more mmf than half a metre of iron. Field lines bulge outward at the gap (**fringing**), which slightly increases the area.
When the flux splits between two limbs, the flux adds and the mmf across each limb is the same.
@Parallel paths
ex: adding an air gap
Cut a 1 mm gap in the ring above. Find the current needed to keep the same flux.
$ S_g&=\frac{0.001}{\mu_0(4\times10^{-4})}=‹.001/(mu0*4e-4)›\ \mathrm{A/Wb}
$ NI&=\Phi(S+S_g)=300+(‹300/(.4/(mu0*1000*4e-4))›)(‹.001/(mu0*4e-4)›)=1050\ \mathrm A
$ I&=\frac{1050}{200}=5.25\ \mathrm A
ans: 5.25 A, 3.5 times as much. The gap needs 750 A; the 40 cm of iron needs only 300 A.
In ferromagnetic cores, read H from the material's **B-H curve** instead of using a fixed \(\mu_r\). As B rises the curve flattens: the core **saturates**, and more current adds little flux.
| Material | Typical \(\mu_r\)
| Cast iron | 100 to 250
| Mild steel | 200 to 800
| Cast steel | 300 to 900
| Silicon iron | 1000 to 5000
| Mumetal | 200 to 5000
| Stalloy | 500 to 6000
An alternating flux also heats the core. **Hysteresis loss** comes from turning the domains and is cut with soft iron or silicon steel. **Eddy-current loss** comes from currents induced in the core itself and is cut by building it from thin insulated sheets (laminations) or ferrite.
@Core losses
Two pole faces separated by a small gap pull on each other.
@Pull of an air gap

# 9.3 Mutual inductance and the dot convention
A changing current makes a changing flux, and the changing flux induces a voltage.
@Induced voltage in a coil
If part of that flux passes through a second coil, a voltage appears there too. This is **mutual inductance**.
@Mutual voltage
where: M = mutual inductance (H) ; \Phi_{12} = the part of coil 1's flux that links coil 2 (Wb)
The coupling coefficient is the fraction of the flux that is shared. It is near 1 for a transformer on an iron core and below 0.5 for loosely coupled air coils.
@Coupling coefficient
**Dot convention.** A current that **enters** the dotted end of one coil makes the mutual voltage in the other coil **positive at its dotted end**. If the current leaves the dot, the mutual voltage is negative there.
!dots | Dot convention: current into the dot gives a positive mutual voltage at the other dot. | 480
Connected in series, the coils help each other if the current enters both dots, and oppose each other otherwise.
@Coils in series
Subtracting the two results gives a way to measure M: \(M=(L_{aid}-L_{opp})/4\). In parallel, use the minus sign in the denominator when the dots are on the same side.
@Coils in parallel
@Energy in coupled coils
ex: coupled coils
L1 = 4 H and L2 = 9 H with k = 0.5. Find M and the two series inductances.
$ M&=k\sqrt{L_1L_2}=0.5\sqrt{36}=3\ \mathrm H
$ L_{aid}&=4+9+6=19\ \mathrm H,\qquad L_{opp}=4+9-6=7\ \mathrm H
ans: M = 3 H; 19 H aiding and 7 H opposing. Check: (19 − 7)/4 = 3.

# 9.4 Linear transformer
Two magnetically coupled coils on a core of constant permeability form a linear (air-core) transformer. The load on the secondary appears in the primary as a **reflected impedance**. The position of the dots does not matter, because M is squared.
@Reflected impedance
ex: reflected impedance
ω = 10 rad/s, M = 2 H, R1 = 5 Ω, L1 = 1 H, R2 = 6 Ω, L2 = 0.8 H, Z_L = 0. Find Z_in.
$ Z_R&=\frac{(10)^2(2)^2}{6+j8}=\frac{400(6-j8)}{100}=24-j32\ \Omega
$ Z_{in}&=5+j10+24-j32=29-j22\ \Omega
ans: 29 − j22 Ω. An inductive secondary looks capacitive from the primary.

# 9.5 Ideal transformer
An ideal transformer has perfect coupling (k = 1), very large reactances and no losses. Voltage follows the turns, and current does the opposite, so the power is the same on both sides.
@Ideal transformer
The module uses \(n=N_2/N_1\). With this choice n > 1 is a **step-up** transformer, n < 1 is **step-down**, and n = 1 is an **isolation** transformer.
@Impedance matching
Matching a load to a source with a transformer gives maximum power transfer.
For a sinusoidal flux, the rms voltage per winding is:
@Transformer EMF equation
A real transformer loses power in the iron (constant) and in the copper (grows with current squared). Efficiency is highest when the two are equal.
@Transformer efficiency
An **autotransformer** uses one winding for both sides. It is smaller and cheaper, but gives no isolation.
ex: ratings
A 9.6 kVA, 2400/120 V ideal transformer has 50 secondary turns. Find n, N1 and the rated currents.
$ n&=\frac{120}{2400}=0.05,\qquad N_1=\frac{50}{0.05}=1000
$ I_1&=\frac{9600}{2400}=4\ \mathrm A,\qquad I_2=\frac{9600}{120}=80\ \mathrm A
ans: n = 0.05, 1000 turns, 4 A and 80 A

tip: Key ideas
- mmf = flux × reluctance, just like V = IR.
- The air gap usually needs most of the mmf.
- Current into a dot makes the other dot positive.
- Voltage goes with the turns, current against them, and impedance with the turns ratio squared.

trap:
- Using the total length for the iron after cutting a gap in a precise problem, or forgetting to change mm to m.
- Mixing up \(n=N_2/N_1\) with the ratio \(a=N_1/N_2\) that some books use. Check which one the problem states.
- Applying a transformer to dc. A steady current induces nothing.
- Letting M exceed \(\sqrt{L_1L_2}\). That is impossible.
""", r"""
Reluctance in a magnetic circuit corresponds to which electric quantity? :: Resistance :: Current :: Voltage :: Conductance :: Flux = mmf / reluctance has the same form as I = V / R.
A small air gap is cut in an iron core. With the same coil current, the flux :: falls sharply :: rises sharply :: stays the same :: reverses :: The gap has \(\mu_r=1\), so its reluctance is large.
Laminating a transformer core reduces :: eddy-current loss :: hysteresis loss :: copper loss :: leakage flux :: Thin insulated sheets break up the paths of the induced currents.
Hysteresis loss is reduced by using a material with :: a thin hysteresis loop :: a wide hysteresis loop :: a high coercive force :: a low electrical resistance :: The loss per cycle equals the area of the loop.
In the dot convention, current entering the dotted end of coil 1 makes the mutual voltage in coil 2 :: positive at its dotted end :: negative at its dotted end :: zero :: positive at its undotted end :: This is the statement of the rule.
The coupling coefficient of an ideal transformer is :: 1 :: 0 :: 0.5 :: greater than 1 :: All of the flux links both coils.
With \(n=N_2/N_1\), a transformer with \(n\gt1\) is :: a step-up transformer :: a step-down transformer :: an isolation transformer :: an autotransformer :: More secondary turns give a higher secondary voltage.
A transformer does not work on steady dc because :: the flux does not change :: the core has no reluctance :: the winding resistance is infinite :: dc cannot magnetize iron :: Voltage is induced only while the flux changes.
In a series magnetic circuit, which quantity is the same in every part? :: Flux :: Flux density :: Magnetizing force :: Reluctance :: Like current in a series electric circuit. B can differ if the area changes.
Ampere-turn is the unit of :: magnetomotive force :: reluctance :: flux density :: permeance :: \(F_m=NI\).
Field lines that bulge outward at an air gap are called :: fringing :: saturation :: leakage :: hysteresis :: Fringing makes the effective area of the gap slightly larger.
What happens to the flux in a saturated core when the current is increased? :: It rises only slightly :: It rises in proportion :: It falls to zero :: It reverses :: The B-H curve is nearly flat after saturation.
The maximum possible mutual inductance of two coils is :: \(\sqrt{L_1L_2}\) :: \(L_1+L_2\) :: \(L_1L_2\) :: \((L_1+L_2)/2\) :: It occurs at \(k=1\).
A transformer runs at its best efficiency when :: copper loss equals iron loss :: copper loss is zero :: iron loss is zero :: the load is removed :: The variable loss equals the constant loss at that point.
Moving one dot of a linear transformer to the other end of its coil changes \(Z_{in}\) :: not at all :: in sign :: by a factor of 2 :: from inductive to capacitive :: The reflected impedance contains \(M^2\).
""")

@c.t(9)
def relu(r):
    l, A, m = r.choice([20, 30, 40, 50, 60]), r.choice([2, 3, 4, 5, 8]), r.choice([400, 500, 800, 1000, 1500, 2000]); v = l / 100 / (MU0 * m * A * 1e-4)
    return N(r"Find the reluctance of a core with a mean length of \(‹l›\) cm, an area of \(‹A›\ \mathrm{cm^2}\) and \(\mu_r=‹m›\).", v, [v * m, v / 100, v * 2, v * 4 * math.pi, v / 2], "A/Wb", r"\(S=\frac{l}{\mu_0\mu_rA}=\frac{‹l/100›}{(4\pi\times10^{-7})(‹m›)(‹A›\times10^{-4})}=\)‹ANS›.")
@c.t(9)
def cflux(r):
    l, A, m, n, I = r.choice([20, 30, 40, 50]), r.choice([2, 4, 5, 6]), r.choice([500, 800, 1000, 1500]), r.choice([100, 200, 300, 400]), r.choice([.5, 1, 1.5, 2]); B = MU0 * m * n * I / (l / 100); v = B * A * 1e-4 * 1e3
    return N(r"A \(‹n›\)-turn coil carrying \(‹I›\) A is wound on a core with \(l=‹l›\) cm, \(A=‹A›\ \mathrm{cm^2}\) and \(\mu_r=‹m›\). Find the flux.", v, [v / m * 100, 2 * v, v / 2, v * 10, B], "mWb", r"\(S=\frac{l}{\mu_0\mu_rA}=‹l/100/(MU0*m*A*1e-4)›\) A/Wb. \(\Phi=\frac{NI}{S}=\frac{‹n*I›}{‹l/100/(MU0*m*A*1e-4)›}=\)‹ANS›.")
@c.t(9)
def gap(r):
    l, g, m, B, n = r.choice([30, 40, 50, 60]), r.choice([.5, 1, 1.5, 2]), r.choice([500, 1000, 1500, 2000]), r.choice([.4, .5, .8, 1, 1.2]), r.choice([200, 400, 500, 800]); a, b = B / MU0 / m * l / 100, B / MU0 * g / 1000; v = (a + b) / n
    return N(r"A core has \(‹l›\) cm of iron (\(\mu_r=‹m›\)) and a \(‹g›\) mm air gap of the same area. What current in \(‹n›\) turns gives \(B=‹B›\) T?", v, [a / n, b / n, abs(b - a) / n if a != b else 3 * v, v / 2, v * n / 100], "A", r"Iron: \(H_il_i=\frac{B}{\mu_0\mu_r}l_i=‹a›\) A. Gap: \(H_gl_g=\frac{B}{\mu_0}l_g=‹b›\) A. \(I=\frac{‹a›+‹b›}{‹n›}=\)‹ANS›.")
@c.t(9)
def kM(r):
    a, b = r.choice([(2, 8), (4, 9), (1, 4), (3, 12), (5, 20), (4, 16), (2, 18), (6, 6), (9, 16)]); k = r.choice([.2, .3, .4, .5, .6, .75, .8, .9]); M = k * math.sqrt(a * b); w = r.random() < .5
    if w: return N(r"Two coils of \(‹a›\) H and \(‹b›\) H have a coupling coefficient of \(‹k›\). Find the mutual inductance.", M, [k * (a + b), k * a * b if a * b != math.sqrt(a * b) else 1, math.sqrt(a * b), k * k * math.sqrt(a * b), M / 2], "H", r"\(M=k\sqrt{L_1L_2}=‹k›\sqrt{(‹a›)(‹b›)}=\)‹ANS›.")
    return N(r"Coils of \(‹a›\) H and \(‹b›\) H have a mutual inductance of \(‹M›\) H. Find the coupling coefficient.", k, [M / (a + b), M / (a * b), k * k, 1 - k if k != .5 else .3, k / 2], "", r"\(k=\frac{M}{\sqrt{L_1L_2}}=\frac{‹M›}{\sqrt{(‹a›)(‹b›)}}=\)‹ANS›.")
@c.t(9)
def Lser(r):
    a, b, M = r.randint(4, 20), r.randint(4, 20), r.randint(1, 4); aid = r.random() < .5; v = a + b + 2 * M if aid else a + b - 2 * M
    return N(r"Coils of \(‹a›\) mH and \(‹b›\) mH with \(M=‹M›\) mH are in series ‹'aiding' if aid else 'opposing'›. Find the total inductance.", v, [a + b - 2 * M if aid else a + b + 2 * M, a + b, a + b + M if aid else a + b - M, abs(a - b) + 2 * M, (a * b - M * M) / v], "mH", r"\(L=L_1+L_2‹'+' if aid else '-'›2M=‹a›+‹b›‹'+' if aid else '-'›2(‹M›)=\)‹ANS›.")
@c.t(9)
def Mfrom(r):
    M, s = r.choice([.5, 1, 1.5, 2, 2.5, 3, 4]), r.randint(12, 40); a, o = s + 2 * M, s - 2 * M
    return N(r"Two coils in series measure \(‹a›\) mH one way and \(‹o›\) mH when one coil is reversed. Find the mutual inductance.", M, [a - o, (a - o) / 2, (a + o) / 4, (a + o) / 2, (a - o) / 8], "mH", r"The two readings differ by \(4M\). \(M=\frac{‹a›-‹o›}{4}=\)‹ANS›.")
@c.t(9)
def Zref(r):
    w, M = r.choice([(10, 2), (10, 1), (5, 2), (20, .5), (4, 5)]); R2, X2 = r.choice([(6, 8), (8, 6), (3, 4), (12, 16), (5, 12), (4, 3)]); R1, X1 = r.randint(1, 10), r.randint(2, 20); k = (w * M) ** 2; Z2 = complex(R2, X2); ZR = k / Z2; Z = complex(R1, X1) + ZR; f = lambda z: r"\(" + sci(z) + r"\ \Omega\)"
    return Mc(r"A linear transformer at \(\omega=‹w›\) rad/s has \(M=‹M›\) H, primary impedance \(‹R1›+j‹X1›\ \Omega\) and total secondary impedance \(‹R2›+j‹X2›\ \Omega\). Find \(Z_{in}\).", [f(Z), f(complex(R1, X1) + ZR.conjugate()), f(ZR), f(complex(R1, X1) - ZR), f(complex(R1, X1) + Z2)], r"\(Z_R=\frac{\omega^2M^2}{Z_{22}}=\frac{‹k›}{‹R2›+j‹X2›}=‹ZR›\ \Omega\). Add the primary impedance. \(Z_{in}=‹R1›+j‹X1›+(‹ZR›)=‹Z›\ \Omega\).")
@c.t(9)
def match(r):
    k = r.choice([2, 3, 4, 5, 8, 10]); Z = r.choice([4, 8, 16, 30, 50]); w = r.random() < .5
    if w: return N(r"A \(‹Z›\ \Omega\) load must look like \(‹Z*k*k›\ \Omega\) at the primary of an ideal transformer. What ratio \(N_1:N_2\) is needed (give \(N_1/N_2\))?", k, [k * k, 1 / k, k / 2, math.sqrt(k), 2 * k], "", r"\(Z_{in}=\left(\frac{N_1}{N_2}\right)^2Z_L\). \(\frac{N_1}{N_2}=\sqrt{\frac{‹Z*k*k›}{‹Z›}}=\)‹ANS›.")
    return N(r"An ideal transformer with \(N_1/N_2=‹k›\) feeds a \(‹Z›\ \Omega\) load. Find the resistance seen at the primary.", Z * k * k, [Z * k, Z / k, Z / k / k, Z, Z * k * k / 2], r"\Omega", r"\(R_{in}=\left(\frac{N_1}{N_2}\right)^2R_L=(‹k›)^2(‹Z›)=\)‹ANS›.")
@c.t(9)
def rate(r):
    S, V1, a = r.choice([1.2, 2.4, 4.8, 9.6, 12]), r.choice([1200, 2400, 4800]), r.choice([5, 10, 12, 20]); V2 = V1 / a; v = S * 1000 / V2
    return N(r"A \(‹S›\) kVA, \(‹V1›/‹V2›\) V ideal transformer supplies its full load. Find the secondary current.", v, [S * 1000 / V1, v / 2, v * a, v / math.sqrt(3), 2 * v], "A", r"\(I_2=\frac{S}{V_2}=\frac{‹S*1000›}{‹V2›}=\)‹ANS›.")
@c.t(9)
def e444(r):
    n, ph, f = r.choice([50, 80, 120, 200, 500]), r.choice([2, 4, 5, 8, 10]), r.choice([50, 60]); v = 4.44 * f * n * ph * 1e-3
    return N(r"A \(‹n›\)-turn winding links a sinusoidal flux with a peak of \(‹ph›\) mWb at \(‹f›\) Hz. Find the rms voltage.", v, [v * math.sqrt(2), v / 4.44, v / 2, v * 1.11, v / math.sqrt(2)], "V", r"\(E=4.44fN\Phi_m=4.44(‹f›)(‹n›)(‹ph›\times10^{-3})=\)‹ANS›.")
@c.t(9)
def mutv(r):
    M, di, dt = r.choice([5, 8, 12, 20, 50]), r.choice([2, 4, 5, 10]), r.choice([2, 5, 10, 20, 50]); v = M * di / dt
    return N(r"The current in one coil changes by \(‹di›\) A in \(‹dt›\) ms. The mutual inductance is \(‹M›\) mH. Find the voltage induced in the second coil.", v, [M * dt / di, v / 1000, 2 * v, v / 2, v * 10], "V", r"\(v_2=M\frac{di_1}{dt}=(‹M›\times10^{-3})\frac{‹di›}{‹dt›\times10^{-3}}=\)‹ANS›.")
@c.t(9)
def eff(r):
    P, fe, cu, x = r.choice([10, 20, 25, 50, 100]), r.choice([100, 150, 200, 400]), r.choice([200, 300, 400, 600]), r.choice([.5, 1]); pf = r.choice([.8, .85, .9, 1]); o = P * 1000 * x * pf; v = 100 * o / (o + fe + x * x * cu)
    return N(r"A \(‹P›\) kVA transformer has \(‹fe›\) W of iron loss and \(‹cu›\) W of full-load copper loss. Find its efficiency at ‹'full load' if x==1 else 'half load'›, power factor \(‹pf›\).", v, [100 * o / (o + fe), 100 * o / (o + fe + cu * (1 if x < 1 else 2)), 100 * o / (o + fe + x * cu * .5), 100 * (1 - (fe + cu) / (P * 1000)) - .4, 100 * o / (o + x * x * cu)], r"\%", r"Output: \(‹o›\) W. Copper loss at this load: \(‹x›^2(‹cu›)=‹x*x*cu›\) W. \(\eta=\frac{‹o›}{‹o›+‹fe›+‹x*x*cu›}\times100=\)‹ANS›.")
