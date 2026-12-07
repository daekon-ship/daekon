import asyncio
from playwright.async_api import async_playwright
U="http://localhost:8765/latvanytervek/honositas-a-tol-z-ig/"
ok=[];bad=[]
def chk(n,c): (ok if c else bad).append(n)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for w,h in [(390,844),(1440,900)]:
      pg=await b.new_page(viewport={"width":w,"height":h}); errs=[]; reqs=[]
      pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda x:errs.append(x.text) if x.type=="error" else None)
      pg.on("request",lambda r:reqs.append(r.method+" "+r.url))
      await pg.goto(U,wait_until="networkidle"); await pg.wait_for_timeout(500)
      t=f"[{w}] "
      # nav links
      for href in ["#szolgaltatasok","#menet","#dokumentumok","#gyik","#kapcsolat","#fooldal"]:
        if w<1101:
          await pg.click("#burger"); await pg.wait_for_timeout(350)
          chk(t+"menu open",await pg.evaluate("document.getElementById('nav').classList.contains('is-open')"))
        await pg.click(f'#nav ul a[href="{href}"]'); await pg.wait_for_timeout(2000)
        top=await pg.evaluate(f"document.querySelector('{href}').getBoundingClientRect().top")
        chk(t+f"nav {href} top={int(top)}",-5<top<130)
        if w<1101: chk(t+"menu closed",not await pg.evaluate("document.getElementById('nav').classList.contains('is-open')"))
      if w<1101:
        await pg.click("#burger"); await pg.keyboard.press("Escape"); await pg.wait_for_timeout(300)
        chk(t+"esc closes",not await pg.evaluate("document.getElementById('nav').classList.contains('is-open')"))
      # hero CTAs
      await pg.click(".hero__ctas a[href='#menet']"); await pg.wait_for_timeout(2000)
      chk(t+"cta menet",abs(await pg.evaluate("document.querySelector('#menet').getBoundingClientRect().top"))<130)
      await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(300)
      await pg.click(".hero__ctas a[href='#ajanlat']"); await pg.wait_for_timeout(2000)
      chk(t+"cta ajanlat",abs(await pg.evaluate("document.querySelector('#ajanlat').getBoundingClientRect().top"))<130)
      # mbar hidden at quote
      if w<760: chk(t+"mbar hidden at form",not await pg.evaluate("document.getElementById('mbar').classList.contains('is-on')"))
      # toggle
      await pg.click("[data-origin=non]"); chk(t+"non-EU shows vamokmany",await pg.is_visible(".only-non"))
      await pg.click("[data-origin=eu]"); chk(t+"EU hides vamokmany",not await pg.is_visible(".only-non"))
      # faq
      n=await pg.locator(".faq details").count(); chk(t+f"faq count {n}",n>=8)
      for i in range(n):
        d=pg.locator(".faq details").nth(i); await d.locator("summary").click()
        chk(t+f"faq {i} open",await d.evaluate("e=>e.open"))
      # mbar visible mid page on mobile
      if w<760:
        await pg.evaluate("document.querySelector('#dokumentumok').scrollIntoView()"); await pg.wait_for_timeout(1200)
        chk(t+"mbar visible mid",await pg.evaluate("document.getElementById('mbar').classList.contains('is-on')"))
      # form
      await pg.evaluate("document.querySelector('#ajanlat').scrollIntoView()")
      await pg.click("#qf-next"); n_err=await pg.locator("#qf .err:not(:empty)").count()
      chk(t+f"step1 empty errors={n_err}",n_err==5)
      chk(t+"focus to first invalid",await pg.evaluate("document.activeElement.id")=="kat")
      await pg.select_option("#kat","Személyautó"); await pg.fill("#mm","Volkswagen Golf")
      await pg.fill("#ev","1899"); await pg.fill("#orsz","Németország"); await pg.select_option("#uz","Dízel"); await pg.fill("#kw","abc")
      await pg.click("#qf-next"); chk(t+"bad year+kw rejected",await pg.locator("#qf .err:not(:empty)").count()==2)
      await pg.fill("#ev","2019"); await pg.fill("#kw","85"); await pg.click("#qf-next"); await pg.wait_for_timeout(400)
      chk(t+"step2 shown",await pg.is_visible("[data-step='2']"))
      await pg.click("#qf-next"); chk(t+"step2 errors",await pg.locator("#qf .err:not(:empty)").count()==2)
      await pg.click("label:has(input[value='Lejárt'])"); await pg.click("label:has(input[value='Regisztrációs adó'])")
      await pg.fill("#megj","<b>teszt</b> megjegyzés")
      await pg.click("#qf-back"); await pg.wait_for_timeout(300)
      chk(t+"back keeps data",await pg.input_value("#mm")=="Volkswagen Golf")
      await pg.click("#qf-next"); await pg.wait_for_timeout(300); await pg.click("#qf-next"); await pg.wait_for_timeout(300)
      chk(t+"step3 shown",await pg.is_visible("[data-step='3']"))
      await pg.fill("#nev","Teszt Elek"); await pg.fill("#tel","12"); await pg.fill("#em","rossz@"); await pg.click("#qf-next")
      chk(t+"step3 errors",await pg.locator("#qf .err:not(:empty)").count()==3)
      await pg.fill("#tel","+36 30 123 4567"); await pg.fill("#em","teszt@pelda.hu"); await pg.check("#gdpr"); await pg.click("#qf-next"); await pg.wait_for_timeout(400)
      s=await pg.inner_text("#qf-sum"); chk(t+"summary",("Volkswagen Golf" in s) and ("<b>teszt</b>" in s) and ("Lejárt" in s) and ("85 kW" in s))
      chk(t+"no html injection",await pg.locator("#qf-sum b").count()==0)
      before=len(reqs)
      await pg.click("#qf-next"); await pg.wait_for_timeout(500)
      chk(t+"done shown",await pg.is_visible("#qf-done"))
      chk(t+"no request on submit",len(reqs)==before)
      chk(t+"form cleared",await pg.input_value("#mm")=="")
      ls=await pg.evaluate("localStorage.length+sessionStorage.length+document.cookie.length"); chk(t+"no storage",ls==0)
      await pg.click("#qf-restart"); chk(t+"restart",await pg.is_visible("[data-step='1']"))
      # legal pages
      for lp in ["adatkezeles.html","impresszum.html"]:
        r=await pg.goto(U+lp); chk(t+lp,r.status==200)
      ext=[r for r in reqs if "localhost" not in r]
      chk(t+f"no external req {ext[:2]}",not ext); chk(t+f"no errors {errs[:2]}",not errs)
    await b.close()
  print("OK",len(ok)); print("FAIL",bad)
asyncio.run(m())
