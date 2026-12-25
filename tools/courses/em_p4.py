from em_core import *

# ---------------------------------------------------------------- M10
c.module(10, "Time-varying fields and Maxwell's equations", "Maxwell's equations", "PUP IM Topic 9; Hayt Ch. 10", r"""
Find the emf induced in a still loop, a moving conductor and a rotating coil
Explain displacement current and find it in a capacitor and in a material
Write Maxwell's four equations in point and integral form and say what each one means
Use phasors for sinusoidal fields and find D, B and H from a given E
""", r"""
Faraday's law :: V_{emf}=-N\frac{d\Psi}{dt}
Faraday's law, integral form :: \oint\mathbf E\cdot d\mathbf L=-\frac{d}{dt}\int_S\mathbf B\cdot d\mathbf S
Transformer emf :: V_{emf}=-\int_S\frac{\partial\mathbf B}{\partial t}\cdot d\mathbf S
Motional emf :: V_{emf}=\oint(\mathbf v\times\mathbf B)\cdot d\mathbf L,\qquad \lvert V\rvert=Blv\sin\theta
Rotating coil :: V_{emf}=NBS\omega\sin\omega t
Displacement current density :: \mathbf J_d=\frac{\partial\mathbf D}{\partial t}
Displacement current in a capacitor :: I_d=\frac{\varepsilon S}{d}\frac{dv}{dt}=C\frac{dv}{dt}
Conduction to displacement ratio :: \frac{\lvert J_c\rvert}{\lvert J_d\rvert}=\frac{\sigma}{\omega\varepsilon}
Maxwell 1, Gauss :: \nabla\cdot\mathbf D=\rho_v\quad\Longleftrightarrow\quad\oint_S\mathbf D\cdot d\mathbf S=\int_{vol}\rho_v\,dv
Maxwell 2, Gauss for magnetism :: \nabla\cdot\mathbf B=0\quad\Longleftrightarrow\quad\oint_S\mathbf B\cdot d\mathbf S=0
Maxwell 3, Faraday :: \nabla\times\mathbf E=-\frac{\partial\mathbf B}{\partial t}\quad\Longleftrightarrow\quad\oint\mathbf E\cdot d\mathbf L=-\int_S\frac{\partial\mathbf B}{\partial t}\cdot d\mathbf S
Maxwell 4, Ampere-Maxwell :: \nabla\times\mathbf H=\mathbf J+\frac{\partial\mathbf D}{\partial t}\quad\Longleftrightarrow\quad\oint\mathbf H\cdot d\mathbf L=\int_S\left(\mathbf J+\frac{\partial\mathbf D}{\partial t}\right)\cdot d\mathbf S
Material relations :: \mathbf D=\varepsilon\mathbf E,\qquad\mathbf B=\mu\mathbf H,\qquad\mathbf J=\sigma\mathbf E
Phasor form :: \frac{\partial}{\partial t}\to j\omega:\qquad\nabla\times\mathbf E_s=-j\omega\mu\mathbf H_s,\qquad\nabla\times\mathbf H_s=(\sigma+j\omega\varepsilon)\mathbf E_s
""", r"""
So far the electric and magnetic fields were separate. Once they change with time, each one creates the other. That link is what lets waves travel through empty space.

# 10.1 Faraday's law and Lenz's law
A changing magnetic flux through a circuit induces an emf.
@Faraday's law
where: V_{emf} = induced emf (V) ; N = number of turns ; \Psi = flux through each turn (Wb)
The minus sign is **Lenz's law**: the induced current flows in the direction whose own field opposes the **change** in flux. It does not always oppose the field itself; if the flux is falling, the induced current tries to keep it up.
@Faraday's law, integral form
In statics \(\oint\mathbf E\cdot d\mathbf L\) is zero. Here it is not, so an induced electric field is **not** conservative.
ex: emf from a changing flux
The flux through each turn of a 100-turn coil is (t³ − 2t) mWb. Find the emf at t = 2 s.
$ V_{emf}&=-N\frac{d\Psi}{dt}=-100(3t^2-2)\times10^{-3}
$ &=-100(10)\times10^{-3}=-1\ \mathrm V
ans: −1 V

# 10.2 Three ways to change the flux
1. A still loop in a changing field: **transformer emf**.
2. A moving or changing loop in a steady field: **motional emf**.
3. Both at once: add the two.
@Transformer emf
@Motional emf
where: l = length of the moving conductor (m) ; v = its speed (m/s) ; \theta = angle between v and B, with the rod perpendicular to both v and v × B taken along the rod
!rail | A bar slides on rails across a steady field. The area grows, so an emf appears. | 430
Turning a coil in a steady field changes the angle between the coil and the field. This is the ac generator.
@Rotating coil
ex: sliding bar
A bar 6 cm long slides at 20 m/s across B = 4 mWb/m², perpendicular to it. Find the emf.
$ V&=Blv=(4\times10^{-3})(0.06)(20)=4.8\times10^{-3}\ \mathrm V
ans: 4.8 mV
ex: both effects together
The same bar, now in B = 4cos(10⁶t) mWb/m², is held still 8 cm from the end of the rails. Find the emf.
$ \Psi&=BS=(4\times10^{-3}\cos10^6t)(0.06)(0.08)
$ V_{emf}&=-\frac{d\Psi}{dt}=(4\times10^{-3})(0.0048)(10^6)\sin10^6t=19.2\sin10^6t\ \mathrm V
ans: 19.2 sin(10⁶t) V

# 10.3 Displacement current
Take the divergence of the static law \(\nabla\times\mathbf H=\mathbf J\). The left side is always zero, which would force \(\nabla\cdot\mathbf J=0\). But when a capacitor charges, charge builds up on its plates and \(\nabla\cdot\mathbf J\ne0\). Maxwell fixed this by adding one more term.
@Displacement current density
It is not a flow of charge. It is a changing electric field that produces a magnetic field exactly as a current would. In a capacitor it continues the wire's current across the gap.
@Displacement current in a capacitor
In a real material both currents exist. Their ratio decides how the material behaves at a given frequency.
@Conduction to displacement ratio
| Ratio \(\sigma/\omega\varepsilon\) | The material acts as
| much larger than 1 | a good conductor
| much smaller than 1 | a good dielectric
The same ground can be a conductor at low frequency and a dielectric at high frequency.
ex: displacement current
A capacitor has S = 5 cm², d = 3 mm, ε = 2ε₀ and v = 50 sin(10³t) V. Find the displacement current.
$ I_d&=\frac{\varepsilon S}{d}\frac{dv}{dt}=\frac{2(8.854\times10^{-12})(5\times10^{-4})}{3\times10^{-3}}(50)(10^3)\cos10^3t
$ &=‹2*e0*5e-4/3e-3*5e4›\cos10^3t\ \mathrm A
ans: ‹sci(2*e0*5e-4/3e-3*5e4*1e9)› cos(10³t) nA

# 10.4 Maxwell's equations
These four equations, with the Lorentz force, describe all of classical electromagnetics.
@Maxwell 1, Gauss
@Maxwell 2, Gauss for magnetism
@Maxwell 3, Faraday
@Maxwell 4, Ampere-Maxwell
| Law | In words
| Gauss | Charge is the source of electric flux.
| Gauss for magnetism | There are no magnetic charges.
| Faraday | A changing magnetic field makes a circulating electric field.
| Ampere-Maxwell | Current and a changing electric field make a circulating magnetic field.
The divergence theorem turns the first two from one form to the other; Stokes' theorem does it for the last two. To finish a problem you also need the properties of the material.
@Material relations
The boundary conditions from modules 6 and 8 still hold for changing fields: tangential E and normal B are always continuous. Inside a **perfect** conductor every changing field is zero.

# 10.5 Sinusoidal fields and phasors
For a field that varies as \(\cos\omega t\), drop the time factor and work with a complex amplitude, as in ac circuits. Every time derivative becomes a multiplication by \(j\omega\).
@Phasor form
To return to time, multiply by \(e^{j\omega t}\) and take the real part.
ex: H from E
In free space E = 10 sin(ωt − βy) a_z V/m. Find H.
$ \nabla\times\mathbf E&=\frac{\partial E_z}{\partial y}\mathbf a_x=-10\beta\cos(\omega t-\beta y)\,\mathbf a_x=-\mu_0\frac{\partial\mathbf H}{\partial t}
$ \mathbf H&=\frac{10\beta}{\omega\mu_0}\sin(\omega t-\beta y)\,\mathbf a_x=\frac{10}{120\pi}\sin(\omega t-\beta y)\,\mathbf a_x
ans: \(\mathbf H=‹10/(120*pi)›\sin(\omega t-\beta y)\,\mathbf a_x\) A/m, using \(\omega/\beta=c\)

tip: Key ideas
- A changing flux induces an emf that opposes the change.
- Displacement current \(\partial\mathbf D/\partial t\) completes Ampere's law.
- Each Maxwell equation has a point form and an integral form.
- With phasors, \(\partial/\partial t\) becomes \(j\omega\).

trap:
- Forgetting the number of turns, or the minus sign, in Faraday's law.
- Saying that Lenz's law opposes the flux. It opposes the **change** in flux.
- Using only one emf when both the loop and the field change.
- Treating displacement current as moving charge.
""", r"""
The minus sign in Faraday's law expresses :: Lenz's law :: Ampere's law :: Coulomb's law :: Ohm's law :: The induced current opposes the change in flux that made it.
Who added the displacement current term to Ampere's law? :: Maxwell :: Faraday :: Lenz :: Lorentz :: It made the equations consistent with conservation of charge.
Displacement current is caused by :: a changing electric flux density :: a steady flow of charge :: a changing magnetic flux :: a moving conductor :: \(\mathbf J_d=\partial\mathbf D/\partial t\).
Which Maxwell equation says that isolated magnetic poles do not exist? :: \(\nabla\cdot\mathbf B=0\) :: \(\nabla\cdot\mathbf D=\rho_v\) :: \(\nabla\times\mathbf E=-\partial\mathbf B/\partial t\) :: \(\nabla\times\mathbf H=\mathbf J+\partial\mathbf D/\partial t\) :: Zero divergence means B has no sources or sinks.
An induced electric field, made by a changing B, is :: not conservative :: conservative :: always zero in space :: always parallel to B :: Its line integral around a closed path equals the emf, which is not zero.
A still loop sits in a magnetic field that changes with time. Its emf is called :: transformer emf :: motional emf :: Hall emf :: contact emf :: Nothing moves; only B changes.
In phasor form the operator \(\partial/\partial t\) becomes :: \(j\omega\) :: \(1/j\omega\) :: \(-\omega^2\) :: \(j\beta\) :: The derivative of \(e^{j\omega t}\) is \(j\omega e^{j\omega t}\).
At a given frequency a material has \(\sigma\gg\omega\varepsilon\). It behaves as :: a good conductor :: a good dielectric :: a perfect insulator :: free space :: Conduction current is much larger than displacement current.
In a charging capacitor, the displacement current between ideal plates is :: equal to the conduction current in the wires :: zero :: twice the current in the wires :: opposite to the current in the wires :: It carries the current across the gap where no charge flows.
Which theorem changes \(\nabla\times\mathbf E=-\partial\mathbf B/\partial t\) into its integral form? :: Stokes' theorem :: The divergence theorem :: Green's reciprocity :: The mean value theorem :: Curl through a surface becomes a line integral around its edge.
The magnet is pulled away from a loop. The induced current :: tries to keep the flux from falling :: tries to reduce the flux further :: is zero :: reverses the magnet :: Lenz's law: the change is a decrease, so the loop supports the field.
A conductor moves parallel to a magnetic field. The motional emf is :: zero :: a maximum :: \(Blv\) :: \(Blv/2\) :: \(\mathbf v\times\mathbf B=0\) when the two are parallel.
In a static field, the right side of Faraday's law in point form becomes :: zero :: \(\rho_v\) :: \(\mathbf J\) :: \(\mu\mathbf H\) :: With \(\partial/\partial t=0\), \(\nabla\times\mathbf E=0\).
""")

