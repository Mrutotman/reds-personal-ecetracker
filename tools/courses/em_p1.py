from em_core import *

# ---------------------------------------------------------------- M1
c.module(1, "Vector analysis and coordinate systems", "Vectors & coordinates", "PUP IM Topic 1; Hayt Ch. 1", r"""
Add, scale and normalise vectors, and find the vector from one point to another
Use the dot product for angles, projections and components, and the cross product for areas and normals
Move points and vector components between Cartesian, cylindrical and spherical coordinates
Write the differential length, surface and volume in each system and integrate with them
""", r"""
Magnitude :: \lvert\mathbf A\rvert=\sqrt{A_x^2+A_y^2+A_z^2}
Unit vector :: \mathbf a_A=\frac{\mathbf A}{\lvert\mathbf A\rvert}
Distance vector :: \mathbf R_{PQ}=(x_Q-x_P)\mathbf a_x+(y_Q-y_P)\mathbf a_y+(z_Q-z_P)\mathbf a_z
Dot product :: \mathbf A\cdot\mathbf B=\lvert\mathbf A\rvert\lvert\mathbf B\rvert\cos\theta_{AB}=A_xB_x+A_yB_y+A_zB_z
Scalar projection :: A_B=\mathbf A\cdot\mathbf a_B
Vector component along B :: \mathbf A_{\parallel}=(\mathbf A\cdot\mathbf a_B)\,\mathbf a_B,\qquad \mathbf A_{\perp}=\mathbf A-\mathbf A_{\parallel}
Cross product :: \mathbf A\times\mathbf B=\lvert\mathbf A\rvert\lvert\mathbf B\rvert\sin\theta_{AB}\,\mathbf a_N=\begin{vmatrix}\mathbf a_x&\mathbf a_y&\mathbf a_z\\A_x&A_y&A_z\\B_x&B_y&B_z\end{vmatrix}
Triangle area :: S_{\triangle}=\tfrac12\lvert\mathbf R_{PQ}\times\mathbf R_{PS}\rvert
Scalar triple product :: \mathbf A\cdot(\mathbf B\times\mathbf C)=\begin{vmatrix}A_x&A_y&A_z\\B_x&B_y&B_z\\C_x&C_y&C_z\end{vmatrix}
Cylindrical to Cartesian :: x=\rho\cos\phi,\qquad y=\rho\sin\phi,\qquad z=z
Cartesian to cylindrical :: \rho=\sqrt{x^2+y^2},\qquad \phi=\tan^{-1}\frac{y}{x}
Spherical to Cartesian :: x=r\sin\theta\cos\phi,\qquad y=r\sin\theta\sin\phi,\qquad z=r\cos\theta
Cartesian to spherical :: r=\sqrt{x^2+y^2+z^2},\qquad \theta=\cos^{-1}\frac{z}{r},\qquad \phi=\tan^{-1}\frac{y}{x}
Components, Cartesian to cylindrical :: A_\rho=A_x\cos\phi+A_y\sin\phi,\qquad A_\phi=-A_x\sin\phi+A_y\cos\phi
Radial component, spherical :: A_r=A_x\sin\theta\cos\phi+A_y\sin\theta\sin\phi+A_z\cos\theta
Theta component, spherical :: A_\theta=A_x\cos\theta\cos\phi+A_y\cos\theta\sin\phi-A_z\sin\theta
Volume elements :: dv=dx\,dy\,dz=\rho\,d\rho\,d\phi\,dz=r^2\sin\theta\,dr\,d\theta\,d\phi
""", r"""
Electric and magnetic fields have a size and a direction at every point in space, so the whole course is written in vectors. This module collects the vector tools once. Every later module uses them.

# 1.1 Vectors, unit vectors and distance
A **scalar** needs only a number (charge, potential, temperature). A **vector** needs a magnitude and a direction (force, field). A **field** is a quantity that has a value at every point, so there are scalar fields and vector fields.
Any vector can be written with the three Cartesian unit vectors. Its length follows from the Pythagorean theorem.
$ \mathbf A=A_x\mathbf a_x+A_y\mathbf a_y+A_z\mathbf a_z
@Magnitude
Dividing a vector by its own length keeps the direction and makes the length 1. The result is the unit vector.
@Unit vector
Fields depend on the vector **from the source point to the observation point**. Subtract the start from the end.
@Distance vector
where: P = the starting point ; Q = the end point ; \mathbf R_{PQ} = the vector drawn from P to Q (m)
ex: distance and unit vector
Find the unit vector directed from P(1, −2, 4) to Q(4, 2, −8).
$ \mathbf R_{PQ}&=(4-1)\mathbf a_x+(2+2)\mathbf a_y+(-8-4)\mathbf a_z=3\mathbf a_x+4\mathbf a_y-12\mathbf a_z
$ \lvert\mathbf R_{PQ}\rvert&=\sqrt{3^2+4^2+12^2}=13
$ \mathbf a_{PQ}&=\frac{3\mathbf a_x+4\mathbf a_y-12\mathbf a_z}{13}
ans: \(\mathbf a_{PQ}=‹3/13›\mathbf a_x+‹4/13›\mathbf a_y-‹12/13›\mathbf a_z\)

# 1.2 Dot product
The dot product multiplies the parts of two vectors that point the same way. The answer is a scalar.
@Dot product
where: \theta_{AB} = the smaller angle between the vectors, 0° to 180°
Three uses come up all the time:
- **Angle**: solve for \(\cos\theta_{AB}\).
- **Test for perpendicular**: the dot product is zero.
- **Projection**: how much of **A** lies along the direction of **B**.
@Scalar projection
The projection is only a number. Multiply it by the unit vector to get the vector component; what is left over is perpendicular to **B**.
@Vector component along B
!proj | The projection of A on B, and the part of A that is perpendicular to B. | 430
ex: components of a force
Split F = 10a_x − 6a_y + 5a_z into parts parallel and perpendicular to G = 2a_x + a_y + 2a_z.
$ \lvert\mathbf G\rvert&=\sqrt{4+1+4}=3
$ \mathbf F\cdot\mathbf a_G&=\frac{10(2)-6(1)+5(2)}{3}=8
$ \mathbf F_{\parallel}&=8\left(\frac{2\mathbf a_x+\mathbf a_y+2\mathbf a_z}{3}\right)=5.333\mathbf a_x+2.667\mathbf a_y+5.333\mathbf a_z
$ \mathbf F_{\perp}&=\mathbf F-\mathbf F_{\parallel}=4.667\mathbf a_x-8.667\mathbf a_y-0.3333\mathbf a_z
ans: the parallel part has length 8. Check: \(\mathbf F_\perp\cdot\mathbf G=9.333-8.667-0.667=0\).

# 1.3 Cross product
The cross product gives a vector that is perpendicular to both inputs. Its size is the area of the parallelogram they form. The right-hand rule gives the direction: curl the fingers from **A** to **B** and the thumb points along \(\mathbf a_N\).
@Cross product
Order matters. Swapping the vectors reverses the sign, and parallel vectors give zero.
$ \mathbf B\times\mathbf A=-\mathbf A\times\mathbf B
Half of the parallelogram is the triangle with the same two sides.
@Triangle area
The scalar triple product is the volume of the box formed by three vectors. It is zero when they lie in one plane.
@Scalar triple product
!cross | Right-hand rule for the cross product. The shaded area equals the length of A × B. | 380
ex: normal to a plane
Find the area of the triangle with corners P(0, 0, 0), Q(2, 0, 1) and S(1, 3, 0).
$ \mathbf R_{PQ}\times\mathbf R_{PS}&=(0\cdot0-1\cdot3)\mathbf a_x+(1\cdot1-2\cdot0)\mathbf a_y+(2\cdot3-0\cdot1)\mathbf a_z
$ &=-3\mathbf a_x+\mathbf a_y+6\mathbf a_z
$ S_\triangle&=\tfrac12\sqrt{9+1+36}=‹sqrt(46)/2›
ans: ‹sci(sqrt(46)/2)› square units, and the normal to the plane is along −3a_x + a_y + 6a_z

# 1.4 The three coordinate systems
Use the system that matches the shape of the source: Cartesian for flat sheets, cylindrical for wires and coaxial cables, spherical for point charges and spheres.
!coords | A point in Cartesian, cylindrical and spherical coordinates. | 640
| System | Coordinates | Range | Unit vectors (right-handed order)
| Cartesian | \(x,\ y,\ z\) | all from \(-\infty\) to \(\infty\) | \(\mathbf a_x\times\mathbf a_y=\mathbf a_z\)
| Cylindrical | \(\rho,\ \phi,\ z\) | \(\rho\ge0,\ 0\le\phi\lt2\pi\) | \(\mathbf a_\rho\times\mathbf a_\phi=\mathbf a_z\)
| Spherical | \(r,\ \theta,\ \phi\) | \(r\ge0,\ 0\le\theta\le\pi,\ 0\le\phi\lt2\pi\) | \(\mathbf a_r\times\mathbf a_\theta=\mathbf a_\phi\)
In cylindrical coordinates \(\rho\) is the distance from the **z axis**. In spherical coordinates \(r\) is the distance from the **origin** and \(\theta\) is measured down from the +z axis.
@Cylindrical to Cartesian
@Cartesian to cylindrical
@Spherical to Cartesian
@Cartesian to spherical
The calculator's \(\tan^{-1}\) only returns angles from −90° to 90°. If x is negative, add 180° to put \(\phi\) in the correct quadrant.
ex: changing a point
Express P(−3, 4, 12) in cylindrical and spherical coordinates.
$ \rho&=\sqrt{(-3)^2+4^2}=5
$ \phi&=\tan^{-1}\left(\frac{4}{-3}\right)=-53.13^\circ+180^\circ=126.9^\circ
$ r&=\sqrt{9+16+144}=13
$ \theta&=\cos^{-1}\frac{12}{13}=‹degrees(acos(12/13))›^\circ
ans: cylindrical (5, 126.9°, 12); spherical (13, ‹sci(degrees(acos(12/13)))›°, 126.9°)

# 1.5 Changing vector components
Changing a point only changes its coordinates. Changing a **vector** also changes its unit vectors, because \(\mathbf a_\rho\), \(\mathbf a_\phi\), \(\mathbf a_r\) and \(\mathbf a_\theta\) turn as you move around. Take the dot product with each new unit vector, using the angles of the point where the vector sits.
| Dot product | \(\mathbf a_\rho\) | \(\mathbf a_\phi\) | \(\mathbf a_r\) | \(\mathbf a_\theta\)
| \(\mathbf a_x\) | \(\cos\phi\) | \(-\sin\phi\) | \(\sin\theta\cos\phi\) | \(\cos\theta\cos\phi\)
| \(\mathbf a_y\) | \(\sin\phi\) | \(\cos\phi\) | \(\sin\theta\sin\phi\) | \(\cos\theta\sin\phi\)
| \(\mathbf a_z\) | 0 | 0 | \(\cos\theta\) | \(-\sin\theta\)
Reading down a column gives the new component. The z component is the same in Cartesian and cylindrical.
@Components, Cartesian to cylindrical
@Radial component, spherical
@Theta component, spherical
The spherical \(A_\phi\) is the same as the cylindrical \(A_\phi\). To go back to Cartesian, read across the rows of the table instead of down the columns.
ex: vector to cylindrical
At a point with φ = 126.9°, change B = 5a_x + 2a_y + 3a_z to cylindrical components.
$ B_\rho&=5\cos126.9^\circ+2\sin126.9^\circ=5(-0.6)+2(0.8)=-1.4
$ B_\phi&=-5\sin126.9^\circ+2\cos126.9^\circ=-4-1.2=-5.2
ans: \(\mathbf B=-1.4\mathbf a_\rho-5.2\mathbf a_\phi+3\mathbf a_z\). The length is unchanged: \(\sqrt{38}\) both ways.

# 1.6 Differential length, surface and volume
A coordinate that is an angle must be multiplied by a radius to become a length. That is where the extra factors come from.
| System | \(d\mathbf L\) | Common \(dS\) | \(dv\)
| Cartesian | \(dx\,\mathbf a_x+dy\,\mathbf a_y+dz\,\mathbf a_z\) | \(dx\,dy\) (z constant) | \(dx\,dy\,dz\)
| Cylindrical | \(d\rho\,\mathbf a_\rho+\rho\,d\phi\,\mathbf a_\phi+dz\,\mathbf a_z\) | \(\rho\,d\phi\,dz\) (side), \(\rho\,d\rho\,d\phi\) (cap) | \(\rho\,d\rho\,d\phi\,dz\)
| Spherical | \(dr\,\mathbf a_r+r\,d\theta\,\mathbf a_\theta+r\sin\theta\,d\phi\,\mathbf a_\phi\) | \(r^2\sin\theta\,d\theta\,d\phi\) (r constant) | \(r^2\sin\theta\,dr\,d\theta\,d\phi\)
@Volume elements
ex: volume of a wedge
Find the volume of the region 1 ≤ ρ ≤ 3, 0 ≤ φ ≤ π/3, 0 ≤ z ≤ 2.
$ V&=\int_0^2\int_0^{\pi/3}\int_1^3\rho\,d\rho\,d\phi\,dz
$ &=\left(\frac{3^2-1^2}{2}\right)\left(\frac{\pi}{3}\right)(2)=‹8*pi/3›
ans: ‹sci(8*pi/3)› m³

tip: Key ideas
- Dot product gives a scalar (cosine, projection). Cross product gives a vector (sine, area, normal).
- \(\rho\) is measured from the z axis; \(r\) is measured from the origin.
- Changing coordinates never changes the length of a vector.
- Angles need a radius: \(\rho\,d\phi\), \(r\,d\theta\), \(r\sin\theta\,d\phi\).

trap:
- Subtracting the points the wrong way round. \(\mathbf R_{PQ}\) is Q minus P.
- Trusting \(\tan^{-1}\) when x is negative. Always check the quadrant.
- Leaving \(\mathbf a_\rho\) or \(\mathbf a_r\) inside an integral as if it were constant. It changes direction; change it to Cartesian first.
- Forgetting \(\rho\) or \(r^2\sin\theta\) in the volume element.
""", r"""
Which operation gives a vector perpendicular to both of its inputs? :: Cross product :: Dot product :: Scalar projection :: Vector addition :: The cross product points along the normal \(\mathbf a_N\) of the plane that holds both vectors.
Two nonzero vectors have a dot product of zero. What does this show? :: They are perpendicular :: They are parallel :: They are equal :: They point in opposite directions :: \(\cos\theta=0\) only when \(\theta=90^\circ\).
What is \(\mathbf a_\phi\times\mathbf a_z\) in cylindrical coordinates? :: \(\mathbf a_\rho\) :: \(-\mathbf a_\rho\) :: \(\mathbf a_z\) :: \(0\) :: The right-handed order is \(\rho\to\phi\to z\to\rho\), so \(\mathbf a_\phi\times\mathbf a_z=\mathbf a_\rho\).
The spherical angle \(\theta\) is measured from which line? :: The positive z axis :: The positive x axis :: The xy plane :: The positive y axis :: \(\theta\) is measured down from +z and runs from 0 to 180°. \(\phi\) is the angle measured from +x.
What surface does \(\theta=\text{constant}\) describe (not 0°, 90° or 180°)? :: A cone :: A sphere :: A half plane :: A cylinder :: All points at one angle from the z axis form a cone with its tip at the origin.
Which unit vector keeps the same direction at every point? :: \(\mathbf a_z\) :: \(\mathbf a_\rho\) :: \(\mathbf a_\phi\) :: \(\mathbf a_r\) :: The Cartesian unit vectors are constant. The other three turn as the point moves.
If \(\mathbf A\times\mathbf B=0\) and neither vector is zero, the vectors are :: parallel or antiparallel :: perpendicular :: of equal length :: unit vectors :: \(\sin\theta=0\) at 0° and at 180°.
The scalar triple product \(\mathbf A\cdot(\mathbf B\times\mathbf C)\) is zero. The three vectors :: lie in the same plane :: are all perpendicular to each other :: have equal lengths :: add up to zero :: The triple product is the volume of the box they form. A flat box has no volume.
What is the differential surface on a sphere of constant \(r\)? :: \(r^2\sin\theta\,d\theta\,d\phi\) :: \(r\sin\theta\,d\theta\,d\phi\) :: \(r^2\,d\theta\,d\phi\) :: \(r\,dr\,d\theta\) :: Multiply the two edge lengths \(r\,d\theta\) and \(r\sin\theta\,d\phi\).
Which is a vector field? :: Wind velocity over a city :: Temperature in a room :: Electric potential around a charge :: Air pressure in a tank :: Velocity has a direction at every point. The other three are scalar fields.
Which coordinate system suits the field of a long coaxial cable best? :: Cylindrical :: Cartesian :: Spherical :: Any system, with the same effort :: The cable has symmetry about an axis, so everything depends only on \(\rho\).
How does the length of a vector change when it is rewritten in spherical components? :: It does not change :: It is multiplied by \(r\) :: It is multiplied by \(\sin\theta\) :: It becomes 1 :: Only the description changes. The physical vector is the same.
The magnitude of \(\mathbf A\times\mathbf B\) equals the area of :: the parallelogram with sides A and B :: the triangle with sides A and B :: the circle through A and B :: the box formed by A, B and the z axis :: \(\lvert\mathbf A\rvert\lvert\mathbf B\rvert\sin\theta\) is base times height. The triangle is half of it.
""")

