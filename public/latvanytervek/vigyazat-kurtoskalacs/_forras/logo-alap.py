import sys, os, math
sys.path.insert(0,'/home/claude/scripts')
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.varLib import instancer
from kflat import kurtos_flat
D='/home/claude/daekon/public/latvanytervek/vigyazat-kurtoskalacs/'; OUT=D+'logo/'; S_=D+'_forras/'
DELA=TTFont(S_+'DelaGothicOne-Regular.ttf'); RAM=TTFont(S_+'RammettoOne-Regular.ttf')
BRI=instancer.instantiateVariableFont(TTFont(S_+'BricolageGrotesque[opsz,wdth,wght].ttf'),{'wght':700,'wdth':100,'opsz':14})
RED='#D0141B'; INK='#17120F'; WHITE='#FFFFFF'; CREAM='#F6EBD8'
def adv(f,t,size,tr=0):
    gs=f.getGlyphSet(); cm=f.getBestCmap(); s=size/f['head'].unitsPerEm
    return sum(gs[cm[ord(c)]].width*s+tr for c in t)-tr
def text(f,t,x,y,size,tr=0,fill=INK,anchor='start'):
    gs=f.getGlyphSet(); cm=f.getBestCmap(); s=size/f['head'].unitsPerEm
    if anchor=='middle': x-=adv(f,t,size,tr)/2
    pen=SVGPathPen(gs); cx=x
    for c in t:
        g=cm[ord(c)]; gs[g].draw(TransformPen(pen,(s,0,0,-s,cx,y))); cx+=gs[g].width*s+tr
    return f'<path d="{pen.getCommands()}" fill="{fill}"/>'
def capH(f,size): return size*f['OS/2'].sCapHeight/f['head'].unitsPerEm
def poly(cx,cy,R,n=8,rot=math.pi/8): return ' '.join(f'{cx+R*math.cos(rot+2*math.pi*i/n):.2f},{cy+R*math.sin(rot+2*math.pi*i/n):.2f}' for i in range(n))
def octa(cx,cy,R,fill,rd=0.06):
    r=R*rd; return f'<polygon points="{poly(cx,cy,R-r/2)}" fill="{fill}" stroke="{fill}" stroke-width="{r:.1f}" stroke-linejoin="round"/>'
def keyline(cx,cy,R,col,w): return f'<polygon points="{poly(cx,cy,R)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>'
def svg(w,h,b,bg=None,vb=None):
    bgr=f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb or f"0 0 {w} {h}"}" width="{w}" height="{h}">{bgr}{b}</svg>'
def save(n,s): open(OUT+n+'.svg','w').write(s)
def fitsize(f,t,maxw,size,tr=0): return size*min(1,maxw/adv(f,t,size,tr))

# 1 Embléma: tábla + alá írt név
def emblema(n='1-emblema',inv=False):
    W=560;c=W/2;cy=220;R=200
    ink=WHITE if inv else INK
    b=octa(c,cy,R,RED)+keyline(c,cy,R*0.9,WHITE,5)
    k,_=kurtos_flat(c,cy-178,236,uid='e'+str(inv),steam=WHITE,outline=WHITE); b+=k
    sz=fitsize(DELA,'Vigyázat!',470,96); b+=text(DELA,'Vigyázat!',c,cy+R+110,sz,0,ink,'middle')
    b+=text(BRI,'KÜRTŐSKALÁCS · ALBERTIRSA',c,cy+R+160,24,5.5,RED if not inv else '#F3B7B4','middle')
    save(n,svg(W,cy+R+190,b,bg=(INK if inv else None)))
# 2 Felkiáltójel: a ! szára a kürtős, a pontja egy kis STOP-tábla
def felkialto(n='2-felkialtojel',inv=False):
    size=150; t='VIGYÁZAT'; tw=adv(DELA,t,size,2); ch=capH(DELA,size)
    base=230; x0=40
    ink=WHITE if inv else INK
    b=text(DELA,t,x0,base,size,2,ink)
    dot=ch*0.27; gap=ch*0.08; kh=ch*0.98
    kx=x0+tw+kh*0.36
    k,kb=kurtos_flat(kx,base-dot-gap-kh-kh*0.29,kh,tilt=-6,uid='f'+str(inv),steam=(INK if not inv else WHITE),ratio=0.52); b+=k
    b+=octa(kx,base-dot/2,dot/2,RED,0.08)
    b+=text(BRI,'KÜRTŐSKALÁCS · ALBERTIRSA',x0+6,base+62,30,7,RED if not inv else '#F3B7B4')
    W=int(kx+kh*0.40+40)
    save(n,svg(W,base+100,b,bg=(INK if inv else None)))
