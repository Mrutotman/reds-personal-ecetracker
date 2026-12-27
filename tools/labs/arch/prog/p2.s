# program 2: lw, lh, lb, lhu, lbu, sw, sh, sb
.data
d: .word 0x8899aabb, 0x11223344, 0, 0
.text
    la   s0, d
    lw   a0, 0(s0)
    lb   t0, 1(s0)
    lbu  t1, 3(s0)
    lh   t2, 2(s0)
    lhu  t3, 0(s0)
    lb   t4, 5(s0)
    add  a0, a0, t0
    add  a0, a0, t1
    sub  a0, a0, t2
    add  a0, a0, t3
    add  a0, a0, t4
    sb   t0, 9(s0)
    sb   t4, 11(s0)
    sh   t3, 14(s0)
    sh   t1, 12(s0)
    sb   t2, 8(s0)
    lw   t5, 8(s0)
    lw   t6, 12(s0)
    xor  a0, a0, t5
    add  a0, a0, t6
    lui  t6, 4           # store the result at 0x3ff0: the test bench sees it
    sw   a0, -16(t6)
    li   a7, 34          # RARS prints it as a hexadecimal number
    ecall
    li   a7, 10
    ecall
