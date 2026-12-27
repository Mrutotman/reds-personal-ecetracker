* Lab 1 - delay of an inverter
* Simple 0.18 um style models for hand work (level 1)
.model n18 nmos (level=1 vto=0.45 kp=300u gamma=0.4 phi=0.8 lambda=0.1 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
.model p18 pmos (level=1 vto=-0.45 kp=70u gamma=0.4 phi=0.8 lambda=0.12 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
.param WP=4.3u CL=20f
VDD vdd 0 1.8
VIN in 0 PULSE(0 1.8 0.2n 10p 10p 1n 2n)
MN out in 0 0 n18 W=1u L=0.18u
MP out in vdd vdd p18 W={WP} L=0.18u
CL out 0 {CL}
.control
tran 0.5p 4n
meas tran tphl trig v(in) val=0.9 rise=1 targ v(out) val=0.9 fall=1
meas tran tplh trig v(in) val=0.9 fall=1 targ v(out) val=0.9 rise=1
meas tran q integ i(VDD) from=0.2n to=2.2n
plot v(in) v(out)
.endc
.end
