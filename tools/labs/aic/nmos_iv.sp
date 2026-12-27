* Lab 2 - curves of one NMOS
* Simple 0.18 um style models for hand work (level 1, use L = 1 um or more)
.model n18 nmos (level=1 vto=0.45 kp=300u gamma=0.4 phi=0.8 lambda=0.1 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
.model p18 pmos (level=1 vto=-0.45 kp=70u gamma=0.4 phi=0.8 lambda=0.12 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
VG g 0 0.8
VD d 0 1.2
VB b 0 0
M1 d g 0 b n18 W=10u L=1u
.control
dc VG 0 1.8 0.01
let id = -i(VD)
meas dc id_060 find id at=0.60
meas dc id_080 find id at=0.80
meas dc id_081 find id at=0.81
plot id
.endc
.end
