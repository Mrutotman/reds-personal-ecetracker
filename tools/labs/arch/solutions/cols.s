# Lab 5: add all numbers of a matrix with 32 x 32 words, column after column
.data
m: .zero 4096
.text
    la   s0, m
    li   s2, 0           # j = column
    li   a0, 0
    li   s3, 32
col:
    li   s1, 0           # i = row
row:
    slli t0, s1, 7       # address = m + 128 * i + 4 * j
    slli t1, s2, 2
    add  t0, t0, t1
    add  t0, t0, s0
    lw   t2, 0(t0)
    add  a0, a0, t2
    addi s1, s1, 1
    bne  s1, s3, row
    addi s2, s2, 1
    bne  s2, s3, col
    li   a7, 10
    ecall
