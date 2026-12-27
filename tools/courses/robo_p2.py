from robo_core import *

c.module(5, "Robot sensors and vision", "Sensors and vision", "Open notes on computer vision; sensor data sheets", r"""
Choose sensors for position, distance, force and motion
Compute encoder, lidar and time-of-flight values
Turn pixels into millimeters
Find an object in an image and combine sensors
""", r"""
Encoder resolution :: \Delta\theta=\frac{360^\circ}{4\,N\,G}
Time of flight :: d=\frac{c\,t}{2}
Pinhole camera :: u=f_x\frac{X}{Z}+c_x,\qquad v=f_y\frac{Y}{Z}+c_y
Focal length in pixels :: f_x=\frac{f\,W_{px}}{W_{sensor}}
Millimeters for each pixel :: s=\frac{\text{field of view}}{\text{pixels}}
Depth from stereo :: Z=\frac{f\,B}{d}
Center of an object :: \bar x=\frac{\sum x}{A},\qquad \bar y=\frac{\sum y}{A}
Direction of an object :: \theta=\tfrac12\operatorname{atan2}(2\mu_{11},\ \mu_{20}-\mu_{02})
Complementary filter :: \theta_k=a\,(\theta_{k-1}+\omega\,\Delta t)+(1-a)\,\theta_{acc}
Tilt from an accelerometer :: \theta=\operatorname{atan2}(a_x,a_z)
Exposure and blur :: b=\frac{v\,t_{exp}}{s}
""", r"""
# 5.1 Sensors inside the robot
| Sensor | Measures | Remark
| Incremental encoder | change of angle | needs homing
| **Absolute encoder** | angle, also after power on | industrial robots
| Motor current | torque | cheap collision detection
| Force-torque sensor | 3 forces, 3 torques | assembly, polishing
| **IMU** | acceleration and turning rate | drones, mobile robots
@Encoder resolution
where: N = pulses for each turn ; G = gear ratio ; 4 = both edges of both channels

# 5.2 Distance
| Sensor | Range | Problem
| Ultrasonic | 2 cm to 4 m | wide beam, soft material
| Infrared | 10 to 80 cm | sunlight, black objects
| **Lidar** | up to 100 m | glass, mirrors
| Time-of-flight camera | 0.3 to 5 m | noise
| Radar | far, also in fog | coarse
@Time of flight
For light, 1 m there and back takes only 6.7 ns.

# 5.3 IMU
@Tilt from an accelerometer
The **accelerometer** is right on average, but shakes. The **gyroscope** is smooth, but it **drifts**. Combine both:
@Complementary filter
where: a = about 0.98 ; \omega = turning rate from the gyroscope
A **Kalman filter** does the same with computed weights.

# 5.4 The camera
!pinhole | Pinhole camera: a point goes through the lens to a pixel. | 480
@Pinhole camera
where: X, Y, Z = point in the camera frame ; c_x, c_y = center of the image
@Focal length in pixels
@Millimeters for each pixel
**Rule:** the smallest detail needs at least 3 to 5 pixels.
@Depth from stereo
where: B = distance of the two cameras ; d = difference of the position in pixels
@Exposure and blur
ex: field of view 400 mm, 2000 pixels, belt 0.5 m/s, exposure 2 ms
$ s&=\frac{400}{2000}=0.2\ \mathrm{mm/px}
$ b&=\frac{500(0.002)}{0.2}=5\ \mathrm{px}
ans: too much blur. Use 0.2 ms and a strong flash.

# 5.5 Find a part in an image
1. **Light** first: a backlight makes a black shape on white.
2. Make a gray image, remove noise (blur).
3. **Threshold:** pixels above a limit are 1.
4. Find connected areas (blobs), and drop those of the wrong size.
5. Compute center and direction.
@Center of an object
where: A = number of pixels of the object
@Direction of an object
6. Turn pixels into millimeters, and transform them to the robot frame (Module 2).
With `OpenCV`: `threshold`, `findContours`, `moments`, `minAreaRect`. For parts that look different each time, use a trained network (for example YOLO). It needs many labelled pictures.
**Markers** (AprilTag, ArUco) give position and direction with one cheap camera.

tip: Do it like this
- Improve the light before you improve the code.
- Calibrate the lens: wide lenses bend lines.
- Check depth sensors with black, shiny and transparent parts.

trap:
- Pixel v grows **down**, but y grows up.
- A height change of the part changes the scale.
- Gyroscope integrated for minutes without correction.
""", r"""
After power on, the robot must know its joint angles without moving. Which encoder? :: Absolute :: Incremental :: A tachometer :: A limit switch only :: Position is not lost.
A gyroscope angle slowly runs away while the robot stands still. What is it? :: Drift :: Blur :: Backlash :: Aliasing :: Integrated offset.
What corrects this drift for roll and pitch? :: The accelerometer (gravity) :: A faster gyroscope :: A larger battery :: The encoder of the gripper :: Sensor fusion.
Can an accelerometer correct the yaw (turn about the vertical axis)? :: No, use a magnetometer, camera or lidar :: Yes, always :: Yes, when it is level :: Yes, at high speed :: Gravity does not change.
Your camera finds parts well in the morning and badly in the afternoon. What do you repair first? :: The light: cover the sun, add own light :: The network :: The robot program :: The TCP :: Constant light.
You need the outline of flat black parts. Which light is best? :: Backlight :: A spot from the side :: No light :: Colored room light :: High contrast.
Pictures of parts on a fast belt are smeared. What do you change? :: Shorter exposure and stronger light :: Longer exposure :: A larger image :: A slower computer :: Motion blur.
Which detail can you measure with 0.2 mm for each pixel? :: About 0.6 to 1 mm :: 0.01 mm :: 0.05 mm :: 0.2 µm :: 3 to 5 pixels.
A lidar on a mobile robot does not see a glass door. What do you add? :: Ultrasonic sensors or a map mark :: A second equal lidar :: A larger wheel :: A gyroscope :: Another principle.
An object is 2 times farther away. How large is it in the image? :: Half as large :: The same :: Twice as large :: A quarter as wide :: u ~ X/Z.
Stereo depth is bad for a white wall. Why? :: No texture: the same point cannot be found in both images :: White is too far :: The baseline is too large :: The wall moves :: Matching.
What does a force-torque sensor at the wrist allow? :: Put a peg into a tight hole with feeling :: See colors :: Measure the battery :: Find the way :: Compliant assembly.
Which image coordinate grows downward? :: v (rows) :: u (columns) :: Z :: None :: Origin at the top left.
What does a threshold do? :: Makes a black and white image :: Makes the image larger :: Finds faces :: Removes the lens error :: Two classes.
Your program finds the part, but also small dots of dust. What do you do? :: Drop blobs with a small area :: Raise the resolution :: Turn off the light :: Use the color of dust :: Filter by size.
What is an AprilTag good for? :: Position and direction with one camera :: Charging :: Force measurement :: Encryption :: Known size and pattern.
A camera looks straight down. The part is 30 mm higher than in the calibration. What happens? :: The computed position is wrong toward the outside :: Nothing :: The part is black :: The scale is negative :: Perspective.
Which sensor finds metal parts through a thin plastic cover? :: Inductive :: Photoelectric :: Camera :: Ultrasonic :: Metal only.
You need a robot that finds many different kinds of trash. Which method? :: A trained neural network :: One threshold :: A limit switch :: Edge length :: Large variety.
The network was trained with pictures from the internet and fails in your factory. What helps? :: Add labelled pictures from your own camera :: A larger lens :: More robot axes :: A faster belt :: Same conditions.
What does a Kalman filter do? :: Combines a prediction with measurements by their uncertainty :: Makes images sharp :: Drives motors :: Counts parts :: Sensor fusion.
How do you detect a collision without extra sensors? :: Compare the motor current with the expected one :: Listen to the fan :: Look at the payload plate :: Count the steps of a stepper :: Torque observer.
What is the first check when a camera gives wrong robot positions everywhere by the same shift? :: The transform from camera to robot :: The threshold :: The light :: The belt speed :: Hand-eye calibration.
""")
@c.t(5)
def encr(r): n_, G = r.choice([100, 500, 1000, 1024, 2500]), r.choice([1, 10, 50, 100]); v = 360 / (4 * n_ * G); return N(r"An encoder with ‹n_› pulses for each turn sits on a motor. ‹'There is no gear.' if G == 1 else f'The gear ratio is {G}.'› The electronics count all four edges. Find the smallest angle at the output.", v, [v * 4, 360 / (4 * n_) if G > 1 else v / 4, v * G * 2 if G > 1 else v * 2, 360 / G if G > 1 else v * 8], r"^\circ", r"\(\frac{360}{4(‹n_›)(‹G›)}\). The answer is ‹ANS›.")
@c.t(5)
def tof(r): k = r.random() < .5; d_ = r.choice([.15, .3, .6, 1.2, 1.5, 2.4]) if k else r.choice([1.5, 3, 6, 12, 30]); v = d_; t = 2 * d_ / (343 if k else 3e8); return N(r"‹'An ultrasonic pulse (343 m/s)' if k else 'A lidar pulse (3 × 10⁸ m/s)'› comes back after ‹eng(t,'s')›. How far away is the object?", v, [v * 2, v / 2, v * 4], "m", r"\(\frac{‹'343' if k else r'3\times10^8'›(‹t›)}{2}\) m. The answer is ‹ANS›.")
@c.t(5)
def px(r): f, c_, X, Z = r.choice([600, 800, 1000, 1200]), r.choice([320, 640]), r.choice([-1, 1]) * r.choice([50, 100, 150, 200]), r.choice([500, 800, 1000, 2000]); k = r.random() < .5; u = f * X / Z + c_; assert u > 0; return N(r"A camera has \(f_x\) = ‹f› px and \(c_x\) = ‹c_› px. A point is at X = ‹str(X).replace('-','−')› mm and Z = ‹Z› mm. Find its pixel column u.", u, [f * X / Z if X > 0 else 2 * c_, c_ - f * X / Z, f * Z / abs(X) / 10, c_], "px", r"\(‹f›\left(\frac{‹X›}{‹Z›}\right)+‹c_›\) px. The answer is ‹ANS›.") if k else N(r"A camera has \(f_x\) = ‹f› px and \(c_x\) = ‹c_› px. A part at Z = ‹Z› mm is seen at column ‹sig(u)›. Find its X position.", X, [-X, sig and u * Z / f, (u - c_) * f / Z, X * 2], "mm", r"\(\frac{(‹u›-‹c_›)(‹Z›)}{‹f›}\) mm. The answer is ‹ANS›.")
@c.t(5)
def fovq(r): W, d_, q = r.choice([100, 200, 300, 400, 600]), r.choice([.2, .25, .5, 1]), r.choice([3, 4, 5]); return I(r"A camera must see a field of ‹W› mm. The smallest detail has ‹d_› mm and needs ‹q› pixels. How many pixels must the camera have in this direction?", round(W / d_ * q), [round(W / d_), round(W * d_ * q) or 1, round(W * q), round(W / d_ * q * 2)], "", r"\(\frac{‹W›}{‹d_›}(‹q›)\). The answer is ‹ANS›.")
@c.t(5)
def ste(r): f, B_, d_ = r.choice([600, 700, 800, 1000]), r.choice([50, 60, 100, 120]), r.choice([10, 20, 40, 50, 80]); return N(r"A stereo camera has f = ‹f› px and a baseline of ‹B_› mm. The disparity of a point is ‹d_› px. Find its depth.", f * B_ / d_ / 1000, [f * B_ / d_ / 500, f * d_ / B_ / 1000 * 3, B_ * d_ / f, f * B_ / 1e5], "m", r"\(\frac{‹f›(‹B_›)}{‹d_›}\) mm. The answer is ‹ANS›.")
@c.t(5)
def cog(r):
    n_ = r.choice([4, 5, 6]); P_ = []; x, y = r.randint(2, 9), r.randint(2, 9)
    while len(P_) < n_: (x, y) not in P_ and P_.append((x, y)); x, y = x + r.choice([0, 1]), y + r.choice([0, 1, -1])
    k = r.random() < .5; v = sum(p[0 if k else 1] for p in P_) / n_; w = '+'.join(str(p[0 if k else 1]) for p in P_); return N(r"An object has these pixels (x, y): ‹', '.join(map(str,P_))›. Find the ‹'x' if k else 'y'› coordinate of its center.", v, [sum(p[1 if k else 0] for p in P_) / n_, v + 1, v - .6, max(p[0 if k else 1] for p in P_) + .5], "", r"\(\frac{‹w›}{‹n_›}\). The answer is ‹ANS›.")
