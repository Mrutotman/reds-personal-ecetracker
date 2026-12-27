* Lab 2: a linear regulator from single parts: 15 V in, 9 V and 0.6 A out.   ngspice linear.sp
* ================= your work =================
.param R1=1.8k R2=2.7k RB=4.7k
* =============================================
.param VIN=15 IL=0.6
Vin in 0 DC {VIN} AC 1
Q1 in b2 out NPOW
Q2 in b out2 NSIG
Rk out2 out 1k
Rj b2 out2 0.1
RB in b {RB}
Q3 b f z NSIG
D1 0 z DZ
Rz out z 2.2k
R1 out f {R1}
R2 f 0 {R2}
C1 out 0 100u
Cc b f 470p
Il out 0 {IL}
.model NPOW NPN(IS=1e-12 BF=60 VAF=80 RB=1 RC=0.1 RE=0.03 IKF=4)
.model NSIG NPN(IS=1e-14 BF=200 VAF=90 RB=50 RC=1)
.model DZ D(IS=1e-14 BV=4.70 IBV=2m RS=12)
.control
let ok = 1
op
let vo = v(out)
let pq = (v(in)-v(out))*@Il[dc]
print vo pq
if vo < 8.91 | vo > 9.09
  let ok = 0
  echo the output voltage must be 9 V within 1%
end
dc Vin 9 20 0.05
meas dc vlow FIND v(out) AT=13
meas dc vhigh FIND v(out) AT=20
meas dc vdrop_at WHEN v(out)=8.8 RISE=1
let linereg_mV = (vhigh - vlow)*1000
print linereg_mV
if linereg_mV > 140
  let ok = 0
  echo the output moves more than 140 mV between 13 and 20 V
end
if vdrop_at > 11.5
  let ok = 0
  echo at 11.5 V, the regulator must still work: RB is too large
end
ac dec 10 10 100k
meas ac ripple_dB FIND vdb(out) AT=120
if ok = 1
  echo CODE 3472
end
.endc
.end
