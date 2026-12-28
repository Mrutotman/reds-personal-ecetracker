# Real mountains for SPLAT!

    sudo apt install splat gnuplot python3-numpy
    python3 terra.py map        writes the map files. Do this first.

All commands: `python3 terra.py`. The page needs a browser with WebGL, and listens only on this computer.

## Another place, for example your own province
1. Take the SRTM tile of the place. The name is the south-west corner: Manila is in `N14E121`, Cebu in `N10E123`, Davao in `N07E125`.
   Two sources: https://elevation-tiles-prod.s3.amazonaws.com/skadi/N14/N14E121.hgt.gz (no account), or earthexplorer.usgs.gov (free account).
2. `python3 terra.py tile N14E121.hgt.gz`. SPLAT! counts the longitude to the west: 121.05 E is 238.95.
3. Write your own `.qth` files. Delete `my_place.dem` to go back.

## Sources
- `sanbern.dem`: Shuttle Radar Topography Mission, 1 arc second, NASA/USGS, public domain. From github.com/LSDtopotools/ExampleTopoDatasets, changed to a grid of 3 arc seconds.
- `three.js` r170: MIT license, threejs.org
- SPLAT! by John A. Magliacane, KD2BD: GPL, not in this folder
