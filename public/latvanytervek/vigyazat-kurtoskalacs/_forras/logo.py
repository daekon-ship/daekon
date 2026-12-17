exec(open('/home/claude/scripts/logo7.py').read().split('L={}')[0])
from k3 import kurtos3
def inside(pts,c,cy,Rk,margin):
    a=Rk*math.cos(math.pi/8)-margin
    return all(abs(x-c)<=a and abs(y-cy)<=a and (abs(x-c)+abs(y-cy))/math.sqrt(2)<=a for x,y in pts)
def kpts(cx,top,h,steam,tilt,strip=True):
    rt=h*0.205; rb=h*0.235; p=h*0.175
    y0=top+(h*0.26 if steam else 0); ty=y0+rt*0.3; by=y0+h-rb*0.3
    pts=[(cx-rb*1.12,by+rb*0.3),(cx+rb*1.12,by+rb*0.3),(cx-rt*1.05,ty-rt*0.3),(cx+rt*1.05,ty-rt*0.3),(cx-rb*1.12,by-p),(cx+rb*1.12,by-p)]
    if strip: pts+=[(cx+rt*1.75,ty-p*0.15),(cx+rt*1.2,ty-p*0.95),(cx+rt*1.5,ty+p*1.25),(cx+rt*0.8,ty-p*0.95)]
    mid=(ty+by)/2; t=math.radians(tilt)
    rp=[(cx+(x-cx)*math.cos(t)-(y-mid)*math.sin(t), mid+(x-cx)*math.sin(t)+(y-mid)*math.cos(t)) for x,y in pts]
    if steam: rp+=[(cx-rt*0.4,top),(cx+rt*0.35,top),(cx-rt*0.5,top+h*0.1),(cx+rt*0.45,top+h*0.1)]
    return rp
def fit(c,cy,Rk,ytop,ybot,steam,strip,tilt=-8,hmax=400,margin=14):
    h=hmax
    while h>40:
        pts=kpts(0,0,h,steam,tilt,strip)
        mnx=min(x for x,_ in pts); mxx=max(x for x,_ in pts); mny=min(y for _,y in pts); mxy=max(y for _,y in pts)
        cx=c-(mnx+mxx)/2; top=ytop-mny
        if mxy-mny<=ybot-ytop and inside([(x+cx,y+top) for x,y in pts],c,cy,Rk,margin): return cx,top,h
        h*=0.98
    raise Exception('nofit')
T_='VIGYÁZAT!'
def vcap(f,size):
    from fontTools.pens.boundsPen import BoundsPen
    gs=f.getGlyphSet(); bp=BoundsPen(gs); gs[f.getBestCmap()[ord('V')]].draw(bp)
    return bp.bounds[3]*size/f['head'].unitsPerEm
def v3(n,font=None,tsize=64,plate=CR,frame=RED,ribbon=RED,rtext=CR,ink=INK,sub=RED,steam=INK,ol=INK,bg=None,big=False,strip=True):
    S=620;c=310;R=280;Rk=R-30
    b=octa(c,c,R,frame)+octa(c,c,R-16,plate)+keyline(c,c,Rk,frame,3)
    ry=338
    st=None if big else steam
    ytop=c-Rk*math.cos(math.pi/8)+16
    cx,top,h=fit(c,c,Rk,ytop,ry-14,st,strip)
    k,_=kurtos3(cx,top,h,uid=n,tilt=-8,steam=st,outline=ol,strip=strip); b+=k
    b+=f'<path d="M40,{ry} H580 L556,{ry+48} L580,{ry+96} H40 L64,{ry+48}Z" fill="{ribbon}"/><path d="M40,{ry+96} l28,18 v-18z M580,{ry+96} l-28,18 v-18z" fill="#00000055"/>'
    TF=font or BEV; tr=3; sz=fitsize(TF,T_,420,tsize,tr); ch=vcap(TF,sz)
    if ch>50: sz*=50/ch; ch=50
    b+=text(TF,T_,c,ry+48+ch/2+4,sz,tr,rtext,'middle')
    b+=text(BRI,'KÜRTŐSKALÁCS',c,ry+140,24,8,sub,'middle')
    b+=text(BRI,'ALBERTIRSA',c,ry+170,17,7,ink,'middle')
    save(n,svg(S,S,b,bg=bg)); return h
for f in os.listdir(OUT):
    if f.endswith(('.svg','.png')): os.remove(OUT+f)
print(v3('3a-kretabla'))
print(v3('3b-nagy-kurtos',big=True))
print(v3('3c-piros',plate=RED,frame=INK,ribbon=CR,rtext=RED,ink=CR,sub=CR,steam=CR,ol=INK))
print(v3('3d-sotet',plate='#2A1C15',frame=RED,ribbon=RED,rtext=CR,ink=CR,sub='#F3B7B4',steam=CR,ol=None))
print(v3('3e-csik-nelkul',strip=False))
# ikon
S=512;c=256;R=252;Rk=226
b=octa(c,c,R,RED)+octa(c,c,R-14,CR)+keyline(c,c,Rk,RED,3)
Rk2=R-14
cx,top,h=fit(c,c,Rk2,c-Rk2*math.cos(math.pi/8)+18,c+Rk2*math.cos(math.pi/8)-18,None,True,margin=16)
k,_=kurtos3(cx,top,h,uid='ik',tilt=-8,outline=INK); b+=k
save('ikon',svg(S,S,b))
# fekvő fejléc változat
W=900;Hh=300;cy=150;R=140;cx0=R+6;Rk=R-14
b=octa(cx0,cy,R,RED)+octa(cx0,cy,R-8,CR)+keyline(cx0,cy,Rk,RED,2.5)
R2=R-8
fx,ft,fh=fit(cx0,cy,R2,cy-R2*math.cos(math.pi/8)+14,cy+R2*math.cos(math.pi/8)-14,None,True,margin=12)
k,_=kurtos3(fx,ft,fh,uid='fk',tilt=-8,outline=INK); b+=k
x=cx0+R+36
b+=text(BEV,T_,x,cy+22,96,0,RED)
b+=text(BRI,'KÜRTŐSKALÁCS · ALBERTIRSA',x+4,cy+74,25,6,INK)
save('3-fekvo',svg(int(x+max(adv(BEV,T_,96),adv(BRI,'KÜRTŐSKALÁCS · ALBERTIRSA',25,6))+20),Hh,b))
print(sorted(x for x in os.listdir(OUT) if x.endswith('.svg')))
