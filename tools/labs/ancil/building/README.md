# The building

    python3 building/walk.py school.dxf          the building in the browser. It changes when you save the plan in LibreCAD
    python3 building/walk.py school.dxf drill    the fire drill, and the CODE

The way of the smoke is a simple model for learning: 6 s up to the ceiling, then 0.35 m/s along it. A heat detector needs 14 s of hot gas first. Real fires are different.

## Sources
- People (`sit1` to `sit4`, `teacher`, `chef`, `man`, `nurse`, `doctor`): Microsoft Rocketbox avatar library, Copyright (c) 2020 Microsoft, MIT license, github.com/microsoft/Microsoft-Rocketbox. Changed: one pose, smaller pictures.
- Furniture (`ChairA`, `ChairD`, `KitchenCabinet`, `KitchenTable`, `ReadingDesk`, `ShoeRack`, `SofaB`, `Trash`, `Wardrobe`): AWS RoboMaker small house world, Copyright Amazon.com, MIT-0 license. Changed: converted to GLB.
- `three.js` r170: MIT license, threejs.org
- Devices, rack and rooms: made for these labs in `walk.js`.