@c.t(10)
def fara(r):
    n, a, b, t = r.choice([20, 50, 100, 200, 400]), r.randint(1, 5), r.randint(1, 9), r.randint(1, 4); v = -n * (3 * a * t * t - b) * 1e-3
    if v == 0: return fara(r)
    return N(r"The flux through each turn of a \(‹n›\)-turn coil is \((‹a›t^3-‹b›t)\) mWb. Find the induced emf at \(t=‹t›\) s.", v, [-v, v / n, -n * (a * t ** 3 - b * t) * 1e-3, -n * 3 * a * t * t * 1e-3, v * 10], "V", r"\(V_{emf}=-N\frac{d\Psi}{dt}=-‹n›(‹3*a›t^2-‹b›)\times10^{-3}\). Put in the time, \(t=‹t›\ \mathrm s\). \(V_{emf}=\)‹ANS›.")
@c.t(10)
def bar(r):
    B, l, s = r.choice([2, 4, 10, 25, 50, 200]), r.choice([5, 6, 10, 20, 40]), r.choice([2, 5, 10, 20, 30]); v = B * l / 100 * s
    return N(r"A \(‹l›\) cm bar slides at \(‹s›\) m/s perpendicular to a \(‹B›\) mT field. Find the size of the induced emf.", v, [v * 100, v / 2, B * l / 100, v / 10, v * 2], "mV", r"\(V=Blv=(‹B›\times10^{-3})(‹l/100›)(‹s›)=\)‹ANS›.")
@c.t(10)
def tran(r):
    B, S, w = r.choice([2, 5, 10, 20, 50]), r.choice([10, 20, 50, 80, 200]), r.choice([100, 377, 500, 1000, 5000]); n = r.choice([1, 10, 50, 100]); v = n * B * 1e-3 * S * 1e-4 * w * 1e3
    return N(r"A still \(‹n›\)-turn loop of area \(‹S›\ \mathrm{cm^2}\) is normal to \(B=‹B›\cos‹w›t\) mT. Find the peak emf.", v, [v / w, v / math.sqrt(2), v * 2 * math.pi, v / n if n > 1 else 2 * v, v * 10], "mV", r"\(V_{peak}=NB_mS\omega=(‹n›)(‹B›\times10^{-3})(‹S›\times10^{-4})(‹w›)=\)‹ANS›.")
@c.t(10)
def gen(r):
    n, B, S, f = r.choice([50, 100, 200, 300]), r.choice([.1, .2, .5, .8]), r.choice([50, 100, 200, 400]), r.choice([25, 50, 60]); v = n * B * S * 1e-4 * 2 * math.pi * f
    return N(r"A \(‹n›\)-turn coil of area \(‹S›\ \mathrm{cm^2}\) turns at \(‹f›\) rev/s in a \(‹B›\) T field. Find the peak emf.", v, [v / (2 * math.pi), v / math.sqrt(2), v / 2, v / n, v * 2], "V", r"\(\omega=2\pi(‹f›)=‹2*math.pi*f›\) rad/s. \(V_{peak}=NBS\omega=‹n›(‹B›)(‹S*1e-4›)(‹2*math.pi*f›)=\)‹ANS›.")
@c.t(10)
def dispc(r):
    S, d, er, V0, w = r.choice([2, 5, 7, 10, 20]), r.choice([.2, .5, 1, 3]), r.choice([1, 2, 3, 4]), r.choice([10, 50, 60, 100]), r.choice([1e3, 1e4, 1e5, 1e6]); v = er * E0 * S * 1e-4 / (d * 1e-3) * V0 * w * 1e6
    return N(r"Plates of \(‹S›\ \mathrm{cm^2}\) are \(‹d›\) mm apart in \(\varepsilon_r=‹er›\), with \(v=‹V0›\sin(‹w›t)\) V. Find the peak displacement current.", v, [v / w * 1e3, v / er if er > 1 else 2 * v, v / 2, v / (2 * math.pi), v * 10], r"\mu A", r"\(C=\frac{\varepsilon S}{d}=‹er*E0*S*1e-4/(d*1e-3)›\) F. \(I_d=C\omega V_m=(‹er*E0*S*1e-4/(d*1e-3)›)(‹w›)(‹V0›)=\)‹ANS›.")
@c.t(10)
def jd(r):
    E, f, er = r.choice([1, 5, 10, 20, 50]), r.choice([1, 5, 10, 100, 500]), r.choice([1, 2.5, 4, 10, 80]); v = 2 * math.pi * f * 1e6 * er * E0 * E * 1e3
    return N(r"A \(‹f›\) MHz field has a peak of \(‹E›\) V/m in a material with \(\varepsilon_r=‹er›\). Find the peak displacement current density.", v, [v / (2 * math.pi), v / er if er > 1 else 2 * v, v * 1000, v / math.sqrt(2), v / 2], "mA/m^2", r"\(J_d=\omega\varepsilon E=2\pi(‹f›\times10^6)(‹er›)(8.854\times10^{-12})(‹E›)=\)‹ANS›.")