@c.t(1)
def dist(r):
    p, q = rv(r), rv(r); d = tuple(b - a for a, b in zip(p, q)); s = tuple(a + b for a, b in zip(p, q))
    return N(r"Find the distance between \(P‹P3(p)›\) and \(Q‹P3(q)›\), in metres.", mag(d), [mag(s), sum(map(abs, d)), mag(p) + mag(q), abs(mag(p) - mag(q)), mag(d) ** 2], "m", r"Subtract the points, then take the length. \(\mathbf R_{PQ}=‹V(*d)›\). \(R=\sqrt{‹d[0]**2›+‹d[1]**2›+‹d[2]**2›}=\)‹ANS›.")
@c.t(1)
def uvec(r):
    a = r.choice([(1, 2, 2), (2, 3, 6), (2, -1, 2), (3, 4, 12), (-2, 6, 3), (4, -4, 7), (6, 2, -3), (1, 4, 8), (-1, 2, -2), (2, -6, 9)]); p = rv(r, 4); q = tuple(x + y for x, y in zip(p, a)); m = mag(a)
    f = lambda v, k: r"\(" + (r"\frac{" + V(*v) + "}{" + sci(k) + "}") + r"\)"
    return Mc(r"What is the unit vector directed from \(A‹P3(p)›\) to \(B‹P3(q)›\)?", [f(a, m), f([-x for x in a], m), f(a, m * m), f(a, sum(map(abs, a)) + 1), f(tuple(x + y for x, y in zip(p, q)), m)], r"End minus start: \(\mathbf R_{AB}=‹V(*a)›\). Its length is \(\sqrt{‹a[0]**2›+‹a[1]**2›+‹a[2]**2›}=‹m›\). Divide the vector by this length.")
