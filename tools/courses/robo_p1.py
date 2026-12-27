from robo_core import *

c.module(1, "Robot types, anatomy and specifications", "Robot types", "Open robotics notes; ISO 8373 vocabulary", r"""
Name the parts of a robot and count its degrees of freedom
Choose a robot type for a job
Read payload, reach, repeatability and speed in a data sheet
Compute load, inertia and cycle time
""", r"""
Degrees of freedom of a serial arm :: DOF=\text{number of driven joints}
Grübler formula (planar) :: M=3(L-1)-2J_1
Payload with the tool :: m_{load}=m_{part}+m_{gripper}
Torque of a load on a joint :: \tau=m\,g\,r
Moment of inertia of a point mass :: J=m\,r^2
Moment of inertia of a rod at its end :: J=\frac{m\,L^2}{3}
Cycle time :: t_{cycle}=t_{pick}+t_{move}+t_{place}+t_{return}
Parts in an hour :: n=\frac{3600}{t_{cycle}}\times A
Friction grip force :: F=\frac{m(g+a)\,S}{\mu\,n}
Reach of a two-link arm :: |L_1-L_2|\le r\le L_1+L_2
""", r"""
# 1.1 What is a robot?
A robot **senses, decides and moves**. An industrial robot is a programmable arm with three or more axes.
!anatomy | Parts of an industrial robot. | 480
| Part | Job
| Base, links, joints | the body
| **End effector** | the tool: gripper, welding torch, screwdriver
| Actuators | motors with gears
| Sensors | encoders, force, camera
| Controller | computes the motion
| Teach pendant | the operator's panel, with an enable switch
Joints are **revolute** (R, turning) or **prismatic** (P, sliding).

# 1.2 Degrees of freedom
A body in space has 6: three for the position, three for the direction.
@Degrees of freedom of a serial arm
@Grübler formula (planar)
where: L = number of links, with the fixed one ; J_1 = number of joints with one degree of freedom
A four-bar linkage has L = 4 and J₁ = 4, so M = 1: one motor is enough.
With fewer than 6 axes, some directions of the tool are not possible. With 7 or more, the arm can move its elbow while the tool stays (**redundant**).

# 1.3 Types
| Type | Joints | Good for
| **Articulated** (6 axes) | RRRRRR | welding, handling, painting
| **SCARA** | RRPR | fast assembly from above
| **Cartesian, gantry** | PPP | large areas, 3D printers, CNC
| **Delta** | parallel | very fast picking of light parts
| **Cobot** | articulated, with force limits | work beside people
| **Mobile robot** (AGV, AMR) | wheels | transport
| **Drone** | rotors | inspection
!types | Work spaces of four robot types. | 540

# 1.4 The data sheet
| Word | Meaning | Typical, 6 kg robot
| Payload | mass at the flange, **with** the gripper | 6 kg
| Reach | from the center of the base to the wrist | 0.9 m
| **Repeatability** | how near it comes to the same point again | ±0.02 mm
| **Accuracy** | how near it comes to a computed point | 0.2 to 1 mm
| Speed | of each axis | 200 to 400°/s
Taught points need repeatability. Points from a camera or CAD need accuracy: then **calibrate** the robot.
@Reach of a two-link arm

# 1.5 Loads
@Payload with the tool
@Torque of a load on a joint
@Moment of inertia of a point mass
@Moment of inertia of a rod at its end
ex: 2 kg part, 1.5 kg gripper, 0.15 m in front of the flange
$ m&=3.5\ \mathrm{kg}
$ \tau&=3.5(9.81)(0.15)=5.15\ \mathrm{N\,m}
ans: compare both numbers with the wrist limits of the data sheet
Force of a two-finger gripper, when friction holds the part:
@Friction grip force
where: a = acceleration ; S = safety factor, 2 to 4 ; \mu = friction coefficient ; n = number of contact faces
| Gripper | Good for
| Two fingers | solid parts with parallel faces
| Vacuum cup | flat, closed faces: glass, boxes
| Magnet | steel sheets
| Soft gripper | fruit, bags

# 1.6 Does it pay?
@Cycle time
@Parts in an hour
where: A = availability as a decimal

tip: Do it like this
- Payload = part + gripper + cables, and look at the diagram of the center of mass.
- Choose the reach with 10 to 20% reserve.
- Ask: is the position known, or do I need a camera?

trap:
- Repeatability read as accuracy.
- A 5 kg part for a "5 kg robot".
- Vacuum on a porous or oily surface.
""", r"""
A robot has a payload of 5 kg. The gripper has 1.8 kg. What may the part weigh? :: 3.2 kg :: 5 kg :: 6.8 kg :: 1.8 kg :: The gripper counts.
You must pick 150 light candies a minute from a belt. Which robot? :: Delta :: Gantry :: Large 6-axis arm :: Mobile robot :: Fast, light parts from above.
You must weld a car body from many directions. Which robot? :: 6-axis articulated :: SCARA :: Cartesian with 3 axes :: Delta :: Free direction of the tool.
You must put screws in from above, very fast and with good precision. Which robot? :: SCARA :: AGV :: 7-axis arm :: Drone :: Stiff in the vertical direction.
You must print a part of 2 m × 1 m × 1 m. Which type? :: Cartesian (gantry) :: Delta for candies :: SCARA :: Cobot with 0.5 m reach :: Large box as work space.
The robot always comes back to the taught point within 0.02 mm, but it misses a point from CAD by 0.7 mm. What does this show? :: Good repeatability, worse accuracy :: Good accuracy, bad repeatability :: A broken encoder :: Wrong payload :: Calibrate for computed points.
How many degrees of freedom does a free body in space have? :: 6 :: 3 :: 4 :: 7 :: Position and direction.
What can a 7-axis arm do that a 6-axis arm cannot? :: Move the elbow while the tool stays still :: Lift without a motor :: Reach every point on earth :: Work without a controller :: Redundant.
A robot with 4 axes (x, y, z, rotation about z) must put a peg into an inclined hole. What is the problem? :: It cannot tilt the tool :: It is too slow :: It has too many axes :: It cannot turn :: Missing directions.
Which joint slides? :: Prismatic :: Revolute :: Spherical :: Fixed :: P.
Which gripper do you use for a large glass plate? :: Vacuum cups :: Magnet :: Two steel fingers :: Hook :: Flat, closed face.
Which gripper do you use for ripe tomatoes? :: Soft gripper :: Magnet :: Two hard fingers with 200 N :: Vacuum with 1 bar on the stem :: Small pressure, shape changes.
The vacuum gripper loses cardboard boxes in fast moves. What helps first? :: Less acceleration or more cups :: A stronger magnet :: A longer arm :: A larger camera :: Holding force against inertia.
What does the switch on the back of a teach pendant do? :: The robot moves only while it is held in the middle position :: It calls the office :: It saves the program :: It opens the gripper :: Enabling device with three positions.
What is a cobot? :: A robot that can work near people, with limited force and speed :: Two robots with one motor :: A robot without a controller :: A robot for water :: Still needs a risk assessment.
What is the end effector? :: The tool at the end of the arm :: The base :: The last encoder :: The emergency stop :: Gripper, torch.
Which mechanism has one degree of freedom? :: A four-bar linkage :: A free body in the plane :: Three links in a row with free joints :: A ball on a table :: M = 3·3 − 2·4 = 1.
A robot reaches a point, but only with one direction of the tool. This point is :: at the border of the work space :: in the middle :: not in the reach :: always a singular base :: Reachable, but not dexterous.
Which robot moves goods between halls by itself and drives around obstacles? :: AMR :: SCARA :: Delta :: Gantry :: Autonomous mobile robot.
What is the difference between an AGV and an AMR? :: The AGV follows a fixed line, the AMR plans its own way :: The AMR has no wheels :: The AGV flies :: None :: Fixed or free path.
Why is the inertia of the load important, not only its mass? :: A long part needs much more torque to turn :: Mass has no unit :: Inertia is always 1 :: For the color of the part :: J = m·r².
A robot cell makes 300 parts in an hour, and the need is 280 with 90% availability. Is it enough? :: No, 270 parts :: Yes, 300 parts :: Yes, 330 parts :: No, 30 parts :: 300 · 0.9.
Which data do you give a robot seller first? :: Part, mass with gripper, reach, cycle time and place :: The color :: The name of the operator :: The price of the part only :: Needs first.
""")
@c.t(1)
def grp(r): m, a, S_, mu = r.choice([.5, 1, 2, 3, 5]), r.choice([0, 5, 10, 20]), r.choice([2, 3]), r.choice([.2, .3, .5]); v = m * (9.81 + a) * S_ / (mu * 2); return N(r"A two-finger gripper lifts a ‹m› kg part by friction. The upward acceleration is ‹a› m/s², μ = ‹mu›, and the safety factor is ‹S_›. Find the force of each finger.", v, [v * 2, m * (9.81 + a) * S_ / 2, m * 9.81 * mu * S_, v / S_], "N", r"\(\frac{‹m›(9.81+‹a›)(‹S_›)}{‹mu›(2)}\) N. The answer is ‹ANS›.")
@c.t(1)
def tql(r): m1, m2, x = r.choice([1, 2, 3, 5, 8]), r.choice([.8, 1.2, 1.5, 2.5]), r.choice([80, 100, 150, 200, 250]); v = (m1 + m2) * 9.81 * x / 1000; return N(r"A ‹m1› kg part and a ‹m2› kg gripper have their common center ‹x› mm in front of the wrist axis. Find the static torque.", v, [m1 * 9.81 * x / 1000, (m1 + m2) * x / 1000, v * 1000 / 9.81 / 10, v * 2], r"N\,m", r"\((‹m1›+‹m2›)(9.81)(‹x/1000›)\) N·m. The answer is ‹ANS›.")
@c.t(1)
def cyct(r): A = [r.choice([.3, .5, .8]), r.choice([.8, 1, 1.4]), r.choice([.4, .6]), r.choice([.8, 1, 1.2])]; a = r.choice([85, 90, 95]); t = sum(A); return N(r"A robot needs ‹A[0]› s to pick, ‹A[1]› s to move, ‹A[2]› s to place and ‹A[3]› s to return. The availability is ‹a›%. How many parts does it make in one hour?", 3600 / t * a / 100, [3600 / t, 3600 / (t - A[3]) * a / 100, 60 / t * a / 100, 3600 * t * a / 100], "", r"\(\frac{3600}{‹t›}(‹a/100›)\). The answer is ‹ANS›.")
@c.t(1)
def grb(r): L_, J = r.choice([(4, 4), (5, 5), (6, 7), (3, 2), (4, 3), (6, 6), (8, 10)]); v = 3 * (L_ - 1) - 2 * J; return I(r"A planar mechanism has ‹L_› links (with the fixed one) and ‹J› joints with one degree of freedom. How many degrees of freedom does it have?", v, [3 * L_ - 2 * J, L_ - 1, J, v + 2], "", r"\(3(‹L_›-1)-2(‹J›)\). The answer is ‹ANS›.")
@c.t(1)
def inr(r): k = r.random() < .5; m, x = r.choice([1, 2, 4, 5, 8]), r.choice([.2, .3, .4, .5, .6]); v = m * x * x / (3 if k else 1); return N(r"‹f'A uniform rod has {m} kg and a length of {x} m. Find its moment of inertia about one end.' if k else f'A small {m} kg part is {x} m from the axis. Find its moment of inertia.'›", v, [m * x * x / (1 if k else 3), m * x, m * x * x / 12, m * x * x / 2], r"kg\,m^2", r"\(‹r'\frac{'+str(m)+'('+str(x)+')^2}{3}' if k else str(m)+'('+str(x)+')^2'›\) kg·m². The answer is ‹ANS›.")
@c.t(1)
def rch2(r):
    a, b = r.choice([(300, 200), (400, 300), (250, 250), (500, 350), (350, 200)]); lo, hi = abs(a - b), a + b; g = r.randint(lo + 20, hi - 20); W = [hi + r.randint(10, 60), hi + r.randint(70, 150), lo - r.randint(10, 40) if lo > 60 else hi + 200]; f = lambda x: f"{x} mm"; return Mc(r"A planar arm has two links of ‹a› mm and ‹b› mm. Which distance from the base can it reach?", [f(g), *map(f, W)], r"The distance must be between \(|‹a›-‹b›|=‹lo›\) and \(‹a›+‹b›=‹hi›\) mm.")
