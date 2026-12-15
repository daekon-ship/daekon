from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.varLib import instancer
import os, math
D='/home/claude/daekon/public/latvanytervek/vigyazat-kurtoskalacs/'
OUT=D+'logo/'
SRC=D+'fonts/archivo-var.woff'
F={}
def font(w,wd):
    if (w,wd) not in F: F[(w,wd)]=instancer.instantiateVariableFont(TTFont(SRC),{'wght':w,'wdth':wd})
    return F[(w,wd)]
RED='#D0141B'; INK='#111111'; WHITE='#FFFFFF'; YEL='#FFC107'
def adv(f,txt,size,track=0):
    gs=f.getGlyphSet(); cmap=f.getBestCmap(); s=size/f['head'].unitsPerEm
    return sum(gs[cmap[ord(c)]].width*s+track for c in txt)-track
def text(f,txt,x,y,size,track=0,fill=INK,anchor='start'):
    gs=f.getGlyphSet(); cmap=f.getBestCmap(); s=size/f['head'].unitsPerEm
    if anchor=='middle': x-=adv(f,txt,size,track)/2
    pen=SVGPathPen(gs); cx=x
    for c in txt:
        g=cmap[ord(c)]; gs[g].draw(TransformPen(pen,(s,0,0,-s,cx,y))); cx+=gs[g].width*s+track
    return f'<path d="{pen.getCommands()}" fill="{fill}"/>'
def arc_text(f,txt,cx,cy,R,size,center_deg,track=0,fill=WHITE,bottom=False):
    gs=f.getGlyphSet(); cmap=f.getBestCmap(); s=size/f['head'].unitsPerEm
    tot=adv(f,txt,size,track); pen=SVGPathPen(gs)
    span=tot/R; pos=-tot/2
    for c in txt:
        g=cmap[ord(c)]; a=gs[g].width*s
        mid=pos+a/2; t=mid/R
        th= center_deg*math.pi/180 + (t if not bottom else -t)
        rot= th if not bottom else th-math.pi
        co,si=math.cos(rot),math.sin(rot)
        tx=cx+R*math.sin(th); ty=cy-R*math.cos(th)
        gs[g].draw(TransformPen(pen,(co*s,si*s,si*s,-co*s,tx-co*a/2,ty-si*a/2)))
        pos+=a+track
    return f'<path d="{pen.getCommands()}" fill="{fill}"/>'
