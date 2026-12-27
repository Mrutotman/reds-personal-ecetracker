* Lab 5 - 6T SRAM cell, read of a 0
* Simple 0.18 um style models for hand work (level 1)
.model n18 nmos (level=1 vto=0.45 kp=300u gamma=0.4 phi=0.8 lambda=0.1 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
.model p18 pmos (level=1 vto=-0.45 kp=70u gamma=0.4 phi=0.8 lambda=0.12 tox=4.1n cgso=0.3n cgdo=0.3n cj=1m cjsw=0.2n)
.param WD=0.6u WA=0.3u WU=0.25u
VDD vdd 0 1.8
VWL wl 0 PULSE(0 1.8 0.2n 20p 20p 2n 5n)
MD1 q  qb 0 0 n18 W={WD} L=0.18u
MU1 q  qb vdd vdd p18 W={WU} L=0.18u
MD2 qb q  0 0 n18 W={WD} L=0.18u
MU2 qb q  vdd vdd p18 W={WU} L=0.18u
MA1 bl  wl q  0 n18 W={WA} L=0.18u
MA2 blb wl qb 0 n18 W={WA} L=0.18u
CBL  bl  0 100f
CBLB blb 0 100f
.ic v(q)=0 v(qb)=1.8 v(bl)=1.8 v(blb)=1.8
.control
tran 1p 3n uic
meas tran bump max v(q) from=0.25n to=2n
meas tran t100 trig v(wl) val=0.9 rise=1 targ v(bl) val=1.7 fall=1
meas tran qb_end find v(qb) at=2n
plot v(q) v(qb) v(bl) v(wl)
.endc
.end