# 3 STOP-tábla, profin
def tabla(n='3-tabla'):
    S=600;c=300;R=294
    b=octa(c,c,R,WHITE)+octa(c,c,R-12,RED)+keyline(c,c,R-34,WHITE,5)
    k,_=kurtos_flat(c,58,200,tilt=-12,uid='t',steam=WHITE,outline=WHITE); b+=k
    sz=fitsize(DELA,'VIGYÁZAT!',390,92,1); b+=text(DELA,'VIGYÁZAT!',c,404,sz,1,WHITE,'middle')
    b+=text(BRI,'KÜRTŐSKALÁCS',c,454,27,8,WHITE,'middle')
    save(n,svg(S,S,b))
# 4 Retró matrica
def retro(n='4-retro'):
    S=620;c=310;R=286
    b=f'<g transform="rotate(-6 {c} {c})">'
    b+=f'<g transform="translate(10 12)">{octa(c,c,R,INK)}</g>'
    b+=octa(c,c,R,RED)+octa(c,c,R-20,CREAM)+keyline(c,c,R-36,INK,3)
    k,_=kurtos_flat(c,74,190,tilt=-12,uid='r',steam=INK,outline=INK); b+=k
    sz=fitsize(RAM,'Vigyázat!',330,78); b+=text(RAM,'Vigyázat!',c,398,sz,0,RED,'middle')
    b+=text(BRI,'FORRÓ KÜRTŐSKALÁCS',c,440,20,5,INK,'middle')
    b+='</g>'
    save(n,svg(S,S,b))
# 5 Monogram: V! a táblában + név mellette
def monogram(n='5-monogram',inv=False):
    H=300;cy=150;R=138;cx=R+10
    b=octa(cx,cy,R,RED)+keyline(cx,cy,R*0.88,WHITE,3.5)
    vs=150; vw=adv(DELA,'V',vs); ch=capH(DELA,vs)
    gx=cx-(vw+40)/2-4; base=cy+ch/2
    b+=text(DELA,'V',gx,base,vs,0,WHITE)
    kh=ch*0.80; kx=gx+vw+16
    k,_=kurtos_flat(kx,base-ch*1.02,kh,tilt=-8,uid='m'+str(inv),steam=None,outline=WHITE); b+=k
    b+=f'<circle cx="{kx:.1f}" cy="{base-ch*0.07:.1f}" r="{ch*0.07:.1f}" fill="{WHITE}"/>'
    x=cx+R+44; ink=WHITE if inv else INK
    b+=text(DELA,'Vigyázat!',x,cy+18,104,0,ink)
    b+=text(BRI,'KÜRTŐSKALÁCS · ALBERTIRSA',x+4,cy+72,26,6,RED if not inv else '#F3B7B4')
    W=int(x+max(adv(DELA,'Vigyázat!',104),adv(BRI,'KÜRTŐSKALÁCS · ALBERTIRSA',26,6))+30)
    save(n,svg(W,H,b,bg=(INK if inv else None)))
    return gx,vw,base,ch,kh,kx
def ikon(n='ikon'):
    S=512;c=256
    b=octa(c,c,252,RED)+keyline(c,c,224,WHITE,6)
    k,_=kurtos_flat(c,56,300,tilt=-12,uid='i',steam=WHITE,outline=WHITE); b+=k
    save(n,svg(S,S,b))
for f in os.listdir(OUT):
    if f.endswith(('.svg','.png')): os.remove(OUT+f)
emblema(); emblema('1-emblema-sotet',True); felkialto(); felkialto('2-felkialtojel-sotet',True); tabla(); retro(); monogram(); monogram('5-monogram-sotet',True); ikon()
print(sorted(x for x in os.listdir(OUT) if x.endswith('.svg')))
