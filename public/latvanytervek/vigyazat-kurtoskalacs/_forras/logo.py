from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.varLib import instancer
import os, math
D='/home/claude/daekon/public/latvanytervek/vigyazat-kurtoskalacs/'
OUT=D+'logo/'
SRC=D+'fonts/archivo-var.woff'
def inst(w,wd): return instancer.instantiateVariableFont(TTFont(SRC),{'wght':w,'wdth':wd})
F={}
def font(w,wd):
    k=(w,wd)
    if k not in F: F[k]=inst(w,wd)
    return F[k]
RED='#C8161D'; INK='#141212'; WHITE='#FFFFFF'; PAPER='#F4F2EE'
def measure(f,txt,size,track=0):
    gs=f.getGlyphSet(); cmap=f.getBestCmap(); s=size/f['head'].unitsPerEm
    w=sum(gs[cmap[ord(c)]].width*s+track for c in txt)-track
    bp=BoundsPen(gs); x=0
    for c in txt:
        tp=TransformPen(bp,(s,0,0,-s,x,0)); gs[cmap[ord(c)]].draw(tp); x+=gs[cmap[ord(c)]].width*s+track
    return w,bp.bounds  # bounds: xmin,ymin(top, negative),xmax,ymax
def path(f,txt,x,y,size,track=0):
    gs=f.getGlyphSet(); cmap=f.getBestCmap(); s=size/f['head'].unitsPerEm
    pen=SVGPathPen(gs); cx=x
    for c in txt:
        g=cmap[ord(c)]; gs[g].draw(TransformPen(pen,(s,0,0,-s,cx,y))); cx+=gs[g].width*s+track
    return pen.getCommands()
def svg(w,h,body,bg=None,vb=None):
    b=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb or f"0 0 {w} {h}"}" width="{w}" height="{h}">{b}{body}</svg>'
def save(n,s): open(OUT+n+'.svg','w').write(s)

# ---------- A) TÁBLA: refined version of their own sign ----------
def tabla(n='a-tabla', mono=None):
    W=640; band=24
    fH=font(800,74); fS=font(600,100)
    t='Vigyázat!'; size=118; tw,_=measure(fH,t,size,track=-1)
    sub='KÜRTŐSKALÁCS'; ss=25; sw,_=measure(fS,sub,ss,track=7)
    tb=band+126; sb=tb+54; ay=sb+38; H=int(ay+22+band)
    fg = WHITE if mono else RED
    body=f'<rect x="0" y="0" width="{W}" height="{H}" rx="12" fill="{RED}"/>'
    if not mono: body+=f'<rect x="0" y="{band}" width="{W}" height="{H-2*band}" fill="{WHITE}"/>'
    body+=f'<path d="{path(fH,t,(W-tw)/2,tb,size,track=-1)}" fill="{fg}"/>'
    body+=f'<path d="{path(fS,sub,(W-sw)/2,sb,ss,track=7)}" fill="{fg}"/>'
    body+=f'<path d="M{W/2-64},{ay} h128 M{W/2-64},{ay} l15,-11 M{W/2-64},{ay} l15,11" stroke="{fg}" stroke-width="5.5" stroke-linecap="square" fill="none"/>'
    save(n,svg(W,H,body))
# ---------- B) SZALAG: wordmark + caution tape ----------
def szalag(n='b-szalag', inv=False):
    W=760
    f=font(850,66); fs=font(600,100)
    t='VIGYÁZAT!'; size=128; tw,b=measure(f,t,size,track=2)
    x0=(W-tw)/2; base=146
    col = WHITE if inv else INK
    ty=base+20; th=26
    stripes=''.join(f'<path d="M{x},{ty} h16 l-14,{th} h-16z" fill="{RED}"/>' for x in range(int(x0)-20,int(x0+tw)+40,32))
    body=f'<defs><clipPath id="tp{int(inv)}"><rect x="{x0}" y="{ty}" width="{tw}" height="{th}"/></clipPath></defs>'
    body+=f'<rect x="{x0}" y="{ty}" width="{tw}" height="{th}" fill="{WHITE}"/><g clip-path="url(#tp{int(inv)})">{stripes}</g>'
    body+=f'<path d="{path(f,t,x0,base,size,track=2)}" fill="{col}"/>'
    sub='KÜRTŐSKALÁCS · ALBERTIRSA'; ss=22; sw,_=measure(fs,sub,ss,track=6)
    body+=f'<path d="{path(fs,sub,(W-sw)/2,ty+th+42,ss,track=6)}" fill="{RED if not inv else WHITE}"/>'
    save(n,svg(W,int(ty+th+70),body,bg=(INK if inv else None)))
