# Live plant

    python3 plant.py 4 build     makes ../heater_live.st from your ../heater.st: upload it to the OpenPLC Runtime
    python3 plant.py 4           starts the plant, open the printed address in the browser
    python3 plant.py 4 check     tests your program and prints the CODE

Machines: 3 orifice flow meter, 4 hot water tank, 5 heat exchanger, 6 conveyor, 7 level alarm, 9 batch tank.

`plant.py` has the physics (20 steps in a second) and a small Modbus TCP client. It writes the sensor values to %MW0 and up (holding register 1024 and up), and reads the outputs %QX1.0 to %QX1.7 (coils 8 to 15) and %QW10 to %QW15. The end of each `_live.st` file shows the list.
A 4 to 20 mA signal is sent in microampere: 12000 = 12.000 mA.
The page listens only on this computer. It needs a browser with WebGL.

## Sources
- `three.js`: three.js r170, MIT license, threejs.org
- `models/pump, meter, gate, pipe, elbow, butterfly, strainer.glb`: waterworks-scada-threejs-starter, Copyright (c) 2026 Rufenio, MIT license, github.com/ArRoouf/waterworks-scada-threejs-starter
- `models/btn_*.glb, estop.glb, mcb.glb`: FreeCAD library, github.com/FreeCAD/FreeCAD-library, by their authors, CC BY 3.0. Changed: converted from STEP to GLB.
- Tanks, transmitters, valves, conveyor, heat exchanger, cabinet: made for these labs in `scene.js`.