@c.t(10)
def ratio(r):
    s, er, f = r.choice([(4, 80, None), (.01, 15, None), (.001, 10, None), (2e-3, 5, None), (.2, 50, None)])[:2] + (r.choice([1, 10, 50, 100, 1000]),); w = 2 * math.pi * f * 1e6; v = s / (w * er * E0)
    return N(r"A material has \(\sigma=‹s›\) S/m and \(\varepsilon_r=‹er›\). Find the ratio of conduction to displacement current at \(‹f›\) MHz.", v, [1 / v, v * 2 * math.pi, v * er, v / 2, v / 1000], "", r"\(\frac{J_c}{J_d}=\frac{\sigma}{\omega\varepsilon}=\frac{‹s›}{2\pi(‹f›\times10^6)(‹er›)(8.854\times10^{-12})}=\)‹ANS›.")
@c.t(10)
def crossf(r):
    s, er = r.choice([4, .01, .001, .002, .05, .2]), r.choice([5, 10, 15, 25, 80]); v = s / (2 * math.pi * er * E0) / 1e6
    return N(r"At what frequency are the conduction and displacement currents equal in a material with \(\sigma=‹s›\) S/m and \(\varepsilon_r=‹er›\)?", v, [v * 2 * math.pi, v * er, v / 2, v / (2 * math.pi), v * 10], "MHz", r"Set \(\sigma=\omega\varepsilon\). \(f=\frac{\sigma}{2\pi\varepsilon}=\frac{‹s›}{2\pi(‹er›)(8.854\times10^{-12})}=\)‹ANS›.")
@c.t(10)
def carB(r):
    k, L, B, t = r.choice([60, 80, 100, 120, 900]), r.choice([1.2, 1.6, 2, 40]), r.choice([3, 4.3, 5, 6]), r.choice([20, 30, 50, 65]); v = B * 1e-5 * L * k / 3.6 * math.cos(math.radians(t)) * 1e3
    return N(r"A \(‹L›\) m rod moves horizontally at \(‹k›\) km/h. The earth's field is \(‹B›\times10^{-5}\) T at \(‹t›^\circ\) from the vertical, in the plane of the motion and the vertical. Find the emf across the rod, which is horizontal and perpendicular to the motion.", v, [v * 3.6, B * 1e-5 * L * k / 3.6 * 1e3, B * 1e-5 * L * k / 3.6 * math.sin(math.radians(t)) * 1e3, v / 2, v * 1000 / 3600], "mV", r"\(v=\frac{‹k›}{3.6}=‹k/3.6›\) m/s. Only the vertical part of B counts. \(V=Blv\cos‹t›^\circ=(‹B›\times10^{-5})(‹L›)(‹k/3.6›)\cos‹t›^\circ=\)‹ANS›.")
@c.t(10)
def avge(r):
    n, a, b, t = r.choice([100, 150, 200, 400]), r.choice([.5, .8, 1, 2]), r.choice([.1, .2, .3]), r.choice([.02, .05, .1, .2]); v = n * (a - b) * 1e-3 / t
    return N(r"The flux through a \(‹n›\)-turn coil falls from \(‹a›\) mWb to \(‹b›\) mWb in \(‹t›\) s. Find the average emf.", v, [n * a * 1e-3 / t, n * (a + b) * 1e-3 / t, v / n, v / 2, n * (a - b) * 1e-3 * t], "V", r"\(V=N\frac{\Delta\Psi}{\Delta t}=‹n›\frac{(‹a›-‹b›)\times10^{-3}}{‹t›}=\)‹ANS›.")

