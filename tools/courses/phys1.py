r"""Build content/phys1/course.js — Physics for Engineers (PHYS 106).
  python3 tools/courses/phys1.py
References: Young & Freedman, University Physics; Serway & Jewett, Physics for Scientists and Engineers. g = 9.81 m/s².
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from common import box, fgrid, assemble, sig

g = 9.81
M, C, T = {}, {}, {n: [] for n in range(1, 13)}
def tpl(n):
    def d(f): T[n].append(f); return f
    return d
def num(q, right, wrong, unit, sol): return ("num", q, right, wrong, unit, sol)
A = lambda v: f"<span class='ans'>{sig(v)}</span>"
rad, deg = math.radians, math.degrees

# ═══ M1 Kinematics ═══
M[1] = dict(title="Vectors and kinematics (1D, 2D, projectile)", short="Kinematics, projectiles", ref="Young & Freedman Ch. 1–3",
  goals=["Add vectors by components.", "Use the constant-acceleration equations.", "Solve free fall and projectile problems."],
  lesson=r"""
<h3>1. Vectors</h3><p>Components \(A_x=A\cos\theta\), \(A_y=A\sin\theta\); magnitude \(\sqrt{A_x^2+A_y^2}\); direction \(\tan^{-1}(A_y/A_x)\). Dot product \(\vec A\cdot\vec B=AB\cos\theta\); cross product magnitude \(AB\sin\theta\).</p>
<h3>2. Constant acceleration</h3>
\[v=v_0+at,\quad x=v_0t+\tfrac12at^2,\quad v^2=v_0^2+2ax,\quad x=\tfrac{v_0+v}{2}t\]
<p>Free fall: \(a=-g=-9.81\,\mathrm{m/s^2}\) (up positive).</p>
<h3>3. Projectiles</h3><p>Horizontal: constant \(v_0\cos\theta\). Vertical: free fall from \(v_0\sin\theta\).</p>
\[T=\frac{2v_0\sin\theta}{g},\quad H=\frac{v_0^2\sin^2\theta}{2g},\quad R=\frac{v_0^2\sin2\theta}{g}\ \ (\text{max at }45^\circ)\]
""" + box("tip", "Shortcuts", r"""<ul><li>Complementary angles (30° and 60°) give the same range.</li><li>Horizontal launch from height h: \(t=\sqrt{2h/g}\), \(x=v_0t\).</li><li>Object dropped: \(v=\sqrt{2gh}\).</li></ul>""") + box("example", "Worked example", r"""
<p>\(v_0=20\,\mathrm{m/s}\) at 30°: \(T=\frac{2(20)(0.5)}{9.81}=2.039\,\mathrm s\); \(H=5.097\,\mathrm m\); \(R=\frac{400\sin60^\circ}{9.81}=\)<span class="ans">35.31 m</span>.</p>"""),
  formulas=fgrid([("Velocity", r"v=v_0+at"), ("Position", r"x=v_0t+\tfrac12at^2"), ("No time", r"v^2=v_0^2+2ax"), ("Range", r"R=\frac{v_0^2\sin2\theta}{g}"),
                  ("Max height", r"H=\frac{v_0^2\sin^2\theta}{2g}"), ("Flight time", r"T=\frac{2v_0\sin\theta}g")]))
C[1] = [
 (r"At the top of a projectile's path, the vertical velocity is", ["zero", "maximum", "equal to the horizontal velocity", "g"], r"It changes sign there."),
 (r"The horizontal velocity of a projectile (no air resistance)", ["stays constant", "increases", "decreases", "is zero"], r"No horizontal force."),
 (r"The maximum range on level ground occurs at a launch angle of", ["45°", "30°", "60°", "90°"], r"\(\sin2\theta=1\)."),
 (r"Launch angles of 30° and 60° (same speed) give", ["the same range", "the same height", "the same flight time", "different ranges"], r"Complementary angles."),
 (r"Acceleration is the rate of change of", ["velocity", "position", "displacement squared", "speed only"], r"Vector."),
 (r"A ball dropped and one thrown horizontally from the same height land", ["at the same time", "the dropped one first", "the thrown one first", "depends on mass"], r"Same vertical motion."),
 (r"The slope of a position–time graph gives", ["velocity", "acceleration", "displacement", "jerk"], r"Derivative."),
 (r"The area under a velocity–time graph gives", ["displacement", "acceleration", "speed", "force"], r"Integral."),
 (r"The dot product of perpendicular vectors is", ["zero", "maximum", "one", "the product of magnitudes"], r"\(\cos90^\circ=0\)."),
 (r"The magnitude of \(\vec A\times\vec B\) is", [r"\(AB\sin\theta\)", r"\(AB\cos\theta\)", r"\(A+B\)", r"\(AB\)"], r"Area of the parallelogram."),
 (r"Free-fall acceleration near Earth is about", [r"\(9.81\,\mathrm{m/s^2}\)", r"\(9.81\,\mathrm{m/s}\)", r"\(32.2\,\mathrm{m/s^2}\)", r"\(1\,\mathrm{m/s^2}\)"], r"Also 32.2 ft/s²."),
 (r"An object thrown straight up returns to the launch point with speed", ["equal to the launch speed", "zero", "twice the launch speed", "half the launch speed"], r"Symmetry."),
]
@tpl(1)
def t_range(r):
    v, th = r.choice([10, 15, 20, 25, 30, 40]), r.choice([15, 30, 37, 45, 53, 60]); R = v * v * math.sin(rad(2 * th)) / g
    return num(f"A projectile is launched at {v} m/s, {th}° above level ground. Its range (m) is", R, [v * v * math.sin(rad(th)) / g, v * v / g, R / 2], None, f"\\(R=v_0^2\\sin2\\theta/g=\\){A(R)} m.")
@tpl(1)
def t_height(r):
    v, th = r.choice([10, 20, 30, 50]), r.choice([30, 45, 60, 90]); H = (v * math.sin(rad(th))) ** 2 / (2 * g)
    return num(f"A ball is launched at {v} m/s, {th}° above horizontal. Its maximum height (m) is", H, [(v * math.sin(rad(th))) ** 2 / g, v * v / (2 * g), H * 2], None, f"\\(H=\\dfrac{{(v_0\\sin\\theta)^2}}{{2g}}=\\){A(H)} m.")
@tpl(1)
def t_drop(r):
    h = r.choice([5, 10, 20, 45, 80, 100]); t_ = math.sqrt(2 * h / g)
    return num(f"A stone is dropped from {h} m. The time (s) to hit the ground is", t_, [2 * h / g, h / g, math.sqrt(h / g)], None, f"\\(t=\\sqrt{{2h/g}}=\\){A(t_)} s.")
@tpl(1)
def t_horiz(r):
    h, v = r.choice([5, 10, 20, 45]), r.choice([5, 10, 15, 20]); x = v * math.sqrt(2 * h / g)
    return num(f"A ball rolls off a {h} m high table at {v} m/s. It lands how far (m) from the base?", x, [v * 2 * h / g, v * math.sqrt(h / g), math.sqrt(2 * g * h)], None, f"\\(t=\\sqrt{{2h/g}}\\), \\(x=v_0t=\\){A(x)} m.")
@tpl(1)
def t_kin(r):
    v0, a, t_ = r.choice([0, 5, 10, 20]), r.choice([2, 3, 4, -2, 1.5]), r.choice([2, 4, 5, 10]); x = v0 * t_ + 0.5 * a * t_ * t_
    return num(f"A car starts at {v0} m/s and accelerates at {a} m/s² for {t_} s. Distance traveled (m):", x, [v0 * t_ + a * t_ * t_, (v0 + a * t_) * t_, 0.5 * a * t_ * t_], None, f"\\(x=v_0t+\\tfrac12at^2=\\){A(x)} m.")
@tpl(1)
def t_vec(r):
    a, b, th = r.choice([3, 5, 8, 10]), r.choice([4, 6, 12, 15]), r.choice([60, 90, 120]); R = math.sqrt(a * a + b * b + 2 * a * b * math.cos(rad(th)))
    return num(f"Two forces of {a} N and {b} N act at {th}° to each other. The resultant (N) is", R, [a + b, math.sqrt(a * a + b * b), abs(a - b) + 0.5], None, f"\\(R=\\sqrt{{A^2+B^2+2AB\\cos\\theta}}=\\){A(R)} N.")

# ═══ M2 Dynamics ═══
M[2] = dict(title="Dynamics: Newton's laws, friction, circular motion", short="Newton's laws, friction, circular", ref="Young & Freedman Ch. 4–5",
  goals=["Draw free-body diagrams and apply \\(\\sum F=ma\\).", "Handle static and kinetic friction and inclines.", "Apply centripetal force to circular motion."],
  lesson=r"""
