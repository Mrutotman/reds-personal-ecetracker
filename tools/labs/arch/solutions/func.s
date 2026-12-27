# Lab 2: write three functions. Change only the part between the two lines ======
# Rules: arguments in a0, a1. Result in a0. You may destroy t0-t6 and a0-a7.
# Registers s0-s11 and sp must have their old values when you return.
.data
v1:   .word 4, 17, -3, 9, 16
v2:   .word -8, -3, -20
v3:   .word 5
t1x:  .string "polytechnic"
t2x:  .string ""
good: .word 0
msg1: .string "tests passed: "
msg2: .string "  CODE "
msg3: .string " of 9. Look at the first wrong one.\n"
.text
    j    main
# =========================== your work ===========================
max:                     # a0 = address of the words, a1 = how many. Return the largest (signed)
    lw   t0, 0(a0)
max1:
    addi a1, a1, -1
    beqz a1, max3
    addi a0, a0, 4
    lw   t1, 0(a0)
    ble  t1, t0, max1
    mv   t0, t1
    j    max1
max3:
    mv   a0, t0
    ret

len:                     # a0 = address of a text that ends with a zero byte. Return the number of letters
    mv   t0, a0
len1:
    lbu  t1, 0(t0)
    beqz t1, len2
    addi t0, t0, 1
    j    len1
len2:
    sub  a0, t0, a0
    ret

fact:                    # a0 = n. Return n! with recursion: fact(n) = n * fact(n-1), fact(0) = 1
    bnez a0, fact1
    li   a0, 1
    ret
fact1:
    addi sp, sp, -16
    sw   ra, 12(sp)
    sw   s0, 8(sp)
    mv   s0, a0
    addi a0, a0, -1
    call fact
    mul  a0, a0, s0
    lw   s0, 8(sp)
    lw   ra, 12(sp)
    addi sp, sp, 16
    ret
# =================================================================
check:                   # a0 = result, a1 = right value: count and print
    bne  a0, a1, chk1
    la   t0, good
    lw   t1, 0(t0)
    addi t1, t1, 1
    sw   t1, 0(t0)
chk1:
    ret
main:
    mv   s9, sp
    li   s0, 1111
    li   s1, 2222
    la   a0, v1
    li   a1, 5
    call max
    li   a1, 17
    call check
    la   a0, v2
    li   a1, 3
    call max
    li   a1, -3
    call check
    la   a0, v3
    li   a1, 1
    call max
    li   a1, 5
    call check
    la   a0, t1x
    call len
    li   a1, 11
    call check
    la   a0, t2x
    call len
    li   a1, 0
    call check
    li   a0, 0
    call fact
    li   a1, 1
    call check
    li   a0, 10
    call fact
    li   a1, 3628800
    call check
    li   a0, 1111        # are the saved registers right?
    sub  a0, a0, s0
    li   a1, 2222
    sub  a1, a1, s1
    or   a0, a0, a1
    li   a1, 0
    call check
    mv   a0, sp          # is the stack pointer right?
    mv   a1, s9
    call check
    la   a0, msg1
    li   a7, 4
    ecall
    la   t0, good
    lw   a0, 0(t0)
    li   a7, 1
    ecall
    la   t0, good
    lw   t0, 0(t0)
    li   t1, 9
    la   a0, msg3
    bne  t0, t1, bad
    la   a0, msg2
    li   a7, 4
    ecall
    li   a0, 4172
    li   a7, 1
    ecall
    j    end
bad:
    li   a7, 4
    ecall
end:
    li   a7, 10
    ecall
