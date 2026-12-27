* Lab 1 - transfer curve of an inverter
* Simple 0.18 um style models for hand work (level 1)
.model n18 nmos (level=1 vto=0.45 kp=300u gamma=0.4 phi=0.8 lambda=0.1 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
.model p18 pmos (level=1 vto=-0.45 kp=70u gamma=0.4 phi=0.8 lambda=0.12 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
.param WP=1u
VDD vdd 0 1.8
VIN in 0 0
MN out in 0 0 n18 W=1u L=0.18u
MP out in vdd vdd p18 W={WP} L=0.18u
.control
dc VIN 0 1.8 0.001
meas dc vm when v(out)=v(in)
let g = deriv(v(out))
meas dc vil when g=-1 cross=1
meas dc vih when g=-1 cross=2
meas dc voh_ find v(out) when g=-1 cross=1
meas dc vol_ find v(out) when g=-1 cross=2
plot v(out) v(in)
.endc
.end
