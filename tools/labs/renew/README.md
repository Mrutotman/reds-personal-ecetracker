# Files of the renewable energy labs

- `ilocos.csv`: one year (2019) for Batac, Ilocos Norte. Sun and temperature are real: NASA POWER (https://power.larc.nasa.gov), from the project lukexodus/ccis-heat-load-backup-sim. Direct and diffuse light are computed from it with the Erbs model (pvlib). **The wind is invented** by a program.
- `get_weather.py`: gets a full real year for any town from NASA POWER.
- `modules.csv`: real solar modules from the CEC list in SAM (NREL), 2019.
- `turbine_v90.csv`: power curve of a Vestas V90, 3 MW, from windpowerlib (MIT license). Turbines of this type stand in Burgos, Ilocos Norte.
- `river.csv` and the load in `village.csv` are invented. The solar column of `village.csv` comes from PVWatts (SAM) with `ilocos.csv` and a tilt of 15 degrees.
- `live/`: the live view. Houses and power poles: gazebo_models (CC BY 3.0, Nathan Koenig and others). Trees: ez-tree (MIT, Daniel Greenheck). Person: Microsoft Rocketbox (MIT). three.js r170 (MIT). The turbine, the palms, the solar modules and the ground are drawn by the program: the blades from your numbers and the airfoil NACA 4412.
