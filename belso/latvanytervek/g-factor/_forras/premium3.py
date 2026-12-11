"""G-Factor – 4. kör: a 3 irány (iránytű-pecsét, szélrózsa, útcímer) gazdagabb, kidolgozottabb fajtái."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from premium import defs, facet_point, ticks, arc_text, bodoniG, P
from premium2 import sub, ids
from glyphs import text_path
MAN='manrope-var.woff'

def laurel(side,c=(50,50),R=40,a0=100,a1=165,n=9,col='#C2A578',col2=None,sc=1.0):
    """babérág a kör alsó részén; side=+1 jobb, -1 bal"""
    o=''; col2=col2 or col
    pts=[]
    for i in range(n+1):
        a=a0+(a1-a0)*i/n; aa=a if side<0 else 180-a; pts.append(P(R,aa,c))
    o+=f'<path d="M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+f'" fill="none" stroke="{col}" stroke-width="{0.7*sc}"/>'
    for i in range(1,n+1):
        a=a0+(a1-a0)*i/n; aa=a if side<0 else 180-a
        x,y=P(R,aa,c); tang=aa+(90 if side<0 else -90)
        for k,off in ((0,28),(1,-28)):
            ang=tang+(off if side<0 else -off)
            L=4.6*sc; W=1.6*sc
            tx,ty=P(L,ang,(x,y)); mx,my=P(L*0.5,ang,(x,y))
            lx,ly=P(W,ang-90,(mx,my)); rx,ry=P(W,ang+90,(mx,my))
            o+=f'<path d="M{x:.2f} {y:.2f} Q{lx:.2f} {ly:.2f} {tx:.2f} {ty:.2f} Q{rx:.2f} {ry:.2f} {x:.2f} {y:.2f} Z" fill="{col if k==0 else col2}"/>'
    return o
def guilloche(c,R,r,n,col,w=.18):
    return ''.join(f'<circle cx="{P(r,360*i/n,c)[0]:.2f}" cy="{P(r,360*i/n,c)[1]:.2f}" r="{R}" fill="none" stroke="{col}" stroke-width="{w}"/>' for i in range(n))
def medal(fg,bg,A,r,S):
    return (f'<circle cx="50" cy="50" r="{r}" fill="{bg}"/><circle cx="50" cy="50" r="{r}" fill="none" stroke="{A}" stroke-width="1.2"/>'
            f'<circle cx="50" cy="50" r="{r-2.2:.2f}" fill="none" stroke="{A}" stroke-width=".35"/>'+bodoniG(fg,S=S,cx=50.4,cy=50.3))
def exit_arm(A,Ad,bg,rr=43,L=57,W=5,c=(50,50)):
    x,y=P(rr,-45,c); return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{W*1.3:.2f}" fill="{bg}"/>'+facet_point(c,-45,L,W,A,Ad)

# ===== IRÁNYTŰ-PECSÉT fajták =====
def pa(fg,bg,dk,u='pa'):  # Babérkoszorús pecsét: égtájbetűk, babér, felirat
    c=(50,50); k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<circle cx="50" cy="50" r="48" fill="none" stroke="{A}" stroke-width="1.6"/><circle cx="50" cy="50" r="46" fill="none" stroke="{fg}" stroke-width=".5"/>'
    o+=arc_text('G-FACTOR',5.6,2.1,40.4,True,fg)
    o+=laurel(-1,R=41.5,a0=98,a1=162,col=A,col2=Ad)+laurel(1,R=41.5,a0=98,a1=162,col=A,col2=Ad)
    o+=f'<circle cx="50" cy="50" r="35.5" fill="none" stroke="{fg}" stroke-width=".6"/>'
    for a,t in ((90,'D'),(180,'NY'),(0,'K')):
        d,w=text_path(MAN,700,t,4,0,0); x,y=P(30.5,a); o+=f'<path d="{text_path(MAN,700,t,4,x-w/2,y+1.5)[0]}" fill="{fg}"/>'
    for a in (45,135,225): o+=facet_point(c,a,22,2.4,fg,sub(dk))
    for a in (0,90,180): o+=facet_point(c,a,26,3.2,fg,sub(dk))
    o+=facet_point(c,270,27,3.2,Ad,A)
    o+=exit_arm(A,Ad,bg,rr=40,L=58,W=4.8)
    return o+medal(fg,bg,A,12.5,18)
def pb(fg,bg,dk,u='pb'):  # Guilloché óralap-pecsét
    c=(50,50); k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<circle cx="50" cy="50" r="48" fill="none" stroke="{fg}" stroke-width="2.4"/><circle cx="50" cy="50" r="45.4" fill="none" stroke="{A}" stroke-width=".8"/>'
    o+=ticks(c,44.6,40.8,2,10,fg,wmin=.25,wmaj=.6,skip=lambda a: 305<=a<=330)
    o+=f'<circle cx="50" cy="50" r="39.6" fill="none" stroke="{fg}" stroke-width=".4"/>'
    o+=f'<g opacity=".55">'+guilloche(c,17,15,48,A)+'</g>'
    o+=exit_arm(A,Ad,bg,rr=44,L=58,W=4.6)
    o+=facet_point(c,135,20,4.2,fg,sub(dk))
    return o+medal(fg,bg,A,13,19)
def pc(fg,bg,dk,u='pc'):  # Kettős lünetta, égtájcsillagokkal
    c=(50,50); k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<circle cx="50" cy="50" r="47" fill="{fg}"/><circle cx="50" cy="50" r="46" fill="none" stroke="{A}" stroke-width=".7"/>'
    o+=f'<circle cx="50" cy="50" r="37" fill="{bg}"/><circle cx="50" cy="50" r="37" fill="none" stroke="{A}" stroke-width="1"/>'
    o+=arc_text('G-FACTOR',5.6,2.3,40,True,bg)+arc_text('KÖNYVELÉS · GÖDÖLLŐ',4.2,1.0,43.6,False,bg)
    for a in (180,0): x,y=P(41.8,a); o+=facet_point((x,y),-90,2.6,1,A,Ad)+facet_point((x,y),90,2.6,1,A,Ad)+facet_point((x,y),0,2.6,1,A,Ad)+facet_point((x,y),180,2.6,1,A,Ad)
    o+=ticks(c,36,33,6,30,fg,wmin=.3,wmaj=.7,skip=lambda a: 300<=a<=330)
    for a in (0,90,180): o+=facet_point(c,a,28,3.4,fg,sub(dk))
    for a in (45,135,225): o+=facet_point(c,a,17,2.4,fg,sub(dk))
    o+=facet_point(c,270,28,3.4,Ad,A)
    o+=facet_point(c,-45,58,4.8,A,Ad)
    return o+medal(fg,bg,A,11.5,16.5)
def pd(fg,bg,dk,u='pd'):  # Minimal-luxus: vékony gyűrű, fokbeosztás, nagy klasszikus G, arany tű
    c=(50,50); k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<circle cx="50" cy="50" r="46" fill="none" stroke="{A}" stroke-width="1.2"/>'
    o+=ticks(c,45,42,3,30,fg,wmin=.3,wmaj=.8,skip=lambda a: 305<=a<=330)
    o+=bodoniG(fg,S=50,cx=47,cy=51)
    o+=facet_point((47,52),-45,48,3.8,A,Ad)+facet_point((47,52),135,14,3.8,fg,sub(dk))
    return o+f'<circle cx="47" cy="52" r="2.4" fill="{A}"/><circle cx="47" cy="52" r="1" fill="{bg}"/>'

# ===== SZÉLRÓZSA fajták =====
def rose(c,fg,dk,A,Ad,big=41,mid=30,small=22,w=(6.6,5,2.6),gold_all=False,n16=False):
    o=''
    if n16:
        for i in range(16):
            a=11.25+22.5*i; o+=facet_point(c,a,small-3,1.8,fg,sub(dk))
    for a in (22.5,67.5,112.5,157.5,202.5,247.5,292.5,337.5): o+=facet_point(c,a,small,w[2],fg,sub(dk))
    for a in (45,135,225): o+=facet_point(c,a,mid,w[1],fg,sub(dk))
    for a in (0,90,180,270):
        o+=facet_point(c,a,big,w[0],(A if gold_all else fg),(Ad if gold_all else sub(dk)))
    o+=facet_point(c,-45,big+8,w[0]*1.1,A,Ad)
    return o
def ra(fg,bg,dk,u='ra'):  # 16 ágú szélrózsa fokbeosztásos körrel
    c=(50,50); k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<circle cx="50" cy="50" r="34" fill="none" stroke="{fg}" stroke-width=".5"/>'+ticks(c,34,31.6,5,45,fg,wmin=.25,wmaj=.5)
    o+=f'<circle cx="50" cy="50" r="36" fill="none" stroke="{A}" stroke-width="1"/>'
    o+=rose(c,fg,dk,A,Ad,n16=True)
    return o+medal(fg,bg,A,15.5,21.5)
def rb(fg,bg,dk,u='rb'):  # Arany fő-égtájak, luxus
    c=(50,50); k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=rose(c,fg,dk,A,Ad,gold_all=True)
    return o+medal(fg,bg,A,16,22)
def rc(fg,bg,dk,u='rc'):  # Rombusz keretben
    c=(50,50); k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<path d="M50 3 L97 50 L50 97 L3 50 Z" fill="none" stroke="{A}" stroke-width="1.4"/><path d="M50 7.5 L92.5 50 L50 92.5 L7.5 50 Z" fill="none" stroke="{fg}" stroke-width=".45"/>'
    o+=rose(c,fg,dk,A,Ad,big=38,mid=26,small=19,w=(6,4.4,2.2))
    return o+medal(fg,bg,A,14,19.5)
def rd(fg,bg,dk,u='rd'):  # Szélrózsa névszalaggal
    c=(50,44); k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<g transform="translate(0 -6)">'+rose((50,50),fg,dk,A,Ad,big=36,mid=26,small=19,w=(6,4.4,2.2))+medal(fg,bg,A,13.5,19)+'</g>'
    o+=f'<path d="M8 78 H92 L87 85.5 L92 93 H8 L13 85.5 Z" fill="{A}"/><path d="M8 78 L13 85.5 L8 93 L3 93 L3 78 Z" fill="{Ad}" opacity=".0"/>'
    d,w=text_path(MAN,800,'G-FACTOR',6.4,0,0,tracking=2); o+=f'<path d="{text_path(MAN,800,"G-FACTOR",6.4,50-w/2,88.2,tracking=2)[0]}" fill="#0E1F35"/>'
    return o

# ===== ÚTCÍMER fajták =====
def road_scene(A,deep,hy,top,bot,xw=(1.2,18),cx=50,rays=True,sun=7):
    o=''
    if rays:
        for a in list(range(196,246,9))+list(range(297,347,9)):
            x1,y1=P(sun+3,a,(cx,hy)); x2,y2=P(sun+20,a,(cx,hy)); o+=f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{A}" stroke-width=".5" stroke-linecap="round"/>'
    o+=f'<path d="M{cx-sun} {hy} A{sun} {sun} 0 0 1 {cx+sun} {hy} Z" fill="{A}"/><line x1="0" y1="{hy}" x2="100" y2="{hy}" stroke="{A}" stroke-width=".8"/>'
    o+=f'<path d="M{cx-xw[0]} {hy} L{cx+xw[0]} {hy} L{cx+xw[1]} {bot} L{cx-xw[1]} {bot} Z" fill="{A}"/>'
    for i in range(6):
        y0=hy+3+i*i*((bot-hy)/45)+i*((bot-hy)/14); h=1+i*0.75; w=0.3+i*0.22
        if y0+h<bot: o+=f'<rect x="{cx-w/2:.2f}" y="{y0:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{deep}"/>'
    return o
def ca(fg,bg,dk,u='ca'):  # Kör alakú útembléma felirattal
    k,A,Ad,N=ids(u,dk); o=defs(k,dk); deep='#0E1F35' if not dk else '#0B192B'
    o+=f'<circle cx="50" cy="50" r="48" fill="{N if not dk else deep}"/><circle cx="50" cy="50" r="48" fill="none" stroke="{A}" stroke-width="1.6"/><circle cx="50" cy="50" r="38" fill="none" stroke="{A}" stroke-width=".6"/>'
    o+=arc_text('G-FACTOR',5.6,2.3,40.2,True,A)+arc_text('KÖNYVELÉS · GÖDÖLLŐ',4.2,1.0,43.6,False,A)
    o+=f'<defs><clipPath id="cl{k}"><circle cx="50" cy="50" r="37.4"/></clipPath></defs><g clip-path="url(#cl{k})">'+road_scene(A,deep,58,0,90,xw=(1.1,16))+'</g>'
    return o+bodoniG('#FFFFFF',S=21,cx=50.4,cy=34)
def cb(fg,bg,dk,u='cb'):  # Boltíves kapu-címer: a kapun át vezet az út a napfelkeltébe
    k,A,Ad,N=ids(u,dk); o=defs(k,dk); deep='#0E1F35' if not dk else '#0B192B'
    arch='M14 96 V44 A36 36 0 0 1 86 44 V96 Z'; arch_in='M18.5 96 V44 A31.5 31.5 0 0 1 81.5 44 V96 Z'
    o+=f'<path d="{arch}" fill="{N if not dk else deep}"/><path d="{arch}" fill="none" stroke="{A}" stroke-width="1.8"/><path d="{arch_in}" fill="none" stroke="{A}" stroke-width=".45"/>'
    for i in range(-3,4):  # zárókő-sugarak az íven
        x1,y1=P(36,270+i*12,(50,44)); x2,y2=P(31.5,270+i*12,(50,44)); o+=f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{A}" stroke-width=".45"/>'
    o+=f'<defs><clipPath id="cl{k}"><path d="{arch_in}"/></clipPath></defs><g clip-path="url(#cl{k})">'+road_scene(A,deep,62,0,96,xw=(1.2,19))+'</g>'
    return o+bodoniG('#FFFFFF',S=24,cx=50.4,cy=36)
def cc(fg,bg,dk,u='cc'):  # Heraldikai pajzs babérral és csillaggal
    k,A,Ad,N=ids(u,dk); o=defs(k,dk); deep='#0E1F35' if not dk else '#0B192B'
    sh='M50 8 L82 16 V48 C82 70 67 84 50 92 C33 84 18 70 18 48 V16 Z'; shi='M50 12 L78 19 V48 C78 67.5 65 80 50 87.4 C35 80 22 67.5 22 48 V19 Z'
    o+=laurel(-1,c=(50,52),R=44,a0=60,a1=160,n=11,col=A,col2=Ad)+laurel(1,c=(50,52),R=44,a0=60,a1=160,n=11,col=A,col2=Ad)
    o+=f'<path d="{sh}" fill="{N if not dk else deep}"/><path d="{sh}" fill="none" stroke="{A}" stroke-width="1.6"/><path d="{shi}" fill="none" stroke="{A}" stroke-width=".4"/>'
    o+=f'<defs><clipPath id="cl{k}"><path d="{shi}"/></clipPath></defs><g clip-path="url(#cl{k})">'+road_scene(A,deep,58,0,90,xw=(1,15),sun=6)+'</g>'
    o+=bodoniG('#FFFFFF',S=22,cx=50.4,cy=35)
    for dx in (-9,0,9): o+=''.join(facet_point((50+dx,3.5 if dx==0 else 5),a,2.6 if dx==0 else 1.9,0.8,A,Ad) for a in (0,90,180,270))
    return o
def cd(fg,bg,dk,u='cd'):  # G medál a pajzs tetején, alatta az út
    k,A,Ad,N=ids(u,dk); o=defs(k,dk); deep='#0E1F35' if not dk else '#0B192B'
    sh='M50 12 L86 22 V50 C86 74 69 88 50 96 C31 88 14 74 14 50 V22 Z'; shi='M50 16.4 L82.4 25.2 V50 C82.4 71.6 67 84.4 50 91.6 C33 84.4 17.6 71.6 17.6 50 V25.2 Z'
    o+=f'<path d="{sh}" fill="{N if not dk else deep}"/><path d="{sh}" fill="none" stroke="{A}" stroke-width="1.6"/><path d="{shi}" fill="none" stroke="{A}" stroke-width=".4"/>'
    o+=f'<defs><clipPath id="cl{k}"><path d="{shi}"/></clipPath></defs><g clip-path="url(#cl{k})">'+road_scene(A,deep,56,0,94,xw=(1.2,18),rays=True,sun=6.5)+'</g>'
    o+=f'<circle cx="50" cy="20" r="15" fill="{bg}"/><circle cx="50" cy="20" r="15" fill="none" stroke="{A}" stroke-width="1.4"/><circle cx="50" cy="20" r="12.6" fill="none" stroke="{A}" stroke-width=".35"/>'
    return o+bodoniG(fg,S=20,cx=50.4,cy=20.3)

GROUPS=[('Iránytű-pecsét',[('A · babérkoszorús pecsét',pa),('B · guilloché óralap',pb),('C · kettős lünetta',pc),('D · minimál-luxus',pd)]),
        ('Szélrózsa',[('A · 16 ágú, beosztással',ra),('B · arany égtájak',rb),('C · rombusz keretben',rc),('D · névszalaggal',rd)]),
        ('Útcímer',[('A · kör alakú útembléma',ca),('B · boltíves kapu',cb),('C · babéros címer',cc),('D · G-medál a pajzson',cd)])]