@c.t(1)
def payl(r): P_, g, x = r.choice([3, 5, 6, 10, 12, 16, 20]), r.choice([.8, 1.1, 1.5, 2.2]), r.choice([.2, .3, .5]); v = P_ - g - x; return N(r"A robot has a payload of ‹P_› kg. The gripper has ‹g› kg, and the cables and the camera have ‹x› kg. How heavy may the part be?", v, [P_ - g, P_, P_ + g + x, v / 2], "kg", r"\(‹P_›-‹g›-‹x›\) kg. The answer is ‹ANS›.")
c.cases(1, "Which robot or tool do you choose: {}?", {"Delta robot": "put 120 chocolates a minute into boxes", "6-axis robot": "paint the inside of a car door", "SCARA robot": "place chips on a board from above, 0.4 s each", "Gantry robot": "move 200 kg pallets over an area of 10 × 6 m", "Mobile robot (AMR)": "bring medicine from the store to hospital rooms", "Vacuum gripper": "pick smooth cardboard boxes"}, "Choose: {k}.")

c.module(2, "Coordinate frames and transformations", "Frames", "Open robotics notes", r"""
Write rotation matrices and homogeneous transforms
Move a point from the camera frame to the robot frame
Combine and invert transforms
Use Euler angles, axis-angle and quaternions with care
""", r"""
Rotation in the plane :: R(\theta)=\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}
Point in another frame :: {}^A p={}^A_B R\,{}^B p+{}^A t_B
Homogeneous transform :: T=\begin{bmatrix}R&t\\0&1\end{bmatrix}
Chain of frames :: {}^A_C T={}^A_B T\,{}^B_C T
Inverse transform :: T^{-1}=\begin{bmatrix}R^T&-R^Tt\\0&1\end{bmatrix}
Property of a rotation matrix :: R^TR=I,\qquad \det R=1
Angle of a rotation matrix :: \theta=\cos^{-1}\frac{\operatorname{tr}R-1}{2}
Quaternion from axis and angle :: q=\left(\cos\tfrac\theta2,\ \mathbf u\sin\tfrac\theta2\right)
Direction of a point :: \theta=\operatorname{atan2}(y,x)
""", r"""
# 2.1 Why frames?
The camera sees a part at (120, 40). The robot needs the place in **its own** coordinates. Every object gets a frame: an origin and three axes.
!frames | The same point in two frames. | 460
| Frame | Where
| World | corner of the cell
| Base | foot of the robot
| Flange, **TCP** | end of the arm, tip of the tool
| Camera | lens
| Work object | corner of the part or table
Right-hand rule: x = thumb, y = index finger, z = middle finger. Positive turning is counterclockwise when the axis points at you.

# 2.2 Rotation
@Rotation in the plane
Turning the vector (1, 0) by 90° gives (0, 1). The columns of R are the axes of the new frame, seen from the old one.
@Property of a rotation matrix
So the inverse is only the transpose. If det R = −1, you have a mirror: a sign error.
@Angle of a rotation matrix

# 2.3 Rotation and shift
@Point in another frame
where: {}^A t_B = origin of B, written in A
ex: camera at (500, 200), turned by 90°. It sees a part at (120, 40)
$ x&=500+0(120)-1(40)=460
$ y&=200+1(120)+0(40)=320
ans: the robot goes to (460, 320)
@Homogeneous transform
With a 4 × 4 matrix, rotation and shift are one multiplication.
@Chain of frames
Read it like dominoes: the inner letters must be equal. **The order matters:** first turn, then shift is not the same as first shift, then turn.
@Inverse transform

# 2.4 Direction in space
| Way to write | Numbers | Remark
| Matrix | 9 | clear, but long
| Euler angles, roll-pitch-yaw | 3 | easy to read. **Gimbal lock** at a pitch of ±90°
| Axis and angle | 4 | good for "turn about this axis"
| **Quaternion** | 4 | good for computers. ROS uses it
@Quaternion from axis and angle
where: \mathbf u = unit vector of the axis
ROS writes the order (x, y, z, w), others write (w, x, y, z). Check it. q and −q are the same direction.
**Euler angles have many orders** (XYZ, ZYX, fixed, moving). Look in the manual of each robot maker.

# 2.5 Angles in code
@Direction of a point
Use `atan2(y, x)`, never `atan(y/x)`: it knows the quadrant and works for x = 0. The functions want **radians**. Bring differences of angles into −180° to 180° before you use them.

# 2.6 Calibration
- **TCP calibration:** touch one fixed tip from four directions. The controller computes the tool.
- **Work object:** touch the origin, a point on x and a point on y.
- **Hand-eye calibration:** move the camera to about 15 places and look at a board with a known pattern.

tip: Do it like this
- Draw the frames before you write numbers.
- Test with an easy point: the origin and (1, 0).
- Write the frame in the variable name: `T_base_cam`.

trap:
- Degrees given to `sin()`.
- The inverse forgotten: `T_cam_base` in place of `T_base_cam`.
- Millimeters mixed with meters.
""", r"""
You turn the vector (1, 0) by +90°. What do you get? :: (0, 1) :: (0, −1) :: (−1, 0) :: (1, 1) :: Counterclockwise.
What is the inverse of a rotation matrix? :: Its transpose :: Its negative :: It has none :: Its square :: RᵀR = I.
The determinant of your "rotation" matrix is −1. What is wrong? :: It is a mirror: a sign or an axis is wrong :: Nothing :: The angle is too large :: It needs radians :: det must be +1.
Is "first shift by (1, 0), then turn by 90°" the same as "first turn, then shift"? :: No :: Yes :: Only for 90° :: Only in 3D :: The order matters.
The camera gives a point in its own frame. Which transform do you need for the robot? :: Base from camera :: Camera from base :: Flange from TCP :: World from part :: ᴮᵃˢᵉT꜀ₐₘ · p.
Why use `atan2(y, x)` and not `atan(y/x)`? :: It finds the right quadrant and works for x = 0 :: It is shorter :: It gives degrees :: It needs one argument :: Signs of both.
Your robot turns to a strange angle: you wanted 90° and wrote `sin(90)`. What is wrong? :: The function wants radians :: The motor :: The gear :: The sign of x :: 90 rad.
What happens to roll-pitch-yaw at a pitch of 90°? :: Two axes fall together: gimbal lock :: Nothing :: The robot is off :: The matrix gets 5 rows :: One direction is lost.
How many numbers does a quaternion have? :: 4 :: 3 :: 9 :: 6 :: With length 1.
A quaternion from ROS is (0, 0, 0.7071, 0.7071). Which rotation is it? :: 90° about z :: 45° about z :: 90° about x :: 180° about z :: Order x, y, z, w.
What does TCP mean on a robot? :: Tool center point :: Transmission control protocol only :: Test control panel :: Turn, calibrate, park :: Tip of the tool.
After a crash the gripper is bent, and all points are wrong by 3 mm. What do you do first? :: Calibrate the TCP again (or replace the gripper) :: Teach all points again :: Change the payload :: Turn off the camera :: The tool frame changed.
The table was moved by 10 mm. 200 points were taught in the work object frame. What do you do? :: Measure the work object again :: Teach 200 points :: Move the robot by hand :: Change the TCP :: One frame.
What is hand-eye calibration? :: Finding the transform between camera and robot :: A test for the operator :: The focus of the lens :: The color balance :: Needed for vision.
What do the columns of a rotation matrix show? :: The axes of the new frame in the old frame :: The angles in degrees :: The joint speeds :: The masses :: Unit vectors.
A heading goes from 179° to −179°. How large is the real change? :: 2° :: 358° :: 180° :: −358° :: Normalize the difference.
ᴬT_B · ᴮT_C gives :: ᴬT_C :: ᶜT_A :: ᴮT_A :: nothing :: The inner letters are equal.
Which one is the last row of a homogeneous transform? :: 0 0 0 1 :: 1 1 1 1 :: 0 0 0 0 :: x y z 1 :: Always.
You need the base seen from the camera, and you have `T_base_cam`. What do you compute? :: The inverse :: The square :: The transpose of the whole 4×4 matrix :: The determinant :: T⁻¹.
Which way of writing a direction is the best to blend between two directions? :: Quaternion (slerp) :: Euler angles :: Matrix elements one by one :: Degrees as text :: Smooth, constant speed.
The point (0, 0) of frame B, seen in A, is :: the origin of B in A: the shift t :: always (0, 0) :: the rotation :: the scale :: R·0 + t.
A robot file has the position 0.35, and the robot shows 350. What is different? :: Meters and millimeters :: Degrees and radians :: The TCP :: The payload :: Units.
Which finger is z in the right-hand rule (thumb x, index y)? :: Middle finger :: Ring finger :: Thumb :: Palm :: x × y = z.
""")
@c.t(2)
def rot(r):
    t = r.choice([30, 45, 60, 90, 120, 135, 180, -30, -90, -45]); x, y = r.randint(1, 9) * 10, r.choice([0, 0, 10, 20, 30, 40]); C_, S_ = cosp(t), sinp(t); f = lambda p: f"({d2(round(p[0], 2) + 0.0)}, {d2(round(p[1], 2) + 0.0)})"; g = lambda a, b: (x * a - y * b, x * b + y * a); return Mc(r"Turn the point (‹x›, ‹y›) by ‹str(t).replace('-','−')›° about the origin. Find the new point.", pool(g(C_, S_), [g(C_, -S_), g(S_, C_), (x * C_, y * S_), (x + t, y)], f), r"\(x'=‹x›\cos(‹t›^\circ)-‹y›\sin(‹t›^\circ)=‹g(C_, S_)[0]+0.0›\) and \(y'=‹x›\sin(‹t›^\circ)+‹y›\cos(‹t›^\circ)=‹g(C_, S_)[1]+0.0›\).")
