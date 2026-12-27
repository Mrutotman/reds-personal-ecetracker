* Lab 6: the control loop of the buck converter from lab 3 (averaged model, no switching).   ngspice loop.sp
* ================= your work =================
.param R2=10k C1=6.8n C2=47p R3=270 C3=2.7n
* =============================================
* compensator: R1 = 10k from the output to the minus input. R3 + C3 in parallel to R1. R2 + C1 as feedback, C2 parallel to it.
.param L=12u C=100u ESR=8m RL=1.6667 GPWM=8
.subckt opa p m o
E1 a 0 p m 5e4
R1 a b 1k
C1 b 0 7.96u
E2 o 0 b 0 1
.ends
* first circuit: the loop is open at the point t, to measure gain and phase
.subckt stage ctrl out
Epwm sw 0 ctrl 0 {GPWM}
L1 sw x {L}
Rdc x out 35m
Resr out q {ESR}
Cout q 0 {C}
Rl out 0 {RL}
.ends
.subckt comp in ref o
R1 in m 10k
R3 in y {R3}
C3 y m {C3}
R2 m z {R2}
C1 z o {C1}
C2 m o {C2}
Rb m 0 1.905k
XA ref m o opa
.ends
Vref ref 0 DC 0.8
Xs t out stage
Xc out ref o comp
Lb o t 1k
Cb t s 1k
Vac s 0 DC 0 AC 1
* second circuit: closed loop with a load step of 2 A
Xs2 o2 out2 stage
Xc2 out2 ref o2 comp
Istep out2 0 PULSE(0 2 200u 1u 1u 1m 2m)
.control
let ok = 1
set units=degrees
ac dec 200 100 3meg
let g = vdb(o)
let phu = vp(o)
meas ac fc WHEN g=0 FALL=1
meas ac pc FIND phu WHEN g=0 FALL=1
let pm = pc
if pm > 180
  let pm = pm - 360
end
print fc pm
if fc < 25k | fc > 50k
  let ok = 0
  echo the crossover must be between 25 kHz and 50 kHz (switching frequency 300 kHz)
end
if pm < 50
  let ok = 0
  echo the phase margin must be 50 degrees or more
end
tran 0.5u 700u
meas tran vbefore FIND v(out2) AT=195u
meas tran vlow MIN v(out2) from=200u to=600u
let dip_mV = (vbefore - vlow)*1000
print dip_mV
if dip_mV > 100
  let ok = 0
  echo the output falls more than 100 mV after the step
end
if ok = 1
  echo CODE 1958
end
if $?batchmode = 0
  plot v(out2)
end
.endc
.end
