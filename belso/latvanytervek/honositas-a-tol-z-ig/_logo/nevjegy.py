import asyncio, json, re, math
from playwright.async_api import async_playwright
F="/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/fonts/"
L="/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/arculat/logo/"
T=json.load(open("/home/claude/daekon/belso/latvanytervek/honositas-a-tol-z-ig/_terkep/terkep.json"))
O="/home/claude/qa/nevjegy/"
def svgfile(f, style): return open(L+f).read().replace("<svg ","<svg style='"+style+"' ",1)
hu, bal = T["hu"], T["bal"]
S=0.108; TX, TY = 42.0, 20.5          # térkép-egység → mm (kifutós 96×56 mm lapon)
mm=lambda X,Y:(TX+(X-409)*S, TY+(Y-222)*S)
G=f'transform="translate({TX-409*S:.3f} {TY-222*S:.3f}) scale({S})"'
ext="".join(f'<path d="{hu}" fill="{c}" transform="translate(0 {k*1.9:.1f})"/>' for k,c in [(6,"#07102C"),(5,"#0A1640"),(4,"#0D1C50"),(3,"#112461"),(2,"#152C72"),(1,"#193484")])
# útvonalak a bal szélről a nyugati határ felé, nyílheggyel
R=[((-1.5,27.5),(22,24.5),(43.6,29.6)),((-1.5,38.5),(22,38.5),(44.4,37.6)),((-1.5,49.5),(24,51),(47.3,45.2))]
routes=""
for (x0,y0),(cx,cy),(ex,ey) in R:
    a=math.atan2(ey-cy,ex-cx)
    routes+=(f'<path d="M{x0} {y0}Q{cx} {cy} {ex-1.4*math.cos(a):.2f} {ey-1.4*math.sin(a):.2f}" fill="none" stroke="#8FB0FF" stroke-width=".42" stroke-dasharray="1.6 1.3" stroke-linecap="round"/>'
             f'<path d="M-1.5 -1L0 0L-1.5 1" fill="none" stroke="#DCE6FF" stroke-width=".45" stroke-linecap="round" stroke-linejoin="round" transform="translate({ex:.2f} {ey:.2f}) rotate({math.degrees(a):.1f})"/>')
