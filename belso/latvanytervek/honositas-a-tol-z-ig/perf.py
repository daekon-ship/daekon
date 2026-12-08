import srv; srv.start()
import asyncio
from playwright.async_api import async_playwright
U="http://localhost:8765/latvanytervek/honositas-a-tol-z-ig/"
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for name,vp,thr,mob in [("S26 Ultra osztály, 4x CPU + lassú 4G",(412,891),True,True),("390 mobil, 4x CPU + lassú 4G",(390,844),True,True),("asztali 1350",(1350,940),False,False)]:
      res=[]
      for run in range(3):
        c=await b.new_context(viewport={"width":vp[0],"height":vp[1]},is_mobile=mob,has_touch=mob,device_scale_factor=3.5 if mob else 1); pg=await c.new_page()
        cdp=await c.new_cdp_session(pg)
        if thr:
          await cdp.send("Network.enable"); await cdp.send("Network.emulateNetworkConditions",{"offline":False,"latency":150,"downloadThroughput":1.6e6/8,"uploadThroughput":750e3/8})
          await cdp.send("Emulation.setCPUThrottlingRate",{"rate":4})
        await pg.add_init_script("""window.__lcp=0;window.__cls=0;new PerformanceObserver(l=>{for(const e of l.getEntries())window.__lcp=e.startTime}).observe({type:'largest-contentful-paint',buffered:true});new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)window.__cls+=e.value}).observe({type:'layout-shift',buffered:true});""")
        await pg.goto(U,wait_until="networkidle"); await pg.wait_for_timeout(3500)
        r=await pg.evaluate("""()=>{const n=performance.getEntriesByType('navigation')[0];const res=performance.getEntriesByType('resource');return {fcp:Math.round(performance.getEntriesByName('first-contentful-paint')[0]?.startTime||0),lcp:Math.round(window.__lcp),cls:+window.__cls.toFixed(4),kb:Math.round((n.transferSize+res.reduce((a,r)=>a+(r.transferSize||r.encodedBodySize),0))/1024),req:res.length+1}}""")
        res.append(r); await c.close()
      print(name, res)
    await b.close()
asyncio.run(m())
