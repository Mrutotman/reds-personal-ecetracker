# program 1: only register operations (addi, add, sub, shifts, compare, logic) and at the end lui and sw
    addi t0, x0, 100
    addi t1, x0, -7
    add  t2, t0, t1
    sub  t3, t0, t1
    slli t4, t2, 20
    srai t5, t1, 1
    srli t6, t1, 28
    xor  a0, t2, t3
    or   a0, a0, t4
    and  a1, t5, t4
    add  a0, a0, a1
    add  a0, a0, t6
    slt  a2, t1, t0
    sltu a3, t1, t0
    slli a2, a2, 9
    add  a0, a0, a2
    add  a0, a0, a3
    sll  a4, t0, t2
    sra  a5, t1, t0
    srl  a6, t1, t0
    sub  a0, a0, a4
    xor  a0, a0, a5
    add  a0, a0, a6
    addi x0, x0, 5
    add  a0, a0, x0
    slti a2, t1, -6
    sltiu a3, t1, 3
    add  a0, a0, a2
    add  a0, a0, a3
    xori a0, a0, -1
    ori  a1, t0, 0x55
    andi a2, t0, 0x6c
    add  a0, a0, a1
    add  a0, a0, a2
    lui  t6, 4           # store the result at 0x3ff0: the test bench sees it
    sw   a0, -16(t6)
    li   a7, 34          # RARS prints it as a hexadecimal number
    ecall
    li   a7, 10
    ecall
