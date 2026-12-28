"""Labs of ECEN 462: LibreCAD (plans are checked by check.py), C++ and Wokwi, Audacity, Node-RED, spreadsheet. Files: tools/labs/ancil. Run with LibreCAD 2.2, g++ 13, Node-RED 5.0 and LibreOffice."""
from labkit import *
Z = ziplink("ancil"); CAD = ("LibreCAD", "https://librecad.org/"); WK = ("Wokwi", "https://wokwi.com/projects/new/esp32"); AU = ("Audacity", "https://www.audacityteam.org/"); NR = ("Node-RED", "https://nodered.org/docs/getting-started/local"); LO = ("LibreOffice", "https://www.libreoffice.org/")
TC = "Tested with LibreCAD 2.2, Python 3 and the 3D building"
SETUP = r"""
In this course you design the low-voltage systems of a school floor, as an engineering office does it.

**LibreCAD** (labs 1, 2, 3, 6 and the project) is a free program for plans. The plan `school.dxf` has the walls, and a legend with all devices as blocks. You place the devices. Then `python3 check.py fire school.dxf` reads your drawing, and tells you what breaks a rule. When all is right, it prints a **CODE**.

**How to place a device:** open the Block List, select a block (for example SMOKE), click "Insert", and click into the plan. Or select a device, and use Tools, Modify, Move/Copy with "Multiple copies". You can also type a position, for example `4.5,14.5`. One unit is one meter. Save as DXF.

**Your plan as a real building:** the folder `building` turns your drawing into a building in 3D, with rooms, furniture, people and your devices:
```
python3 building/walk.py school.dxf
```
A page opens in the browser. Each time you save in LibreCAD, the building changes. You can walk through it, look through your cameras, see the reach of each detector, and set a waste bin on fire. You need Python 3 and a browser, and no extra packages.

**Other tools:** a C++ compiler and Wokwi (lab 4), Audacity (lab 5), Node-RED (lab 7), LibreOffice or Excel (lab 8). For `check.py` you need Python, without extra packages.

**These rules are for learning.** The spacing comes from common practice (NFPA 72). For a real building, the Fire Code of the Philippines, the electronics code and a licensed engineer decide.
"""
lab(1, "Read the plan of a building", tool="LibreCAD", time="45 min", tested="Tested with LibreCAD 2.2", links=[Z, CAD],
goal="Learn to work with a floor plan: layers, measuring, areas and scale. Without this, no office can use you.",
hand=r"""
The floor is 36 m long. A3 paper is 420 mm × 297 mm.
$ l_{paper}=\frac{36\,000\ mm}{scale}
Compute the length on paper at 1:50, 1:100 and 1:200. Which scale do you take for A3?""",
steps="""
1. Open `school.dxf`. Use "Auto Zoom".
2. Look at the Layer List: which system is on which layer? Switch layers off and on. Never draw a device on WALLS.
3. Measure with Tools, Info: the size of each room. Make a table with name, length, width and area.
4. Put dimensions on a new layer DIM: the whole building, and two rooms.
5. Count for each room by hand: smoke detectors with a spacing of 9.1 m, that is length/9.1 and width/9.1, both rounded up.
6. How many people can be in the canteen? Take 1.4 m² for each person with tables. Rooms with more than 50 people usually need two ways out. How many doors do you see?
7. Draw a title block: project, drawing number, scale, date, name, revision.
8. File, Print Preview: set the scale 1:100, and make a PDF. Check one length with a ruler.
9. Start `python3 building/walk.py school.dxf`, press Walk, and go through the floor. Compare the rooms with your table. Where would you see a smoke detector best, and where does a lamp stand in its way?""",
checks=r"""
num :: Area of the lab :: 126 :: 0.5 :: m² :: 18 · 7. :: Measure both sides.
num :: Area of the whole floor :: 648 :: 0.5 :: m² :: 36 · 18. :: Outer walls.
num :: Length of the building on paper at 1:100 :: 360 :: 0 :: mm :: It fits on A3. :: 36,000/100.
num :: People in the canteen :: 91 :: 1.2 ::  :: 128/1.4 = 91.4. :: 16 · 8 m².
num :: Smoke detectors for the lab :: 2 :: 0 ::  :: 18/9.1 gives 2, 7/9.1 gives 1. :: Round up.
mc :: Why does each system have its own layer? :: Each worker prints only his system, and changes do not disturb the others :: The file is smaller :: The colors are nicer :: LibreCAD needs it :: Coordination.
""", fixes="""
You see only a small point :: View, Auto Zoom.
The measured length has many digits :: Switch on "Snap on Endpoint".
""", sol="101 and 102: 9 × 7 = 63 m². Lab 18 × 7 = 126. Corridor 36 × 3 = 108. Office 12 × 8 = 96. Kitchen 8 × 8 = 64. Canteen 16 × 8 = 128. Sum 648 m².", more="Draw your own classroom with walls, doors and windows, from your own measurements.")

