# Lab 5: add all numbers of a matrix with 32 x 32 words, row after row
.data
m: .zero 4096
.text
    la   s0, m
    li   s1, 0           # i = row
    li   a0, 0
    li   s3, 32
row:
    li   s2, 0           # j = column
col:
    slli t0, s1, 7       # address = m + 128 * i + 4 * j
    slli t1, s2, 2
    add  t0, t0, t1
    add  t0, t0, s0
    lw   t2, 0(t0)
    add  a0, a0, t2
    addi s2, s2, 1
    bne  s2, s3, col
    addi s1, s1, 1
    bne  s1, s3, row
    li   a7, 10
    ecall