# ---------------------------------------------------------------- M11
c.module(11, "Uniform plane waves", "Plane waves", "Hayt Ch. 11, 12", r"""
Describe a uniform plane wave and find its wavelength, velocity, phase constant and intrinsic impedance
Tell a good dielectric from a good conductor, and find attenuation and skin depth
Find the power carried by a wave with the Poynting vector
Describe polarization, and find reflection, transmission and standing-wave ratio at a boundary
""", r"""
Wave equation :: \nabla^2\mathbf E_s=\gamma^2\mathbf E_s,\qquad \gamma=\alpha+j\beta=\sqrt{j\omega\mu(\sigma+j\omega\varepsilon)}
Travelling wave :: E_x(z,t)=E_{0}\,e^{-\alpha z}\cos(\omega t-\beta z)
Wavelength and velocity :: \lambda=\frac{2\pi}{\beta},\qquad v_p=\frac{\omega}{\beta}=f\lambda
Lossless medium :: \beta=\omega\sqrt{\mu\varepsilon},\qquad v_p=\frac{1}{\sqrt{\mu\varepsilon}}=\frac{c}{\sqrt{\mu_r\varepsilon_r}}
Intrinsic impedance :: \eta=\frac{E}{H}=\sqrt{\frac{j\omega\mu}{\sigma+j\omega\varepsilon}},\qquad \eta=\eta_0\sqrt{\frac{\mu_r}{\varepsilon_r}}\ \text{(lossless)}
Free space :: \eta_0=\sqrt{\mu_0/\varepsilon_0}=120\pi\approx377\ \Omega,\qquad c=\frac{1}{\sqrt{\mu_0\varepsilon_0}}\approx3\times10^8\ \mathrm{m/s}
Loss tangent :: \tan\theta=\frac{\sigma}{\omega\varepsilon}
Good dielectric :: \alpha\approx\frac{\sigma}{2}\sqrt{\frac{\mu}{\varepsilon}},\qquad\beta\approx\omega\sqrt{\mu\varepsilon}
Good conductor :: \alpha=\beta=\sqrt{\pi f\mu\sigma}
Skin depth :: \delta=\frac1\alpha=\frac{1}{\sqrt{\pi f\mu\sigma}}
Impedance of a good conductor :: \eta=\frac{1+j}{\sigma\delta}=\sqrt{\frac{\omega\mu}{\sigma}}\angle45^\circ
Poynting vector :: \mathbf S=\mathbf E\times\mathbf H,\qquad \mathbf S_{av}=\tfrac12\,\mathrm{Re}(\mathbf E_s\times\mathbf H_s^*)
Average power density :: S_{av}=\frac{E_0^2}{2\eta}\,e^{-2\alpha z}\quad(\eta\text{ real})
Reflection coefficient :: \Gamma=\frac{\eta_2-\eta_1}{\eta_2+\eta_1}
Transmission coefficient :: \tau=1+\Gamma=\frac{2\eta_2}{\eta_2+\eta_1}
Standing-wave ratio of the field :: s=\frac{E_{max}}{E_{min}}=\frac{1+\lvert\Gamma\rvert}{1-\lvert\Gamma\rvert}
Reflected power fraction :: \frac{S_r}{S_i}=\lvert\Gamma\rvert^2,\qquad\frac{S_t}{S_i}=1-\lvert\Gamma\rvert^2
Snell's law and Brewster's angle :: \sqrt{\varepsilon_{r1}}\sin\theta_1=\sqrt{\varepsilon_{r2}}\sin\theta_2,\qquad\theta_B=\tan^{-1}\sqrt{\frac{\varepsilon_{r2}}{\varepsilon_{r1}}}
""", r"""
Combine Maxwell's two curl equations and the result is a wave. Far from an antenna a small part of the wavefront looks flat, so the **uniform plane wave** is the basic model for radio, light and radar.

# 11.1 The wave and its parts
A changing E makes H, and a changing H makes E, so the pair moves forward. Taking the curl of one phasor equation and substituting the other gives:
@Wave equation
where: \gamma = propagation constant (1/m) ; \alpha = attenuation constant (Np/m) ; \beta = phase constant (rad/m)
For a wave travelling in +z with its electric field along x:
@Travelling wave
A minus sign in front of βz means travel toward +z. A plus sign means travel toward −z.
E and H are perpendicular to each other **and** to the direction of travel, so this is a transverse electromagnetic (**TEM**) wave. The direction of travel is that of \(\mathbf E\times\mathbf H\).
!wave | E and H of a plane wave are at right angles, in phase, and move along z. | 520
@Wavelength and velocity

# 11.2 Lossless media and free space
With no conductivity, α = 0 and the wave keeps its size.
@Lossless medium
The ratio of E to H is the **intrinsic impedance** of the medium. It plays the same part as the characteristic impedance of a line.
@Intrinsic impedance
@Free space
ex: wave in a dielectric
A 300 MHz wave travels in a lossless material with ε_r = 4 and μ_r = 1. E has a peak of 60 V/m. Find v_p, λ, β, η and the peak H.
$ v_p&=\frac{3\times10^8}{\sqrt4}=1.5\times10^8\ \mathrm{m/s},\qquad\lambda=\frac{1.5\times10^8}{300\times10^6}=0.5\ \mathrm m
$ \beta&=\frac{2\pi}{0.5}=‹4*pi›\ \mathrm{rad/m},\qquad\eta=\frac{120\pi}{\sqrt4}=‹60*pi›\ \Omega
$ H_0&=\frac{60}{‹60*pi›}=‹1/pi›\ \mathrm{A/m}
ans: the wave is half as fast and half as long as in free space

# 11.3 Waves in lossy media
Conductivity turns part of the wave into heat. The **loss tangent** compares conduction current with displacement current.
@Loss tangent
**Good dielectric** (loss tangent much less than 1, say below 0.1): speed and wavelength hardly change, but the wave slowly weakens.
@Good dielectric
**Good conductor** (loss tangent much greater than 1): the wave dies quickly.
@Good conductor
The distance in which the field falls to 1/e (36.8%) is the **skin depth**. High-frequency current flows only in this thin layer, which is why the resistance of a wire rises with frequency.
@Skin depth
@Impedance of a good conductor
In a good conductor E leads H by 45°. One neper is 8.686 dB, so the wave loses 8.686 dB in each skin depth.
!skin | A wave entering a conductor falls to 36.8% in one skin depth. | 420
ex: skin depth of copper
Find the skin depth of copper (σ = 5.8×10⁷ S/m) at 60 Hz and at 1 GHz.
$ \delta_{60}&=\frac{1}{\sqrt{\pi(60)(4\pi\times10^{-7})(5.8\times10^7)}}=‹1/sqrt(pi*60*mu0*5.8e7)›\ \mathrm m
$ \delta_{1\,\mathrm{GHz}}&=‹1/sqrt(pi*60*mu0*5.8e7)›\sqrt{\frac{60}{10^9}}=‹1/sqrt(pi*1e9*mu0*5.8e7)›\ \mathrm m
ans: ‹sci(1e3/sqrt(pi*60*mu0*5.8e7))› mm and ‹sci(1e6/sqrt(pi*1e9*mu0*5.8e7))› μm

# 11.4 Power: the Poynting vector
The power crossing each square metre is the cross product of E and H. It points in the direction of travel.
@Poynting vector
@Average power density
where: E_0 = peak value of the electric field at z = 0 (V/m) ; S_{av} = average power density (W/m²)
The power falls as \(e^{-2\alpha z}\), twice as fast (in nepers) as the field.
ex: power through an area
E has a peak of 100 V/m in free space. Find the average power through a 2 m² window facing the wave.
$ S_{av}&=\frac{100^2}{2(120\pi)}=‹1e4/(240*pi)›\ \mathrm{W/m^2}
$ P&=2(‹1e4/(240*pi)›)=‹2e4/(240*pi)›\ \mathrm W
ans: ‹sci(2e4/(240*pi))› W

# 11.5 Polarization
Polarization is the path that the tip of E traces at one point in space.
| Type | Condition for the two components of E
| Linear | in phase, or 180° apart
| Circular | equal size and 90° apart
| Elliptical | anything else
With your thumb along the direction of travel, a wave that turns with the fingers of the right hand is **right** circularly polarized.

# 11.6 Reflection at a boundary
At a boundary, tangential E and H must be continuous. When \(\eta\) changes, part of the wave must reflect. For a wave that meets the boundary head-on (normal incidence):
@Reflection coefficient
@Transmission coefficient
The incident and reflected waves add to form a partial standing wave in front of the boundary.
@Standing-wave ratio of the field
@Reflected power fraction
For a perfect conductor \(\eta_2=0\) and Γ = −1. Everything reflects, E is zero at the surface, and the zeros of E repeat every half wavelength.
At an angle, the wave bends according to Snell's law. At **Brewster's angle** a wave polarized parallel to the plane of incidence has no reflection. Beyond the critical angle, a wave going into a medium of lower ε is completely reflected; this is how optical fibre works.
@Snell's law and Brewster's angle
ex: air to glass
A wave in air meets a lossless material with ε_r = 9 head-on. Find Γ, s and the percentage of power transmitted.
$ \eta_1&=377,\qquad\eta_2=\frac{377}{3}=125.7\ \Omega
$ \Gamma&=\frac{125.7-377}{125.7+377}=-0.5
$ s&=\frac{1.5}{0.5}=3,\qquad\frac{S_t}{S_i}=1-0.25=0.75
ans: Γ = −0.5, s = 3, 75% transmitted

tip: Key ideas
- E, H and the direction of travel are mutually perpendicular.
- E/H = η. In free space it is 377 Ω.
- Higher ε_r: slower wave, shorter wavelength, smaller η.
- Skin depth falls as \(1/\sqrt f\).

trap:
- Reading E(z,t) = cos(ωt + βz) as a wave travelling in +z. It travels in −z.
- Leaving out the factor ½ when E is a peak value. With rms values there is no ½.
- Using \(\eta_1-\eta_2\) in Γ. It is medium 2 minus medium 1.
- Using the free-space wavelength inside a dielectric.
""", r"""
In a uniform plane wave, the direction of travel is the direction of :: \(\mathbf E\times\mathbf H\) :: \(\mathbf E\) :: \(\mathbf H\) :: \(\mathbf H\times\mathbf E\) :: The Poynting vector points along the flow of power.
The intrinsic impedance of free space is about :: 377 Ω :: 50 Ω :: 75 Ω :: 300 Ω :: \(\eta_0=\sqrt{\mu_0/\varepsilon_0}=120\pi\).
The skin depth is the distance in which the field falls to :: 36.8% of its surface value :: 50% of its surface value :: 10% of its surface value :: zero :: One skin depth is one neper of attenuation, a factor of 1/e.
The frequency is made four times higher. The skin depth in a good conductor becomes :: half as large :: twice as large :: one quarter as large :: four times as large :: \(\delta\propto1/\sqrt f\).
In a good conductor, the phase angle by which E leads H is :: 45° :: 0° :: 90° :: 180° :: \(\eta=\sqrt{\omega\mu/\sigma}\angle45^\circ\).
The wave \(E=E_0\cos(\omega t+\beta z)\) travels in which direction? :: \(-\mathbf a_z\) :: \(+\mathbf a_z\) :: \(+\mathbf a_x\) :: It is a standing wave :: For constant phase, z must fall as t rises.
A wave meets a perfect conductor head-on. The reflection coefficient of E is :: −1 :: +1 :: 0 :: 0.5 :: \(\eta_2=0\), so \(\Gamma=(0-\eta_1)/(0+\eta_1)\).
Two equal components of E, 90° apart in phase and in space, give :: circular polarization :: linear polarization :: no wave :: a standing wave :: The tip of E traces a circle.
A wave passes from air into a lossless dielectric. Which property stays the same? :: Frequency :: Wavelength :: Velocity :: Phase constant :: The boundary only moves the fields at the rate of the source, so f cannot change.
The unit of the Poynting vector is :: W/m² :: W/m :: J/m³ :: V·A :: It is V/m times A/m, a power density.
The loss tangent of a material is the ratio of :: conduction to displacement current density :: E to H :: reflected to incident power :: α to β :: \(\tan\theta=\sigma/\omega\varepsilon\).
In a lossless medium, E and H are :: in phase :: 90° out of phase :: 45° out of phase :: 180° out of phase :: The intrinsic impedance is real, so its angle is zero.
At Brewster's angle a wave polarized parallel to the plane of incidence has :: no reflection :: total reflection :: no transmission :: a standing-wave ratio of infinity :: All the power enters the second medium.
A standing-wave ratio of 1 means that :: there is no reflection :: all power is reflected :: half the power is reflected :: the medium is a conductor :: \(s=1\) needs \(\Gamma=0\): the impedances match.
""")

@c.t(11)
def lam(r):
    f, er = r.choice([50, 100, 150, 300, 600, 900, 2400]), r.choice([1, 2.25, 2.56, 4, 6.25, 9, 16]); v = 3e8 / (f * 1e6) / math.sqrt(er)
    return N(r"Find the wavelength of a \(‹f›\) MHz wave in a lossless medium with \(\varepsilon_r=‹er›\), \(\mu_r=1\).", v, [v * er if er != 1 else 2 * v, v * math.sqrt(er) if er != 1 else v / 2, v / math.sqrt(er) if er != 1 else v * 3, v * 2 * math.pi, v / (2 * math.pi)], "m", r"\(v_p=\frac{c}{\sqrt{\varepsilon_r}}=‹3e8/math.sqrt(er)›\) m/s. \(\lambda=\frac{v_p}{f}=\frac{‹3e8/math.sqrt(er)›}{‹f›\times10^6}=\)‹ANS›.")
