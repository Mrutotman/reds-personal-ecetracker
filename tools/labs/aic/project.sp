* Final project - OTA to a specification
* Simple 0.18 um style models for hand work (level 1, use L = 1 um or more)
.model n18 nmos (level=1 vto=0.45 kp=300u gamma=0.4 phi=0.8 lambda=0.1 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
.model p18 pmos (level=1 vto=-0.45 kp=70u gamma=0.4 phi=0.8 lambda=0.12 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
VDD vdd 0 1.8
VCM cm 0 1.0
VD  d  0 DC 0 AC 1
EP ip cm d 0 0.5
EN in cm d 0 -0.5
M1 x   ip s 0 n18 W=20u L=1u
M2 out in s 0 n18 W=20u L=1u
M3 x   x vdd vdd p18 W=20u L=1u
M4 out x vdd vdd p18 W=20u L=1u
M5 s   b 0 0 n18 W=30u L=1u
M6 b   b 0 0 n18 W=20u L=1u
IB vdd b 40u
CL out 0 2p
.control
op
print -i(VDD) v(s) v(out)
ac dec 20 10 1g
meas ac av find vm(out) at=100
meas ac gbw when vm(out)=1 fall=1
plot db(v(out))
.endc
.end