<h3>1. Newton's laws</h3><p>1st: no net force, no change in velocity. 2nd: \(\sum\vec F=m\vec a\). 3rd: action-reaction pairs act on different bodies. Weight \(W=mg\).</p>
<h3>2. Friction and inclines</h3><p>\(f_s\le\mu_sN\), \(f_k=\mu_kN\). On an incline of angle θ: \(N=mg\cos\theta\); down-slope component \(mg\sin\theta\). Sliding with friction: \(a=g(\sin\theta-\mu_k\cos\theta)\). An object just starts to slide when \(\tan\theta=\mu_s\).</p>
<h3>3. Circular motion</h3><p>\(a_c=\dfrac{v^2}{r}=\omega^2r\), \(F_c=\dfrac{mv^2}{r}\). Banked curve (no friction): \(\tan\theta=\dfrac{v^2}{rg}\). Top of a vertical loop, minimum speed \(\sqrt{gr}\).</p>
""" + box("tip", "Atwood machine", r"""<p>\(a=\dfrac{(m_1-m_2)g}{m_1+m_2}\), \(T=\dfrac{2m_1m_2g}{m_1+m_2}\).</p>""") + box("example", "Worked example", r"""
<p>A 5 kg block slides down a 30° incline, \(\mu_k=0.2\): \(a=9.81(0.5-0.2\cdot0.866)=\)<span class="ans">3.206 m/s²</span>.</p>"""),
  formulas=fgrid([("2nd law", r"\sum F=ma"), ("Friction", r"f=\mu N"), ("Incline", r"a=g(\sin\theta-\mu\cos\theta)"), ("Centripetal", r"F_c=\frac{mv^2}{r}"),
                  ("Banking", r"\tan\theta=\frac{v^2}{rg}"), ("Atwood", r"a=\frac{(m_1-m_2)g}{m_1+m_2}")]))
C[2] = [
 (r"Newton's third-law forces act on", ["different bodies", "the same body", "only moving bodies", "only at rest"], r"Action-reaction pair."),
 (r"Mass is a measure of", ["inertia", "weight", "volume", "density"], r"Resistance to acceleration."),
 (r"The normal force on a block on a horizontal table equals its weight when", ["there is no vertical acceleration and no other vertical force", "it slides", "always", "friction is zero"], r"Vertical balance."),
 (r"Kinetic friction is usually", ["less than maximum static friction", "greater than static", "equal to static always", "zero"], r"\(\mu_k<\mu_s\)."),
 (r"The angle at which a block just begins to slide satisfies", [r"\(\tan\theta=\mu_s\)", r"\(\sin\theta=\mu_s\)", r"\(\cos\theta=\mu_s\)", r"\(\theta=\mu_s\)"], r"Angle of repose."),
 (r"Centripetal acceleration points", ["toward the center", "along the velocity", "outward", "upward"], r"Changes direction only."),
 (r"In uniform circular motion, the speed is", ["constant", "increasing", "decreasing", "zero"], r"Direction changes."),
 (r"An object in an elevator accelerating upward feels", ["heavier", "lighter", "the same", "weightless"], r"\(N=m(g+a)\)."),
 (r"In free fall, apparent weight is", ["zero", "mg", "2mg", "infinite"], r"\(N=m(g-g)\)."),
 (r"The SI unit of force is", ["newton", "joule", "watt", "pascal"], r"kg·m/s²."),
 (r"Doubling the speed in a circle of fixed radius multiplies centripetal force by", ["4", "2", "8", "1/2"], r"\(v^2\)."),
 (r"A frictionless banked curve is designed for a speed v. A car going slower tends to", ["slide down the bank", "slide up the bank", "go straight", "stay put regardless"], r"Too much inward component."),
]
@tpl(2)
def t_incline(r):
    th, mu = r.choice([20, 25, 30, 37, 45]), r.choice([0.1, 0.15, 0.2, 0.25]); a = g * (math.sin(rad(th)) - mu * math.cos(rad(th)))
    return num(f"A block slides down a {th}° incline with \\(\\mu_k={mu}\\). Its acceleration (m/s²) is", a, [g * math.sin(rad(th)), g * (math.sin(rad(th)) + mu * math.cos(rad(th))), g * (math.cos(rad(th)) - mu * math.sin(rad(th)))], None,
               f"\\(a=g(\\sin\\theta-\\mu\\cos\\theta)=\\){A(a)} m/s².")
@tpl(2)
def t_fc(r):
    m, v, R_ = r.choice([0.5, 2, 5, 1000, 1500]), r.choice([5, 10, 15, 20, 25]), r.choice([2, 5, 20, 50, 100])
    F = m * v * v / R_
    return num(f"A {m} kg object moves at {v} m/s in a circle of radius {R_} m. The centripetal force is", F, [m * v / R_, m * v * v * R_ / 100, m * g], "N", f"\\(F=mv^2/r=\\){A(F)} N.")
@tpl(2)
def t_bank(r):
    v, R_ = r.choice([15, 20, 25, 30]), r.choice([50, 80, 100, 150, 200]); th = deg(math.atan(v * v / (R_ * g)))
    return num(f"The banking angle (degrees) for a frictionless curve of radius {R_} m at {v} m/s is", th, [deg(math.atan(v / (R_ * g))) * 10, deg(math.asin(min(1, v * v / (R_ * g)))) + 1, th / 2], None, f"\\(\\tan\\theta=v^2/rg\\Rightarrow\\theta=\\){A(th)}°.")
@tpl(2)
def t_atwood(r):
    m1, m2 = r.choice([3, 4, 5, 6, 8]), r.choice([1, 2, 3]); a = (m1 - m2) * g / (m1 + m2)
    return num(f"An Atwood machine has masses {m1} kg and {m2} kg. The acceleration (m/s²) is", a, [(m1 - m2) * g / m1, g, (m1 + m2) * g / (m1 - m2) / 5], None, f"\\(a=\\dfrac{{(m_1-m_2)g}}{{m_1+m_2}}=\\){A(a)} m/s².")
@tpl(2)
def t_fric(r):
    m, F, mu = r.choice([5, 10, 20]), r.choice([40, 60, 80, 100]), r.choice([0.2, 0.25, 0.3]); a = (F - mu * m * g) / m
    if a <= 0: F = mu * m * g + 20; a = (F - mu * m * g) / m
    return num(f"A {sig(F)} N horizontal force pushes a {m} kg crate across a floor with \\(\\mu_k={mu}\\). Acceleration (m/s²):", a, [F / m, (F + mu * m * g) / m, (F - mu * m) / m], None, f"\\(a=(F-\\mu mg)/m=\\){A(a)} m/s².")
@tpl(2)
def t_elev(r):
    m, a = r.choice([50, 60, 70, 80]), r.choice([1, 2, 2.5, -2, -1.5]); N = m * (g + a)
    return num(f"A {m} kg person stands on a scale in an elevator accelerating at {a} m/s² (up positive). The scale reads (N)", N, [m * g, m * (g - a), m * a], None, f"\\(N=m(g+a)=\\){A(N)} N.")

# ═══ M3 Work, energy, power ═══
M[3] = dict(title="Work, energy and power", short="Work, energy, power", ref="Young & Freedman Ch. 6–7",
  goals=["Compute work done by constant and variable forces.", "Use the work-energy theorem and conservation of energy.", "Compute power and efficiency."],
  lesson=r"""
<p>Work \(W=Fd\cos\theta\). Kinetic energy \(K=\tfrac12mv^2\); gravitational PE \(U=mgh\); spring PE \(\tfrac12kx^2\).</p>
<p><b>Work-energy theorem</b>: \(W_{net}=\Delta K\). <b>Conservation</b> (no friction): \(K_1+U_1=K_2+U_2\); with friction, subtract \(f d\). Power \(P=W/t=Fv\). 1 hp = 746 W.</p>
""" + box("example", "Worked example", r"""<p>A ball slides from rest down a frictionless 5 m drop: \(v=\sqrt{2gh}=\)<span class="ans">9.905 m/s</span>. A 1200 kg car climbing at 15 m/s up a 5% grade needs \(P=mgv\sin\theta\approx 1200(9.81)(15)(0.05)=8.83\,\mathrm{kW}\).</p>"""),
  formulas=fgrid([("Work", r"W=Fd\cos\theta"), ("KE", r"K=\tfrac12mv^2"), ("PE", r"U=mgh"), ("Spring", r"U=\tfrac12kx^2"), ("Work-energy", r"W_{net}=\Delta K"), ("Power", r"P=\frac Wt=Fv")]))
C[3] = [
 (r"Work done by a force perpendicular to the displacement is", ["zero", "maximum", "negative", "Fd"], r"\(\cos90^\circ\)."),
 (r"The SI unit of work is", ["joule", "watt", "newton", "pascal"], r"N·m."),
 (r"Doubling speed multiplies kinetic energy by", ["4", "2", "8", "1/2"], r"\(v^2\)."),
 (r"Friction does work that is", ["negative", "positive", "zero", "always equal to mgh"], r"Opposes motion."),
 (r"One horsepower is about", ["746 W", "1000 W", "550 W", "102 W"], r"550 ft·lb/s."),
 (r"The work-energy theorem relates net work to the change in", ["kinetic energy", "potential energy", "momentum", "power"], r"\(W=\Delta K\)."),
 (r"A conservative force is one whose work", ["is independent of path", "is always zero", "depends on path", "is always positive"], r"E.g. gravity."),
 (r"Power is the rate of", ["doing work", "change of momentum", "change of force", "change of velocity"], r"\(P=dW/dt\)."),
 (r"Mechanical energy is conserved when only", ["conservative forces do work", "friction acts", "external forces act", "the object is at rest"], r"No dissipation."),
 (r"A ball dropped from height h hits the ground with speed", [r"\(\sqrt{2gh}\)", r"\(2gh\)", r"\(\sqrt{gh}\)", r"\(gh\)"], r"\(mgh=\tfrac12mv^2\)."),
 (r"Lifting a box at constant speed, the net work on it is", ["zero", "mgh", "negative", "positive"], r"No change in K."),
 (r"A kilowatt-hour is a unit of", ["energy", "power", "force", "charge"], r"3.6 MJ."),
]
@tpl(3)
def t_work(r):
    F, d, th = r.choice([20, 50, 100, 150]), r.choice([2, 5, 10, 20]), r.choice([0, 30, 45, 60]); W = F * d * math.cos(rad(th))
    return num(f"A {F} N force pulls a crate {d} m; the force is {th}° above the direction of motion. Work done (J):", W, [F * d, F * d * math.sin(rad(th)) if th else F * d / 2, F / d], None, f"\\(W=Fd\\cos\\theta=\\){A(W)} J.")
@tpl(3)
def t_vfall(r):
    h = r.choice([2, 5, 10, 20, 45]); v = math.sqrt(2 * g * h)
    return num(f"A block slides from rest down a frictionless slope, dropping {h} m vertically. Its speed (m/s) at the bottom:", v, [2 * g * h, math.sqrt(g * h), g * h], None, f"\\(v=\\sqrt{{2gh}}=\\){A(v)} m/s.")
@tpl(3)
def t_ke(r):
    m, v = r.choice([0.5, 2, 1000, 1500]), r.choice([3, 10, 20, 25]); K = 0.5 * m * v * v
    return num(f"The kinetic energy of a {m} kg object moving at {v} m/s is", K, [m * v * v, 0.5 * m * v, m * v], "J", f"\\(K=\\tfrac12mv^2=\\){A(K)} J.")
@tpl(3)
def t_power(r):
    m, h, t_ = r.choice([50, 70, 100, 500]), r.choice([3, 5, 10, 20]), r.choice([5, 10, 20, 30]); P = m * g * h / t_
    return num(f"A motor lifts {m} kg through {h} m in {t_} s. The power output is", P, [m * h / t_, m * g * h, m * g * h * t_], "W", f"\\(P=mgh/t=\\){A(P)} W.")
@tpl(3)
def t_springv(r):
    k, x, m = r.choice([100, 200, 500, 800]), r.choice([0.05, 0.1, 0.2]), r.choice([0.1, 0.5, 1, 2]); v = x * math.sqrt(k / m)
    return num(f"A spring (k = {k} N/m) compressed {x} m launches a {m} kg block on a frictionless floor. Launch speed (m/s):", v, [k * x / m, math.sqrt(k * x / m), v * v], None, f"\\(\\tfrac12kx^2=\\tfrac12mv^2\\Rightarrow v=x\\sqrt{{k/m}}=\\){A(v)} m/s.")
@tpl(3)
def t_fricwork(r):
    m, v, mu = r.choice([2, 5, 10, 1000]), r.choice([5, 10, 20]), r.choice([0.2, 0.4, 0.5, 0.7]); d = v * v / (2 * mu * g)
    return num(f"A {m} kg object moving at {v} m/s skids to a stop on a surface with \\(\\mu_k={mu}\\). Stopping distance (m):", d, [v * v / (mu * g), v / (2 * mu * g), m * v * v / (2 * mu * g) / 10], None, f"\\(\\mu mgd=\\tfrac12mv^2\\Rightarrow d=\\dfrac{{v^2}}{{2\\mu g}}=\\){A(d)} m.")

# ═══ M4 Momentum ═══
M[4] = dict(title="Impulse, momentum and collisions", short="Momentum, collisions", ref="Young & Freedman Ch. 8",
  goals=["Use impulse \\(J=F\\Delta t=\\Delta p\\).", "Apply conservation of momentum to collisions and explosions.", "Use the coefficient of restitution."],
  lesson=r"""
