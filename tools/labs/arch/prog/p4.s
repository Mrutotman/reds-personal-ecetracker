# program 4: jal, jalr and the stack. Fibonacci with recursion
    li   a0, 12
    jal  ra, fib
    j    end
fib:
    li   t0, 2
    blt  a0, t0, small
    addi sp, sp, -12
    sw   ra, 8(sp)
    sw   s0, 4(sp)
    sw   a0, 0(sp)
    addi a0, a0, -1
    jal  ra, fib
    mv   s0, a0
    lw   a0, 0(sp)
    addi a0, a0, -2
    jal  ra, fib
    add  a0, a0, s0
    lw   s0, 4(sp)
    lw   ra, 8(sp)
    addi sp, sp, 12
small:
    jalr x0, 0(ra)
end:
    lui  t6, 4           # store the result at 0x3ff0: the test bench sees it
    sw   a0, -16(t6)
    li   a7, 34          # RARS prints it as a hexadecimal number
    ecall
    li   a7, 10
    ecall