@c.t(11)
def bet(r):
    f, er, mr = r.choice([10, 50, 100, 200, 500, 1000]), r.choice([1, 2.25, 4, 5, 9]), r.choice([1, 1, 2, 4]); v = 2 * math.pi * f * 1e6 * math.sqrt(er * mr) / 3e8
    return N(r"Find the phase constant of a \(‹f›\) MHz wave in a lossless medium with \(\varepsilon_r=‹er›\) and \(\mu_r=‹mr›\).", v, [v / (2 * math.pi), v * math.sqrt(er * mr) if er * mr != 1 else 2 * v, v / 2, v / math.sqrt(er * mr) if er * mr != 1 else 3 * v, 2 * math.pi / v], "rad/m", r"\(\beta=\omega\sqrt{\mu\varepsilon}=\frac{\omega\sqrt{\mu_r\varepsilon_r}}{c}=\frac{2\pi(‹f›\times10^6)\sqrt{(‹mr›)(‹er›)}}{3\times10^8}=\)‹ANS›.")
@c.t(11)
def etaq(r):
    er, mr = r.choice([2, 2.25, 2.56, 4, 6, 9, 16]), r.choice([1, 1, 2, 4]); v = ETA * math.sqrt(mr / er)
    if er == mr: mr = 1; v = ETA / math.sqrt(er)
    return N(r"Find the intrinsic impedance of a lossless medium with \(\varepsilon_r=‹er›\) and \(\mu_r=‹mr›\).", v, [ETA * math.sqrt(er / mr), ETA * mr / er, ETA, ETA / math.sqrt(er * mr) if mr != 1 else ETA / 2.7, v / 2], r"\Omega", r"\(\eta=\eta_0\sqrt{\frac{\mu_r}{\varepsilon_r}}=120\pi\sqrt{\frac{‹mr›}{‹er›}}=\)‹ANS›.")
@c.t(11)
def hfe(r):
    E, er = r.choice([5, 10, 20, 60, 100, 250, 400]), r.choice([1, 1, 2.25, 4, 9]); v = E / (ETA / math.sqrt(er)) * 1e3
    return N(r"A plane wave in a lossless medium (\(\varepsilon_r=‹er›\), \(\mu_r=1\)) has \(E_0=‹E›\) V/m. Find the peak \(H\).", v, [E * ETA / 1e3, v / 2, v / er if er != 1 else 2 * v, v / math.sqrt(2), v / math.sqrt(er) if er != 1 else v * 3], "mA/m", r"\(\eta=\frac{120\pi}{\sqrt{‹er›}}=‹ETA/math.sqrt(er)›\ \Omega\). \(H_0=\frac{E_0}{\eta}=\frac{‹E›}{‹ETA/math.sqrt(er)›}=\)‹ANS›.")
@c.t(11)
def skin(r):
    m, s = r.choice([("copper", 5.8e7), ("aluminum", 3.82e7), ("silver", 6.17e7), ("sea water", 4)]); f, u, k = r.choice([(1e3, "1\\ \\mathrm{kHz}", 1), (1e4, "10\\ \\mathrm{kHz}", 1), (6e1, "60\\ \\mathrm{Hz}", 1), (1e5, "100\\ \\mathrm{kHz}", 1), (1e6, "1\\ \\mathrm{MHz}", 1)]); v = 1 / math.sqrt(math.pi * f * MU0 * s) * 1e3
    return N(r"Find the skin depth of ‹m› (\(\sigma=‹s›\) S/m) at \(‹u›\).", v, [v * math.sqrt(2), v / math.sqrt(2), v * math.sqrt(math.pi), v / math.sqrt(math.pi), v / 10], "mm", r"\(\delta=\frac{1}{\sqrt{\pi f\mu\sigma}}=\frac{1}{\sqrt{\pi(‹f›)(4\pi\times10^{-7})(‹s›)}}=\)‹ANS›.")
@c.t(11)
def spow(r):
    E, er, A = r.choice([10, 20, 50, 80, 100, 200]), r.choice([1, 1, 2.25, 4]), r.choice([1, 2, 3, 5]); v = E * E / (2 * ETA / math.sqrt(er)) * A
    return N(r"A plane wave with \(E_0=‹E›\) V/m (peak) travels in a lossless medium with \(\varepsilon_r=‹er›\). Find the average power through \(‹A›\ \mathrm{m^2}\) facing the wave.", v, [2 * v, v / 2, v / A if A != 1 else 4 * v, E * A / (2 * ETA), v / math.sqrt(2)], "W", r"\(S_{av}=\frac{E_0^2}{2\eta}=\frac{‹E›^2}{2(‹ETA/math.sqrt(er)›)}=‹v/A›\) W/m². \(P=S_{av}A=\)‹ANS›.")
@c.t(11)
def gam(r):
    e1, e2 = r.sample([1, 2.25, 4, 9, 16, 6.25], 2); a, b = 1 / math.sqrt(e1), 1 / math.sqrt(e2); g = (b - a) / (b + a); k = r.choice([0, 1, 2]); v = [g, (1 + abs(g)) / (1 - abs(g)), 100 * (1 - g * g)][k]
    return N(r"A wave in a lossless medium with \(\varepsilon_{r1}=‹e1›\) meets one with \(\varepsilon_{r2}=‹e2›\) head-on. Find the ‹['reflection coefficient of E','standing-wave ratio','percentage of power transmitted'][k]›.", v, [[-g, (e2 - e1) / (e2 + e1), 1 + g, g * g, g / 2], [(1 - abs(g)) / (1 + abs(g)), 1 + abs(g), v * v, 1 / abs(g), v + 1], [100 * g * g, 100 * (1 - abs(g)), 100 * abs(g), 50, 100 * (1 + g) if g < 0 else 99.5]][k], r"\%" if k == 2 else "", r"\(\eta\) is proportional to \(1/\sqrt{\varepsilon_r}\). \(\Gamma=\frac{\eta_2-\eta_1}{\eta_2+\eta_1}=\frac{‹b›-‹a›}{‹b›+‹a›}=‹g›\). " + [r"The answer is ‹ANS›.", r"\(s=\frac{1+\lvert\Gamma\rvert}{1-\lvert\Gamma\rvert}=\)‹ANS›.", r"\(\frac{S_t}{S_i}=1-\lvert\Gamma\rvert^2=\)‹ANS›."][k])
@c.t(11)
def losst(r):
    s, er, f = r.choice([(4, 80), (.01, 15), (2e-3, 6), (1e-4, 2.5), (.1, 30)]) + (r.choice([1, 10, 50, 200, 1000]),); v = s / (2 * math.pi * f * 1e6 * er * E0)
    return N(r"Find the loss tangent of a material with \(\sigma=‹s›\) S/m and \(\varepsilon_r=‹er›\) at \(‹f›\) MHz.", v, [1 / v, v * 2 * math.pi, v / 2, v * er, v / 100], "", r"\(\tan\theta=\frac{\sigma}{\omega\varepsilon}=\frac{‹s›}{2\pi(‹f›\times10^6)(‹er›)(8.854\times10^{-12})}=\)‹ANS›.")
@c.t(11)
def att(r):
    d, p = r.choice([.05, .1, .2, .5, 2, 4]), r.choice([10, 1, 50, 5, .1]); v = d * math.log(100 / p)
    return N(r"The skin depth of a good conductor is \(‹d›\) mm. At what depth has the field fallen to \(‹p›\)% of its surface value?", v, [v / 2, d * 100 / p, d * math.log10(100 / p), v * 2, d * (1 - p / 100)], "mm", r"\(e^{-z/\delta}=‹p/100›\). \(z=\delta\ln\frac{1}{‹p/100›}=(‹d›)(‹math.log(100/p)›)=\)‹ANS›.")
@c.t(11)
def aldb(r):
    a, z = r.choice([.02, .05, .1, .2, .5]), r.choice([2, 5, 10, 20, 30]); v = 8.686 * a * z
    return N(r"A wave has \(\alpha=‹a›\) Np/m. Find its loss in decibels after \(‹z›\) m.", v, [a * z, v / 2, 2 * v, 20 * a * z, 10 * a * z], "dB", r"One neper is 8.686 dB. \(L=8.686\,\alpha z=8.686(‹a›)(‹z›)=\)‹ANS›.")
@c.t(11)
def brew(r):
    e2 = r.choice([2.25, 2.56, 4, 5, 9, 16, 80]); w = r.random() < .5; t = r.choice([20, 30, 40, 50, 60]); v = math.degrees(math.atan(math.sqrt(e2))) if w else math.degrees(math.asin(math.sin(math.radians(t)) / math.sqrt(e2)))
    return N((r"Find Brewster's angle for a wave going from air into a dielectric with \(\varepsilon_r=‹e2›\)." if w else r"A wave in air meets a dielectric with \(\varepsilon_r=‹e2›\) at \(‹t›^\circ\) from the normal. Find the angle of refraction."), v, [90 - v, math.degrees(math.atan(e2)) if w else t / math.sqrt(e2), math.degrees(math.asin(1 / math.sqrt(e2))) if w else math.degrees(math.asin(math.sin(math.radians(t)) / e2)), v / 2, t if not w else 45], r"^\circ", r"\(\theta_B=\tan^{-1}\sqrt{\varepsilon_{r2}/\varepsilon_{r1}}=\tan^{-1}\sqrt{‹e2›}=\)‹ANS›." if w else r"\(\sin\theta_2=\frac{\sin‹t›^\circ}{\sqrt{‹e2›}}=‹math.sin(math.radians(t))/math.sqrt(e2)›\). \(\theta_2=\)‹ANS›.")