lab(2, "Fire alarm for one floor", tool="LibreCAD", time="90 min", tested=TC, links=[Z, CAD],
goal="Place smoke and heat detectors, pull stations and horns so that the plan passes the check. Then size battery and wire.",
hand=r"""
The panel takes 0.35 A for 24 hours, and then 2.1 A for 5 minutes of alarm. Reserve 25%.
$ C&=1.25\,(I_sT_s+I_aT_a)
$ \Delta U&=2\,l\,R'\,I
Compute the battery. Then the voltage drop of a horn line with 45 m, 12.1 Ω/km and 1.2 A.""",
steps="""
1. Do both calculations by hand.
2. Put the current layer to FIRE.
3. Smoke detectors in all rooms except the kitchen: no point of the room is farther than 6.4 m from a detector. Not more devices than needed.
4. The kitchen gets heat detectors: at most 4.2 m. Why no smoke detectors?
5. At each exit: one pull station within 1.5 m.
6. In each room: one horn.
7. Save, and run `python3 check.py fire school.dxf`. Correct until the CODE comes.
8. Draw the riser: panel, detector loop, horn line, battery. Write type and length of the wires.
9. Make the matrix of causes and effects: what happens with a smoke detector, a heat detector, a pull station?
10. **Now let it burn.** Start `python3 building/walk.py school.dxf`. Switch on "Reach of the detectors": red floor is too far away. Set a waste bin on fire in the canteen, walk there, and watch the smoke run along the ceiling to your detector.
11. The fire drill burns a bin at the worst place of each room: `python3 building/walk.py school.dxf drill`. The alarm must come within 30 s, the people must hear it, and cooking may not set it off.""",
checks=r"""
num :: The CODE :: 4538 :: 0 ::  :: All rules for fire. :: check.py fire.
num :: Battery :: 10.7 :: 1.5 :: Ah :: 1.25 · (8.4 + 0.175). Take 12 Ah. :: 5 min = 0.083 h.
num :: Voltage drop of the horn line :: 1.31 :: 1.5 :: V :: 2 · 45 · 0.0121 · 1.2. :: Forth and back.
num :: Smoke detectors in the plan :: 12 :: 0 ::  :: The smallest number: 1+1+2+4+2+2. :: check.py counts them.
mc :: Why does each fire alarm line have a resistor at its end? :: The panel measures a small current, and notices a broken wire :: To save power :: To make it louder :: For lightning :: Supervision.
num :: The CODE of the fire drill :: 3856 :: 0 ::  :: Every room, within 30 s, with a horn. :: python3 building/walk.py school.dxf drill
mc :: A smoke detector hangs 0.5 m beside the wall, and the fire is at the other end of the room. What takes most of the time? :: The smoke must run along the ceiling to the detector :: The panel thinks :: The horn starts slowly :: The wire is long :: Distance divided by the speed of the smoke.
""", fixes="""
"points are too far" :: The message gives you one point. Put the detector in the middle of equal boxes.
"HEAT is wrong in this room" :: Only the kitchen gets heat detectors here.
Your device is not counted :: It must be an inserted block. A copied circle with a letter is not a device. Do not explode the blocks.
""", sol="For example smoke: 101 (4.5, 14.5), 102 (13.5, 14.5), Lab (22.5, 14.5) and (31.5, 14.5), Corridor x = 4.5, 13.5, 22.5, 31.5 at y = 9.5, Office (3, 4) and (9, 4), Canteen (24, 4) and (32, 4).\nHeat: (14, 2), (18, 2), (14, 6), (18, 6).\nThe finished plan is tools/labs/ancil/solutions/school.dxf in the repository.", more="Make the horn line in two circuits, so that one broken wire does not silence the floor.")

