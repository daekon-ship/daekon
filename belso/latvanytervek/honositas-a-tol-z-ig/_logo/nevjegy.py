import asyncio, json, math
from playwright.async_api import async_playwright
F="/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/fonts/"
L="/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/arculat/logo/"
T=json.load(open("/home/claude/daekon/belso/latvanytervek/honositas-a-tol-z-ig/_terkep/terkep.json"))
O="/home/claude/qa/nevjegy/"
def svgfile(f, style): return open(L+f).read().replace("<svg ","<svg style='"+style+"' ",1)
hu, bal = T["hu"], T["bal"]
BG="#0B0F17"
# ELŐLAP: Magyarország finom vonalrajza vízjelként, középen az álló logó
S=0.155; cxm, cym = 48+8, 28+1.5   # térkép középpontja mm-ben (kicsit jobbra)
hx, hy = (409+856)/2, (222+502)/2
G=f'transform="translate({cxm-hx*S:.3f} {cym-hy*S:.3f}) scale({S})"'
front=f'''<svg class="fr" viewBox="0 0 96 56">
<defs>
 <radialGradient id="v" cx=".5" cy=".5" r=".7"><stop offset="0" stop-color="#16223F"/><stop offset="1" stop-color="{BG}"/></radialGradient>
 <linearGradient id="hf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3D6FFF" stop-opacity=".16"/><stop offset="1" stop-color="#3D6FFF" stop-opacity=".04"/></linearGradient>
 <linearGradient id="hs" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9DBBFF" stop-opacity=".15"/><stop offset=".45" stop-color="#C9D9FF" stop-opacity=".55"/><stop offset="1" stop-color="#9DBBFF" stop-opacity=".15"/></linearGradient>
</defs>
<rect width="96" height="56" fill="url(#v)"/>
<g {G}><path d="{hu}" fill="url(#hf)" stroke="url(#hs)" stroke-width="{0.22/S:.2f}" stroke-linejoin="round"/><path d="{bal}" fill="#9DBBFF" fill-opacity=".22"/></g>
</svg>'''
CSS=f"""
@font-face{{font-family:Ar;src:url(file://{F}archivo-var.woff);font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:Hk;src:url(file://{F}hanken-var.woff);font-weight:100 900}}
@font-face{{font-family:Mo;src:url(file://{F}plexmono-medium.woff);font-weight:500}}
@page{{size:96mm 56mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.card{{width:96mm;height:56mm;position:relative;overflow:hidden;break-after:page;background:{BG}}}
.fr{{position:absolute;inset:0;width:96mm;height:56mm}}
.back{{color:#F2F4F8;font-family:Hk}}
.back::before{{content:"";position:absolute;inset:0;background:radial-gradient(80% 110% at 100% 0%,rgba(37,99,235,.20),rgba(37,99,235,0) 65%)}}
.back > *{{position:absolute;z-index:1}}
.nm{{left:10mm;top:11mm;font:500 7.8pt/1 Ar;font-stretch:104%;letter-spacing:.04em;color:#F2F4F8}}
.ti{{left:10mm;top:15mm;font:500 5pt/1 Mo;letter-spacing:.24em;text-transform:uppercase;color:#8E9AAD}}
.ct{{left:10mm;top:23.4mm;display:grid;grid-template-columns:5mm auto;row-gap:2.3mm;align-items:baseline}}
.ct dt{{width:2.5mm;height:2.5mm;align-self:center}} .ct dt svg{{display:block;width:2.5mm;height:2.5mm}} .ct dd{{align-self:center}}
.tel{{font:400 6.8pt/1 Hk;letter-spacing:.06em;color:#E4E9F1}}
.em{{font:400 6.6pt/1 Hk;letter-spacing:.03em;color:#C9D3E2}}
.rule{{left:10mm;right:10mm;top:34.4mm;height:.18mm;background:linear-gradient(90deg,rgba(157,187,255,.55),rgba(157,187,255,.08))}}
.sv{{left:10mm;right:10mm;top:37mm;font:500 5.1pt/1.8 Mo;letter-spacing:.1em;text-transform:uppercase;color:#8E9AAD}}
.sv b{{color:#9DBBFF;font-weight:500;padding:0 .9mm}}
.road{{left:10mm;top:47.9mm;display:flex;gap:1.3mm}}
.road i{{display:block;width:2.2mm;height:.35mm;border-radius:.2mm;background:#3D6FFF}}
.firm{{right:10mm;top:46.9mm;font:500 5pt/1 Mo;letter-spacing:.16em;text-transform:uppercase;color:#6F7C90}}
"""
dot='<b>·</b>'
back=f'''<div class="card back">
 {svgfile("honositas-logo-ikon.svg","right:10mm;top:9.4mm;width:9mm;height:9mm;position:absolute;z-index:1")}
 <div class="nm">Kálóczi Tamás</div><div class="ti">Ügyvezető</div>
 <dl class="ct"><dt><svg viewBox="0 0 24 24"><path d="M6.6 3.5 9 3l1.6 4.2-2 1.4a11 11 0 0 0 6.8 6.8l1.4-2L21 15l-.5 2.4A2.5 2.5 0 0 1 18 19.5C10.5 19.5 4.5 13.5 4.5 6a2.5 2.5 0 0 1 2.1-2.5Z" fill="none" stroke="#7EA4FF" stroke-width="1.6" stroke-linejoin="round"/></svg></dt><dd class="tel">06 30 309 8301</dd><dt><svg viewBox="0 0 24 24"><rect x="3.5" y="5.5" width="17" height="13" rx="2" fill="none" stroke="#7EA4FF" stroke-width="1.6"/><path d="m4.5 7 7.5 6 7.5-6" fill="none" stroke="#7EA4FF" stroke-width="1.6" stroke-linejoin="round"/></svg></dt><dd class="em">tamas.kaloczi01@gmail.com</dd></dl>
 <div class="rule"></div>
 <p class="sv">Honosítás{dot}Vámolás{dot}Forgalomba helyezés<br>Eredetiségvizsgálat{dot}Átírás{dot}Rendszámpótlás</p>
 <div class="road">{"<i></i>"*7}</div>
 <div class="firm">HONOSÍTÁS A-tól Z-ig Kft.</div>
</div>'''
frontdiv=f'<div class="card">{front}{svgfile("honositas-logo-allo-sotet.svg","position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:36mm;height:auto")}</div>'
open("/tmp/nj3.html","w").write(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{frontdiv}{back}</body></html>")
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=await b.new_page(viewport={"width":363,"height":424},device_scale_factor=8)
    await pg.goto("file:///tmp/nj3.html"); await pg.wait_for_timeout(900)
    await pg.pdf(path=O+"HONOSITAS-nevjegy-96x56mm-kifutoval.pdf",width="96mm",height="56mm",print_background=True)
    for i,n in enumerate(["elolap","hatlap"]):
      bb=await pg.locator(".card").nth(i).bounding_box(); k=96/25.4
      await pg.screenshot(path=O+f"HONOSITAS-nevjegy-{n}.png",clip={"x":bb["x"]+3*k,"y":bb["y"]+3*k,"width":90*k,"height":50*k})
    mk=await b.new_page(viewport={"width":1600,"height":1100})
    await mk.set_content(f"""<body style="margin:0;width:1600px;height:1100px;background:radial-gradient(120% 90% at 30% 20%,#D9DCE1,#A9AFB8);position:relative;overflow:hidden">
<img src="data:," style="display:none"></body>""")
    open("/tmp/mock.html","w").write(f"""<body style="margin:0;width:1600px;height:1100px;background:linear-gradient(160deg,#E4E1DC,#BDB8B0);position:relative;overflow:hidden">
<img src="file://{O}HONOSITAS-nevjegy-elolap.png" style="position:absolute;left:170px;top:150px;width:820px;border-radius:5px;transform:rotate(-6deg);box-shadow:0 34px 60px rgba(10,12,18,.38),0 6px 14px rgba(10,12,18,.28)">
<img src="file://{O}HONOSITAS-nevjegy-hatlap.png" style="position:absolute;left:640px;top:520px;width:820px;border-radius:5px;transform:rotate(4deg);box-shadow:0 34px 60px rgba(10,12,18,.34),0 6px 14px rgba(10,12,18,.24)">
</body>""")
    await mk.goto("file:///tmp/mock.html"); await mk.wait_for_timeout(500)
    await mk.screenshot(path=O+"HONOSITAS-nevjegy-latvany.jpg",type="jpeg",quality=90)
    await b.close()
asyncio.run(m())