# ---------------------------------------------------------------- M12
c.module(12, "Transmission lines", "Transmission lines", "PUP IM Topic 10; Bird Ch. 44; Hayt Ch. 13", r"""
Name the primary constants and find the characteristic impedance and propagation coefficient
Find the phase delay, wavelength, velocity, and the voltage and current along a matched line
State the condition for no distortion and simplify the formulas for low-loss lines
Find the reflection coefficient, standing-wave ratio, reflected power and input impedance of a mismatched line
""", r"""
Series impedance and shunt admittance :: Z=R+j\omega L,\qquad Y=G+j\omega C
Characteristic impedance :: Z_0=\sqrt{\frac{R+j\omega L}{G+j\omega C}}
Propagation coefficient :: \gamma=\alpha+j\beta=\sqrt{(R+j\omega L)(G+j\omega C)}
Phase delay, wavelength, velocity :: \beta=\omega\sqrt{LC},\qquad\lambda=\frac{2\pi}{\beta},\qquad u=f\lambda=\frac{\omega}{\beta}
Lossless line :: Z_0=\sqrt{\frac LC},\qquad\alpha=0,\qquad u=\frac{1}{\sqrt{LC}}
Matched line :: V_R=V_Se^{-n\gamma},\qquad I_R=I_Se^{-n\gamma}
Magnitude and phase on a matched line :: \lvert V_R\rvert=\lvert V_S\rvert e^{-n\alpha},\qquad\text{phase shift}=-n\beta\ \mathrm{rad}
Coefficients from the primary constants :: \alpha=\sqrt{\tfrac12\left[\lvert Z\rvert\lvert Y\rvert+(RG-\omega^2LC)\right]},\qquad\beta=\sqrt{\tfrac12\left[\lvert Z\rvert\lvert Y\rvert-(RG-\omega^2LC)\right]}
Distortionless condition :: LG=CR,\qquad\alpha=\sqrt{RG},\qquad\beta=\omega\sqrt{LC}
Reflection coefficient of the load :: \Gamma=\frac{V_r}{V_i}=\frac{Z_R-Z_0}{Z_R+Z_0}
Current reflection :: \rho=\frac{I_r}{I_i}=\frac{Z_0-Z_R}{Z_0+Z_R}=-\Gamma
Standing-wave ratio :: s=\frac{V_{max}}{V_{min}}=\frac{1+\lvert\Gamma\rvert}{1-\lvert\Gamma\rvert},\qquad\lvert\Gamma\rvert=\frac{s-1}{s+1}
Reflected power :: \frac{P_r}{P_i}=\lvert\Gamma\rvert^2=\left(\frac{s-1}{s+1}\right)^2
Load from the reflection coefficient :: Z_R=Z_0\,\frac{1+\Gamma}{1-\Gamma}
Input impedance, lossless line :: Z_{in}=Z_0\,\frac{Z_R+jZ_0\tan\beta l}{Z_0+jZ_R\tan\beta l}
Quarter-wave transformer :: Z_{in}=\frac{Z_0^2}{Z_R},\qquad Z_{0q}=\sqrt{Z_1Z_2}
Shorted and open lines :: Z_{sc}=jZ_0\tan\beta l,\qquad Z_{oc}=-jZ_0\cot\beta l,\qquad Z_0=\sqrt{Z_{sc}Z_{oc}}
""", r"""
On a short wire, voltage and current are the same everywhere at one instant. Once the line is longer than about a tenth of a wavelength this is no longer true: the signal takes time to travel, and it can reflect from the far end. This is topic 10 of your PUP module.

# 12.1 The four primary constants
A line has small amounts of four properties spread along its whole length.
| Constant | Symbol | Unit | Comes from
| Resistance | R | Ω/m | the metal of both wires
| Inductance | L | H/m | the magnetic field between the wires
| Conductance | G | S/m | leakage through the insulation
| Capacitance | C | F/m | the electric field between the wires
"Per loop metre" means that both the go and the return wire are counted.
!line | One short section of a transmission line. | 480
@Series impedance and shunt admittance
From these come the two **secondary constants**. The characteristic impedance is the ratio of voltage to current for a wave going one way. It is also the input impedance of an infinitely long line.
@Characteristic impedance
@Propagation coefficient
where: \alpha = attenuation coefficient (Np/m) ; \beta = phase-shift coefficient (rad/m)
| Line | Lossless \(Z_0\)
| Coaxial cable | \(\dfrac{60}{\sqrt{\varepsilon_r}}\ln\dfrac ba\) Ω
| Two parallel wires | \(\dfrac{120}{\sqrt{\varepsilon_r}}\ln\dfrac Da\) Ω
ex: characteristic impedance
R = 15 Ω, L = 3.4 mH, G = 3 μS and C = 10 nF per km. Find Z_0 at 2 kHz.
$ \omega&=2\pi(2000)=‹4000*pi›\ \mathrm{rad/s}
$ Z&=15+j‹4000*pi*3.4e-3›=‹hypot(15,4000*pi*3.4e-3)›\angle‹degrees(atan(4000*pi*3.4e-3/15))›^\circ\ \Omega
$ Y&=(3+j‹4000*pi*10e-3›)\ \mathrm{\mu S}=‹hypot(3,4000*pi*10e-3)›\angle‹degrees(atan(4000*pi*10e-3/3))›^\circ\ \mathrm{\mu S}
$ Z_0&=\sqrt{Z/Y}=‹sqrt(hypot(15,4000*pi*3.4e-3)/hypot(3,4000*pi*10e-3)*1e6)›\angle‹(degrees(atan(4000*pi*3.4e-3/15))-degrees(atan(4000*pi*10e-3/3)))/2›^\circ\ \Omega
ans: take the square root of the magnitude and **half** of the angle

# 12.2 Phase delay, wavelength and velocity
For low losses the phase shift per metre depends only on L and C.
@Phase delay, wavelength, velocity
@Lossless line
ex: phase delay
L = 4 μH/m and C = 9 pF/m at 6 kHz. Find β, λ and u.
$ \beta&=2\pi(6000)\sqrt{(4\times10^{-6})(9\times10^{-12})}=‹12000*pi*6e-9›\ \mathrm{rad/m}
$ \lambda&=\frac{2\pi}{\beta}=‹2*pi/(12000*pi*6e-9)›\ \mathrm m,\qquad u=\frac{1}{\sqrt{LC}}=‹1/6e-9›\ \mathrm{m/s}
ans: β = ‹sci(12000*pi*6e-9*1e3)› mrad/m, λ = ‹sci(1/36e-6/1e3)› km, u = 1.667×10⁸ m/s

# 12.3 Voltage and current on a matched line
A line that ends in its own \(Z_0\) is **matched**. Nothing reflects, and the voltage and current simply fall and turn as they travel n units along the line.
@Matched line
@Magnitude and phase on a matched line
The current at any point is \(V/Z_0\). To change nepers to decibels, multiply by 8.686. If the losses matter, use the full expressions.
@Coefficients from the primary constants
ex: matched line
A matched line has α = 0.4 Np/km and β = 0.25 rad/km. The sending voltage is 8∠0° V. Find the voltage 5 km away.
$ \lvert V_R\rvert&=8e^{-5(0.4)}=8e^{-2}=‹8*exp(-2)›\ \mathrm V
$ \text{phase}&=-5(0.25)=-1.25\ \mathrm{rad}=‹-degrees(1.25)›^\circ
ans: ‹sci(8*exp(-2))›∠‹sci(-degrees(1.25))›° V

# 12.4 Distortion
A signal contains many frequencies. It is distorted if:
- \(Z_0\) varies with frequency, so the load cannot match at all of them;
- α varies with frequency, so some parts lose more than others;
- the velocity varies with frequency, so some parts arrive late.
All three problems disappear when the constants satisfy one condition.
@Distortionless condition
Real lines have \(LG\) smaller than \(CR\). Adding inductance along the line (**loading**) brings them closer together.
ex: loading a cable
R = 12 Ω, C = 0.06 μF and G = 2 μS per km. What L removes the distortion?
$ L&=\frac{CR}{G}=\frac{(0.06\times10^{-6})(12)}{2\times10^{-6}}=0.36\ \mathrm H
ans: 0.36 H per km

# 12.5 Reflection
If the load is not equal to \(Z_0\), part of the wave goes back toward the source.
@Reflection coefficient of the load
where: Z_R = load (receiving-end) impedance ; V_i,\ V_r = incident and reflected voltages at the load
The reflected current has the opposite sign. Bird's book calls the current ratio ρ, so its sign is opposite to Γ. The magnitudes are equal.
@Current reflection
| Load | Γ | s | What happens
| \(Z_R=Z_0\) | 0 | 1 | all power reaches the load
| Short, 0 | −1 | ∞ | voltage zero at the load
| Open, ∞ | +1 | ∞ | voltage doubles at the load
| Pure reactance | size 1 | ∞ | all power returns
@Load from the reflection coefficient

# 12.6 Standing waves
The incident and reflected waves add in some places and cancel in others. The pattern stands still.
@Standing-wave ratio
@Reflected power
!swave | Voltage pattern on a mismatched lossless line. Maxima repeat every half wavelength. | 480
Neighbouring maxima are λ/2 apart, and a maximum is λ/4 from the next minimum. For a resistive load, \(s=Z_R/Z_0\) or \(Z_0/Z_R\), whichever is greater than 1.
ex: mismatched line
A 50 Ω lossless line feeds a 150 Ω resistor. The voltage at the load is 30 V. Find Γ, s, the incident and reflected voltages, and the percentage of power reflected.
$ \Gamma&=\frac{150-50}{150+50}=0.5,\qquad s=\frac{1.5}{0.5}=3
$ V_R&=V_i(1+\Gamma)\ \Rightarrow\ V_i=\frac{30}{1.5}=20\ \mathrm V,\qquad V_r=0.5(20)=10\ \mathrm V
$ \frac{P_r}{P_i}&=0.5^2=25\%
ans: Γ = 0.5, s = 3, 20 V, 10 V and 25%

# 12.7 Input impedance and matching
Looking into a length l of lossless line, the load is changed by the line.
@Input impedance, lossless line
A **half-wave** line repeats its load. A **quarter-wave** line turns the load upside down, so it can match two resistances.
@Quarter-wave transformer
Shorted and open pieces of line (stubs) act as pure reactances and are used to cancel an unwanted reactance.
@Shorted and open lines
ex: quarter-wave match
Match a 200 Ω antenna to a 50 Ω line.
$ Z_{0q}=\sqrt{(50)(200)}=100\ \Omega
ans: a 100 Ω line, one quarter wavelength long

tip: Key ideas
- \(Z_0\) depends on the construction of the line, not on its length.
- Matched means \(Z_R=Z_0\): no reflection and s = 1.
- \(LG=CR\) means no distortion.
- λ/2 repeats the load; λ/4 inverts it.

trap:
- Halving the magnitude instead of the angle when taking the square root of a phasor.
- Mixing nepers with decibels, or radians with degrees.
- Using s or Γ in place of \(\lvert\Gamma\rvert^2\) for power.
- Forgetting that maxima are half a wavelength apart, not a full one.
""", r"""
A transmission line is matched when its load equals :: the characteristic impedance :: zero :: infinity :: the resistance of the line :: Then no wave is reflected.
Which condition gives a distortionless line? :: \(LG=CR\) :: \(LC=RG\) :: \(LR=CG\) :: \(L=C\) :: Then \(Z_0\), α and the velocity do not depend on frequency.
The distance between neighbouring voltage maxima on a line with standing waves is :: \(\lambda/2\) :: \(\lambda\) :: \(\lambda/4\) :: \(2\lambda\) :: The two waves come back into step every half wavelength.
A lossless line ends in a short circuit. The voltage reflection coefficient at the load is :: −1 :: +1 :: 0 :: infinite :: The total voltage must be zero there, so \(V_r=-V_i\).
What is the input impedance of a very long (infinite) line? :: \(Z_0\) :: 0 :: Infinity :: It depends on the load :: No reflection ever returns from the far end.
The standing-wave ratio of a perfectly matched line is :: 1 :: 0 :: infinite :: −1 :: \(\Gamma=0\), so \(V_{max}=V_{min}\).
Which primary constant represents leakage through the insulation? :: G :: R :: L :: C :: Conductance is the shunt loss of the line.
A line one half wavelength long has an input impedance equal to :: the load impedance :: \(Z_0^2/Z_R\) :: \(Z_0\) for any load :: zero :: \(\tan\beta l=\tan\pi=0\).
A quarter-wave lossless line ends in a short circuit. Its input looks like :: an open circuit :: a short circuit :: \(Z_0\) :: a capacitor :: \(Z_{in}=Z_0^2/0\), which is infinite.
One neper is equal to about :: 8.686 dB :: 1 dB :: 20 dB :: 4.343 dB :: \(20\log_{10}e=8.686\).
Extra inductance is added along telephone lines to :: reduce distortion :: raise the leakage :: lower the characteristic impedance :: increase the standing-wave ratio :: It brings \(LG\) closer to \(CR\).
For a lossless line the characteristic impedance is :: \(\sqrt{L/C}\) :: \(\sqrt{LC}\) :: \(\sqrt{C/L}\) :: \(1/\sqrt{LC}\) :: Set \(R=G=0\) in the general formula.
The load on a lossless line is a pure reactance. The size of the reflection coefficient is :: 1 :: 0 :: 0.5 :: greater than 1 :: A reactance absorbs no power, so everything is reflected.
The propagation coefficient \(\gamma\) is made of :: attenuation and phase-shift coefficients :: resistance and reactance :: voltage and current :: incident and reflected waves :: \(\gamma=\alpha+j\beta\).
""")