@c.t(1)
def ang(r):
    a, b = rv(r), rv(r); k = dot(a, b) / mag(a) / mag(b); t = math.degrees(math.acos(k))
    return N(r"Find the angle between \(\mathbf A=‹V(*a)›\) and \(\mathbf B=‹V(*b)›\).", t, [180 - t, math.degrees(math.asin(k)) % 360, abs(90 - t) + .5, t / 2, 360 - t], r"^\circ", r"Use the dot product. \(\cos\theta=\frac{\mathbf A\cdot\mathbf B}{\lvert\mathbf A\rvert\lvert\mathbf B\rvert}=\frac{‹dot(a,b)›}{(‹mag(a)›)(‹mag(b)›)}=‹k›\). \(\theta=\)‹ANS›.")
@c.t(1)
def proj(r):
    a, b = rv(r), rv(r)
    if dot(a, b) == 0: b = (b[0] + 7, b[1], b[2])
    v = dot(a, b) / mag(b)
    return N(r"Find the scalar projection of \(\mathbf A=‹V(*a)›\) on \(\mathbf B=‹V(*b)›\).", v, [dot(a, b) / mag(a), dot(a, b), -v, dot(a, b) / mag(b) ** 2, mag(cross(a, b)) / mag(b)], "", r"Dot \(\mathbf A\) with the unit vector of \(\mathbf B\). \(A_B=\frac{\mathbf A\cdot\mathbf B}{\lvert\mathbf B\rvert}=\frac{‹dot(a,b)›}{‹mag(b)›}=\)‹ANS›.")
@c.t(1)
def crs(r):
    a, b = rv(r, 5), rv(r, 5); x = cross(a, b)
    if sum(1 for t in x if t) < 2: return crs(r)
    f = lambda v: r"\(" + V(*v) + r"\)"
    return Mc(r"Find \(\mathbf A\times\mathbf B\) for \(\mathbf A=‹V(*a)›\) and \(\mathbf B=‹V(*b)›\).", [f(x), f([-t for t in x]), f((x[0], -x[1], x[2])), f([p * q for p, q in zip(a, b)]), f((-x[0], x[1], x[2])), f((x[0], x[1], -x[2]))], r"Expand the determinant. \(\mathbf a_x:\ (‹a[1]›)(‹b[2]›)-(‹a[2]›)(‹b[1]›)=‹x[0]›\). \(\mathbf a_y:\ (‹a[2]›)(‹b[0]›)-(‹a[0]›)(‹b[2]›)=‹x[1]›\). \(\mathbf a_z:\ (‹a[0]›)(‹b[1]›)-(‹a[1]›)(‹b[0]›)=‹x[2]›\).")
@c.t(1)
def tri(r):
    p, q, s = rv(r, 4), rv(r, 4), rv(r, 4); a = tuple(y - x for x, y in zip(p, q)); b = tuple(y - x for x, y in zip(p, s)); x = cross(a, b); m = mag(x)
    if m == 0: return tri(r)
    return N(r"Find the area of the triangle with corners \(P‹P3(p)›\), \(Q‹P3(q)›\) and \(S‹P3(s)›\) (metres).", m / 2, [m, mag(a) * mag(b) / 2, abs(dot(a, b)) / 2 + .1, m / 4, mag(a) * mag(b)], "m^2", r"Two sides from P: \(‹V(*a)›\) and \(‹V(*b)›\). Their cross product is \(‹V(*x)›\), with length \(‹m›\). \(S=\tfrac12(‹m›)=\)‹ANS›.")
@c.t(1)
def tocyl(r):
    x, y = -r.randint(1, 9), r.choice([-1, 1]) * r.randint(1, 9); z = r.randint(-5, 9); t = math.degrees(math.atan2(y, x)) % 360; a = math.degrees(math.atan(y / x))
    return N(r"What is the coordinate \(\phi\) (0° to 360°) of the point \((‹x›,\ ‹y›,\ ‹z›)\)?", t, [a % 360, (180 - t) % 360, (t + 90) % 360, (90 - a) % 360, (t - 90) % 360], r"^\circ", r"The calculator gives \(\tan^{-1}(‹y›/‹x›)=‹a›^\circ\). Since x is negative, add 180°. \(\phi=‹a›^\circ+180^\circ=\)‹ANS›.")
@c.t(1)
def tosph(r):
    x, y, z = rv(r, 9); R = mag((x, y, z)); t = math.degrees(math.acos(z / R))
    return N(r"What is the spherical coordinate \(\theta\) of the point \((‹x›,\ ‹y›,\ ‹z›)\)?", t, [abs(90 - t) + .1, 180 - t, math.degrees(math.atan2(y, x)) % 360, math.degrees(math.acos(abs(x) / R)), t / 2], r"^\circ", r"First find \(r=\sqrt{‹x*x›+‹y*y›+‹z*z›}=‹R›\). \(\theta=\cos^{-1}\frac{z}{r}=\cos^{-1}\frac{‹z›}{‹R›}=\)‹ANS›.")
@c.t(1)
def fromsph(r):
    R, th, ph = r.randint(2, 12), r.choice([25, 30, 40, 50, 60, 70, 110, 120, 135, 150]), r.choice([20, 35, 45, 60, 75, 130, 200, 250, 310]); w = r.choice("xyz"); a, b = math.radians(th), math.radians(ph)
    X = dict(x=R * math.sin(a) * math.cos(b), y=R * math.sin(a) * math.sin(b), z=R * math.cos(a)); v = X[w]; fm = dict(x=r"r\sin\theta\cos\phi", y=r"r\sin\theta\sin\phi", z=r"r\cos\theta")[w]
    return N(r"A point has spherical coordinates \(r=‹R›\ \mathrm m,\ \theta=‹th›^\circ,\ \phi=‹ph›^\circ\). Find its ‹w› coordinate.", v, [X[k] for k in "xyz" if k != w] + [R * math.cos(a) * math.cos(b), R * math.sin(b), -v], "m", r"Use the conversion for ‹w›. \(‹w›=‹fm›\) with \(r=‹R›\). \(‹w›=\)‹ANS›.")
@c.t(1)
def compcyl(r):
    ax, ay, az = rv(r, 9); ph = r.choice([20, 30, 40, 50, 60, 70, 110, 140, 160, 215, 300]); t = math.radians(ph); A, B = ax * math.cos(t) + ay * math.sin(t), -ax * math.sin(t) + ay * math.cos(t); w = r.random() < .5
    nm, v = (r"\rho", A) if w else (r"\phi", B); ln = r"A_\rho=A_x\cos\phi+A_y\sin\phi" if w else r"A_\phi=-A_x\sin\phi+A_y\cos\phi"
    return N(r"At a point where \(\phi=‹ph›^\circ\), \(\mathbf A=‹V(ax,ay,az)›\). Find the component \(A_{‹nm›}\).", v, [B if w else A, ax * math.cos(t) - ay * math.sin(t), ax * math.sin(t) + ay * math.cos(t), -v, math.hypot(ax, ay)], "", r"Take the dot product with \(\mathbf a_{‹nm›}\). \(‹ln›\) with \(\phi=‹ph›^\circ\). \(A_{‹nm›}=\)‹ANS›.")
