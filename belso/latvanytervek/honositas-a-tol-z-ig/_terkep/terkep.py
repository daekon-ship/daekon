"""Kezdőképernyő-térkép: Közép-Európa (Natural Earth, közkincs), Magyarország kiemelve, útvonalak.
Kimenet: ../../../../public/latvanytervek/honositas-a-tol-z-ig/partials/terkep.svg.html (a hero__stage-be illesztjük)."""
import json, math, sys
NE = "/home/claude/nvkelso/natural-earth-vector/geojson/"
W, H = 1000, 700
LON0, LAT0 = 18.2, 47.3
def laea(lon, lat):
    l, p, l0, p0 = map(math.radians, (lon, lat, LON0, LAT0))
    k = math.sqrt(2 / (1 + math.sin(p0)*math.sin(p) + math.cos(p0)*math.cos(p)*math.cos(l-l0)))
    return k*math.cos(p)*math.sin(l-l0), k*(math.cos(p0)*math.sin(p) - math.sin(p0)*math.cos(p)*math.cos(l-l0))
# keret: x a [-0.205, 0.205] tartományban kb. → skála
S = 5600.0; CX, CY = W*0.55, H*0.50
def P(lon, lat):
    x, y = laea(lon, lat); return CX + x*S, CY - y*S
def rdp(pts, eps):
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]; dx, dy = b[0]-a[0], b[1]-a[1]; n = math.hypot(dx, dy) or 1e-9
    dmax, idx = 0, 0
    for i in range(1, len(pts)-1):
        d = abs(dy*pts[i][0] - dx*pts[i][1] + b[0]*a[1] - b[1]*a[0]) / n
        if d > dmax: dmax, idx = d, i
    if dmax > eps: return rdp(pts[:idx+1], eps)[:-1] + rdp(pts[idx:], eps)
    return [a, b]
PAD = 260
def ring_d(ring, eps):
    pts = [P(*c[:2]) for c in ring]
    if all(x < -PAD or x > W+PAD or y < -PAD or y > H+PAD for x, y in pts): return ""
    pts = [(min(max(x, -PAD), W+PAD), min(max(y, -PAD), H+PAD)) for x, y in pts]
    if pts[0] == pts[-1]: pts = pts[:-1]
    m = max(range(len(pts)), key=lambda i: (pts[i][0]-pts[0][0])**2+(pts[i][1]-pts[0][1])**2)
    pts = rdp(pts[:m+1], eps)[:-1] + rdp(pts[m:] + [pts[0]], eps)[:-1]
    if len(pts) < 3: return ""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
def geom_d(g, eps, minarea=0):
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    out = []
    for poly in polys:
        pts = [P(*c[:2]) for c in poly[0]]
        a = abs(sum(pts[i][0]*pts[i-1][1] - pts[i-1][0]*pts[i][1] for i in range(len(pts))))/2
        if a < minarea: continue
        out += [ring_d(r, eps) for r in poly]
    return "".join(out)
def line_d(g, eps):
    lines = g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]
    out = []
    for ln in lines:
        pts = rdp([P(*c[:2]) for c in ln], eps)
        if len(pts) >= 2: out.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts))
    return "".join(out)

c50 = json.load(open(NE + "ne_50m_admin_0_countries.geojson"))["features"]
c10 = json.load(open(NE + "ne_10m_admin_0_countries.geojson"))["features"]
iso = lambda f: f["properties"].get("ADM0_A3") or f["properties"]["ISO_A3"]
hu = next(f for f in c10 if iso(f) == "HUN")
others = []
for f in c50:
    if iso(f) == "HUN": continue
    d = geom_d(f["geometry"], 1.1, minarea=30)
    if d: others.append((iso(f), d))
hud = geom_d(hu["geometry"], .45)
# Balaton (10m tavak)
lakes = json.load(open(NE + "ne_10m_lakes.geojson"))["features"]
bal = next(f for f in lakes if "Balaton" in str(f["properties"].get("name")))
bald = geom_d(bal["geometry"], .35)
# Duna és Tisza – csak Magyarország környékén
riv = json.load(open(NE + "ne_10m_rivers_lake_centerlines.geojson"))["features"]
def clip_lines(g, box):
    lines = g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]
    res = []
    for ln in lines:
        cur = []
        for lon, lat, *_ in ln:
            if box[0] <= lon <= box[2] and box[1] <= lat <= box[3]: cur.append((lon, lat))
            elif cur: res.append(cur); cur = []
        if cur: res.append(cur)
    return {"type": "MultiLineString", "coordinates": res}
