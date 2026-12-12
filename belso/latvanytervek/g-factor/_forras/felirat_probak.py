"""„G-Factor” felirat – betűtípus-próbák a fekvő logóhoz (2026.12.12.)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import logos_v4 as L
from glyphs import text_path, bounds
BB='/home/claude/daekon/public/latvanytervek/balogh-beatrix/fonts/'
GF='/home/claude/daekon/public/latvanytervek/g-factor/fonts/'
CANDS=[
 ('1 Lora (jelenlegi)', GF+'lora-var.woff',600,'G-Factor',0),
 ('2 Plus Jakarta Sans 700', GF+'plusjakarta-var.woff',700,'G-Factor',-0.15),
 ('3 Plus Jakarta Sans – nagybetűs', GF+'plusjakarta-var.woff',700,'G-FACTOR',1.1),
 ('4 Literata 600', BB+'literata.woff',600,'G-Factor',0),
 ('5 Hanken Grotesk 600', BB+'hanken-var.woff',600,'G-Factor',-0.1),
 ('6 Brygada 1918 600', BB+'brygada-var.woff',600,'G-Factor',0),
]
TAG_FONT=GF+'plusjakarta-var.woff'
def wordmark(mode,u,font,w,text,tr,tagfont=TAG_FONT):
    fg,bg,sub,A,Ad,_=L.scheme(mode,u)
    s=.56; R=37*s; o=L.a_mark(mode,u,s,(R,0))
    # azonos versalmagasság (10,9 egység) minden betűvel
    cap=-bounds(font,w,'F',100)[1]/100; size=10.9/cap
    x0=2*R+7.5; d,wd=text_path(font,w,text,size,x0,1.6,tracking=tr)
    o+=f'<path d="{d}" fill="{fg}"/><rect x="{x0+.3:.2f}" y="5.6" width="{wd-.3:.2f}" height=".6" fill="{A}"/>'
    o+=L.tagline(x0+.3,13.4,wd-.3,4.4,fg,font=tagfont,w=600)
    return o,(-1.2,-R-1.2,x0+wd+1.6,2*R+2.4)
if __name__=='__main__':
    import asyncio
    from playwright.async_api import async_playwright
    rows=''
    for i,(name,f,w,t,tr) in enumerate(CANDS):
        bl,vb=wordmark('light',f'p{i}l',f,w,t,tr); bd,_=wordmark('dark',f'p{i}d',f,w,t,tr)
        sv=lambda b: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" height="110">{b}</svg>'
        rows+=f'<div style="display:flex;align-items:center;gap:24px;padding:14px 18px;border-bottom:1px solid #ddd"><b style="width:250px;font:600 17px sans-serif;color:#132A45">{name}</b><div style="background:#fff;padding:14px 22px">{sv(bl)}</div><div style="background:#132A45;padding:14px 22px">{sv(bd)}</div></div>'
    open('/tmp/felirat.html','w').write('<body style="margin:0;background:#F3F1EC;width:1500px">'+rows)
    async def main():
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
            pg=await b.new_page(viewport={'width':1500,'height':900})
            await pg.goto('file:///tmp/felirat.html'); await pg.wait_for_timeout(500)
            await pg.screenshot(path='/home/claude/kuldes/G-Factor felirat betutipus probak.png',full_page=True); await b.close()
    asyncio.run(main())