@c.t(1)
def vol(r):
    a = r.randint(1, 4); b = a + r.randint(1, 4)
    if r.random() < .5:
        h = r.randint(1, 6); d = r.choice([30, 45, 60, 90, 120]); f = math.radians(d); v = (b * b - a * a) / 2 * f * h
        return N(r"Find the volume of \(‹a›\le\rho\le‹b›\ \mathrm m,\ 0\le\phi\le‹d›^\circ,\ 0\le z\le‹h›\ \mathrm m\).", v, [(b - a) * f * h, (b * b - a * a) * f * h, (b * b - a * a) / 2 * d * h, (b ** 3 - a ** 3) / 3 * f * h, v / 2], "m^3", r"Integrate \(dv=\rho\,d\rho\,d\phi\,dz\). \(V=\frac{‹b›^2-‹a›^2}{2}(‹f›)(‹h›)=\)‹ANS›.")
    d = r.choice([30, 45, 60, 90]); q = 1 - math.cos(math.radians(d)); v = (b ** 3 - a ** 3) / 3 * q * 2 * math.pi
    return N(r"Find the volume of \(‹a›\le r\le‹b›\ \mathrm m,\ 0\le\theta\le‹d›^\circ,\ 0\le\phi\le2\pi\).", v, [(b ** 3 - a ** 3) * q * 2 * math.pi, (b * b - a * a) / 2 * q * 2 * math.pi, (b ** 3 - a ** 3) / 3 * math.radians(d) * 2 * math.pi, 4 * math.pi / 3 * (b ** 3 - a ** 3), v / 2], "m^3", r"Integrate \(dv=r^2\sin\theta\,dr\,d\theta\,d\phi\). \(V=\frac{‹b›^3-‹a›^3}{3}(1-\cos‹d›^\circ)(2\pi)=\)‹ANS›.")