HB = (16.0, 45.7, 22.95, 48.6)
rivd = ""
for f in riv:
    n = f["properties"].get("name") or ""
    if n in ("Danube", "Tisza", "Duna", "Dunav", "Donau"):
        rivd += line_d(clip_lines(f["geometry"], HB), .8)

# útvonalak: valós irány Magyarország felől; ha a pont kívül esik, a keret szélére húzzuk
ORIG = [("D", 10.0, 50.6, False), ("NL", 5.3, 52.2, False), ("B", 4.5, 50.6, False), ("F", 2.5, 47.0, False),
        ("CH", 8.2, 46.8, True), ("I", 11.3, 44.6, False), ("A", 14.6, 47.7, False), ("CZ", 15.0, 49.7, False),
        ("USA", -40.0, 44.0, True)]
hu_rings = []
for poly in (hu["geometry"]["coordinates"] if hu["geometry"]["type"] == "MultiPolygon" else [hu["geometry"]["coordinates"]]):
    hu_rings.append([P(*c[:2]) for c in poly[0]])
def inside(x, y):
    c = False
    for r in hu_rings:
        j = len(r) - 1
        for i in range(len(r)):
            xi, yi = r[i]; xj, yj = r[j]
            if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-12) + xi: c = not c
            j = i
    return c
HUc = P(19.3, 47.05)
EX = (46, 40, W - 40, H - 46)  # belső keret a kiindulópontoknak
routes = []
TGT = {"NL": (17.9, 47.62), "D": (18.6, 47.55), "CZ": (19.4, 47.8), "B": (17.6, 47.55), "USA": (17.2, 47.25),
       "A": (17.0, 47.45), "F": (17.1, 46.95), "CH": (17.5, 46.55), "I": (18.0, 46.15)}
FIX = {"NL": (70, 58), "D": (238, 40), "B": (46, 160), "USA": (46, 250), "F": (46, 345), "CH": (46, 450)}
for code, lon, lat, vam in ORIG:
    x0, y0 = P(lon, lat)
    edge = False
    if code in FIX: (x0, y0), edge = FIX[code], True
    elif not (EX[0] <= x0 <= EX[2] and EX[1] <= y0 <= EX[3]):
        dx, dy = x0 - HUc[0], y0 - HUc[1]
        ts = []
        if dx: ts += [(EX[0] - HUc[0]) / dx, (EX[2] - HUc[0]) / dx]
        if dy: ts += [(EX[1] - HUc[1]) / dy, (EX[3] - HUc[1]) / dy]
        t = min(t for t in ts if t > 0)
        x0, y0 = HUc[0] + dx * t, HUc[1] + dy * t; edge = True
    x1, y1 = P(*TGT[code])
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    if ny > 0: nx, ny = -nx, -ny
    bend = .16 * L
    cx, cy = (x0 + x1) / 2 + nx * bend, (y0 + y1) / 2 + ny * bend
    q = lambda t: ((1-t)**2*x0 + 2*(1-t)*t*cx + t*t*x1, (1-t)**2*y0 + 2*(1-t)*t*cy + t*t*y1)
    te = next(t/400 for t in range(401) if inside(*q(t/400)))
    te = max(te - 14 / L, .05)            # kis rés a határ előtt
    # a görbe [0, te] szakasza újra kvadratikus Bézierként (de Casteljau)
    ex, ey = q(te); ccx, ccy = (1-te)*x0 + te*cx, (1-te)*y0 + te*cy
    routes.append(dict(code=code, vam=vam, edge=edge, x0=x0, y0=y0, cx=ccx, cy=ccy, ex=ex, ey=ey))
json.dump(dict(W=W, H=H, hu=hud, bal=bald, riv=rivd, others=others, routes=routes, huc=HUc), open("terkep.json", "w"))
print(len(hud), len(bald), len(rivd), sum(len(d) for _, d in others), HUc)
