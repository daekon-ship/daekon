from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.varLib import instancer
import os
OUT=os.path.abspath('logo')
ys=TTFont('fonts/young-serif.woff')
hk=instancer.instantiateVariableFont(TTFont('fonts/hanken-var.woff'),{'wght':620})
def text_path(font,txt,x,y,size,track=0):
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm
    s=size/upm; pen=SVGPathPen(gs); cx=x
    for ch in txt:
        g=cmap[ord(ch)]
        tp=TransformPen(pen,(s,0,0,-s,cx,y)); gs[g].draw(tp)
        cx+=gs[g].width*s+track
    return pen.getCommands(), cx-track
# ---- mark: kurtos as exclamation ----
CAR='#C98A3D'; CAR2='#9C5A22'; CREAM='#F7EFE2'; RED='#C42B26'; COCOA='#2B1A12'
def mark(x,y,h,body=CAR,band=CAR2,seam=CREAM,dot=RED,stick='#6B4A33',uid='m'):
    # kurtos body: tapered capsule, top width w1 bottom w2
    k=h/200
    w1,w2=38*k,48*k; bh=140*k; top=y+14*k
    cx=x
    p=(f"M{cx-w1/2:.2f},{top+w1/2:.2f} A{w1/2:.2f},{w1/2:.2f} 0 0 1 {cx+w1/2:.2f},{top+w1/2:.2f} "
       f"L{cx+w2/2:.2f},{top+bh-8*k:.2f} Q{cx+w2/2:.2f},{top+bh:.2f} {cx+w2/2-8*k:.2f},{top+bh:.2f} "
       f"L{cx-w2/2+8*k:.2f},{top+bh:.2f} Q{cx-w2/2:.2f},{top+bh:.2f} {cx-w2/2:.2f},{top+bh-8*k:.2f} Z")
    bands=[]
    n=7; step=bh/n; L=cx-30*k; R=cx+30*k
    for i in range(-1,n+1):
        yy=top+i*step
        a=yy+9*k; b=yy-7*k; bb=step*0.5
        bands.append(f'<path d="M{L:.2f},{a:.2f} Q{cx:.2f},{(a+b)/2+7*k:.2f} {R:.2f},{b:.2f} L{R:.2f},{b+bb:.2f} Q{cx:.2f},{(a+b)/2+bb+7*k:.2f} {L:.2f},{a+bb:.2f}Z" fill="{band}"/>')
        bands.append(f'<path d="M{L:.2f},{a+bb:.2f} Q{cx:.2f},{(a+b)/2+bb+7*k:.2f} {R:.2f},{b+bb:.2f}" fill="none" stroke="{seam}" stroke-width="{2*k:.2f}" stroke-linecap="round" opacity=".85"/>')
    shade=(f'<linearGradient id="{uid}g" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".22"/><stop offset=".38" stop-color="#fff" stop-opacity=".16"/>'
           f'<stop offset=".62" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".26"/></linearGradient>')
    stickp=f'<rect x="{cx-3.2*k:.2f}" y="{y:.2f}" width="{6.4*k:.2f}" height="{18*k:.2f}" rx="{3.2*k:.2f}" fill="{stick}"/>'
    dy=top+bh+26*k
    dotp=f'<circle cx="{cx:.2f}" cy="{dy:.2f}" r="{15*k:.2f}" fill="{dot}"/>'
    s=(f'<defs>{shade}<clipPath id="{uid}"><path d="{p}"/></clipPath></defs>{stickp}'
       f'<path d="{p}" fill="{body}"/><g clip-path="url(#{uid})">{"".join(bands)}'
       f'<rect x="{cx-30*k:.2f}" y="{top:.2f}" width="{60*k:.2f}" height="{bh:.2f}" fill="url(#{uid}g)"/></g>{dotp}')
    return s, dy+15*k
def svg(w,h,body,bg=None):
    b=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}{body}</svg>'
def horizontal(ink=COCOA,sub='#7A5B45',bg=None,body=CAR,band=CAR2,seam=CREAM,name='vigyazat-logo-vizszintes'):
    d,end=text_path(ys,'Vigyázat',40,150,118)
    hh=122; m,_=mark(end+26+24*hh/200,150-hh*195/200,hh,body,band,seam,uid='h'+name[-4:])
    sub_d,send=text_path(hk,'KÜRTŐSKALÁCS · ALBERTIRSA',44,212,22,track=4.2)
    W=int(end+26+50*hh/200+40)
    s=svg(W,250,f'<path d="{d}" fill="{ink}"/>{m}<path d="{sub_d}" fill="{sub}"/>',bg)
    open(f'{OUT}/{name}.svg','w').write(s); return W
def stacked(ink=COCOA,sub='#7A5B45',bg=None,name='vigyazat-logo-allo',body=CAR,band=CAR2,seam=CREAM,dot=RED,stick='#6B4A33'):
    W=620; size=104; hh=size*1.04
    _,wid=text_path(ys,'Vigyázat',0,0,size); total=wid+24+50*hh/200
    x0=(W-total)/2; base=170
    d,end=text_path(ys,'Vigyázat',x0,base,size)
    m,_=mark(end+22+24*hh/200,base-hh*195/200,hh,body,band,seam,dot,stick,uid='s'+name[-4:])
    _,sw=text_path(hk,'KÜRTŐSKALÁCS',0,0,21,track=7); sd,_=text_path(hk,'KÜRTŐSKALÁCS',(W-sw)/2,base+74,21,track=7)
    rule=f'<rect x="{W/2-140:.1f}" y="{base+38}" width="280" height="1.5" fill="{sub}" opacity=".5"/>'
    s=svg(W,base+110,f'<path d="{d}" fill="{ink}"/>{m}{rule}<path d="{sd}" fill="{sub}"/>',bg)
    open(f'{OUT}/{name}.svg','w').write(s)
def badge(name='vigyazat-jel-piros'):
    W=512
    m,_=mark(W/2,92,300,body=CREAM,band='#EBD9BF',seam=RED,dot=CREAM,stick='#F2C9A0',uid='b')
    s=svg(W,W,f'<rect width="{W}" height="{W}" rx="96" fill="{RED}"/>{m}')
    open(f'{OUT}/{name}.svg','w').write(s)
def markonly(name='vigyazat-jel'):
    m,_=mark(100,10,200,uid='o'); open(f'{OUT}/{name}.svg','w').write(svg(200,240,m))
def wordonly(name='vigyazat-logo-szo',ink=COCOA):
    d,end=text_path(ys,'Vigyázat',10,150,118); hh=122
    m,_=mark(end+26+24*hh/200,150-hh*195/200,hh,uid='w')
    W=int(end+26+50*hh/200+14)
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 18 {W} 160" width="{W}" height="160"><path d="{d}" fill="{ink}"/>{m}</svg>'
    open(f'{OUT}/{name}.svg','w').write(s)
wordonly()
horizontal()
horizontal(ink=CREAM,sub='#D9C3A6',bg=COCOA,name='vigyazat-logo-vizszintes-sotet')
stacked()
stacked(ink=CREAM,sub='#F2D7C9',bg=RED,body=CREAM,band='#EBD9BF',seam=RED,dot=CREAM,stick='#F2C9A0',name='vigyazat-logo-allo-piros')
badge(); markonly()
print(os.listdir(OUT))