# ---------------------------------------------------------------- M2
c.module(2, "Directional derivative, gradient, divergence and curl", "Gradient, div, curl", "PUP IM Topics 1, 3, 4; Hayt Ch. 3, 4, 8", r"""
Find the gradient of a scalar field and say what its size and direction mean
Compute a directional derivative along any vector
Find the divergence and the curl in Cartesian, cylindrical and spherical coordinates
Decide whether a field is solenoidal or conservative, and use the Laplacian
""", r"""
Del operator :: \nabla=\frac{\partial}{\partial x}\mathbf a_x+\frac{\partial}{\partial y}\mathbf a_y+\frac{\partial}{\partial z}\mathbf a_z
Gradient, Cartesian :: \nabla V=\frac{\partial V}{\partial x}\mathbf a_x+\frac{\partial V}{\partial y}\mathbf a_y+\frac{\partial V}{\partial z}\mathbf a_z
Gradient, cylindrical :: \nabla V=\frac{\partial V}{\partial\rho}\mathbf a_\rho+\frac1\rho\frac{\partial V}{\partial\phi}\mathbf a_\phi+\frac{\partial V}{\partial z}\mathbf a_z
Gradient, spherical :: \nabla V=\frac{\partial V}{\partial r}\mathbf a_r+\frac1r\frac{\partial V}{\partial\theta}\mathbf a_\theta+\frac{1}{r\sin\theta}\frac{\partial V}{\partial\phi}\mathbf a_\phi
Directional derivative :: \frac{dV}{dL}=\nabla V\cdot\mathbf a_L=\lvert\nabla V\rvert\cos\alpha
Unit normal to a surface :: \mathbf a_N=\pm\frac{\nabla f}{\lvert\nabla f\rvert}
Divergence, Cartesian :: \nabla\cdot\mathbf D=\frac{\partial D_x}{\partial x}+\frac{\partial D_y}{\partial y}+\frac{\partial D_z}{\partial z}
Divergence, cylindrical :: \nabla\cdot\mathbf D=\frac1\rho\frac{\partial(\rho D_\rho)}{\partial\rho}+\frac1\rho\frac{\partial D_\phi}{\partial\phi}+\frac{\partial D_z}{\partial z}
Divergence, spherical :: \nabla\cdot\mathbf D=\frac1{r^2}\frac{\partial(r^2D_r)}{\partial r}+\frac{1}{r\sin\theta}\frac{\partial(\sin\theta\,D_\theta)}{\partial\theta}+\frac{1}{r\sin\theta}\frac{\partial D_\phi}{\partial\phi}
Curl, Cartesian :: \nabla\times\mathbf H=\left(\frac{\partial H_z}{\partial y}-\frac{\partial H_y}{\partial z}\right)\mathbf a_x+\left(\frac{\partial H_x}{\partial z}-\frac{\partial H_z}{\partial x}\right)\mathbf a_y+\left(\frac{\partial H_y}{\partial x}-\frac{\partial H_x}{\partial y}\right)\mathbf a_z
Curl, cylindrical (z part) :: (\nabla\times\mathbf H)_z=\frac1\rho\frac{\partial(\rho H_\phi)}{\partial\rho}-\frac1\rho\frac{\partial H_\rho}{\partial\phi}
Laplacian, Cartesian :: \nabla^2V=\frac{\partial^2V}{\partial x^2}+\frac{\partial^2V}{\partial y^2}+\frac{\partial^2V}{\partial z^2}
Laplacian, radial forms :: \nabla^2V=\frac1\rho\frac{d}{d\rho}\left(\rho\frac{dV}{d\rho}\right)\ \text{(cylindrical)},\qquad \nabla^2V=\frac1{r^2}\frac{d}{dr}\left(r^2\frac{dV}{dr}\right)\ \text{(spherical)}
Two zero identities :: \nabla\times(\nabla V)=0,\qquad \nabla\cdot(\nabla\times\mathbf A)=0
""", r"""
An ordinary derivative says how fast a function changes along one line. In space a field can change in every direction, so we need three kinds of derivative. The **gradient** acts on a scalar field. The **divergence** and the **curl** act on a vector field.
| Operation | Input | Output | It tells you
| Gradient \(\nabla V\) | scalar | vector | the steepest increase and its direction
| Divergence \(\nabla\cdot\mathbf D\) | vector | scalar | how much field starts (or ends) at a point
| Curl \(\nabla\times\mathbf H\) | vector | vector | how much the field circulates around a point
All three are written with one symbol, the del operator.
@Del operator

# 2.1 Gradient
Suppose the temperature in a room is \(V(x,y,z)\). At any point there is one direction in which it rises fastest. The gradient points that way, and its length is the rate of rise.
@Gradient, Cartesian
In the other systems an angle must be turned into a length first, which gives the factors \(1/\rho\), \(1/r\) and \(1/(r\sin\theta)\).
@Gradient, cylindrical
@Gradient, spherical
!grad | Level curves of a scalar field. The gradient crosses each curve at a right angle and points to higher values. | 400
Because the gradient is perpendicular to the surface \(f=\text{constant}\), it also gives the normal of any surface.
@Unit normal to a surface
ex: gradient at a point
Find the gradient of V = 2x²y − 5z at P(−4, 3, 6).
$ \nabla V&=4xy\,\mathbf a_x+2x^2\,\mathbf a_y-5\,\mathbf a_z
$ \nabla V\big|_P&=4(-4)(3)\mathbf a_x+2(16)\mathbf a_y-5\mathbf a_z=-48\mathbf a_x+32\mathbf a_y-5\mathbf a_z
$ \lvert\nabla V\rvert&=\sqrt{48^2+32^2+5^2}=‹sqrt(48**2+32**2+25)›
ans: V rises fastest along −48a_x + 32a_y − 5a_z, at ‹sci(sqrt(48**2+32**2+25))› units per metre

# 2.2 Directional derivative
Often you need the rate of change in a direction that is **not** the steepest one. Project the gradient on the unit vector of that direction.
@Directional derivative
where: \mathbf a_L = unit vector of the chosen direction ; \alpha = angle between the gradient and that direction
- It is largest when you move along the gradient (\(\alpha=0\)).
- It is zero when you move along a level surface (\(\alpha=90^\circ\)).
- It is most negative when you move against the gradient.
ex: directional derivative
For the same V = 2x²y − 5z at P(−4, 3, 6), find the rate of change in the direction of 2a_x + a_y − 2a_z.
$ \mathbf a_L&=\frac{2\mathbf a_x+\mathbf a_y-2\mathbf a_z}{3}
$ \frac{dV}{dL}&=\frac{-48(2)+32(1)-5(-2)}{3}=\frac{-54}{3}=-18
ans: −18 units per metre; V falls in this direction

# 2.3 Divergence
Draw a tiny closed surface around a point and add up the field leaving it. The net outflow per unit volume, as the volume shrinks to zero, is the divergence.
$ \nabla\cdot\mathbf D=\lim_{\Delta v\to0}\frac{\oint\mathbf D\cdot d\mathbf S}{\Delta v}
- **Positive**: the point is a source; more field leaves than enters.
- **Negative**: the point is a sink.
- **Zero**: what enters also leaves. A field with zero divergence everywhere is called **solenoidal**.
!divcurl | A source, a sink and a circulating field. Only the third has curl; only the first two have divergence. | 600
@Divergence, Cartesian
@Divergence, cylindrical
@Divergence, spherical
In the curved systems the \(\rho\) or \(r^2\) goes **inside** the derivative, because the surface that the field crosses grows with radius.
ex: divergence in spherical coordinates
Find the divergence of D = 5r a_r C/m² at any point.
$ \nabla\cdot\mathbf D&=\frac{1}{r^2}\frac{\partial}{\partial r}(r^2\cdot5r)=\frac{1}{r^2}(15r^2)=15
ans: 15 C/m³ everywhere. A plain derivative of 5r would give 5, which is wrong.

# 2.4 Curl
Now draw a tiny closed **loop** and add up the field along it. The circulation per unit area is one component of the curl. The direction follows the right-hand rule around the loop. A small paddle wheel placed in the field would spin where the curl is not zero.
@Curl, Cartesian
The easiest way to remember it is the determinant with del in the second row.
$ \nabla\times\mathbf H=\begin{vmatrix}\mathbf a_x&\mathbf a_y&\mathbf a_z\\[2pt]\frac{\partial}{\partial x}&\frac{\partial}{\partial y}&\frac{\partial}{\partial z}\\[2pt]H_x&H_y&H_z\end{vmatrix}
For fields that circle around a wire, only the z part in cylindrical coordinates is needed.
@Curl, cylindrical (z part)
A field with zero curl everywhere is **conservative** (irrotational): the line integral between two points does not depend on the path.
ex: curl
Find the curl of H = y² a_x + 2xz a_y + 3x a_z at (1, 2, −1).
$ (\nabla\times\mathbf H)_x&=\frac{\partial(3x)}{\partial y}-\frac{\partial(2xz)}{\partial z}=0-2x=-2
$ (\nabla\times\mathbf H)_y&=\frac{\partial(y^2)}{\partial z}-\frac{\partial(3x)}{\partial x}=0-3=-3
$ (\nabla\times\mathbf H)_z&=\frac{\partial(2xz)}{\partial x}-\frac{\partial(y^2)}{\partial y}=2z-2y=-6
ans: \(-2\mathbf a_x-3\mathbf a_y-6\mathbf a_z\), so this field is not conservative

# 2.5 The Laplacian and two identities
Taking the divergence of a gradient gives the **Laplacian**. It appears in Laplace's and Poisson's equations for the potential.
@Laplacian, Cartesian
@Laplacian, radial forms
Two results are always true and are worth memorising. A gradient never circulates, and a curl never has sources.
@Two zero identities
ex: is it a solution of Laplace's equation?
Test V = x² + y² − 2z².
$ \nabla^2V=2+2-4=0
ans: yes, so it can be a potential in a charge-free region

tip: Key ideas
- Gradient: scalar in, vector out. Divergence: vector in, scalar out. Curl: vector in, vector out.
- The gradient is perpendicular to the level surfaces.
- Zero divergence means solenoidal. Zero curl means conservative.
- Curl of a gradient is zero, and divergence of a curl is zero.

trap:
- Using a direction vector that is not a unit vector in the directional derivative.
- Differentiating \(D_r\) alone in spherical coordinates and leaving out the \(r^2\) inside the derivative.
- Dropping the minus sign in the \(\mathbf a_y\) part of the curl determinant.
- Putting the numbers in before taking the derivative. Differentiate first, then substitute the point.
""", r"""
The gradient of a scalar field points in the direction of :: the greatest rate of increase :: the greatest rate of decrease :: constant value :: the nearest source :: Moving along the gradient raises the function fastest. Moving against it lowers the function fastest.
What does a positive divergence at a point mean? :: The point is a source of the field :: The point is a sink of the field :: The field circulates there :: The field is zero there :: More field leaves the tiny volume than enters it.
A field with zero divergence everywhere is called :: solenoidal :: conservative :: irrotational :: harmonic :: The magnetic flux density is the main example, because there are no magnetic charges.
A field with zero curl everywhere is called :: conservative :: solenoidal :: rotational :: divergent :: With no circulation, the line integral depends only on the end points.
The gradient acts on which kind of field, and what does it give? :: A scalar field; it gives a vector :: A vector field; it gives a scalar :: A vector field; it gives a vector :: A scalar field; it gives a scalar :: \(\nabla V\) has three components, one for each direction.
What is the divergence of the curl of any smooth vector field? :: Zero :: The Laplacian :: The original field :: One :: \(\nabla\cdot(\nabla\times\mathbf A)=0\) always. A curl field has no sources.
What is the curl of the gradient of any smooth scalar field? :: Zero :: The Laplacian of the field :: The original field :: Its divergence :: \(\nabla\times(\nabla V)=0\) always. This is why an electrostatic field is conservative.
The directional derivative is zero when you move :: along a surface of constant value :: along the gradient :: opposite to the gradient :: in the direction of \(\mathbf a_x\) :: On a level surface the function does not change, so the rate is zero.
The angle between \(\nabla V\) and an equipotential surface is :: 90° :: 0° :: 45° :: it depends on V :: The gradient is always normal to the level surface.
The Laplacian \(\nabla^2V\) is the same as :: the divergence of the gradient :: the curl of the gradient :: the gradient of the divergence :: the square of the gradient :: \(\nabla\cdot(\nabla V)\) adds the three second derivatives.
A tiny paddle wheel placed in a flowing field spins. Which quantity is not zero there? :: Curl :: Divergence :: Gradient :: Laplacian :: The curl measures circulation around a point.
Why does the divergence in spherical coordinates have \(r^2\) inside the derivative? :: The area crossed by the radial field grows as \(r^2\) :: The field always falls as \(1/r^2\) :: The volume is \(r^2\) :: The angle \(\theta\) is in radians :: Outflow is field times area, and the area of a spherical patch is \(r^2\sin\theta\,d\theta\,d\phi\).
What is the divergence of the position vector \(x\mathbf a_x+y\mathbf a_y+z\mathbf a_z\)? :: 3 :: 1 :: 0 :: \(r\) :: Each of the three terms contributes 1.
""")

@c.t(2)
def gradm(r):
    a, b = r.randint(2, 6), r.randint(2, 9); x, y, z = rv(r, 4); g = (2 * a * x * y, a * x * x, -b)
    return N(r"Find the magnitude of the gradient of \(V=‹a›x^2y-‹b›z\) at \(P‹P3((x,y,z))›\).", mag(g), [abs(sum(g)), mag((g[0], g[1], 0)) * .5, abs(a * x * x * y - b * z), mag((a * x * y, a * x * x, b)), sum(map(abs, g))], "", r"Differentiate, then substitute. \(\nabla V=‹2*a›xy\,\mathbf a_x+‹a›x^2\,\mathbf a_y-‹b›\,\mathbf a_z=‹V(*g)›\). \(\lvert\nabla V\rvert=\)‹ANS›.")
@c.t(2)
def gradv(r):
    a, b = r.randint(2, 5), r.randint(1, 5); x, y, z = rv(r, 4); g = (a * y, a * x + 2 * b * y * z, b * y * y)
    f = lambda v: r"\(" + V(*v) + r"\)"
    return Mc(r"Find \(\nabla V\) at \(P‹P3((x,y,z))›\) for \(V=‹a›xy+‹b›y^2z\).", [f(g), f([-t for t in g]), f((g[0], a * x + b * y * z, g[2])), f((a * x, g[1], g[2])), f((g[0], 2 * b * y * z, g[2]))], r"Take the three partial derivatives: \(\frac{\partial V}{\partial x}=‹a›y=‹g[0]›\), \(\frac{\partial V}{\partial y}=‹a›x+‹2*b›yz=‹g[1]›\), \(\frac{\partial V}{\partial z}=‹b›y^2=‹g[2]›\).")
