import asyncio,os
from playwright.async_api import async_playwright
A="/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/arculat"
N={1:"tabla",2:"egy-vonal",3:"utvonal",4:"lendulet",5:"tipografikus"}
rows="".join(f'<div class=r><div class=l><img src="file://{A}/logo-{n}-{s}-vilagos.svg" style="height:104px"></div><div class=d><img src="file://{A}/logo-{n}-{s}-sotet.svg" style="height:104px"></div><div class=f><img src="file://{A}/favicon-{n}-{s}.svg" width=32><img src="file://{A}/favicon-{n}-{s}.svg" width=16></div></div>' for n,s in N.items())
html=f"<html><body style='margin:0;font-family:sans-serif'><style>.r{{display:flex;border-bottom:1px solid #ccc}}.l,.d,.f{{padding:30px;display:flex;align-items:center;gap:14px}}.l{{background:#fff;width:520px}}.d{{background:#10151D;width:520px}}.f{{background:#eee}}</style>{rows}</body></html>"
open("/tmp/sheet.html","w").write(html)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1200,"height":900})
    await pg.goto("file:///tmp/sheet.html"); await pg.wait_for_timeout(300); await pg.screenshot(path="/tmp/sheet.png",full_page=True); await b.close()
asyncio.run(m())
