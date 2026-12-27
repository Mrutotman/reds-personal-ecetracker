from kit import *
from aic_core import eng, E_
c = Course("ancil", "ECEN 462", "Electronic Ancillary System",
           "Open references: NFPA 72 (free online reading), Philippine Electronics Code Books 1 and 2, Fire Code IRR (RA 9514), TIA-568 and TIA-569 guides, IEC 62676-4 overviews",
           "A hands-on course with real tools: design fire alarm, CCTV, cabling and sound in LibreCAD with a plan checker, program a door controller, measure a hall in Audacity and control a building in Node-RED. Eight labs and one final project.", 462, "AX")
ENV.update(eng=eng)
def spl(s, P, d): return s + 10 * math.log10(P) - 20 * math.log10(d)
def vd(L, I, A): return 2 * L * I * .0172 / A
ENV.update(spl=spl, vd=vd)