@c.t(5)
def cmpf(r): a, t, w, dt, ac = r.choice([.9, .95, .98]), r.choice([10, 20, 30]), r.choice([-50, 20, 50, 100]), r.choice([.01, .02]), 0; ac = t + r.choice([-6, -4, 5, 8]); v = a * (t + w * dt) + (1 - a) * ac; return N(r"A complementary filter has a = ‹a›. The old angle is ‹t›°, the gyroscope shows ‹str(w).replace('-','−')›°/s, Δt = ‹dt› s, and the accelerometer angle is ‹ac›°. Find the new angle.", v, [(1 - a) * (t + w * dt) + a * ac, t + w * dt + ac, (t + ac) / 2 - 1.5, a * t], r"^\circ", r"\(‹a›(‹t›+‹w›(‹dt›))+‹1-a›(‹ac›)\). The answer is ‹ANS›.", 5)
@c.t(5)
def blr(r): v, t, s = r.choice([.2, .3, .5, 1]), r.choice([.1, .5, 1, 2, 5]), r.choice([.1, .2, .25, .5]); return N(r"A belt runs at ‹v› m/s. The exposure is ‹t› ms, and one pixel is ‹s› mm. How many pixels long is the blur?", v * t / s, [v * t, v * t * s if s != 1 else 9, t / s, v * t / s * 10], "px", r"\[‹v*1000›(‹t/1000›)=‹v*t›\ \mathrm{mm}\] \(\frac{‹v*t›}{‹s›}\) px. The answer is ‹ANS›.")
c.cases(5, "Which sensor do you choose: {}?", {"Lidar": "a warehouse robot needs a map with walls up to 30 m away", "Force-torque sensor": "the robot polishes a surface with a constant 20 N", "IMU": "a drone must know its tilt 1000 times a second", "Absolute encoder": "the arm must know its angles directly after power on", "Camera": "parts lie in any direction on a table", "Limit switch": "a stepper axis needs a safe start position"}, "Use: {k}.")