@c.t(2)
def cam(r):
    t = r.choice([90, -90, 180, 0, 90]); a, b, x, y = r.randint(2, 8) * 100, r.randint(-3, 6) * 50, r.randint(1, 12) * 10, r.randint(1, 9) * 10; assert x != y; q = lambda t, x, y: (round(a + x * cosp(t) - y * sinp(t)), round(b + x * sinp(t) + y * cosp(t))); f = lambda p: f"({d2(p[0])}, {d2(p[1])})"; return Mc(r"A camera frame has its origin at (‹a›, ‹str(b).replace('-','−')›) mm in the robot frame and is turned by ‹str(t).replace('-','−')›°. The camera sees a part at (‹x›, ‹y›) mm. Where is the part for the robot?", pool(q(t, x, y), [q(-t if t in (90, -90) else t + 90, x, y), (a + x, b + y), (a - x, b + y), q(t, y, x)], f), r"\(x=‹a›+‹x›\cos(‹t›^\circ)-‹y›\sin(‹t›^\circ)\) and \(y=‹b›+‹x›\sin(‹t›^\circ)+‹y›\cos(‹t›^\circ)\). The result is ‹f(q(t, x, y))›.")
@c.t(2)
def at2(r): x, y = r.choice([-1, 1]) * r.randint(1, 9), r.choice([-1, 1]) * r.randint(1, 9); v = math.degrees(math.atan2(y, x)); assert x < 0 or y < 0; return N(r"Find atan2(y, x) in degrees for x = ‹str(x).replace('-','−')› and y = ‹str(y).replace('-','−')›.", v, [math.degrees(math.atan(y / x)) if x < 0 else -v, math.degrees(math.atan2(x, y)), v - 180 if v > 0 else v + 180, abs(v) + 5], r"^\circ", r"The point is in quadrant ‹{(1,1):1,(-1,1):2,(-1,-1):3,(1,-1):4}[(int(math.copysign(1,x)),int(math.copysign(1,y)))]›. The answer is ‹ANS›.")
@c.t(2)
def wrap(r): a, b = r.choice([170, 175, 160, 150, 135]), r.choice([-170, -175, -160, -150, -120]); r.random() < .5 and None; k = r.random() < .5; f, t = (a, b) if k else (b, a); d_ = (t - f + 180) % 360 - 180; return N(r"A mobile robot looks at ‹str(f).replace('-','−')›°. It must turn to ‹str(t).replace('-','−')›°. Find the shortest turn (positive is counterclockwise).", d_, [t - f, -d_, 360 - abs(d_) if d_ < 0 else -(360 - d_), d_ / 2], r"^\circ", r"\(‹t›-(‹f›)=‹t-f›\). ‹'Subtract' if t-f > 180 else 'Add'› 360°. The answer is ‹ANS›.")
@c.t(2)
def quat(r): t, u = r.choice([30, 45, 60, 90, 120, 180]), r.choice("xyz"); w, s = math.cos(math.radians(t / 2)), math.sin(math.radians(t / 2)); f = lambda w, s, u: "(" + ", ".join(f"{round(q, 4) + 0:g}" for q in (s if u == "x" else 0, s if u == "y" else 0, s if u == "z" else 0, w)) + ")"; o = {"x": "y", "y": "z", "z": "x"}[u]; return Mc(r"Which quaternion (x, y, z, w) is a rotation of ‹t›° about ‹u›?", pool((w, s, u), [(math.cos(math.radians(t)), math.sin(math.radians(t)), u), (w, s, o), (s, w, u), (w, s / 2, u), (0.5, 0.5, o)], lambda a: f(*a)), r"\(w=\cos‹t/2›^\circ=‹w+0.0›\), and the part of the axis is \(\sin‹t/2›^\circ=‹s›\).")
@c.t(2)
def trc(r): t = r.choice([30, 45, 60, 90, 120, 135, 150]); tr = 1 + 2 * cosp(t); return N(r"The diagonal of a 3D rotation matrix has the sum ‹tr+0.0›. Find the angle of the rotation.", t, [math.degrees(math.acos(max(-1, min(1, tr / 3)))), 180 - t, t / 2, t + 30], r"^\circ", r"\(\cos^{-1}\frac{‹tr+0.0›-1}{2}\). The answer is ‹ANS›.")
@c.t(2)
def inv2(r):
    t = r.choice([90, -90, 180]); a, b = r.randint(1, 9) * 100, r.randint(1, 9) * 100; assert a != b; C_, S_ = round(cosp(t)), round(sinp(t)); v = (-(C_ * a + S_ * b), -(-S_ * a + C_ * b)); f = lambda p: f"({d2(p[0] + 0)}, {d2(p[1] + 0)})"; return Mc(r"Frame B is at (‹a›, ‹b›) in frame A and is turned by ‹str(t).replace('-','−')›°. Where is the origin of A, seen from B?", pool(v, [(-a, -b), (-v[0], -v[1]), (b, a), (v[1], v[0])], f), r"The inverse has the shift \(-R^Tt\). With cos = ‹C_› and sin = ‹S_›, this is ‹f(v)›.")
