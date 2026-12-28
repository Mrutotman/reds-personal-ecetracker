# Files of the computer architecture labs

- `official/`: the tests rv32ui of RISC-V International (riscv-tests, https://github.com/riscv-software-src/riscv-tests, BSD license, Copyright (c) 2012-2015, The Regents of the University of California), compiled for RV32I with a small start code. Without fence_i (self-changing code) and ma_data (addresses that are not aligned).
- `computer/`: your processor with memory, screen and keyboard. The programs in `src/` are C. `sh src/build.sh maze.c` compiles them again.
- `fpga/`: your processor for the chip iCE40-HX8K. `sh fpga/build.sh` makes `top.bin` and a picture of the chip.
- 3D models of the board: KiCad library packages3D (https://gitlab.com/kicad/libraries/kicad-packages3D), CC BY-SA 4.0 with the KiCad exception, changed to glTF. The board itself was made with KiCad 7. three.js r170: MIT license.
