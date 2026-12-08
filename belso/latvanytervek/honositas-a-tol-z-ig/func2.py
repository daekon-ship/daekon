import srv; srv.start()
import asyncio, re
from playwright.async_api import async_playwright
U="http://localhost:8765/latvanytervek/honositas-a-tol-z-ig/"
ok=[];bad=[]
def chk(n,c): (ok if c else bad).append(n)
LOCAL=lambda u: u.startswith("http://localhost") or u.startswith("data:")
async def errs_of(n,sel):
  return await n.locator(sel).count()
async def run_core(b,w,h,ctxopt={}):
  ctx=await b.new_context(viewport={"width":w,"height":h},**ctxopt); pg=await ctx.new_page(); errs=[]; reqs=[]
  pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda x:errs.append(x.type+":"+x.text) if x.type in("error","warning") else None)
  pg.on("request",lambda r:reqs.append(r.method+" "+r.url))
  await pg.goto(U,wait_until="networkidle"); await pg.wait_for_timeout(600)
  t=f"[{w}] "
  for href in ["#szolgaltatasok","#menet","#dokumentumok","#gyik","#kapcsolat","#fooldal"]:
    if w<1101:
      await pg.click("#burger"); await pg.wait_for_timeout(350)
      chk(t+"menü nyílik",await pg.evaluate("document.getElementById('nav').classList.contains('is-open')"))
      nt=await pg.evaluate("document.getElementById('nav').getBoundingClientRect().top"); hb=await pg.evaluate("document.getElementById('hdr').getBoundingClientRect().bottom")
      chk(t+f"menü a fejléc alatt {nt}/{hb}",abs(nt-hb)<2)
    await pg.click(f'#nav ul a[href="{href}"]'); await pg.wait_for_timeout(2000)
    top=await pg.evaluate(f"document.querySelector('{href}').getBoundingClientRect().top")
    chk(t+f"menüpont {href} ({int(top)})",-5<top<130)
    if w<1101: chk(t+"menü bezárul",not await pg.evaluate("document.getElementById('nav').classList.contains('is-open')"))
  if w<1101:
    await pg.click("#burger"); await pg.keyboard.press("Escape"); await pg.wait_for_timeout(300)
    chk(t+"Escape zár",not await pg.evaluate("document.getElementById('nav').classList.contains('is-open')"))
  # CTA-k
  for sel,target in [(".hero__ctas a[href='#menet']","#menet"),(".hero__ctas a[href='#ajanlat']","#ajanlat"),(".contact__copy a[href='#ajanlat']","#ajanlat")]:
    await pg.evaluate("scrollTo(0,0)") if "hero" in sel else await pg.evaluate("document.querySelector('#kapcsolat').scrollIntoView()")
    await pg.wait_for_timeout(300); await pg.click(sel); await pg.wait_for_timeout(2000)
    chk(t+f"CTA {sel}",abs(await pg.evaluate(f"document.querySelector('{target}').getBoundingClientRect().top"))<130)
  if w>=1101:
    await pg.evaluate("scrollTo(0,1500)"); await pg.wait_for_timeout(200); await pg.click(".hdr__cta"); await pg.wait_for_timeout(2000)
    chk(t+"fejléc CTA",abs(await pg.evaluate("document.querySelector('#ajanlat').getBoundingClientRect().top"))<130)
  if w<760:
    chk(t+"mobil sáv rejtve az űrlapnál",not await pg.evaluate("document.getElementById('mbar').classList.contains('is-on')"))
    await pg.evaluate("document.querySelector('#dokumentumok').scrollIntoView()"); await pg.wait_for_timeout(1200)
    chk(t+"mobil sáv látszik középen",await pg.evaluate("document.getElementById('mbar').classList.contains('is-on')"))
    await pg.click("#mbar a"); await pg.wait_for_timeout(2000)
    chk(t+"mobil sáv CTA",abs(await pg.evaluate("document.querySelector('#ajanlat').getBoundingClientRect().top"))<130)
    await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(800)
    r=await pg.evaluate("document.querySelector('.hero__ctas a').getBoundingClientRect().bottom")
    chk(t+f"Ajánlatot kérek az első képernyőn ({int(r)}<{h})",r<h)
    chk(t+"mobil sáv rejtve a nyitóképen",not await pg.evaluate("document.getElementById('mbar').classList.contains('is-on')"))
  # dokumentum kapcsoló
  await pg.evaluate("document.querySelector('#dokumentumok').scrollIntoView()")
  await pg.click("[data-origin=non]")
  chk(t+"3. ország: vámokmány látszik",await pg.locator("#checklist li.only-non").first.is_visible())
  chk(t+"3. ország: EGT-tételek rejtve",not await pg.locator("#checklist li.only-egt").first.is_visible())
  await pg.focus("[data-origin=non]"); await pg.keyboard.press("ArrowLeft")
  chk(t+"nyíl billentyű vált",await pg.get_attribute("[data-origin=egt]","aria-checked")=="true")
  chk(t+"EGT: vámokmány rejtve",not await pg.locator("#checklist li.only-non").first.is_visible())
  # GYIK
  n=await pg.locator(".faq details").count(); chk(t+f"GYIK {n} kérdés",n>=9)
  for i in range(n):
    d=pg.locator(".faq details").nth(i); await d.locator("summary").click()
    chk(t+f"GYIK {i+1} nyílik",await d.evaluate("e=>e.open"))
  # ŰRLAP
  await pg.evaluate("document.querySelector('#ajanlat').scrollIntoView()")
  chk(t+"űrlap feloldva JS-sel",not await pg.evaluate("document.querySelector('#qf .js-lock').disabled"))
  await pg.click("#qf-next")
  chk(t+"1. lépés üres: 3 hiba",await pg.locator("#qf .err:not(:empty)").count()==3)
  chk(t+"fókusz az első hibás mezőn",await pg.evaluate("document.activeElement.id")=="kat")
  chk(t+"hibaüzenet kapcsolódik",("kat-err" in (await pg.get_attribute("#kat","aria-describedby") or "")))
  await pg.select_option("#kat","Utánfutó"); await pg.wait_for_timeout(100)
  chk(t+"utánfutó: nincs üzemanyag",not await pg.is_visible("#uz")); chk(t+"utánfutó: nincs kW",not await pg.is_visible("#kw"))
  await pg.select_option("#kat","Személyautó")
  chk(t+"személyautó: üzemanyag újra",await pg.is_visible("#uz"))
  chk(t+"üzemanyag 'Nem tudom'",await pg.locator("#uz option",has_text="Nem tudom").count()==1)
  await pg.fill("#mm","Volkswagen Golf"); await pg.fill("#orsz","Németország")
  for y,good in [("1899",False),("1965",True),("20",False),("",True),("2019",True)]:
    await pg.fill("#ev",y); await pg.fill("#kw",""); await pg.click("#qf-next"); await pg.wait_for_timeout(150)
    if good: 
      chk(t+f"évjárat '{y}' elfogadva",await pg.is_visible("[data-step='2']")); await pg.click("#qf-back"); await pg.wait_for_timeout(150)
    else: chk(t+f"évjárat '{y}' elutasítva",await pg.locator("#ev-err:not(:empty)").count()==1)
  for k,good in [("abc",False),("85,5",True),("0",False),("150",True)]:
    await pg.fill("#kw",k); await pg.click("#qf-next"); await pg.wait_for_timeout(150)
    if good: chk(t+f"kW '{k}' elfogadva",await pg.is_visible("[data-step='2']")); await pg.click("#qf-back") if good else None; await pg.wait_for_timeout(150)
    if not good: chk(t+f"kW '{k}' elutasítva",await pg.locator("#kw-err:not(:empty)").count()==1)
  await pg.select_option("#uz","Nem tudom"); await pg.click("#qf-next"); await pg.wait_for_timeout(300)
  chk(t+"2. lépés",await pg.is_visible("[data-step='2']"))
  chk(t+"'Még nem tudom' látható",await pg.locator("label:has(input[value='tanacs'])").is_visible())
  await pg.click("#qf-next"); chk(t+"2. lépés hiba választás nélkül",await pg.locator("#kor-err:not(:empty)").count()==1)
  await pg.click("label:has(input[value='resz'])"); chk(t+"részlépések megjelennek",await pg.is_visible("#resz-box"))
  await pg.click("#qf-next"); chk(t+"részlépés nélkül hiba",await pg.locator("#resz-err:not(:empty)").count()==1)
  await pg.click("label:has(input[value='Regisztrációs adó'])")
  await pg.click("label:has(input[value='teljes'])")
  chk(t+"teljes körnél a részlépések törlődnek",(not await pg.is_visible("#resz-box")) and await pg.locator("input[name=resz]:checked").count()==0)
  await pg.click("label:has(input[value='resz'])"); await pg.click("label:has(input[value='Eredetiségvizsgálat'])")
  await pg.click("label:has(input[value='Lejárt'])"); await pg.fill("#megj","<b>teszt</b> megjegyzés")
  await pg.click("#qf-back"); await pg.wait_for_timeout(200)
  chk(t+"vissza: adatok megmaradnak",await pg.input_value("#mm")=="Volkswagen Golf" and await pg.input_value("#kw")=="150")
  await pg.click("#qf-next"); await pg.wait_for_timeout(200)
  chk(t+"vissza-előre: 2. lépés adatai megmaradnak",await pg.locator("input[value='Eredetiségvizsgálat']:checked").count()==1)
  await pg.click("#qf-next"); await pg.wait_for_timeout(200)
  chk(t+"3. lépés",await pg.is_visible("[data-step='3']"))
  await pg.click("#qf-next"); chk(t+"3. lépés üres: név + elérhetőség hiba",await pg.locator("#nev-err:not(:empty)").count()==1 and await pg.locator("#contact-err:not(:empty)").count()==1)
  await pg.fill("#nev","Teszt Elek"); await pg.fill("#em","rossz@"); await pg.click("#qf-next")
  chk(t+"hibás e-mail elutasítva",await pg.locator("#em-err:not(:empty)").count()==1)
  await pg.fill("#em",""); await pg.fill("#tel","+36 30 123 4567"); await pg.click("#qf-next"); await pg.wait_for_timeout(300)
  chk(t+"csak telefonnal is elfogad",await pg.is_visible("[data-step='4']"))
  await pg.click("#qf-back"); await pg.fill("#tel",""); await pg.fill("#em","teszt@pelda.hu"); await pg.click("#qf-next"); await pg.wait_for_timeout(300)
  chk(t+"csak e-maillel is elfogad",await pg.is_visible("[data-step='4']"))
  s=await pg.inner_text("#qf-sum")
  chk(t+"összegzés tartalma",all(x in s for x in ["Volkswagen Golf","<b>teszt</b>","Lejárt","150 kW","Eredetiségvizsgálat","Nem tudom"]))
  chk(t+"nincs HTML-befecskendezés",await pg.locator("#qf-sum b").count()==0)
  before=len(reqs); url0=pg.url
  await pg.click("#qf-next"); await pg.wait_for_timeout(500)
  chk(t+"demó visszaigazolás",await pg.is_visible("#qf-done"))
  chk(t+"küldéskor nincs hálózati kérés",len(reqs)==before)
  chk(t+"URL változatlan",pg.url==url0)
  chk(t+"mezők törölve",await pg.input_value("#mm")=="" and await pg.input_value("#em")=="")
  st=await pg.evaluate("localStorage.length+sessionStorage.length+document.cookie.length"); chk(t+"nincs tárolás",st==0)
  await pg.click("#qf-restart"); chk(t+"újrakezdés",await pg.is_visible("[data-step='1']"))
  # visszahívás
  await pg.click(".cb__btn"); chk(t+"visszahívás: üres hiba",await pg.locator("#cb-err:not(:empty)").count()==1)
  await pg.fill("#cb-nev","Teszt Elek"); await pg.fill("#cb-tel","12"); await pg.click(".cb__btn")
  chk(t+"visszahívás: hibás szám",await pg.get_attribute("#cb-tel","aria-invalid")=="true")
  await pg.fill("#cb-tel","+36 30 123 4567"); before=len(reqs); await pg.click(".cb__btn"); await pg.wait_for_timeout(300)
  chk(t+"visszahívás: demó visszaigazolás",await pg.is_visible("#cb-ok")); chk(t+"visszahívás: nincs kérés",len(reqs)==before)
  ext=[x for x in reqs if not LOCAL(x.split(" ",1)[1])]
  chk(t+f"nincs külső kérés {ext[:2]}",not ext); chk(t+f"nincs konzolhiba {errs[:2]}",not errs)
  # jogi oldalak
  for lp in ["adatkezeles.html","impresszum.html"]:
    r=await pg.goto(U+lp); chk(t+lp,r.status==200)
  for f in ["ATADAS.md","RESEARCH.md","DOMAIN-SEO.md","QA.md"]:
    r=await pg.goto(U+f); chk(t+f+" nem nyilvános",r.status==404)
  await ctx.close()

