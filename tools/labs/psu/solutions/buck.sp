* Lab 3: buck converter 12 V to 5 V, 3 A, 300 kHz.   ngspice buck.sp
* ================= your work =================
.param D=0.443 L=12u C=100u ESR=8m
* =============================================
.param fs=300k T={1/fs} RL=1.6667
Vin in 0 12
Vg  g  0 PULSE(0 5 0 5n 5n {D*T} {T})
S1  in sw g 0 SWM
D1  0  sw DM
L1  sw x {L} IC=3
RL1 x out 15m
Rs  out c {ESR}
C1  c  0 {C} IC=5
Rload out 0 {RL}
.model SWM SW(RON=20m ROFF=1meg VT=2.5 VH=0.5)
.model DM D(IS=1u N=1.05 RS=20m)
.tran 20n 3m 2.9m 20n UIC
.control
let ok = 1
run
meas tran vavg AVG v(out) from=2.9m to=3m
meas tran vpp PP v(out) from=2.9m to=3m
meas tran ipp PP i(L1) from=2.9m to=3m
meas tran ipk MAX i(L1) from=2.9m to=3m
meas tran iin AVG i(Vin) from=2.9m to=3m
let eff = vavg*vavg/1.6667/(-iin*12)*100
print eff
if vavg < 4.95 | vavg > 5.05
  let ok = 0
  echo the output must be 5 V within 1%: change D
end
if ipp > 0.95
  let ok = 0
  echo the ripple of the inductor current must be below 0.95 A
end
if ipp < 0.55
  let ok = 0
  echo the inductor is larger than necessary: the ripple may be 0.55 to 0.95 A
end
if vpp > 0.02
  let ok = 0
  echo the ripple of the output must be below 20 mV
end
if ok = 1
  echo CODE 5086
end
if $?batchmode = 0
  plot i(L1) v(sw)
end
.endc
.end
