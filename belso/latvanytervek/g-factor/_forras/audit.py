"""Kiegészítő audit: kontraszt (számított színek), fókuszjelzés, reduced-motion, JS nélkül, aloldalak, fejléc-magasság, betűk."""
import json, asyncio
from playwright.async_api import async_playwright
BASE='http://localhost:8765/latvanytervek/g-factor/'
CONTRAST_JS='''() => {
 function parse(c){const m=c.match(/rgba?\\(([^)]+)\\)/); if(!m) return null; const p=m[1].split(/[ ,\\/]+/).filter(Boolean).map(Number); return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1};}
 function lum(c){const f=v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)};return 0.2126*f(c.r)+0.7152*f(c.g)+0.0722*f(c.b);}
 function bg(el){while(el){const c=parse(getComputedStyle(el).backgroundColor); if(c&&c.a>0.9) return c; el=el.parentElement;} return {r:247,g:245,b:239,a:1};}
 const out=[]; const seen=new Set();
 document.querySelectorAll('body *').forEach(el=>{
   if(!el.childNodes.length) return;
   const hasText=[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim().length>1); if(!hasText) return;
   const cs=getComputedStyle(el); if(cs.visibility==='hidden'||cs.display==='none') return;
   const r=el.getBoundingClientRect(); if(!r.width||!r.height) return;
   if(el.closest('[hidden]')||el.closest('.acc__panel')&&!el.closest('.is-open')) return;
   const fg=parse(cs.color), b=bg(el); if(!fg) return;
   const L1=lum(fg),L2=lum(b); const cr=(Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);
   const size=parseFloat(cs.fontSize), w=parseInt(cs.fontWeight); const large=size>=24||(size>=18.66&&w>=700);
   const need=large?3:4.5;
   if(cr<need){const k=el.tagName+'|'+el.className+'|'+cs.color; if(!seen.has(k)){seen.add(k); out.push({el:el.tagName+'.'+el.className, text:el.textContent.trim().slice(0,40), cr:+cr.toFixed(2), need, size});}}
 });
 return out;
}'''
async def main():
    rep={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        # contrast at 390 and 1440 with all FAQ panels open + menu open check
        for w in (390,1440):
            pg=await b.new_page(viewport={'width':w,'height':900}); await pg.goto(BASE); await pg.wait_for_timeout(2700)
            await pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>{e.classList.remove('reveal--armed');e.style.opacity=1})")
            for i in range(1,6): await pg.click(f'#k{i}')
            await pg.wait_for_timeout(500)
            rep[f'contrast_{w}']=await pg.evaluate(CONTRAST_JS)
            if w==390:
                await pg.evaluate('window.scrollTo(0,0)'); await pg.click('.menu-btn'); await pg.wait_for_timeout(400)
                rep['contrast_menu']=await pg.evaluate(CONTRAST_JS.replace("if(el.closest('[hidden]')","if(!el.closest('#mnav')) return; if(el.closest('[hidden]')"))
            # fonts actually loaded
            rep[f'fonts_{w}']=await pg.evaluate("[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+' '+f.style)")
            await pg.close()
        # keyboard focus visibility (desktop): tab through first 14 stops
        pg=await b.new_page(viewport={'width':1280,'height':900}); await pg.goto(BASE); await pg.wait_for_timeout(500)
        stops=[]
        for i in range(14):
            await pg.keyboard.press('Tab')
            stops.append(await pg.evaluate("(()=>{const e=document.activeElement;const cs=getComputedStyle(e);return (e.textContent||e.getAttribute('aria-label')||'').trim().slice(0,28)+' | outline:'+cs.outlineStyle+' '+cs.outlineWidth})()"))
        rep['tab_stops']=stops; await pg.close()
        # reduced motion: sheets visible immediately
        ctx=await b.new_context(viewport={'width':1280,'height':900}, reduced_motion='reduce'); pg=await ctx.new_page(); await pg.goto(BASE); await pg.wait_for_timeout(300)
        rep['reduced_motion_sheets_opacity']=await pg.evaluate("getComputedStyle(document.querySelector('.sheet--top')).opacity")
        rep['reduced_motion_reveal']=await pg.evaluate("[...document.querySelectorAll('.reveal')].map(e=>getComputedStyle(e).opacity).filter(o=>o!=='1').length")
        await ctx.close()
        # no JS
        ctx=await b.new_context(viewport={'width':390,'height':800}, java_script_enabled=False); pg=await ctx.new_page(); await pg.goto(BASE); await pg.wait_for_timeout(500)
        rep['nojs']=await pg.evaluate("({sheet:getComputedStyle(document.querySelector('.sheet--top')).opacity, faqOpen:document.querySelector('#v3').getBoundingClientRect().height>20, overflow:document.documentElement.scrollWidth-innerWidth, demoNote:!!document.querySelector('.form-card__demo')})")
        # submit without JS must not navigate anywhere (CSP form-action none)
        await ctx.close()
        # subpages
        for sp in ('impresszum.html','adatkezeles.html','logo.html'):
            for w in (320,1440):
                pg=await b.new_page(viewport={'width':w,'height':900}); errs=[]
                pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
                resp=await pg.goto(BASE+sp); await pg.wait_for_timeout(500)
                broken=await pg.evaluate("[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.src)")
                rep[f'{sp}_{w}']={'status':resp.status,'errors':errs,'overflow':await pg.evaluate('document.documentElement.scrollWidth-innerWidth'),'broken_img':broken}
                if sp=='logo.html' and w==1440: await pg.screenshot(path='/tmp/qa/logo-1440.png', full_page=True)
                await pg.close()
        # links / anchors on main page
        pg=await b.new_page(); await pg.goto(BASE)
        rep['anchors_missing']=await pg.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].map(a=>a.getAttribute('href')).filter(h=>h.length>1&&!document.querySelector(h))")
        rep['broken_img_main']=await pg.evaluate("[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.src)")
        rep['h1_count']=await pg.evaluate("document.querySelectorAll('h1').length")
        rep['heading_outline']=await pg.evaluate("[...document.querySelectorAll('h1,h2,h3')].map(h=>h.tagName+': '+h.textContent.trim().replace(/\\s+/g,' ').slice(0,50))")
        rep['cookies']=await pg.context.cookies(); rep['localStorage']=await pg.evaluate('localStorage.length')
        await b.close()
    print(json.dumps(rep, ensure_ascii=False, indent=1))
asyncio.run(main())
