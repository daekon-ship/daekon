exec(open('/home/claude/scripts/logo5.py').read().split('# 1 Embléma')[0])
G='/home/claude/google/fonts/ofl/'
def F(p): return TTFont(G+p)
PAY=F('paytoneone/PaytoneOne-Regular.ttf'); ANT=F('anton/Anton-Regular.ttf'); BEV=F('bevan/Bevan-Regular.ttf')
ABR=F('abrilfatface/AbrilFatface-Regular.ttf'); RAC=F('racingsansone/RacingSansOne-Regular.ttf'); HOLT=F('holtwoodonesc/HoltwoodOneSC-Regular.ttf')
SIG=F('sigmar/Sigmar-Regular.ttf'); RIG=F('righteous/Righteous-Regular.ttf'); CAL=F('calistoga/Calistoga-Regular.ttf')
RUB=instancer.instantiateVariableFont(F('rubik/Rubik[wght].ttf'),{'wght':800})
COS=math.cos(math.pi/8); CR='#F6EBD8'; GOLD='#E6A245'
def mark(cx,cy,R,uid,inner=True,steam=WHITE,bg=RED,kl=WHITE,scale=1.0,outline=WHITE,tilt=-12):
    b=octa(cx,cy,R,bg)
    Rk=R*0.88
    if inner: b+=keyline(cx,cy,Rk,kl,max(2,R*0.022))
    h=R*1.08*scale; tot=h*(1.29 if steam else 1)
    k,_=kurtos_flat(cx,cy-tot/2+R*0.02,h,tilt=tilt,uid=uid,steam=steam,outline=outline); b+=k
    return b
def arc(f,t,cx,cy,R,size,deg,tr=0,fill=WHITE,bottom=False):
    gs=f.getGlyphSet(); cm=f.getBestCmap(); s=size/f['head'].unitsPerEm
    tot=adv(f,t,size,tr); pen=SVGPathPen(gs); pos=-tot/2
    for ch in t:
        g=cm[ord(ch)]; a=gs[g].width*s; t_=(pos+a/2)/R
        th=math.radians(deg)+(t_ if not bottom else -t_); rot=th if not bottom else th-math.pi
        co,si=math.cos(rot),math.sin(rot); tx=cx+R*math.sin(th); ty=cy-R*math.cos(th)
        gs[g].draw(TransformPen(pen,(co*s,si*s,si*s,-co*s,tx-co*a/2,ty-si*a/2))); pos+=a+tr
    return f'<path d="{pen.getCommands()}" fill="{fill}"/>'
L={}
# 01 Paytone – klasszikus embléma
def l01():
    W=560;c=280;cy=210;R=196
    b=mark(c,cy,R,'01')
    b+=text(PAY,'Vigyázat!',c,cy+R+104,fitsize(PAY,'Vigyázat!',480,100),0,INK,'middle')
    b+=text(BRI,'KÜRTŐSKALÁCS · ALBERTIRSA',c,cy+R+150,23,5.5,RED,'middle')
    return svg(W,cy+R+180,b)
# 02 Anton – fekvő, keskeny felirat
def l02():
    Hh=300;cy=150;R=138;cx=R+6
    b=mark(cx,cy,R,'02')
    x=cx+R+34
    b+=text(ANT,'VIGYÁZAT!',x,cy+42,150,1,INK)
    b+=f'<rect x="{x+2}" y="{cy+64}" width="{adv(ANT,"VIGYÁZAT!",150,1)-4:.0f}" height="34" fill="{RED}"/>'
    b+=text(BRI,'KÜRTŐSKALÁCS · ALBERTIRSA',x+adv(ANT,"VIGYÁZAT!",150,1)/2,cy+89,20,6,WHITE,'middle')
    return svg(int(x+adv(ANT,'VIGYÁZAT!',150,1)+16),Hh,b)