lab(3, "Cameras that recognize a face", tool="LibreCAD", time="60 min", tested=TC, links=[Z, CAD],
goal="Place two cameras so that each person at the exits can be recognized: right distance, right angle, enough pixels.",
hand=r"""
The camera has 2560 pixels in width and a lens with 84°. Recognition needs 250 pixels for each meter.
$ w&=\frac{2560}{250}
$ d_{max}&=\frac{w}{2\tan 42^\circ}
Compute the width of the picture and the largest distance. Then the storage: 2 cameras, 6 Mbit/s, 30 days.""",
steps="""
1. Do the calculation by hand.
2. Layer CCTV. The block CAMERA shows its angle with two lines. The short line in the middle is the direction.
3. Insert one camera for each exit, **inside** the corridor. Set the angle in the insert options. 0° looks to the right, 180° to the left.
4. The camera must be at least 2 m away, so that it does not only see hair.
5. The door must be at most 32° beside the middle of the picture.
6. `python3 check.py cctv school.dxf` until the CODE comes.
7. The exit has bright sun behind the persons. Which function of the camera do you need?
8. Look through your cameras: `python3 building/walk.py school.dxf`. At each exit stands a man. The page shows his face with exactly the pixels that your camera has there. Move one camera to 12 m, save, and look again: would you know him?
9. Write the text of a sign for the entrance: who records, why, how long (Data Privacy Act).""",
checks=r"""
num :: The CODE :: 7016 :: 0 ::  :: Both exits are covered. :: check.py cctv.
num :: Width of the picture for 250 pixels for each meter :: 10.24 :: 0.5 :: m :: 2560/250. :: Divide.
num :: Largest distance :: 5.69 :: 1 :: m :: 10.24/(2 · 0.900). :: tan 42° = 0.900.
num :: Storage for 30 days :: 3.89 :: 1.5 :: TB :: 12 Mbit/s · 2,592,000 s/8. :: 1.5 MB/s · 86,400 s · 30.
mc :: The camera is 12 m away, with the same lens. What is the picture good for? :: To see that somebody is there, but not who :: To read a face :: To read an ID card :: Nothing at all :: About 118 pixels for each meter.
mc :: Where may a camera never look? :: Into toilets and changing rooms :: To the exit :: To the parking place :: Into the corridor :: Privacy.
""", fixes="""
"the camera looks 170 degrees past the door" :: Turn it around: the angle in the insert options.
"the camera is not in the corridor" :: From a room, the wall is in the way.
""", sol="For example (5, 10.5) with 191°, and (31, 10.5) with −11° (349°).", more="Use a lens with 30°, and compute from which distance it recognizes a face.")

lab(4, "Program a door controller", tool="C++, Wokwi (ESP32)", time="90 min", tested="Logic tested with g++ 13. The sketch compiles with a test header. Not tested in Wokwi", links=[Z, WK, ("OnlineGDB", "https://www.onlinegdb.com/online_c++_compiler")],
goal="Read a card with the Wiegand protocol, and write the rules of a safe door: lock, exit button, forced door, held door and fire. Test it on the PC, then run it on a simulated ESP32.",
hand=r"""
A card reader sends 26 bits: one parity bit, 8 bits facility, 16 bits card number, one parity bit.

Decode by hand: facility bits `0000 1100`, card bits `0001 0010 0011 0100`. How many different cards are possible in one facility?""",
steps="""
1. Do the decoding by hand.
2. Draw the states of the door: locked, unlocked, open, forced alarm, held alarm. Which event leads where?
3. Open `door.h`. Write `wiegand`: cut out the numbers, and check both parity bits.
4. Write `update` with the four rules in the file. No `delay()`: compare times with `now - tGrant`.
5. `g++ test.cpp -o test` and `./test`. Correct until all 19 tests are right.
6. One test lets the clock run over after 49 days. Why does `now - tGrant` still work, and `now > tGrant + 5000` not?
7. Wokwi: make a new ESP32 project, and copy `sketch.ino`, `door.h` and `diagram.json` into it.
8. Press CARD, move the switch (door contact), wait, press FIRE. Compare the LEDs with your drawing.
9. For the real door: which lock opens without power, and which one stays closed? Which one belongs on an escape way?""",
checks=r"""
num :: The CODE :: 5371 :: 0 ::  :: All 19 tests. :: ./test.
num :: Facility number of the hand example :: 12 :: 0 ::  :: 8 + 4. :: 0000 1100.
num :: Card number of the hand example :: 4660 :: 0 ::  :: 0x1234. :: 4096 + 512 + 48 + 4.
num :: Different cards in one facility :: 65536 :: 0 ::  :: 2¹⁶. :: 16 bits.
mc :: Which lock is right for an escape way? :: Fail-safe: it opens when the power is lost :: Fail-secure: it stays closed :: No lock is allowed :: A padlock :: People first.
mc :: Why is the plain Wiegand signal weak against attackers? :: The number is sent without encryption, and everybody can record and repeat it :: It is too slow :: It has no card number :: It needs too much power :: OSDP has encryption.
""", fixes="""
"the door closes and locks at once" is wrong :: When the door was open and is now closed, end the permission.
"a second person without a card" is wrong :: The first grant must end when the door closes.
The parity test fails :: The first bit covers the 12 bits after it (even), the last bit the 12 bits before it (odd).
""", sol="See tools/labs/ancil/solutions/door/door.h in the repository. The heart of it:\n\nif (grant && !open) { allowed = true; tGrant = now; }\nif (allowed && !open && !wasOpen && now - tGrant >= UNLOCK_MS) allowed = false;\nif (open && !wasOpen) { tOpen = now; if (!allowed && !fire) forced = true; }\nif (!open && wasOpen) allowed = grant;\nheld = open && !fire && now - tOpen >= HELD_MS;\nlocked = !(allowed || fire);", more="Add anti-passback: a card that is inside cannot come in again.")