c.cases(2, "What is the reason or the repair: {}?", {"Degrees in place of radians": "the arm goes to a completely strange angle after `sin(30)`", "Wrong TCP": "the tool turns about a point beside its tip", "Wrong order of the matrices": "the part is right without rotation, but wrong when the table is turned", "Quaternion order": "a direction from ROS looks right in x, but w and x are exchanged in your program", "Gimbal lock": "with a pitch of 90°, roll and yaw do the same"}, "It is: {k}.")

c.module(3, "Forward and inverse kinematics", "Kinematics", "Open robotics notes", r"""
Compute the tool position of a planar arm
Solve the inverse problem, with both elbow positions
Use Denavit–Hartenberg parameters
Compute joint speeds with the Jacobian and see singular points
""", r"""
Forward kinematics (2 links) :: x=L_1\cos\theta_1+L_2\cos(\theta_1+\theta_2),\qquad y=L_1\sin\theta_1+L_2\sin(\theta_1+\theta_2)
Elbow angle :: \cos\theta_2=\frac{x^2+y^2-L_1^2-L_2^2}{2L_1L_2}
Shoulder angle :: \theta_1=\operatorname{atan2}(y,x)-\beta,\qquad \beta=\operatorname{atan2}(L_2\sin\theta_2,\ L_1+L_2\cos\theta_2)
Denavit–Hartenberg transform :: T_i=R_z(\theta_i)\,T_z(d_i)\,T_x(a_i)\,R_x(\alpha_i)
Speed of the tool :: \dot{\mathbf x}=J\,\dot{\mathbf q}
Jacobian determinant (2 links) :: \det J=L_1L_2\sin\theta_2
Joint torque from a force :: \boldsymbol\tau=J^T\mathbf F
SCARA height :: z=d_1-d_3
Differential drive :: v=\frac{v_R+v_L}{2},\qquad \omega=\frac{v_R-v_L}{b}
""", r"""
# 3.1 Forward: from angles to the position
!arm2 | Planar arm with two links. | 460
@Forward kinematics (2 links)
where: L_1, L_2 = lengths ; \theta_2 = angle of link 2 **against link 1**
ex: L₁ = 300, L₂ = 200, θ₁ = 30°, θ₂ = 60°
$ x&=300\cos30^\circ+200\cos90^\circ=259.8
$ y&=300\sin30^\circ+200\sin90^\circ=350
ans: (259.8, 350) mm
Forward kinematics always has exactly **one** answer.

# 3.2 Inverse: from the position to the angles
@Elbow angle
If the value is outside of −1 to 1, the point is **not reachable**.
θ₂ can be positive or negative: **elbow down** or **elbow up**. Both reach the same point.
@Shoulder angle
!elbow | Two solutions for the same point. | 420
Choose the solution that is inside the joint limits, avoids obstacles and is **near the present angles**.
ex: x = 300, y = 200, L₁ = 300, L₂ = 200
$ \cos\theta_2&=\frac{90000+40000-90000-40000}{120000}=0
$ \theta_2&=90^\circ
$ \theta_1&=33.69^\circ-\operatorname{atan2}(200,300)=0^\circ
ans: (0°, 90°). The other solution is (67.4°, −90°)
A 6-axis robot can have up to 8 solutions (16 for special arms). If three wrist axes meet in one point (**spherical wrist**), position and direction can be solved separately.

# 3.3 Denavit–Hartenberg
Four numbers describe the step from one joint to the next:
| Symbol | Meaning
| θ | turn about z (changes for a revolute joint)
| d | shift along z (changes for a prismatic joint)
| a | shift along x: length of the link
| α | turn about x: twist of the link
@Denavit–Hartenberg transform
Multiply all T to get the flange. Look out: there is a standard and a modified (Craig) form.
A SCARA has a simple height:
@SCARA height

# 3.4 Speed and singular points
@Speed of the tool
The Jacobian J changes with the angles.
@Jacobian determinant (2 links)
With θ₂ = 0° or 180°, the arm is stretched or folded, and the determinant is 0: a **singularity**. The tool cannot move in one direction, and near it, the joint speeds get huge.
@Joint torque from a force

# 3.5 Mobile robots
@Differential drive
where: b = distance between the wheels
Equal wheel speeds: straight. Opposite speeds: turning on the spot. Counting wheel turns (**odometry**) drifts, so add an IMU, a lidar or markers.

tip: Do it like this
- Check your inverse solution with the forward formula.
- Test the point first: is it in the reach?
- Move joint by joint (MoveJ) through singular zones.

trap:
- θ₂ measured from the ground and not from link 1.
- `acos` of 1.0000001: limit the value first.
- Only one of the two solutions checked.
""", r"""
How many answers has the forward kinematics of a serial arm for given angles? :: One :: Two :: Eight :: None :: Always one.
How many answers has the inverse kinematics of a two-link arm for a point inside the reach? :: Two :: One :: None :: Endless :: Elbow up and down.
The formula gives cos θ₂ = 1.3. What does it mean? :: The point is too far away :: The elbow is at 1.3° :: The arm is folded :: The units are degrees :: Not reachable.
The arm is completely stretched. What is this position? :: A singularity :: The home position always :: The best place to work :: A deadlock :: det J = 0.
Near a singular point, a straight line at constant speed causes :: very high joint speeds :: very low joint speeds :: no motion of the joints :: a better accuracy :: The controller stops or slows down.
How do you get through a singular zone without a problem? :: Move in joint space (MoveJ) or go around it :: Move faster in a straight line :: Remove the gripper :: Restart :: No Cartesian line needed.
A welding robot stops with "joint 4 speed limit" in the middle of a straight seam. What is likely? :: A wrist singularity: axes 4 and 6 are parallel :: The torch is too hot :: The payload is 0 :: The camera is dirty :: Turn the tool a little.
Which one is fixed for a prismatic joint in DH? :: θ :: d :: None :: Both change :: d is the variable.
Your inverse solution gives (40°, 75°). How do you check it? :: Put it in the forward formula :: Ask the robot to go fast :: Take the mean :: Add 90° :: You must get the point back.
Both elbow solutions are possible. Which one does a controller take normally? :: The one near the present angles :: The one with the larger numbers :: Always elbow up :: Always a random one :: Short motion.
What does a spherical wrist make easier? :: Solve position and direction separately :: Lift more :: Move faster :: Save motors :: Three axes in one point.
Both wheels of a differential drive turn with the same speed, but in opposite directions. What happens? :: The robot turns on the spot :: It drives straight :: It stands still :: It drives a large circle :: v = 0.
After 50 m, a mobile robot thinks that it is 2 m beside its real place. What is the reason? :: Odometry drift :: Gimbal lock :: DH parameters :: A singularity :: Wheel slip adds up.
What helps against this drift? :: Lidar or markers with a map :: Larger wheels only :: A faster CPU only :: More paint :: Absolute information.
What does Jᵀ F give? :: The joint torques that hold a force at the tool :: The tool speed :: The payload :: The DH table :: Static relation.
The inverse of J does not exist. What does it mean? :: The arm is at a singular point :: The robot is broken :: The point is outside of the cell :: The motor is off :: det J = 0.
A humanoid arm has 7 joints. How many inverse solutions are there for one tool pose? :: Endless many :: 8 :: 1 :: 2 :: One free motion of the elbow.
Which method solves the inverse problem for any arm, step by step? :: A numeric method with the Jacobian :: Ohm's law :: The Grübler formula :: The Nyquist plot :: Start near, repeat.
`acos(1.0000001)` gives NaN. What do you do? :: Limit the value to −1 to 1 :: Use degrees :: Use `asin` with the same value :: Remove the check of the reach :: Rounding.
The tool of a SCARA must go 50 mm down. Which joint moves? :: The prismatic one :: The first :: The second :: The wrist rotation :: d₃.
Which angle is θ₂ in the two-link formulas? :: Between link 2 and the line of link 1 :: Between link 2 and the ground :: Between link 1 and the ground :: The angle of the tool in space :: Relative angle.
A car-like robot cannot move sideways. What is it called? :: Nonholonomic :: Redundant :: Singular :: Spherical :: It needs to maneuver.
Which robot can drive sideways? :: One with mecanum wheels :: One with two wheels and a caster :: A car :: A bicycle :: Omnidirectional.
""")
def fk(L1, L2, a, b): return L1 * cosp(a) + L2 * cosp(a + b), L1 * sinp(a) + L2 * sinp(a + b)
LK = [(300, 200), (250, 250), (400, 300), (200, 150), (350, 250)]
@c.t(3)
def fkq(r): L1, L2 = r.choice(LK); a, b = r.choice([0, 15, 30, 45, 60, 90, 120]), r.choice([-90, -60, -45, -30, 30, 45, 60, 90, 120]); f = lambda p: f"({d2(round(p[0], 1) + 0)}, {d2(round(p[1], 1) + 0)}) mm"; p = fk(L1, L2, a, b); q = lambda a, b: (L1 * cosp(a) + L2 * cosp(b), L1 * sinp(a) + L2 * sinp(b)); return Mc(r"A planar arm has \(L_1\) = ‹L1› mm and \(L_2\) = ‹L2› mm. The angles are \(\theta_1\) = ‹a›° and \(\theta_2\) = ‹str(b).replace('-','−')›°. Find the position of the tool.", pool(p, [q(a, b), fk(L1, L2, a, -b), fk(L2, L1, a, b), (p[1], p[0])], f), r"\[\theta_1+\theta_2=‹a+b›^\circ\] \(x=‹L1›\cos‹a›^\circ+‹L2›\cos(‹a+b›^\circ)=‹p[0]+0.0›\) and \(y=‹L1›\sin‹a›^\circ+‹L2›\sin(‹a+b›^\circ)=‹p[1]+0.0›\).")
@c.t(3)
def ik2(r): L1, L2 = r.choice(LK); b = r.choice([30, 45, 60, 75, 90, 110, 120]); a = r.choice([0, 20, 35, 50]); x, y = (round(v, 1) for v in fk(L1, L2, a, b)); C_ = (x * x + y * y - L1 ** 2 - L2 ** 2) / (2 * L1 * L2); v = math.degrees(math.acos(C_)); return N(r"The tool of a planar arm (\(L_1\) = ‹L1›, \(L_2\) = ‹L2› mm) must go to (‹x›, ‹y›) mm. Find the size of the elbow angle \(\theta_2\).", v, [180 - v, v / 2, math.degrees(math.atan2(y, x)), 90 - v if v < 85 else v - 40], r"^\circ", r"\[\cos\theta_2=\frac{‹x*x+y*y›-‹L1*L1›-‹L2*L2›}{2(‹L1›)(‹L2›)}=‹C_›\] The answer is ‹ANS›.")
@c.t(3)
def ik1(r): L1, L2 = r.choice(LK); a, b = r.choice([10, 20, 30, 40, 55]), r.choice([40, 60, 90, 100]); x, y = fk(L1, L2, a, b); t = math.degrees(math.atan2(y, x)); k = math.degrees(math.atan2(L2 * sinp(b), L1 + L2 * cosp(b))); return N(r"A planar arm has \(L_1\) = ‹L1› and \(L_2\) = ‹L2› mm. The target is at (‹round(x,1)›, ‹round(y,1)›) mm, and the elbow angle is \(\theta_2\) = ‹b›°. Find \(\theta_1\).", a, [t, t + k, k, a + b], r"^\circ", r"\[\operatorname{atan2}(y,x)=‹t›^\circ\] \[\operatorname{atan2}(L_2\sin\theta_2,L_1+L_2\cos\theta_2)=‹k›^\circ\] \(‹t›-‹k›\). The answer is ‹ANS›.")
@c.t(3)
def rchb(r):
    L1, L2 = r.choice(LK); lo, hi = abs(L1 - L2), L1 + L2; P_ = [(r.randint(-60, 60) * 10, r.randint(1, 60) * 10) for _ in range(30)]; ok = [p for p in P_ if lo + 10 < math.hypot(*p) < hi - 10]; no = [p for p in P_ if math.hypot(*p) > hi + 10]; assert ok and len(no) >= 3; f = lambda p: f"({d2(p[0])}, {p[1]}) mm"; g = ok[0]; return Mc(r"A planar arm has links of ‹L1› and ‹L2› mm. Which point can it reach?", [f(g), *map(f, no[:3])], r"The distance must be between ‹lo› and ‹hi› mm. For the right point, \(\sqrt{‹abs(g[0])›^2+‹g[1]›^2}=‹math.hypot(*g)›\) mm.")
