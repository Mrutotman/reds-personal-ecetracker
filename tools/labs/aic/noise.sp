* Lab 5 - noise of a sampling switch
VIN in 0 DC 0 AC 1
R1 in out 1k
C1 out 0 1p
.noise v(out) VIN dec 20 1 100g
.control
run
print onoise_total
.endc
.end
