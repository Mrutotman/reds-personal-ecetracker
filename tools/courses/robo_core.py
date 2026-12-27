from kit import *
from aic_core import eng, E_
c = Course("robo", "ECEN 453", "Robotics Technology",
           "Open references: open course notes on robotics; ROS 2 documentation; overviews of ISO 10218 and ISO/TS 15066",
           "A hands-on course with the real tools: drive a rover and an arm in ROS 2 and Gazebo, find objects with OpenCV, build maps and navigate with Nav2. Eight labs and one final project.", 453, "RB")
ENV.update(eng=eng)
def d2(x): return f"{x:.4g}".replace("-", "−")
def pool(right, W, f=str):
    o = [f(right)]
    for w in W:
        if f(w) not in o: o.append(f(w))
    assert len(o) >= 4; return o[:4]
def cosp(a): return round(math.cos(math.radians(a)), 12) + 0.0
def sinp(a): return round(math.sin(math.radians(a)), 12) + 0.0
ENV.update(cosp=cosp, sinp=sinp)
