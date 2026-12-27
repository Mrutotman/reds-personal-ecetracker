* Final project: 9 to 15 V in, 5 V and 2 A out, 400 kHz, closed loop with soft start.   ngspice project.sp   (needs up to a minute)
* ================= your work =================
.param L=10u DCR=40m C=66u ESR=4m CIN=20u
.param RA=52.3k RB=10k
.param R2=13k C1=6.8n C2=47p R3=330 C3=2.2n R1=10k
.param CSS=10n
* =============================================
* L with resistance DCR. C with ESR: all output capacitors together. CIN: ceramic at the input
* RA, RB: divider for the output voltage. Reference 0.8 V. R1..C3: compensator as in lab 6 (R1 from the divider buffer to the error amplifier)
* CSS: soft start, loaded with 5 uA up to 0.8 V
.param fs=400k T={1/fs}
Vsup s0 0 DC 9
Rsup s0 in 60m
Cinp in cx {CIN}
Rcin cx 0 4m
S1 in sw g 0 SWH
S2 sw 0 gl 0 SWL
Dlow 0 sw DM
L1 sw x {L}
Rdc x out {DCR}
Resr out q {ESR}
Cout q 0 {C}
Bload out 0 I = V(out) > 1 ? (time > 2.6m ? 2 : 1) : V(out)
* control: error amplifier with limits, ramp of 1 V, comparator with 50 ns dead time
Rtop out fb0 {RA}
Rbot fb0 0 {RB}
Iss 0 ss 5u
Css ss 0 {CSS} IC=0
Dss ss cl DI
Vcl cl 0 1.0
Bref ref 0 V = min(V(ss), 0.8)
Ebuf fbx 0 VOL = 'V(fb0)*5/0.8'
Rin1 fbx m {R1}
Rin3 fbx y {R3}
Cin3 y m {C3}
Rf m z {R2}
Cf z ea {C1}
Cf2 m ea {C2}
Rbias m 0 {R1*0.8/4.2}
Gerr 0 pp ref m 1m
Rpp pp 0 5meg
Cpp pp 0 16p
Bea ea 0 V = max(0, min(1.5, V(pp)))
Dp pp px DI
Vpx px 0 1.4
Dn 0 pp DI
Vramp rmp 0 PULSE(0 1 0 {T*0.98} {T*0.01} 1n {T})
Bcmp cmp 0 V = (V(ea) > V(rmp) && V(rmp) < 0.92) ? 5 : 0
* dead time: both switches are off while V(g) goes from 1 V to 4 V
Rg1 cmp g 200
Cg1 g 0 100p
Bgl gl 0 V = V(ss) > 0.4 ? 5 - V(g) : 0
.model SWH SW(RON=35m ROFF=1meg VT=4 VH=0.1)
.model SWL SW(RON=25m ROFF=1meg VT=4 VH=0.1)
.model DM D(IS=1u N=1.05 RS=30m)
.model DI D(IS=1e-12 N=0.1)
.options method=gear reltol=3e-3 itl4=60
.tran 50n 3.4m 0 50n UIC
.control
let ok = 1
foreach vin 9 15
  alter Vsup dc = $vin
  run
  echo --- input $vin V ---
  meas tran vpeak MAX v(out) from=0 to=2.5m
  meas tran vavg AVG v(out) from=2.3m to=2.5m
  meas tran vpp PP v(out) from=2.4m to=2.5m
  meas tran vlow MIN v(out) from=2.6m to=3m
  meas tran ipk MAX i(L1) from=3.2m to=3.4m
  meas tran iin AVG i(Vsup) from=3.2m to=3.4m
  meas tran v2 AVG v(out) from=3.2m to=3.4m
  let eff = 100*v2*2/(-iin*$vin)
  let dip_mV = 1000*(vavg - vlow)
  print eff dip_mV
  if vavg < 4.925 | vavg > 5.075
    let ok = 0
    echo the output must be 5 V within 1.5%
  end
  if vpeak > 5.25
    let ok = 0
    echo the output overshoots at the start: above 5.25 V
  end
  if vpp > 0.03
    let ok = 0
    echo the output ripple is above 30 mV
  end
  if ipk > 2.8
    let ok = 0
    echo the peak current of the inductor is above 2.8 A
  end
  if dip_mV > 60
    let ok = 0
    echo the output falls more than 60 mV after the load step
  end
  if eff < 94
    let ok = 0
    echo the efficiency is below 94%
  end
end
if ok = 1
  echo CODE 4613
end
.endc
.end