c.module(6, "Trajectory planning", "Paths and motion", "Open robotics notes", r"""
Compute trapezoidal and cubic motion profiles
Synchronize several joints
Choose between joint and straight-line moves
Plan a path around obstacles with a grid or a random tree
""", r"""
Trapezoidal profile, time :: t=\frac{d}{v}+\frac{v}{a}\qquad\left(d\ge\frac{v^2}{a}\right)
Triangular profile :: t=2\sqrt{\frac{d}{a}},\qquad v_{peak}=\sqrt{a\,d}
Distance of the acceleration :: d_a=\frac{v^2}{2a}
Cubic path from rest to rest :: q(t)=q_0+(q_1-q_0)\left(3s^2-2s^3\right),\qquad s=\frac tT
Largest speed of the cubic path :: \dot q_{max}=\frac{3}{2}\,\frac{q_1-q_0}{T}
Synchronized joints :: T=\max(T_1,T_2,\dots)
Point on a straight line :: \mathbf p(s)=\mathbf p_0+s\,(\mathbf p_1-\mathbf p_0)
A star search :: f(n)=g(n)+h(n)
Radius of a curve :: v_{max}=\sqrt{a_{lat}\,r}
""", r"""
# 6.1 Path and trajectory
A **path** is only the shape. A **trajectory** also says **when** the robot is where.

# 6.2 The trapezoidal profile
!trap | Speed over time: long move and short move. | 540
@Distance of the acceleration
@Trapezoidal profile, time
@Triangular profile
**Test first:** if the distance is smaller than v²/a, the full speed is never reached. Then use the triangle.
ex: 0.5 m, v = 1 m/s, a = 5 m/s²
$ \frac{v^2}{a}&=0.2\ \mathrm m<0.5
$ t&=\frac{0.5}{1}+\frac{1}{5}=0.7\ \mathrm s
ans: 0.7 s
The acceleration of a trapezoid jumps. This makes the arm vibrate. An **S-curve** limits the **jerk** and is smoother.

# 6.3 Polynomials
@Cubic path from rest to rest
@Largest speed of the cubic path
A cubic has zero speed at both ends. A **quintic** (5th degree) also has zero acceleration at both ends. For many points in a row, use **splines**.

# 6.4 Several joints
@Synchronized joints
Compute the time of each joint. The slowest one decides. The others get slower, so that all stop together.

# 6.5 Joint move or straight line?
| Command | Path of the tool | Use
| **MoveJ** (PTP) | some curve | fast moves in free space
| **MoveL** (LIN) | straight line | near parts, welding, gluing
| **MoveC** (CIRC) | circle | round seams
| Blending (zone) | cuts the corner | no stop at way points
@Point on a straight line
For MoveL, the controller computes the inverse kinematics for a new point every few milliseconds.

# 6.6 Around obstacles
| Method | Idea | Good for
| **A\*** on a grid | cheapest path with a guess of the rest | mobile robots, 2D
| **RRT** | a tree that grows to random points | arms with 6 axes
| **PRM** | many free points, connected once | the same cell again and again
| Potential field | the goal pulls, obstacles push | simple, but it can get stuck
@A star search
where: g = cost up to here ; h = estimate to the goal, never too large
!astar | A path on a grid, around a wall. | 420
Make the obstacles larger by the radius of the robot, then plan for a point. The path from RRT has many corners: make it smooth afterwards.
@Radius of a curve

tip: Do it like this
- Go to a point above the part with MoveJ, then go down with MoveL.
- Start with 20% speed.
- Blend the points where the robot need not stop.

trap:
- The trapezoid formula used for a very short move.
- MoveL through a singular zone.
- A path that is free for the tool, but not for the elbow.
""", r"""
A move is very short, and the robot never reaches its full speed. Which profile is it? :: Triangular :: Trapezoidal :: Constant speed :: Circular :: d < v²/a.
The arm shakes after each stop. What helps? :: An S-curve with limited jerk, or less acceleration :: More acceleration :: A longer gripper :: MoveL everywhere :: Softer motion.
The robot must put glue along a straight edge. Which move? :: MoveL :: MoveJ :: Any move :: A random path :: Straight and constant speed.
The robot goes from one side of the cell to the other in free space. Which move is the fastest? :: MoveJ :: MoveL :: MoveC :: A stop every 10 mm :: Joints move directly.
You programmed a MoveJ to a point behind a post, and the arm hits the post. Why? :: The tool does not go on a straight line :: The TCP is bent :: The post moved :: MoveJ is always slow :: Add a way point.
What does blending (a zone) do? :: The robot does not stop at the way point, but cuts the corner :: It mixes two parts :: It makes the path longer :: It slows down to zero :: Shorter cycle time.
Joint 1 needs 1.2 s, joint 2 needs 0.8 s. How long does the synchronized move take? :: 1.2 s :: 0.8 s :: 2.0 s :: 1.0 s :: The slowest one.
What does h in A* mean? :: The estimated cost to the goal :: The height of the robot :: The cost so far :: The number of robots :: Heuristic.
What happens in A* when h is 0 everywhere? :: It becomes Dijkstra: right, but it looks at more cells :: It finds no path :: It gets faster :: It finds the longest path :: No guess.
What happens when h is too large? :: The path may not be the shortest :: It never ends :: The robot stops :: Nothing :: Not admissible.
Which planner fits an arm with 6 axes in a narrow cell? :: RRT :: A grid with 1° steps in all axes :: A ruler :: MoveL only :: High dimension.
A mobile robot plans for a point and touches the walls. What was forgotten? :: To make the obstacles larger by the robot radius :: To use radians :: To charge it :: To use MoveC :: Inflation.
What is the weakness of a potential field? :: The robot can get stuck in a local minimum :: It needs a GPU :: It works only in 6D :: It has no goal :: For example in a U-shaped wall.
Path or trajectory: "a line from A to B in 2 s with a soft start"? :: Trajectory :: Path :: Frame :: Workspace :: It includes time.
Which polynomial has zero acceleration at the start and the end? :: Quintic :: Cubic :: Linear :: Constant :: Six conditions.
How does the robot approach a part before it grips it? :: MoveJ to a point above, then slow MoveL down :: Fast MoveJ into the part :: MoveC around it :: It waits :: Safe approach.
The cycle must get 10% shorter. What do you try first? :: Blend way points and use MoveJ in free space :: Remove the gripper :: More payload :: A longer path :: Free changes.
A pick point is exactly under the robot shoulder, and MoveL fails. What is likely? :: A shoulder singularity :: Too much light :: The gripper is open :: The jerk is zero :: Move the table a little.
Why is the peak speed of a cubic move 1.5 times the mean speed? :: It starts and ends at zero, so it must be faster in the middle :: The motor is too large :: The friction :: The gear :: 6s(1 − s) at s = 0.5.
The RRT path has many useless corners. What do you do? :: Smooth it: connect points directly where it is free :: Use it as it is :: Turn off the collision check :: Add noise :: Shortcut.
A glass of water stands on a mobile robot. What do you limit? :: Acceleration and jerk :: The color :: The battery voltage :: The map size :: Soft motion.
Two robots work in the same area. What do you need? :: An interlock for the shared zone :: Two emergency stops only :: The same payload :: One gripper :: Only one inside.
Which test do you do with a new program? :: Slow speed, hand on the enable switch, no part :: Full speed at once :: Alone at night :: Without a fence :: T1 mode.
""")
def tz(d, v, a): return (d / v + v / a, True) if d >= v * v / a else (2 * math.sqrt(d / a), False)
@c.t(6)
def trp(r): d_, v, a = r.choice([.02, .05, .1, .3, .5, .8, 1.2]), r.choice([.5, 1, 1.5, 2]), r.choice([2, 4, 5, 10]); t, k = tz(d_, v, a); return N(r"An axis moves ‹d_› m from rest to rest. The limits are ‹v› m/s and ‹a› m/s². Find the shortest time.", t, [d_ / v + v / a if not k else 2 * math.sqrt(d_ / a), d_ / v, d_ / v + 2 * v / a, math.sqrt(2 * d_ / a)], "s", r"\[\frac{v^2}{a}=‹v*v/a›\ \mathrm m\] ‹'The distance is longer, so it is a trapezoid.' if k else 'The distance is shorter, so it is a triangle.'› \(‹r'\frac{'+str(d_)+'}{'+str(v)+r'}+\frac{'+str(v)+'}{'+str(a)+'}' if k else r'2\sqrt{\frac{'+str(d_)+'}{'+str(a)+'}}'›\) s. The answer is ‹ANS›.")
@c.t(6)
def pkv(r): d_, a = r.choice([.01, .02, .05, .08, .1, .2]), r.choice([2, 4, 5, 8, 10]); return N(r"A short move of ‹d_› m has the acceleration ‹a› m/s² and never reaches the speed limit. Find its peak speed.", math.sqrt(a * d_), [math.sqrt(2 * a * d_), a * d_, math.sqrt(a * d_) / 2, math.sqrt(d_ / a)], "m/s", r"\(\sqrt{‹a›(‹d_›)}\) m/s. The answer is ‹ANS›.")
@c.t(6)
def cub(r): a, b, T_ = r.choice([0, 10, 20, 30]), r.choice([60, 80, 90, 120]), r.choice([1, 2, 4]); s = r.choice([.25, .5, .75, .2, .8]); k = r.random() < .6; v = a + (b - a) * (3 * s * s - 2 * s ** 3); return N(r"A joint goes from ‹a›° to ‹b›° in ‹T_› s with a cubic path (rest to rest). Where is it after ‹sig(s*T_)› s?", v, [a + (b - a) * s if s != .5 else a + (b - a) * .625, a + (b - a) * s * s, (b - a) * (3 * s * s - 2 * s ** 3) if a else v * 1.2, a + (b - a) * 3 * s * s if s < .5 else v - 9], r"^\circ", r"\[s=‹s›,\quad 3s^2-2s^3=‹3*s*s-2*s**3›\] \(‹a›+‹b-a›(‹3*s*s-2*s**3›)\). The answer is ‹ANS›.") if k else N(r"A joint goes from ‹a›° to ‹b›° in ‹T_› s with a cubic path (rest to rest). Find its largest speed.", 1.5 * (b - a) / T_, [(b - a) / T_, 2 * (b - a) / T_, 1.5 * b / T_ if a else 3 * (b - a) / T_, 1.5 * (b - a) * T_ if T_ > 1 else 1.2 * (b - a)], r"^\circ\mathrm{/s}", r"\(\frac32\left(\frac{‹b-a›}{‹T_›}\right)\) °/s. The answer is ‹ANS›.")
@c.t(6)
def syn2(r): A = r.sample([30, 45, 60, 90, 120], 2); V = r.sample([90, 100, 120, 180, 200], 2); T_ = [a / v for a, v in zip(A, V)]; assert abs(T_[0] - T_[1]) > .05; v = max(T_); return N(r"Joint 1 turns ‹A[0]›° (limit ‹V[0]›°/s), and joint 2 turns ‹A[1]›° (limit ‹V[1]›°/s). Ignore the acceleration. How long does the synchronized move take?", v, [min(T_), sum(T_), sum(T_) / 2], "s", r"\[\frac{‹A[0]›}{‹V[0]›}=‹T_[0]›\ \mathrm s,\quad\frac{‹A[1]›}{‹V[1]›}=‹T_[1]›\ \mathrm s\] The slower joint decides. The answer is ‹ANS›.")
@c.t(6)
def lin(r): a, b, u, w = r.randint(1, 5) * 100, r.randint(0, 4) * 50, r.randint(1, 5) * 100, r.randint(0, 6) * 50; assert (a, b) != (u, w) and a != u; s = r.choice([.1, .2, .25, .4, .75]); f = lambda s: f"({a + s * (u - a):g}, {b + s * (w - b):g}) mm"; return Mc(r"The tool goes on a straight line from (‹a›, ‹b›) to (‹u›, ‹w›) mm. Where is it after ‹round(s*100)›% of the way?", pool(s, [1 - s, s + .1, s - .05, s / 2 + .5], f), r"\(x=‹a›+‹s›(‹u-a›)=‹a+s*(u-a)›\) and \(y=‹b›+‹s›(‹w-b›)=‹b+s*(w-b)›\).")
import heapq
def grid(G):
    H, W = len(G), len(G[0]); p = {G[y][x]: (x, y) for y in range(H) for x in range(W) if G[y][x] in "SG"}; q = [(0, p["S"])]; D = {p["S"]: 0}
    while q:
        d, (x, y) = heapq.heappop(q)
        if (x, y) == p["G"]: return d
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + a, y + b)
            if 0 <= n[0] < W and 0 <= n[1] < H and G[n[1]][n[0]] != "#" and d + 1 < D.get(n, 99): D[n] = d + 1; heapq.heappush(q, (d + 1, n))
    return None
