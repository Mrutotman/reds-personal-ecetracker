* Lab 5 - Miller effect
* Simple 0.18 um style models for hand work (level 1, use L = 1 um or more)
.model n18 nmos (level=1 vto=0.45 kp=300u gamma=0.4 phi=0.8 lambda=0.1 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
.model p18 pmos (level=1 vto=-0.45 kp=70u gamma=0.4 phi=0.8 lambda=0.12 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
VDD vdd 0 1.8
VIN s 0 DC 0.7 AC 1
RS s g 10k
M1 out g 0 0 n18 W=10u L=1u
RD vdd out 8k
CF g out 100f
.control
ac dec 50 1k 10g
meas ac av find vm(out) at=1k
let lim = av/sqrt(2)
meas ac f3 when vm(out)=lim fall=1
plot db(v(out))
.endc
.end