lab(5, "Measure a hall with one clap", tool="Audacity", time="60 min", tested="Numbers tested with Python. The recording opens in Audacity 3.4", links=[Z, AU],
goal="Somebody clapped in a hall and recorded it. Find the reverberation time, an echo and a feedback tone, and say what the hall needs.",
hand=r"""
The hall has a volume of 1,200 m³.
$ RT_{60}&=\frac{0.161\,V}{A}
$ t&=\frac{d}{343}
For speech, 1.0 s is good. Compute the absorption A for 1.9 s and for 1.0 s. How many m² of perfect absorber are missing?""",
steps="""
1. Open `hall.wav` in Audacity. Click on the name of the track, and change the scale to "Logarithmic (dB)".
2. The clap is at 0.5 s. A second, smaller clap comes later: this is the echo. Measure the time between both.
3. Compute the way of the sound, and the distance of the wall (half of it).
4. The sound dies as a straight line in dB. Measure the time for 20 dB, for example from −25 to −45 dB. RT60 is three times this time.
5. At 4.5 s, a tone begins and becomes louder: feedback. Select 6 s to 7 s, and use Analyze, Plot Spectrum. Which frequency is it?
6. Effect, Notch Filter with this frequency (Q = 10). Listen before and after.
7. Clap in your classroom or in a church, record it with your phone, and measure the same.
8. The speakers: 42 ceiling speakers with 3 W on a 100 V line. Compute the amplifier with 25% reserve.""",
checks=r"""
rng :: Reverberation time RT60 :: 1.7 :: 2.1 :: s :: About 1.9 s. :: 3 · the time for 20 dB.
num :: Time of the echo :: 140 :: 5 :: ms :: 0.64 − 0.50 s. :: Zoom in.
num :: Distance of the wall :: 24 :: 6 :: m :: 343 · 0.14/2. :: The sound goes there and back.
num :: Frequency of the feedback :: 1250 :: 3 :: Hz :: The peak in the spectrum. :: Plot Spectrum, size 8192 or more.
num :: Missing absorption for 1.0 s :: 91.5 :: 3 :: m² :: 193.2 − 101.7. :: Compute A two times.
num :: Amplifier for 42 speakers :: 157.5 :: 1 :: W :: 126 · 1.25. Take 200 W. :: 42 · 3 W.
mc :: The speech is loud, but nobody understands it. What helps most? :: Absorbers and speakers near the people :: More power :: One very large speaker :: A longer cable :: More power makes the reverberation louder too.
""", fixes="""
You do not see a straight line :: Change the scale of the track to dB, and zoom in to 0.5 to 2.5 s.
The spectrum shows many peaks :: Select only the part from 6 to 7 s.
""", sol="RT60 about 1.9 s, echo after 140 ms (wall in 24 m), feedback at 1250 Hz.", more="Compute the delay for speakers in the back, 17 m behind the front speakers: 17/343 = 50 ms, plus 15 ms, so that the voice seems to come from the front.")