# ---------- C) JEL: flat geometric kürtős-exclamation + wordmark ----------
def jelmark(x,y,h,col=RED,cut=WHITE):
    # tall rounded bar with diagonal spiral cuts + square-ish dot
    w=h*0.30; bh=h*0.72; r=w*0.5
    bar=f'M{x-w/2},{y+r} a{r},{r} 0 0 1 {w},0 V{y+bh-r*0.35} q0,{r*0.35} {-r*0.35},{r*0.35} H{x-w/2+r*0.35} q{-r*0.35},0 {-r*0.35},{-r*0.35}Z'
    cuts=''.join(f'<path d="M{x-w/2-2},{y+bh*(0.30+i*0.2)+w*0.18} L{x+w/2+2},{y+bh*(0.30+i*0.2)-w*0.18}" stroke="{cut}" stroke-width="{h*0.028}"/>' for i in range(4))
    stick=f'<rect x="{x-h*0.025}" y="{y-h*0.09}" width="{h*0.05}" height="{h*0.12}" fill="{col}"/>'
    dot=f'<circle cx="{x}" cy="{y+bh+h*0.17}" r="{w*0.45}" fill="{col}"/>'
    return f'{stick}<path d="{bar}" fill="{col}"/>{cuts}{dot}'
def jel(n='c-jel', inv=False):
    W,H=720,240
    f=font(800,80); fs=font(600,100)
    t='Vigyázat'; size=128; tw,_=measure(f,t,size,track=-1)
    base=160; x0=40
    col= WHITE if inv else INK
    body=f'<path d="{path(f,t,x0,base,size,track=-1)}" fill="{col}"/>'
    mh=150; mx=x0+tw+40
    body+=jelmark(mx,base-mh*0.93,mh,RED,(INK if inv else WHITE))
    sub='KÜRTŐSKALÁCS · ALBERTIRSA'; ss=21; 
    body+=f'<path d="{path(fs,sub,x0+4,base+50,ss,track=6)}" fill="{RED if not inv else "#E9E4DE"}"/>'
    Wt=int(mx+mh*0.3/2+40)
    save(n,svg(Wt,H,body,bg=(INK if inv else None)))
def icon(n='ikon', style='c'):
    S=512
    if style=='c':
        body=f'<rect width="{S}" height="{S}" rx="0" fill="{RED}"/>'+jelmark(S/2,120,300,WHITE,RED)
    save(n,svg(S,S,body))
tabla(); tabla('a-tabla-piros',mono=WHITE)
szalag(); szalag('b-szalag-sotet',inv=True)
jel(); jel('c-jel-sotet',inv=True)
icon('ikon-piros')
# header wordmarks for the site (compact)
def head_mark(n='fejlec'):
    f=font(800,74); t='Vigyázat!'; size=100; tw,_=measure(f,t,size,track=-1)
    body=f'<path d="{path(f,t,0,82,size,track=-1)}" fill="{RED}"/>'
    save(n,svg(int(tw+2),104,body))

def jel_head(n='c-jel-fejlec',ink=INK,cut=WHITE):
    f=font(800,80); t='Vigyázat'; size=128; tw,_=measure(f,t,size,track=-1)
    base=150; body=f'<path d="{path(f,t,0,base,size,track=-1)}" fill="{ink}"/>'
    mh=150; mx=tw+36; body+=jelmark(mx,base-mh*0.93,mh,RED,cut)
    W=int(mx+mh*0.15+4); top=base-mh*0.93-mh*0.09-2; bot=base+0.24*size; H=bot-top
    open(OUT+n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {top:.0f} {W} {H:.0f}" width="{W}" height="{H:.0f}">{body}</svg>')
jel_head()
jel_head('c-jel-sotet-fejlec',WHITE,INK)
print(sorted(os.listdir(OUT)))
