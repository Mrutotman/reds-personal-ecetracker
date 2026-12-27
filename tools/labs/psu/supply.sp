* Lab 1: a finished 12 V supply in a box. Measure it like a factory.   ngspice supply.sp
* ================= your work: the load =================
.param IL=0
* =======================================================
.subckt box out gnd
Vr  a gnd DC 12.1
Rs  a b 12m
Ls  b c 60n
Cs  c d 940u IC=12
Re  d gnd 14m
Bl  c out V = 0.0035*I(Bl) + (I(Bl) > 6.2 ? (I(Bl)-6.2)*20 : 0)
Vn1 r1 0 SIN(0 0.045 120)
Vn2 r2 0 PULSE(-0.02 0.02 0 4u 4u 1u 10u)
Bn  gnd e I = (V(r1)+V(r2))/12m
Re2 e gnd 1meg
Bi  gnd c I = (V(r1)*0.35+V(r2)*0.6)/14m
.ends
X1 out 0 box
Iload out 0 {IL}
.options method=gear
.tran 0.5u 45m 25m 0.5u
.control
run
meas tran vavg AVG v(out) from=28m to=45m
meas tran vmax MAX v(out) from=28m to=45m
meas tran vmin MIN v(out) from=28m to=45m
let ripple_mV = (vmax - vmin)*1000
print ripple_mV
if $?batchmode
else
plot v(out)
end
.endc
.end
