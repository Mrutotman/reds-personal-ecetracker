# Lab 1: dot product of two vectors with 32 elements
.data
a: .word 3, -1, 4, 1, -5, 9, 2, 6, 5, 3, -5, 8, 9, 7, 9, 3, 2, 3, 8, 4, 6, -2, 6, 4, 3, 3, 8, 3, 2, 7, 9, 5
b: .word 2, 7, 1, -8, 2, 8, 1, 8, 2, 8, 4, 5, 9, 0, 4, 5, -2, 3, 5, 3, 6, 0, 2, 8, 7, 4, 7, 1, 3, 5, 2, 6
.text
main:
    la   s0, a
    la   s1, b
    li   s2, 32          # counter
    li   a0, 0           # sum
loop:
    lw   t0, 0(s0)
    lw   t1, 0(s1)
    mul  t2, t0, t1
    add  a0, a0, t2
    addi s0, s0, 4
    addi s1, s1, 4
    addi s2, s2, -1
    bnez s2, loop
    li   a7, 1           # print the sum
    ecall
    li   a7, 10          # end
    ecall