async def nojs(b):
  ctx=await b.new_context(viewport={"width":390,"height":844},java_script_enabled=False); pg=await ctx.new_page(); reqs=[]
  pg.on("request",lambda r:reqs.append(r.url))
  await pg.goto(U,wait_until="networkidle"); n0=len(reqs)
  chk("[JS nélkül] mezők tiltva",await pg.evaluate("1") if False else await pg.locator("#qf .js-lock[disabled]").count()==1)
  chk("[JS nélkül] tájékoztató látszik",await pg.locator(".qf__nojs").count()==1)
  chk("[JS nélkül] nem írható",await pg.locator("#mm").is_disabled())
  await pg.evaluate("document.querySelector('#qf').requestSubmit && 0")
  # kísérlet a natív beküldésre: gomb kattintás + Enter
  await pg.locator("#qf-next").click(force=True) if await pg.locator("#qf-next").is_enabled() else None
  await pg.wait_for_timeout(300)
  chk(f"[JS nélkül] URL nem változik ({pg.url})","?" not in pg.url)
  chk("[JS nélkül] nincs új kérés",len(reqs)==n0)
  await ctx.close()

async def jsfail(b):
  ctx=await b.new_context(viewport={"width":1280,"height":900}); pg=await ctx.new_page(); reqs=[]
  await pg.route("**/js/main.js", lambda r: r.fulfill(status=200,content_type="text/javascript",body="throw new Error('teszt-hiba');"))
  pg.on("request",lambda r:reqs.append(r.url))
  await pg.goto(U,wait_until="networkidle")
  chk("[JS-hiba] mezők zárolva maradnak",await pg.locator("#mm").is_disabled())
  # űrlap natív beküldésének kikényszerítése: a CSP form-action 'none' blokkol
  await pg.evaluate("""()=>{const f=document.getElementById('qf');document.querySelectorAll('.js-lock').forEach(x=>x.disabled=false);document.getElementById('mm').value='Teszt';try{f.submit()}catch(e){}}""")
  await pg.wait_for_timeout(700)
  chk(f"[JS-hiba] kényszerített submit sem visz adatot az URL-be ({pg.url})","Teszt" not in pg.url and "?" not in pg.url)
  await ctx.close()

