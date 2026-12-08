import asyncio,glob,os
from playwright.async_api import async_playwright
A="/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/arculat/vegleges"
fs=sorted(glob.glob(A+"/*.svg"))
cells="".join(f'<div style="background:{"#10151D" if ("sotet" in f or "feher" in f or "ikon" in f) else "#fff"};padding:20px;display:flex;align-items:center;justify-content:center;height:110px;border:1px solid #ddd"><img src="file://{f}" style="max-height:80px;max-width:260px"></div>' for f in fs)
open("/tmp/s3.html","w").write(f"<html><body style='margin:0;display:grid;grid-template-columns:repeat(4,1fr)'>{cells}</body></html>")
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1200,"height":800})
    await pg.goto("file:///tmp/s3.html"); await pg.wait_for_timeout(300); await pg.screenshot(path="/tmp/s3.png",full_page=True); await b.close()
asyncio.run(m())
