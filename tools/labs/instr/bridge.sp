* Lab 2: strain gauge bridge, instrumentation amplifier and filter
* Run:  ngspice bridge.sp
.param dR=0.7            ; change of the gauge in ohm (2000 microstrain, GF = 2 gives 1.4)
.param RG=1k             ; gain resistor: change this one
.param Cf=100n           ; filter capacitor
Vex  ex 0 5
R1   ex  a 350
R2   a   0 {350 + dR}
R3   ex  b 350
R4   b   0 350
Vcm  gcm 0 DC 0 AC 0
* instrumentation amplifier from three op-amps (gain 1 + 2*50k/RG)
.subckt opa p n out
E1 x 0 p n 1meg
R1 x y 1k
C1 y 0 159u
E2 out 0 y 0 1
.ends
XA a m1 o1 opa
XB b m2 o2 opa
RA o1 m1 50k
RGG m1 m2 {RG}
RB o2 m2 50k
R5 o2 n3 10k
R6 n3 amp 10k
R7 o1 p3 10k
R8 p3 0 10.02k          ; 0.2 % too large: this limits the common-mode rejection
XC p3 n3 amp opa
* RC filter before the ADC
Rf amp adc 10k
Cfl adc 0 {Cf}
Vn  nn 0 DC 0 AC 1      ; test source for the filter curve
Rfn nn fn 10k
Cfn fn 0 {Cf}
.control
op
print v(a)-v(b) v(amp) v(adc)
let gain = v(amp)/(v(a)-v(b))
print gain
ac dec 200 1 10k
meas ac fc WHEN vdb(fn)=-3.0103
meas ac a60 FIND vdb(fn) AT=60
.endc
.end
