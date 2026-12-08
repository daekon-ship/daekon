import asyncio
from playwright.async_api import async_playwright
A="/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/arculat/vegleges"
h=f"""<body style='margin:0;font-family:sans-serif'>
<div style='display:flex'><div style='background:#fff;padding:50px;width:700px'><img src='file://{A}/04-ut-fekvo-vilagos.svg' style='height:150px'></div><div style='background:#10151D;padding:50px;width:700px'><img src='file://{A}/04-ut-fekvo-sotet.svg' style='height:150px'></div></div>
<div style='display:flex;align-items:center;gap:40px;background:#F7F8FA;padding:40px'>
<img src='file://{A}/04-jel-ut-vilagos.svg' style='height:320px'>
<img src='file://{A}/04-ut-allo-vilagos.svg' style='height:260px'>
<img src='file://{A}/04-ikon.svg' width=128><img src='file://{A}/04-ikon-kek.svg' width=128><img src='file://{A}/04-ikon.svg' width=32><img src='file://{A}/04-ikon.svg' width=16>
<img src='file://{A}/04-ut-fekvo-fekete.svg' style='height:40px'><img src='file://{A}/04-ut-fekvo-vilagos.svg' style='height:28px'></div></body>"""
open("/tmp/s4.html","w").write(h)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1500,"height":700})
    await pg.goto("file:///tmp/s4.html"); await pg.wait_for_timeout(300); await pg.screenshot(path="/tmp/s4.png",full_page=True); await b.close()
asyncio.run(m())
