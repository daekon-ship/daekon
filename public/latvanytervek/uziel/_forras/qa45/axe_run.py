# axe-core audit (EN/HU, mobile/desktop, details closed/open) with Playwright Chromium.
import asyncio, json, sys
from playwright.async_api import async_playwright
BASE = sys.argv[1]; OUT = sys.argv[2]; AXE = open(sys.argv[3]).read()
async def main():
    res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for lang in ["", "?lang=hu"]:
            for w, h in [(390, 844), (1440, 900)]:
                for det in ["closed", "open"]:
                    pg = await b.new_page(viewport={"width": w, "height": h})
                    await pg.goto(BASE + lang, wait_until="networkidle"); await pg.wait_for_timeout(800)
                    await pg.evaluate("window.scrollTo(0, document.body.scrollHeight)"); await pg.wait_for_timeout(1500)
                    await pg.evaluate("window.scrollTo(0, 0)"); await pg.wait_for_timeout(500)
                    if det == "open":
                        await pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true); document.querySelectorAll('.acc-item button[aria-expanded=false]').forEach(b=>b.click())")
                        await pg.wait_for_timeout(1200)
                    await pg.add_script_tag(content=AXE)
                    r = await pg.evaluate("axe.run(document,{resultTypes:['violations','incomplete']}).then(r=>({violations:r.violations.map(v=>({id:v.id,impact:v.impact,help:v.help,nodes:v.nodes.map(n=>n.target.join(' ')).slice(0,8)})),incomplete:r.incomplete.map(v=>({id:v.id,nodes:v.nodes.length})),passes:r.passes.length,version:axe.version}))")
                    res[f"{lang or 'en'}-{w}-{det}"] = r
                    print(lang or "en", w, det, "violations", [(v["id"], v["impact"], len(v["nodes"])) for v in r["violations"]], "passes", r["passes"], flush=True)
                    await pg.close()
        await b.close()
    json.dump(res, open(OUT, "w"), indent=1)
asyncio.run(main())
