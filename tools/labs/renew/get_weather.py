"""Real weather for your own town, from NASA POWER (free, no account), as a file for SAM and for the live view.

  python3 get_weather.py 14.60 120.98 2025 manila.csv      (latitude, longitude, year, name of the file)

Needs the internet and Python 3.8 or newer. NASA computes these numbers from satellites and a weather model, for areas of about 50 to 100 km:
good for the mean of a region, not for one hill with strong wind."""
import json, sys, urllib.request
NAMES = dict(GHI="ALLSKY_SFC_SW_DWN", DNI="ALLSKY_SFC_SW_DNI", DHI="ALLSKY_SFC_SW_DIFF", Tdry="T2M", Wspd="WS10M", Pres="PS")
def table(data, lat, lon, zone=8):
    """Turns the answer of NASA into the lines of a SAM file. Missing hours (-999) take the value of the hour before."""
    P = data["properties"]["parameter"]; keys = sorted(P[NAMES["GHI"]]); out, last, miss = [], {}, 0
    for k in keys:
        if k[4:8] == "0229": continue                      # SAM wants 365 days
        v = {}
        for n, q in NAMES.items():
            x = P.get(q, {}).get(k, -999)
            if x is None or x < -900: x = last.get(n, 0); miss += 1
            v[n] = last[n] = x
        v["GHI"], v["DNI"], v["DHI"] = (max(0, v[n]) for n in ("GHI", "DNI", "DHI"))
        out.append(f'{k[:4]},{int(k[4:6])},{int(k[6:8])},{int(k[8:10])},30,{v["GHI"]:.0f},{v["DNI"]:.0f},{v["DHI"]:.0f},{v["Tdry"]:.1f},{v["Wspd"]:.1f},{v["Pres"] * 10:.0f},0.2')
    head = ["Source,Location ID,City,State,Country,Latitude,Longitude,Time Zone,Elevation", f"NASA POWER,1,my town,-,PH,{lat},{lon},{zone},10", "Year,Month,Day,Hour,Minute,GHI,DNI,DHI,Tdry,Wspd,Pres,Albedo"]
    return head + out, miss
if __name__ == "__main__":
    if len(sys.argv) != 5: sys.exit(__doc__)
    lat, lon, year, name = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    url = f"https://power.larc.nasa.gov/api/temporal/hourly/point?parameters={','.join(NAMES.values())}&community=RE&longitude={lon}&latitude={lat}&start={year}0101&end={year}1231&format=JSON&time-standard=LST"
    print("Asking NASA POWER. This takes up to a minute.")
    try: data = json.load(urllib.request.urlopen(url, timeout=120))
    except Exception as e: sys.exit(f"No answer from NASA POWER: {e}")
    L, miss = table(data, lat, lon); open(name, "w", newline="\n").write("\n".join(L) + "\n"); g = [int(l.split(",")[5]) for l in L[3:]]; w = [float(l.split(",")[9]) for l in L[3:]]
    print(f"{name}: {len(L) - 3} hours, {miss} missing values replaced. Sun {sum(g) / 1000:.0f} kWh/m2 in the year, mean wind {sum(w) / len(w):.1f} m/s")
