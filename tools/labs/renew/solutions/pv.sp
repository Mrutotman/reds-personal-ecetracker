* Lab 2: a solar module with 60 cells and 3 bypass diodes, 25 C and 1000 W/m2.   ngspice pv.sp
* Data sheet: Voc = 37.6 V, Isc = 9.20 A, Vmp = 31.0 V, Imp = 8.65 A
* ================= your work =================
.param I0=6.5e-10 RS=0.19 SHADE=0 BYPASS=1
* =============================================
* I0: dark current of the cells. RS: series resistance of the module. SHADE: 0 to 1, for one single cell. BYPASS: 1 = diodes are there, 0 = not
.param IL=9.205 RSH=9
.subckt string p n NC=20
IS n m {IL}
D1 m n DS
.model DS D(IS={I0} N={1.04*NC})
R1 m n {RSH*NC}
R2 m p {RS/60*NC}
.ends
.subckt cell p n
I1 n m {IL*(1-SHADE)}
D1 m n DC
.model DC D(IS={I0} N=1.04 BV=14 IBV=10m)
R1 m n {RSH}
R2 m p {RS/60}
.ends
Xa m3 m2 string NC=20
Xb m2 m1 string NC=20
Xc m1 c string NC=19
Xd c 0 cell
D1 m2 m3 DBY area={BYPASS}
D2 m1 m2 DBY area={BYPASS}
D3 0 m1 DBY area={BYPASS}
.model DBY D(IS=1e-7 N=1.05 RS=5m)
Vo m3 0 0
.temp 25
.control
let ok = 1
let voc = 0
dc Vo 0 38 0.02
let i = i(Vo)
let p = v(m3)*i
meas dc isc FIND i AT=0
meas dc voc WHEN i=0 FALL=1
meas dc pmax MAX p
meas dc vmp MAX_AT p
let imp = pmax/vmp
let loss_cell = -v(c)*i
meas dc heat_cell MAX loss_cell
print imp
if abs(voc - 37.6) > 0.15 | abs(pmax - 268.2) > 2 | abs(vmp - 31) > 0.35
  let ok = 0
  echo the model does not fit the data sheet (or the module is in the shade)
end
if ok = 1
  echo CODE 7260
end
if $?batchmode = 0
  plot i vs v(m3)
end
.endc
.end
