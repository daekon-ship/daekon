"""G-Factor – 5. kör: szélrózsa-irány, 8 kidolgozott fajta (2026.12.11.)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from premium import defs, facet_point, ticks, arc_text, bodoniG, P
from premium2 import sub, ids
from premium3 import laurel, medal, guilloche
from glyphs import text_path
MAN='manrope-var.woff'
C=(50,50)
def pts8(c,fg,dk,L,W):  # mellékágak
    return ''.join(facet_point(c,a,L,W,fg,sub(dk)) for a in (22.5,67.5,112.5,157.5,202.5,247.5,292.5,337.5))
def main4(c,fg,dk,A,Ad,L,W,gold=(270,)):
    return ''.join(facet_point(c,a,L,W,(A if a in gold else fg),(Ad if a in gold else sub(dk))) for a in (0,90,180,270))
def inter(c,fg,dk,L,W,skip=(-45,)):
    return ''.join(facet_point(c,a,L,W,fg,sub(dk)) for a in (45,135,225,315) if a-360 not in skip and a not in skip)

def s1(fg,bg,dk,u='s1'):  # Tengerészeti szélrózsa: 32 ág, kettős fokbeosztásos gyűrű
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<circle cx="50" cy="50" r="46" fill="none" stroke="{A}" stroke-width="1.2"/><circle cx="50" cy="50" r="43" fill="none" stroke="{fg}" stroke-width=".45"/>'
    o+=ticks(C,46,43,2,10,fg,wmin=.22,wmaj=.5,skip=lambda a:312<=a<=318)
    o+=''.join(facet_point(C,11.25+22.5*i,18,1.4,fg,sub(dk)) for i in range(16))
    o+=pts8(C,fg,dk,25,2.6)+inter(C,fg,dk,32,4.6)+main4(C,fg,dk,A,Ad,42,6.4,gold=())
    o+=facet_point(C,-45,52,6.8,A,Ad)
    return o+medal(fg,bg,A,14.5,20)
def s2(fg,bg,dk,u='s2'):  # Arany égtájak, a gyűrűt áttörő kiút-ág
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<circle cx="50" cy="50" r="36" fill="none" stroke="{A}" stroke-width=".9"/>'
    o+=pts8(C,fg,dk,24,2.8)+inter(C,fg,dk,30,5)+main4(C,fg,dk,A,Ad,42,6.6,gold=(0,90,180,270))
    x,y=P(36,-45); o+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="{bg}"/>'
    o+=facet_point(C,-45,50,7.2,A,Ad)
    return o+medal(fg,bg,A,16,22)
def s3(fg,bg,dk,u='s3'):  # Feliratos szélrózsa-pecsét
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<circle cx="50" cy="50" r="48" fill="none" stroke="{fg}" stroke-width="1.3"/><circle cx="50" cy="50" r="46.3" fill="none" stroke="{A}" stroke-width=".5"/>'
    o+=arc_text('G-FACTOR',5.4,2.2,40.8,True,fg)+arc_text('KÖNYVELÉS · GÖDÖLLŐ',4.3,1.0,44.2,False,fg)
    for a in (180,0): x,y=P(42.6,a); o+=''.join(facet_point((x,y),b,2.4,.9,A,Ad) for b in (0,90,180,270))
    o+=f'<circle cx="50" cy="50" r="38.4" fill="none" stroke="{fg}" stroke-width=".5"/>'
    o+=pts8(C,fg,dk,20,2.2)+inter(C,fg,dk,26,4)+main4(C,fg,dk,A,Ad,34,5.4)
    x,y=P(38.4,-45); o+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.4" fill="{bg}"/>'
    o+=facet_point(C,-45,52,5.8,A,Ad)
    return o+medal(fg,bg,A,12.5,17.5)
def s4(fg,bg,dk,u='s4'):  # Nagy G előtérben, finom arany szélrózsa mögötte
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<g opacity=".95">'+''.join(facet_point(C,a,46 if a%90==0 else 30,3.4 if a%90==0 else 2.4,A,Ad) for a in range(0,360,45) if a!=315)+'</g>'
    o+=f'<circle cx="50" cy="50" r="27" fill="{bg}"/><circle cx="50" cy="50" r="27" fill="none" stroke="{A}" stroke-width=".8"/>'
    o+=facet_point(C,-45,52,5,A,Ad)
    o+=f'<circle cx="50" cy="50" r="24" fill="{bg}"/>'
    return o+bodoniG(fg,S=37,cx=50.6,cy=50.6)
def s5(fg,bg,dk,u='s5'):  # Sötétkék érme arany szélrózsával
    k,A,Ad,N=ids(u,dk); o=defs(k,dk); deep='#0E1F35' if not dk else '#0B192B'
    o+=f'<circle cx="50" cy="50" r="47" fill="{N if not dk else deep}"/><circle cx="50" cy="50" r="47" fill="none" stroke="{A}" stroke-width="2"/><circle cx="50" cy="50" r="43.5" fill="none" stroke="{A}" stroke-width=".5"/>'
    o+=ticks(C,43,40.5,5,45,A,wmin=.25,wmaj=.5)
    o+=''.join(facet_point(C,a,22,2.4,A,Ad) for a in (22.5,67.5,112.5,157.5,202.5,247.5,292.5,337.5))
    o+=''.join(facet_point(C,a,28,4.2,'#FFFFFF',sub(True)) for a in (45,135,225))
    o+=''.join(facet_point(C,a,38,6,A,Ad) for a in (0,90,180,270))
    o+=facet_point(C,-45,46,6.4,A,Ad)
    return o+f'<circle cx="50" cy="50" r="15" fill="#FFFFFF"/><circle cx="50" cy="50" r="15" fill="none" stroke="{A}" stroke-width="1.4"/>'+bodoniG('#132A45',S=20.5,cx=50.4,cy=50.3)
def s6(fg,bg,dk,u='s6'):  # Vezércsillag: négyágú arany csillag, megnyúlt ÉK-i sugárral
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=''.join(facet_point(C,a,36,7.6,fg,sub(dk)) for a in (0,90,180,270))
    o+=''.join(facet_point(C,a,17,3.2,A,Ad) for a in (45,135,225))
    o+=facet_point(C,-45,50,7.2,A,Ad)
    return o+medal(fg,bg,A,14.5,20)
def s7(fg,bg,dk,u='s7'):  # Szélrózsa babérkoszorúval
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=laurel(-1,R=44,a0=70,a1=168,n=12,col=A,col2=Ad)+laurel(1,R=44,a0=70,a1=168,n=12,col=A,col2=Ad)
    o+=pts8(C,fg,dk,22,2.6)+inter(C,fg,dk,28,4.6)+main4(C,fg,dk,A,Ad,38,6.2)
    o+=facet_point(C,-45,48,6.6,A,Ad)
    return o+medal(fg,bg,A,14.5,20)
def s8(fg,bg,dk,u='s8'):  # Guilloché-alapú szélrózsa
    k,A,Ad,N=ids(u,dk); o=defs(k,dk)
    o+=f'<circle cx="50" cy="50" r="38" fill="none" stroke="{A}" stroke-width="1"/>'
    o+=f'<g opacity=".5">'+guilloche(C,22,14,40,A,w=.16)+'</g>'
    o+=pts8(C,fg,dk,24,2.6)+inter(C,fg,dk,30,4.6)+main4(C,fg,dk,A,Ad,44,6.4)
    o+=facet_point(C,-45,52,6.8,A,Ad)
    return o+medal(fg,bg,A,14.5,20)
VARS=[('1 · Tengerészeti, 32 ágú',s1),('2 · Arany égtájak, kitörő ág',s2),('3 · Feliratos pecsét',s3),('4 · Nagy G, arany rózsa mögötte',s4),
      ('5 · Sötétkék érme',s5),('6 · Vezércsillag',s6),('7 · Babérkoszorúval',s7),('8 · Guilloché alappal',s8)]