lab(6, "Data network: rack and cables", tool="LibreCAD", time="75 min", tested=TC, links=[Z, CAD],
goal="Place the data sockets and the rack so that the cables are short, and make the material list.",
hand=r"""
Cables run along the walls and in the ceiling.
$ l=1.1\,(|\Delta x|+|\Delta y|)+7
The 7 m are for going up and down, and for the ends. Compute the cable for a socket that is 10 m to the right and 8 m up. How far away can the socket be for 90 m?""",
steps="""
1. Do the calculation by hand.
2. Layer DATA. The office and the lab get one double socket (block OUTLET) for each 10 m². How many are this?
3. Put them along the walls. Use Move/Copy with several copies.
4. Place the RACK. Not in the kitchen, and not in the corridor. Where is the shortest way to all sockets?
5. `python3 check.py data school.dxf`. The program counts two cables for a socket and one for each camera. Read the lengths.
6. The mean cable must be shorter than 24.5 m. Move the rack until it is.
7. Write numbers beside the sockets: rack – panel – port, for example A-1-07.
8. Material list: cable boxes with 305 m, sockets, patch panels with 24 ports, switch, patch cords. Which switch do you need for the cameras?
9. Look at your cables in 3D: `python3 building/walk.py school.dxf`, and switch on "Data cables". Open the rack room. Which way would you take for the cable tray?
10. What does a cable tester measure? Name four values, and explain NEXT.""",
checks=r"""
num :: The CODE :: 2963 :: 0 ::  :: Enough sockets and a good place for the rack. :: check.py data.
num :: Cable of the hand example :: 26.8 :: 0.5 :: m :: 1.1 · 18 + 7. :: Add both ways first.
num :: Longest way |Δx| + |Δy| for 90 m :: 75.5 :: 0.5 :: m :: (90 − 7)/1.1. :: Turn the formula around.
num :: Double sockets in office and lab together :: 23 :: 0 ::  :: 10 + 13. :: 9.6 and 12.6, rounded up.
num :: PoE power for the switch: 2 cameras with 9 W, 25% reserve :: 22.5 :: 1 :: W :: 18 · 1.25. :: Small, but look at more cameras later.
mc :: Why is 90 m the limit for the fixed cable? :: With 10 m of patch cords it is 100 m: more loss and delay break Ethernet :: Copper is expensive :: The cable is sold in 90 m :: The law of Ohm :: The whole channel has 100 m.
""", fixes="""
"A better place for the RACK" :: Most sockets are in the lab and in the office. The rack belongs between them.
Too few sockets :: A socket on the wall line can count for the neighbor room. Move it 0.3 m inside.
""", sol="The rack in the corner of room 102, for example (17.5, 11.6): mean 23.8 m, together about 1,190 m, 5 boxes.", more="Add a second floor with the same plan, and a fiber between the two racks.")

