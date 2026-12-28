#!/bin/sh
# From your Verilog to the file for the chip.   sh build.sh       (sudo apt install yosys nextpnr-ice40 fpga-icestorm)
set -e; cd "$(dirname "$0")"; D=${1:-..}
yosys -q -l synth.log -p "read_verilog top.v $D/cpu.v $D/alu.v; synth_ice40 -top top -json top.json"
nextpnr-ice40 --hx8k --package ct256 --freq 12 --json top.json --pcf hx8k.pcf --asc top.asc --write placed.json --log place.log -q
icepack top.asc top.bin; grep -E "ICESTORM_LC|ICESTORM_RAM|Max frequency for clock" place.log | tail -4; python3 chip.py
echo "top.bin is ready. With the board: iceprog -S top.bin"