@c.t(2)
def dird(r):
    a = r.randint(1, 5); x, y, z = rv(r, 4); u = r.choice([(1, 2, 2), (2, -1, 2), (2, 3, 6), (-2, 6, 3), (2, -2, 1), (3, -6, 2)]); g = (a * y * z, a * x * z, a * x * y); m = mag(u); v = dot(g, u) / m
    if v == 0: return dird(r)
    return N(r"Find the directional derivative of \(V=‹a›xyz\) at \(P‹P3((x,y,z))›\) in the direction of \(‹V(*u)›\).", v, [dot(g, u), mag(g), -v, sum(g) / m, dot(g, u) / m ** 2], "", r"The gradient at P is \(‹V(*g)›\). The unit vector is \(\frac{‹V(*u)›}{‹m›}\). \(\frac{dV}{dL}=\frac{‹dot(g,u)›}{‹m›}=\)‹ANS›.")
@c.t(2)
def divc(r):
    a, b, d = r.randint(1, 6), r.randint(1, 6), r.randint(1, 6); x, y, z = rv(r, 4); v = 2 * a * x * y + b * z + 2 * d * z
    if v == 0: return divc(r)
    return N(r"Find \(\nabla\cdot\mathbf D\) at \(P‹P3((x,y,z))›\) for \(\mathbf D=‹a›x^2y\,\mathbf a_x+‹b›yz\,\mathbf a_y+‹d›z^2\,\mathbf a_z\) C/m².", v, [a * x * x * y + b * y * z + d * z * z, -v, 2 * a * x * y + b * y + 2 * d * z, a * x * x + b * z + 2 * d * z + 1, 2 * a * x * y + 2 * d * z], "C/m^3", r"Each component is differentiated by its own variable. \(\nabla\cdot\mathbf D=‹2*a›xy+‹b›z+‹2*d›z=‹2*a*x*y›+(‹b*z›)+(‹2*d*z›)=\)‹ANS›.")
@c.t(2)
def divs(r):
    a, n = r.randint(2, 9), r.choice([1, 2, 3]); R = r.choice([.5, 1.5, 2, 2.5, 3, 4]); v = a * (n + 2) * R ** (n - 1); p = "" if n == 1 else f"^{n}"
    return N(r"In spherical coordinates \(\mathbf D=‹a›r‹p›\,\mathbf a_r\) C/m². Find \(\nabla\cdot\mathbf D\) at \(r=‹R›\) m.", v, [a * n * R ** (n - 1), a * R ** n, a * (n + 1) * R ** (n - 1), a * (n + 2) * R ** n, 0 if n != 1 else a * 2], "C/m^3", r"Put \(r^2\) inside the derivative. \(\nabla\cdot\mathbf D=\frac1{r^2}\frac{d}{dr}(‹a›r^{‹n+2›})=‹a*(n+2)›r^{‹n-1›}=\)‹ANS›.")
@c.t(2)
def divcy(r):
    a, b = r.randint(2, 9), r.randint(2, 9); R = r.choice([.5, 1.5, 2, 3, 4]); z = r.randint(1, 5); v = 3 * a * R + 2 * b * z
    return N(r"In cylindrical coordinates \(\mathbf D=‹a›\rho^2\,\mathbf a_\rho+‹b›z^2\,\mathbf a_z\) C/m². Find \(\nabla\cdot\mathbf D\) at \(\rho=‹R›\), \(z=‹z›\) (metres).", v, [2 * a * R + 2 * b * z, a * R * R + b * z * z, 3 * a * R, 3 * a * R * R + 2 * b * z, 4 * a * R + 2 * b * z], "C/m^3", r"\(\nabla\cdot\mathbf D=\frac1\rho\frac{\partial}{\partial\rho}(‹a›\rho^3)+\frac{\partial}{\partial z}(‹b›z^2)=‹3*a›\rho+‹2*b›z\). At the point \(\nabla\cdot\mathbf D=\)‹ANS›.")
@c.t(2)
def curlv(r):
    a, b, d = r.randint(1, 5), r.randint(1, 5), r.randint(1, 5); x, y, z = rv(r, 4); g = (d * z - 0, a * 0 - 0, b * 2 * x - a * x); g = (d * z, -0.0, 2 * b * x - a * x)
    # H = a x y ax + b x^2 ay + d y z az
    f = lambda v: r"\(" + V(*v) + r"\)"
    if g[2] == 0: return curlv(r)
    return Mc(r"Find \(\nabla\times\mathbf H\) at \(P‹P3((x,y,z))›\) for \(\mathbf H=‹a›xy\,\mathbf a_x+‹b›x^2\,\mathbf a_y+‹d›yz\,\mathbf a_z\).", [f(g), f((-g[0], 0, -g[2])), f((g[0], 0, 2 * b * x + a * x)), f((a * y, 0, d * y)), f((g[0], a * x, 2 * b * x))], r"\(\mathbf a_x:\ \frac{\partial(‹d›yz)}{\partial y}-\frac{\partial(‹b›x^2)}{\partial z}=‹d›z=‹g[0]›\). \(\mathbf a_y:\ \frac{\partial(‹a›xy)}{\partial z}-\frac{\partial(‹d›yz)}{\partial x}=0\). \(\mathbf a_z:\ \frac{\partial(‹b›x^2)}{\partial x}-\frac{\partial(‹a›xy)}{\partial y}=‹2*b›x-‹a›x=‹g[2]›\).")
@c.t(2)
def curlcy(r):
    a, n = r.randint(2, 9), r.choice([1, 2, 3]); R = r.choice([.2, .5, 1.5, 2, 3]); v = a * (n + 1) * R ** (n - 1); p = "" if n == 1 else f"^{n}"
    return N(r"A field circles the z axis: \(\mathbf H=‹a›\rho‹p›\,\mathbf a_\phi\) A/m. Find the z component of its curl at \(\rho=‹R›\) m.", v, [a * n * R ** (n - 1), a * R ** n, a * (n + 1) * R ** n, 0, a * (n + 2) * R ** (n - 1)], "A/m^2", r"\((\nabla\times\mathbf H)_z=\frac1\rho\frac{d}{d\rho}(‹a›\rho^{‹n+1›})=‹a*(n+1)›\rho^{‹n-1›}\). At the point the value is ‹ANS›.")
@c.t(2)
def lap(r):
    a, b, d = r.randint(1, 5), r.randint(1, 5), r.randint(1, 5); x, y, z = rv(r, 3); v = 6 * a * x + 2 * b * z
    if v == 0: return lap(r)
    return N(r"Find \(\nabla^2V\) at \(P‹P3((x,y,z))›\) for \(V=‹a›x^3+‹b›y^2z+‹d›z\).", v, [3 * a * x * x + 2 * b * y * z + b * y * y + d, 6 * a * x, 6 * a * x + 2 * b * z + d, 6 * a * x + 2 * b * y, -v], "", r"Add the second derivatives. \(\nabla^2V=‹6*a›x+‹2*b›z+0=‹6*a*x›+(‹2*b*z›)=\)‹ANS›.")
@c.t(2)
def solen(r):
    a, b = r.randint(1, 6), r.randint(1, 6); v = -(a + b)
    return N(r"For what value of \(k\) is \(\mathbf B=‹a›x\,\mathbf a_x+‹b›y\,\mathbf a_y+kz\,\mathbf a_z\) solenoidal?", v, [a + b, 0, -a * b, a - b if a != b else 1, -(a + b) / 2], "", r"Solenoidal means zero divergence. \(‹a›+‹b›+k=0\). \(k=\)‹ANS›.")

