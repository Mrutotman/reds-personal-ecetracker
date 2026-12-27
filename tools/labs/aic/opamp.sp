* Lab 6 - two-stage op-amp, open loop
* Simple 0.18 um style models for hand work (level 1, use L = 1 um or more)
.model n18 nmos (level=1 vto=0.45 kp=300u gamma=0.4 phi=0.8 lambda=0.1 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
.model p18 pmos (level=1 vto=-0.45 kp=70u gamma=0.4 phi=0.8 lambda=0.12 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
.param CC=1p RZ=1
VDD vdd 0 1.8
VCM cm 0 1.0
VD d 0 DC 0 AC 1
* large L and C close the loop for DC only
ED ip cm d 0 1
LFB out in 1g
CFB in cm 1
M1 x  in s 0 n18 W=20u L=1u
M2 y  ip s 0 n18 W=20u L=1u
M3 x  x vdd vdd p18 W=40u L=1u
M4 y  x vdd vdd p18 W=40u L=1u
M5 s  b 0 0 n18 W=20u L=1u
M8 b  b 0 0 n18 W=20u L=1u
IB vdd b 100u
M6 out y vdd vdd p18 W=160u L=1u
M7 out b 0 0 n18 W=40u L=1u
RC1 y z {RZ}
CC1 z out {CC}
CL out 0 2p
.control
ac dec 50 10 10g
meas ac av find vm(out) at=10
meas ac fu when vm(out)=1 fall=1
let phase = 180/pi*cph(v(out))
meas ac ph find phase at=fu
plot db(v(out)) phase
.endc
.end
