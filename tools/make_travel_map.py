"""Static no-JS fallback globe for travel.html (draft/images/travel-map.svg).
Same data and projection as js/globe.js. Run: python3 make_travel_map.py"""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
_root = os.path.join(HERE, "..")
# Workspace layout keeps the site in ../draft; in the repo the site is the parent of tools/.
DRAFT = os.path.join(_root, "draft") if os.path.isdir(os.path.join(_root, "draft")) else _root
VISITED = "USA CAN TWN JPN KOR HKG THA SGP MYS IND PLW CHE GBR ISL AUS NZL".split()
LON0, LAT0 = 128, 22
S, R = 640, 318

def proj(lon, lat):
    lam = math.radians(lon - LON0); ph = math.radians(lat); ph0 = math.radians(LAT0)
    x = math.cos(ph) * math.sin(lam)
    y = math.cos(ph0) * math.sin(ph) - math.sin(ph0) * math.cos(ph) * math.cos(lam)
    z = math.sin(ph0) * math.sin(ph) + math.cos(ph0) * math.cos(ph) * math.cos(lam)
    if z < 0:  # push hidden points onto the rim
        d = math.hypot(x, y) or 1; x, y = x / d, y / d
    return S / 2 + x * R, S / 2 - y * R, z

def ring_path(ring):
    pts = [proj(lo, la) for lo, la in ring]
    if all(p[2] < 0 for p in pts): return ""
    return "M" + "L".join("%.1f,%.1f" % (p[0], p[1]) for p in pts) + "Z"

def line_path(line):
    out, cur = [], []
    for lo, la in line:
        x, y, z = proj(lo, la)
        if z > 0: cur.append("%.1f,%.1f" % (x, y))
        elif cur: out.append(cur); cur = []
    if cur: out.append(cur)
    return "".join("M" + "L".join(c) for c in out if len(c) > 1)

data = json.load(open(os.path.join(DRAFT, "images", "globe-countries.json")))
q = data["q"]
land, hi = [], []
for iso, polys in data["lands"]:
    d = "".join(ring_path([(a / q, b / q) for a, b in poly[0]]) for poly in polys)
    if d: (hi if iso in VISITED else land).append(d)
grat = []
for lon in range(-180, 180, 30): grat.append(line_path([(lon, la) for la in range(-90, 91, 5)]))
for lat in range(-60, 61, 30): grat.append(line_path([(lo, lat) for lo in range(-180, 181, 5)]))

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" role="img" aria-labelledby="travel-map-title">
<title id="travel-map-title">Countries Kristen has visited, shown on a globe</title>
<style>
.globe-ocean {{ fill: #F3EEE4; }}
.land {{ fill: #EDE1CB; stroke: #1A1917; stroke-opacity: 0.18; stroke-width: 0.45; stroke-linejoin: round; }}
.land-hi {{ fill: #D4A453; stroke: #1A1917; stroke-opacity: 0.22; stroke-width: 0.45; stroke-linejoin: round; }}
.graticule {{ stroke: #1A1917; stroke-opacity: 0.09; stroke-width: 0.4; }}
.globe-limb {{ stroke: #1A1917; stroke-opacity: 0.22; stroke-width: 1.1; fill: none; }}
</style>
<defs><clipPath id="globe-clip"><circle cx="{S//2}" cy="{S//2}" r="{R}"/></clipPath></defs>
<circle class="globe-ocean" cx="{S//2}" cy="{S//2}" r="{R}"/>
<g class="graticule" fill="none" clip-path="url(#globe-clip)"><path d="{"".join(grat)}"/></g>
<g class="land" clip-path="url(#globe-clip)"><path d="{"".join(land)}"/></g>
<g class="land-hi" clip-path="url(#globe-clip)"><path d="{"".join(hi)}"/></g>
<circle class="globe-limb" cx="{S//2}" cy="{S//2}" r="{R}"/>
</svg>
'''
open(os.path.join(DRAFT, "images", "travel-map.svg"), "w").write(svg)

# Pin positions (percent) for the fallback figure.
PINS = {"Taiwan": (121, 23.7), "Japan": (138, 36.5), "Korea": (127.8, 36.4), "Hong Kong": (114.17, 22.3),
        "Thailand": (100.5, 13.75), "Singapore": (103.82, 1.35), "Malaysia": (102, 3.5), "India": (77.6, 12.97),
        "Palau": (134.5, 7.5), "Australia": (134, -25), "New Zealand": (171, -43.5)}
for k, (lo, la) in PINS.items():
    x, y, z = proj(lo, la)
    print(k, "left:%.2f%%;top:%.2f%%" % (x / S * 100, y / S * 100), "visible" if z > 0.15 else "hidden")
