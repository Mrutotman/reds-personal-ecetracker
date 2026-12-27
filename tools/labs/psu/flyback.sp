* Lab 4: flyback 120 to 370 V DC to 12 V, 2 A, 65 kHz, discontinuous current.   ngspice flyback.sp
* ================= your work =================
.param Lp=500u n=15 D=0.45 RSN=150k
* =============================================
* Lp: primary inductance. n: turns ratio Np/Ns. D: on-time at 120 V. RSN: resistor of the clamp
.param fs=65k T={1/fs} VIN=120 Ls={Lp/(n*n)} LEAK={Lp*0.015}
Vin in 0 {VIN}
Llk in p1 {LEAK}
Lp  p1 d {Lp}
Lsec 0 s {Ls}
K1  Lp Lsec 1
S1  d 0 g 0 SWM
Coss d 0 60p
Vg  g 0 PULSE(0 5 0 20n 20n {D*T} {T})
Dcl d cl DF
Ccl cl in 4.7n IC=160
Rcl cl in {RSN}
Dout s out DS
Co  out c 1000u IC=12
Rs  c 0 15m
Rload out 0 6
.model SWM SW(RON=0.8 ROFF=10meg VT=2.5 VH=0.5)
.model DF D(IS=1n N=1.8 RS=0.3 CJO=10p BV=1000)
.model DS D(IS=5u N=1.05 RS=15m CJO=200p BV=100)
.options method=gear reltol=2e-3
.tran 50n 12m 11.8m 50n UIC
.control
let ok = 1
run
meas tran vo AVG v(out) from=11.8m to=12m
meas tran ipk MAX i(Llk) from=11.8m to=12m
meas tran vds MAX v(d) from=11.8m to=12m
meas tran iin AVG i(Vin) from=11.8m to=12m
let eff = vo*vo/6/(-iin*120)*100
let vclamp = vds - 120
let vds_370V = 370 + vclamp
let vdiode_370V = 370/@Lp[inductance]^0.5*@Lsec[inductance]^0.5 + vo
print eff vds_370V vdiode_370V
if vo < 11.6 | vo > 12.4
  let ok = 0
  echo the output must be 12 V within 0.4 V: change D or Lp
end
if ipk > 1.35
  let ok = 0
  echo the peak current is above 1.35 A: the core saturates
end
if vds_370V > 600
  let ok = 0
  echo the switch (700 V type) sees more than 600 V at the highest input
end
if vdiode_370V > 80
  let ok = 0
  echo the output diode (100 V type) sees more than 80 V
end
if ok = 1
  echo CODE 6219
end
.endc
.end
