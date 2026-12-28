# Live bench

`python3 bench/bench.py buck.sp`, then open http://localhost:8391/. See the first lines of bench.py.

- The waves come from ngspice and your file. The temperatures come from the losses in the waves and a thermal resistance for each part (typical values for a part without a fan). They are estimates, good for comparing two designs.
- `boards/` holds the copper and print of the boards, made with KiCad 7.
- `models/`: detailed 3D models of the KiCad library, packages3D (https://gitlab.com/kicad/libraries/kicad-packages3D), changed from STEP to glTF. License CC BY-SA 4.0 with the KiCad exception. The models CP_Radial_*, C_Disc_*, C_Rect_* and DIP-* are GPL 3 or later (kicad StepUp); the source files (STEP) are in the same library.
- The core E 25/13/7 with its coil former is drawn from the size table of OpenMagnetics MAS (https://github.com/OpenMagnetics/MAS), and the core loss uses its numbers for the TDK material N87.
- `three.js`: three.js r170, MIT license.
