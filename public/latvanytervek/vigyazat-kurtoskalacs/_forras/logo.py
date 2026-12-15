import sys, os, math
sys.path.insert(0,'/home/claude/scripts')
exec(open('/home/claude/scripts/logo3.py').read().split('# 1 STOP-tábla')[0])   # helpers, fonts, colours
from kicon import kurtos_food
H=font(900,62); SUB=font(700,100)
GREY='#8E8A86'
def octa(c,cy,R,fill,round_=10):
    return f'<polygon points="{poly(c,cy,R-round_/2,8,math.pi/8)}" fill="{fill}" stroke="{fill}" stroke-width="{round_}" stroke-linejoin="round"/>'
def fit(txt,f,maxw,size,track=0):
    w=adv(f,txt,size,track); return size*min(1,maxw/w)
def cap(size): return size*0.72
# A) klasszikus
def A(n='stop-1-klasszikus'):
    S=600;c=300
    b=octa(c,c,298,WHITE)+octa(c,c,284,RED)+f'<polygon points="{poly(c,c,262,8,math.pi/8)}" fill="none" stroke="{WHITE}" stroke-width="6" stroke-linejoin="round"/>'
    k,_=kurtos_food(c,50,172,tilt=-10,steam=WHITE,uid='A'); b+=k
    sz=fit('VIGYÁZAT!',H,372,124,1); b+=text(H,'VIGYÁZAT!',c,392,sz,1,WHITE,'middle')
    b+=text(SUB,'KÜRTŐSKALÁCS',c,440,26,7,WHITE,'middle')
    save(n,svg(S,S,b))
# B) a kürtős a felkiáltójel
def B(n='stop-2-felkialtojel'):
    S=600;c=300
    b=octa(c,c,298,WHITE)+octa(c,c,284,RED)+f'<polygon points="{poly(c,c,262,8,math.pi/8)}" fill="none" stroke="{WHITE}" stroke-width="6" stroke-linejoin="round"/>'
    size=112; base=332; ch=cap(size); kh=ch*1.32
    tw=adv(H,'VIGYÁZAT',size,1); kw=kh*0.44*1.12
    total=tw+16+kw; sc=min(1,390/total); size*=sc; tw*=sc; kw*=sc; ch*=sc; kh*=sc
    x0=c-(tw+16*sc+kw)/2
    b+=text(H,'VIGYÁZAT',x0,base,size,1,WHITE)
    kx=x0+tw+16*sc+kw/2; dr=kh*0.13; gap=kh*0.08
    ttop=base-2*dr-gap-kh
    k,_=kurtos_food(kx,ttop-kh*0.28,kh,steam=WHITE,sleeve=False,uid='B'); b+=k
    b+=f'<circle cx="{kx:.1f}" cy="{base-dr:.1f}" r="{dr:.1f}" fill="{WHITE}"/>'
    b+=text(SUB,'KÜRTŐSKALÁCS',c,base+58,26,7,WHITE,'middle')
    save(n,svg(S,S,b))
# C) tábla oszlopon, kiegészítő táblával
def C_(n='stop-3-oszlopon'):
    W,Hh=600,900;c=300;cy=286;R=276
    b=f'<rect x="{c-13}" y="{cy}" width="26" height="{Hh-cy-10}" rx="4" fill="{GREY}"/><rect x="{c-13}" y="{cy}" width="9" height="{Hh-cy-10}" fill="#fff" opacity=".25"/>'
    b+=octa(c,cy,R,WHITE)+octa(c,cy,R-12,RED)+f'<polygon points="{poly(c,cy,R-28,8,math.pi/8)}" fill="none" stroke="{WHITE}" stroke-width="5" stroke-linejoin="round"/>'
    k,_=kurtos_food(c,cy-226,160,tilt=-10,steam=WHITE,uid='C'); b+=k
    sz=fit('VIGYÁZAT!',H,330,110,1); b+=text(H,'VIGYÁZAT!',c,cy+120,sz,1,WHITE,'middle')
    py=cy+R+36; pw=420; ph=150
    b+=f'<rect x="{c-pw/2}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="{WHITE}" stroke="{INK}" stroke-width="7"/>'
    b+=text(H,'KÜRTŐSKALÁCS',c,py+78,fit('KÜRTŐSKALÁCS',H,340,58,1),1,INK,'middle')
    b+=text(SUB,'KEDDENKÉNT A PIACON',c,py+120,22,5,RED,'middle')
    save(n,svg(W,Hh,b))
