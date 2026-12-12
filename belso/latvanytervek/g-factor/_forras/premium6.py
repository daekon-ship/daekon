"""G-Factor – 7. kör: 20 feliratos szélrózsa-embléma (KÖNYVELÉS, GÖDÖLLŐ) (2026.12.12.)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from premium import defs, facet_point, ticks, bodoniG, P
from premium2 import sub, ids
from premium3 import laurel, guilloche
from premium5 import arct, star4, htext, rose_core
from glyphs import text_path
LORA='lora-var.woff'; MAN='manrope-var.woff'; C=(50,50)
def ring2(A,fg,r1=48.2,r2=46.4,w1=1.6): return f'<circle cx="50" cy="50" r="{r1}" fill="none" stroke="{A}" stroke-width="{w1}"/><circle cx="50" cy="50" r="{r2}" fill="none" stroke="{fg}" stroke-width=".45"/>'
def arm(A,Ad,bg,r,L=52,W=5.6,c=C):
    x,y=P(r,-45,c); return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{W*0.8:.2f}" fill="{bg}"/>'+facet_point(c,-45,L,W,A,Ad)
def seal_text(fg,A,Ad,top='KÖNYVELÉS',bot='GÖDÖLLŐ',rt=41,rb=43.6,st=6,sb=5.4,trt=2.2,trb=1.8):
    return arct(top,st,trt,rt,True,fg)+arct(bot,sb,trb,rb,False,fg)+star4(P(42.2,180),2.5,A,Ad)+star4(P(42.2,0),2.5,A,Ad)
NV='#0E1F35'
def v01(fg,bg,dk,u='v01'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)+ring2(A,fg)+seal_text(fg,A,Ad)
    o+=f'<circle cx="50" cy="50" r="37.6" fill="none" stroke="{A}" stroke-width=".9"/>'+arm(A,Ad,bg,37.6)
    return o+rose_core(fg,bg,dk,A,Ad,scale=0.84)
def v02(fg,bg,dk,u='v02'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk); deep=NV if not dk else '#0B192B'
    o+=f'<circle cx="50" cy="50" r="48" fill="{N if not dk else deep}"/><circle cx="50" cy="50" r="48" fill="none" stroke="{A}" stroke-width="2"/>'
    o+=arct('KÖNYVELÉS',6,2.2,40.6,True,A)
    o+=laurel(-1,R=42,a0=120,a1=172,n=7,col=A,col2=Ad,sc=.9)+laurel(1,R=42,a0=120,a1=172,n=7,col=A,col2=Ad,sc=.9)
    o+=arct('GÖDÖLLŐ',4.8,1.5,43,False,A)
    o+=f'<circle cx="50" cy="50" r="35.6" fill="none" stroke="{A}" stroke-width=".7"/>'
    return o+rose_core('#FFFFFF','#FFFFFF',True,A,Ad,scale=0.8).replace('fill="#FFFFFF"','fill="#FFFFFF"')+f'<circle cx="50" cy="50" r="9.6" fill="#FFFFFF"/>'+bodoniG('#132A45',S=15.5,cx=50.4,cy=50.3)
def v03(fg,bg,dk,u='v03'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)+rose_core(fg,bg,dk,A,Ad,scale=0.74,c=(50,33))
    t,w=htext('G-FACTOR',10.6,50,82,fg,tr=1.6); o+=t+f'<rect x="{50-w/2:.2f}" y="85.2" width="{w:.2f}" height=".7" fill="{A}"/>'
    t2,w2=htext('KÖNYVELÉS · GÖDÖLLŐ',4.7,50,93.2,fg,font=MAN,w=600,tr=1.4); return o+t2
def v04(fg,bg,dk,u='v04'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)+rose_core(fg,bg,dk,A,Ad,scale=0.4,c=(17,50))
    d,w=text_path(LORA,600,'G-Factor',13,36,52); o+=f'<path d="{d}" fill="{fg}"/>'
    o+=f'<rect x="36.4" y="56" width="{w:.2f}" height=".5" fill="{A}"/>'
    d2,w2=text_path(MAN,600,'KÖNYVELÉS · GÖDÖLLŐ',3.15,36.4,62.4,tracking=.95); return o+f'<path d="{d2}" fill="{fg}"/>'

def v05(fg,bg,dk,u='v05'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)+rose_core(fg,bg,dk,A,Ad,scale=0.4,c=(17,50))
    o+=f'<rect x="35" y="38" width=".6" height="24" fill="{A}"/>'
    d,w=text_path(LORA,600,'KÖNYVELÉS',7.4,39.5,49,tracking=.8); o+=f'<path d="{d}" fill="{fg}"/>'
    d2,w2=text_path(MAN,700,'GÖDÖLLŐ',4.8,39.8,59.5,tracking=2.4); return o+f'<path d="{d2}" fill="{A}"/>'

def v06(fg,bg,dk,u='v06'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)+arct('GÖDÖLLŐ',5.4,2.4,42,True,fg)+rose_core(fg,bg,dk,A,Ad,scale=0.72,c=(50,48))
    o+=f'<path d="M4 72 L12 70 V84 L4 86 L8 79 Z" fill="{Ad}"/><path d="M96 72 L88 70 V84 L96 86 L92 79 Z" fill="{Ad}"/><path d="M12 68 Q50 63 88 68 V82 Q50 77 12 82 Z" fill="{A}"/>'
    return o+arct('KÖNYVELÉS',6.2,1.9,108,True,NV,c=(50,184))
def v07(fg,bg,dk,u='v07'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<path d="M50 2 L98 50 L50 98 L2 50 Z" fill="none" stroke="{A}" stroke-width="1.4"/><path d="M50 6.5 L93.5 50 L50 93.5 L6.5 50 Z" fill="none" stroke="{fg}" stroke-width=".45"/>'
    o+=rose_core(fg,bg,dk,A,Ad,scale=0.62)
    t,w=htext('KÖNYVELÉS',4.8,50,23,fg,tr=1.1); t2,w2=htext('GÖDÖLLŐ',4.4,50,81,fg,font=MAN,w=700,tr=1.4); return o+t+t2
SH='M50 4 L88 15 V46 C88 72 70 88 50 96 C30 88 12 72 12 46 V15 Z'; SHI='M50 8.6 L84.4 18.4 V46 C84.4 69.6 68 84.2 50 91.6 C32 84.2 15.6 69.6 15.6 46 V18.4 Z'
def v08(fg,bg,dk,u='v08'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk); field=N if not dk else '#0B192B'
    o+=f'<path d="{SH}" fill="{field}"/><path d="{SH}" fill="none" stroke="{A}" stroke-width="1.6"/><path d="{SHI}" fill="none" stroke="{A}" stroke-width=".4"/>'
    o+=rose_core('#FFFFFF','#FFFFFF',True,A,Ad,scale=0.66,c=(50,40))+f'<circle cx="50" cy="40" r="7.9" fill="#FFFFFF"/>'+bodoniG('#132A45',S=12.8,cx=50.3,cy=40.2)
    o+=f'<path d="M2 66 L10 64 V76 L2 78 L6 71 Z" fill="{Ad}"/><path d="M98 66 L90 64 V76 L98 78 L94 71 Z" fill="{Ad}"/><path d="M10 63 H90 V75 H10 Z" fill="{A}"/>'
    t,w=htext('KÖNYVELÉS',6,50,71.6,NV,tr=1.6); t2,w2=htext('GÖDÖLLŐ',3.8,50,84,A,font=MAN,w=700,tr=1.2); return o+t+t2
def v09(fg,bg,dk,u='v09'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)+ring2(A,fg)+seal_text(fg,A,Ad)
    o+=f'<circle cx="50" cy="50" r="37.6" fill="none" stroke="{A}" stroke-width=".8"/><g opacity=".5">'+guilloche(C,20,13,40,A,w=.15)+'</g>'+arm(A,Ad,bg,37.6)
    return o+rose_core(fg,bg,dk,A,Ad,scale=0.8)
def v10(fg,bg,dk,u='v10'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)+ring2(fg,A,48.2,46.6,1.4)+seal_text(fg,A,Ad)
    o+=f'<circle cx="50" cy="50" r="38.2" fill="none" stroke="{A}" stroke-width=".9"/>'+ticks(C,37.8,35,3,15,fg,wmin=.22,wmaj=.5,skip=lambda a:308<=a<=322)
    for a,t in ((180,'NY'),(0,'K'),(90,'D')):
        d,w=text_path(MAN,700,t,3.6,0,0); x,y=P(31.4,a); o+=f'<path d="{text_path(MAN,700,t,3.6,x-w/2,y+1.3)[0]}" fill="{fg}"/>'
    return o+arm(A,Ad,bg,38.2)+rose_core(fg,bg,dk,A,Ad,scale=0.72)
def v11(fg,bg,dk,u='v11'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)+ring2(A,fg)
    o+=arct('G-FACTOR · KÖNYVELÉS · GÖDÖLLŐ ·',4.6,1.32,41.6,True,fg)
    o+=f'<circle cx="50" cy="50" r="37.8" fill="none" stroke="{A}" stroke-width=".9"/>'
    return o+rose_core(fg,bg,dk,A,Ad,scale=0.84)
def v12(fg,bg,dk,u='v12'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk); c=(50,36)
    o+=''.join(facet_point(c,a,28,6,fg,sub(dk)) for a in (0,90,180,270))+''.join(facet_point(c,a,13,2.6,A,Ad) for a in (45,135,225))+facet_point(c,-45,38,6,A,Ad)
    o+=f'<circle cx="50" cy="36" r="11" fill="{bg}"/><circle cx="50" cy="36" r="11" fill="none" stroke="{A}" stroke-width="1"/>'+bodoniG(fg,S=15,cx=50.3,cy=36.2)
    t,w=htext('KÖNYVELÉS',7.6,50,80,fg,tr=1.4); o+=t+star4((50-w/2-5,77.6),1.8,A,Ad)+star4((50+w/2+5,77.6),1.8,A,Ad)
    t2,w2=htext('GÖDÖLLŐ',4.4,50,90.5,A,font=MAN,w=700,tr=2); return o+t2
def v13(fg,bg,dk,u='v13'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk); deep=NV if not dk else '#0B192B'
    o+=f'<circle cx="50" cy="46" r="42" fill="{N if not dk else deep}"/><circle cx="50" cy="46" r="42" fill="none" stroke="{A}" stroke-width="1.8"/>'
    o+=arct('GÖDÖLLŐ',5,2,36.4,True,A,c=(50,46))
    o+=rose_core('#FFFFFF','#FFFFFF',True,A,Ad,scale=0.66,c=(50,48))+f'<circle cx="50" cy="48" r="7.9" fill="#FFFFFF"/>'+bodoniG('#132A45',S=12.8,cx=50.3,cy=48.2)
    o+=f'<path d="M2 78 L10 76 V88 L2 90 L6 83 Z" fill="{Ad}"/><path d="M98 78 L90 76 V88 L98 90 L94 83 Z" fill="{Ad}"/><path d="M10 74 Q50 70 90 74 V86 Q50 82 10 86 Z" fill="{A}"/>'
    return o+arct('KÖNYVELÉS',5.8,1.8,120,True,NV,c=(50,203))
def v14(fg,bg,dk,u='v14'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    oct_=lambda r: 'M'+' L'.join(f'{P(r,22.5+45*i)[0]:.2f} {P(r,22.5+45*i)[1]:.2f}' for i in range(8))+' Z'
    o+=f'<path d="{oct_(50)}" fill="none" stroke="{A}" stroke-width="1.5"/><path d="{oct_(47)}" fill="none" stroke="{fg}" stroke-width=".45"/>'
    o+=arct('KÖNYVELÉS',5.6,2.1,38.6,True,fg)+arct('GÖDÖLLŐ',4.8,1.7,41.2,False,fg)
    return o+rose_core(fg,bg,dk,A,Ad,scale=0.74)
def v15(fg,bg,dk,u='v15'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)+arct('KÖNYVELÉS',7,2.6,40,True,fg)
    o+=rose_core(fg,bg,dk,A,Ad,scale=0.72,c=(50,52))
    t,w=htext('GÖDÖLLŐ',5.4,50,93,fg,font=MAN,w=700,tr=2.4); return o+t+star4((50-w/2-5,91),1.8,A,Ad)+star4((50+w/2+5,91),1.8,A,Ad)
def v16(fg,bg,dk,u='v16'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk); band=N if not dk else '#0B192B'
    o+=f'<circle cx="50" cy="50" r="48" fill="{band}"/><circle cx="50" cy="50" r="48" fill="none" stroke="{A}" stroke-width="1.6"/>'
    o+=seal_text('#FFFFFF',A,Ad)
    o+=f'<circle cx="50" cy="50" r="37.4" fill="{bg if not dk else "#FFFFFF"}"/><circle cx="50" cy="50" r="37.4" fill="none" stroke="{A}" stroke-width="1.2"/>'
    return o+rose_core('#132A45','#FFFFFF',False,A,Ad,scale=0.8)
def v17(fg,bg,dk,u='v17'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=laurel(-1,c=(50,42),R=38,a0=30,a1=178,n=14,col=A,col2=Ad,sc=.85)+laurel(1,c=(50,42),R=38,a0=30,a1=178,n=14,col=A,col2=Ad,sc=.85)
    o+=rose_core(fg,bg,dk,A,Ad,scale=0.7,c=(50,42))
    t,w=htext('KÖNYVELÉS',6.8,50,90,fg,tr=1.5); t2,w2=htext('GÖDÖLLŐ',3.8,50,97.5,A,font=MAN,w=700,tr=1.6); return o+t+t2
def v18(fg,bg,dk,u='v18'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk); deep=NV if not dk else '#0B192B'
    o+=f'<circle cx="18" cy="50" r="16" fill="{N if not dk else deep}"/><circle cx="18" cy="50" r="16" fill="none" stroke="{A}" stroke-width="1.1"/>'
    o+=rose_core('#FFFFFF','#FFFFFF',True,A,Ad,scale=0.36,c=(18,50))+f'<circle cx="18" cy="50" r="4.4" fill="#FFFFFF"/>'+bodoniG('#132A45',S=7.2,cx=18.2,cy=50.1)
    d,w=text_path(LORA,600,'G-Factor',12,39,51.5); d2,w2=text_path(MAN,700,'KÖNYVELÉS',3.7,39.4,58.8,tracking=1.3); d3,w3=text_path(MAN,600,'GÖDÖLLŐ',3,39.4,64,tracking=1.5)
    return o+f'<path d="{d}" fill="{fg}"/><path d="{d2}" fill="{fg}"/><path d="{d3}" fill="{A}"/>'

def v19(fg,bg,dk,u='v19'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk); field=N if not dk else '#0B192B'
    o+=f'<path d="{SH}" fill="{field}"/><path d="{SH}" fill="none" stroke="{A}" stroke-width="1.6"/><path d="{SHI}" fill="none" stroke="{A}" stroke-width=".4"/>'
    t,w=htext('KÖNYVELÉS',5.4,50,25,A,tr=1.3); o+=t
    o+=rose_core('#FFFFFF','#FFFFFF',True,A,Ad,scale=0.58,c=(50,51))+f'<circle cx="50" cy="51" r="6.9" fill="#FFFFFF"/>'+bodoniG('#132A45',S=11.2,cx=50.3,cy=51.2)
    t2,w2=htext('GÖDÖLLŐ',4.2,50,80,A,font=MAN,w=700,tr=1.6); return o+t2
def v20(fg,bg,dk,u='v20'):
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)+ring2(A,fg)+seal_text(fg,A,Ad,bot='GÖDÖLLŐ · 2020',sb=5,trb=1.4)
    o+=f'<circle cx="50" cy="50" r="37.6" fill="none" stroke="{A}" stroke-width=".9"/>'+arm(A,Ad,bg,37.6)
    return o+rose_core(fg,bg,dk,A,Ad,scale=0.84,gold=())

VARS=[('01 · Pecsét, arany égtájak',v01),('02 · Érme babérral',v02),('03 · Álló embléma',v03),('04 · Fekvő logó',v04),('05 · Fekvő, két sorban',v05),
 ('06 · Szalag, ívelt GÖDÖLLŐ',v06),('07 · Rombusz feliratokkal',v07),('08 · Pajzs szalaggal',v08),('09 · Guilloché pecsét',v09),('10 · Tengerészeti, égtájbetűkkel',v10),
 ('11 · Körbefutó felirat',v11),('12 · Vezércsillag felirattal',v12),('13 · Érme szalaggal',v13),('14 · Nyolcszög',v14),('15 · Ívelt KÖNYVELÉS fent',v15),
 ('16 · Sötét peremű pecsét',v16),('17 · Babérkoszorú',v17),('18 · Fekvő érmés logó',v18),('19 · Feliratos pajzs',v19),('20 · Pecsét, alapítás évével',v20)]