<p>Momentum \(p=mv\); impulse \(J=F\Delta t=\Delta p\). With no external impulse, total momentum is conserved.</p>
<ul><li><b>Perfectly inelastic</b> (stick together): \(v_f=\dfrac{m_1v_1+m_2v_2}{m_1+m_2}\); KE is lost.</li>
<li><b>Elastic</b> (1-D, \(m_2\) at rest): \(v_1'=\dfrac{m_1-m_2}{m_1+m_2}v_1\), \(v_2'=\dfrac{2m_1}{m_1+m_2}v_1\). Equal masses swap velocities.</li>
<li>Coefficient of restitution \(e=\dfrac{v_2'-v_1'}{v_1-v_2}\): 1 elastic, 0 perfectly inelastic. Bounce height \(h'=e^2h\).</li></ul>
""" + box("example", "Worked example", r"""<p>A 2 kg ball at 6 m/s hits a 4 kg ball at rest and they stick: \(v_f=12/6=\)<span class="ans">2 m/s</span>. KE before 36 J, after 12 J.</p>"""),
  formulas=fgrid([("Momentum", r"p=mv"), ("Impulse", r"J=F\Delta t=\Delta p"), ("Inelastic", r"v_f=\frac{m_1v_1+m_2v_2}{m_1+m_2}"), ("Elastic (target at rest)", r"v_2'=\frac{2m_1}{m_1+m_2}v_1"),
                  ("Restitution", r"e=\frac{v_2'-v_1'}{v_1-v_2}"), ("Bounce", r"h'=e^2h")]))
C[4] = [
 (r"Momentum is conserved when", ["the net external force is zero", "kinetic energy is conserved", "the collision is elastic", "friction acts"], r"Isolated system."),
 (r"In a perfectly inelastic collision, the objects", ["stick together", "bounce apart with no KE loss", "stop", "reverse"], r"Maximum KE loss."),
 (r"Kinetic energy is conserved in", ["elastic collisions", "inelastic collisions", "all collisions", "explosions"], r"Definition."),
 (r"Two equal masses in a head-on elastic collision (one at rest)", ["exchange velocities", "stick together", "both stop", "both move forward equally"], r"Classic result."),
 (r"Impulse equals", ["change in momentum", "change in kinetic energy", "force times distance", "mass times acceleration"], r"\(J=\Delta p\)."),
 (r"The unit of impulse is", ["N·s", "N·m", "J", "kg·m/s²"], r"Same as momentum."),
 (r"A coefficient of restitution of 0 means", ["perfectly inelastic", "perfectly elastic", "explosive", "no collision"], r"Stick together."),
 (r"Air bags reduce injury by", ["increasing the stopping time", "reducing the impulse", "increasing the force", "reducing mass"], r"Same Δp, longer Δt, smaller F."),
 (r"In an explosion of an object at rest, the total momentum afterward is", ["zero", "positive", "equal to the kinetic energy", "doubled"], r"Starts at zero."),
 (r"A ball dropped from h bounces to \(e^2h\). If it bounces to h/4, e is", ["0.5", "0.25", "0.75", "0.0625"], r"\(e^2=1/4\)."),
 (r"Momentum is a", ["vector", "scalar", "constant always", "form of energy"], r"Has direction."),
 (r"The area under a force–time graph is", ["impulse", "work", "power", "momentum per unit time"], r"\(\int F\,dt\)."),
]
@tpl(4)
def t_inel(r):
    m1, v1, m2, v2 = r.choice([1, 2, 3, 1000]), r.choice([4, 6, 10, 20]), r.choice([2, 4, 5, 1500]), r.choice([0, 0, -2, 2]); vf = (m1 * v1 + m2 * v2) / (m1 + m2)
    return num(f"A {m1} kg body at {v1} m/s collides with a {m2} kg body moving at {v2} m/s (same line) and they stick. Final velocity (m/s):", vf, [(v1 + v2) / 2, m1 * v1 / m2, (m1 * v1 - m2 * v2) / (m1 + m2) + 0.3], None,
               f"\\(v_f=\\dfrac{{m_1v_1+m_2v_2}}{{m_1+m_2}}=\\){A(vf)} m/s.")
@tpl(4)
def t_elastic(r):
    m1, m2, v = r.choice([1, 2, 3, 5]), r.choice([2, 4, 6, 10]), r.choice([4, 6, 10]); v2 = 2 * m1 * v / (m1 + m2)
    return num(f"A {m1} kg ball at {v} m/s hits a {m2} kg ball at rest in a 1-D elastic collision. The target's speed (m/s) after is", v2, [m1 * v / (m1 + m2), (m1 - m2) * v / (m1 + m2), v], None, f"\\(v_2'=\\dfrac{{2m_1}}{{m_1+m_2}}v_1=\\){A(v2)} m/s.")
@tpl(4)
def t_impulse(r):
    m, v1, v2, t_ = r.choice([0.15, 0.4, 0.5]), r.choice([20, 30, 40]), r.choice([-20, -30, 0, -40]), r.choice([0.01, 0.02, 0.005]); F = m * (v2 - v1) / t_
    return num(f"A {m} kg ball arrives at {v1} m/s and leaves at {v2} m/s (same line) after a {t_} s contact. The average force magnitude (N) is", abs(F), [m * abs(v2 + v1) / t_ if v2 + v1 else m * v1 / t_ * 0.5, m * v1 / t_ / 2, m * abs(v2 - v1)], None,
               f"\\(F=\\dfrac{{m(v_2-v_1)}}{{\\Delta t}}\\); magnitude \\({A(abs(F))}\\) N.")
@tpl(4)
def t_bounce(r):
    h, e = r.choice([1, 2, 4, 5, 10]), r.choice([0.5, 0.6, 0.7, 0.8, 0.9]); h2 = e * e * h
    return num(f"A ball dropped from {h} m has a coefficient of restitution {e} with the floor. Rebound height (m):", h2, [e * h, h * (1 - e), e * e * e * h], None, f"\\(h'=e^2h=\\){A(h2)} m.")
@tpl(4)
def t_recoil(r):
    mg_, vb, M_ = r.choice([0.01, 0.02, 0.05]), r.choice([300, 400, 500, 800]), r.choice([2, 3, 4, 5]); v = mg_ * vb / M_
    return num(f"A {M_} kg rifle fires a {mg_ * 1000:g} g bullet at {vb} m/s. Recoil speed (m/s):", v, [vb / M_, mg_ * vb, M_ * vb * mg_], None, f"\\(Mv=mv_b\\Rightarrow v=\\){A(v)} m/s.")
@tpl(4)
def t_kelost(r):
    m1, v1, m2 = r.choice([1, 2, 3]), r.choice([4, 6, 10]), r.choice([1, 2, 4]); vf = m1 * v1 / (m1 + m2); lost = 0.5 * m1 * v1 ** 2 - 0.5 * (m1 + m2) * vf ** 2
    return num(f"A {m1} kg cart at {v1} m/s couples with a {m2} kg cart at rest. Kinetic energy lost (J):", lost, [0.5 * m1 * v1 ** 2, 0.5 * (m1 + m2) * vf ** 2, lost / 2], None, f"\\(v_f={sig(vf)}\\); \\(\\Delta K=\\){A(lost)} J.")

# ═══ M5 Rotation ═══
M[5] = dict(title="Rotation and rigid-body dynamics", short="Rotation", ref="Young & Freedman Ch. 9–10",
  goals=["Use rotational kinematics.", "Compute moments of inertia and torque; apply \\(\\tau=I\\alpha\\).", "Use rotational KE and conservation of angular momentum; rolling without slipping."],
  lesson=r"""
<p>Rotational kinematics mirrors linear: \(\omega=\omega_0+\alpha t\), \(\theta=\omega_0t+\tfrac12\alpha t^2\), \(\omega^2=\omega_0^2+2\alpha\theta\). Link: \(v=r\omega\), \(a_t=r\alpha\).</p>
<p>Torque \(\tau=rF\sin\phi\); \(\sum\tau=I\alpha\). Rotational KE \(\tfrac12I\omega^2\). Angular momentum \(L=I\omega\), conserved with no external torque.</p>
<table><tr><th>Body</th><th>I (center)</th></tr><tr><td>Solid sphere</td><td>\(\tfrac25MR^2\)</td></tr><tr><td>Hollow sphere</td><td>\(\tfrac23MR^2\)</td></tr><tr><td>Solid cylinder/disk</td><td>\(\tfrac12MR^2\)</td></tr><tr><td>Hoop</td><td>\(MR^2\)</td></tr><tr><td>Rod (center / end)</td><td>\(\tfrac1{12}ML^2\) / \(\tfrac13ML^2\)</td></tr></table>
<p>Parallel axis: \(I=I_{cm}+Md^2\). Rolling down an incline from height h: \(v=\sqrt{\dfrac{2gh}{1+I/MR^2}}\) (solid sphere \(\sqrt{10gh/7}\)).</p>
""" + box("example", "Worked example", r"""<p>A solid cylinder rolls down a 2 m high ramp: \(v=\sqrt{\frac{2(9.81)(2)}{1.5}}=\)<span class="ans">5.115 m/s</span>.</p>"""),
  formulas=fgrid([("Link", r"v=r\omega,\ a=r\alpha"), ("Torque", r"\tau=I\alpha"), ("Rot. KE", r"K=\tfrac12I\omega^2"), ("Angular momentum", r"L=I\omega"),
                  ("Parallel axis", r"I=I_{cm}+Md^2"), ("Rolling", r"v=\sqrt{\frac{2gh}{1+I/MR^2}}")]))
C[5] = [
 (r"Which rolls down an incline fastest (same mass and radius)?", ["solid sphere", "hollow sphere", "hoop", "solid cylinder"], r"Smallest \(I/MR^2\)."),
 (r"Moment of inertia of a hoop about its center is", [r"\(MR^2\)", r"\(\tfrac12MR^2\)", r"\(\tfrac25MR^2\)", r"\(\tfrac23MR^2\)"], r"All mass at R."),
 (r"An ice skater pulling in her arms spins faster because", ["angular momentum is conserved", "torque increases", "energy is conserved", "friction drops"], r"I decreases, ω increases."),
 (r"Torque is maximum when the force is applied", ["perpendicular to the lever arm", "parallel to the lever arm", "at the axis", "at 45°"], r"\(\sin90^\circ\)."),
 (r"The rotational analog of mass is", ["moment of inertia", "torque", "angular velocity", "radius"], r"Resistance to angular acceleration."),
 (r"The parallel-axis theorem is", [r"\(I=I_{cm}+Md^2\)", r"\(I=I_{cm}-Md^2\)", r"\(I=Md^2\)", r"\(I=I_{cm}d\)"], r"Shift from center of mass."),
 (r"For rolling without slipping, \(v_{cm}\) equals", [r"\(R\omega\)", r"\(\omega/R\)", r"\(R\alpha\)", r"\(2R\omega\)"], r"No slip at contact."),
 (r"Moment of inertia of a rod about one end is", [r"\(\tfrac13ML^2\)", r"\(\tfrac1{12}ML^2\)", r"\(ML^2\)", r"\(\tfrac12ML^2\)"], r"Parallel axis from center."),
 (r"The unit of torque is", ["N·m", "J/s", "kg·m²", "rad/s²"], r"Same dimensions as energy, but not joules."),
 (r"Angular momentum is conserved when", ["net external torque is zero", "net force is zero", "kinetic energy is constant", "there is no friction"], r"Rotational analog."),
 (r"One revolution equals", [r"\(2\pi\) rad", r"\(\pi\) rad", "360 rad", "1 rad"], r"Full circle."),
 (r"The fraction of a rolling solid cylinder's KE that is rotational is", ["1/3", "1/2", "2/7", "2/5"], r"\(\tfrac14MR^2\omega^2\) over \(\tfrac34Mv^2\)."),
]
@tpl(5)
def t_roll(r):
    h = r.choice([1, 2, 3, 5]); body, k = r.choice([("solid sphere", 0.4), ("solid cylinder", 0.5), ("hoop", 1.0), ("hollow sphere", 2 / 3)]); v = math.sqrt(2 * g * h / (1 + k))
    return num(f"A {body} rolls without slipping from rest down a ramp of height {h} m. Speed (m/s) at the bottom:", v, [math.sqrt(2 * g * h), math.sqrt(g * h), math.sqrt(2 * g * h / (1 + (0.4 if k != 0.4 else 0.5)))], None,
               f"\\(v=\\sqrt{{\\dfrac{{2gh}}{{1+I/MR^2}}}}\\), \\(I/MR^2={sig(k)}\\): {A(v)} m/s.")
@tpl(5)
def t_torque(r):
    I, a = r.choice([0.5, 2, 4, 10]), r.choice([2, 3, 5, 8]); tau = I * a
    return num(f"A wheel with \\(I={I}\\,\\mathrm{{kg\\,m^2}}\\) has angular acceleration {a} rad/s². The net torque is", tau, [I / a, I * a * a, a / I], "N·m", f"\\(\\tau=I\\alpha=\\){A(tau)} N·m.")
@tpl(5)
def t_rotke(r):
    M_, R_, rpm = r.choice([2, 5, 10, 20]), r.choice([0.1, 0.2, 0.3, 0.5]), r.choice([60, 120, 300, 600]); w = rpm * 2 * math.pi / 60; K = 0.5 * 0.5 * M_ * R_ ** 2 * w ** 2
    return num(f"A solid disk ({M_} kg, radius {R_} m) spins at {rpm} rpm. Its rotational KE (J):", K, [0.5 * M_ * R_ ** 2 * w ** 2, 0.25 * M_ * R_ ** 2 * rpm ** 2, K / (2 * math.pi)], None,
               f"\\(\\omega={sig(w)}\\) rad/s; \\(K=\\tfrac12(\\tfrac12MR^2)\\omega^2=\\){A(K)} J.")
@tpl(5)
def t_angmom(r):
    I1, w1, I2 = r.choice([4, 5, 6, 8]), r.choice([1, 2, 3]), r.choice([1, 1.5, 2, 2.5]); w2 = I1 * w1 / I2
    return num(f"A skater with \\(I={I1}\\,\\mathrm{{kg\\,m^2}}\\) spins at {w1} rev/s, then pulls in to \\(I={I2}\\). New spin rate (rev/s):", w2, [w1 * I2 / I1, w1, w1 * (I1 / I2) ** 2], None, f"\\(I_1\\omega_1=I_2\\omega_2\\Rightarrow\\omega_2=\\){A(w2)} rev/s.")
@tpl(5)
def t_rotkin(r):
    w0, a, t_ = r.choice([0, 2, 5]), r.choice([1, 2, 3, 4]), r.choice([2, 4, 5, 10]); th = w0 * t_ + 0.5 * a * t_ * t_
    return num(f"A wheel starts at {w0} rad/s with \\(\\alpha={a}\\,\\mathrm{{rad/s^2}}\\). Revolutions in {t_} s:", th / (2 * math.pi), [th, th / math.pi, (w0 + a * t_) * t_ / (2 * math.pi)], None, f"\\(\\theta=\\omega_0t+\\tfrac12\\alpha t^2={sig(th)}\\) rad \\(=\\){A(th / (2 * math.pi))} rev.")
@tpl(5)
def t_paxis(r):
    M_, L_ = r.choice([1, 2, 3, 6]), r.choice([1, 2, 3]); I = M_ * L_ * L_ / 3
    return num(f"The moment of inertia (kg·m²) of a uniform {M_} kg rod of length {L_} m about one end is", I, [M_ * L_ * L_ / 12, M_ * L_ * L_, M_ * L_ * L_ / 2], None, f"\\(\\tfrac13ML^2=\\){A(I)} kg·m².")

# ═══ M6 Equilibrium & elasticity ═══
M[6] = dict(title="Equilibrium and elasticity", short="Equilibrium, elasticity", ref="Young & Freedman Ch. 11",
  goals=["Apply \\(\\sum F=0\\) and \\(\\sum\\tau=0\\) to beams and ladders.", "Compute stress, strain and Young's, bulk and shear moduli."],
  lesson=r"""
<p>Static equilibrium: \(\sum F_x=\sum F_y=0\) and \(\sum\tau=0\) about any point. Take torques about the point with the most unknown forces.</p>
<p>Stress \(\sigma=F/A\) (Pa); strain \(\varepsilon=\Delta L/L\). Young's modulus \(Y=\dfrac{F/A}{\Delta L/L}\Rightarrow\Delta L=\dfrac{FL}{AY}\). Bulk modulus \(B=-\dfrac{\Delta p}{\Delta V/V}\); shear modulus \(S=\dfrac{F/A}{\Delta x/h}\). Steel \(Y\approx200\,\mathrm{GPa}\).</p>
""" + box("example", "Worked example", r"""<p>A 2 m steel wire, 1 mm diameter, holds 200 N: \(A=7.854\times10^{-7}\,\mathrm{m^2}\); \(\Delta L=\frac{200(2)}{7.854\times10^{-7}(200\times10^9)}=\)<span class="ans">2.546 mm</span>.</p>"""),
  formulas=fgrid([("Equilibrium", r"\sum F=0,\ \sum\tau=0"), ("Stress", r"\sigma=F/A"), ("Strain", r"\varepsilon=\Delta L/L"), ("Young's", r"\Delta L=\frac{FL}{AY}"), ("Bulk", r"B=-\frac{\Delta p}{\Delta V/V}")]))
C[6] = [
 (r"A body in static equilibrium has", ["zero net force and zero net torque", "zero net force only", "zero velocity only", "constant acceleration"], r"Both conditions."),
 (r"Stress has units of", ["pascal", "newton", "dimensionless", "joule"], r"N/m²."),
 (r"Strain is", ["dimensionless", "in pascals", "in meters", "in newtons"], r"Ratio of lengths."),
 (r"Young's modulus relates", ["tensile stress to tensile strain", "pressure to volume", "shear stress to shear strain", "force to area"], r"Stretching."),
 (r"The bulk modulus relates", ["pressure change to fractional volume change", "tension to elongation", "shear to twist", "force to mass"], r"Compression."),
 (r"The reciprocal of bulk modulus is", ["compressibility", "strain", "stiffness", "elasticity"], r"Definition."),
 (r"For a uniform beam, its weight acts at", ["its center", "one end", "the support", "a quarter length"], r"Center of gravity."),
 (r"Beyond the elastic limit, a material", ["does not return to its original shape", "obeys Hooke's law", "breaks immediately", "shrinks"], r"Permanent set."),
 (r"Doubling the length of a wire under the same load makes its elongation", ["double", "half", "four times", "unchanged"], r"\(\Delta L\propto L\)."),
 (r"Doubling the diameter of a wire under the same load makes its elongation", ["one quarter", "one half", "double", "unchanged"], r"Area ×4."),
 (r"Torque about the pivot of a force acting through the pivot is", ["zero", "maximum", "equal to the force", "negative"], r"Zero lever arm."),
 (r"Young's modulus of steel is about", ["200 GPa", "200 MPa", "2 GPa", "20 kPa"], r"Typical value."),
]
@tpl(6)
def t_elong(r):
    F, L_, d, Y = r.choice([100, 200, 500, 1000]), r.choice([1, 2, 3, 5]), r.choice([0.5, 1, 2]), r.choice([(200e9, "steel"), (70e9, "aluminum"), (110e9, "copper")])
    Aa = math.pi * (d * 1e-3) ** 2 / 4; dL = F * L_ / (Aa * Y[0])
    return num(f"A {Y[1]} wire (Y = {sig(Y[0] / 1e9)} GPa), {L_} m long and {d} mm in diameter, carries {F} N. Its elongation is", dL, [dL / 4, dL * 4, F * L_ / (Y[0] * d * 1e-3)], "m", f"\\(\\Delta L=\\dfrac{{FL}}{{AY}}=\\){A(dL * 1e3)} mm.")
@tpl(6)
def t_stress(r):
    F, d = r.choice([1000, 5000, 10000, 20000]), r.choice([5, 10, 20]); s = F / (math.pi * (d * 1e-3) ** 2 / 4)
    return num(f"A rod of diameter {d} mm carries {F} N in tension. The stress is", s, [F / (math.pi * (d * 1e-3) ** 2), F / (d * 1e-3) ** 2, s / 1e3], "Pa", f"\\(\\sigma=F/A=\\){A(s / 1e6)} MPa.")
@tpl(6)
def t_beam(r):
    L_, W, w, x = r.choice([4, 5, 6, 10]), r.choice([100, 200, 300]), r.choice([400, 500, 600]), None
    x = r.choice([1, 1.5, 2]); RB = (W * L_ / 2 + w * x) / L_
    return num(f"A uniform {L_} m beam weighing {W} N rests on supports at its ends A and B. A {w} N load sits {x} m from A. The reaction at B (N) is", RB, [(W + w) / 2, W / 2 + w * (L_ - x) / L_, W + w - (W / 2)], None,
               f"Torques about A: \\(R_B({L_})={W}({L_ / 2:g})+{w}({x})\\Rightarrow R_B=\\){A(RB)} N.")
@tpl(6)
def t_bulk(r):
    B, dp = r.choice([(2.2e9, "water"), (160e9, "steel")]), r.choice([1e6, 5e6, 10e6, 20e6]); frac = dp / B[0]
    return num(f"A {B[1]} sample (B = {sig(B[0] / 1e9)} GPa) is put under an extra {sig(dp / 1e6)} MPa. Fractional volume decrease (%):", frac * 100, [frac, B[0] / dp / 1e3, frac * 1e4], None, f"\\(\\Delta V/V=\\Delta p/B=\\){A(frac * 100)}%.")
@tpl(6)
def t_ladder(r):
    L_, th, W = r.choice([4, 5, 6]), r.choice([60, 65, 70]), r.choice([200, 300, 400]); Fw = W * (L_ / 2) * math.cos(rad(th)) / (L_ * math.sin(rad(th)))
    return num(f"A uniform ladder ({W} N, {L_} m) leans against a frictionless wall at {th}° to the floor. The wall's push (N) is", Fw, [W / 2, W * math.tan(rad(th)) / 2, W * math.cos(rad(th))], None, f"Torques about the foot: \\(F_w=\\dfrac{{W}}{{2\\tan\\theta}}=\\){A(Fw)} N.")

# ═══ M7 Oscillations, waves, sound ═══
M[7] = dict(title="Oscillations, waves and sound", short="Oscillations, waves, sound", ref="Young & Freedman Ch. 14–16",
  goals=["Analyze SHM of springs and pendulums.", "Use \\(v=f\\lambda\\) and string wave speed; standing waves.", "Compute sound intensity level and Doppler shifts."],
  lesson=r"""
<h3>1. SHM</h3><p>Spring: \(\omega=\sqrt{k/m}\), \(T=2\pi\sqrt{m/k}\). Simple pendulum: \(T=2\pi\sqrt{L/g}\). \(v_{max}=A\omega\), \(a_{max}=A\omega^2\).</p>
<h3>2. Waves</h3><p>\(v=f\lambda\). String: \(v=\sqrt{T/\mu}\). Fixed both ends: \(f_n=\dfrac{nv}{2L}\). Open pipe: \(f_n=\dfrac{nv}{2L}\); closed pipe: \(f_n=\dfrac{nv}{4L}\), odd n only.</p>
<h3>3. Sound</h3><p>Speed in air ≈ 343 m/s at 20 °C (\(331+0.6T\)). Intensity level \(\beta=10\log\dfrac{I}{10^{-12}}\) dB; doubling distance from a point source lowers it by 6 dB. Doppler: \(f'=f\dfrac{v\pm v_o}{v\mp v_s}\) (signs for approaching on top/bottom).</p>
""" + box("example", "Worked example", r"""<p>A 1 m pendulum: \(T=2\pi\sqrt{1/9.81}=\)<span class="ans">2.006 s</span>. A 500 Hz siren approaching at 30 m/s: \(f'=500\cdot\frac{343}{313}=547.9\,\mathrm{Hz}\).</p>"""),
  formulas=fgrid([("Spring", r"T=2\pi\sqrt{m/k}"), ("Pendulum", r"T=2\pi\sqrt{L/g}"), ("Wave", r"v=f\lambda"), ("String", r"v=\sqrt{T/\mu}"), ("Closed pipe", r"f_n=\frac{nv}{4L}"),
                  ("Intensity level", r"\beta=10\log\frac{I}{I_0}"), ("Doppler", r"f'=f\frac{v\pm v_o}{v\mp v_s}")]))
C[7] = [
 (r"The period of a simple pendulum depends on", ["length and g", "mass", "amplitude (small)", "mass and length"], r"\(2\pi\sqrt{L/g}\)."),
 (r"Quadrupling the mass on a spring makes the period", ["double", "four times", "half", "unchanged"], r"\(\sqrt m\)."),
 (r"Sound waves in air are", ["longitudinal", "transverse", "electromagnetic", "standing only"], r"Compressions."),
 (r"A closed (one end) pipe supports", ["odd harmonics only", "all harmonics", "even harmonics only", "no harmonics"], r"Node at the closed end."),
 (r"A 10 dB increase in sound level means intensity is multiplied by", ["10", "2", "100", "√10"], r"Decibel definition."),
 (r"The speed of sound in air at 20 °C is about", ["343 m/s", "300 000 km/s", "1500 m/s", "100 m/s"], r"Standard."),
 (r"When a source approaches a listener, the heard frequency is", ["higher", "lower", "the same", "zero"], r"Doppler."),
 (r"In SHM, the speed is maximum at", ["the equilibrium position", "maximum displacement", "turning points", "never"], r"KE max."),
 (r"In SHM, the acceleration is maximum at", ["maximum displacement", "equilibrium", "mid-way", "never"], r"Force max."),
 (r"Wave speed on a string increases with", ["tension", "mass per length", "length", "frequency"], r"\(\sqrt{T/\mu}\)."),
 (r"The distance between adjacent nodes in a standing wave is", [r"\(\lambda/2\)", r"\(\lambda\)", r"\(\lambda/4\)", r"\(2\lambda\)"], r"Half wavelength."),
 (r"Beats occur when two waves have", ["slightly different frequencies", "the same frequency", "different speeds", "different amplitudes only"], r"\(f_{beat}=|f_1-f_2|\)."),
]
@tpl(7)
def t_pend(r):
    L_ = r.choice([0.25, 0.5, 1, 2, 4]); T_ = 2 * math.pi * math.sqrt(L_ / g)
    return num(f"The period (s) of a {L_} m simple pendulum is", T_, [2 * math.pi * math.sqrt(g / L_), math.sqrt(L_ / g), T_ * 2], None, f"\\(T=2\\pi\\sqrt{{L/g}}=\\){A(T_)} s.")
@tpl(7)
def t_springT(r):
    m, k = r.choice([0.2, 0.5, 1, 2]), r.choice([20, 50, 100, 200]); T_ = 2 * math.pi * math.sqrt(m / k)
    return num(f"A {m} kg mass on a k = {k} N/m spring oscillates with period (s)", T_, [2 * math.pi * math.sqrt(k / m), math.sqrt(m / k), 1 / T_], None, f"\\(T=2\\pi\\sqrt{{m/k}}=\\){A(T_)} s.")
@tpl(7)
def t_string(r):
    Tn, mu, L_ = r.choice([50, 100, 200, 400]), r.choice([0.001, 0.005, 0.01]), r.choice([0.5, 0.6, 0.8, 1]); f1 = math.sqrt(Tn / mu) / (2 * L_)
    return num(f"A string {L_} m long, \\(\\mu={mu}\\,\\mathrm{{kg/m}}\\), under {Tn} N tension. Fundamental frequency (Hz):", f1, [math.sqrt(Tn / mu) / L_, math.sqrt(Tn / mu) / (4 * L_), math.sqrt(Tn * mu) / (2 * L_)], None,
               f"\\(v=\\sqrt{{T/\\mu}}={sig(math.sqrt(Tn / mu))}\\); \\(f_1=v/2L=\\){A(f1)} Hz.")
@tpl(7)
def t_pipe(r):
    L_, kind = r.choice([0.25, 0.5, 0.75, 1]), r.choice(["closed at one end", "open at both ends"]); v = 343; f = v / (4 * L_) if "closed" in kind else v / (2 * L_)
    return num(f"A {L_} m pipe {kind} (v = 343 m/s). Fundamental frequency (Hz):", f, [v / (2 * L_) if "closed" in kind else v / (4 * L_), v / L_, f * 3], None, f"{'\\(f=v/4L\\)' if 'closed' in kind else '\\(f=v/2L\\)'} \\(=\\){A(f)} Hz.")
@tpl(7)
def t_db(r):
    I = r.choice([1e-6, 1e-5, 1e-4, 1e-3, 0.01, 1]); b = 10 * math.log10(I / 1e-12)
    return num(f"Sound of intensity {sig(I)} W/m² has an intensity level (dB) of", b, [20 * math.log10(I / 1e-12), math.log10(I / 1e-12), b / 2], None, f"\\(\\beta=10\\log(I/10^{{-12}})=\\){A(b)} dB.")
@tpl(7)
def t_doppler(r):
    f, vs, appr = r.choice([400, 500, 800, 1000]), r.choice([20, 25, 30, 40]), r.choice([True, False]); v = 343
    fp = f * v / (v - vs) if appr else f * v / (v + vs)
    return num(f"A {f} Hz source moves {'toward' if appr else 'away from'} a stationary listener at {vs} m/s (v = 343 m/s). Heard frequency (Hz):", fp, [f * v / (v + vs) if appr else f * v / (v - vs), f * (v + vs) / v, f], None,
               f"\\(f'=f\\dfrac{{v}}{{v{'-' if appr else '+'}v_s}}=\\){A(fp)} Hz.")

# ═══ M8 Fluids ═══
M[8] = dict(title="Fluids", short="Fluids", ref="Young & Freedman Ch. 12",
  goals=["Use pressure, Pascal's principle and gauge vs absolute pressure.", "Apply Archimedes' principle.", "Use continuity and Bernoulli's equation; Torricelli's theorem."],
  lesson=r"""
<p>Pressure at depth: \(p=p_0+\rho gh\). Gauge pressure excludes \(p_0=101.3\,\mathrm{kPa}\). Pascal: pressure applied to an enclosed fluid is transmitted undiminished (hydraulic press \(F_2/F_1=A_2/A_1\)).</p>
<p>Archimedes: buoyant force = weight of fluid displaced, \(B=\rho_fVg\). Floating fraction submerged \(=\rho_{obj}/\rho_f\).</p>
<p>Continuity \(A_1v_1=A_2v_2\). Bernoulli: \(p+\tfrac12\rho v^2+\rho gh=\text{const}\). Torricelli: \(v=\sqrt{2gh}\).</p>
""" + box("example", "Worked example", r"""<p>Gauge pressure 10 m under fresh water: \(1000(9.81)(10)=\)<span class="ans">98.1 kPa</span>. Water flows from a 4 cm to a 2 cm pipe at 1 m/s: speed becomes 4 m/s.</p>"""),
  formulas=fgrid([("Hydrostatic", r"p=p_0+\rho gh"), ("Buoyancy", r"B=\rho_fVg"), ("Continuity", r"A_1v_1=A_2v_2"), ("Bernoulli", r"p+\tfrac12\rho v^2+\rho gh=c"), ("Torricelli", r"v=\sqrt{2gh}"), ("Hydraulic", r"\frac{F_1}{A_1}=\frac{F_2}{A_2}")]))
C[8] = [
 (r"Archimedes' principle says buoyant force equals", ["the weight of fluid displaced", "the weight of the object", "the volume of the object", "the fluid pressure"], r"Definition."),
 (r"Pressure in a static fluid increases with", ["depth", "container shape", "surface area", "volume of fluid"], r"\(\rho gh\)."),
 (r"Gauge pressure equals", ["absolute pressure minus atmospheric", "absolute plus atmospheric", "atmospheric only", "zero always"], r"Definition."),
 (r"Atmospheric pressure is about", ["101.3 kPa", "1 kPa", "10 MPa", "760 kPa"], r"1 atm = 760 mmHg."),
 (r"In a pipe narrowing, the fluid speed", ["increases", "decreases", "stays the same", "becomes zero"], r"Continuity."),
 (r"Where the fluid speed is higher (same height), pressure is", ["lower", "higher", "the same", "zero"], r"Bernoulli."),
 (r"An object floats when its average density is", ["less than the fluid's", "greater than the fluid's", "equal to 1000 kg/m³", "zero"], r"Buoyancy exceeds weight if fully submerged."),
 (r"Pascal's principle is the basis of the", ["hydraulic press", "barometer only", "Venturi meter", "siphon only"], r"Transmitted pressure."),
 (r"Torricelli's theorem gives the efflux speed as", [r"\(\sqrt{2gh}\)", r"\(2gh\)", r"\(\sqrt{gh}\)", r"\(gh/2\)"], r"Bernoulli."),
 (r"The density of fresh water is about", [r"\(1000\,\mathrm{kg/m^3}\)", r"\(1\,\mathrm{kg/m^3}\)", r"\(13\,600\,\mathrm{kg/m^3}\)", r"\(100\,\mathrm{kg/m^3}\)"], r"Standard."),
 (r"An ice cube (ρ = 917 kg/m³) floating in water has submerged about", ["92% of its volume", "50%", "8%", "100%"], r"917/1000."),
 (r"The SI unit of pressure is", ["pascal", "bar", "atm", "psi"], r"N/m²."),
]
@tpl(8)
def t_press(r):
    h, rho = r.choice([5, 10, 20, 50]), r.choice([(1000, "fresh water"), (1025, "seawater")]); p = rho[0] * g * h
    return num(f"The gauge pressure at {h} m below the surface of {rho[1]} (ρ = {rho[0]} kg/m³) is", p, [p + 101325, rho[0] * h, p / g], "Pa", f"\\(p=\\rho gh=\\){A(p / 1e3)} kPa.")
@tpl(8)
def t_buoy(r):
    V, rho = r.choice([0.001, 0.002, 0.005, 0.01]), r.choice([1000, 1025]); B = rho * V * g
    return num(f"A fully submerged object of volume {sig(V * 1000)} L in a fluid of density {rho} kg/m³ feels a buoyant force of", B, [rho * V, B * 1000, B / 2], "N", f"\\(B=\\rho Vg=\\){A(B)} N.")
@tpl(8)
def t_cont(r):
    d1, d2, v1 = r.choice([4, 6, 10]), r.choice([2, 3, 5]), r.choice([1, 1.5, 2]); v2 = v1 * (d1 / d2) ** 2
    return num(f"Water flows at {v1} m/s in a {d1} cm pipe that narrows to {d2} cm. The speed (m/s) in the narrow part:", v2, [v1 * d1 / d2, v1 * d2 / d1, v1 * (d2 / d1) ** 2], None, f"\\(v_2=v_1(d_1/d_2)^2=\\){A(v2)} m/s.")
@tpl(8)
def t_torr(r):
    h = r.choice([1, 2, 5, 10]); v = math.sqrt(2 * g * h)
    return num(f"Water leaks from a small hole {h} m below the surface of an open tank. Efflux speed (m/s):", v, [2 * g * h, math.sqrt(g * h), g * h / 2], None, f"\\(v=\\sqrt{{2gh}}=\\){A(v)} m/s.")
@tpl(8)
def t_hyd(r):
    F1, d1, d2 = r.choice([100, 200, 500]), r.choice([2, 3, 5]), r.choice([20, 30, 40, 50]); F2 = F1 * (d2 / d1) ** 2
    return num(f"A hydraulic press has pistons of diameter {d1} cm and {d2} cm. A {F1} N force on the small piston lifts (N)", F2, [F1 * d2 / d1, F1 * d1 / d2, F1 * (d1 / d2) ** 2], None, f"\\(F_2=F_1(d_2/d_1)^2=\\){A(F2)} N.")
@tpl(8)
def t_float(r):
    rho_o, rho_f = r.choice([500, 600, 800, 917]), r.choice([1000, 1025]); fr = rho_o / rho_f * 100
    return num(f"A block of density {rho_o} kg/m³ floats in a liquid of density {rho_f} kg/m³. Percent of its volume submerged:", fr, [100 - fr, rho_f / rho_o * 50, fr / 2], None, f"\\(\\rho_o/\\rho_f=\\){A(fr)}%.")

# ═══ M9 Heat ═══
M[9] = dict(title="Heat and heat transfer", short="Heat, heat transfer", ref="Young & Freedman Ch. 17",
  goals=["Use temperature scales and thermal expansion.", "Do calorimetry with specific and latent heat.", "Compute conduction, convection and radiation."],
  lesson=r"""
<p>\(T_F=\tfrac95T_C+32\), \(T_K=T_C+273.15\). Linear expansion \(\Delta L=\alpha L\Delta T\); volume \(\Delta V=\beta V\Delta T\) with \(\beta\approx3\alpha\).</p>
<p>Heat \(Q=mc\Delta T\) (water \(c=4186\,\mathrm{J/kg\,K}\)); phase change \(Q=mL\) (water: \(L_f=334\,\mathrm{kJ/kg}\), \(L_v=2256\,\mathrm{kJ/kg}\)). Calorimetry: heat lost = heat gained.</p>
<p>Conduction \(H=\dfrac{kA\Delta T}{L}\); layers in series add \(L/k\) (thermal resistances). Radiation \(P=e\sigma AT^4\), \(\sigma=5.67\times10^{-8}\).</p>
""" + box("example", "Worked example", r"""<p>Heat to warm 2 kg of water from 20 °C to 100 °C: \(2(4186)(80)=\)<span class="ans">669.8 kJ</span>; to then boil it away: \(+2(2256)=4512\,\mathrm{kJ}\).</p>"""),
  formulas=fgrid([("Scales", r"T_F=\tfrac95T_C+32"), ("Expansion", r"\Delta L=\alpha L\Delta T"), ("Sensible heat", r"Q=mc\Delta T"), ("Latent heat", r"Q=mL"), ("Conduction", r"H=\frac{kA\Delta T}{L}"), ("Radiation", r"P=e\sigma AT^4")]))
C[9] = [
 (r"The temperature at which °C and °F read the same is", ["−40", "0", "32", "−273"], r"Solve \(x=\tfrac95x+32\)."),
 (r"The specific heat of water is about", [r"\(4186\,\mathrm{J/kg\cdot K}\)", r"\(334\,\mathrm{J/kg\cdot K}\)", r"\(1000\,\mathrm{J/kg\cdot K}\)", r"\(2256\,\mathrm{J/kg\cdot K}\)"], r"1 cal/g·°C."),
 (r"During melting, the temperature of ice", ["stays constant", "increases", "decreases", "oscillates"], r"Latent heat."),
 (r"Heat transfer through a solid by molecular collisions is", ["conduction", "convection", "radiation", "evaporation"], r"No bulk flow."),
 (r"Heat transfer by bulk fluid motion is", ["convection", "conduction", "radiation", "sublimation"], r"Currents."),
 (r"The only heat transfer mode that works in a vacuum is", ["radiation", "conduction", "convection", "evaporation"], r"EM waves."),
 (r"Doubling the absolute temperature of a radiator multiplies emitted power by", ["16", "2", "4", "8"], r"\(T^4\)."),
 (r"The volume expansion coefficient is about", [r"\(3\alpha\)", r"\(\alpha\)", r"\(2\alpha\)", r"\(\alpha^3\)"], r"For isotropic solids."),
 (r"Absolute zero is", ["0 K or −273.15 °C", "0 °C", "−460 °C", "−100 K"], r"Kelvin scale."),
 (r"A material with high thermal conductivity is a good", ["conductor", "insulator", "radiator always", "reflector"], r"Definition."),
 (r"The latent heat of fusion of water is about", ["334 kJ/kg", "2256 kJ/kg", "4.186 kJ/kg", "100 kJ/kg"], r"Melting ice."),
 (r"A body that absorbs all radiation is a", ["blackbody", "white body", "gray body", "mirror"], r"e = 1."),
]
@tpl(9)
def t_sens(r):
    m, dT, c = r.choice([0.5, 1, 2, 5]), r.choice([10, 20, 50, 80]), r.choice([(4186, "water"), (900, "aluminum"), (385, "copper")]); Q = m * c[0] * dT
    return num(f"Heat needed to raise {m} kg of {c[1]} (c = {c[0]} J/kg·K) by {dT} K:", Q, [c[0] * dT, m * c[0], Q / 4.186], "J", f"\\(Q=mc\\Delta T=\\){A(Q / 1e3)} kJ.")
@tpl(9)
def t_mix(r):
    m1, T1, m2, T2 = r.choice([0.2, 0.3, 0.5]), r.choice([80, 90, 100]), r.choice([0.2, 0.4, 0.5, 1]), r.choice([10, 20, 25]); Tf = (m1 * T1 + m2 * T2) / (m1 + m2)
    return num(f"{m1} kg of water at {T1} °C is mixed with {m2} kg of water at {T2} °C. Final temperature (°C):", Tf, [(T1 + T2) / 2, (m1 * T2 + m2 * T1) / (m1 + m2), Tf + 5], None, f"\\(T_f=\\dfrac{{m_1T_1+m_2T_2}}{{m_1+m_2}}=\\){A(Tf)} °C.")
@tpl(9)
def t_cond(r):
    k, A_, L_, dT = r.choice([(0.8, "brick"), (0.04, "fiberglass"), (205, "aluminum")]), r.choice([1, 2, 10]), r.choice([0.01, 0.05, 0.1, 0.2]), r.choice([10, 20, 30])
    H = k[0] * A_ * dT / L_
    return num(f"Heat flow (W) through a {k[1]} slab (k = {k[0]} W/m·K), area {A_} m², thickness {L_} m, with a {dT} K difference:", H, [k[0] * A_ * dT * L_, k[0] * dT / L_, H / A_ / 2 + 1], None, f"\\(H=kA\\Delta T/L=\\){A(H)} W.")
@tpl(9)
def t_ftoc(r):
    tc = r.choice([-40, -10, 0, 25, 37, 100, 150]); tf = 9 / 5 * tc + 32
    return num(f"{tc} °C in °F is", tf, [5 / 9 * (tc - 32), 9 / 5 * tc, tc + 32], None, f"\\(T_F=\\tfrac95T_C+32=\\){A(tf)} °F.")
@tpl(9)
def t_expand(r):
    L_, a, dT = r.choice([10, 50, 100, 500]), r.choice([(12e-6, "steel"), (23e-6, "aluminum"), (17e-6, "copper")]), r.choice([20, 30, 40, 50]); dL = a[0] * L_ * dT
    return num(f"A {L_} m {a[1]} rail (α = {sig(a[0] * 1e6)}×10⁻⁶ /K) warms by {dT} K. It lengthens by", dL, [3 * dL, a[0] * dT, dL / 2], "m", f"\\(\\Delta L=\\alpha L\\Delta T=\\){A(dL * 1e3)} mm.")
@tpl(9)
def t_melt(r):
    m = r.choice([0.1, 0.5, 1, 2]); Q = m * (334e3 + 4186 * 100)
    return num(f"Heat to turn {m} kg of ice at 0 °C into water at 100 °C:", Q, [m * 334e3, m * 4186 * 100, m * (334e3 + 2256e3)], "J", f"\\(Q=mL_f+mc(100)=\\){A(Q / 1e3)} kJ.")

# ═══ M10 Electrostatics & electricity ═══
M[10] = dict(title="Electrostatics and electricity", short="Electrostatics, electricity", ref="Young & Freedman Ch. 21–26",
  goals=["Use Coulomb's law and the electric field of point charges.", "Relate potential, energy and work.", "Compute capacitance, current, resistance and power."],
  lesson=r"""
<p>Coulomb: \(F=k\dfrac{q_1q_2}{r^2}\), \(k=8.99\times10^9\,\mathrm{N\,m^2/C^2}\). Field \(E=kq/r^2\) (N/C). Potential \(V=kq/r\); energy \(U=qV\); \(W=q\Delta V\). Uniform field: \(E=V/d\).</p>
<p>Capacitor \(C=Q/V\), parallel plate \(C=\varepsilon_0A/d\), energy \(\tfrac12CV^2\). Current \(I=Q/t\); \(R=\rho L/A\); \(V=IR\); \(P=VI\). 1 eV = \(1.602\times10^{-19}\) J.</p>
""" + box("example", "Worked example", r"""<p>Two 2 µC charges 0.3 m apart: \(F=8.99\times10^9\frac{(2\times10^{-6})^2}{0.09}=\)<span class="ans">0.3996 N</span>. An electron through 100 V gains 100 eV.</p>"""),
  formulas=fgrid([("Coulomb", r"F=k\frac{q_1q_2}{r^2}"), ("Field", r"E=\frac{kq}{r^2}"), ("Potential", r"V=\frac{kq}{r}"), ("Uniform field", r"E=\frac Vd"), ("Capacitor", r"C=\frac{\varepsilon_0A}{d}"), ("Ohm", r"V=IR,\ P=VI")]))
C[10] = [
 (r"Like charges", ["repel", "attract", "do not interact", "neutralize"], r"Coulomb."),
 (r"Doubling the distance between two charges makes the force", ["one fourth", "one half", "double", "four times"], r"Inverse square."),
 (r"Electric field lines point", ["away from positive charges", "toward positive charges", "in circles", "along equipotentials"], r"Convention."),
 (r"Inside a conductor in electrostatic equilibrium, the field is", ["zero", "maximum", "radial", "uniform nonzero"], r"Charges rearrange."),
 (r"The unit of electric field is", ["N/C or V/m", "C/N", "J/C", "Ω"], r"Equivalent."),
 (r"One electron-volt equals", [r"\(1.602\times10^{-19}\) J", r"\(1.602\times10^{19}\) J", "1 J", r"\(9.11\times10^{-31}\) J"], r"e × 1 V."),
 (r"Equipotential surfaces are", ["perpendicular to field lines", "parallel to field lines", "always spheres", "where E = 0"], r"No work along them."),
 (r"A capacitor stores energy in its", ["electric field", "magnetic field", "plates' mass", "current"], r"\(\tfrac12CV^2\)."),
 (r"The charge of an electron is", [r"\(-1.602\times10^{-19}\) C", r"\(+1.602\times10^{-19}\) C", r"\(9.11\times10^{-31}\) C", "−1 C"], r"Elementary charge."),
 (r"Coulomb's constant k is about", [r"\(8.99\times10^9\)", r"\(6.67\times10^{-11}\)", r"\(8.85\times10^{-12}\)", r"\(3\times10^8\)"], r"\(1/4\pi\varepsilon_0\)."),
 (r"Work done moving a charge along an equipotential is", ["zero", "qV", "maximum", "negative"], r"\(\Delta V=0\)."),
 (r"Current is the rate of flow of", ["charge", "voltage", "resistance", "energy only"], r"\(I=dQ/dt\)."),
]
k_ = 8.99e9
@tpl(10)
def t_coul(r):
    q1, q2, d = r.choice([1, 2, 3, 5]) * 1e-6, r.choice([2, 4, 5, 6]) * 1e-6, r.choice([0.1, 0.2, 0.3, 0.5]); F = k_ * q1 * q2 / d ** 2
    return num(f"Two charges of {sig(q1 * 1e6)} µC and {sig(q2 * 1e6)} µC are {d} m apart. The force between them is", F, [k_ * q1 * q2 / d, F * 4, F / 2], "N", f"\\(F=kq_1q_2/r^2=\\){A(F)} N.")
@tpl(10)
def t_efield(r):
    q, d = r.choice([1, 2, 5, 10]) * 1e-9, r.choice([0.1, 0.2, 0.5, 1]); E = k_ * q / d ** 2
    return num(f"The electric field {d} m from a {sig(q * 1e9)} nC point charge is", E, [k_ * q / d, E * 2, k_ * q * d], "N/C", f"\\(E=kq/r^2=\\){A(E)} N/C.")
@tpl(10)
def t_pot(r):
    q, d = r.choice([1, 2, 5]) * 1e-9, r.choice([0.1, 0.3, 0.5]); V = k_ * q / d
    return num(f"The potential {d} m from a {sig(q * 1e9)} nC charge is", V, [k_ * q / d ** 2, V / 2, V * d], "V", f"\\(V=kq/r=\\){A(V)} V.")
@tpl(10)
def t_unif(r):
    V, d = r.choice([12, 100, 500, 1000]), r.choice([0.001, 0.005, 0.01, 0.02]); E = V / d
    return num(f"Parallel plates {sig(d * 1000)} mm apart have {V} V across them. The field is", E, [V * d, V / d / 1000, d / V], "V/m", f"\\(E=V/d=\\){A(E)} V/m.")
@tpl(10)
def t_eV(r):
    V = r.choice([50, 100, 500, 1000, 2000]); m_e = 9.11e-31; v = math.sqrt(2 * 1.602e-19 * V / m_e)
    return num(f"An electron accelerated from rest through {V} V reaches a speed of", v, [2 * 1.602e-19 * V / m_e, math.sqrt(1.602e-19 * V / m_e), v / 10], "m/s", f"\\(eV=\\tfrac12mv^2\\Rightarrow v=\\sqrt{{2eV/m}}=\\){A(v)} m/s.")
@tpl(10)
def t_cap(r):
    A_, d = r.choice([0.01, 0.02, 0.05, 0.1]), r.choice([0.5, 1, 2]) * 1e-3; C_ = 8.854e-12 * A_ / d
    return num(f"A parallel-plate capacitor has plates of {A_} m² separated by {sig(d * 1000)} mm (air). Its capacitance is", C_, [8.854e-12 * d / A_, C_ * 1000, 8.854e-12 * A_], "F", f"\\(C=\\varepsilon_0A/d=\\){A(C_ * 1e12)} pF.")

# ═══ M11 Magnetism ═══
M[11] = dict(title="Magnetism", short="Magnetism", ref="Young & Freedman Ch. 27–29",
  goals=["Compute force on charges and currents in magnetic fields.", "Find B of a wire, loop and solenoid.", "Apply Faraday's and Lenz's laws."],
  lesson=r"""
<p>Force on a charge \(F=qvB\sin\theta\); on a wire \(F=ILB\sin\theta\). Circular orbit radius \(r=\dfrac{mv}{qB}\).</p>
<p>Long wire \(B=\dfrac{\mu_0I}{2\pi r}\); loop center \(B=\dfrac{\mu_0I}{2R}\); solenoid \(B=\mu_0nI\), \(\mu_0=4\pi\times10^{-7}\). Parallel wires attract if currents are in the same direction: \(F/L=\dfrac{\mu_0I_1I_2}{2\pi d}\).</p>
<p>Faraday: \(\varepsilon=-N\dfrac{\Delta\Phi}{\Delta t}\), \(\Phi=BA\cos\theta\). Moving rod: \(\varepsilon=BLv\). Lenz: the induced current opposes the change in flux.</p>
""" + box("example", "Worked example", r"""<p>B 5 cm from a wire carrying 10 A: \(\frac{4\pi\times10^{-7}(10)}{2\pi(0.05)}=\)<span class="ans">40 µT</span>.</p>"""),
  formulas=fgrid([("Charge", r"F=qvB\sin\theta"), ("Wire", r"F=ILB\sin\theta"), ("Orbit", r"r=\frac{mv}{qB}"), ("Long wire", r"B=\frac{\mu_0I}{2\pi r}"), ("Solenoid", r"B=\mu_0nI"), ("Faraday", r"\varepsilon=-N\frac{\Delta\Phi}{\Delta t}"), ("Rod", r"\varepsilon=BLv")]))
C[11] = [
 (r"A magnetic field does no work on a moving charge because the force is", ["perpendicular to the velocity", "parallel to the velocity", "zero", "constant"], r"Changes direction only."),
 (r"The SI unit of magnetic field is the", ["tesla", "weber", "henry", "gauss"], r"1 T = 10⁴ G."),
 (r"Two parallel wires with currents in the same direction", ["attract", "repel", "do not interact", "rotate"], r"Standard result."),
 (r"Lenz's law says the induced current", ["opposes the change in flux", "aids the change", "is always clockwise", "is zero"], r"Energy conservation."),
 (r"The unit of magnetic flux is the", ["weber", "tesla", "henry", "farad"], r"T·m²."),
 (r"A charge moving parallel to B experiences", ["no magnetic force", "maximum force", "a force along B", "a force opposite B"], r"\(\sin0\)."),
 (r"The field inside a long ideal solenoid is", ["uniform and along the axis", "zero", "radial", "circular"], r"\(\mu_0nI\)."),
 (r"The field around a long straight wire forms", ["concentric circles", "radial lines", "straight lines parallel to the wire", "spirals"], r"Right-hand rule."),
 (r"\(\mu_0\) equals", [r"\(4\pi\times10^{-7}\) T·m/A", r"\(8.85\times10^{-12}\)", r"\(9\times10^9\)", r"\(1.26\times10^{-4}\)"], r"Permeability of free space."),
 (r"An emf is induced in a loop when", ["the magnetic flux through it changes", "it is in a strong steady field", "current is steady", "it is made of iron"], r"Faraday."),
 (r"The radius of a charged particle's circular path in a field increases with", ["its momentum", "the field strength", "its charge", "nothing"], r"\(r=mv/qB\)."),
 (r"A transformer works because of", ["mutual induction", "self-capacitance", "electrostatics", "the Hall effect"], r"Changing flux links coils."),
]
mu0 = 4 * math.pi * 1e-7
@tpl(11)
def t_bwire(r):
    I, d = r.choice([2, 5, 10, 20, 50]), r.choice([0.01, 0.02, 0.05, 0.1]); B = mu0 * I / (2 * math.pi * d)
    return num(f"The magnetic field {sig(d * 100)} cm from a long wire carrying {I} A is", B, [mu0 * I / (2 * d), mu0 * I / d, B * 2 * math.pi], "T", f"\\(B=\\mu_0I/2\\pi r=\\){A(B * 1e6)} µT.")
@tpl(11)
def t_sol(r):
    n, I = r.choice([500, 1000, 2000, 5000]), r.choice([0.5, 1, 2, 5]); B = mu0 * n * I
    return num(f"A solenoid with {n} turns per meter carries {I} A. The field inside is", B, [mu0 * I / n, B / (2 * math.pi), mu0 * n * I * 2], "T", f"\\(B=\\mu_0nI=\\){A(B * 1e3)} mT.")
@tpl(11)
def t_fwire(r):
    I, L_, B, th = r.choice([2, 5, 10]), r.choice([0.2, 0.5, 1]), r.choice([0.1, 0.2, 0.5]), r.choice([30, 60, 90]); F = I * L_ * B * math.sin(rad(th))
    return num(f"A {L_} m wire carrying {I} A sits at {th}° to a {B} T field. The force on it is", F, [I * L_ * B, I * L_ * B * math.cos(rad(th)) if th != 90 else F / 2, I * B / L_], "N", f"\\(F=ILB\\sin\\theta=\\){A(F)} N.")
@tpl(11)
def t_orbit(r):
    v, B = r.choice([1e5, 5e5, 1e6, 2e6]), r.choice([0.01, 0.05, 0.1, 0.5]); m, q = 1.67e-27, 1.602e-19; R_ = m * v / (q * B)
    return num(f"A proton (m = 1.67×10⁻²⁷ kg) moves at {sig(v)} m/s perpendicular to a {B} T field. Orbit radius:", R_, [q * B / (m * v), m * v * q * B * 1e46, R_ * 2], "m", f"\\(r=mv/qB=\\){A(R_)} m.")
@tpl(11)
def t_faraday(r):
    N, B1, B2, A_, t_ = r.choice([50, 100, 200]), 0, r.choice([0.1, 0.2, 0.5]), r.choice([0.01, 0.02, 0.05]), r.choice([0.05, 0.1, 0.2]); e = N * (B2 - B1) * A_ / t_
    return num(f"A {N}-turn coil of area {A_} m² has its field raised from 0 to {B2} T in {t_} s. The average emf is", e, [(B2 - B1) * A_ / t_, N * B2 * A_, e / N * 10], "V", f"\\(\\varepsilon=N\\Delta\\Phi/\\Delta t=\\){A(e)} V.")
@tpl(11)
def t_rod(r):
    B, L_, v = r.choice([0.2, 0.5, 1]), r.choice([0.2, 0.5, 1]), r.choice([2, 5, 10]); e = B * L_ * v
    return num(f"A {L_} m rod moves at {v} m/s perpendicular to a {B} T field. The motional emf is", e, [B * v / L_, B * L_ / v, e * 2], "V", f"\\(\\varepsilon=BLv=\\){A(e)} V.")

# ═══ M12 Optics ═══
M[12] = dict(title="Optics", short="Optics", ref="Young & Freedman Ch. 33–36",
  goals=["Apply the laws of reflection and refraction; total internal reflection.", "Use the mirror/lens equation and magnification.", "Solve double-slit interference."],
  lesson=r"""
<p>Reflection: \(\theta_i=\theta_r\). Snell: \(n_1\sin\theta_1=n_2\sin\theta_2\), \(n=c/v\). Critical angle \(\sin\theta_c=n_2/n_1\) (\(n_1>n_2\)).</p>
<p>Mirrors and lenses: \(\dfrac1f=\dfrac1{d_o}+\dfrac1{d_i}\), \(m=-\dfrac{d_i}{d_o}\). Mirror \(f=R/2\). Lens power \(P=1/f\) (diopters, f in m). Signs: real image \(d_i>0\); converging \(f>0\).</p>
<p>Double slit: bright fringes \(d\sin\theta=m\lambda\); fringe spacing \(\Delta y=\dfrac{\lambda L}{d}\).</p>
""" + box("example", "Worked example", r"""<p>Object 30 cm from a 10 cm converging lens: \(\frac1{d_i}=\frac1{10}-\frac1{30}\Rightarrow d_i=\)<span class="ans">15 cm</span>, \(m=-0.5\) (real, inverted, half size).</p>"""),
  formulas=fgrid([("Snell", r"n_1\sin\theta_1=n_2\sin\theta_2"), ("Critical angle", r"\sin\theta_c=\frac{n_2}{n_1}"), ("Thin lens / mirror", r"\frac1f=\frac1{d_o}+\frac1{d_i}"),
                  ("Magnification", r"m=-\frac{d_i}{d_o}"), ("Mirror", r"f=R/2"), ("Double slit", r"\Delta y=\frac{\lambda L}{d}")]))
C[12] = [
 (r"Light bends toward the normal when entering a medium of", ["higher index", "lower index", "the same index", "zero index"], r"Snell."),
 (r"Total internal reflection requires light going from", ["higher to lower index above the critical angle", "lower to higher index", "any medium at normal incidence", "air to glass"], r"Condition."),
 (r"The focal length of a spherical mirror is", ["half its radius of curvature", "equal to its radius", "twice its radius", "its diameter"], r"\(f=R/2\)."),
 (r"A plane mirror forms an image that is", ["virtual and upright, same size", "real and inverted", "magnified", "real and upright"], r"Standard."),
 (r"A convex mirror always forms", ["virtual, upright, reduced images", "real images", "inverted images", "magnified images"], r"Diverging."),
 (r"An object at the focal point of a converging lens forms an image", ["at infinity", "at 2f", "at f on the same side", "at the lens"], r"Parallel rays."),
 (r"The power of a lens of focal length 0.5 m is", ["2 diopters", "0.5 diopters", "5 diopters", "50 diopters"], r"\(1/f\)."),
 (r"The speed of light in glass (n = 1.5) is about", [r"\(2\times10^8\) m/s", r"\(3\times10^8\) m/s", r"\(4.5\times10^8\) m/s", r"\(1.5\times10^8\) m/s"], r"\(c/n\)."),
 (r"In double-slit interference, increasing the slit separation makes the fringes", ["closer together", "farther apart", "brighter only", "disappear"], r"\(\lambda L/d\)."),
 (r"Dispersion of white light in a prism happens because", ["the index depends on wavelength", "light slows uniformly", "of reflection", "of diffraction only"], r"Different n per color."),
 (r"A real image formed by a single lens is", ["inverted", "upright", "always magnified", "always reduced"], r"Negative m."),
 (r"Myopia (nearsightedness) is corrected with a", ["diverging lens", "converging lens", "prism", "plane mirror"], r"Push the image back."),
]
@tpl(12)
def t_snell(r):
    n1, n2, th = r.choice([(1.0, 1.5), (1.0, 1.33), (1.33, 1.5), (1.5, 1.0)]) + (r.choice([20, 30, 40]),)
    s2 = n1 * math.sin(rad(th)) / n2
    if s2 >= 1: th = 20; s2 = n1 * math.sin(rad(th)) / n2
    th2 = deg(math.asin(s2))
    return num(f"Light passes from n = {n1} to n = {n2} at {th}° incidence. The refraction angle (°) is", th2, [th * n1 / n2, deg(math.asin(min(.99, n2 * math.sin(rad(th)) / n1 / 1.0))) if n2 * math.sin(rad(th)) / n1 < 1 else th + 5, 90 - th2], None,
               f"\\({n1}\\sin{th}^\\circ={n2}\\sin\\theta_2\\Rightarrow\\theta_2=\\){A(th2)}°.")
@tpl(12)
def t_crit(r):
    n1, n2 = r.choice([(1.5, 1.0), (1.33, 1.0), (2.42, 1.0), (1.5, 1.33)]); tc = deg(math.asin(n2 / n1))
    return num(f"The critical angle (°) for light going from n = {n1} into n = {n2} is", tc, [90 - tc, deg(math.atan(n2 / n1)), tc / 2], None, f"\\(\\sin\\theta_c=n_2/n_1\\Rightarrow\\theta_c=\\){A(tc)}°.")
@tpl(12)
def t_lens(r):
    f, do = r.choice([10, 15, 20]), r.choice([25, 30, 40, 60]); di = 1 / (1 / f - 1 / do)
    return num(f"An object is {do} cm from a converging lens of focal length {f} cm. The image distance (cm) is", di, [1 / (1 / f + 1 / do), do - f, f * do / (do + f) * 2], None, f"\\(\\tfrac1{{d_i}}=\\tfrac1f-\\tfrac1{{d_o}}\\Rightarrow d_i=\\){A(di)} cm.")
@tpl(12)
def t_mag(r):
    f, do = r.choice([10, 15, 20]), r.choice([25, 30, 40, 60]); di = 1 / (1 / f - 1 / do); mg = -di / do
    return num(f"An object is {do} cm from a converging lens of focal length {f} cm. The magnification is", mg, [-mg, do / di, mg * 2], None, f"\\(d_i={sig(di)}\\) cm; \\(m=-d_i/d_o=\\){A(mg)}.")
@tpl(12)
def t_slit(r):
    lam, d, L_ = r.choice([450, 500, 600, 633]) * 1e-9, r.choice([0.1, 0.2, 0.5]) * 1e-3, r.choice([1, 1.5, 2]); dy = lam * L_ / d
    return num(f"Light of {sig(lam * 1e9)} nm passes through slits {sig(d * 1e3)} mm apart onto a screen {L_} m away. Fringe spacing:", dy, [lam * d / L_, dy * 2, lam / d], "m", f"\\(\\Delta y=\\lambda L/d=\\){A(dy * 1e3)} mm.")
@tpl(12)
def t_mirror(r):
    R_, do = r.choice([20, 30, 40]), r.choice([30, 40, 60, 100]); f = R_ / 2; di = 1 / (1 / f - 1 / do)
    return num(f"An object is {do} cm in front of a concave mirror of radius {R_} cm. Image distance (cm):", di, [1 / (1 / R_ - 1 / do) if do != R_ else di * 2, do - f, f], None, f"\\(f=R/2={sig(f)}\\); \\(d_i=\\){A(di)} cm.")


if __name__ == "__main__":
    from phys1_lessons import L as LESSONS
    for n, h in LESSONS.items(): M[n]["lesson"] = h
    from common import add_figs
    add_figs("phys1", M, T)
    assemble("phys1", "PHYS 106", "Physics for Engineers", "Young & Freedman; Serway & Jewett", M, C, T, seed=106, prefix="PH1", fin_comp=6,
             blurb="kinematics, Newton's laws, energy, momentum, rotation, equilibrium, waves and sound, fluids, heat, electricity, magnetism and optics")
