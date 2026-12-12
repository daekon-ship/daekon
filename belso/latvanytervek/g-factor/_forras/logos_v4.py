"""G-Factor – arculat V4 (2026.12.12.): A „Iránytű” (finomítva) + B „Kiút” (új G-monogram).
Minden változat valódi vektoros SVG (betűk körvonalazva), világos / sötét / egyszínű, + favicon.
Futtatás: python3 logos_v4.py
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from koncepciok20 import P, glyph, BODONI
from glyphs import text_path

LORA='lora-var.woff'; MAN='manrope-var.woff'
ROOT='/home/claude/daekon/public/latvanytervek/g-factor/'
NAVY='#132A45'; DEEP='#0E1F35'; WHITE='#FFFFFF'; GOLD='#C2A578'

def gold_defs(u, dark):
    g1,g2,g3=('#F1E2C2','#C9A86E','#8C6B3A') if not dark else ('#F6EBD2','#D4B57E','#9C7A45')
    return (f'<defs><linearGradient id="au{u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{g1}"/><stop offset=".55" stop-color="{g2}"/><stop offset="1" stop-color="{g3}"/></linearGradient>'
            f'<linearGradient id="ad{u}" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{g2}"/><stop offset="1" stop-color="{g3}"/></linearGradient></defs>')

def scheme(mode, u):
    """mode: light | dark | mono-navy | mono-white → (fg, bg, sub, A, Ad, defs)"""
    if mode=='light': return NAVY, WHITE, '#2B4C75', f'url(#au{u})', f'url(#ad{u})', gold_defs(u,False)
    if mode=='dark':  return WHITE, NAVY, '#9FB0C6', f'url(#au{u})', f'url(#ad{u})', gold_defs(u,True)
    if mode=='mono-navy':  return NAVY, WHITE, NAVY, NAVY, NAVY, ''
    if mode=='mono-white': return WHITE, NAVY, WHITE, WHITE, WHITE, ''

def facet(c, ang, L, W, light, dark, ridge=None):
    tx,ty=P(L,ang,c); lx,ly=P(W,ang-90,c); rx,ry=P(W,ang+90,c)
    o=(f'<path d="M{tx:.2f} {ty:.2f}L{lx:.2f} {ly:.2f}L{c[0]:.2f} {c[1]:.2f}Z" fill="{light}"/>'
       f'<path d="M{tx:.2f} {ty:.2f}L{rx:.2f} {ry:.2f}L{c[0]:.2f} {c[1]:.2f}Z" fill="{dark}"/>')
    if ridge: o+=f'<path d="M{c[0]:.2f} {c[1]:.2f}L{tx:.2f} {ty:.2f}" stroke="{ridge}" stroke-width="{max(.25,W*.09):.2f}"/>'
    return o

# ======================= A · IRÁNYTŰ =======================
def a_mark(mode, u, s=1.0, c=(50,50)):
    fg,bg,sub,A,Ad,df=scheme(mode,u); mono=mode.startswith('mono'); rg=bg if mono else None
    o=df
    o+=''.join(facet(c,a,21*s,2.8*s,fg,sub,rg) for a in (22.5,67.5,112.5,157.5,202.5,247.5,292.5,337.5))
    o+=''.join(facet(c,a,27*s,4.6*s,fg,sub,rg) for a in (45,135,225))
    o+=''.join(facet(c,a,37*s,6.1*s,A,Ad,rg) for a in (0,90,180,270))
    o+=facet(c,-45,45*s,6.6*s,A,Ad,rg)
    r=14.6*s
    o+=(f'<circle cx="{c[0]}" cy="{c[1]}" r="{r:.2f}" fill="{bg}"/>'
        f'<circle cx="{c[0]}" cy="{c[1]}" r="{r-.7*s:.2f}" fill="none" stroke="{A}" stroke-width="{1.4*s:.2f}"/>'
        f'<circle cx="{c[0]}" cy="{c[1]}" r="{r-2.6*s:.2f}" fill="none" stroke="{A}" stroke-width="{.4*s:.2f}"/>')
    d,_=glyph(BODONI,760,'G',r*1.38,cx=c[0]+.4*s,cy=c[1]+.3*s)
    return o+f'<path d="{d}" fill="{fg}"/>'

def tagline(x, base, width, size, fg, text='KÖNYVELÉS · GÖDÖLLŐ', font=MAN, w=600):
    _,w0=text_path(font,w,text,size,0,0)
    tr=(width-w0)/(len(text)-1)
    d,_=text_path(font,w,text,size,x,base,tracking=tr)
    return f'<path d="{d}" fill="{fg}"/>'

def a_fekvo(mode, u):
    fg,bg,sub,A,Ad,_=scheme(mode,u)
    s=.56; R=37*s; o=a_mark(mode,u,s,(R,0))
    x0=2*R+7.5; d,w=text_path(LORA,600,'G-Factor',15.5,x0,1.6)
    o+=f'<path d="{d}" fill="{fg}"/><rect x="{x0+.3:.2f}" y="5.6" width="{w-.3:.2f}" height=".6" fill="{A}"/>'
    o+=tagline(x0+.3,13.4,w-.3,4.4,fg)
    return o,(-1.2,-R-1.2,x0+w+1.6,2*R+2.4)

def a_allo(mode, u):
    fg,bg,sub,A,Ad,_=scheme(mode,u)
    s=.8; R=37*s; o=a_mark(mode,u,s,(50,R))
    _,w=text_path(LORA,600,'G-Factor',17,0,0); d,_=text_path(LORA,600,'G-Factor',17,50-w/2,2*R+19)
    o+=f'<path d="{d}" fill="{fg}"/><rect x="{50-w/2:.2f}" y="{2*R+23.4:.2f}" width="{w:.2f}" height=".7" fill="{A}"/>'
    o+=tagline(50-w/2,2*R+31.8,w,4.8,fg)
    return o,(50-w/2-3,-1.5,w+6,2*R+35)

def a_jel(mode,u): return a_mark(mode,u), (11.5,11.5,77,77)

def a_ikon(u, rounded=True):
    df=gold_defs(u,True); A=f'url(#au{u})'; Ad=f'url(#ad{u})'; c=(50,50)
    o=df+f'<rect width="100" height="100"{" rx=\"22\"" if rounded else ""} fill="{NAVY}"/>'
    o+=''.join(facet(c,a,43,9,WHITE,'#9FB0C6') for a in (0,90,180,270))
    o+=facet(c,-45,47,10,A,Ad)
    o+=f'<circle cx="50" cy="50" r="25" fill="{NAVY}"/><circle cx="50" cy="50" r="23.4" fill="none" stroke="{A}" stroke-width="3.2"/>'
    d,_=glyph(BODONI,760,'G',36,cx=50.6,cy=50.5)
    return o+f'<path d="{d}" fill="{WHITE}"/>', (0,0,100,100)

# ======================= B · KIÚT =======================
# Kontrasztos, geometrikus G: vastag bal oldal, vékonyodó jobb oldal (Bodoni-szerű ritmus).
# A G nyílásából a középpontból induló, kifelé szélesedő arany út vezet ki – a szára helyén.
# Az út közepén negatív terű felezővonal: maga az út „ki van vágva” a jelből.
def ring_path(c, R, ci, r, a_start, a_end):
    """gyűrűszelet két nem koncentrikus körből: külső (c,R), belső (ci,r); a_start→a_end az óramutató szerint (y lefelé)"""
    n=72; pts=[]
    span=(a_end-a_start)%360
    for i in range(n+1):
        a=a_start+span*i/n; pts.append(P(R,a,c))
    inner=[]
    for i in range(n+1):
        a=a_end-span*i/n; inner.append(P(r,a,ci))
    d='M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+' L'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in inner)+' Z'
    return d

def b_mark(mode, u, c=(50,50), k=1.0):
    """B · Kiút v2 (2026.12.12.): klasszikus G (gyűrű + vízszintes szár). A szár maga az út:
    a betű belsejében keskenyen indul, a G jobb oldalán áthaladva perspektivikusan kiszélesedik és kifut."""
    fg,bg,sub,A,Ad,df=scheme(mode,u)
    cx,cy=c; R=40*k; r=27.5*k; ci=(cx+2.2*k,cy-.4*k)
    # gyűrű: a jobb oldali vízszintestől (0°) az óramutató szerint körbe, a felső végig (−42°)
    d=ring_path(c,R,ci,r,0,-42)
    o=df+f'<path d="{d}" fill="{fg}"/>'
    # az út: felső éle vízszintes (a szár teteje), alsó éle lefelé nyílik → perspektíva, kifelé vezet
    x0=cx+4*k; x1=cx+R+15*k
    t0=cy-4.2*k; b0=cy-0.6*k       # bent: keskeny (3,6)
    t1=cy-13.5*k; b1=cy+3.0*k      # kint: széles (16,5) – a tekintet kifelé, enyhén felfelé vezet
    road=f'M{x0:.2f} {t0:.2f} C{x0+18*k:.2f} {t0:.2f} {x1-14*k:.2f} {t1+.4*k:.2f} {x1:.2f} {t1:.2f} L{x1:.2f} {b1:.2f} C{x1-14*k:.2f} {b1-.3*k:.2f} {x0+18*k:.2f} {b0:.2f} {x0:.2f} {b0:.2f} Z'
    o+=f'<path d="{road}" fill="none" stroke="{bg}" stroke-width="{2.4*k:.2f}" stroke-linejoin="round"/>'
    o+=f'<path d="{road}" fill="{A}"/>'
    # negatív terű felezővonal: kifelé hosszabbodó szaggatás
    mid=lambda x: ((t0+(t1-t0)*((x-x0)/(x1-x0))**1.3)+(b0+(b1-b0)*((x-x0)/(x1-x0))**1.3))/2
    for xa,xb,h in ((x0+13*k,x0+17*k,.7),(x0+24*k,x0+31*k,1.0),(x0+38*k,x0+48*k,1.45)):
        o+=f'<path d="M{xa:.2f} {mid(xa)-h*k/2:.2f} L{xb:.2f} {mid(xb)-h*k/2:.2f} L{xb:.2f} {mid(xb)+h*k/2:.2f} L{xa:.2f} {mid(xa)+h*k/2:.2f} Z" fill="{bg}"/>'
    return o

def b_bbox(c=(50,50),k=1.0): return (c[0]-41*k, c[1]-41*k, 89*k, 82*k)

def b_fekvo(mode, u):
    fg,bg,sub,A,Ad,_=scheme(mode,u)
    k=.5; c=(20.5,1.5); o=b_mark(mode,u,c,k)
    x0=c[0]+55*k+8; d,w=text_path(LORA,600,'G-Factor',15.5,x0,1.6)
    o+=f'<path d="{d}" fill="{fg}"/><rect x="{x0+.3:.2f}" y="5.6" width="{w-.3:.2f}" height=".6" fill="{A}"/>'
    o+=tagline(x0+.3,13.4,w-.3,4.4,fg)
    return o,(-1.2,-21.9,x0+w+1.6,43.8)

def b_allo(mode, u):
    fg,bg,sub,A,Ad,_=scheme(mode,u)
    k=.72; c=(45,30); o=b_mark(mode,u,c,k)
    _,w=text_path(LORA,600,'G-Factor',17,0,0); base=c[1]+41*k+19
    d,_=text_path(LORA,600,'G-Factor',17,50-w/2,base)
    o+=f'<path d="{d}" fill="{fg}"/><rect x="{50-w/2:.2f}" y="{base+4.4:.2f}" width="{w:.2f}" height=".7" fill="{A}"/>'
    o+=tagline(50-w/2,base+12.8,w,4.8,fg)
    return o,(50-w/2-3,c[1]-41*k-1.5,w+6,base+16-(c[1]-41*k-1.5))

def b_jel(mode,u): return b_mark(mode,u), (7.5,7.5,99.5,85)

def b_ikon(u, rounded=True):
    o=f'<rect width="100" height="100"{" rx=\"22\"" if rounded else ""} fill="{NAVY}"/>'
    o+=b_mark('dark',u,(43.5,50),.78)
    return o,(0,0,100,100)

# ======================= írás =======================
def svg(body, vb, title):
    x,y,W,H=vb
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.2f} {y:.2f} {W:.2f} {H:.2f}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>\n')

def write(path, pair, title):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    body,vb=pair; open(path,'w').write(svg(body,vb,title))

if __name__=='__main__':
    T='G-Factor – könyvelés, Gödöllő'
    MODES=(('light','vilagos'),('dark','sotet'),('mono-navy','egyszinu-sotetkek'),('mono-white','egyszinu-feher'))
    for key,fns,ik in (('a-iranytu',(a_fekvo,a_allo,a_jel),a_ikon),('b-kiut',(b_fekvo,b_allo,b_jel),b_ikon)):
        base=ROOT+'arculat/'+key+'/'
        for fn,name in zip(fns,('fekvo','allo','jel')):
            for m,sfx in MODES:
                write(f'{base}{name}-{sfx}.svg', fn(m, f'{key[0]}{name[0]}{m[0]}{m[-1]}'), T if name!='jel' else 'G-Factor jel')
        write(base+'favicon.svg', ik(key[0]+'fv'), 'G-Factor')
        write(base+'ikon-negyzet.svg', ik(key[0]+'sq',False), 'G-Factor')
    # Az oldal az A változatot használja (régi útvonalak megtartva)
    A=ROOT+'arculat/'
    write(A+'logo-fekvo-vilagos.svg', a_fekvo('light','hl'), T)
    write(A+'logo-fekvo-sotet.svg', a_fekvo('dark','hd'), T)
    write(A+'logo-allo-vilagos.svg', a_allo('light','sl'), T)
    write(A+'logo-allo-sotet.svg', a_allo('dark','sd'), T)
    write(A+'g-jel-vilagos.svg', a_jel('light','jl'), 'G-Factor jel')
    write(A+'g-jel-sotet.svg', a_jel('dark','jd'), 'G-Factor jel')
    for f in ('ikon.svg','favicon.svg'): write(A+f, a_ikon('i'+f[0]), 'G-Factor')
    write(A+'ikon-negyzet.svg', a_ikon('isq',False), 'G-Factor')
    write(ROOT+'img/favicon.svg', a_ikon('fav'), 'G-Factor')
    print('ok')
