"""HONOSÍTÁS A-tól Z-ig – 5 logókoncepció generálása (szövegek görbére alakítva, Archivo OFL)."""
import os, io
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
SRC="/home/claude/daekon/public/latvanytervek/automentes-mohacs/fonts/archivo-var.woff"
OUT="/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/arculat"
os.makedirs(OUT,exist_ok=True)
_cache={}
def font(wght,wdth):
    k=(wght,wdth)
    if k not in _cache:
        f=TTFont(SRC); _cache[k]=instancer.instantiateVariableFont(f,{"wght":wght,"wdth":wdth})
    return _cache[k]
def text(s,x,y,size,wght=700,wdth=80,track=0.0):
    """Visszaad: (path d, szélesség) – alapvonal y-on."""
    f=font(wght,wdth); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f["head"].unitsPerEm
    sc=size/upm; pen=SVGPathPen(gs); cx=0.0
    for ch in s:
        g=cmap.get(ord(ch))
        if g is None: cx+=size*.3; continue
        tp=TransformPen(pen,(sc,0,0,-sc,x+cx,y)); gs[g].draw(tp)
        cx+=f["hmtx"][g][0]*sc+track*size
    return pen.getCommands(), cx-track*size

INK="#10151D"; INK2="#171F2B"; PAPER="#F7F8FA"; PLAT="#A8B1BE"; PLATD="#5B6573"; BLUE="#2563EB"; BLUEL="#7EA4FF"; EUB="#1E44C8"

def stars(cx,cy,r,col="#FFD54A",n=12,dot=1.1):
    import math
    return "".join(f'<circle cx="{cx+r*math.cos(2*math.pi*i/n):.2f}" cy="{cy+r*math.sin(2*math.pi*i/n):.2f}" r="{dot}" fill="{col}"/>' for i in range(n))

def arrow(x1,y,x2,col,w=3,head=6):
    return f'<path d="M{x1} {y}H{x2-1}M{x2-head} {y-head}L{x2} {y}L{x2-head} {y+head}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="square" stroke-linejoin="miter"/>'

# ---------- jelek (mindegyik 0..H magas, visszaad: svg-tartalom, szélesség, magasság) ----------
def mark1(dark):  # Tábla
    fg=PAPER if dark else INK; bg=PAPER if dark else "#FFFFFF"
    d,w=text("A",0,0,30,700,62)
    a,_=text("A",36,36,30,700,62); z,_=text("Z",80,36,30,700,62)
    h,_=text("H",9,42,11,700,80)
    s=(f'<rect x="1.5" y="1.5" width="113" height="47" rx="5" fill="{bg if not dark else "none"}" stroke="{fg}" stroke-width="3"/>'
       f'<rect x="6" y="6" width="19" height="38" rx="2" fill="{EUB}"/>'+stars(15.5,18,6.2,dot=.95)+
       f'<path d="{h}" fill="#fff"/><path d="{a}" fill="{fg}"/><path d="{z}" fill="{fg}"/>'+arrow(56,25,76,BLUE if not dark else BLUEL,2.6,5))
    return s,116,50
def mark2(dark):  # Egy vonal – a kék Z (felső vonal + A bal szára + alapvonal) és az A közös szárral
    fg=PAPER if dark else INK; ac=BLUEL if dark else BLUE
    s=(f'<path d="M33 7L53 57" fill="none" stroke="{fg}" stroke-width="6.5" stroke-linecap="butt"/>'
       f'<path d="M22 39H44" fill="none" stroke="{fg}" stroke-width="5"/>'
       f'<path d="M4 7H33L13 57H56" fill="none" stroke="{ac}" stroke-width="6.5" stroke-linejoin="miter" stroke-miterlimit="8" stroke-linecap="butt"/>'
       f'<path d="M53 49L62 57L53 65" fill="none" stroke="{ac}" stroke-width="4" stroke-linejoin="miter"/>')
    return s,64,66
def mark3(dark):  # Útvonal – Z alakú út, A-ból Z-be
    bg=INK if not dark else PAPER; fg=PAPER if not dark else INK; ac=BLUEL if not dark else BLUE
    s=(f'<rect width="60" height="60" rx="8" fill="{bg}"/>'
       f'<path d="M14 16H44L16 44H46" fill="none" stroke="{fg}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="0"/>'
       f'<circle cx="14" cy="16" r="5" fill="{bg}" stroke="{fg}" stroke-width="3"/>'
       f'<rect x="41" y="39" width="10" height="10" rx="1.5" fill="{ac}"/>')
    return s,60,60
