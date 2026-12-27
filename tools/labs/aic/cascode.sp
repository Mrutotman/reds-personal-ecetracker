* Lab 3 - cascode mirror
* Simple 0.18 um style models for hand work (level 1, use L = 1 um or more)
.model n18 nmos (level=1 vto=0.45 kp=300u gamma=0.4 phi=0.8 lambda=0.1 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
.model p18 pmos (level=1 vto=-0.45 kp=70u gamma=0.4 phi=0.8 lambda=0.12 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
VDD vdd 0 1.8
IREF vdd a 100u
M3 a a b 0 n18 W=10u L=1u
M1 b b 0 0 n18 W=10u L=1u
M2 c b 0 0 n18 W=10u L=1u
M4 out a c 0 n18 W=10u L=1u
VOUT out 0 1.5
.control
dc VOUT 0 1.8 0.01
let iout = -i(VOUT)
meas dc i_12 find iout at=1.2
meas dc i_16 find iout at=1.6
plot iout
.endc
.end