# 03 Bevan – vintage krém szalaggal
def l03():
    S=620;c=310;R=280
    b=octa(c,c,R,RED)+octa(c,c,R-16,CR)+keyline(c,c,R-30,RED,3)
    h=196; k,_=kurtos_flat(c,70,h,tilt=-10,uid='03',steam=INK,outline=INK); b+=k
    ry=336; b+=f'<path d="M40,{ry} H580 L556,{ry+48} L580,{ry+96} H40 L64,{ry+48}Z" fill="{RED}"/><path d="M40,{ry+96} l28,18 v-18z M580,{ry+96} l-28,18 v-18z" fill="#8E0D12"/>'
    b+=text(BEV,'Vigyázat!',c,ry+72,fitsize(BEV,'Vigyázat!',430,64),0,CR,'middle')
    b+=text(BRI,'KÜRTŐSKALÁCS',c,ry+140,24,8,RED,'middle')
    b+=text(BRI,'ALBERTIRSA',c,ry+170,17,7,INK,'middle')
    return svg(S,S,b)
# 04 Abril – elegáns, vékony keret
def l04():
    W=560;c=280;cy=200;R=170
    b=f'<polygon points="{poly(c,cy,R+14)}" fill="none" stroke="{RED}" stroke-width="3" stroke-linejoin="round"/>'+mark(c,cy,R,'04',inner=False)
    b+=text(ABR,'Vigyázat!',c,cy+R+112,fitsize(ABR,'Vigyázat!',470,104),0,RED,'middle')
    b+=f'<rect x="{c-150}" y="{cy+R+136}" width="300" height="1.5" fill="{INK}"/>'
    b+=text(BRI,'KÉZMŰVES KÜRTŐSKALÁCS',c,cy+R+170,20,6,INK,'middle')
    return svg(W,cy+R+196,b)
# 05 Racing – dőlt, lendületes, sebességcsíkok
def l05():
    W=880;Hh=300;cy=150;R=128;cx=R+30
    b=''.join(f'<rect x="{cx-R-30-i*6}" y="{cy-40+i*30}" width="{60+i*14}" height="12" rx="6" fill="{RED}" opacity="{.9-i*.2}"/>' for i in range(3))
    b+=f'<g transform="skewX(-8) translate({cy*0.14:.0f} 0)">'+mark(cx+20,cy,R,'05')+'</g>'
    x=cx+R+60
    b+=text(RAC,'Vigyázat,',x,cy-6,104,0,INK)
    b+=text(RAC,'forró!',x+40,cy+92,104,0,RED)
    return svg(W,Hh,b)
# 06 Holtwood – kerek pecsét, körbefutó felirat
def l06():
    S=600;c=300
    b=f'<circle cx="{c}" cy="{c}" r="294" fill="{INK}"/><circle cx="{c}" cy="{c}" r="282" fill="none" stroke="{CR}" stroke-width="3"/><circle cx="{c}" cy="{c}" r="198" fill="none" stroke="{CR}" stroke-width="3"/>'
    b+=arc(HOLT,'VIGYÁZAT!',c,c,236,44,0,6,CR)
    b+=arc(HOLT,'KÜRTŐSKALÁCS',c,c,226,34,180,4,CR,bottom=True)
    for a in (-90,90): b+=f'<polygon points="{poly(c+240*math.sin(math.radians(a)),c,11)}" fill="{RED}"/>'
    b+=mark(c,c,176,'06')
    return svg(S,S,b)
# 07 Sigmar – kivágott matrica fehér körvonallal
def l07():
    W=640;Hh=600;c=320
    body=mark(c,220,190,'07',)
    t=text(SIG,'Vigyázat!',c,498,fitsize(SIG,'Vigyázat!',520,96),0,RED,'middle')
    b=f'<g filter="url(#o7)">{body}{t}</g>'
    defs=f'<defs><filter id="o7" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="14" result="d"/><feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="w"/><feMorphology in="SourceAlpha" operator="dilate" radius="17" result="d2"/><feFlood flood-color="#000" flood-opacity=".18"/><feComposite in2="d2" operator="in" result="s"/><feOffset in="s" dx="4" dy="8" result="so"/><feMerge><feMergeNode in="so"/><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
    return svg(W,Hh,defs+b,bg='#EDE7DE')
