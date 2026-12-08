"""Nyomdai és közösségi fájlok a végleges 3. és 4. irányhoz: névjegy PDF (90×50 mm + 2 mm kifutó), PNG-k, Facebook profilkép és borító."""
import asyncio, os
from playwright.async_api import async_playwright
A = "/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/arculat/vegleges"
FONTS = "/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/fonts"
FF = f"""@font-face{{font-family:H;src:url(file://{FONTS}/hanken-var.woff);font-weight:100 900}}
@font-face{{font-family:M;src:url(file://{FONTS}/plexmono-medium.woff)}}
@font-face{{font-family:A;src:url(file://{FONTS}/archivo-var.woff);font-weight:500 800;font-stretch:62% 100%}}"""

def card(front_logo, back_logo, front_h):
    # 94×54 mm oldal (90×50 + 2 mm kifutó), vágójelek nélkül; a biztonsági sáv 4 mm
    return f"""<html><head><style>{FF}
@page{{size:94mm 54mm;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}
.p{{width:94mm;height:54mm;position:relative;overflow:hidden;page-break-after:always;font-family:H}}
.f{{background:#10151D;display:grid;place-items:center}}
.f img{{height:{front_h}mm;width:auto}}
.f .g{{position:absolute;inset:0;background-image:linear-gradient(rgba(168,177,190,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(168,177,190,.08) 1px,transparent 1px);background-size:4mm 4mm}}
.b{{background:#fff;padding:7mm 8mm;color:#10151D}}
.b img{{height:8mm;width:auto;position:absolute;right:8mm;top:7mm}}
.b h1{{font-size:11.5pt;font-weight:700;letter-spacing:-.01em;margin-top:13mm}}
.b .r{{font-size:7.5pt;color:#5B6573;margin-top:.6mm}}
.b .c{{position:absolute;left:8mm;bottom:6.5mm;font-size:7.2pt;line-height:1.55}}
.b .c span{{font-family:M;font-size:5.6pt;letter-spacing:.12em;color:#2563EB;display:inline-block;width:10mm}}
.b .ph{{color:#9A5B00}}
.b .bar{{position:absolute;left:0;top:0;bottom:0;width:2.4mm;background:#2563EB}}
</style></head><body>
<div class="p f"><div class="g"></div><img src="file://{A}/{front_logo}"></div>
<div class="p b"><div class="bar"></div><img src="file://{A}/{back_logo}">
<h1>Kálóczi Tamás</h1><p class="r">ügyvezető</p>
<div class="c"><div><span>E-MAIL</span>tamas.kaloczi01@gmail.com</div><div><span>TEL</span><b class="ph">telefonszám – egyeztetés alatt</b></div><div><span>CÍM</span>8315 Gyenesdiás, Móra Ferenc u. 15.</div></div>
</div></body></html>"""

def cover(logo, logo_h):
    return f"""<html><head><style>{FF}*{{margin:0}}
body{{width:1640px;height:624px;background:radial-gradient(90% 120% at 80% 20%,#1B2535,#10151D 60%);position:relative;overflow:hidden;font-family:H;color:#F7F8FA}}
.g{{position:absolute;inset:0;background-image:linear-gradient(rgba(168,177,190,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(168,177,190,.07) 1px,transparent 1px);background-size:64px 64px}}
.w{{position:absolute;left:560px;top:150px;right:120px}}
img{{height:{logo_h}px;width:auto;display:block;margin-bottom:46px}}
h1{{font-family:A;font-stretch:80%;font-weight:660;font-size:58px;letter-spacing:-.01em;line-height:1.08}}
p{{font-size:26px;color:#C9D0DA;margin-top:18px}}
p b{{color:#7EA4FF;font-weight:600}}
</style></head><body><div class="g"></div><div class="w"><img src="file://{A}/{logo}"><h1>Külföldi autóból magyar rendszám.</h1><p>Autóhonosítás és forgalomba helyezés · <b>Gyenesdiás</b></p></div></body></html>"""

JOBS = {
    "03": dict(front="03-rendszam-sotet.svg", back="03-jel-negyzetes-vilagos.svg", fh=17, cover="03-rendszam-alcim-nelkul-sotet.svg", ch=96,
               png=["03-rendszam-vilagos.svg", "03-rendszam-sotet.svg", "03-jel-negyzetes-vilagos.svg"], prof="03-ikon.svg"),
    "04": dict(front="04-ut-allo-sotet.svg", back="04-jel-ut-vilagos.svg", fh=28, cover="04-ut-fekvo-sotet.svg", ch=110,
               png=["04-ut-fekvo-vilagos.svg", "04-ut-fekvo-sotet.svg", "04-ut-allo-vilagos.svg", "04-jel-ut-vilagos.svg"], prof="04-ikon.svg"),
}

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for k, j in JOBS.items():
            pg = await b.new_page()
            open("/tmp/card.html", "w").write(card(j["front"], j["back"], j["fh"]))
            await pg.goto("file:///tmp/card.html"); await pg.wait_for_timeout(400)
            await pg.pdf(path=f"{A}/{k}-nevjegy-90x50mm-kifutoval.pdf", width="94mm", height="54mm", print_background=True, prefer_css_page_size=True)
            # névjegy előnézet PNG
            pv = await b.new_page(viewport={"width": 400, "height": 440}, device_scale_factor=2)
            await pv.goto("file:///tmp/card.html"); await pv.wait_for_timeout(300)
            await pv.emulate_media(media="print")
            await pv.set_content(card(j["front"], j["back"], j["fh"]).replace("page-break-after:always", "margin:10px;box-shadow:0 8px 24px rgba(0,0,0,.25)").replace("<body>", "<body style='display:flex;flex-wrap:wrap;background:#E9ECF1;padding:20px'>"))
            await pv.wait_for_timeout(300); await pv.screenshot(path=f"{A}/{k}-nevjegy-elonezet.png", full_page=True)
            # Facebook-borító
            cv = await b.new_page(viewport={"width": 1640, "height": 624})
            open("/tmp/cover.html", "w").write(cover(j["cover"], j["ch"])); await cv.goto("file:///tmp/cover.html"); await cv.wait_for_timeout(400)
            await cv.screenshot(path=f"{A}/{k}-facebook-borito-1640x624.png")
            # profilkép + PNG-k
            for f in [j["prof"]] + j["png"]:
                sz = 400 if f == j["prof"] else 1200
                q = await b.new_page(viewport={"width": sz, "height": sz})
                bg = "#10151D" if ("sotet" in f or "ikon" in f) else "transparent"
                html = (f"<body style='margin:0;background:{bg if f == j["prof"] else "transparent"};display:grid;place-items:center;height:{sz}px'><img src='file://{A}/{f}' style='width:{sz if f == j["prof"] else 1000}px;height:auto;display:block'></body>")
                open("/tmp/q.html", "w").write(html); await q.goto("file:///tmp/q.html")
                await q.wait_for_timeout(200)
                out = f"{A}/{k}-facebook-profilkep-400.png" if f == j["prof"] else f"{A}/{f[:-4]}.png"
                if f == j["prof"]: await q.screenshot(path=out)
                else: await q.locator("img").screenshot(path=out, omit_background=True)
                await q.close()
            await pg.close(); await pv.close(); await cv.close()
        await b.close()
asyncio.run(main())
print(sorted(f for f in os.listdir(A) if not f.endswith(".svg")))
