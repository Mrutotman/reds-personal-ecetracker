from kit import *
c = Course("renew", "ECEN 452", "Renewable Energy Systems",
           "Open references: open course notes on solar, wind and hydro power; RA 9513 (Renewable Energy Act of 2008); DOE and ERC overviews",
           "Energy resources, solar PV design, wind, hydro, biomass and geothermal power, storage, grid integration, and the economics and law of renewable energy.", 452, "RN")
def crf(i, n): return i * (1 + i) ** n / ((1 + i) ** n - 1)
ENV.update(crf=crf)
