"""G-Factor – 6. kör: szélrózsa + kötelező „KÖNYVELÉS” és „GÖDÖLLŐ” felirat, prémium tipográfiával (2026.12.11.)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from premium import defs, facet_point, ticks, bodoniG, P
from premium2 import sub, ids
from premium3 import laurel, medal
from premium4 import pts8, inter, main4, C
from glyphs import text_path
LORA='lora-var.woff'; MAN='manrope-var.woff'
def arct(text,size,tr,R,top,color,font=LORA,w=600,c=(50,50)):
    ws=[text_path(font,w,ch,size,0,0)[1] if ch!=' ' else size*0.32 for ch in text]
    L=sum(ws)+tr*(len(text)-1); out=''; pos=0
    for ch,wd in zip(text,ws):
        mid=pos+wd/2-L/2
        if ch!=' ':
            d,_=text_path(font,w,ch,size,-wd/2,0)
            th=(mid/R*180/math.pi) if top else (180-mid/R*180/math.pi)
            out+=f'<path transform="translate({c[0]} {c[1]}) rotate({th:.2f}) translate(0 {-R:.2f}){"" if top else " rotate(180)"}" d="{d}" fill="{color}"/>'
        pos+=wd+tr
    return out
def star4(c,r,A,Ad): return ''.join(facet_point(c,b,r,r*0.36,A,Ad) for b in (0,90,180,270))
def htext(text,size,cx,base,color,font=LORA,w=600,tr=0):
    d,wd=text_path(font,w,text,size,0,0,tracking=tr); return f'<path d="{text_path(font,w,text,size,cx-wd/2,base,tracking=tr)[0]}" fill="{color}"/>',wd
def rose_core(fg,bg,dk,A,Ad,scale=1.0,c=C,gold=(0,90,180,270),medal_r=14.5):
    s=scale; o=''
    o+=''.join(facet_point(c,a,21*s,2.4*s,fg,sub(dk)) for a in (22.5,67.5,112.5,157.5,202.5,247.5,292.5,337.5))
    o+=''.join(facet_point(c,a,27*s,4.4*s,fg,sub(dk)) for a in (45,135,225))
    o+=''.join(facet_point(c,a,37*s,6*s,(A if a in gold else fg),(Ad if a in gold else sub(dk))) for a in (0,90,180,270))
    o+=facet_point(c,-45,45*s,6.4*s,A,Ad)
    r=medal_r*s
    o+=f'<circle cx="{c[0]}" cy="{c[1]}" r="{r:.2f}" fill="{bg}"/><circle cx="{c[0]}" cy="{c[1]}" r="{r:.2f}" fill="none" stroke="{A}" stroke-width="{1.2*s:.2f}"/><circle cx="{c[0]}" cy="{c[1]}" r="{r-2.1*s:.2f}" fill="none" stroke="{A}" stroke-width=".35"/>'
    return o+bodoniG(fg,S=r*1.38,cx=c[0]+0.4*s,cy=c[1]+0.3*s)

def f1(fg,bg,dk,u='f1'):  # Pecsét: G-FACTOR fent, KÖNYVELÉS · GÖDÖLLŐ lent, talpas betűkkel
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<circle cx="50" cy="50" r="48.2" fill="none" stroke="{A}" stroke-width="1.6"/><circle cx="50" cy="50" r="46.4" fill="none" stroke="{fg}" stroke-width=".45"/>'
    o+=arct('G-FACTOR',6.2,2.1,40.2,True,fg)+arct('KÖNYVELÉS · GÖDÖLLŐ',4.7,0.9,44.4,False,fg)
    for a in (180,0): o+=star4(P(42.4,a),2.6,A,Ad)
    o+=f'<circle cx="50" cy="50" r="38.2" fill="none" stroke="{A}" stroke-width=".9"/><circle cx="50" cy="50" r="36.8" fill="none" stroke="{fg}" stroke-width=".35"/>'
    x,y=P(38.2,-45); o+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.6" fill="{bg}"/>'+facet_point(C,-45,52,5.6,A,Ad)
    o+=rose_core(fg,bg,dk,A,Ad,scale=0.86)
    return o
def f2(fg,bg,dk,u='f2'):  # Sötétkék érme, arany körfelirat
    k,A,Ad,N=ids(u,dk); o=defs(k,dk); deep='#0E1F35' if not dk else '#0B192B'
    o+=f'<circle cx="50" cy="50" r="48" fill="{N if not dk else deep}"/><circle cx="50" cy="50" r="48" fill="none" stroke="{A}" stroke-width="2"/><circle cx="50" cy="50" r="45.6" fill="none" stroke="{A}" stroke-width=".45"/>'
    o+=arct('G-FACTOR',6.2,2.1,39.6,True,A)+arct('KÖNYVELÉS · GÖDÖLLŐ',4.7,0.9,43.8,False,A)
    for a in (180,0): o+=star4(P(41.8,a),2.6,A,Ad)
    o+=f'<circle cx="50" cy="50" r="37.4" fill="none" stroke="{A}" stroke-width=".8"/>'
    o+=rose_core('#FFFFFF','#FFFFFF',True,A,Ad,scale=0.84).replace('fill="#FFFFFF"/><circle','fill="#FFFFFF"/><circle',1)
    # a medál belsejébe sötétkék G
    o+=f'<circle cx="50" cy="50" r="10.2" fill="#FFFFFF"/>'+bodoniG('#132A45',S=16.4,cx=50.4,cy=50.3)
    return o
def f3(fg,bg,dk,u='f3'):  # Álló embléma: rózsa, alatta G-FACTOR, arany vonal, KÖNYVELÉS · GÖDÖLLŐ
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=rose_core(fg,bg,dk,A,Ad,scale=0.72,c=(50,34))
    t,w=htext('G-FACTOR',10.5,50,82,fg,tr=1.6); o+=t
    o+=f'<rect x="{50-w/2:.2f}" y="85.4" width="{w:.2f}" height=".6" fill="{A}"/>'
    t2,w2=htext('KÖNYVELÉS · GÖDÖLLŐ',4.6,50,93.4,fg,font=MAN,w=600,tr=1.45); o+=t2
    return o
def f4(fg,bg,dk,u='f4'):  # Szalagos: KÖNYVELÉS a szalagon, GÖDÖLLŐ alatta
    k,A,Ad,N=ids(u,dk); o=defs(k,dk); deep='#0E1F35'
    o+=rose_core(fg,bg,dk,A,Ad,scale=0.74,c=(50,36))
    o+=f'<path d="M4 70 L12 68 V82 L4 84 L8 77 Z" fill="{Ad}"/><path d="M96 70 L88 68 V82 L96 84 L92 77 Z" fill="{Ad}"/>'
    o+=f'<path d="M12 66 Q50 61 88 66 V80 Q50 75 12 80 Z" fill="{A}"/>'
    o+=arct('KÖNYVELÉS',6.2,1.9,108,True,deep,c=(50,182))
    t,w=htext('G Ö D Ö L L Ő',5,50,93,fg,font=MAN,w=700,tr=0.6); o+=t
    o+=star4((22,91.4),1.8,A,Ad)+star4((78,91.4),1.8,A,Ad)
    return o
def f5(fg,bg,dk,u='f5'):  # Tengerészeti pecsét: fokbeosztás + felirat + 32 ág
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<circle cx="50" cy="50" r="48.2" fill="none" stroke="{fg}" stroke-width="1.4"/><circle cx="50" cy="50" r="46.6" fill="none" stroke="{A}" stroke-width=".5"/>'
    o+=arct('G-FACTOR',5.8,2.0,40.8,True,fg)+arct('KÖNYVELÉS · GÖDÖLLŐ',4.4,0.85,44.6,False,fg)
    for a in (180,0): o+=star4(P(42.8,a),2.4,A,Ad)
    o+=f'<circle cx="50" cy="50" r="38.8" fill="none" stroke="{A}" stroke-width=".9"/>'
    o+=ticks(C,38.4,35.6,3,15,fg,wmin=.22,wmaj=.5,skip=lambda a:308<=a<=322)
    o+=''.join(facet_point(C,11.25+22.5*i,16,1.3,fg,sub(dk)) for i in range(16))
    x,y=P(38.8,-45); o+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.4" fill="{bg}"/>'+facet_point(C,-45,52,5.4,A,Ad)
    o+=rose_core(fg,bg,dk,A,Ad,scale=0.8,gold=())
    return o
def f6(fg,bg,dk,u='f6'):  # Babérkoszorús pecsét felirattal
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<circle cx="50" cy="50" r="48.2" fill="none" stroke="{A}" stroke-width="1.5"/>'
    o+=arct('KÖNYVELÉS',6,2.2,41.6,True,fg)
    o+=laurel(-1,R=42.6,a0=122,a1=172,n=7,col=A,col2=Ad,sc=0.9)+laurel(1,R=42.6,a0=122,a1=172,n=7,col=A,col2=Ad,sc=0.9)
    o+=arct('GÖDÖLLŐ',4.8,1.5,43.6,False,fg)
    o+=f'<circle cx="50" cy="50" r="36.6" fill="none" stroke="{fg}" stroke-width=".5"/>'
    o+=rose_core(fg,bg,dk,A,Ad,scale=0.8)
    return o
VARS=[('1 · Pecsét, talpas felirattal',f1),('2 · Sötétkék érme, arany felirat',f2),('3 · Álló embléma névvel',f3),
      ('4 · Szalagos embléma',f4),('5 · Tengerészeti pecsét',f5),('6 · Babérkoszorús pecsét',f6)]
