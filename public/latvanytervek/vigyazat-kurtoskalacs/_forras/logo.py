from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.varLib import instancer
import os, math, sys
sys.path.insert(0,'/home/claude/scripts')
from kicon import kurtos_food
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
def kurtos(cx,top,h,fill=INK,gap=WHITE,steam=True,spit=False,dot=False,dotfill=None,sugar=False,low=True,tilt=0):
    """flat pictogram: HOLLOW kürtőskalács tube (no spit), helical dough ribbon, open top. top=topmost y, h=tube height"""
    uid[0]+=1; u=f'k{uid[0]}'
    w=h*0.50; rx=w/2; ry=rx*0.36; out=''; y0=top
    if steam:
        sh=h*0.30; sw=h*0.04
        for dx,k in ((-rx*0.45,0.85),(0,1.0),(rx*0.45,0.85)):
            x=cx+dx; yb=y0+sh; hh=sh*k
            out+=(f'<path d="M{x:.1f},{yb:.1f} C{x-h*.08:.1f},{yb-hh*.25:.1f} {x+h*.08:.1f},{yb-hh*.45:.1f} {x:.1f},{yb-hh*.65:.1f} '
                  f'S{x+h*.04:.1f},{yb-hh*.92:.1f} {x+h*.01:.1f},{yb-hh:.1f}" fill="none" stroke="{fill}" stroke-width="{sw:.1f}" stroke-linecap="round"/>')
        y0+=sh+h*0.05
    ty=y0+ry; by=y0+h-ry   # centres of top and bottom ellipses
    body=(f'M{cx-rx:.1f},{ty:.1f} A{rx:.1f},{ry:.1f} 0 0 1 {cx+rx:.1f},{ty:.1f} L{cx+rx:.1f},{by:.1f} '
          f'A{rx:.1f},{ry:.1f} 0 0 1 {cx-rx:.1f},{by:.1f} Z')
    # helical seams: each turn crosses the front face sloping up to the right, curved like the cylinder
    n=4; L=by-ty; pitch=L/n; gw=max(1.4,h*0.045); seams=''
    for i in range(-1,n+2):
        yl=ty+pitch*(i+0.5)+pitch*0.30; yr=yl-pitch*0.60
        seams+=(f'<path d="M{cx-rx-2:.1f},{yl:.1f} C{cx-rx*0.55:.1f},{yl+ry*1.15:.1f} {cx+rx*0.55:.1f},{yr+ry*1.15:.1f} {cx+rx+2:.1f},{yr:.1f}" '
                f'fill="none" stroke="{gap}" stroke-width="{gw:.1f}"/>')
    notches=''
    for i in range(-1,n+2):
        yl=ty+pitch*(i+0.5)+pitch*0.30; yr=yl-pitch*0.60
        for x,y in ((cx-rx,yl),(cx+rx,yr)):
            if ty+ry*0.6 < y < by+ry*0.4: notches+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{gw*1.35:.1f}" fill="{gap}"/>'
    out+=f'<defs><clipPath id="{u}"><path d="{body}"/></clipPath></defs><g>'
    out+=f'<path d="{body}" fill="{fill}"/><g clip-path="url(#{u})">{seams}</g>{notches}'
    # open top: rim (gap colour) + dark hole -> reads as a tube
    rim=max(1.6,h*0.055)
    out+=f'<ellipse cx="{cx:.1f}" cy="{ty:.1f}" rx="{rx-gw*0.4:.1f}" ry="{ry-gw*0.25:.1f}" fill="{gap}"/>'
    out+=f'<ellipse cx="{cx:.1f}" cy="{ty+ry*0.08:.1f}" rx="{rx-gw*0.4-rim:.1f}" ry="{ry-gw*0.25-rim*0.55:.1f}" fill="{fill}"/>'
    out+='</g>'
    if tilt: out=out.replace('<g>',f'<g transform="rotate({tilt} {cx:.1f} {(ty+by)/2:.1f})">',1)
    bottom=by+ry
    if dot:
        dr=rx*0.55; out+=f'<circle cx="{cx:.1f}" cy="{bottom+h*0.10+dr:.1f}" r="{dr:.1f}" fill="{dotfill or fill}"/>'; bottom+=h*0.10+2*dr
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
    k,_=kurtos_food(c,58,180,tilt=-10,steam=WHITE,uid='st')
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
    k,_=kurtos_food(cx,top+h*0.30,h*0.40,steam=None,sleeve=False,uid=f'tr{int(size)}',dot=INK)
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
    k,_=kurtos_food(c,80,196,tilt=-10,steam=INK,uid='rb')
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
    k,_=kurtos_food(104,band+14,150,tilt=-10,steam=INK,uid='ko')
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
    k,_=kurtos_food(c,104,236,tilt=-10,steam=INK,uid='kr')
    body+=k
    save(n,svg(S,S,body))
for f in os.listdir(OUT):
    if f.endswith(('.svg','.png')): os.remove(OUT+f)
stop(); triangle(); triangle('2-haromszog-sotet',inv=True); triangle_icon(); diamond(); barricade(); roundel()
print(sorted(os.listdir(OUT)))
