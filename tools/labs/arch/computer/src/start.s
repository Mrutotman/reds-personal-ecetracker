    .section .text.init
    .globl _start
_start:
    lui  sp, 0x38        # the stack ends below the screen
    la   a0, __bss_start
    la   a1, _end
1:  bgeu a0, a1, 2f
    sw   zero, 0(a0)
    addi a0, a0, 4
    j    1b
2:  call main
3:  j    3b
