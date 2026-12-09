import json, math
from terkep import P, laea, W, H
d = json.load(open("terkep.json"))
def grat():
    out = []
    for lon in range(0, 41, 2):
        pts = [P(lon, la/4) for la in range(150, 230)]
        out.append("M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in pts))
    for lat in range(38, 57, 2):
        pts = [P(lo/2, lat) for lo in range(0, 81)]
        out.append("M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in pts))
    return "".join(out)
HX, HY = d["huc"]
NAMES = {"D": "Németország", "NL": "Hollandia", "B": "Belgium", "F": "Franciaország", "CH": "Svájc", "I": "Olaszország", "A": "Ausztria", "CZ": "Csehország", "USA": "Egyesült Államok"}
routes_svg, chips = [], []
for i, r in enumerate(d["routes"]):
    pd = f'M{r["x0"]:.1f} {r["y0"]:.1f}Q{r["cx"]:.1f} {r["cy"]:.1f} {r["ex"]:.1f} {r["ey"]:.1f}'
    ang = math.degrees(math.atan2(r["ey"]-r["cy"], r["ex"]-r["cx"]))
    cls = "rt" + (" rt--vam" if r["vam"] else "")
    routes_svg.append(
        f'<g class="{cls}" data-code="{r["code"]}">'
        f'<mask id="rm{i}" maskUnits="userSpaceOnUse" x="-60" y="-60" width="{W+120}" height="{H+120}"><path class="rt__rev" d="{pd}" pathLength="1"/></mask>'
        f'<path class="rt__glow" d="{pd}" mask="url(#rm{i})"/>'
        f'<path class="rt__line" id="rp{i}" d="{pd}" mask="url(#rm{i})"/>'
        f'<path class="rt__head" d="M-9 -5.5L0 0L-9 5.5" transform="translate({r["ex"]:.1f} {r["ey"]:.1f}) rotate({ang:.1f})"/>'
        + (f'<circle class="rt__o" cx="{r["x0"]:.1f}" cy="{r["y0"]:.1f}" r="4"/>' if not r["edge"] else "")
        + '</g>')
    x, y = (r["x0"] / W * 100, r["y0"] / H * 100)
    chips.append(f'<span class="cc{" cc--vam" if r["vam"] else ""}{" cc--edge" if r["edge"] else ""}" data-code="{r["code"]}" style="left:{x:.2f}%;top:{y:.2f}%" title="{NAMES[r["code"]]}">{r["code"]}</span>')
land = "".join(f'<path d="{p}"/>' for _, p in d["others"])
ext = "".join(f'<use href="#hu-shape" y="{k*1.7:.1f}" fill="{c}"/>' for k, c in [(7,"#081232"),(6,"#0A173F"),(5,"#0C1C4C"),(4,"#0F2259"),(3,"#122867"),(2,"#152E75"),(1,"#183585")])
svg = f'''<svg class="map" viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false">
  <defs>
    <radialGradient id="mf" cx="{HX/W:.3f}" cy="{HY/H:.3f}" r=".72"><stop offset=".35" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
    <mask id="mfade" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="url(#mf)"/></mask>
    <linearGradient id="hug" x1="0" y1="0" x2=".35" y2="1"><stop offset="0" stop-color="#4C7DFF"/><stop offset=".55" stop-color="#2A5BE8"/><stop offset="1" stop-color="#1B3FB4"/></linearGradient>
    <radialGradient id="hush" cx=".38" cy=".25" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/></radialGradient>
    <filter id="hublur" x="-30%" y="-50%" width="160%" height="200%"><feGaussianBlur stdDeviation="16"/></filter>
    <path id="hu-shape" d="{d["hu"]}"/>
  </defs>
  <g class="map__base" mask="url(#mfade)">
    <path class="map__grat" d="{grat()}"/>
    <g class="map__land">{land}</g>
  </g>
  <g class="map__hu">
    <use class="map__hu-glow" href="#hu-shape" filter="url(#hublur)"/>
    <g class="map__hu-ext">{ext}</g>
    <use class="map__hu-top" href="#hu-shape"/>
    <use class="map__hu-sheen" href="#hu-shape"/>
    <path class="map__riv" d="{d["riv"]}"/>
    <path class="map__bal" d="{d["bal"]}"/>
  </g>
  <g class="map__routes">{"".join(routes_svg)}</g>
</svg>'''
html = f'''<div class="map-wrap">
      {svg}
      <div class="map__chips" aria-hidden="true">{"".join(chips)}</div>
      <p class="map__hu-label" style="left:{HX/W*100:.2f}%;top:{HY/H*100:.2f}%"><b>Magyarország</b><span>itt honosítjuk</span></p>
    </div>
      <div class="hero__car">
{{CAR}}
      </div>
      <ul class="map__legend" aria-hidden="true"><li><i class="lg lg--eu"></i>EU-ból</li><li><i class="lg lg--vam"></i>EU-n kívülről, vámkezeléssel</li></ul>'''
html = html.replace("{CAR}", open("auto.svg.html").read().rstrip())
open("terkep.html", "w").write(html)
print(len(html))