@c.t(6)
def astr(r):
    W, H = 7, 5; G = [["." for _ in range(W)] for _ in range(H)]; w = r.randint(2, 4); g = r.choice([0, H - 1]); [G[y].__setitem__(w, "#") for y in range(H) if y != g]; sy, gy = r.randint(1, 3), r.randint(1, 3); G[sy][0] = "S"; G[gy][6] = "G"; r.random() < .5 and G[2].__setitem__(5, "#"); assert "S" in sum(G, []) and "G" in sum(G, []); v = grid(G); assert v; m = 6 + abs(sy - gy); T_ = "\n".join(" ".join(x) for x in G); return I(r"A robot moves on this grid only to the left, right, up and down. # is a wall. ‹cb(T_)› How many steps has the shortest path from S to G?", v, [m, v + 2, v - 2, v + 1], "", r"The wall has one gap in the ‹'top' if g == 0 else 'bottom'› row, so the robot must go there first. The answer is ‹ANS›.")
@c.t(6)
def crv(r): a, R = r.choice([.5, 1, 1.5, 2, 3]), r.choice([.3, .5, .8, 1, 2]); return N(r"A mobile robot may have a sideways acceleration of ‹a› m/s². How fast may it drive in a curve with a radius of ‹R› m?", math.sqrt(a * R), [a * R if a * R != 1 else 2, math.sqrt(a / R) if R != 1 else a * 1.9, math.sqrt(a * R) * 2, a / R if R != 1 else .3], "m/s", r"\(\sqrt{‹a›(‹R›)}\) m/s. The answer is ‹ANS›.")
c.cases(6, "Which command or method do you use: {}?", {"MoveL": "the tool goes the last 50 mm down to the part", "MoveJ": "a fast move from the store to the machine in free space", "MoveC": "a round weld seam", "Blending": "the robot should not stop at a way point above the wall", "A* on a grid": "a cleaning robot looks for the way through a building plan", "RRT": "a 6-axis arm must go around pipes"}, "Use: {k}.")

