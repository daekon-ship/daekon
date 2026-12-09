"""G-Factor logókoncepciók generálása → public/latvanytervek/g-factor/arculat/"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from glyphs import text_path, bounds
OUT='/home/claude/daekon/public/latvanytervek/g-factor/arculat/'
os.makedirs(OUT, exist_ok=True)
GREEN='#142D29'; GREEN2='#244B40'; GOLD='#C2A578'; GOLD_D='#8A6D3F'; IVORY='#F7F5EF'; INK='#26332F'
COR='lora-var.woff'
MONOFONT='/home/claude/daekon/belso/latvanytervek/g-factor/_forras/fonts/bodonimoda-var.woff'  # Bodoni Moda, OFL 1.1 – csak a GF monogramhoz
MAN='manrope-var.woff'

def svg(w,h,body,title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}" role="img" aria-labelledby="t">'
            f'<title id="t">{title}</title>{body}</svg>\n')
def save(name, s):
    open(OUT+name,'w').write(s)

# ---------- 1. GF monogram ----------
MONO=dict(S=42, w=620, gap=6)
def monogram(fg, accent, uid, ring=True, size=100, **kw):
    """G és F külön, egyforma magasságban, köztük vékony arany függőleges vonal."""
    p=dict(MONO); p.update(kw); S=p['S']; w=p['w']; gap=p['gap']
    _,a0,_,a1,_=bounds(MONOFONT,w,'G',S); S=S*30/(a1-a0)
    gx,gy0,gx1,gy1,_=bounds(MONOFONT,w,'G',S); fx,fy0,fx1,fy1,_=bounds(MONOFONT,w,'F',S)
    tot=(gx1-gx)+2*gap+(fx1-fx); x0=50-tot/2; base=50-(gy0+gy1)/2
    gd,_=text_path(MONOFONT,w,'G',S,x0-gx,base)
    lx=x0+(gx1-gx)+gap
    fd,_=text_path(MONOFONT,w,'F',S,lx+gap-fx,base)
    out=f'<g transform="scale({size/100:g})">'
    if ring:
        out+=f'<circle cx="50" cy="50" r="47.2" fill="none" stroke="{accent}" stroke-width="1.1"/>'
    out+=(f'<path d="{gd}" fill="{fg}"/>'
          f'<rect x="{lx-0.6:.2f}" y="{base+gy0-3:.2f}" width="1.2" height="{gy1-gy0+6:.2f}" fill="{accent}"/>'
          f'<path d="{fd}" fill="{accent}"/>')
    return out+'</g>'

for nm,fg,ac,bg in [('vilagos',GREEN,GOLD_D,None),('sotet',IVORY,GOLD,None)]:
    b=(f'<rect width="100" height="100" rx="0" fill="{bg}"/>' if bg else '')+monogram(fg,ac,nm)
    save(f'1-monogram-{nm}.svg', svg(100,100,b,'G-Factor – GF monogram (arculati javaslat)'))

# lockup: monogram + wordmark (used in header)
def lockup(fg, ac, sub, uid, h=56):
    m=monogram(fg,ac,uid,ring=True,size=h)
    wd,ww=text_path(COR,600,'G-Factor',h*0.42,h+h*0.26,h*0.52)
    sd,sw=text_path(MAN,600,'KÖNYVELÉS · GÖDÖLLŐ',h*0.135,h+h*0.27,h*0.80,tracking=h*0.034)
    w=h+h*0.26+max(ww,sw)+2
    return w, m+f'<path d="{wd}" fill="{fg}"/><path d="{sd}" fill="{sub}"/>'
for nm,fg,ac,sub,bg in [('vilagos',GREEN,GOLD_D,'#5A6B65',None),('sotet',IVORY,GOLD,'#C9C3B4',None)]:
    w,b=lockup(fg,ac,sub,'L'+nm)
    if bg: b=f'<rect x="-10" y="-8" width="{w+20:.1f}" height="72" fill="{bg}"/>'+b; vb=f'-10 -8 {w+20:.1f} 72'
    else: vb=f'0 0 {w:.1f} 56'
    s=svg(0,0,b,'G-Factor logó (arculati javaslat)').replace('viewBox="0 0 0 0" width="0" height="0"',f'viewBox="{vb}" width="{float(vb.split()[2]):.0f}" height="{float(vb.split()[3]):.0f}"')
    save(f'1-monogram-fekvo-{nm}.svg', s)

# favicon: simplified, no ring, on green tile
fav=f'<rect width="100" height="100" rx="18" fill="{GREEN}"/>'+monogram(IVORY,GOLD,'fav',ring=False)
save('favicon.svg', svg(100,100,fav,'G-Factor'))

# ---------- 2. Typographic wordmark ----------
def wordmark(fg, ac, sub, h=60):
    S=h*0.66
    gd,gw=text_path(COR,600,'G',S,0,h*0.66)
    # champagne rule instead of hyphen
    rx=gw+h*0.06; rw=h*0.2
    fd,fw=text_path(COR,600,'Factor',S,rx+rw+h*0.06,h*0.66)
    total=rx+rw+h*0.06+fw
    sd,sw=text_path(MAN,600,'KÖNYVELÉS',h*0.15,0,h*0.96,tracking=h*0.09)
    sx=(total-sw)/2
    sd,_=text_path(MAN,600,'KÖNYVELÉS',h*0.15,sx,h*0.96,tracking=h*0.09)
    body=(f'<path d="{gd}" fill="{fg}"/><rect x="{rx:.2f}" y="{h*0.43:.2f}" width="{rw:.2f}" height="{h*0.032:.2f}" fill="{ac}"/>'
          f'<path d="{fd}" fill="{fg}"/><path d="{sd}" fill="{sub}"/>')
    return total, body
for nm,fg,ac,sub,bg in [('vilagos',GREEN,GOLD_D,'#5A6B65',None),('sotet',IVORY,GOLD,'#C9C3B4',None)]:
    w,b=wordmark(fg,ac,sub)
    pad=8
    if bg: b=f'<rect x="{-pad}" y="{-pad}" width="{w+2*pad:.1f}" height="{60+2*pad+4}" fill="{bg}"/>'+b
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-pad} {w+2*pad:.1f} {60+2*pad+4}" width="{w+2*pad:.0f}" height="{60+2*pad+4}" role="img" aria-labelledby="t"><title id="t">G-Factor szólogó (arculati javaslat)</title>{b}</svg>\n'
    save(f'2-szologo-{nm}.svg', s)

# ---------- 3. Geometric emblem: a G built from ledger rules ----------
def emblem(fg, ac, size=100):
    # 7 rows of ledger lines on a square; lengths silhouette a G
    u=size/100; rows=[]
    y0=17.5; step=10.6; th=5.2
    spec=[ (18,82,fg), (18,36,fg), (18,36,fg), (18,36,fg,50,82,ac), (18,36,fg,64,82,fg), (18,36,fg,64,82,fg), (18,82,fg) ]
    for i,sp in enumerate(spec):
        y=y0+i*step
        rows.append(f'<rect x="{sp[0]*u:g}" y="{y*u:g}" width="{(sp[1]-sp[0])*u:g}" height="{th*u:g}" fill="{sp[2]}"/>')
        if len(sp)>3: rows.append(f'<rect x="{sp[3]*u:g}" y="{y*u:g}" width="{(sp[4]-sp[3])*u:g}" height="{th*u:g}" fill="{sp[5]}"/>')
    return ''.join(rows)
for nm,fg,ac,bg in [('vilagos',GREEN,GOLD_D,None),('sotet',IVORY,GOLD,None)]:
    b=(f'<rect width="100" height="100" fill="{bg}"/>' if bg else '')+emblem(fg,ac)
    save(f'3-embléma-{nm}.svg'.replace('é','e'), svg(100,100,b,'G-Factor – geometrikus embléma (arculati javaslat)'))
print('ok', sorted(os.listdir(OUT)))

# mobile logo: ring-monogram + name, no tagline
def mobile(fg, ac, uid, h=40):
    m=monogram(fg,ac,uid,ring=True,size=h)
    wd,ww=text_path(COR,600,'G-Factor',h*0.47,h+h*0.22,h*0.65)
    return h+h*0.22+ww+1, m+f'<path d="{wd}" fill="{fg}"/>'
for nm,fg,ac in [('vilagos',GREEN,GOLD_D),('sotet',IVORY,GOLD)]:
    w,b=mobile(fg,ac,'M'+nm)
    save(f'1-monogram-mobil-{nm}.svg', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} 40" width="{w:.0f}" height="40" role="img" aria-labelledby="t"><title id="t">G-Factor (mobil logó, arculati javaslat)</title>{b}</svg>\n')
print(sorted(os.listdir(OUT)))
