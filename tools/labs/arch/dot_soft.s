# Lab 1: the same dot product for a processor WITHOUT a multiplier: a function multiplies with shift and add
.data
a: .word 3, -1, 4, 1, -5, 9, 2, 6, 5, 3, -5, 8, 9, 7, 9, 3, 2, 3, 8, 4, 6, -2, 6, 4, 3, 3, 8, 3, 2, 7, 9, 5
b: .word 2, 7, 1, -8, 2, 8, 1, 8, 2, 8, 4, 5, 9, 0, 4, 5, -2, 3, 5, 3, 6, 0, 2, 8, 7, 4, 7, 1, 3, 5, 2, 6
.text
main:
    la   s0, a
    la   s1, b
    li   s2, 32          # counter
    li   s3, 0           # sum
loop:
    lw   a0, 0(s0)
    lw   a1, 0(s1)
    call softmul
    add  s3, s3, a0
    addi s0, s0, 4
    addi s1, s1, 4
    addi s2, s2, -1
    bnez s2, loop
    mv   a0, s3
    li   a7, 1           # print the sum
    ecall
    li   a7, 10          # end
    ecall
softmul:                 # a0 = a0 * a1, 32 steps
    li   t0, 0
    li   t1, 32
sm1:
    andi t2, a1, 1
    beqz t2, sm2
    add  t0, t0, a0
sm2:
    slli a0, a0, 1
    srli a1, a1, 1
    addi t1, t1, -1
    bnez t1, sm1
    mv   a0, t0
    ret
