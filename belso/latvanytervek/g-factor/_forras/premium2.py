"""G-Factor – a kiválasztott 3 prémium irány finomítása: Iránytű-pecsét, Szélrózsa-monogram, Útcímer (2026.12.11.)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from premium import defs, facet_point, ticks, arc_text, bodoniG, P
from koncepciok20 import stroke
from glyphs import text_path
LORA='lora-var.woff'; MAN='manrope-var.woff'
def sub(dark): return '#9FB0C6' if dark else '#2B4C75'
def ids(u,dark): k=u+str(int(dark)); return k,f'url(#au{k})',f'url(#ad{k})',f'url(#nv{k})'

# ---------------- 1. IRÁNYTŰ-PECSÉT ----------------
def pecset(fg,bg,dark,u='a',text=True,rose=True):
    c=(50,50); k,A,Ad,N=ids(u,dark); o=defs(k,dark)
    o+=f'<circle cx="50" cy="50" r="48" fill="none" stroke="{fg}" stroke-width="1.4"/><circle cx="50" cy="50" r="46.2" fill="none" stroke="{A}" stroke-width=".55"/>'
    if text:
        o+=arc_text('G-FACTOR',5.4,1.9,40.6,True,fg)
        o+=arc_text('KÖNYVELÉS · GÖDÖLLŐ',4.4,1.05,44.2,False,fg)
        for a in (180,0): x,y=P(42.2,a); o+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1" fill="{A}"/>'
        o+=f'<circle cx="50" cy="50" r="38.2" fill="none" stroke="{fg}" stroke-width=".55"/>'
        o+=ticks(c,37.6,34.6,5,15,fg,skip=lambda a: 305<=a<=330)
        o+=f'<circle cx="50" cy="50" r="33.4" fill="none" stroke="{fg}" stroke-width=".35"/>'
        R1,R2=27,14
    else:
        o+=ticks(c,45.2,41,3,15,fg,skip=lambda a: 300<=a<=330)
        o+=f'<circle cx="50" cy="50" r="39.6" fill="none" stroke="{fg}" stroke-width=".45"/>'
        R1,R2=31,17
    if rose:
        for a in (0,90,180): o+=facet_point(c,a,R1,3.8,fg,sub(dark))
        for a in (45,135,225): o+=facet_point(c,a,R2,2.6,fg,sub(dark))
        o+=facet_point(c,270,R1,3.8,Ad,A)
    rr=43 if not text else 39.5
    x,y=P(rr,-45); o+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="6.2" fill="{bg}"/>'
    o+=facet_point(c,-45,56,4.8,A,Ad)
    cr=13.5 if text else 15.5
    o+=f'<circle cx="50" cy="50" r="{cr}" fill="{bg}"/><circle cx="50" cy="50" r="{cr}" fill="none" stroke="{A}" stroke-width="1.1"/>'
    return o+bodoniG(fg,S=cr*1.45,cx=50.4,cy=50.3)
def pecset_ikon(fg,bg,dark,u='ai'):  # kis méretre: csak gyűrű, G, arany ág
    c=(50,50); k,A,Ad,N=ids(u,dark); o=defs(k,dark)
    o+=f'<circle cx="50" cy="50" r="44" fill="none" stroke="{fg}" stroke-width="5"/>'
    x,y=P(44,-45); o+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="8" fill="{bg}"/>'
    o+=facet_point(c,-45,58,8,A,Ad)
    o+=f'<circle cx="50" cy="50" r="24" fill="{bg}"/>'
    return o+bodoniG(fg,S=40,cx=50.4,cy=50.6)

# ---------------- 2. SZÉLRÓZSA-MONOGRAM ----------------
def rozsa(fg,bg,dark,u='b',ring=False,gold_cardinals=False):
    c=(50,50); k,A,Ad,N=ids(u,dark); o=defs(k,dark)
    if ring:
        o+=f'<circle cx="50" cy="50" r="33" fill="none" stroke="{A}" stroke-width="1"/><circle cx="50" cy="50" r="30.6" fill="none" stroke="{fg}" stroke-width=".4"/>'
        o+=ticks(c,32.6,31,10,90,fg,wmin=.3,wmaj=.3)
    for a in (22.5,67.5,112.5,157.5,202.5,247.5,292.5,337.5): o+=facet_point(c,a,24,3,fg,sub(dark))
    for a in (0,90,180,270):
        o+=facet_point(c,a,41,6.8,(A if gold_cardinals and a==270 else fg),(Ad if gold_cardinals and a==270 else sub(dark)))
    for a in (45,135,225): o+=facet_point(c,a,30,5.2,fg,sub(dark))
    o+=facet_point(c,-45,49,7.4,A,Ad)
    o+=f'<circle cx="50" cy="50" r="17" fill="{bg}"/><circle cx="50" cy="50" r="17" fill="none" stroke="{A}" stroke-width="1.5"/><circle cx="50" cy="50" r="14.5" fill="none" stroke="{fg}" stroke-width=".4"/>'
    return o+bodoniG(fg,S=23.5,cx=50.3,cy=50.2)
def rozsa_ikon(fg,bg,dark,u='bi'):
    c=(50,50); k,A,Ad,N=ids(u,dark); o=defs(k,dark)
    for a in (0,90,180,270): o+=facet_point(c,a,44,10,fg,sub(dark))
    o+=facet_point(c,-45,50,11,A,Ad)
    o+=f'<circle cx="50" cy="50" r="22" fill="{bg}"/><circle cx="50" cy="50" r="22" fill="none" stroke="{A}" stroke-width="2.4"/>'
    return o+bodoniG(fg,S=31,cx=50.3,cy=50.4)

# ---------------- 3. ÚTCÍMER ----------------
SH='M50 4 L88 15 V46 C88 72 70 88 50 96 C30 88 12 72 12 46 V15 Z'
SH_IN='M50 8.6 L84.4 18.4 V46 C84.4 69.6 68 84.2 50 91.6 C32 84.2 15.6 69.6 15.6 46 V18.4 Z'
def cimer(fg,bg,dark,u='c',gold_g=False,rays=True,band=False):
    k,A,Ad,N=ids(u,dark); o=defs(k,dark)
    field=N if not dark else '#0B192B'; deep='#0E1F35' if not dark else '#0B192B'
    o+=f'<path d="{SH}" fill="{field}"/><path d="{SH}" fill="none" stroke="{A}" stroke-width="1.8"/><path d="{SH_IN}" fill="none" stroke="{A}" stroke-width=".45"/>'
    o+=f'<defs><clipPath id="cl{k}"><path d="{SH_IN}"/></clipPath></defs><g clip-path="url(#cl{k})">'
    hy=60
    if rays:
        for a in list(range(196,246,9))+list(range(297,347,9)):
            x1,y1=P(10,a,(50,hy)); x2,y2=P(27,a,(50,hy))
            o+=f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{A}" stroke-width=".5" stroke-linecap="round"/>'
    o+=f'<path d="M{50-7} {hy} A7 7 0 0 1 {50+7} {hy} Z" fill="{A}"/>'
    o+=f'<line x1="10" y1="{hy}" x2="90" y2="{hy}" stroke="{A}" stroke-width=".8"/>'
    o+=f'<path d="M48.8 {hy} L51.2 {hy} L68 96 L32 96 Z" fill="{A}"/>'
    for i in range(6):
        y0=hy+3+i*i*1.05+i*2.6; h=1.1+i*0.8; w=0.32+i*0.24
        o+=f'<rect x="{50-w/2:.2f}" y="{y0:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{deep}"/>'
    o+='</g>'
    if band:
        o+=f'<path d="M6 24 H94 L90 31 L94 38 H6 L10 31 Z" fill="{A}"/>'
        d,w=text_path(MAN,800,'G-FACTOR',6,0,0,tracking=1.6); o+=f'<path d="{text_path(MAN,800,"G-FACTOR",6,50-w/2,33.4,tracking=1.6)[0]}" fill="{deep}"/>'
    else:
        o+=bodoniG(A if gold_g else '#FFFFFF',S=25,cx=50.5,cy=32)
    return o
def cimer_ikon(fg,bg,dark,u='ci'):
    k,A,Ad,N=ids(u,dark); o=defs(k,dark)
    field=N if not dark else '#0B192B'
    o+=f'<path d="{SH}" fill="{field}"/><path d="{SH}" fill="none" stroke="{A}" stroke-width="3"/>'
    o+=f'<defs><clipPath id="cl{k}"><path d="{SH_IN}"/></clipPath></defs><g clip-path="url(#cl{k})"><path d="M47 58 L53 58 L72 98 L28 98 Z" fill="{A}"/></g>'
    return o+bodoniG('#FFFFFF',S=34,cx=50.5,cy=36)

def lockup(mark_svg,fg,subc):
    d,w=text_path(LORA,600,'G-Factor',30,116,52); d2,w2=text_path(MAN,600,'KÖNYVELÉS · GÖDÖLLŐ',8.2,117,68,tracking=2.2)
    return mark_svg+f'<path d="{d}" fill="{fg}"/><path d="{d2}" fill="{subc}"/>'
GROUPS=[
 ('Iránytű-pecsét',[('A · felirattal',lambda fg,bg,dk:pecset(fg,bg,dk,u='a1')),('B · fokbeosztással',lambda fg,bg,dk:pecset(fg,bg,dk,u='a2',text=False)),('C · szélrózsa nélkül',lambda fg,bg,dk:pecset(fg,bg,dk,u='a3',rose=False))],
  lambda fg,bg,dk:pecset(fg,bg,dk,u='aL',text=False), pecset_ikon),
 ('Szélrózsa-monogram',[('A · tiszta',lambda fg,bg,dk:rozsa(fg,bg,dk,u='b1')),('B · arany körrel',lambda fg,bg,dk:rozsa(fg,bg,dk,u='b2',ring=True)),('C · arany északkal',lambda fg,bg,dk:rozsa(fg,bg,dk,u='b3',ring=True,gold_cardinals=True))],
  lambda fg,bg,dk:rozsa(fg,bg,dk,u='bL',ring=True), rozsa_ikon),
 ('Útcímer',[('A · fehér G',lambda fg,bg,dk:cimer(fg,bg,dk,u='c1')),('B · arany G',lambda fg,bg,dk:cimer(fg,bg,dk,u='c2',gold_g=True)),('C · névszalaggal',lambda fg,bg,dk:cimer(fg,bg,dk,u='c3',band=True))],
  lambda fg,bg,dk:cimer(fg,bg,dk,u='cL',gold_g=True), cimer_ikon),
]