@c.t(3)
def ddr(r): b, a, d_ = r.choice([.2, .3, .4, .5]), r.choice([.2, .3, .4, .5, .8]), r.choice([.1, .2, .3, -.1, -.2]); R, L_ = a + d_ / 2, a - d_ / 2; k = r.random() < .5; return N(r"A mobile robot has two driven wheels ‹b› m apart. The right wheel runs at ‹sig(R)› m/s and the left one at ‹sig(L_)› m/s. Find the ‹'forward speed' if k else 'turning speed (positive is to the left)'›.", a if k else d_ / b, [d_ / b if k else a, R + L_ if k else d_ * b, abs(d_), d_ / (2 * b) if not k else a / 2], "m/s" if k else "rad/s", r"\(‹r'\frac{'+sig(R)+'+'+sig(L_)+'}{2}' if k else r'\frac{'+sig(R)+'-'+sig(L_)+'}{'+str(b)+'}'›\). The answer is ‹ANS›.")
@c.t(3)
def detj(r): L1, L2 = r.choice([(.3, .2), (.4, .3), (.5, .4), (.25, .25)]); t = r.choice([0, 10, 30, 45, 60, 90, 120, 180]); k = r.random() < .3; return Mc(r"Where is a two-link arm at a singular point?", [r"\(\theta_2=0^\circ\) and \(\theta_2=180^\circ\)", r"\(\theta_2=90^\circ\)", r"\(\theta_1=0^\circ\) only", r"\(\theta_1=\theta_2\)"], r"\(\det J=L_1L_2\sin\theta_2\) is 0 when \(\sin\theta_2=0\).") if k else N(r"A planar arm has \(L_1\) = ‹L1› m, \(L_2\) = ‹L2› m and \(\theta_2\) = ‹t›°. Find the determinant of its Jacobian.", L1 * L2 * sinp(t) if t % 180 else 0.0, [L1 * L2 * cosp(t) if t != 90 else L1 * L2 / 2, L1 * L2 if t != 90 else L1 + L2, (L1 + L2) * sinp(t) if t % 180 else L1 + L2, .5], "m^2", r"\(‹L1›(‹L2›)\sin(‹t›^\circ)\). The answer is ‹ANS›.")
@c.t(3)
def dhq(r): k = r.choice([("the turn about the z axis (the variable of a revolute joint)", "θ"), ("the shift along the z axis (the variable of a prismatic joint)", "d"), ("the length of the link, along the x axis", "a"), ("the twist of the link, about the x axis", "α")]); return Mc(r"Which Denavit–Hartenberg parameter is ‹k[0]›?", [k[1], *[x for x in ("θ", "d", "a", "α") if x != k[1]]], r"The four parameters are θ and d (about and along z), a and α (along and about x). So it is ‹k[1]›.")
c.cases(3, "What is it: {}?", {"Singularity": "the arm is stretched, and the straight motion stops with a speed error", "Outside the reach": "the formula gives cos θ₂ = 1.2", "Two solutions": "the same point is reached with the elbow up or down", "Odometry drift": "a mobile robot is 1 m wrong after 40 m, although each wheel turn is counted", "Redundancy": "the hand stays still while the elbow moves"}, "It is: {k}.")