import cmath
@c.t(12)
def lb(r):
    b, f = r.choice([.02, .03, .04, .05, .08]), r.choice([.8, 1, 1.2, 1.5, 2, 3]); w = r.random() < .5; L = 2 * math.pi / b; v = L if w else f * 1e3 * L * 1e3 / 1e8
    return N(r"A line has a phase shift of \(‹b›\) rad/km at \(‹f›\) kHz. Find the ‹'wavelength' if w else 'velocity of propagation'›.", v, [v / (2 * math.pi), v / 2, 2 * v, v * math.pi, v / 10], "km" if w else r"\times10^8\ m/s", r"\(\lambda=\frac{2\pi}{\beta}=\frac{2\pi}{‹b›}=\)‹ANS›." if w else r"\(\lambda=\frac{2\pi}{‹b›}=‹L›\) km. \(u=f\lambda=(‹f›\times10^3)(‹L*1000›)=\)‹ANS›.")
@c.t(12)
def z0l(r):
    L, C = r.choice([.25, .3, .5, .8, 1, 1.5, 2.5]), r.choice([10, 20, 40, 60, 90, 100]); w = r.random() < .5; z = math.sqrt(L * 1e-6 / (C * 1e-12)); u = 1 / math.sqrt(L * 1e-6 * C * 1e-12) / 1e8; v = z if w else u
    return N(r"A lossless line has \(L=‹L›\ \mathrm{\mu H/m}\) and \(C=‹C›\) pF/m. Find its ‹'characteristic impedance' if w else 'velocity of propagation'›.", v, [1e6 / z / 10 if w else u * u, v / 2, 2 * v, v / math.sqrt(2), v * 10], r"\Omega" if w else r"\times10^8\ m/s", r"\(Z_0=\sqrt{\frac LC}=\sqrt{\frac{‹L›\times10^{-6}}{‹C›\times10^{-12}}}=\)‹ANS›." if w else r"\(u=\frac{1}{\sqrt{LC}}=\frac{1}{\sqrt{(‹L›\times10^{-6})(‹C›\times10^{-12})}}=\)‹ANS›.")
@c.t(12)
def z0g(r):
    R, L, G, C, f = r.choice([10, 12, 15, 20, 25]), r.choice([2, 3, 3.5, 4, 5]), r.choice([1, 2, 4, 5]), r.choice([.01, .02, .05, .06]), r.choice([500, 750, 1000, 1500, 2000]); w = 2 * math.pi * f; Z, Y = complex(R, w * L * 1e-3), complex(G * 1e-6, w * C * 1e-6); z = cmath.sqrt(Z / Y); f_ = lambda x: r"\(" + pol(x) + r"\ \Omega\)"
    return Mc(r"Per loop km a line has \(R=‹R›\ \Omega\), \(L=‹L›\) mH, \(G=‹G›\ \mathrm{\mu S}\) and \(C=‹C›\ \mathrm{\mu F}\). Find \(Z_0\) at \(‹f›\) Hz.", [f_(z), f_(cmath.rect(abs(z), 2 * cmath.phase(z))), f_(cmath.rect(abs(z) / 2, cmath.phase(z))), f_(z.conjugate()), f_(cmath.rect(math.sqrt(L * 1e3 / C) * 1.01, 0.001))], r"\(R+j\omega L=‹pol(Z)›\ \Omega\). \(G+j\omega C=‹pol(Y)›\) S. Divide, then take the square root of the size and half of the angle. \(Z_0=‹pol(z)›\ \Omega\).")
