# program 3: branches. Bubble sort of 12 numbers, then a check sum
.data
v: .word 42, -5, 17, 0, 99, -100, 8, 8, 1000, 3, -1, 64
.text
    la   s0, v
    li   s1, 11
outer:
    mv   t0, s0
    mv   t1, s1
inner:
    lw   t2, 0(t0)
    lw   t3, 4(t0)
    bge  t3, t2, noswap
    sw   t3, 0(t0)
    sw   t2, 4(t0)
noswap:
    addi t0, t0, 4
    addi t1, t1, -1
    bnez t1, inner
    addi s1, s1, -1
    bgtz s1, outer
    li   a0, 0
    li   t1, 12
csum:
    lw   t2, 0(s0)
    slli t3, a0, 5
    sub  a0, t3, a0
    add  a0, a0, t2
    addi s0, s0, 4
    addi t1, t1, -1
    bne  t1, x0, csum
    bltu a0, t1, never
    bgeu a0, t1, good
never:
    li   a0, 1
good:
    lui  t6, 4           # store the result at 0x3ff0: the test bench sees it
    sw   a0, -16(t6)
    li   a7, 34          # RARS prints it as a hexadecimal number
    ecall
    li   a7, 10
    ecall
