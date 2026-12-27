* Lab 7 - bandgap reference (B1 is an op-amp with a gain of 1000)
.model qp pnp (is=2e-17 bf=50 eg=1.12 xti=3)
.param R1=5.4k R2=40k
B1  vref 0 V = 1.2 + 2*tanh(500*(v(a)-v(b)))
R2a vref a {R2}
R2b vref b {R2}
R1x b  e2 {R1}
Q1 0 0 a  qp 1
Q2 0 0 e2 qp 8
.nodeset v(vref)=1.2 v(a)=0.7 v(b)=0.7
.control
dc temp -40 125 1
meas dc v_cold find v(vref) at=-40
meas dc v_room find v(vref) at=27
meas dc v_hot  find v(vref) at=125
meas dc vmax max v(vref)
meas dc vmin min v(vref)
let ptat = v(b)-v(e2)
meas dc dvbe find ptat at=27
plot v(vref)
.endc
.end
