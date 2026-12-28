#!/bin/sh
# C program -> hex file for the computer.   sh build.sh maze.c      needs: sudo apt install gcc-riscv64-unknown-elf
set -e; cd "$(dirname "$0")"; n=${1%.c}
riscv64-unknown-elf-gcc -march=rv32i -mabi=ilp32 -O2 -ffreestanding -nostdlib -nostartfiles -T link.ld start.s "$n.c" -lgcc -o "$n.elf"
riscv64-unknown-elf-objcopy -O verilog --verilog-data-width=4 "$n.elf" "../$n.hex"; riscv64-unknown-elf-size "$n.elf"; rm -f "$n.elf"
