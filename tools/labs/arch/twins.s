# Lab 5: add two vectors that have a distance of exactly 512 bytes
.data
a: .zero 512
b: .zero 512
.text
    la   s0, a
    la   s1, b
    li   s2, 128
    li   a0, 0
loop:
    lw   t0, 0(s0)
    lw   t1, 0(s1)
    add  a0, a0, t0
    add  a0, a0, t1
    addi s0, s0, 4
    addi s1, s1, 4
    addi s2, s2, -1
    bnez s2, loop
    li   a7, 10
    ecall
