import asyncio, json
from playwright.async_api import async_playwright
F="/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/fonts/"
L="/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/arculat/logo/"
T=json.load(open("/home/claude/daekon/belso/latvanytervek/honositas-a-tol-z-ig/_terkep/terkep.json"))
O="/home/claude/qa/nevjegy/"
def svgfile(f, style): return open(L+f).read().replace("<svg ","<svg style='"+style+"' ",1)
# Magyarország: térkép-koordinátákban; útvonalak a bal szélről
hu=T["hu"]; bal=T["bal"]
routes=""
for (x0,y0,cx,cy,ex,ey) in [(250,250,330,200,455,300),(250,330,340,330,440,365),(250,410,340,460,470,440)]:
    routes+=f'<path d="M{x0} {y0}Q{cx} {cy} {ex} {ey}" fill="none" stroke="#7EA4FF" stroke-width="2.2" stroke-dasharray="7 7" stroke-linecap="round" opacity=".35"/>'
mapsvg=f'''<svg class="map" viewBox="250 190 640 340" preserveAspectRatio="xMaxYMid slice">
<defs><linearGradient id="g" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="#3D6FFF"/><stop offset="1" stop-color="#1B3FB4"/></linearGradient></defs>
{routes}
<path d="{hu}" fill="url(#g)" opacity=".30"/><path d="{hu}" fill="none" stroke="#9DB9FF" stroke-width="1.6" opacity=".55"/>
<path d="{bal}" fill="#9CC1FF" opacity=".55"/>
</svg>'''
dashes="".join(f'<i style="left:{4+k*4.6:.1f}mm"></i>' for k in range(19))
CSS=f"""
@font-face{{font-family:Ar;src:url(file://{F}archivo-var.woff);font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:Hk;src:url(file://{F}hanken-var.woff);font-weight:100 900}}
@font-face{{font-family:Mo;src:url(file://{F}plexmono-medium.woff);font-weight:500}}
@page{{size:96mm 56mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.card{{width:96mm;height:56mm;position:relative;overflow:hidden;page-break-after:always;break-after:page}}
/* előlap */
.front{{background:#10151D}}
.front .map{{position:absolute;right:-10mm;top:6mm;width:66mm;height:44mm}}
.front .logo{{position:absolute;left:9mm;top:50%;transform:translateY(-50%);width:46mm}}
.front .glow{{position:absolute;right:0;top:0;width:60mm;height:56mm;background:radial-gradient(closest-side,rgba(47,100,255,.22),rgba(47,100,255,0))}}
/* hátlap */
.back{{background:#fff;color:#10151D;font-family:Hk}}
.back .ico{{position:absolute;right:9mm;top:9mm;width:11mm;height:11mm}}
.back .nm{{position:absolute;left:9mm;top:9.5mm;font:700 12pt/1.1 Ar;font-stretch:108%;letter-spacing:.005em}}
.back .ti{{position:absolute;left:9mm;top:15.6mm;font:500 6.6pt/1.2 Mo;letter-spacing:.14em;text-transform:uppercase;color:#4E5866}}
.back .ct{{position:absolute;left:9mm;top:21.4mm;display:grid;grid-template-columns:13mm auto;row-gap:1.9mm;align-items:baseline}}
.back .ct dt{{font:500 5.4pt/1 Mo;letter-spacing:.14em;text-transform:uppercase;color:#7A8492}}
.back .ct dd{{font:600 8.4pt/1 Hk;color:#10151D}}
.back .ct dd.tel{{font:700 10pt/1 Ar;font-stretch:108%;color:#2563EB;letter-spacing:.01em}}
.back .sv{{position:absolute;left:9mm;right:9mm;bottom:14.4mm;font:500 6.3pt/1.35 Hk;color:#4E5866}}
.back .road{{position:absolute;left:0;right:0;bottom:11.2mm;height:.75mm}}
.back .road i{{position:absolute;top:0;width:2.6mm;height:.75mm;border-radius:.4mm;background:#2563EB}}
.back .firm{{position:absolute;left:9mm;bottom:7mm;font:500 5.2pt/1 Mo;letter-spacing:.08em;color:#7A8492;text-transform:uppercase}}
"""
BODY=f"""
<div class="card front"><div class="glow"></div>{mapsvg}{svgfile("honositas-logo-fekvo-sotet.svg","position:absolute;left:9mm;top:50%;transform:translateY(-50%);width:47mm;height:auto")}</div>
<div class="card back">
 {svgfile("honositas-logo-ikon.svg","position:absolute;right:9mm;top:8.6mm;width:11mm;height:11mm")}
 <div class="nm">Kálóczi Tamás</div>
 <div class="ti">ügyvezető</div>
 <dl class="ct"><dt>Telefon</dt><dd class="tel">06 30 309 8301</dd><dt>E-mail</dt><dd>tamas.kaloczi01@gmail.com</dd></dl>
 <p class="sv">Honosítás · Vámolás · Forgalomba helyezés<br>Eredetiségvizsgálat · Átírás · Rendszámpótlás</p>
 <div class="road">{dashes}</div>
 <div class="firm">HONOSÍTÁS A-tól Z-ig Kft.</div>
</div>"""
html=f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{BODY}</body></html>"
open("/tmp/nevjegy.html","w").write(html)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=await b.new_page(viewport={"width":363,"height":424},device_scale_factor=8)
    await pg.goto("file:///tmp/nevjegy.html"); await pg.wait_for_timeout(800)
    await pg.pdf(path=O+"HONOSITAS-nevjegy-96x56mm-kifutoval.pdf",width="96mm",height="56mm",print_background=True)
    # előnézetek: vágott 90x50 (3 mm kifutó levágva)
    mm=96/363*0+363/96  # px per mm at viewport (css px)
    for i,n in enumerate(["elolap","hatlap"]):
      el=pg.locator(".card").nth(i); bb=await el.bounding_box()
      await pg.screenshot(path=O+f"HONOSITAS-nevjegy-{n}.png",clip={"x":bb["x"]+3*96/25.4,"y":bb["y"]+3*96/25.4,"width":90*96/25.4,"height":50*96/25.4})
    await b.close()
asyncio.run(m())