c.module(7, "Robot control and programming", "Control and ROS 2", "ROS 2 documentation; open notes on robot control", r"""
Build and tune the control loops of a joint
Program a pick-and-place task with states and error handling
Explain nodes, topics, services and tf in ROS 2
Drive a mobile robot along a path
""", r"""
Cascade of a joint :: T:Position loop outside, speed loop inside, current loop innermost. Each inner loop is 5 to 10 times faster.
Joint controller with feedforward :: \tau=K_p(q_d-q)+K_d(\dot q_d-\dot q)+\tau_{ff}
Gravity compensation (one link) :: \tau_g=m\,g\,L\cos\theta
Critical damping :: K_d=2\sqrt{K_p\,J}
Natural frequency of the loop :: \omega_n=\sqrt{\frac{K_p}{J}}
Computed torque :: \boldsymbol\tau=M(q)\,\ddot q_{ref}+C(q,\dot q)\dot q+g(q)
Impedance control :: F=K\,(x_d-x)+D\,(\dot x_d-\dot x)
Pure pursuit :: \delta=\operatorname{atan}\frac{2L\sin\alpha}{l_d}
Delay at a speed :: s=v\,t
""", r"""
# 7.1 The loops of a joint
!cascade | Three loops, one inside the other. | 540
@Cascade of a joint
Tune from the inside to the outside: current, speed, position.
@Joint controller with feedforward
**Feedforward** does the known part: gravity and acceleration. The feedback only corrects the rest.
@Gravity compensation (one link)
where: \theta = angle against the horizontal ; L = distance of the center of mass
@Natural frequency of the loop
@Critical damping
where: J = inertia at the joint
ex: J = 0.5 kg·m², Kp = 200 N·m/rad
$ K_d&=2\sqrt{200(0.5)}=20
ans: no overshoot. The natural frequency is 20 rad/s
For fast arms, the joints disturb each other:
@Computed torque
where: M = inertia matrix ; C = effect of the speeds ; g = gravity

# 7.2 Force and touch
A stiff position loop breaks parts when the hole is 0.1 mm beside. **Impedance control** behaves like a spring and damper:
@Impedance control
Small K: soft, for contact. Large K: exact, for free motion.

# 7.3 Programming
| Way | Remark
| Teach pendant | move by hand, store points
| Lead-through | push a cobot with the hand
| Offline | simulate on the PC, then load
| Text | URScript, RAPID, KRL, Python
A good task is a **state machine**, and each state has an error way:
```
state = "HOME"
while running:
    if state == "HOME":    move_j(home);  state = "LOOK"
    elif state == "LOOK":
        part = camera.find()
        state = "PICK" if part else "WAIT"
    elif state == "PICK":
        move_j(above(part)); move_l(part); grip.close()
        move_l(above(part))
        state = "PLACE" if grip.holding() else "RETRY"
```
Always check: is the part really in the gripper?

# 7.4 ROS 2
| Word | Meaning
| **Node** | one program with one job
| **Topic** | stream of messages: `/scan`, `/cmd_vel`
| **Service** | short question and answer
| **Action** | long task with feedback and cancel: "drive to the goal"
| **tf2** | all frames and their transforms
| **URDF** | description of the robot
| `ros2 topic echo`, `rqt_graph`, RViz, Gazebo | look, draw, simulate
Two large packages do most of the work:
| Package | Job
| **MoveIt 2** | arm: planning and collision check
| **Nav2** | mobile robot: map, plan, drive
**QoS:** use "best effort" for sensor streams and "reliable" for commands. Publisher and subscriber must fit together.

# 7.5 Mobile robots
1. **SLAM** builds a map and finds the own place in it.
2. The global planner finds the way (A*).
3. The local planner avoids people.
4. A path follower steers.
@Pure pursuit
where: L = wheelbase ; l_d = look-ahead distance ; \alpha = angle to the look-ahead point
@Delay at a speed
A camera with 100 ms delay at 2 m/s sees the world 0.2 m too late.

tip: Do it like this
- Log target, real position and current in one plot.
- First gravity compensation, then a small Kp, then Kd.
- Simulate first, then run at 10% speed.

trap:
- A lost network message that leaves the last speed active. Use a **watchdog**.
- `while` loops that wait forever for a sensor.
- Position control into a hard stop.
""", r"""
Which loop of a servo drive is the fastest? :: Current (torque) :: Position :: Speed :: Vision :: Innermost.
In which order do you tune them? :: Current, speed, position :: Position, speed, current :: All together :: Speed only :: Inside to outside.
The arm hangs 3° too low when it stands still. What do you add? :: Gravity compensation or an I part :: A faster camera :: More damping only :: Less Kp :: Constant load.
The joint overshoots and swings at the target. What do you change? :: More Kd (damping) or less Kp :: More Kp :: Less Kd :: More payload :: PD tuning.
The robot must turn a crank with a small error in the taught path. Which control? :: Impedance (soft) control :: Stiff position control :: On-off control :: No control :: Contact.
The Wi-Fi to your robot breaks while it drives. What must happen? :: The robot stops by itself after a short time :: It drives on with the last speed :: It turns forever :: It drives faster :: Watchdog on /cmd_vel.
Which ROS 2 idea fits a laser scanner that sends data all the time? :: Topic :: Service :: Action :: Parameter :: Stream.
Which ROS 2 idea fits "drive to the kitchen" with progress and cancel? :: Action :: Topic :: Service :: Launch file :: Long task.
Which ROS 2 idea fits "reset the counter" with an answer? :: Service :: Topic :: Action :: Bag :: Question and answer.
What does tf2 do? :: Keeps all frames and gives the transform between two of them :: Trains networks :: Draws the map :: Drives the motors :: Transforms.
A subscriber gets no messages, although `ros2 topic list` shows the topic. What do you check? :: QoS settings, message type and domain ID :: The color of the robot :: The payload :: The gear :: Not compatible.
What is a URDF file? :: The description of links and joints :: A log :: A camera picture :: A path :: Robot model.
Which package plans arm motions with a collision check? :: MoveIt 2 :: Nav2 :: tf2 :: rqt :: For arms.
Which package drives a mobile robot to a goal on a map? :: Nav2 :: MoveIt 2 :: OpenCV :: URDF :: Navigation.
What does SLAM do? :: Builds a map and finds the robot in it at the same time :: Closes the gripper fast :: Tunes the PID :: Saves energy :: Localization and mapping.
The gripper closes, but the part fell. The program goes on and places nothing. What is missing? :: A check that the part is held :: A faster robot :: A second robot :: A longer path :: Sensor and error state.
What does a teach pendant's "override 10%" do? :: The robot runs at 10% of the speed :: The payload is 10% :: The path is 10% long :: The accuracy is 10% :: Test mode.
Why do you simulate a cell first? :: To find collisions and the cycle time before you build :: To make it look nice :: Because robots cannot be programmed :: To save the encoder :: Cheap mistakes.
What does feedforward do? :: It gives the known torque before an error appears :: It moves the base :: It reads the camera :: It stores points :: Less error.
A program has `while not sensor:` without a time limit. What is the danger? :: It hangs forever when the sensor fails :: It is too short :: It uses radians :: Nothing :: Add a timeout.
A small look-ahead distance in pure pursuit gives :: swinging about the path :: a slow and cut curve :: no steering :: a shorter wheelbase :: Too aggressive.
How do you record all messages of a test drive in ROS 2? :: `ros2 bag record` :: `ros2 run turtlesim` :: `colcon build` :: `rviz2` :: Play them again later.
A PD loop holds the arm, and you double the payload. What happens to the static error (no I part)? :: It doubles about :: It halves :: It is zero :: It changes the sign :: e = τ/Kp.
""")
@c.t(7)
def grav(r): m, L_, t = r.choice([1, 2, 3, 5]), r.choice([.2, .25, .3, .4]), r.choice([0, 30, 45, 60]); return N(r"A link of ‹m› kg has its center of mass ‹L_› m from the joint. It stands at ‹t›° above the horizontal. Which torque holds it?", m * 9.81 * L_ * cosp(t), [m * 9.81 * L_ * sinp(t) if t not in (0, 45) else m * 9.81 * L_ * .5 if t == 0 else m * 9.81 * L_, m * L_ * cosp(t), m * 9.81 * L_ * cosp(t) * 2, m * 9.81 * L_ if t else m * 9.81], r"N\,m", r"\(‹m›(9.81)(‹L_›)\cos(‹t›^\circ)\) N·m. The answer is ‹ANS›.")
@c.t(7)
def crd(r): J, K = r.choice([(.5, 200), (.1, 90), (.2, 80), (.05, 45), (1, 400), (2, 200), (.25, 64), (.4, 160)]); k = r.random() < .6; return N(r"A joint has an inertia of ‹J› kg·m² and \(K_p\) = ‹K› N·m/rad. ‹'Find the damping gain for critical damping.' if k else 'Find the natural frequency of the loop.'›", 2 * math.sqrt(K * J) if k else math.sqrt(K / J), [math.sqrt(K * J) if k else K / J, math.sqrt(K / J) if k else math.sqrt(K * J), 2 * K * J if k else math.sqrt(K / J) / 6.283, 4 * math.sqrt(K * J) if k else 2 * math.sqrt(K / J)], "" if k else "rad/s", r"\(‹'2' if k else ''›\sqrt{‹f'{K}({J})' if k else r'\frac{'+str(K)+'}{'+str(J)+'}'›}\). The answer is ‹ANS›.")
@c.t(7)
def pdt(r): Kp, Kd, e, w, f = r.choice([50, 80, 100, 200]), r.choice([2, 5, 8, 10]), r.choice([2, 3, 5, 10]), r.choice([-20, 0, 10, 30]), r.choice([0, 3, 5]); a = Kp * math.radians(e) - Kd * math.radians(w) + f; assert a > 0; q = f"The feedforward torque is {f} N·m." if f else "There is no feedforward."; return N(r"A joint controller has \(K_p\) = ‹Kp› N·m/rad and \(K_d\) = ‹Kd› N·m·s/rad. The target stands still. The error is ‹e›°, and the joint turns at ‹str(w).replace('-','−')›°/s. ‹q› Find the torque.", a, [Kp * e - Kd * w + f, Kp * math.radians(e) + Kd * math.radians(w) + f if w else a * 1.6, Kp * math.radians(e) if w or f else a / 3, a * 2], r"N\,m", r"In radians, the error is ‹math.radians(e)›, and the speed is ‹math.radians(w)› rad/s. \(‹Kp›(‹math.radians(e)›)-‹Kd›(‹math.radians(w)›)+‹f›\) N·m. The answer is ‹ANS›.")
@c.t(7)
def imp(r): K, x = r.choice([200, 500, 1000, 2000, 5000]), r.choice([.5, 1, 2, 5, 10]); return N(r"A robot has impedance control with a stiffness of ‹K› N/m. A wall stands ‹x› mm in front of the target. With which force does the robot press when it stands still?", K * x / 1000, [K * x, K / x if K / x != K * x / 1000 else 7, K * x / 2000, K * x / 100], "N", r"\(‹K›(‹x/1000›)\) N. The answer is ‹ANS›.")
@c.t(7)
def dly(r): v, t = r.choice([.5, .8, 1, 1.5, 2, 3]), r.choice([30, 50, 80, 100, 150, 200]); return N(r"A mobile robot drives at ‹v› m/s. The camera picture is ‹t› ms old when the program uses it. How far has the robot moved in this time?", v * t / 1000, [v * t / 100, t / 1000 / v if v != 1 else .02, v / t, v * t / 2000], "m", r"\(‹v›(‹t/1000›)\) m. The answer is ‹ANS›.")
@c.t(7)
def ppq(r): L_, l, a = r.choice([.3, .5, 1, 1.2, 2.5]), r.choice([1, 1.5, 2, 3, 5]), r.choice([5, 10, 15, 20, 30]); v = math.degrees(math.atan(2 * L_ * sinp(a) / l)); assert 1.2 < v < 50; return N(r"A car-like robot has a wheelbase of ‹L_› m. The look-ahead point is ‹l› m away at an angle of ‹a›°. Find the steering angle (pure pursuit).", v, [v / 2, a, math.degrees(math.atan(L_ * sinp(a) / l)) * .7, math.degrees(math.atan(2 * l * sinp(a) / L_))], r"^\circ", r"\(\operatorname{atan}\frac{2(‹L_›)\sin(‹a›^\circ)}{‹l›}\). The answer is ‹ANS›.")
@c.t(7)
def smq(r):
    S_ = {"HOME": ("start", "LOOK"), "LOOK": ("part found", "PICK"), "PICK": ("gripper holds the part", "PLACE"), "PLACE": ("gripper is open", "HOME")}; A = list(S_); s = r.choice(A); T_ = "\n".join(f"{a:<5} : if {b}, go to {n}" for a, (b, n) in S_.items()) + "\nany   : if emergency stop, go to STOP"; k = r.random() < .3; ev = "emergency stop" if k else S_[s][0]; g = "STOP" if k else S_[s][1]; q = r.random() < .3 and not k; e2 = S_[A[(A.index(s) + 2) % 4]][0]; g = s if q else g; W = [x for x in [*A, "STOP"] if x != g]; r.shuffle(W); return Mc(r"A robot program has these states: ‹cb(T_)› The state is ‹s›, and the event is: ‹e2 if q else ev›. What is the next state?", [g, *W[:3]], r"‹'This event has no arrow in this state, so the state stays.' if q else 'Look in the line of the state.' if not k else 'The last line is true for every state.'› The answer is ‹g›.")
