* Lab 2 - NAND2: one input switches, the other is high
* Simple 0.18 um style models for hand work (level 1)
.model n18 nmos (level=1 vto=0.45 kp=300u gamma=0.4 phi=0.8 lambda=0.1 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
.model p18 pmos (level=1 vto=-0.45 kp=70u gamma=0.4 phi=0.8 lambda=0.12 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
.param WN=1u WP=4.3u
VDD vdd 0 1.8
VA a 0 PULSE(0 1.8 0.2n 10p 10p 1n 2n)
VB b 0 1.8
MNA out a x 0 n18 W={WN} L=0.18u
MNB x   b 0 0 n18 W={WN} L=0.18u
MPA out a vdd vdd p18 W={WP} L=0.18u
MPB out b vdd vdd p18 W={WP} L=0.18u
CL out 0 20f
.control
tran 0.5p 4n
meas tran tphl trig v(a) val=0.9 rise=1 targ v(out) val=0.9 fall=1
meas tran tplh trig v(a) val=0.9 fall=1 targ v(out) val=0.9 rise=1
plot v(a) v(out)
.endc
.end