# ---------------------------------------------------------------- M3
c.module(3, "Integral theorems: Green, divergence and Stokes", "Integral theorems", "PUP IM Topics 1, 3; Hayt Ch. 3, 8", r"""
Evaluate line, surface and volume integrals of a field
Use the divergence theorem to trade a closed surface integral for a volume integral
Use Stokes' and Green's theorems to trade a closed line integral for a surface integral
Choose the easier side of each theorem and test whether a field is conservative
""", r"""
Line integral :: \int_L\mathbf F\cdot d\mathbf L=\int(F_x\,dx+F_y\,dy+F_z\,dz)
Flux through a surface :: \Psi=\int_S\mathbf D\cdot d\mathbf S
Divergence theorem :: \oint_S\mathbf D\cdot d\mathbf S=\int_{vol}(\nabla\cdot\mathbf D)\,dv
Stokes' theorem :: \oint_C\mathbf H\cdot d\mathbf L=\int_S(\nabla\times\mathbf H)\cdot d\mathbf S
Green's theorem :: \oint_C(P\,dx+Q\,dy)=\iint_R\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)dA
Area by Green's theorem :: A=\frac12\oint_C(x\,dy-y\,dx)
Conservative field test :: \nabla\times\mathbf F=0\iff\oint_C\mathbf F\cdot d\mathbf L=0\iff\mathbf F=\nabla f
Fundamental theorem for line integrals :: \int_A^B\nabla f\cdot d\mathbf L=f(B)-f(A)
Divergence of a tiny volume :: \nabla\cdot\mathbf D\approx\frac{\Delta\Psi}{\Delta v}\ \ \text{for a very small volume}
""", r"""
Each theorem in this module says the same thing in a different dimension: **the total of a derivative inside a region equals the total of the field on its boundary.** They let you replace a hard integral with an easier one. They also link the point (differential) and integral forms of Maxwell's equations.
| Theorem | Boundary side | Inside side
| Divergence (Gauss) | closed surface, flux of the field | volume, divergence
| Stokes | closed curve, circulation of the field | any surface on that curve, curl
| Green | closed curve in a plane | flat region inside it

# 3.1 Line and surface integrals
A line integral adds up the part of a field that points along a path. The work done by a force is the usual example.
@Line integral
To evaluate it, describe the path with one variable, replace every x, y, z, dx, dy and dz, and integrate once.
A surface integral adds up the part of a field that passes **through** a surface. The vector \(d\mathbf S\) points along the normal. For a closed surface it always points outward.
@Flux through a surface
ex: line integral along a parabola
Find the integral of F = y a_x + 2x a_y from (0, 0) to (2, 4) along y = x².
$ dy&=2x\,dx
$ \int\mathbf F\cdot d\mathbf L&=\int_0^2\left[x^2\,dx+2x(2x\,dx)\right]=\int_0^25x^2\,dx
$ &=\frac{5(2)^3}{3}=‹40/3›
ans: ‹sci(40/3)›. Along the straight line y = 2x the answer is 12, so this field is not conservative.

# 3.2 Divergence theorem
Cut a volume into tiny boxes. The flux leaving one box enters its neighbour, so everything inside cancels. Only the flux through the outer surface is left.
@Divergence theorem
where: S = a closed surface with its normal pointing out ; vol = the volume inside S
!divthm | Flux through the shared walls cancels, so only the outer surface counts. | 420
Use it whenever a closed surface has many faces. A cube needs six surface integrals but only one volume integral.
ex: flux out of a cube
Find the net flux of D = 2x² a_x + 3y a_y + z² a_z C/m² out of the cube 0 ≤ x, y, z ≤ 2 m.
$ \nabla\cdot\mathbf D&=4x+3+2z
$ \Psi&=\int_0^2\int_0^2\int_0^2(4x+3+2z)\,dx\,dy\,dz
$ &=4\left(\tfrac{2^2}{2}\right)(2)(2)+3(8)+2\left(\tfrac{2^2}{2}\right)(2)(2)=32+24+16=72
ans: 72 C. By Gauss's law this is also the charge inside.
For a very small volume the divergence hardly changes, so the theorem becomes a quick estimate.
@Divergence of a tiny volume

# 3.3 Stokes' theorem
Now cut a surface into tiny loops. Neighbouring loops run in opposite directions along their shared edge, so the inside cancels again and only the outer edge remains.
@Stokes' theorem
where: C = the closed path ; S = any open surface that has C as its edge
!stokes | Circulation along the inside edges cancels. The normal follows the right-hand rule around C. | 420
The direction of \(d\mathbf S\) follows the right-hand rule: fingers along the path, thumb along the normal. A counterclockwise path in the xy plane goes with \(+\mathbf a_z\).
ex: circulation around a rectangle
Find the circulation of H = 3xy a_x + 5x² a_y around the rectangle 0 ≤ x ≤ 2, 0 ≤ y ≤ 1, counterclockwise.
$ (\nabla\times\mathbf H)_z&=\frac{\partial(5x^2)}{\partial x}-\frac{\partial(3xy)}{\partial y}=10x-3x=7x
$ \oint\mathbf H\cdot d\mathbf L&=\int_0^1\int_0^27x\,dx\,dy=7(2)(1)=14
ans: 14 A if H is in A/m. Four line integrals would give the same number.

# 3.4 Green's theorem in the plane
Green's theorem is Stokes' theorem for a flat region in the xy plane. The field is \(P\mathbf a_x+Q\mathbf a_y\) and the path runs counterclockwise.
@Green's theorem
Choosing \(P=-y\) and \(Q=x\) makes the right side twice the area, which gives a way to find an area by walking around its edge.
@Area by Green's theorem
ex: Green's theorem on a circle
Evaluate the integral of (4x − 3y) dx + (5x + y²) dy counterclockwise around a circle of radius 2.
$ \frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}&=5-(-3)=8
$ \oint&=8\,\pi(2)^2=32\pi=‹32*pi›
ans: ‹sci(32*pi)›

# 3.5 Conservative fields
If the curl is zero everywhere, Stokes' theorem makes every closed line integral zero. The three statements below are equivalent (in a region without holes), so testing one of them is enough.
@Conservative field test
Then the line integral depends only on the end points, just like the change in height on a hill.
@Fundamental theorem for line integrals
The electrostatic field is conservative. This is why potential difference (module 5) has a single value between two points.
ex: using a potential function
F = 2xy a_x + (x² + 4z) a_y + 4y a_z. Find its line integral from (0, 0, 0) to (1, 3, 2).
$ \nabla\times\mathbf F&=(4-4)\mathbf a_x+(0-0)\mathbf a_y+(2x-2x)\mathbf a_z=0
$ f&=x^2y+4yz
$ \int\mathbf F\cdot d\mathbf L&=f(1,3,2)-f(0,0,0)=3+24=27
ans: 27, along any path

tip: Key ideas
- Closed surface: use the divergence theorem. Closed curve: use Stokes' or Green's theorem.
- Outward normal for closed surfaces; right-hand rule for curves.
- A counterclockwise path gives a positive area in Green's theorem.
- Zero curl means the path does not matter.

trap:
- Using the divergence theorem on an **open** surface. It needs a closed one.
- Mixing up the order: it is \(\partial Q/\partial x-\partial P/\partial y\).
- Forgetting to change dx, dy and dz when the path is described with one variable.
- Going clockwise and keeping the positive sign.
""", r"""
The divergence theorem changes a closed surface integral into :: a volume integral of the divergence :: a line integral of the curl :: a surface integral of the curl :: a volume integral of the gradient :: \(\oint\mathbf D\cdot d\mathbf S=\int(\nabla\cdot\mathbf D)\,dv\).
Stokes' theorem relates a closed line integral to :: the surface integral of the curl :: the volume integral of the divergence :: the surface integral of the gradient :: the volume integral of the curl :: The circulation around the edge equals the curl passing through the surface.
Green's theorem is a special case of which theorem? :: Stokes' theorem in the xy plane :: The divergence theorem in a sphere :: Coulomb's law :: The mean value theorem :: Take the surface flat with normal \(\mathbf a_z\).
For a closed surface, the vector \(d\mathbf S\) points :: outward :: inward :: along the field :: tangent to the surface :: Outward is the agreed direction, so positive flux means field leaving.
In Stokes' theorem the direction of \(d\mathbf S\) is set by :: the right-hand rule around the path :: the direction of the field :: the outward direction from the origin :: the z axis :: Curl the fingers along the path and the thumb gives the normal.
A vector field has zero curl everywhere. Its line integral around any closed path is :: zero :: equal to the area enclosed :: equal to the length of the path :: always positive :: By Stokes' theorem the circulation is the integral of a zero curl.
Two different open surfaces share the same edge C. The flux of \(\nabla\times\mathbf H\) through them is :: the same (with matching normals) :: larger through the larger surface :: always zero :: opposite for a flat surface :: Both equal the same line integral around C.
Why do the inside surfaces cancel in the proof of the divergence theorem? :: Flux leaving one cell enters the next cell :: The field is zero inside :: The divergence is constant :: The cells have no area :: Neighbouring cells share a wall with opposite outward normals.
A field \(\mathbf F=\nabla f\). The line integral of \(\mathbf F\) from A to B depends on :: the end points only :: the length of the path :: the shape of the path :: the curl of F along the path :: The result is \(f(B)-f(A)\).
Which integral does \(\frac12\oint(x\,dy-y\,dx)\) compute? :: The area inside the curve :: The length of the curve :: The volume above the curve :: The centroid of the region :: With \(P=-y/2\) and \(Q=x/2\), the integrand in Green's theorem is 1.
The net flux of a solenoidal field through a closed surface is :: zero :: positive :: negative :: equal to the surface area :: The divergence is zero everywhere inside, so the volume integral is zero.
A closed path is walked clockwise instead of counterclockwise. The circulation :: changes sign :: stays the same :: doubles :: becomes zero :: Reversing the path reverses every \(d\mathbf L\).
""")

