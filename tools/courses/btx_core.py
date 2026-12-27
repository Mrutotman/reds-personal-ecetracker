from kit import *
c = Course("btx", "ECEN 463", "Broadcast Transmission and Distribution",
           "Open references: open course notes on broadcast engineering; ITU-R and ARIB overviews of ISDB-T; ICNIRP limits; NTC practice",
           "A hands-on course with real tools: build an FM stereo signal in GNU Radio, measure digital TV in Octave, design antennas with NEC, plan coverage with SPLAT!, and make transport and internet streams with FFmpeg. Eight labs and one final project.", 463, "BT")
def db(x): return 10 * math.log10(x)
def db20(x): return 20 * math.log10(x)
def isdb(b, r, g, seg=13): return seg * 384 * b * r * (188 / 204) / (1008e-6 * (1 + g)) / 1e6
ENV.update(db=db, db20=db20, isdb=isdb)
