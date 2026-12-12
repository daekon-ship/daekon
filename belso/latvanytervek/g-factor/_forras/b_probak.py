"""B · Kiút – belső konstrukciós próbák (2026.12.12., V4.0 brief). Csak belső összehasonlítás."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from koncepciok20 import P, glyph, BODONI
from glyphs import bounds
import logos_v4 as L
LORA_F='/home/claude/daekon/public/latvanytervek/g-factor/fonts/lora-var.woff'

def road(A,bg,x0,x1,yc,h0,h1,k=1,lift=0,dashes=True):
    t0=yc-h0/2; b0=yc+h0/2; t1=yc-h1/2-lift; b1=yc+h1/2-lift
    d=f'M{x0:.2f} {t0:.2f} C{x0+(x1-x0)*.4:.2f} {t0:.2f} {x1-(x1-x0)*.3:.2f} {t1+.3:.2f} {x1:.2f} {t1:.2f} L{x1:.2f} {b1:.2f} C{x1-(x1-x0)*.3:.2f} {b1-.2:.2f} {x0+(x1-x0)*.4:.2f} {b0:.2f} {x0:.2f} {b0:.2f} Z'
    o=f'<path d="{d}" fill="none" stroke="{bg}" stroke-width="{2.2*k:.2f}" stroke-linejoin="round"/><path d="{d}" fill="{A}"/>'
    if dashes:
        for fa,fb,hh in ((.30,.40,.10),(.50,.63,.12),(.73,.90,.14)):
            xa=x0+(x1-x0)*fa; xb=x0+(x1-x0)*fb
            def mid(x):
                t=(x-x0)/(x1-x0); return yc-lift*t**1.3
            def hw(x):
                t=(x-x0)/(x1-x0); return (h0+(h1-h0)*t**1.3)*hh/2
            o+=f'<path d="M{xa:.2f} {mid(xa)-hw(xa):.2f} L{xb:.2f} {mid(xb)-hw(xb):.2f} L{xb:.2f} {mid(xb)+hw(xb):.2f} L{xa:.2f} {mid(xa)+hw(xa):.2f} Z" fill="{bg}"/>'
    return o

def B3(mode,u):  # geometrikus G, a szár a kontúrnál zárul
    fg,bg,sub,A,Ad,df=L.scheme(mode,u); c=(50,50); R=40; r=27.5
    o=df+f'<path d="{L.ring_path(c,R,(52.2,49.6),r,0,-42)}" fill="{fg}"/>'
    o+=f'<path d="M{50+r:.2f} 50 H90 V62 H{50+r+1:.2f} Z" fill="{fg}"/>'   # sarkantyú
    o+=road(A,bg,52,90.2,46.2,4,13,lift=1.5)
    return o,(8,8,84,84)

def glyphG(font,w,S):
    d,bb=glyph(font,w,'G',S,cx=50,cy=50); return d,bb

def B4(mode,u,font=BODONI,w=700,S=88):  # valódi betűforma + út a száron
    fg,bg,sub,A,Ad,df=L.scheme(mode,u)
    d,(x0,y0,x1,y1)=glyphG(font,w,S)
    o=df+f'<path d="{d}" fill="{fg}"/>'
    # a szár magassága: a betű függőleges közepe alatt kicsit
    yc=y0+(y1-y0)*0.56
    o+=road(A,bg,50+(x1-50)*.08,x1+16,yc,3.6,13,lift=2)
    return o,(x0-3,y0-3,(x1+19)-(x0-3),(y1-y0)+6)

def B5(mode,u): return B4(mode,u,font=LORA_F,w=650,S=92)

CANDS=[('B6 végleges (Lora G, szár = út)',lambda m,u: L.b_jel(m,u)),('B2 (jelenlegi)',lambda m,u: (L.b_mark(m,u),(7.5,7.5,99.5,85))),('B3 geometrikus, zárt szár',B3),('B4 Bodoni G + út',B4),('B5 Lora G + út',B5)]

if __name__=='__main__':
    import asyncio
    from playwright.async_api import async_playwright
    def svg(pair): body,(x,y,w,h)=pair; return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}">{body}</svg>'
    rows=''
    for name,fn in CANDS:
        cells=''
        for sz in (256,128,64,48,32,24,16):
            cells+=f'<div style="display:inline-block;vertical-align:middle;margin:6px;background:#fff"><div style="height:{sz}px;width:auto">{svg(fn("light",name[:2]+str(sz))).replace("<svg ",f"<svg height=\"{sz}\" ")}</div></div>'
        cells+=f'<div style="display:inline-block;vertical-align:middle;margin:6px;background:#132A45;padding:8px">{svg(fn("dark",name[:2]+"d")).replace("<svg ","<svg height=\"96\" ")}</div>'
        cells+=f'<div style="display:inline-block;vertical-align:middle;margin:6px;background:#fff;padding:8px">{svg(fn("mono-navy",name[:2]+"m")).replace("<svg ","<svg height=\"96\" ")}</div>'
        rows+=f'<div style="border-bottom:1px solid #ccc;padding:8px"><b style="font:14px sans-serif">{name}</b><br>{cells}</div>'
    open('/tmp/bprob.html','w').write('<body style="margin:0;background:#eee;width:1500px">'+rows+'</body>')
    async def main():
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
            pg=await b.new_page(viewport={'width':1500,'height':900})
            await pg.goto('file:///tmp/bprob.html'); await pg.wait_for_timeout(500)
            await pg.screenshot(path='/tmp/bprob.png',full_page=True); await b.close()
    asyncio.run(main())
