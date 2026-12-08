"""Helyi teljesítménymérés: LCP, CLS, INP-közelítés (Event Timing), átvitt méret – CPU 4× lassítással és lassított hálózattal."""
import asyncio, json
from playwright.async_api import async_playwright
URL='http://localhost:8765/latvanytervek/g-factor/'
OBS='''window.__m={lcp:0,cls:0,inp:0};
new PerformanceObserver(l=>{for(const e of l.getEntries()) __m.lcp=e.startTime}).observe({type:'largest-contentful-paint',buffered:true});
new PerformanceObserver(l=>{for(const e of l.getEntries()) if(!e.hadRecentInput) __m.cls+=e.value}).observe({type:'layout-shift',buffered:true});
new PerformanceObserver(l=>{for(const e of l.getEntries()) __m.inp=Math.max(__m.inp,e.duration)}).observe({type:'event',buffered:true,durationThreshold:16});'''
async def run(w, mobile):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await b.new_context(viewport={'width':w,'height':800}, is_mobile=mobile, has_touch=mobile)
        pg=await ctx.new_page(); await pg.add_init_script(OBS)
        cdp=await ctx.new_cdp_session(pg)
        await cdp.send('Network.enable'); await cdp.send('Network.emulateNetworkConditions',{'offline':False,'latency':150,'downloadThroughput':1.6e6/8,'uploadThroughput':750e3/8})
        await cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
        tot=[0]
        pg.on('response', lambda r: None)
        await pg.goto(URL, wait_until='load'); await pg.wait_for_timeout(3000)
        # interactions
        if mobile: await pg.tap('.menu-btn'); await pg.wait_for_timeout(500); await pg.tap('.menu-btn')
        await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('#k3').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(500)
        await pg.click('#k3'); await pg.wait_for_timeout(500)
        await pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); await pg.wait_for_timeout(1500)
        m=await pg.evaluate('__m')
        m['bytes']=await pg.evaluate("performance.getEntriesByType('resource').reduce((a,e)=>a+e.transferSize,0)+performance.getEntriesByType('navigation')[0].transferSize")
        m['requests']=await pg.evaluate("performance.getEntriesByType('resource').length+1")
        await b.close(); return m
async def main():
    out={'mobil_390':await run(390,True),'asztali_1440':await run(1440,False)}
    print(json.dumps(out,indent=1))
asyncio.run(main())