# D) kitörő kürtős (kilóg a tábla tetején)
def D_(n='stop-4-kitoro'):
    W,Hh=600,680;c=300;cy=370;R=292
    b=octa(c,cy,R,WHITE)+octa(c,cy,R-14,RED)+f'<polygon points="{poly(c,cy,R-34,8,math.pi/8)}" fill="none" stroke="{WHITE}" stroke-width="6" stroke-linejoin="round"/>'
    k,_=kurtos_food(c+6,8,250,tilt=-12,steam=INK,uid='D'); b+=k
    sz=fit('VIGYÁZAT!',H,370,116,1); b+=text(H,'VIGYÁZAT!',c,cy+126,sz,1,WHITE,'middle')
    b+=text(SUB,'KÜRTŐSKALÁCS',c,cy+170,24,6.5,WHITE,'middle')
    save(n,svg(W,Hh,b))
# E) fehér tábla piros kerettel
def E_(n='stop-5-feher'):
    S=600;c=300
    b=octa(c,c,298,RED)+octa(c,c,262,WHITE)+f'<polygon points="{poly(c,c,248,8,math.pi/8)}" fill="none" stroke="{RED}" stroke-width="4" stroke-linejoin="round"/>'
    k,_=kurtos_food(c,62,166,tilt=-10,steam=INK,uid='E'); b+=k
    sz=fit('VIGYÁZAT!',H,360,120,1); b+=text(H,'VIGYÁZAT!',c,392,sz,1,RED,'middle')
    b+=text(SUB,'KÜRTŐSKALÁCS',c,438,25,7,INK,'middle')
    save(n,svg(S,S,b))
# fejléc-változat + ikon
def ikon(n='stop-ikon'):
    S=512;c=256
    b=octa(c,c,254,WHITE)+octa(c,c,242,RED)+f'<polygon points="{poly(c,c,224,8,math.pi/8)}" fill="none" stroke="{WHITE}" stroke-width="5" stroke-linejoin="round"/>'
    k,_=kurtos_food(c,62,250,tilt=-10,steam=WHITE,uid='I'); b+=k
    save(n,svg(S,S,b))
def fejlec(n='stop-fejlec',inv=False):
    W,Hh=980,260;cy=130;R=124
    b=octa(R+4,cy,R,WHITE)+octa(R+4,cy,R-7,RED)+f'<polygon points="{poly(R+4,cy,R-17,8,math.pi/8)}" fill="none" stroke="{WHITE}" stroke-width="3" stroke-linejoin="round"/>'
    k,_=kurtos_food(R+4,cy-104,124,tilt=-10,steam=WHITE,uid='F'+str(inv)); b+=k
    x=R*2+44
    b+=text(H,'VIGYÁZAT!',x,cy+30,150,1,RED if not inv else WHITE)
    b+=text(SUB,'KÜRTŐSKALÁCS · ALBERTIRSA',x+4,cy+86,30,7.5,INK if not inv else '#E9E4DE')
    tw=x+max(adv(H,'VIGYÁZAT!',150,1),adv(SUB,'KÜRTŐSKALÁCS · ALBERTIRSA',30,7.5)+4)+14
    save(n,svg(int(tw),Hh,b,bg=(INK if inv else None)))
for f in os.listdir(OUT):
    if f.endswith(('.svg','.png')): os.remove(OUT+f)
A();B();C_();D_();E_();ikon();fejlec();fejlec('stop-fejlec-sotet',True)
print(sorted(f for f in os.listdir(OUT) if f.endswith('.svg')))