uid=[0]
def kurtos(cx,top,h,fill=INK,gap=WHITE,steam=True,spit=True,dot=False,dotfill=None,sugar=False,low=True):
    """flat pictogram: hollow kürtős tube on a spit. top=topmost y. h=body height"""
    uid[0]+=1; u=f'k{uid[0]}'
    w1=h*0.46; w2=h*0.54; ry=w1*0.17; r=h*0.05
    out=''; y0=top
    if steam:
        sh=h*0.32; sw=h*0.042
        for dx in (-w1*0.42,0,w1*0.42):
            x=cx+dx; yb=y0+sh
            if dx==0: x=cx+w1*0.0; yb=y0+sh*0.78
            out+=(f'<path d="M{x:.1f},{yb:.1f} C{x-h*.09:.1f},{yb-sh*.22:.1f} {x+h*.09:.1f},{yb-sh*.42:.1f} {x:.1f},{yb-sh*.62:.1f} '
                  f'S{x+h*.05:.1f},{yb-sh*.9:.1f} {x+h*.02:.1f},{yb-sh:.1f}" fill="none" stroke="{fill}" stroke-width="{sw:.1f}" stroke-linecap="round"/>')
        y0+=sh+h*0.04
    spit_top=y0
    if spit: y0+=h*0.14
    b=y0+ry; e=y0+h
    # body: top ellipse edge, tapered sides, rounded bottom corners
    body=(f'M{cx-w1/2:.1f},{b:.1f} A{w1/2:.1f},{ry:.1f} 0 0 1 {cx+w1/2:.1f},{b:.1f} '
          f'L{cx+w2/2:.1f},{e-r:.1f} Q{cx+w2/2:.1f},{e:.1f} {cx+w2/2-r:.1f},{e:.1f} H{cx-w2/2+r:.1f} '
          f'Q{cx-w2/2:.1f},{e:.1f} {cx-w2/2:.1f},{e-r:.1f} Z')
    n=5; L=e-b; st=L/n; gw=max(1.4,h*0.042)
    stripes=''.join(f'<path d="M{cx-w2:.1f},{b+st*(i+0.62)+w2*0.42:.1f} L{cx+w2:.1f},{b+st*(i+0.62)-w2*0.42:.1f}" fill="none" stroke="{gap}" stroke-width="{gw:.1f}"/>' for i in range(-1,n+1))
    # sugar crystals: short light ticks on each band
    import random; random.seed(uid[0]*7)
    crys=''.join(f'<circle cx="{cx+random.uniform(-w1*0.38,w1*0.38):.1f}" cy="{b+ry+random.uniform(0,L-ry-h*0.04):.1f}" r="{h*0.011:.1f}" fill="{gap}" opacity=".55"/>' for _ in range(int(14)))
    pass
    out+=f'<defs><clipPath id="{u}"><path d="{body}"/></clipPath></defs><path d="{body}" fill="{fill}"/><g clip-path="url(#{u})">{stripes}</g>'
    # hollow opening
    out+=f'<ellipse cx="{cx:.1f}" cy="{b:.1f}" rx="{w1/2-gw*1.6:.1f}" ry="{ry-gw*0.9:.1f}" fill="{gap}"/>'
    if spit:
        sw2=h*0.07
        out+=f'<rect x="{cx-sw2/2:.1f}" y="{spit_top:.1f}" width="{sw2:.1f}" height="{b-spit_top+ry*0.2:.1f}" rx="{sw2/2:.1f}" fill="{fill}"/>'
        if not dot and low: out+=f'<rect x="{cx-sw2/2:.1f}" y="{e-1:.1f}" width="{sw2:.1f}" height="{h*0.12:.1f}" rx="{sw2/2:.1f}" fill="{fill}"/>'; e2=e+h*0.12
    if sugar:
        import random; random.seed(uid[0])
        for _ in range(8):
            out+=f'<circle cx="{cx+random.uniform(-w2*0.8,w2*0.8):.1f}" cy="{e+h*random.uniform(0.06,0.13):.1f}" r="{h*0.017:.1f}" fill="{fill}"/>'
    bottom=e
    if dot:
        dr=w2*0.28; out+=f'<circle cx="{cx:.1f}" cy="{e+h*0.09+dr:.1f}" r="{dr:.1f}" fill="{dotfill or fill}"/>'; bottom=e+h*0.09+2*dr
    return out,bottom
def svg(w,h,body,bg=None):
    b=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}{body}</svg>'
def save(n,s): open(OUT+n+'.svg','w').write(s)
def poly(cx,cy,R,n,rot):
    return ' '.join(f'{cx+R*math.cos(rot+2*math.pi*i/n):.2f},{cy+R*math.sin(rot+2*math.pi*i/n):.2f}' for i in range(n))
H900=font(900,62); H800=font(800,75); M600=font(650,100); H800w=font(800,100)

# 1 STOP-tábla
def stop(n='1-stop', inv=False):
    S=600; c=S/2
    body=f'<polygon points="{poly(c,c,296,8,math.pi/8)}" fill="{WHITE}"/>'
    body+=f'<polygon points="{poly(c,c,282,8,math.pi/8)}" fill="{RED}"/>'
    body+=f'<polygon points="{poly(c,c,264,8,math.pi/8)}" fill="none" stroke="{WHITE}" stroke-width="5"/>'
    k,_=kurtos(c,76,146,WHITE,RED,steam=True,low=False)
    body+=k
    size=118; tw=adv(H900,'VIGYÁZAT!',size,1); sc=min(1,430/tw)
    body+=text(H900,'VIGYÁZAT!',c,400,size*sc,1,WHITE,'middle')
    body+=text(M600,'KÜRTŐSKALÁCS',c,460,30,7,WHITE,'middle')
    save(n,svg(S,S,body))
# 2 KRESZ figyelmeztető háromszög
def tri_icon(cx,top,size,border=RED):
    h=size*math.sqrt(3)/2; x0=cx-size/2; y0=top+h
    pts=f'{cx},{top} {cx+size/2},{y0} {cx-size/2},{y0}'
    sw=size*0.085
    out=f'<polygon points="{pts}" fill="{WHITE}" stroke="{border}" stroke-width="{sw:.1f}" stroke-linejoin="round"/>'
    k,_=kurtos(cx,top+h*0.27,h*0.40,INK,WHITE,steam=False,spit=True,dot=True,dotfill=INK)
    return out+k, y0+sw/2
