import srv; srv.start()
import asyncio, json, sys
from playwright.async_api import async_playwright
BASE="http://localhost:8765/latvanytervek/honositas-a-tol-z-ig/"
OUT=sys.argv[1] if len(sys.argv)>1 else "/home/claude/qa/r1"
import os; os.makedirs(OUT,exist_ok=True)
W=[320,360,375,390,412,430,768,1024,1280,1440,1920]
async def main():
  res={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for w in W:
      ctx=await b.new_context(viewport={"width":w,"height":900 if w>=768 else 800},device_scale_factor=1)
      pg=await ctx.new_page(); errs=[]; ext=[]
      pg.on("console",lambda m: errs.append(m.text) if m.type in("error","warning") else None)
      pg.on("pageerror",lambda e: errs.append("PAGEERROR "+str(e)))
      pg.on("request",lambda r: ext.append(r.url) if not r.url.startswith("http://localhost") and not r.url.startswith("data:") else None)
      await pg.goto(BASE,wait_until="networkidle"); await pg.wait_for_timeout(3800)
      await pg.screenshot(path=f"{OUT}/{w}-hero.png")
      h=await pg.evaluate("document.body.scrollHeight")
      for y in range(0,h,350):
        await pg.evaluate(f"window.scrollTo(0,{y})"); await pg.wait_for_timeout(90)
      await pg.wait_for_timeout(900); await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(400)
      ov=await pg.evaluate("""()=>{const W=document.documentElement.clientWidth;const bad=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>W+1||r.left<-1)){const cs=getComputedStyle(e);if(cs.position!=='fixed'&&!e.closest('.hero__stage')&&!e.closest('.sr')&&!e.classList.contains('sr'))bad.push((e.className||e.tagName)+':'+Math.round(r.left)+'-'+Math.round(r.right))}});return {sw:document.documentElement.scrollWidth,W,bad:bad.slice(0,8)}}""")
      await pg.screenshot(path=f"{OUT}/{w}-full.png",full_page=True)
      res[w]={"errors":errs,"external":ext,"overflow":ov}
      await ctx.close()
    await b.close()
  json.dump(res,open(f"{OUT}/layout.json","w"),indent=1,ensure_ascii=False)
  for w,r in res.items(): print(w,"errs",len(r["errors"]),r["errors"][:2],"ext",r["external"][:2],"sw",r["overflow"]["sw"],r["overflow"]["W"],r["overflow"]["bad"][:4])
asyncio.run(main())
