import asyncio,os,glob
from playwright.async_api import async_playwright
A="/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/arculat/v2"
ns=sorted(set(os.path.basename(f).split("-vilagos")[0] for f in glob.glob(A+"/logo-*-vilagos.svg")))
rows=""
for b in ns:
  n=b.split("-")[1]; slug="-".join(b.split("-")[2:])
  rows+=f'<div class=r><div class=l><img src="file://{A}/{b}-vilagos.svg"></div><div class=d><img src="file://{A}/{b}-sotet.svg"></div><div class=f><img src="file://{A}/jel-{n}-{slug}.svg" width=64><img src="file://{A}/jel-{n}-{slug}.svg" width=32><img src="file://{A}/jel-{n}-{slug}.svg" width=16></div></div>'
html=f"<html><body style='margin:0'><style>.r{{display:flex;border-bottom:1px solid #ccc}}.l,.d,.f{{padding:26px;display:flex;align-items:center;gap:14px}}.l img,.d img{{height:80px;max-width:440px}}.l{{background:#fff;width:470px}}.d{{background:#10151D;width:470px}}.f{{background:#eee;width:180px}}</style>{rows}</body></html>"
open("/tmp/sheet2.html","w").write(html)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1200,"height":900})
    await pg.goto("file:///tmp/sheet2.html"); await pg.wait_for_timeout(400)
    h=await pg.evaluate("document.body.scrollHeight")
    await pg.screenshot(path="/tmp/s2a.png",clip={"x":0,"y":0,"width":1200,"height":h/2}); await pg.screenshot(path="/tmp/s2b.png",clip={"x":0,"y":h/2,"width":1200,"height":h/2},full_page=True); await b.close()
asyncio.run(m())