lab(7, "Teach a building to save energy", tool="Node-RED", time="90 min", tested="Tested with Node-RED 5.0 (Node.js 22)", links=[Z, NR],
goal="Connect the control of a lecture hall with blocks: air conditioner, fresh air and light. A day passes in 30 seconds. The people must feel well, and the energy must stay below 42 kWh.",
hand=r"""
The air conditioner takes 5 kW, the fan 0.4 kW, the light 0.8 kW.
$ E=\sum P\,t
Compute the energy of a day if everything runs for 24 hours. And if the air conditioner runs for 6 hours, the fan and the light for 8 hours?""",
steps="""
1. Install Node-RED (needs Node.js): `npm install -g node-red`, then `node-red`. Open `localhost:1880` in the browser.
2. Menu, Import: `hall.json`. Deploy. Press "Start a new day", and wait for the result under "Result".
3. Connect a Debug node to the first output of "Lecture hall". You see a message each minute: `{ hour, occupied, temp, co2, lux }`.
4. **Light:** a Switch node on `msg.payload.occupied`, a second one on `msg.payload.lux` (less than 300), then a Change node that sets `msg.payload` to true or false, then "Light".
5. **Fresh air:** on above 900 ppm, off below 650 ppm. Between them, no message: the fan stays as it is. This is hysteresis.
6. **Air conditioner:** the same with the temperature. Below 27 °C is good.
7. The first people sit in a hot room, because the cooling starts too late. Use `msg.payload.hour` to start 30 minutes early.
8. The rules: warm at most 30 min, bad air at most 20 min, dark at most 20 min, at most 30 starts of the compressor, at most 42 kWh.
9. Change the two temperatures. Find the setting with the lowest energy that still keeps the rules.""",
checks=r"""
num :: The CODE :: 6482 :: 0 ::  :: All five rules. :: The node "Result".
num :: Energy if everything runs for 24 h :: 148.8 :: 0.5 :: kWh :: 6.2 · 24. :: Add the powers.
num :: Energy with 6 h and 8 h :: 39.6 :: 0.5 :: kWh :: 30 + 3.2 + 6.4. :: Part by part.
mc :: You use only one temperature (on above 25, off below 25). What happens? :: The compressor starts and stops all the time, and breaks early :: It saves energy :: Nothing :: The room is colder :: Hysteresis protects it.
mc :: The CO₂ sensor is broken and always shows 420 ppm. What does a good control do? :: It notices that the value never changes, gives an alarm, and uses the time plan :: It switches off all :: It believes the sensor :: It opens the door :: Plan for broken sensors.
""", fixes="""
Nothing happens after "Start a new day" :: Press Deploy first.
The light flickers between on and off :: Two ways send different messages at the same time. Check `occupied` first, and only then the brightness.
The day is dark in the result, but the light is on :: The value must be true (boolean), not the text "true".
""", sol="Time plan (Switch on payload.hour): 7.5 to 11.3, 12.4 to 15.8, 17.6 to 19.8. Inside: on above 26.3 °C, off below 24.3 °C. Outside: off.\nFan: on above 900, off below 650, off when nobody is there. Light: on when somebody is there and lux < 300.\nResult here: 11 starts, 35.0 kWh.\nImport tools/labs/ancil/solutions/hall.json from the repository to compare.", more="Connect a real ESP32 with a temperature sensor over MQTT, and show the values in a dashboard.")

lab(8, "From the plan to the price", tool="LibreOffice or Excel", time="60 min", tested="Tested with LibreOffice", links=[Z, LO],
goal="Make a bill of quantities for your plan: material, waste, labor, overhead, profit and VAT.",
hand=r"""
The direct cost of a job is ₱320,000. OCM is 12%, profit 10% and VAT 12%.
$ P&=320\,000(1.12)(1.10)
$ P_{VAT}&=1.12\,P
Compute both prices. Then compute the labor time of 30 sockets (1.5 h) and 8 cameras (3 h) for 3 workers.""",
steps="""
1. Do the calculation by hand.
2. Open `boq.csv`. In LibreOffice, tick "Evaluate formulas". The total must be ₱744,037.
3. Read every formula. Where is the waste? Where are the percentages?
4. Change the price of the cable box to ₱9,000, and read the new total. Then set it back.
5. Make a copy, and fill in the quantities of **your** school plan: `check.py` counts the devices, and the cable.
6. Look for real prices from two suppliers. Write the source and the date beside each price.
7. Add the labor: hours for each device, workers, days.
8. Write the offer on one page: what is included, what is **not** included, how long the price is valid, and how the owner pays.""",
checks=r"""
num :: Price before VAT :: 394240 :: 0.2 :: ₱ :: 320,000 · 1.232. :: Multiply both.
num :: Price with VAT :: 441549 :: 0.2 :: ₱ :: 394,240 · 1.12. :: Not 34% more, but 38%.
num :: Days for the sockets and cameras with 3 workers :: 2.88 :: 2 :: days :: 69 h/24 h. :: 45 + 24 = 69 h.
num :: Total with the cable at ₱9,000 for a box :: 763907 :: 0.3 :: ₱ :: 14,400 more material, times 1.38. :: Change cell D7.
mc :: You forgot the permit fee of ₱15,000. What does it cost you? :: It comes out of your profit :: Nothing :: The owner pays always :: The VAT falls :: Check the list twice.
mc :: The owner asks for 20% off. What is the best answer? :: You offer less work for less money, and show what falls away :: You say yes, and use bad cable :: You say yes, and add it later :: You leave :: The price follows the work.
""", fixes="""
The total is too low by some percent :: Multiply the percentages (1.12 · 1.10 · 1.12 = 1.38). Do not add 34%.
You see text like =B2*D2 :: Import again, and tick "Evaluate formulas".
""", sol="₱320,000 · 1.12 · 1.10 = ₱394,240. With VAT ₱441,549.", more="Add a sheet with the labor of each day, and one with the payments: 20% down, progress bills and 10% retention.")

