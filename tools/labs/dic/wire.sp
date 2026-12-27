* Lab 4 - long wire: 1 kohm and 200 fF in 10 parts
VIN in 0 PULSE(0 1.8 10p 1p 1p 5n 10n)
RD in w0 500
R1 w0 w1 100
C1 w1 0 20f
R2 w1 w2 100
C2 w2 0 20f
R3 w2 w3 100
C3 w3 0 20f
R4 w3 w4 100
C4 w4 0 20f
R5 w4 w5 100
C5 w5 0 20f
R6 w5 w6 100
C6 w6 0 20f
R7 w6 w7 100
C7 w7 0 20f
R8 w7 w8 100
C8 w8 0 20f
R9 w8 w9 100
C9 w9 0 20f
R10 w9 w10 100
C10 w10 0 20f
CL w10 0 10f
.control
tran 0.2p 3n
meas tran tw trig v(in) val=0.9 rise=1 targ v(w10) val=0.9 rise=1
meas tran tr trig v(w10) val=0.18 rise=1 targ v(w10) val=1.62 rise=1
plot v(in) v(w5) v(w10)
.endc
.end