def triangle(n='2-haromszog', inv=False):
    W,Hh=900,300
    ic,_=tri_icon(150,30,270)
    ink=WHITE if inv else INK
    body=ic+text(H900,'VIGYÁZAT!',318,168,128,1,ink)+text(M600,'KÜRTŐSKALÁCS',323,226,30,9.5,RED if not inv else WHITE)
    save(n,svg(W,Hh,body,bg=(INK if inv else None)))
def triangle_icon(n='2-haromszog-ikon'):
    ic,_=tri_icon(256,40,430); save(n,svg(512,512,ic))
# 3 Veszély-rombusz (forró!)
def diamond(n='3-rombusz'):
    W=600; c=W/2; cy=262; R=240
    pts=lambda r: f'{c},{cy-r} {c+r},{cy} {c},{cy+r} {c-r},{cy}'
    body=f'<polygon points="{pts(R)}" fill="{YEL}" stroke="{INK}" stroke-width="18" stroke-linejoin="round"/>'
    body+=f'<polygon points="{pts(R-34)}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    k,_=kurtos(c,112,170,INK,YEL,steam=True)
    body+=k
    body+=text(H900,'VIGYÁZAT, FORRÓ!',c,580,60,1,INK,'middle')
    body+=text(M600,'KÜRTŐSKALÁCS',c,628,26,8,INK,'middle')
    save(n,svg(W,650,body))
# 4 Kordon-tábla (a saját táblájuk továbbgondolva)
def barricade(n='4-kordon'):
    W,Hh=760,340; band=46
    pat=f'<defs><pattern id="st4" width="56" height="{band}" patternUnits="userSpaceOnUse" patternTransform="skewX(-40)"><rect width="28" height="{band}" fill="{RED}"/><rect x="28" width="28" height="{band}" fill="{WHITE}"/></pattern></defs>'
    body=pat+f'<rect x="0" y="0" width="{W}" height="{Hh}" rx="16" fill="{WHITE}" stroke="{INK}" stroke-width="6"/>'
    body+=f'<rect x="3" y="3" width="{W-6}" height="{band}" rx="13" fill="url(#st4)"/><rect x="3" y="{Hh-3-band}" width="{W-6}" height="{band}" rx="13" fill="url(#st4)"/>'
    body+=f'<rect x="3" y="{band-10}" width="{W-6}" height="10" fill="url(#st4)"/><rect x="3" y="{Hh-3-band}" width="{W-6}" height="10" fill="url(#st4)"/>'
    body+=f'<path d="M3,{band+3} H{W-3} M3,{Hh-3-band} H{W-3}" stroke="{INK}" stroke-width="4"/>'
    k,_=kurtos(104,band+20,138,RED,WHITE,steam=True,low=False)
    body+=k
    body+=text(H900,'VIGYÁZAT!',188,212,134,1,RED)
    body+=text(M600,'KÜRTŐSKALÁCS',192,262,30,8,INK)
    save(n,svg(W,Hh,body))
# 5 Kör tábla / pecsét
def roundel(n='5-kor', inv=False):
    S=600; c=S/2
    body=f'<circle cx="{c}" cy="{c}" r="296" fill="{RED}"/><circle cx="{c}" cy="{c}" r="200" fill="{WHITE}"/>'
    body+=f'<circle cx="{c}" cy="{c}" r="284" fill="none" stroke="{WHITE}" stroke-width="4"/>'
    body+=arc_text(H900,'VIGYÁZAT!',c,c,226,62,0,4,WHITE)
    body+=arc_text(M600,'KÜRTŐSKALÁCS',c,c,264,32,180,7,WHITE,bottom=True)
    for a in (-90,90):
        x=c+248*math.sin(math.radians(a)); y=c-248*math.cos(math.radians(a))
        body+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{WHITE}"/>'
    k,_=kurtos(c,128,200,INK,WHITE,steam=True,sugar=False)
    body+=k
    save(n,svg(S,S,body))
for f in os.listdir(OUT):
    if f.endswith(('.svg','.png')): os.remove(OUT+f)
stop(); triangle(); triangle('2-haromszog-sotet',inv=True); triangle_icon(); diamond(); barricade(); roundel()
print(sorted(os.listdir(OUT)))