c.cases(7, "Which ROS 2 tool or idea do you use: {}?", {"Topic": "the lidar sends 10 scans in a second to three programs", "Action": "the arm moves for 5 s, reports its progress, and you can cancel it", "tf2": "you want a point of the camera frame in the base frame", "RViz": "you want to see the scan, the map and the robot model on the screen", "Gazebo": "you want to test the program without the real robot", "ros2 bag": "you want to play the sensor data of yesterday again"}, "Use: {k}.")

c.module(8, "Industrial applications and safety", "Applications and safety", "Overviews of ISO 10218, ISO/TS 15066, ISO 13849 and ISO 12100", r"""
Plan a robot cell for welding, handling or assembly
Do a risk assessment and choose the protection
Compute safety distances and payback
Commission and maintain a robot
""", r"""
Safety distance of a light curtain :: S=K\,T+C
Separation distance (cobot, simple form) :: S=v_h(T_r+T_s)+v_rT_r+B+C
Payback time :: t=\frac{\text{investment}}{\text{savings each year}}
OEE :: OEE=A\times P\times Q
Robots for a rate :: n=\left\lceil\frac{\text{parts each hour}\times t_{cycle}}{3600\,A}\right\rceil
Welding speed and time :: t=\frac{L}{v}
Heat input of a weld :: Q=\frac{\eta\,V\,I}{v}
Energy of a moving robot part :: E=\tfrac12\,m\,v^2
Risk :: \text{risk}=\text{severity}\times\text{exposure}\times\text{possibility to avoid}
""", r"""
# 8.1 Where robots work
| Job | What matters
| **Welding** | exact seam, fixture, wire, fumes
| **Handling, palletizing** | payload, cycle time, gripper
| **Machine tending** | interface to the machine: door, chuck, ready
| **Assembly** | force control, exact feeding of parts
| **Painting** | path, explosion protection
| **Inspection** | camera, light, software
@Welding speed and time
@Heat input of a weld
where: \eta = efficiency of the process ; V, I = voltage and current ; v = welding speed

# 8.2 Planning a cell
!cell | A robot cell with a fence, a door and a light curtain. | 480
1. Take the parts, the rate and the place.
2. Choose robot and gripper. Check reach and payload in a simulation.
3. How do the parts come and go? **Feeding** often costs more than the robot.
4. Do the risk assessment, and choose the protection.
5. Test at the maker (FAT), then on site (SAT), then train the people.
@Robots for a rate
@OEE
where: A = availability ; P = performance ; Q = quality, as decimals
@Payback time

# 8.3 Risk assessment (ISO 12100)
@Risk
Find each danger: hit, squeeze, cut, burn, electric shock, falling parts. Do not forget **teaching, cleaning and repair**.
@Energy of a moving robot part
Then reduce the risk in this order:
1. Safe design: smaller speed, rounder tool, less force.
2. Technical protection: fence, door switch, light curtain, scanner.
3. Information: signs, training, gloves.

# 8.4 Protection
| Mode | Speed | Fence
| **T1** (teach) | at most 250 mm/s, with the enable switch | open, one trained person
| T2 | full speed, with the enable switch | only for testing
| **Automatic** | full | closed
The **enable switch** has three positions: free = stop, middle = run, pressed hard = stop.
@Safety distance of a light curtain
where: K = 1600 mm/s for walking, 2000 mm/s for a hand ; T = time until everything stands still ; C = extra distance
Safety functions of robots need PL d, category 3 (ISO 10218).

# 8.5 Cobots (ISO/TS 15066)
| Method | Idea
| Safety-rated stop | the robot stops when somebody is in the zone
| Hand guiding | a person leads the robot
| **Speed and separation** | slower when somebody comes near
| **Power and force limiting** | a touch does not hurt
@Separation distance (cobot, simple form)
where: v_h = speed of the person ; T_r, T_s = reaction and stopping time ; v_r = robot speed ; B = braking distance
**A cobot with a knife is not safe.** The whole application must be checked: tool, part, and speed.

# 8.6 Keep it running
- Back up the programs. Change the **encoder batteries** before they are empty, or the robot loses its zero position.
- Grease in the gears after the hours in the manual. Look at the cables: they break first.
- Lockout before you go in. Release air pressure, and support the arm: the brakes can be opened by hand.

tip: Do it like this
- Watch the manual work for one hour before you plan.
- Put the reset button outside, with a view into the whole cell.
- Measure the real stopping time.

trap:
- "It is a cobot, so no risk assessment."
- A reset button that can be reached from inside.
- Somebody works alone in the cell at full speed.
""", r"""
A cobot holds a sharp knife. Is it safe without protection? :: No, the tool makes it dangerous :: Yes, it is a cobot :: Yes, at any speed :: Yes, if it is new :: Check the application.
What is the speed limit in T1 mode? :: 250 mm/s :: 2500 mm/s :: 25 mm/s :: 1 m/s :: For teaching with open protection.
You let go of the enable switch in T1. What happens? :: The robot stops :: Nothing :: It runs faster :: It goes home :: Dead man's switch.
You are frightened and press the enable switch very hard. What happens? :: The robot stops too :: It runs at full speed :: Nothing :: The gripper opens :: Third position.
Where must the reset button of a cell be? :: Outside, with a view into the whole cell :: Inside, near the robot :: In the office :: On the gripper :: Nobody may be inside.
The door of the cell is opened in automatic mode. What must happen? :: The robot stops in a safe way :: It goes on :: It moves slowly by software only :: A lamp blinks :: Interlock.
Which step comes first in risk reduction? :: Make the design safe :: Hang signs :: Give gloves :: Train people :: ISO 12100.
What is the first document of a safe cell? :: The risk assessment :: The invoice :: The program :: The color plan :: Before you build.
After a holiday, the robot shows "position lost" on all axes. What was forgotten? :: The encoder batteries :: The grease :: The payload :: The fence :: Then calibrate the zero marks.
Which part of a robot breaks most often? :: Cables and hoses that bend :: The base :: The paint :: The name plate :: Check them.
Parts come in a mixed heap. What is the difficult part of this cell? :: Feeding: bin picking with a 3D camera :: The base plate :: The emergency stop :: The power supply :: Often the largest cost.
Which application needs explosion protection? :: Painting with solvents :: Palletizing of stones :: Assembly of phones :: Milling of steel with oil only :: Ex area.
Your robot waits 6 s in each cycle for the machine. Does a faster robot help? :: No, the machine is the bottleneck :: Yes, very much :: Yes, two times :: Only at night :: Look at the whole line.
What do FAT and SAT mean? :: Tests at the maker and on site :: Two robot types :: Two encoders :: Speeds :: Factory and site acceptance test.
What does "power and force limiting" allow? :: A touch between robot and person without injury :: More payload :: Work without a controller :: A knife as a tool :: Limits of ISO/TS 15066.
A laser scanner sees a person at 3 m and the robot gets slower, at 1 m it stops. Which method is it? :: Speed and separation monitoring :: Hand guiding :: Power limiting only :: Lockout :: Zones.
What must you do before you change the gripper inside the cell? :: Lockout, release the air pressure, and support the arm :: Press pause on the screen :: Work fast :: Wear a helmet only :: Zero energy.
Is pressing "pause" on the pendant a safe state for repair? :: No, it is only a program stop :: Yes :: Yes, for 10 minutes :: Yes, if the light is green :: Use lockout.
A palletizing robot throws a box in an emergency stop. What was wrong in the design? :: The gripper loses its force when the power goes :: The box was too light :: The fence was yellow :: The robot was too slow :: Use a spring or a check valve.
Which numbers does OEE multiply? :: Availability, performance, quality :: Speed, payload, reach :: Cost, time, people :: Voltage, current, power factor :: 0.9 · 0.95 · 0.99.
The investment is paid back in 1.5 years. What does it mean? :: The savings of 1.5 years equal the investment :: The robot works for 1.5 years :: The loan is free :: The robot costs 1.5 times more :: Simple payback.
Two robots share one zone. How do you avoid a crash? :: A signal: only one may enter :: Hope :: A faster robot :: The same program for both :: Interlock.
Who may enter a cell in T1 mode? :: Only trained persons who hold an enable switch :: Everybody :: Visitors with a badge :: The cleaning team alone :: Training.
""")
@c.t(8)
def lcs(r): T_, C_, K = r.choice([200, 300, 400, 500, 600]), r.choice([128, 850, 48]), r.choice([1600, 2000]); return N(r"A robot and its safety system need ‹T_› ms to stop. K = ‹K› mm/s and C = ‹C_› mm. How far from the danger must the light curtain stand?", K * T_ / 1000 + C_, [K * T_ / 1000, abs(K * T_ / 1000 - C_) + 1, K * T_ / 500 + C_, C_ * 2 + 100], "mm", r"\(‹K›(‹T_/1000›)+‹C_›\) mm. The answer is ‹ANS›.")
@c.t(8)
def pay(r): I_, s = r.choice([1.2, 1.8, 2.4, 3, 4.5]), r.choice([.6, .8, 1, 1.5, 2]); o = r.choice([.1, .2, .3]); return N(r"A robot cell costs ₱‹I_› million. It saves ₱‹s› million a year in work, but needs ₱‹o› million a year for energy and service. Find the simple payback time.", I_ / (s - o), [I_ / s, I_ / (s + o), (I_ + o) / s, I_ * (s - o)], "years", r"\(\frac{‹I_›}{‹s›-‹o›}\) years. The answer is ‹ANS›.")
@c.t(8)
def oee(r): a, p, q = r.choice([85, 90, 95]), r.choice([80, 90, 95]), r.choice([95, 98, 99]); return N(r"A cell has an availability of ‹a›%, a performance of ‹p›% and a quality of ‹q›%. Find its OEE.", a * p * q / 1e4, [min(a, p, q), (a + p + q) / 3, a * p / 100, a + p + q - 200], r"\%", r"\(‹a/100›(‹p/100›)(‹q/100›)\times100\). The answer is ‹ANS›.")
@c.t(8)
def nrob(r): q, t, a = r.choice([120, 200, 300, 450, 600]), r.choice([8, 12, 15, 20, 25]), r.choice([.8, .85, .9]); x = q * t / (3600 * a); v = math.ceil(x); assert abs(x - round(x)) > .03; return I(r"A line needs ‹q› parts in an hour. One robot needs ‹t› s for a part, and its availability is ‹round(a*100)›%. How many robots do you need?", v, [v + 1, max(1, v - 1) if v > 1 else 3, v + 2, v * 2 + 1], "", r"\(\frac{‹q›(‹t›)}{3600(‹a›)}=‹x›\). Round up. The answer is ‹ANS›.")
@c.t(8)
def weld(r): L_, v, n_ = r.choice([120, 250, 400, 600, 900]), r.choice([5, 6, 8, 10, 12]), r.choice([1, 2, 4]); return N(r"A robot makes ‹'one weld' if n_ == 1 else str(n_)+' welds'› of ‹L_› mm at ‹v› mm/s. Between and before the welds, it needs 2 s for each one to move. Find the total time.", n_ * (L_ / v + 2), [n_ * L_ / v, L_ / v + 2 if n_ > 1 else L_ / v * 2, n_ * (L_ / v + 4), n_ * L_ * v / 1000], "s", r"\(‹n_›\left(\frac{‹L_›}{‹v›}+2\right)\) s. The answer is ‹ANS›.")
@c.t(8)
def heat(r): V, A_, v = r.choice([18, 20, 22, 24]), r.choice([120, 150, 180, 200]), r.choice([5, 6, 8, 10]); return N(r"A MIG weld runs with ‹V› V and ‹A_› A at ‹v› mm/s. The efficiency is 80%. Find the heat input.", .8 * V * A_ / v / 1000, [V * A_ / v / 1000, .8 * V * A_ * v / 1e5, .8 * V * A_ / v / 100, .4 * V * A_ / v / 1000], "kJ/mm", r"\(\frac{0.8(‹V›)(‹A_›)}{‹v›}\) J/mm. The answer is ‹ANS›.")
@c.t(8)
def kin(r): m, v = r.choice([5, 10, 20, 50, 200]), r.choice([.25, .5, 1, 2]); k = r.random() < .5; return N(r"A robot arm with its load has a moving mass of ‹m› kg at ‹v› m/s. Find its kinetic energy.", m * v * v / 2, [m * v * v, m * v / 2 if v != 1 else m * 2, m * v if v != .5 else m, m * v * v / 4], "J", r"\(\frac12(‹m›)(‹v›)^2\) J. The answer is ‹ANS›.")
@c.t(8)
def ssm(r): vh, Tr, Ts, vr, B_ = 1.6, r.choice([.1, .15, .2]), r.choice([.2, .3, .4]), r.choice([.25, .5, 1, 1.5]), r.choice([.05, .1, .2]); C_ = r.choice([.1, .2]); v = vh * (Tr + Ts) + vr * Tr + B_ + C_; return N(r"A person walks at 1.6 m/s to a robot. The reaction time is ‹Tr› s, the stopping time ‹Ts› s, the robot speed ‹vr› m/s, the braking distance ‹B_› m, and the extra distance ‹C_› m. Find the smallest separation distance.", v, [vh * (Tr + Ts), vh * (Tr + Ts) + B_ + C_, vh * Ts + vr * Tr + B_, v * 1.5], "m", r"\(1.6(‹Tr›+‹Ts›)+‹vr›(‹Tr›)+‹B_›+‹C_›\) m. The answer is ‹ANS›.")
c.cases(8, "Which protection or action is right: {}?", {"Lockout and tagout": "somebody must repair the gripper inside the cell", "Interlocked door": "people enter the cell once in an hour to take out parts", "Light curtain": "a person puts a new part on the table every 20 s", "Safety laser scanner": "a mobile robot drives in a hall with people", "Speed limit of 250 mm/s": "a technician teaches points inside the fence", "Risk assessment": "you plan a cell with a new cobot"}, "The answer is: {k}.")