front_svg=f'''<svg class="fr" viewBox="0 0 96 56">
<defs>
 <linearGradient id="g" x1="0" y1="0" x2=".35" y2="1"><stop offset="0" stop-color="#4C7DFF"/><stop offset=".55" stop-color="#2A5BE8"/><stop offset="1" stop-color="#1B3FB4"/></linearGradient>
 <radialGradient id="sh" cx=".35" cy=".2" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".25"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/></radialGradient>
 <radialGradient id="glow" cx=".72" cy=".62" r=".5"><stop offset="0" stop-color="#2F64FF" stop-opacity=".45"/><stop offset="1" stop-color="#2F64FF" stop-opacity="0"/></radialGradient>
 <pattern id="grid" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M6 0H0V6" fill="none" stroke="#7EA4FF" stroke-opacity=".07" stroke-width=".15"/></pattern>
</defs>
<rect width="96" height="56" fill="#10151D"/><rect width="96" height="56" fill="url(#grid)"/><rect width="96" height="56" fill="url(#glow)"/>
{routes}
<g {G}>{ext}<path d="{hu}" fill="url(#g)" stroke="#B4CAFF" stroke-width="1.6" stroke-linejoin="round"/><path d="{hu}" fill="url(#sh)"/><path d="{bal}" fill="#9CC1FF"/></g>
</svg>'''
dash="".join(f'<i style="left:{-0.6+k*4.2:.1f}mm"></i>' for k in range(24))
ICT='<svg viewBox="0 0 24 24"><path d="M6.6 3.5 9 3l1.6 4.2-2 1.4a11 11 0 0 0 6.8 6.8l1.4-2L21 15l-.5 2.4A2.5 2.5 0 0 1 18 19.5C10.5 19.5 4.5 13.5 4.5 6a2.5 2.5 0 0 1 2.1-2.5Z" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"/></svg>'
ICM='<svg viewBox="0 0 24 24"><rect x="3.5" y="5.5" width="17" height="13" rx="2" fill="none" stroke="#9DBBFF" stroke-width="2"/><path d="m4.5 7 7.5 6 7.5-6" fill="none" stroke="#9DBBFF" stroke-width="2" stroke-linejoin="round"/></svg>'
CSS=f"""
@font-face{{font-family:Ar;src:url(file://{F}archivo-var.woff);font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:Hk;src:url(file://{F}hanken-var.woff);font-weight:100 900}}
@font-face{{font-family:Mo;src:url(file://{F}plexmono-medium.woff);font-weight:500}}
@page{{size:96mm 56mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.card{{width:96mm;height:56mm;position:relative;overflow:hidden;break-after:page}}
.back > *{{z-index:1}}
.fr{{position:absolute;inset:0;width:96mm;height:56mm}}
.back{{background:#10151D;color:#F7F8FA;font-family:Hk}}
.back::before{{content:"";position:absolute;inset:0;background:radial-gradient(70% 90% at 100% 0%,rgba(47,100,255,.22),rgba(47,100,255,0) 70%),repeating-linear-gradient(0deg,rgba(126,164,255,.06) 0 .15mm,transparent .15mm 6mm),repeating-linear-gradient(90deg,rgba(126,164,255,.06) 0 .15mm,transparent .15mm 6mm)}}
.nm{{position:absolute;left:9mm;top:8.4mm;font:700 12.5pt/1 Ar;font-stretch:108%;color:#fff}}
.ti{{position:absolute;left:9mm;top:14.1mm;font:500 6.2pt/1 Mo;letter-spacing:.16em;text-transform:uppercase;color:#AEB8C6}}
.ln{{position:absolute;left:9mm;top:18.3mm;width:9mm;height:.5mm;background:#7EA4FF;border-radius:.3mm}}
.ct{{position:absolute;left:9mm;top:20.9mm;display:grid;gap:1.8mm}}
.row{{display:flex;align-items:center;gap:2.2mm}}
.ic{{width:5.2mm;height:5.2mm;border-radius:1.4mm;display:grid;place-items:center;flex:none}}
.ic svg{{width:3.3mm;height:3.3mm}}
.ic--b{{background:#2563EB}} .ic--l{{background:rgba(126,164,255,.16);border:.2mm solid rgba(126,164,255,.35)}}
.tel{{font:700 10.6pt/1 Ar;font-stretch:108%;color:#FFFFFF;letter-spacing:.01em}}
.em{{font:600 8.2pt/1 Hk;color:#DCE6FF}}
.sv{{position:absolute;left:9mm;top:36.3mm;display:grid;grid-template-columns:auto auto;column-gap:7mm;row-gap:1.15mm;list-style:none}}
.sv li{{font:600 6.2pt/1 Hk;color:#B9C3D1;display:flex;align-items:center;gap:1.4mm}}
.sv li::before{{content:"";width:1.8mm;height:.5mm;border-radius:.3mm;background:#7EA4FF;flex:none}}
.ico{{position:absolute;right:9mm;top:8.6mm;width:13mm;height:13mm}}
.road{{position:absolute;left:0;right:0;bottom:0;height:6.4mm;background:#2563EB}}
.road i{{position:absolute;top:1.3mm;width:2.4mm;height:.7mm;border-radius:.35mm;background:#FFFFFF}}
.firm{{position:absolute;right:9mm;top:45.5mm;font:500 5pt/1 Mo;letter-spacing:.1em;color:#8A93A0;text-transform:uppercase}}
"""
# előlap: logó bal felül
front=f'<div class="card">{front_svg}{svgfile("honositas-logo-fekvo-sotet.svg","position:absolute;left:8.4mm;top:7.6mm;width:41mm;height:auto")}</div>'
back=f'''<div class="card back">
 {svgfile("honositas-logo-ikon.svg","position:absolute;right:9mm;top:8.2mm;width:12mm;height:12mm")}
 <div class="nm">Kálóczi Tamás</div><div class="ti">ügyvezető</div><div class="ln"></div>
 <div class="ct"><div class="row"><span class="ic ic--b">{ICT}</span><span class="tel">06 30 309 8301</span></div>
 <div class="row"><span class="ic ic--l">{ICM}</span><span class="em">tamas.kaloczi01@gmail.com</span></div></div>
 <ul class="sv"><li>Honosítás</li><li>Eredetiségvizsgálat</li><li>Vámolás</li><li>Átírás</li><li>Forgalomba helyezés</li><li>Rendszámpótlás, -csere</li></ul>
 <div class="road">{dash}</div>
</div>'''
open("/tmp/nj2.html","w").write(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{front}{back}</body></html>")
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=await b.new_page(viewport={"width":363,"height":424},device_scale_factor=8)
    await pg.goto("file:///tmp/nj2.html"); await pg.wait_for_timeout(900)
    await pg.pdf(path=O+"HONOSITAS-nevjegy-96x56mm-kifutoval.pdf",width="96mm",height="56mm",print_background=True)
    for i,n in enumerate(["elolap","hatlap"]):
      bb=await pg.locator(".card").nth(i).bounding_box(); k=96/25.4
      await pg.screenshot(path=O+f"HONOSITAS-nevjegy-{n}.png",clip={"x":bb["x"]+3*k,"y":bb["y"]+3*k,"width":90*k,"height":50*k})
    await b.close()
asyncio.run(m())
