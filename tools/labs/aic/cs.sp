* Lab 4 - common source with a PMOS current source
* Simple 0.18 um style models for hand work (level 1, use L = 1 um or more)
.model n18 nmos (level=1 vto=0.45 kp=300u gamma=0.4 phi=0.8 lambda=0.1 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
.model p18 pmos (level=1 vto=-0.45 kp=70u gamma=0.4 phi=0.8 lambda=0.12 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
VDD vdd 0 1.8
VIN in 0 DC 0.6961 AC 1
M1 out in 0 0 n18 W=10u L=1u
M2 out p vdd vdd p18 W=40u L=1u
M3 p p vdd vdd p18 W=40u L=1u
IREF p 0 100u
.control
dc VIN 0.5 0.9 0.0002
meas dc vin_mid when v(out)=0.9
let gain = deriv(v(out))
meas dc gmid find gain when v(out)=0.9
plot v(out)
.endc
.end