@c.t(12)
def vr(r):
    V0, a, b, n = r.choice([5, 8, 10, 12, 20]), r.choice([.1, .2, .3, .4]), r.choice([.1, .2, .25, .3]), r.choice([2, 4, 5, 6, 8, 10]); w = r.random() < .5; v = V0 * math.exp(-a * n) if w else -math.degrees(b * n)
    return N(r"A matched line has \(\alpha=‹a›\) Np/km and \(\beta=‹b›\) rad/km. The sending voltage is \(‹V0›\angle0^\circ\) V. Find the ‹'magnitude' if w else 'phase'› of the voltage \(‹n›\) km away.", v, [V0 * (1 - a * n / 10), V0 * math.exp(-b * n) if a != b else V0 / 2, V0 * 10 ** (-a * n / 20), v / 2, V0 * math.exp(a * n)] if w else [-v, -b * n, v / 2, -math.degrees(a * n) if a != b else 2 * v, -math.degrees(b)], "V" if w else r"^\circ", r"\(\lvert V_R\rvert=\lvert V_S\rvert e^{-n\alpha}=‹V0›e^{-‹n›(‹a›)}=\)‹ANS›." if w else r"\(\text{phase}=-n\beta=-‹n›(‹b›)=‹-n*b›\) rad. In degrees this is ‹ANS›.")
@c.t(12)
def dl(r):
    R, C, G = r.choice([8, 10, 12, 15, 20]), r.choice([.02, .04, .05, .06, .08]), r.choice([1, 2, 2.5, 4, 5]); v = C * R / G
    return N(r"A cable has \(R=‹R›\ \Omega\), \(C=‹C›\ \mathrm{\mu F}\) and \(G=‹G›\ \mathrm{\mu S}\) per km. What inductance per km makes it distortionless?", v, [R * G / C / 1000, C * G / R, v / 2, v * 1.5, G / (C * R)], "H", r"\(LG=CR\). \(L=\frac{CR}{G}=\frac{(‹C›\times10^{-6})(‹R›)}{‹G›\times10^{-6}}=\)‹ANS›.")
@c.t(12)
def gm(r):
    Z0 = r.choice([50, 60, 75, 100, 300]); ZR = r.choice([25, 30, 75, 100, 125, 150, 200, 300, 400, 600]); 
    if ZR == Z0: ZR = 2 * Z0
    g = (ZR - Z0) / (ZR + Z0); k = r.choice([0, 1, 2]); s = (1 + abs(g)) / (1 - abs(g)); v = [g, s, 100 * g * g][k]
    return N(r"A \(‹Z0›\ \Omega\) lossless line ends in a \(‹ZR›\ \Omega\) resistor. Find the ‹['voltage reflection coefficient','standing-wave ratio','percentage of the incident power that is reflected'][k]›.", v, [[-g, ZR / (ZR + Z0), g * g, 1 - abs(g), g / 2], [1 / s, 1 + abs(g), s * s, 1 / abs(g), s + 1], [100 * abs(g), 100 * (1 - g * g), 100 * (1 - abs(g)), 50 * g * g, 100 / s]][k], r"\%" if k == 2 else "", r"\(\Gamma=\frac{Z_R-Z_0}{Z_R+Z_0}=\frac{‹ZR›-‹Z0›}{‹ZR›+‹Z0›}=‹g›\). " + [r"The answer is ‹ANS›.", r"\(s=\frac{1+\lvert\Gamma\rvert}{1-\lvert\Gamma\rvert}=\)‹ANS›.", r"\(\frac{P_r}{P_i}=\lvert\Gamma\rvert^2=\)‹ANS›."][k])
@c.t(12)
def gmc(r):
    Z0, ZR = complex(r.choice([50, 75, 300, 400]), r.choice([0, 0, -50, -25])), complex(r.choice([60, 100, 200, 400, 500]), r.choice([-60, -30, 40, 50, 80, 100])); g = abs((ZR - Z0) / (ZR + Z0)); a, b = ZR - Z0, ZR + Z0
    if a == 0 or g < .02: return gmc(r)
    return N(r"A line with \(Z_0=‹Z0›\ \Omega\) ends in \(Z_R=‹ZR›\ \Omega\). Find the size of the reflection coefficient.", g, [abs(abs(ZR) - abs(Z0)) / (abs(ZR) + abs(Z0)) + .003, g * g, 1 - g, abs(Z0 / (ZR + Z0)), g / 2], "", r"\(\lvert\Gamma\rvert=\left\lvert\frac{Z_R-Z_0}{Z_R+Z_0}\right\rvert=\frac{\lvert‹a›\rvert}{\lvert‹b›\rvert}=\frac{‹abs(a)›}{‹abs(b)›}=\)‹ANS›.")
@c.t(12)
def swrp(r):
    s, P = r.choice([1.2, 1.5, 1.8, 2, 2.2, 2.5, 3, 4]), r.choice([20, 50, 100, 200, 250]); g = (s - 1) / (s + 1); w = r.random() < .5; v = P * g * g if w else P * (1 - g * g)
    return N(r"The standing-wave ratio on a lossless line is \(‹s›\) and the incident power is \(‹P›\) mW. Find the power ‹'reflected' if w else 'delivered to the load'›.", v, [P * (1 - g * g) if w else P * g * g, P * g, P * (1 - g), P / s, v / 2], "mW", r"\(\lvert\Gamma\rvert=\frac{s-1}{s+1}=‹g›\). \(P=" + (r"\lvert\Gamma\rvert^2P_i=(‹g›)^2(‹P›)" if w else r"(1-\lvert\Gamma\rvert^2)P_i=(1-‹g›^2)(‹P›)") + r"=\)‹ANS›.")
@c.t(12)
def zin(r):
    Z0, ZR = r.choice([50, 75, 100]), r.choice([25, 100, 150, 200, 30]); d, t = r.choice([(r"\lambda/8", 45), (r"\lambda/6", 60), (r"\lambda/12", 30), (r"3\lambda/8", 135)]); T = math.tan(math.radians(t))
    if Z0 == ZR: ZR = 2 * Z0
    z = Z0 * (ZR + 1j * Z0 * T) / (Z0 + 1j * ZR * T); f = lambda x: r"\(" + sci(complex(x)) + r"\ \Omega\)"
    return Mc(r"A \(‹Z0›\ \Omega\) lossless line \(‹d›\) long ends in \(‹ZR›\ \Omega\). Find its input impedance.", [f(z), f(z.conjugate()), f(complex(ZR, Z0 * T)), f(complex(Z0 * Z0 / ZR, 0.0)), f(ZR * (Z0 + 1j * ZR * T) / (ZR + 1j * Z0 * T))], r"\(\beta l=‹t›^\circ\) and \(\tan\beta l=‹T›\). \(Z_{in}=‹Z0›\,\frac{‹ZR›+j(‹Z0*T›)}{‹Z0›+j(‹ZR*T›)}=‹z›\ \Omega\).")
@c.t(12)
def qw(r):
    a, b = r.sample([25, 50, 75, 100, 150, 200, 300, 450], 2); v = math.sqrt(a * b)
    return N(r"What impedance must a quarter-wave line have to match a \(‹b›\ \Omega\) load to a \(‹a›\ \Omega\) line?", v, [(a + b) / 2, a * b / (a + b), abs(a - b), v / 2, b * b / a], r"\Omega", r"\(Z_{0q}=\sqrt{Z_1Z_2}=\sqrt{(‹a›)(‹b›)}=\)‹ANS›.")
@c.t(12)
def zsc(r):
    a, b = r.choice([(20, 125), (25, 100), (40, 90), (30, 187.5), (50, 112.5), (60, 93.75), (36, 100), (80, 45), (90, 250)]); v = math.sqrt(a * b)
    return N(r"A piece of lossless line measures \(j‹a›\ \Omega\) with its far end shorted and \(-j‹b›\ \Omega\) with it open. Find \(Z_0\).", v, [(a + b) / 2, abs(a - b), a * b / (a + b), v / 2, v * math.sqrt(2)], r"\Omega", r"\(Z_0=\sqrt{Z_{sc}Z_{oc}}=\sqrt{(j‹a›)(-j‹b›)}=\sqrt{‹a*b›}=\)‹ANS›.")
