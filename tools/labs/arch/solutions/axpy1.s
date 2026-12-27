# Lab 4: y[i] = 5 * x[i] + y[i] for 32 elements. The result is right, but the order of the lines is bad.
.data
x: .word 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32
y: .word 9, 8, 7, 6, 5, 4, 3, 2, 1, 0, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0, 9, 8
.text
    la   s0, x
    la   s1, y
    li   s2, 32
    li   s3, 5
# ================= your work: only this loop =================
loop:
    lw   t0, 0(s0)
    lw   t1, 0(s1)
    mul  t0, t0, s3
    addi s0, s0, 4
    add  t1, t1, t0
    sw   t1, 0(s1)
    addi s1, s1, 4
    addi s2, s2, -1
    bnez s2, loop
# =============================================================
    la   s1, y           # check: sum of y[i] * (i + 1)
    li   s2, 1
    li   s4, 33
    li   a0, 0
sum:
    lw   t0, 0(s1)
    mul  t0, t0, s2
    add  a0, a0, t0
    addi s1, s1, 4
    addi s2, s2, 1
    bne  s2, s4, sum
    li   a7, 1
    ecall
    li   a7, 10
    ecall