def mark4(dark):  # H-lendület – két döntött szár, a kereszt-nyíl köti össze
    l=PLATD if not dark else PLAT; r=BLUE if not dark else BLUEL; fg=INK if not dark else PAPER
    s=(f'<path d="M12 4H22L12 56H2Z" fill="{l}"/>'
       f'<path d="M44 4H54L44 56H34Z" fill="{r}"/>'
       f'<path d="M10 30H40" stroke="{fg}" stroke-width="6"/><path d="M33 22L42 30L33 38" fill="none" stroke="{fg}" stroke-width="5" stroke-linejoin="miter"/>')
    return s,56,60
def mark5(dark):  # Tipografikus – fül
    ac=BLUE; fg=PAPER
    t,w=text("A–Z",8,25,17,700,70,.02)
    s=f'<rect width="{w+16:.1f}" height="34" rx="4" fill="{ac}"/><path d="{t}" fill="{fg}"/>'
    return s,w+16,34

def word(x,ybase,dark,size=22,sub=True,stack=True,lower=False):
    fg=PAPER if dark else INK; sc=PLAT if dark else PLATD
    t=("honosítás" if lower else "HONOSÍTÁS")
    d,w=text(t,x,ybase,size,700 if not lower else 650,80 if not lower else 76,.07 if not lower else 0)
    out=f'<path d="{d}" fill="{fg}"/>'; W=w
    if sub:
        d2,w2=text("A-tól Z-ig",x,ybase+size*.95,size*.56,500,85,.04)
        out+=f'<path d="{d2}" fill="{sc}"/>'; W=max(w,w2)
    return out,W

def lockup(n,dark):
    bg=INK if dark else "#FFFFFF"
    if n==5:
        d,w=text("honosítás",0,40,44,650,74,0)
        fg=PAPER if dark else INK
        tab,tw,th=mark5(dark)
        body=f'<path d="{d}" fill="{fg}"/><g transform="translate({w+8:.1f} 2)">{tab}</g>'
        W=w+8+tw; H=52
        return body,W,H
    m,mw,mh={1:mark1,2:mark2,3:mark3,4:mark4}[n](dark)
    H=max(mh,52); gap=16
    wd,ww=word(mw+gap,H/2+2,dark,22)
    body=f'<g transform="translate(0 {(H-mh)/2:.1f})">{m}</g>{wd}'
    return body,mw+gap+ww,H

def svg(body,w,h,pad=0,bg=None):
    W=w+2*pad;Hh=h+2*pad
    b=f'<rect width="{W:.1f}" height="{Hh:.1f}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {Hh:.1f}" width="{W:.1f}" height="{Hh:.1f}">{b}<g transform="translate({pad} {pad})">{body}</g></svg>'

NAMES={1:"tabla",2:"egy-vonal",3:"utvonal",4:"lendulet",5:"tipografikus"}
for n,slug in NAMES.items():
    for dark in (False,True):
        body,w,h=lockup(n,dark); suf="sotet" if dark else "vilagos"
        open(f"{OUT}/logo-{n}-{slug}-{suf}.svg","w").write(svg(body,w,h,0))
    if n==1:
        h,_=text("H",23,47,15,700,80); az,_=text("AZ",33.5,39,19,700,62)
        open(f"{OUT}/jel-1-{slug}.svg","w").write(svg(lockup(1,False)[0].split('<path d="',1)[0] if False else mark1(False)[0],116,50,0))
        open(f"{OUT}/favicon-1-{slug}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="{INK}"/><rect x="8" y="16" width="48" height="32" rx="4" fill="{PAPER}"/><rect x="11" y="19" width="13" height="26" rx="1.5" fill="{EUB}"/>'+stars(17.5,27,4.2,dot=.75)+f'<path d="{text("H",13.2,42,9,700,80)[0]}" fill="#fff"/><path d="{az}" fill="{INK}"/></svg>')
    elif n<5:
        m,mw,mh={1:mark1,2:mark2,3:mark3,4:mark4}[n](False)
        open(f"{OUT}/jel-{n}-{slug}.svg","w").write(svg(m,mw,mh,0))
        md,_,_= {1:mark1,2:mark2,3:mark3,4:mark4}[n](True)
        s=max(mw,mh)+16
        open(f"{OUT}/favicon-{n}-{slug}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s} {s}"><rect width="{s}" height="{s}" rx="{s*.18:.1f}" fill="{INK}"/><g transform="translate({(s-mw)/2:.1f} {(s-mh)/2:.1f})">{md}</g></svg>')
    else:
        t,w,h=mark5(False); s=w+12
        open(f"{OUT}/favicon-5-{slug}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s:.1f} {s:.1f}"><rect width="{s:.1f}" height="{s:.1f}" rx="{s*.18:.1f}" fill="{INK}"/><g transform="translate(6 {(s-h)/2:.1f})">{t}</g></svg>')
print(sorted(os.listdir(OUT)))
