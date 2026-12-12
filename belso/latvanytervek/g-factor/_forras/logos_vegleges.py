"""G-Factor – VÉGLEGES logócsomag (2026.12.12.): a 7. kör 04-es „Fekvő logó” változatából.
Szélrózsa (a kiút felé mutató arany ág) + Bodoni G érem, mellette G-Factor (Lora) és KÖNYVELÉS · GÖDÖLLŐ (Manrope).
Futtatás: python3 logos_vegleges.py  → public/latvanytervek/g-factor/arculat/ (+ img/favicon.svg)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from premium import defs, facet_point, P
from premium2 import ids, sub
from premium5 import rose_core
from glyphs import text_path, bounds

LORA='lora-var.woff'; MAN='manrope-var.woff'
OUT='/home/claude/daekon/public/latvanytervek/g-factor/arculat/'
NAVY='#132A45'; WHITE='#FFFFFF'

def svg(body, vb, title, w=None, h=None):
    x,y,W,H=vb
    wh=f' width="{w}" height="{h}"' if w else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.2f} {y:.2f} {W:.2f} {H:.2f}"{wh} role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>\n')

def colors(dark):
    return (WHITE, NAVY) if dark else (NAVY, WHITE)

def tagline(x, base, width, size, fg):
    """KÖNYVELÉS · GÖDÖLLŐ – a betűközt úgy állítjuk, hogy pontosan a megadott szélességű legyen."""
    t='KÖNYVELÉS · GÖDÖLLŐ'
    _,w0=text_path(MAN,600,t,size,0,0,tracking=0)
    tr=(width-w0)/(len(t)-1)
    d,_=text_path(MAN,600,t,size,x,base,tracking=tr)
    return f'<path d="{d}" fill="{fg}"/>'

def emblem(dark, u, s=1.0, c=(50,50)):
    fg,bg=colors(dark); k,A,Ad,N=ids(u,dark)
    return defs(k,dark)+rose_core(fg,bg,dark,A,Ad,scale=s,c=c)

# ---- fekvő logó: jel + név + felirat ----
def fekvo(dark, u='fk'):
    fg,bg=colors(dark); k,A,Ad,N=ids(u,dark)
    s=0.56; R=37*s; c=(R,0)                       # a rózsa sugara 37*s
    o=defs(k,dark)+rose_core(fg,bg,dark,A,Ad,scale=s,c=c)
    x0=2*R+7.5; S=15.5
    d,w=text_path(LORA,600,'G-Factor',S,x0,1.6)   # alapvonal enyhén a középvonal alatt
    o+=f'<path d="{d}" fill="{fg}"/>'
    o+=f'<rect x="{x0+.3:.2f}" y="5.6" width="{w-.3:.2f}" height=".6" fill="{A}"/>'
    o+=tagline(x0+.3,13.4,w-.3,4.4,fg)
    return o,(-1.2,-R-1.2,x0+w+1.6,2*R+2.4)

# ---- álló logó: jel fent, alatta név és felirat ----
def allo(dark, u='al'):
    fg,bg=colors(dark); k,A,Ad,N=ids(u,dark)
    s=0.8; R=37*s; c=(50,R)
    o=defs(k,dark)+rose_core(fg,bg,dark,A,Ad,scale=s,c=c)
    S=17; _,w=text_path(LORA,600,'G-Factor',S,0,0)
    d,_=text_path(LORA,600,'G-Factor',S,50-w/2,2*R+19)
    o+=f'<path d="{d}" fill="{fg}"/>'
    o+=f'<rect x="{50-w/2:.2f}" y="{2*R+23.4:.2f}" width="{w:.2f}" height=".7" fill="{A}"/>'
    o+=tagline(50-w/2,2*R+31.8,w,4.8,fg)
    return o,(50-w/2-3,-1.5,w+6,2*R+35)

# ---- jel önmagában ----
def jel(dark, u='jl'):
    return emblem(dark,u), (11.5,11.5,77,77)

# ---- egyszerűsített ikon (favicon, alkalmazásikon): sötétkék négyzet, 4 ág + arany kiút-ág + G ----
def ikon(u='ik', rounded=True):
    k,A,Ad,N=ids(u,True); c=(50,50)
    o=defs(k,True)
    rx=' rx="22"' if rounded else ''
    o+=f'<rect x="0" y="0" width="100" height="100"{rx} fill="{NAVY}"/>'
    o+=''.join(facet_point(c,a,43,9,WHITE,'#9FB0C6') for a in (0,90,180,270))
    o+=facet_point(c,-45,47,10,A,Ad)
    o+=f'<circle cx="50" cy="50" r="25" fill="{NAVY}"/><circle cx="50" cy="50" r="25" fill="none" stroke="{A}" stroke-width="3.2"/>'
    from premium import bodoniG
    o+=bodoniG(WHITE,S=36,cx=50.6,cy=50.5)
    return o,(0,0,100,100)

def write(name, fn, *a, title='G-Factor', size=None):
    body,vb=fn(*a)
    w=h=None
    if size: w,h=size
    open(OUT+name,'w').write(svg(body,vb,title,w,h))
    return vb

if __name__=='__main__':
    T='G-Factor – könyvelés, Gödöllő'
    for dk,sfx in ((False,'vilagos'),(True,'sotet')):
        write(f'logo-fekvo-{sfx}.svg',fekvo,dk,title=T)
        write(f'logo-allo-{sfx}.svg',allo,dk,title=T)
        write(f'g-jel-{sfx}.svg',jel,dk,title='G-Factor jel')
    write('ikon.svg',ikon,title='G-Factor')
    write('favicon.svg',ikon,title='G-Factor')
    body,vb=ikon('fv')
    open('/home/claude/daekon/public/latvanytervek/g-factor/img/favicon.svg','w').write(svg(body,vb,'G-Factor'))
    body,vb=ikon('sq',False)
    open(OUT+'ikon-negyzet.svg','w').write(svg(body,vb,'G-Factor'))
    print('ok')
