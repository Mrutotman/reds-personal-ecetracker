* Lab 8: charger for one lithium cell with 3000 mAh: constant current, then constant voltage.   ngspice charger.sp
* One second in the simulation is one minute in reality.
* ================= your work =================
.param RSET=1200 RA=100k RB=120k RTERM=2k
* =============================================
* The chip: charge current = 1200 V / RSET. End voltage = 2.5 V (1 + RA/RB). It stops when the current is below 1200 V / RSET * 800 / RTERM.
.param Q=3.0 ICC={1200/RSET} VEND={2.5*(1+RA/RB)} ITERM={ICC*800/RTERM}
Rm1 m1 0 {ICC}
Rm2 m2 0 {VEND}
Rm3 m3 0 {ITERM}
* cell: state of charge = V(soc), open-circuit voltage as a curve, inner resistance 60 mOhm
Bsoc 0 soc I = I(Vm)/Q/60
Csoc soc 0 1 IC=0.1
Rsoc soc 0 1e9
Bocv ocv 0 V = 3.0 + 0.75*V(soc) + 0.45*(1-exp(-min(V(soc),2)*18)) + 0.02*V(soc)^8*(V(soc)>0?1:0)
Rcell bat ocv 60m
* charger: current source with limit by the voltage loop, and a memory "finished"
Bch 0 out I = V(fin) > 0.5 ? 0 : min({ICC}, max(0, ({VEND} - V(bat))*40))
Vm out bat 0
Bfin 0 fin I = (time > 5 && I(Vm) < {ITERM}) ? 5 : 0
Cfin fin 0 1 IC=0
Rfin fin 0 1e6
.options method=gear
.tran 0.1 260 0 0.1 UIC
.control
let ok = 1
run
let i = i(Vm)
let vb = v(bat)
meas tran icc MAX i from=2 to=20
meas tran vmax MAX vb from=1 to=250
meas tran tcv WHEN vb=4.18 RISE=1
meas tran tend WHEN v(fin)=0.5 RISE=1
meas tran socend FIND v(soc) AT=255
if icc < 1.42 | icc > 1.58
  let ok = 0
  echo the charge current must be 0.5C = 1.5 A
end
if vmax < 4.17
  let ok = 0
  echo the end voltage is too low: the cell stays partly empty
end
if vmax > 4.23
  let ok = 0
  echo DANGER: the end voltage is above 4.23 V
end
if @Rm3[resistance] < 0.13 | @Rm3[resistance] > 0.17
  let ok = 0
  echo the charger must stop at 0.05C = 0.15 A
end
if ok = 1
  echo CODE 2706
end
if $?batchmode = 0
  plot i vb
end
.endc
.end
