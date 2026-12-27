# program 5: CRC-32 of the text "123456789", as in Ethernet and zip files (lui, auipc, all together)
.data
t: .string "123456789"
.text
    la   s0, t
    li   a0, -1
    li   t0, 0xedb88320
next:
    lbu  t1, 0(s0)
    beqz t1, done
    xor  a0, a0, t1
    li   t2, 8
bit:
    andi t3, a0, 1
    srli a0, a0, 1
    beqz t3, even
    xor  a0, a0, t0
even:
    addi t2, t2, -1
    bnez t2, bit
    addi s0, s0, 1
    j    next
done:
    not  a0, a0
    lui  t6, 4           # store the result at 0x3ff0: the test bench sees it
    sw   a0, -16(t6)
    li   a7, 34          # RARS prints it as a hexadecimal number
    ecall
    li   a7, 10
    ecall
