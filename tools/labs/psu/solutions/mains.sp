* Lab 7: what a power supply does to the mains. 230 V 60 Hz, 100 W.   ngspice mains.sp
* ================= your work =================
.param LCH=30m
.param LCM=22m CY=4.7n
* =============================================
* LCH: choke in the line (part A). LCM, CY: filter against interference (part B)
* ---------- part A: rectifier with capacitor and a choke in front ----------
Vac a b SIN(0 325 60)
Rl a a1 0.6
LCHK a1 a2 {LCH} IC=0
Rch a2 a3 0.8
D1 a3 p DR
D2 b p DR
D3 n a3 DR
D4 n b DR
Rg n 0 1
Rdamp a1 a3 47k
.options method=gear
Cb p n 100u IC=300
Bload p n I = 100/max(V(p,n),100)
.model DR D(IS=1u N=1.8 RS=0.05 CJO=200p)
* ---------- part B: common-mode noise of the converter, seen by the test receiver ----------
Inoise 0 x DC 0 AC 5m
Rn x 0 5k
Cyc x 0 {2*CY}
Lcmc x y {LCM}
Clw x y 12p
Rlisn y 0 25
.control
let ok = 1
tran 20u 400m 300m 20u UIC
let ii = -i(Vac)
let vv = v(a,b)
let pp = ii*vv
meas tran irms RMS ii from=300m to=400m
meas tran preal AVG pp from=300m to=400m
let pf = preal/(irms*230)
fourier 60 ii
let h1 = fourier11[1][1]
let sum = 0
let k = 3
while k < 10
  let sum = sum + fourier11[1][k]^2
  let k = k + 2
end
let thd = 100*sqrt(sum)/h1
let h3 = fourier11[1][3]
print pf thd h1 h3
if pf < 0.70
  let ok = 0
  echo part A: the power factor must be 0.70 or more
end
if @LCHK[inductance] > 30.1m
  let ok = 0
  echo part A: this choke is too large and heavy: 30 mH at most
end
ac dec 50 10k 30meg
let dbuv = db(abs(v(y)))+120
meas ac noise_150k FIND dbuv AT=150k
if noise_150k > 56
  let ok = 0
  echo part B: the noise at 150 kHz must be below 56 dBuV
end
if @Cyc[capacitance] > 9.4n
  let ok = 0
  echo part B: Y capacitors with more than 4.7 nF each let too much current flow to the case
end
if ok = 1
  echo CODE 8420
end
.endc
.end
