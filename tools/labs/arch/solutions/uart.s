# Lab 7: a serial port gives one byte in each interrupt. The handler puts it into a ring buffer.
# Open this file in RARS. "send" plays the hardware: it writes a byte into rxdata and starts an interrupt.
.data
rxdata: .word 0          # the data register of the serial port
buf:    .space 8         # ring buffer for 8 bytes
head:   .word 0          # next place to write (0 to 7): only the handler changes it
tail:   .word 0          # next place to read  (0 to 7): only get changes it
lost:   .word 0          # bytes that found no place
save:   .space 32        # place for registers in the handler
good:   .word 0
m1:     .string "tests passed: "
m2:     .string "  CODE "
m3:     .string " of 7\n"
.text
    la   t0, handler
    csrw t0, utvec
    csrsi uie, 1         # software interrupts on
    csrsi ustatus, 1     # all interrupts on
    j    main
# =========================== your work ===========================
handler:                 # save every register that you use. The end is uret, not ret
    csrw t0, uscratch
    la   t0, save
    sw   t1, 0(t0)
    sw   t2, 4(t0)
    sw   t3, 8(t0)
    sw   t4, 12(t0)
    csrci uip, 1         # clear the interrupt
    la   t1, head
    lw   t2, 0(t1)
    addi t3, t2, 1
    andi t3, t3, 7
    la   t4, tail
    lw   t4, 0(t4)
    beq  t3, t4, full
    la   t4, buf
    add  t4, t4, t2
    lw   t2, rxdata
    sb   t2, 0(t4)
    sw   t3, 0(t1)
    j    hend
full:
    la   t1, lost
    lw   t2, 0(t1)
    addi t2, t2, 1
    sw   t2, 0(t1)
hend:
    la   t0, save
    lw   t1, 0(t0)
    lw   t2, 4(t0)
    lw   t3, 8(t0)
    lw   t4, 12(t0)
    csrr t0, uscratch
    uret

get:                     # return the oldest byte in a0, or -1 if the buffer is empty
    la   t1, tail
    lw   t2, 0(t1)
    lw   t3, head
    li   a0, -1
    beq  t2, t3, gend
    la   t4, buf
    add  t4, t4, t2
    lbu  a0, 0(t4)
    addi t2, t2, 1
    andi t2, t2, 7
    sw   t2, 0(t1)
gend:
    ret
# =================================================================
send:                    # a0 = byte. Destroys t5, t6
    la   t5, rxdata
    sw   a0, 0(t5)
    csrsi uip, 1         # here the interrupt comes
    nop
    nop
    ret
check:                   # a0 = result, a1 = right value
    bne  a0, a1, chk1
    lw   t0, good
    addi t0, t0, 1
    sw   t0, good, t1
chk1:
    ret
main:
    li   a0, 65
    jal  send
    jal  get
    li   a1, 65          # 1: one byte in, one byte out
    jal  check
    jal  get
    li   a1, -1          # 2: now it is empty
    jal  check
    li   t0, 100         # 3: the handler must not change registers of the main program
    li   t1, 200
    li   t2, 300
    li   t3, 400
    li   t4, 500
    li   a0, 1
    jal  send
    add  a0, t0, t1
    add  a0, a0, t2
    add  a0, a0, t3
    add  a0, a0, t4
    li   a1, 1500
    jal  check
    jal  get
    li   s0, 0           # 4: 40 bytes in groups of 5: order and wrap
    li   s1, 0
    li   s4, 40
g1: li   s2, 5
g2: mv   a0, s0
    jal  send
    addi s0, s0, 1
    addi s2, s2, -1
    bnez s2, g2
    li   s2, 5
g3: jal  get
    sub  a0, a0, s1
    snez a0, a0
    add  s3, s3, a0
    addi s1, s1, 1
    addi s2, s2, -1
    bnez s2, g3
    bne  s0, s4, g1
    mv   a0, s3
    li   a1, 0
    jal  check
    li   s0, 10          # 5: 10 bytes without reading: 7 fit, 3 are lost
g4: mv   a0, s0
    jal  send
    addi s0, s0, -1
    bnez s0, g4
    lw   a0, lost
    li   a1, 3
    jal  check
    jal  get             # 6: the oldest byte is still there
    li   a1, 10
    jal  check
    li   s2, 6           # 7: exactly six more
    li   s3, 0
g5: jal  get
    add  s3, s3, a0
    addi s2, s2, -1
    bnez s2, g5
    jal  get
    add  a0, s3, a0
    li   a1, 38
    jal  check
    la   a0, m1
    li   a7, 4
    ecall
    lw   a0, good
    li   a7, 1
    ecall
    li   t1, 7
    lw   t0, good
    la   a0, m3
    bne  t0, t1, bad
    la   a0, m2
    li   a7, 4
    ecall
    li   a0, 8261
    li   a7, 1
    ecall
    j    end
bad:
    li   a7, 4
    ecall
end:
    li   a7, 10
    ecall