c.module(4, "Actuators and drives", "Motors and drives", "Open notes on motors; motor data sheets", r"""
Choose a DC, stepper, servo or brushless motor
Compute torque, speed, gear ratio and power
Drive a motor with PWM and an H-bridge
Match inertia and find a motor that is too small
""", r"""
Motor torque :: \tau=k_t\,I
Back EMF :: E=k_e\,\omega
Motor voltage :: V=I\,R+k_e\,\omega
Mechanical power :: P=\tau\,\omega
Angular speed :: \omega=\frac{2\pi n}{60}
Gear torque and speed :: \tau_2=\tau_1\,N\,\eta,\qquad n_2=\frac{n_1}{N}
Reflected inertia :: J_{ref}=\frac{J_L}{N^2}
Torque for acceleration :: \tau=(J_M+J_{ref})\,\alpha+\frac{\tau_L}{N\eta}
PWM voltage :: V_{avg}=D\,V_S
Stepper steps in a turn :: S=\frac{360^\circ}{\text{step angle}}\times\text{microsteps}
Linear motion of a screw :: v=\frac{n\,p}{60},\qquad \tau=\frac{F\,p}{2\pi\,\eta}
Belt or wheel speed :: v=\omega\,r
""", r"""
# 4.1 Which motor?
| Motor | Good | Not so good | Use
| **DC with brushes** | simple, cheap | brushes wear out | toys, small robots
| **Brushless (BLDC, PMSM)** | strong, long life | needs an electronic drive | drones, robot arms
| **Stepper** | position without a sensor | loses steps, loud, hot | 3D printers, small axes
| **RC servo** | motor, gear and control in one | small angle, noise | small arms
| **AC servo** | fast, exact, with encoder | price | industrial robots
| **Pneumatic** | fast, strong, cheap | only two positions | grippers
| **Hydraulic** | very strong | oil, noise | excavators

# 4.2 The DC motor
@Motor torque
@Back EMF
@Motor voltage
k_t in N·m/A and k_e in V·s/rad have the **same number**. At the start, ω = 0, so the current is V/R: 5 to 10 times the normal current. This current heats the motor when the robot is stuck (**stall**).
!tn | Torque and speed of a DC motor. | 440
@Mechanical power
@Angular speed
ex: 24 V, R = 1 Ω, k = 0.05, load 0.15 N·m
$ I&=\frac{0.15}{0.05}=3\ \mathrm A
$ \omega&=\frac{24-3(1)}{0.05}=420\ \mathrm{rad/s}
ans: 4011 rpm. At stall, the current would be 24 A.

# 4.3 Gears
Motors are fast and weak. Robots need slow and strong.
@Gear torque and speed
where: N = gear ratio ; \eta = efficiency
| Gear | Ratio | Remark
| Spur, planetary | 3 to 100 | some play (**backlash**)
| **Harmonic drive** | 50 to 160 | no play, small, expensive
| Worm | 10 to 60 | cannot be turned from the load side
| Belt | 1 to 5 | quiet, elastic
@Reflected inertia
The load inertia gets smaller by **N²**. The best acceleration comes when the reflected inertia is about equal to the motor inertia. Up to 5 or 10 times is usual.
@Torque for acceleration

# 4.4 From turning to sliding
@Linear motion of a screw
where: p = lead of the screw, in m for each turn ; n = speed in rpm ; F = force
@Belt or wheel speed

# 4.5 The drive
@PWM voltage
An **H-bridge** gives both directions and a brake. Never turn on both switches of one side: a short circuit (**shoot-through**). Drivers add a dead time.
A microcontroller pin gives 20 mA. A motor needs amperes: always use a **driver**, with a separate supply and a common ground.
**Stepper:** 1.8° for a step.
@Stepper steps in a turn
A stepper loses steps when the load is too large or the acceleration is too high. Nobody tells you, so use a limit switch for the start position (**homing**).
**Field-oriented control (FOC)** makes a brushless motor smooth and quiet.

tip: Do it like this
- Compute the torque at the worst position: arm stretched.
- Choose the motor with 50% reserve, and check the heat (RMS torque).
- Put a 100 to 1000 µF capacitor near the driver.

trap:
- A motor on an Arduino pin.
- kg·cm read as N·m: 1 kg·cm = 0.098 N·m.
- A servo supplied from the 5 V pin of the board: resets.
""", r"""
Your board restarts each time the servo moves. What is the likely reason? :: The servo pulls down the 5 V supply :: The code is too long :: The servo is too small :: The PWM is digital :: Use a separate supply, common ground.
Your printer axis is wrong by some millimeters after a fast move. What happened? :: The stepper lost steps :: The encoder failed :: The gear changed :: Gimbal lock :: Too much load or acceleration.
A stepper axis does not know where it is after power on. What do you need? :: Homing with a limit switch :: A larger supply :: A faster CPU :: More microsteps :: Reference position.
Which motor do you choose for a drone? :: Brushless :: Stepper :: Brushed with a worm gear :: Hydraulic :: Light, strong, fast.
Which motor do you choose for a small 3D printer? :: Stepper :: Hydraulic :: AC induction :: Drone motor without encoder :: Position without a sensor.
A DC motor is blocked at full voltage. What happens? :: A very large current heats it :: The current is zero :: It turns backward :: The speed doubles :: No back EMF.
What does a gear with N = 50 do? :: Speed divided by 50, torque about 50 times :: Speed 50 times :: Power 50 times :: Nothing to torque :: Minus losses.
Why do robot joints use harmonic drives? :: High ratio without play in a small space :: They are the cheapest :: They need no motor :: They are made of plastic :: Precision.
Which gear holds the load when the motor is off? :: Worm gear :: Spur gear 1:1 :: Belt :: Ball bearing :: Self-locking.
What is backlash? :: Play between the teeth :: Electric noise :: The return of current :: A type of brake :: Bad for precision.
How do you reverse a brushed DC motor? :: Change the polarity (H-bridge) :: Change the PWM frequency :: Use a larger gear :: Turn off the ground :: Current the other way.
Both transistors on one side of an H-bridge are on. What happens? :: A short circuit of the supply :: The motor brakes softly :: The motor runs faster :: Nothing :: Shoot-through.
Why do you put a flyback diode at a motor or a relay? :: The coil makes a voltage spike when the current stops :: To make it faster :: To measure speed :: To save energy :: Protects the switch.
A motor whistles at a PWM of 2 kHz. What do you change? :: PWM above 20 kHz :: PWM of 200 Hz :: A larger gear :: Less voltage :: Outside of hearing.
Which RC servo signal is usual? :: Pulses of 1 to 2 ms, every 20 ms :: 4 to 20 mA :: 0 to 10 V :: 1 MHz square wave :: Pulse width gives the angle.
The motor data sheet says 10 kg·cm. How much is it in N·m? :: 0.98 :: 10 :: 98 :: 0.1 :: 10 · 9.81/100.
The arm lifts 1 kg when it is folded, but not when it is stretched. Why? :: The torque grows with the horizontal distance :: The mass grows :: The gear changes :: The battery is far away :: τ = m·g·r.
Which value tells you if the motor gets too hot in a repeated cycle? :: RMS torque :: Peak speed :: Number of teeth :: Backlash :: Heat ~ I².
What does an encoder add to a motor? :: Feedback of position and speed :: More torque :: A gear :: A brake :: Closed loop.
What does FOC do for a brushless motor? :: Smooth torque at each angle :: More poles :: It removes the magnets :: It replaces the battery :: Field-oriented control.
Which actuator opens and closes a simple gripper fast and cheap? :: Pneumatic cylinder :: Stepper with 256 microsteps :: Hydraulic motor :: Linear motor with an encoder :: Two positions.
A motor with a small inertia drives a very heavy arm directly. What is a problem? :: The inertia ratio is bad: swinging and slow :: Too much precision :: No current :: Too little noise :: Add a gear.
What happens to the holding torque of a stepper at high speed? :: It falls :: It grows :: It stays :: It becomes negative :: Current cannot rise fast enough.
""")
@c.t(4)
def dcm(r): V, R, k, T_ = r.choice([12, 24, 48]), r.choice([.5, 1, 1.5, 2]), r.choice([.03, .05, .08, .1]), r.choice([.1, .15, .2, .3]); i = T_ / k; w = (V - i * R) / k; assert w > 50; n_ = w * 30 / pi; q = r.randint(0, 2); return [N(r"A DC motor has \(k_t\) = ‹k› N·m/A. The load torque is ‹T_› N·m. Find the current.", i, [T_ * k, k / T_, i / 2, i * 1.5], "A", r"\(\frac{‹T_›}{‹k›}\) A. The answer is ‹ANS›."), N(r"A ‹V› V DC motor has R = ‹R› Ω and \(k_t=k_e\) = ‹k› (SI units). The load torque is ‹T_› N·m. Find the speed in rpm.", n_, [V / k * 30 / pi, w, n_ / 2, (V + i * R) / k * 30 / pi], "rpm", r"\[I=\frac{‹T_›}{‹k›}=‹i›\ \mathrm A\] \[\omega=\frac{‹V›-‹i›(‹R›)}{‹k›}=‹w›\ \mathrm{rad/s}\] Times \(\frac{60}{2\pi}\). The answer is ‹ANS›."), N(r"A ‹V› V DC motor has a winding resistance of ‹R› Ω. Find the current when it is blocked.", V / R, [V * R if R != 1 else V / 2, V / k, i, V / R / 4], "A", r"\(\frac{‹V›}{‹R›}\) A. The answer is ‹ANS›.")][q]
@c.t(4)
def gear(r): t, n_, N_, e = r.choice([.05, .1, .2, .4, .6]), r.choice([1500, 3000, 4000, 6000]), r.choice([5, 10, 20, 50, 100]), r.choice([.7, .8, .85, .9]); k = r.random() < .6; return N(r"A motor gives ‹t› N·m at ‹n_› rpm. The gear has a ratio of ‹N_› and an efficiency of ‹round(e*100)›%. Find the output ‹'torque' if k else 'speed'›.", t * N_ * e if k else n_ / N_, [t * N_, t / N_ * e, t * N_ / e] if k else [n_ * N_, n_ / N_ * e, n_ / N_ / 60 * 6.283], r"N\,m" if k else "rpm", r"\(‹f'{t}({N_})({e})' if k else r'\frac{'+str(n_)+'}{'+str(N_)+'}'›\). The answer is ‹ANS›.")
@c.t(4)
def joint(r): m, L_, M_, G = r.choice([.5, 1, 2, 3]), r.choice([.3, .4, .5, .6]), r.choice([.5, 1, 1.5, 2]), r.choice([1.5, 2]); v = (m * L_ + M_ * L_ / 2) * 9.81 * G; return N(r"A horizontal arm of ‹L_› m has a mass of ‹M_› kg (center in the middle) and holds ‹m› kg at its end. Find the needed joint torque with a safety factor of ‹G›.", v, [v / G, (m + M_) * L_ * 9.81 * G, m * L_ * 9.81 * G, v / 9.81], r"N\,m", r"\(‹G›(9.81)\left[‹m›(‹L_›)+‹M_›(‹L_/2›)\right]\) N·m. The answer is ‹ANS›.")
@c.t(4)
def stp(r): a, u, k = r.choice([1.8, 1.8, .9]), r.choice([1, 2, 8, 16, 32]), r.randint(0, 1); S_ = 360 / a * u; p = r.choice([2, 4, 8, 40]); return I(r"A stepper has ‹a›° for a full step, and the driver uses ‹'full steps' if u == 1 else f'1/{u} microsteps'›. How many pulses does one turn need?", round(S_), [round(360 / a), round(S_ * 2), round(360 / a / u) if u > 1 else 360, round(a * u * 10)], "", r"\(\frac{360}{‹a›}(‹u›)\). The answer is ‹ANS›.") if k else N(r"A stepper with ‹a›° steps and ‹'full steps' if u == 1 else f'1/{u} microsteps'› turns a screw (or belt) that moves ‹p› mm in one turn. How many pulses move the axis by 1 mm?", S_ / p, [S_ * p, 360 / a / p if u > 1 else S_ / p * 4, p / S_, S_], "", r"\(\frac{‹S_›}{‹p›}\). The answer is ‹ANS›.")
@c.t(4)
def rfl(r): J, N_ = r.choice([.02, .05, .1, .5, 1, 2]), r.choice([5, 10, 20, 50, 100]); return N(r"A load has J = ‹J› kg·m². The gear ratio is ‹N_›. Find the inertia that the motor feels from the load.", J / N_ ** 2, [J / N_, J * N_ ** 2, J * N_, J / N_ ** 2 * 4], r"kg\,m^2", r"\(\frac{‹J›}{‹N_›^2}\) kg·m². The answer is ‹ANS›.")
@c.t(4)
def screw(r): F_, p, e = r.choice([100, 200, 500, 1000, 2000]), r.choice([2, 4, 5, 8, 10]), r.choice([.4, .9]); n_ = r.choice([300, 600, 1200]); k = r.random() < .5; return N(r"A screw with a lead of ‹p› mm must push with ‹F_› N. Its efficiency is ‹round(e*100)›%. Find the torque.", F_ * p / 1000 / (2 * pi * e), [F_ * p / 1000 / (2 * pi), F_ * p / 1000 / e, F_ * p / 1000 * e / (2 * pi) if e < .8 else F_ * p / 1000 / pi, F_ * p / 1000], r"N\,m", r"\(\frac{‹F_›(‹p/1000›)}{2\pi(‹e›)}\) N·m. The answer is ‹ANS›.") if k else N(r"A screw with a lead of ‹p› mm turns at ‹n_› rpm. Find the linear speed.", n_ * p / 60, [n_ * p, n_ / 60 / p * 10, n_ * p / 60 * 6.283, n_ * p / 120], "mm/s", r"\(\frac{‹n_›(‹p›)}{60}\) mm/s. The answer is ‹ANS›.")
@c.t(4)
def whl(r): d_, n_ = r.choice([50, 65, 80, 100, 150, 200]), r.choice([60, 100, 150, 200, 300]); v = pi * d_ / 1000 * n_ / 60; return N(r"A robot has wheels of ‹d_› mm diameter. They turn at ‹n_› rpm. Find the speed of the robot.", v, [v * 2, v / pi, v * 60 / 10, d_ / 1000 * n_ / 60 * 2], "m/s", r"\(\frac{\pi(‹d_/1000›)(‹n_›)}{60}\) m/s. The answer is ‹ANS›.")
@c.t(4)
def srv(r): a = r.choice([0, 30, 45, 60, 90, 120, 135, 180]); v = 1 + a / 180; return N(r"An RC servo goes from 0° at 1.0 ms to 180° at 2.0 ms. Which pulse width gives ‹a›°?", v, [a / 180 if a else .5, 1 + a / 90 if a != 90 else 2.5, 2 - a / 180 if a != 90 else 1.25, v + .5], "ms", r"\(1+\frac{‹a›}{180}\) ms. The answer is ‹ANS›.")
c.cases(4, "Which motor or part do you choose: {}?", {"Brushless motor": "the propeller of a drone", "Stepper motor": "a cheap 3D printer axis without an encoder", "AC servo motor": "joint 2 of an industrial robot with 0.02 mm repeatability", "Pneumatic cylinder": "a gripper that only opens and closes", "Harmonic drive": "a small joint gear with ratio 100 and no play", "H-bridge": "a DC motor that must run in both directions"}, "Choose: {k}.")