async def reduced(b):
  ctx=await b.new_context(viewport={"width":390,"height":844},reduced_motion="reduce"); pg=await ctx.new_page()
  await pg.goto(U,wait_until="networkidle")
  hidden=await pg.evaluate("""()=>[...document.querySelectorAll('.plate--hu,.svc__item,.stop,.faq details,.qf,.tag,.hero__title,.situ__list li')].filter(e=>getComputedStyle(e).opacity!=='1').length""")
  chk(f"[reduced-motion] minden látszik ({hidden})",hidden==0)
  chk("[reduced-motion] útvonal teljes",(await pg.evaluate("getComputedStyle(document.querySelector('.route__list')).getPropertyValue('--p')")).strip()=="1")
  await ctx.close()

async def keyboard(b):
  pg=await b.new_page(viewport={"width":1440,"height":900}); await pg.goto(U,wait_until="networkidle")
  seq=[]
  for i in range(12):
    await pg.keyboard.press("Tab"); seq.append(await pg.evaluate("(d=>(d.textContent||'').trim().slice(0,14))(document.activeElement)"))
  chk(f"[billentyűzet] sorrend {seq[:4]}",seq[0].startswith("Ugrás") and "Ajánlatot" in " ".join(seq))
  await pg.goto(U+"#gyik"); await pg.focus(".faq summary"); await pg.keyboard.press("Enter")
  chk("[billentyűzet] GYIK Enterrel nyílik",await pg.evaluate("document.querySelector('.faq details').open"))
  await pg.close()

async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    await run_core(b,390,844)
    await run_core(b,1440,900)
    await run_core(b,412,891,{"device_scale_factor":3.5,"is_mobile":True,"has_touch":True,"user_agent":"Mozilla/5.0 (Linux; Android 16; SM-S948B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Mobile Safari/537.36"})
    await nojs(b); await jsfail(b); await reduced(b); await keyboard(b)
    await b.close()
  print("OK",len(ok)); print("FAIL",len(bad)); [print("  -",x) for x in bad]
asyncio.run(main())
