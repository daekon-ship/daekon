"""Playwright QA: szélességek, túlcsordulás, konzolhibák, menü, űrlap, képernyőképek."""
import sys, json, asyncio
from playwright.async_api import async_playwright
URL=sys.argv[1]; OUT=sys.argv[2]; VPS=[(int(t.split('x')[0]), int(t.split('x')[1]) if 'x' in t else None) for t in sys.argv[3].split(',')]; SHOTS=sys.argv[4].split(',') if len(sys.argv)>4 else []
async def scroll_through(pg):
    h=await pg.evaluate('document.documentElement.scrollHeight')
    y=0
    while y<h:
        await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(120); y+=400
        h=await pg.evaluate('document.documentElement.scrollHeight')
    await pg.wait_for_timeout(900); await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(300)
async def main():
    res={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,hh in VPS:
            ctx=await b.new_context(viewport={'width':w,'height':hh or (900 if w>=1024 else 800)}, device_scale_factor=1)
            pg=await ctx.new_page(); errs=[]
            pg.on('console', lambda m: errs.append(m.type+': '+m.text) if m.type in ('error','warning') else None)
            pg.on('pageerror', lambda e: errs.append('pageerror: '+str(e)))
            await pg.goto(URL, wait_until='load'); await pg.wait_for_timeout(2600)
            await scroll_through(pg)
            r={'errors':errs}
            r['overflow']=await pg.evaluate('document.documentElement.scrollWidth - window.innerWidth')
            r['wide']=await pg.evaluate('''[...document.querySelectorAll('body *')].filter(e=>{const b=e.getBoundingClientRect();return b.right>window.innerWidth+1 && getComputedStyle(e).position!=='fixed' && b.width>0}).slice(0,5).map(e=>e.tagName+'.'+e.className)''')
            # mobile menu
            mb=await pg.query_selector('.menu-btn')
            if await mb.is_visible():
                await mb.click(); await pg.wait_for_timeout(400)
                r['menu_open']=await pg.evaluate("document.querySelector('#mnav').hidden===false && document.querySelector('.menu-btn').getAttribute('aria-expanded')")
                r['menu_focus']=await pg.evaluate('document.activeElement.textContent.trim()')
                await pg.keyboard.press('Escape'); await pg.wait_for_timeout(400)
                r['menu_closed_esc']=await pg.evaluate("document.querySelector('.menu-btn').getAttribute('aria-expanded')==='false' && document.activeElement.classList.contains('menu-btn')")
                await mb.click(); await pg.wait_for_timeout(300)
                await pg.click('#mnav a[href="#gyik"]'); await pg.wait_for_timeout(2600)
                r['menu_nav']=await pg.evaluate("(()=>{const t=document.querySelector('#gyik').getBoundingClientRect().top, hh=document.querySelector('#hdr').getBoundingClientRect().bottom; return t>=hh-1 && t<hh+60 && document.querySelector('#mnav').hidden})()")
            else:
                r['menu_btn_hidden']=True
                await pg.click('.nav a[href="#konyvelovaltas"]'); await pg.wait_for_timeout(1200)
                r['nav_click']=await pg.evaluate("Math.abs(document.querySelector('#konyvelovaltas').getBoundingClientRect().top) < 140")
                await pg.wait_for_timeout(300)
                r['nav_active']=await pg.evaluate("(document.querySelector('.nav a[aria-current]')||{}).textContent||''")
            r['hero_fold']=await pg.evaluate("(()=>{const h=document.querySelector('#hero-cim').getBoundingClientRect(), c=document.querySelector('.hero__cta .btn').getBoundingClientRect(); return {h1_bottom:Math.round(h.bottom), cta_bottom:Math.round(c.bottom), vh:innerHeight, cta_visible:c.bottom<=innerHeight}})()")
            # mobilmenü-link utáni cél nem csúszik a fejléc alá
            # CTA → téma előválasztás
            await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(200)
            await pg.click('.hero__cta [data-tema]'); await pg.wait_for_timeout(2200)
            r['hero_preselect']=await pg.evaluate("document.querySelector('#f-tema').value+'|'+(Math.abs(document.querySelector('#kapcsolat').getBoundingClientRect().top)<160)")
            await pg.select_option('#f-tema', index=0)
            await pg.evaluate("document.querySelector('.switch__cta .btn').scrollIntoView({block:'center',behavior:'instant'})"); await pg.wait_for_timeout(200)
            await pg.click('.switch__cta .btn'); await pg.wait_for_timeout(1200)
            r['switch_preselect']=await pg.evaluate("document.querySelector('#f-tema').value")
            await pg.evaluate("document.querySelector('.svc__item:nth-child(2) .link-arrow').scrollIntoView({block:'center',behavior:'instant'})"); await pg.click('.svc__item:nth-child(2) .link-arrow'); await pg.wait_for_timeout(1100)
            r['svc_preselect']=await pg.evaluate("document.querySelector('#f-tema').value")
            await pg.select_option('#f-tema', index=0)
            r['tel_links']=await pg.evaluate("[...new Set([...document.querySelectorAll('a[href^=\"tel:\"]')].map(a=>a.getAttribute('href')))].join(',')+' ('+document.querySelectorAll('a[href^=\"tel:\"]').length+')'")
            r['broken_img']=await pg.evaluate("[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src)")
            # accordion
            await pg.click('#k2'); await pg.wait_for_timeout(500)
            r['acc']=await pg.evaluate("document.querySelector('#k2').getAttribute('aria-expanded')==='true' && document.querySelector('#v2').getBoundingClientRect().height>40")
            # form: empty submit then valid
            await pg.evaluate("document.querySelector('.form__submit').scrollIntoView({block:'center',behavior:'instant'})"); await pg.click('.form__submit'); await pg.wait_for_timeout(200)
            r['form_errors_shown']=await pg.evaluate("[...document.querySelectorAll('.field__err')].filter(e=>!e.hidden).length")
            r['focus_after_error']=await pg.evaluate("document.activeElement.id")
            await pg.wait_for_timeout(900)
            await pg.fill('#f-nev','Teszt Elek'); await pg.fill('#f-email','teszt@example.com'); await pg.select_option('#f-forma',index=2); await pg.select_option('#f-tema',index=3); await pg.fill('#f-tel','12'); await pg.fill('#f-uzenet','Kft. könyvelése érdekelne.'); await pg.keyboard.press('Tab'); await pg.wait_for_timeout(200); await pg.evaluate("document.querySelector('#f-adat').scrollIntoView({block:'center',behavior:'instant'})"); await pg.wait_for_timeout(300); await pg.check('#f-adat')
            await pg.evaluate("document.querySelector('.form__submit').scrollIntoView({block:'center',behavior:'instant'})"); await pg.click('.form__submit'); await pg.wait_for_timeout(200)
            r['bad_tel_blocked']=await pg.evaluate("!document.querySelector('#e-tel').hidden && !document.querySelector('#urlap-allapot').className.includes('is-ok')")
            await pg.fill('#f-tel','+36 20 123 4567'); await pg.keyboard.press('Tab'); await pg.wait_for_timeout(400)
            await pg.evaluate("document.querySelector('.form__submit').scrollIntoView({block:'center',behavior:'instant'})"); await pg.wait_for_timeout(300); await pg.click('.form__submit'); await pg.wait_for_timeout(300)
            r['form_ok']=await pg.evaluate("document.querySelector('#urlap-allapot').className.includes('is-ok')")
            await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(300)
            if str(w) in SHOTS:
                await pg.reload(); await pg.wait_for_timeout(2600); await scroll_through(pg)
                await pg.screenshot(path=f'{OUT}/teljes-{w}.png', full_page=True)
            res[f'{w}x{hh}' if hh else w]=r; await ctx.close()
        await b.close()
    print(json.dumps(res, ensure_ascii=False, indent=1))
asyncio.run(main())