@c.t(3)
def cube(r):
    a, b, d, L = r.randint(1, 5), r.randint(1, 6), r.randint(1, 5), r.randint(1, 4); v = a * L ** 4 + b * L ** 3 + d * L ** 4
    return N(r"Find the net outward flux of \(\mathbf D=‹a›x^2\,\mathbf a_x+‹b›y\,\mathbf a_y+‹d›z^2\,\mathbf a_z\) C/m² from the cube \(0\le x,y,z\le‹L›\) m.", v, [(2 * a + b + 2 * d) * L ** 3, a * L ** 4 + b * L ** 3, v / 2, (a + b + d) * L ** 3 if L > 1 else v * 3, v * L if L > 1 else v * 6], "C", r"Use the divergence theorem with \(\nabla\cdot\mathbf D=‹2*a›x+‹b›+‹2*d›z\). \(\Psi=‹a›(‹L›)^4+‹b›(‹L›)^3+‹d›(‹L›)^4=\)‹ANS›.")
@c.t(3)
def sphflux(r):
    a, R = r.randint(2, 9), r.choice([.5, 1, 1.5, 2, 3]); n = r.choice([1, 2]); v = a * R ** n * 4 * math.pi * R * R; p = "" if n == 1 else "^2"
    return N(r"\(\mathbf D=‹a›r‹p›\,\mathbf a_r\) C/m². Find the total flux leaving the sphere \(r=‹R›\) m.", v, [a * R ** n * math.pi * R * R, a * R ** n, a * R ** n * 4 / 3 * math.pi * R ** 3 * 1.0001, a * (n + 2) * R ** (n - 1), v / 2], "C", r"D is constant on the sphere and normal to it. \(\Psi=D_r(4\pi r^2)=‹a*R**n›\,(4\pi)(‹R›)^2=\)‹ANS›.")
@c.t(3)
def cylflux(r):
    a, b = r.randint(1, 6), r.randint(1, 6); R, h = r.randint(1, 4), r.randint(1, 5); v = (2 * a + b) * math.pi * R * R * h
    return N(r"Find the net outward flux of \(\mathbf D=‹a›\rho\,\mathbf a_\rho+‹b›z\,\mathbf a_z\) C/m² from the closed cylinder \(\rho=‹R›\) m, \(0\le z\le‹h›\) m.", v, [(a + b) * math.pi * R * R * h, 2 * a * math.pi * R * R * h, b * math.pi * R * R * h, (2 * a + b) * 2 * math.pi * R * h * 1.0001, v / 2], "C", r"\(\nabla\cdot\mathbf D=\frac1\rho\frac{\partial(‹a›\rho^2)}{\partial\rho}+‹b›=‹2*a+b›\), a constant. \(\Psi=‹2*a+b›\,\pi(‹R›)^2(‹h›)=\)‹ANS›.")
@c.t(3)
def stokesr(r):
    a, b = r.randint(1, 6), r.randint(1, 6); X, Y = r.randint(1, 5), r.randint(1, 5); k = 2 * b - a; v = k * X * X / 2 * Y
    if k == 0: return stokesr(r)
    return N(r"Find the counterclockwise circulation of \(\mathbf H=‹a›xy\,\mathbf a_x+‹b›x^2\,\mathbf a_y\) A/m around the rectangle \(0\le x\le‹X›,\ 0\le y\le‹Y›\) m.", v, [-v, (2 * b + a) * X * X / 2 * Y, k * X * Y, 2 * v, b * X * X * Y], "A", r"\((\nabla\times\mathbf H)_z=‹2*b›x-‹a›x=‹k›x\). \(\oint\mathbf H\cdot d\mathbf L=‹k›\frac{‹X›^2}{2}(‹Y›)=\)‹ANS›.")
@c.t(3)
def greenc(r):
    a, b, R = r.randint(1, 8), r.randint(1, 8), r.randint(1, 5); e = r.randint(2, 5); v = (a + b) * math.pi * R * R
    return N(r"Evaluate \(\oint\left[(‹e›x-‹a›y)\,dx+(‹b›x+y^2)\,dy\right]\) counterclockwise around a circle of radius ‹R›.", v, [(b - a) * math.pi * R * R if a != b else 0, -v, (a + b) * 2 * math.pi * R * 1.0001, (a + b + e) * math.pi * R * R, a * b * math.pi * R * R * 1.0003], "", r"\(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}=‹b›-(-‹a›)=‹a+b›\). Multiply by the area. \(\oint=‹a+b›\,\pi(‹R›)^2=\)‹ANS›.")
@c.t(3)
def lineI(r):
    a, b, X, k = r.randint(1, 5), r.randint(1, 5), r.randint(1, 3), r.randint(1, 3); v = (a * k + 2 * b * k) * X ** 3 / 3
    return N(r"Find \(\int\mathbf F\cdot d\mathbf L\) for \(\mathbf F=‹a›y\,\mathbf a_x+‹b›x\,\mathbf a_y\) from (0, 0) to \((‹X›,\ ‹k*X*X›)\) along \(y=‹k›x^2\).", v, [(a + b) * X * k * X * X / 2, (a * k + b * k) * X ** 3 / 3, (a * k + 2 * b * k) * X ** 3, a * k * X ** 3 / 3, 2 * v], "", r"On the path \(dy=‹2*k›x\,dx\). The integrand becomes \(‹a*k›x^2+‹2*b*k›x^2=‹(a+2*b)*k›x^2\). \(\int_0^{‹X›}‹(a+2*b)*k›x^2\,dx=\)‹ANS›.")
@c.t(3)
def cons(r):
    a, b = r.randint(1, 5), r.randint(1, 5); p, q = rv(r, 3), rv(r, 3); f = lambda t: a * t[0] ** 2 * t[1] + b * t[2]; v = f(q) - f(p)
    if v == 0: return cons(r)
    return N(r"\(\mathbf F=\nabla f\) with \(f=‹a›x^2y+‹b›z\). Find \(\int\mathbf F\cdot d\mathbf L\) from \(P‹P3(p)›\) to \(Q‹P3(q)›\).", v, [-v, f(q), f(p) + f(q), f(p), v * 2], "", r"A gradient field depends only on the end points. \(f(Q)-f(P)=‹f(q)›-(‹f(p)›)=\)‹ANS›.")
@c.t(3)
def planeflux(r):
    a, X, Y1, Y2, z = r.randint(1, 6), r.randint(1, 4), r.randint(0, 2), r.randint(3, 5), r.randint(1, 4); v = a * X * X / 2 * (Y2 * Y2 - Y1 * Y1) / 2 * z
    return N(r"\(\mathbf D=‹a›xyz\,\mathbf a_z\) C/m². Find the flux in the \(\mathbf a_z\) direction through \(z=‹z›,\ 0\le x\le‹X›,\ ‹Y1›\le y\le‹Y2›\) (metres).", v, [a * X * X * (Y2 * Y2 - Y1 * Y1) * z, a * X * (Y2 - Y1) * z, v / z if z > 1 else v * 3, a * X * X / 2 * (Y2 - Y1) * z, 2 * v], "C", r"Integrate over the surface with z fixed. \(\Psi=‹a›(‹z›)\left(\frac{‹X›^2}{2}\right)\left(\frac{‹Y2›^2-‹Y1›^2}{2}\right)=\)‹ANS›.")
@c.t(3)
def smallv(r):
    a, b = r.randint(2, 8), r.randint(2, 8); x, y, z = (r.randint(1, 4) for _ in range(3)); e = r.choice([-12, -10, -9]); d = 2 * a * x * y + 2 * b * z; v = d * 10.0 ** e
    return N(r"\(\mathbf D=‹a›x^2y\,\mathbf a_x+‹b›z^2\,\mathbf a_z\) C/m². Estimate the charge in a volume of \(10^{‹e›}\ \mathrm{m^3}\) at \(P‹P3((x,y,z))›\).", v, [(a * x * x * y + b * z * z) * 10.0 ** e, v / 2, d, 2 * a * x * y * 10.0 ** e, v * 10], "C", r"For a tiny volume \(\Delta Q\approx(\nabla\cdot\mathbf D)\,\Delta v\). \(\nabla\cdot\mathbf D=‹2*a›xy+‹2*b›z=‹d›\). \(\Delta Q=‹d›\times10^{‹e›}=\)‹ANS›.")
@c.t(3)
def garea(r):
    a, b = r.randint(2, 9), r.randint(2, 9); v = math.pi * a * b
    if a == b: b += 1; v = math.pi * a * b
    return N(r"An ellipse is walked counterclockwise as \(x=‹a›\cos t,\ y=‹b›\sin t\). Use \(\frac12\oint(x\,dy-y\,dx)\) to find its area (metres).", v, [2 * v, v / 2, math.pi * a * a, math.pi * (a + b), math.pi * b * b], "m^2", r"\(x\,dy-y\,dx=‹a*b›(\cos^2t+\sin^2t)\,dt=‹a*b›\,dt\). \(A=\tfrac12(‹a*b›)(2\pi)=\)‹ANS›.")
