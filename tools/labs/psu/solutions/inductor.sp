* Lab 5: your own inductor on a ferrite core with an air gap, inside a buck converter 24 V to 12 V, 5 A, 150 kHz.   ngspice inductor.sp
* ================= your work =================
.param N=14 gap=0.45 Acu=1.0
* =============================================
* N: turns. gap: air gap in mm. Acu: copper area of the wire in mm2
* Core: effective area 52 mm2, path 57 mm, permeability 2000, window 60 mm2, mean turn 52 mm. The ferrite saturates at about 0.38 T.
.param Ae=52e-6 le=57e-3 mu0=1.2566e-6 ur=2000 RCU={0.0172*0.052*N/Acu}
.subckt core a b
Vs a m 0
Rw m w {RCU}
* flux = integral of the voltage / N, B = flux / area
Bp 0 p I = V(w,b)/N/Ae*1e-3
Cp p 0 1m IC=0.2
Rp p 0 1e9
* current from Ampere: N I = B gap/mu0 + H le, with saturation of the ferrite
Bi w b I = (V(p)*gap*1e-3/mu0 + V(p)*le/(mu0*ur) + 3000*le*sgn(V(p))*(abs(V(p))/0.38)^12)/N
Rx w b 20k
.ends
.param fs=150k T={1/fs}
Vin in 0 24
Rfill q1 0 {N}
Racu q1 0 {Acu}
Vg g 0 PULSE(0 5 0 10n 10n {0.515*T} {T})
S1 in sw g 0 SWM
D1 0 sw DM
X1 sw out core
C1 out 0 220u IC=12
Rload out 0 2.4
.model SWM SW(RON=20m ROFF=1meg VT=2.5 VH=0.5)
.model DM D(IS=1u N=1.05 RS=15m)
.options method=gear
.tran 20n 4m 3.9m 20n UIC
.control
let ok = 1
run
let il = i(v.x1.vs)
meas tran ipk MAX il from=3.9m to=4m
meas tran ipp PP il from=3.9m to=4m
meas tran irms RMS il from=3.9m to=4m
meas tran bmax MAX v(x1.p) from=3.9m to=4m
let nn = @rfill[resistance]
let acu = @racu[resistance]
let fill = 100*nn*acu/60
print fill
if bmax > 0.32
  let ok = 0
  echo the flux density is above 0.32 T: near saturation
end
if ipp > 2.2
  let ok = 0
  echo the ripple is above 2.2 A: more inductance
end
if irms > 5.2*acu
  let ok = 0
  echo the wire has more than 5.2 A for each mm2
end
if fill > 40
  let ok = 0
  echo the winding does not fit: more than 40% of the window is copper
end
if ok = 1
  echo CODE 7345
end
if $?batchmode = 0
  plot il v(x1.p)*10
end
.endc
.end
