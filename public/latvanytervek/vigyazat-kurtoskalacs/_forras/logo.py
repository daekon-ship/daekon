exec(open('/home/claude/scripts/logo5.py').read().split('# 1 Embléma')[0])
COS=math.cos(math.pi/8)
def inner_top(cy,R): return cy-R*COS
def centered(mid,h,steam):
    tot=h*(1.29 if steam else 1.0)+h*0.42*0.30*0.4
    return mid-tot/2
def place(cy,Rk,h,margin):
    # top param so that steam top sits `margin` below the keyline's flat top
    return inner_top(cy,Rk)+margin
# 1A embléma – gőz a kereten belül
def e1(n='1a-emblema',inv=False,steam=True):
    W=560;c=W/2;cy=222;R=202;Rk=R*0.9
    ink=WHITE if inv else INK
    b=octa(c,cy,R,RED)+keyline(c,cy,Rk,WHITE,5)
    h=226 if steam else 270
    top=centered(cy+4,h,steam)
    k,bot=kurtos_flat(c,top,h,tilt=-12,uid=n,steam=(WHITE if steam else None),outline=WHITE); b+=k
    sz=fitsize(DELA,'Vigyázat!',470,96); b+=text(DELA,'Vigyázat!',c,cy+R+110,sz,0,ink,'middle')
    b+=text(BRI,'KÜRTŐSKALÁCS · ALBERTIRSA',c,cy+R+160,24,5.5,RED if not inv else '#F3B7B4','middle')
    save(n,svg(W,cy+R+190,b,bg=(INK if inv else None)))
    return top,bot,cy+Rk*COS
# 1C embléma vízszintesen (fejléc)
def e1h(n='1c-emblema-fekvo',inv=False):
    Hh=300;cy=150;R=140;cx=R+8;Rk=R*0.9
    b=octa(cx,cy,R,RED)+keyline(cx,cy,Rk,WHITE,4)
    h=158; top=centered(cy+2,h,True)
    k,_=kurtos_flat(cx,top,h,tilt=-12,uid=n,steam=WHITE,outline=WHITE); b+=k
    x=cx+R+40; ink=WHITE if inv else INK
    b+=text(DELA,'Vigyázat!',x,cy+20,108,0,ink)
    b+=text(BRI,'KÜRTŐSKALÁCS · ALBERTIRSA',x+4,cy+74,26,6,RED if not inv else '#F3B7B4')
    W=int(x+max(adv(DELA,'Vigyázat!',108),adv(BRI,'KÜRTŐSKALÁCS · ALBERTIRSA',26,6))+24)
    save(n,svg(W,Hh,b,bg=(INK if inv else None)))
# 3A tábla – gőz a kereten belül
def t3(n='3a-tabla',white=False,steam=True):
    S=600;c=300;R=294;Rk=R-34
    if white:
        b=octa(c,c,R,RED)+octa(c,c,R-24,WHITE)+keyline(c,c,R-38,RED,4)
        fg=RED; st=INK; ol=None; Rk=R-38
    else:
        b=octa(c,c,R,WHITE)+octa(c,c,R-12,RED)+keyline(c,c,Rk,WHITE,5)
        fg=WHITE; st=WHITE; ol=WHITE
    h=196 if steam else 214
    base=414
    region_top=c-Rk*COS; region_bot=base-capH(DELA,90)
    top=centered((region_top+region_bot)/2,h,steam)
    k,bot=kurtos_flat(c,top,h,tilt=-12,uid=n,steam=(st if steam else None),outline=ol); b+=k
    sz=fitsize(DELA,'VIGYÁZAT!',370,90,1); b+=text(DELA,'VIGYÁZAT!',c,base,sz,1,fg,'middle')
    b+=text(BRI,'KÜRTŐSKALÁCS',c,base+50,26,8,(WHITE if not white else INK),'middle')
    save(n,svg(S,S,b))
    return top,bot,base
def ikon(n='ikon'):
    S=512;c=256;R=252;Rk=224
    b=octa(c,c,R,RED)+keyline(c,c,Rk,WHITE,6)
    h=280; top=centered(c+6,h,True)
    k,_=kurtos_flat(c,top,h,tilt=-12,uid='i',steam=WHITE,outline=WHITE); b+=k
    save(n,svg(S,S,b))
for f in os.listdir(OUT):
    if f.endswith(('.svg','.png')): os.remove(OUT+f)
print(e1()); e1('1a-emblema-sotet',True); print(e1('1b-emblema-goz-nelkul',steam=False)); e1h(); e1h('1c-emblema-fekvo-sotet',True)
print(t3()); print(t3('3b-tabla-feher',white=True)); print(t3('3c-tabla-goz-nelkul',steam=False)); ikon()
print(sorted(x for x in os.listdir(OUT) if x.endswith('.svg')))
