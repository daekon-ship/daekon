"""G-Factor logókoncepciók generálása → public/latvanytervek/g-factor/arculat/"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from glyphs import text_path, bounds
OUT='/home/claude/daekon/public/latvanytervek/g-factor/arculat/'
os.makedirs(OUT, exist_ok=True)
GREEN='#142D29'; GREEN2='#244B40'; GOLD='#C2A578'; GOLD_D='#8A6D3F'; IVORY='#F7F5EF'; INK='#26332F'
COR='cormorant-var.woff'; MAN='manrope-var.woff'

def svg(w,h,body,title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}" role="img" aria-labelledby="t">'
            f'<title id="t">{title}</title>{body}</svg>\n')
def save(name, s):
    open(OUT+name,'w').write(s)

# ---------- 1. GF monogram ----------
MONO=dict(gw=560, fw=520, gs=78, fs=62, fdx=0.72, fdy=0.0, gap=3.6)
def monogram(fg, accent, uid, ring=True, size=100, **kw):
    p=dict(MONO); p.update(kw)
    S=p['gs']; FS=p['fs']
    gx,gy0,gx1,gy1,_=bounds(COR,p['gw'],'G',S)
    fx,fy0,fx1,fy1,_=bounds(COR,p['fw'],'F',FS)
    # combined width: G from gx.., F starts at G_x + gx1*fdx
    F_rel = gx1*p['fdx']
    left = gx; right = max(gx1, F_rel+fx1)
    G_x = 50-(left+right)/2
    base = 50-(gy0+gy1)/2
    F_x = G_x + F_rel
    F_base = base + p['fdy']
    gd,_=text_path(COR,p['gw'],'G',S,G_x,base)
    fd,_=text_path(COR,p['fw'],'F',FS,F_x,F_base)
    sc=size/100
    out=f'<g transform="scale({sc:g})">'
    out+=(f'<defs><mask id="m{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100">'
          f'<rect width="100" height="100" fill="#fff"/><path d="{fd}" fill="#000" stroke="#000" stroke-width="{p["gap"]}" stroke-linejoin="round"/></mask></defs>')
    if ring:
        out+=f'<circle cx="50" cy="50" r="47.2" fill="none" stroke="{accent}" stroke-width="1.1"/>'
    out+=f'<path d="{gd}" fill="{fg}" mask="url(#m{uid})"/><path d="{fd}" fill="{accent}"/>'
    return out+'</g>'

for nm,fg,ac,bg in [('vilagos',GREEN,GOLD_D,None),('sotet',IVORY,GOLD,None)]:
    b=(f'<rect width="100" height="100" rx="0" fill="{bg}"/>' if bg else '')+monogram(fg,ac,nm)
    save(f'1-monogram-{nm}.svg', svg(100,100,b,'G-Factor – GF monogram (arculati javaslat)'))

# lockup: monogram + wordmark (used in header)
def lockup(fg, ac, sub, uid, h=56):
    m=monogram(fg,ac,uid,ring=True,size=h)
    wd,ww=text_path(COR,600,'G-Factor',h*0.5,h+h*0.26,h*0.53)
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
    S=h*0.78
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
    wd,ww=text_path(COR,600,'G-Factor',h*0.56,h+h*0.22,h*0.66)
    return h+h*0.22+ww+1, m+f'<path d="{wd}" fill="{fg}"/>'
for nm,fg,ac in [('vilagos',GREEN,GOLD_D),('sotet',IVORY,GOLD)]:
    w,b=mobile(fg,ac,'M'+nm)
    save(f'1-monogram-mobil-{nm}.svg', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} 40" width="{w:.0f}" height="40" role="img" aria-labelledby="t"><title id="t">G-Factor (mobil logó, arculati javaslat)</title>{b}</svg>\n')
print(sorted(os.listdir(OUT)))