# 08 Righteous – éjszakai, neon tábla
def l08():
    W=600;Hh=620;c=300;cy=230;R=190
    defs=f'<defs><filter id="g8" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
    b=defs+f'<polygon points="{poly(c,cy,R)}" fill="none" stroke="#FF3B3F" stroke-width="9" stroke-linejoin="round" filter="url(#g8)"/>'
    k,_=kurtos_flat(c,cy-R*0.66,R*1.06,tilt=-12,uid='08',steam='#FFE3B8'); b+=k
    b+=f'<g filter="url(#g8)">'+text(RIG,'Vigyázat!',c,cy+R+120,fitsize(RIG,'Vigyázat!',470,92),0,'#FF5A5E','middle')+'</g>'
    b+=text(BRI,'KÜRTŐSKALÁCS · ALBERTIRSA',c,cy+R+170,21,6,'#FFE3B8','middle')
    return svg(W,Hh,b,bg='#15100E')
# 09 Calistoga – fekvő tábla, mint a sajátjuk
def l09():
    W=900;Hh=320
    b=f'<rect x="4" y="4" width="{W-8}" height="{Hh-8}" rx="18" fill="{RED}"/><rect x="22" y="40" width="{W-44}" height="{Hh-80}" fill="{WHITE}"/>'
    b+=mark(160,Hh/2,112,'09')
    b+=text(CAL,'Vigyázat!',300,176,112,0,RED)
    b+=text(BRI,'KÜRTŐSKALÁCS',304,232,30,7,INK)
    b+=f'<path d="M760,226 h-96 M664,226 l16,-11 M664,226 l16,11" stroke="{RED}" stroke-width="7" stroke-linecap="round" fill="none"/>'
    return svg(W,Hh,b)
# 10 Rubik – modern, a tábla az „Á” ékezete helyett
def l10():
    W=860;Hh=330;base=232;size=160
    t1='VIGY'; t2='ZAT!'
    w1=adv(RUB,t1,size,-2); wa=adv(RUB,'A',size); w2=adv(RUB,t2,size,-2); x0=30
    b=text(RUB,t1,x0,base,size,-2,INK)+text(RUB,'A',x0+w1-2,base,size,0,INK)+text(RUB,t2,x0+w1+wa-4,base,size,-2,INK)
    ch=capH(RUB,size); ax=x0+w1-2+wa/2
    b+=mark(ax,base-ch-58,52,'10',inner=True,steam=None,scale=1.25,tilt=-14)
    b+=text(BRI,'KÜRTŐSKALÁCS · ALBERTIRSA',x0+4,base+60,27,8.5,RED)
    return svg(int(x0+w1+wa+w2+30),Hh,b)
for f in os.listdir(OUT):
    if f.endswith(('.svg','.png')): os.remove(OUT+f)
names={'01':'paytone-embléma','02':'anton-fekvo','03':'bevan-szalag','04':'abril-elegans','05':'racing-forro','06':'holtwood-pecset','07':'sigmar-matrica','08':'neon-ejszaka','09':'calistoga-tabla','10':'rubik-ekezet'}
fn={'01':l01,'02':l02,'03':l03,'04':l04,'05':l05,'06':l06,'07':l07,'08':l08,'09':l09,'10':l10}
import unicodedata
for k,f in fn.items():
    slug=unicodedata.normalize('NFKD',names[k]).encode('ascii','ignore').decode()
    save(f'{k}-{slug}',f())
# icon
S=512; save('ikon',svg(S,S,mark(256,256,252,'ik')))
print(sorted(x for x in os.listdir(OUT) if x.endswith('.svg')))