lab(9, "Final project: the systems of a clinic", m=8, project=True, tool="LibreCAD and all others", time="8 to 12 hours", tested=TC, links=[Z, CAD, LO],
goal="""Design all ancillary systems of a new floor, a clinic with 11 rooms, and make the documents that a builder needs. The drawing must pass all four checks at the same time.

| System | Rule
| Fire | smoke 6.4 m, heat 4.2 m in the pantry, pull station at each exit, a horn in each room
| Cameras | two, both exits, 250 pixels for each meter
| Data | one double socket for each 10 m² in offices, lab and X-ray. Mean cable below 23 m
| Sound | speakers: every point within 3.6 m, one for each 5 m × 5 m""",
hand=r"""
Take the waiting room: 14 m × 10 m.
Compute by hand: the smoke detectors (9.1 m), the speakers (5 m), and the largest distance from a speaker in the middle of its box to the corner of the box.""",
steps="""
1. Do the waiting room by hand.
2. Open `clinic.dxf`. Make a table with all rooms: size, use, number of each device.
3. Place the fire devices. `python3 check.py fire clinic.dxf`.
4. Place the cameras, the sockets, the rack and the speakers. Check each system alone.
5. `python3 check.py all clinic.dxf` must print the CODE.
6. Walk through the clinic with `python3 building/walk.py clinic.dxf`, and look at each device: does a door, a cabinet or a lamp stand in its way? Then the fire drill: `python3 building/walk.py clinic.dxf drill`.
7. Draw the riser diagram with panel, rack, amplifier and power supplies, and one detail of a door with lock, reader and exit button.
8. Calculations on one page: battery of the fire panel, voltage drop of the longest horn line, storage of the cameras, power of the amplifier.
9. Which doors of a clinic need access control? Use your controller from Lab 4, and write the rules for the records room.
10. Bill of quantities with prices (Lab 8).
11. Specification with one page, and a test plan with one page: who tests what, with which tool, and what is a pass?
12. Print the plans at 1:100 on A2 or A1, with title block and legend.
13. Give the set to a classmate as "owner". He must find three questions. Answer them in revision B.""",
checks=r"""
num :: The CODE of `check.py all` :: 8895 :: 0 ::  :: All four systems. :: Correct one system after the other.
num :: Smoke detectors in the waiting room :: 4 :: 0 ::  :: 2 × 2. :: 14/9.1 and 10/9.1, rounded up.
num :: Speakers in the waiting room :: 6 :: 0 ::  :: 3 × 2. :: 14/5 and 10/5.
num :: Middle to corner in a box with 4.67 m × 5 m :: 3.42 :: 1 :: m :: √(2.33² + 2.5²). Below 3.6 m. :: Half of both sides.
num :: Smoke detectors on the whole floor :: 27 :: 0 ::  :: The smallest number. :: check.py counts them.
mc :: Which person must sign the plans of an electronics system in the Philippines? :: A licensed Professional Electronics Engineer (PECE) :: The electrician :: The architect alone :: The owner :: RA 9292.
num :: The CODE of the fire drill in the clinic :: 7204 :: 0 ::  :: Eleven rooms. :: python3 building/walk.py clinic.dxf drill
""", fixes="""
The numbers of the check do not change :: Save the drawing as DXF first, and check the name of the file.
"heat, water or people" :: The rack may not be in the pantry or in the corridor.
Too many speakers in the corridor :: 48/5 gives 10, 3/5 gives 1.
""", sol="The finished plan is tools/labs/ancil/solutions/clinic.dxf in the repository: 27 SMOKE, 2 HEAT, 2 PULL, 11 HORN, 2 CAMERA, 34 OUTLET, 1 RACK at (25, 13.6), 56 SPEAKER, 1,542 m of cable. Open it only after your own try.", more="Do the same with a real building: ask your school for a floor plan, or measure one floor yourself.")
if __name__ == "__main__": write("ancil", SETUP); pack("ancil")
