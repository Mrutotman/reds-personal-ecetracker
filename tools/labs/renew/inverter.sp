* Lab 7: inverter 400 V DC to 230 V, 60 Hz, 3 kW, with an LCL filter. Switching with 16 kHz.   ngspice inverter.sp
* ================= your work =================
.param M=0.7 L1=0.4m C=0.47u L2=0.05m RD=1
* =============================================
* M: modulation (height of the sine, 1 = full). L1: inductor at the bridge. C with damping RD. L2: inductor at the output
.param fs=16k T={1/fs}
Vsin s 0 SIN(0 {M} 60)
Vtri t 0 PULSE(-1 1 0 {T/2-20n} {T/2-20n} 20n {T})
* unipolar switching: two legs with the sine and its negative
Ba a 0 V = V(s) > V(t) ? 400 : 0
Bb b 0 V = -V(s) > V(t) ? 400 : 0
Rba a a1 40m
L1 a1 x {L1} IC=0
Rx x x1 {RD}
C1 x1 b {C} IC=0
L2 x o {L2} IC=0
R2 o o1 30m
Rload o1 b 17.63
.options method=gear reltol=2e-3
.tran 0.2u 66.7m 33.35m 0.2u UIC
.control
let ok = 1
run
let vo = v(o1,b)
let il = i(L1)
meas tran vrms RMS vo from=33.35m to=66.683m
fourier 60 vo
let thdv = 0
let k = 2
let h1 = fourier11[1][1]
while k < 10
  let thdv = thdv + fourier11[1][k]^2
  let k = k + 1
end
* the ripple above the 9th harmonic: total minus the harmonics
let rest = sqrt(abs(2*vrms^2 - h1^2))
let thd = 100*rest/h1
meas tran ipk MAX il from=33.35m to=66.683m
meas tran ripple PP il from=43.4m to=43.5m
let qc = 100*2*pi*60*@C1[capacitance]*230^2/3000
let vdrop = 100*2*pi*60*(@L1[inductance]+@L2[inductance])*13.04/230
print thd qc vdrop
if vrms < 227.7 | vrms > 232.3
  let ok = 0
  echo the output must be 230 V within 1%: change M
end
if thd > 2
  let ok = 0
  echo the output is not clean: more than 2% of harmonics and ripple
end
if ripple > 4.6
  let ok = 0
  echo the ripple in L1 is above 4.6 A (25% of the peak current)
end
if qc > 5
  let ok = 0
  echo the capacitor takes more than 5% of the power
end
if vdrop > 5
  let ok = 0
  echo the inductors are too large: more than 5% voltage drop
end
if ok = 1
  echo CODE 3891
end
.endc
.end
