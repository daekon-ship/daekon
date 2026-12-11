"""G-Factor – 2. kör: 10 iránytű + 10 út változat (2026.12.11.), a 09 Iránytű-G és a 20 Út-G alapján."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from koncepciok20 import P, arcd, stroke, ringG, glyph, BODONI

# ---------- iránytű elemek ----------
def needle(fg,ac,bg,ang=-42,L1=47,L2=19,W=4.8,c=(50,50),split=True,tail=True,pivot=True):
    tx,ty=P(L1,ang,c); bx,by=P(L2,ang+180,c); lx,ly=P(W,ang-90,c); rx,ry=P(W,ang+90,c); cx,cy=c
    o=f'<path d="M{tx:.2f} {ty:.2f} L{lx:.2f} {ly:.2f} L{cx} {cy} Z" fill="{ac}"/>'
    o+=f'<path d="M{tx:.2f} {ty:.2f} L{rx:.2f} {ry:.2f} L{cx} {cy} Z" fill="{ac}" {"opacity=\".72\"" if split else ""}/>'
    if tail:
        o+=f'<path d="M{bx:.2f} {by:.2f} L{lx:.2f} {ly:.2f} L{cx} {cy} Z" fill="{fg}"/><path d="M{bx:.2f} {by:.2f} L{rx:.2f} {ry:.2f} L{cx} {cy} Z" fill="{fg}" {"opacity=\".7\"" if split else ""}/>'
    if pivot: o+=f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="{bg}"/>'
    return o
def gC(fg,R=34,sw=10.5,a0=-6,a1=-62,bar_x=68): return ringG(fg,R=R,sw=sw,a0=a0,a1=a1,bar_x=bar_x)

def i01(fg,ac,bg): return gC(fg)+needle(fg,ac,bg)
def i02(fg,ac,bg):  # szélrózsa: négyágú csillag, az ÉK-i ág hosszú és arany
    o=gC(fg,R=35,sw=9)
    for a,L,col in ((-135,15,fg),(135,15,fg),(45,15,fg)):
        o+=needle(fg,col,bg,ang=a,L1=L,L2=0.1,W=3.6,tail=False,pivot=False)
    return o+needle(fg,ac,bg,ang=-45,L1=46,L2=0.1,W=4.2,tail=False)
def i03(fg,ac,bg):  # négy finom égtáj-jel a gyűrűn belül
    o=gC(fg)
    for a in (90,180,270):
        x1,y1=P(23.5,a); x2,y2=P(19,a); o+=stroke(f'M{x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f}',fg,1.8)
    return o+needle(fg,ac,bg)
def i04(fg,ac,bg):  # északi arany háromszög a gyűrű tetején + tű
    o=gC(fg)
    o+=f'<path d="M50 4.5 L54.5 12.5 L45.5 12.5 Z" fill="{ac}"/>'
    return o+needle(fg,ac,bg)
def i05(fg,ac,bg):  # klasszikus Bodoni G, karcsú hosszú tű
    d,(l,t,r,b)=glyph(BODONI,700,'G',80,cx=46,cy=50)
    return f'<path d="{d}" fill="{fg}"/>'+needle(fg,ac,bg,ang=-40,L1=50,L2=14,W=3.4,c=(42,52))
def i06(fg,ac,bg):  # belső vékony keret (műszerlap) + tű
    o=gC(fg,R=36,sw=8)+stroke(arcd(26,0,359.9),fg,0.9)
    return o+needle(fg,ac,bg,L1=46)
def i07(fg,ac,bg):  # teljesen arany rombusz-tű, kis sötét farok nélkül
    return gC(fg)+needle(fg,ac,bg,ang=-42,L1=46,L2=10,W=5.4,tail=False,split=True)
def i08(fg,ac,bg):  # sötétkék jelvény, benne fehér G, arany tű
    o=f'<rect x="4" y="4" width="92" height="92" rx="16" fill="{fg}"/>'
    return o+gC(bg,R=28,sw=9,bar_x=63)+needle(bg,ac,fg,ang=-42,L1=40,L2=15,W=4.2)
def i09(fg,ac,bg):  # tű függőlegesen: felfelé, a G nyílása felül
    o=ringG(fg,R=34,sw=10.5,a0=24,a1=-66,bar_x=66)
    return o+needle(fg,ac,bg,ang=-74,L1=46,L2=17,W=4.6)
def i10(fg,ac,bg):  # iránytű + út: a tű egy kifutó úton mutat előre
    o=gC(fg,R=34,sw=10.5)
    o+=stroke('M70 28 C 78 22, 88 18, 99 16',fg,7,cap='butt')+stroke('M70 28 C 78 22, 88 18, 99 16',ac,1.1,extra='stroke-dasharray="2.4 2"')
    return o+needle(fg,ac,bg,ang=-40,L1=27,L2=15,W=4.4)

# ---------- út elemek ----------
def road_pts(R=32,end=284,ex=(32,-14),k1=12,k2=12,start_x=52,n_arc=200):
    pts=[(start_x+i*(50+R-start_x)/30,50.0) for i in range(30)]
    for i in range(n_arc+1):
        a=math.radians(end*i/n_arc); pts.append((50+R*math.cos(a),50+R*math.sin(a)))
    t=math.radians(end); x1,y1=pts[-1]; tx,ty=-math.sin(t),math.cos(t)
    L=math.hypot(*ex); ux,uy=ex[0]/L,ex[1]/L; X3,Y3=x1+ex[0],y1+ex[1]
    c1=(x1+tx*k1,y1+ty*k1); c2=(X3-ux*k2,Y3-uy*k2)
    for i in range(1,61):
        u=i/60; m=1-u
        pts.append((m**3*x1+3*m*m*u*c1[0]+3*m*u*u*c2[0]+u**3*X3, m**3*y1+3*m*m*u*c1[1]+3*m*u*u*c2[1]+u**3*Y3))
    return pts
def poly(pts): return 'M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)
def ribbon(pts,w0,w1,ease=1.0):
    L=[0]
    for i in range(1,len(pts)): L.append(L[-1]+math.dist(pts[i-1],pts[i]))
    T=L[-1]; lf=[]; rt=[]
    for i,(x,y) in enumerate(pts):
        a=pts[max(i-1,0)]; b=pts[min(i+1,len(pts)-1)]; dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or 1
        nx,ny=-dy/d,dx/d; w=w0+(w1-w0)*((L[i]/T)**ease)
        lf.append((x+nx*w/2,y+ny*w/2)); rt.append((x-nx*w/2,y-ny*w/2))
    return poly(lf+rt[::-1])+' Z'
def road(fg,ac,bg,W=12,dash='3 2.4',lw=1.5,cap=True,**kw):
    pts=road_pts(**kw); d=poly(pts)
    o=stroke(d,fg,W,join='round')
    if dash is not None: o+=stroke(d,ac,lw,extra=(f'stroke-dasharray="{dash}"' if dash else ''))
    if cap: o+=f'<circle cx="{pts[0][0]:.2f}" cy="50" r="{W/2:.2f}" fill="{fg}"/>'
    return o
def u01(fg,ac,bg): return road(fg,ac,bg)
def u02(fg,ac,bg): return road(fg,ac,bg,dash='',lw=1.4)                           # folytonos arany felezővonal
def u03(fg,ac,bg):  # perspektíva: az út a kifutás felé keskenyedik
    pts=road_pts(ex=(36,-18),start_x=54); o=f'<path d="{ribbon(pts,14,2.2,1.8)}" fill="{fg}"/><circle cx="54" cy="50" r="7" fill="{fg}"/>'
    return o+stroke(poly(pts[:-12]),ac,1.3,extra='stroke-dasharray="3 2.4"')
def u04(fg,ac,bg):  # a kifutó szakasz aranyban – az út a megoldás felé
    pts=road_pts(); k=231
    return stroke(poly(pts[:k+1]),fg,12,join='round')+stroke(poly(pts[k:]),ac,12)+f'<circle cx="52" cy="50" r="6" fill="{fg}"/>'+stroke(poly(pts[:k]),bg,1.2,extra='stroke-dasharray="3 2.4"')
def u05(fg,ac,bg):  # kontúros út: két szélvonal, köztük arany szaggatott vonal
    d=poly(road_pts())
    return stroke(d,fg,13,join='round')+stroke(d,bg,9,join='round')+stroke(d,ac,1.4,extra='stroke-dasharray="3 2.4"')
def u06(fg,ac,bg): return road(fg,ac,bg,W=8,lw=1.1,dash='2.4 2')                  # karcsúbb, elegánsabb
def u07(fg,ac,bg):  # sötétkék körjelvényben fehér út
    o=f'<circle cx="50" cy="50" r="47" fill="{fg}"/>'
    pts=[(x*0.78+11,y*0.78+11) for x,y in road_pts(ex=(26,-12))]
    o+=f'<defs><clipPath id="k7{bg[1:]}"><circle cx="50" cy="50" r="47"/></clipPath></defs>'
    return o+f'<g clip-path="url(#k7{bg[1:]})">'+stroke(poly(pts),bg,9.5,join='round')+stroke(poly(pts),ac,1.2,extra='stroke-dasharray="2.4 1.9"')+'</g>'
def u08(fg,ac,bg):  # az út a horizontig fut, ahol arany pont (cél) vár
    o=road(fg,ac,bg,ex=(28,-10))
    return o+f'<circle cx="95" cy="{road_pts(ex=(28,-10))[-1][1]-1:.2f}" r="4" fill="{ac}"/>'
def u09(fg,ac,bg):  # út + iránytű a G közepén
    o=road(fg,ac,bg,W=11)
    return o+needle(fg,ac,bg,ang=-40,L1=16,L2=8,W=3.2,c=(44,50))
def u10(fg,ac,bg):  # kiindulópont: arany pont a szár elején, onnan indul az út
    o=road(fg,ac,bg,cap=False)
    return o+f'<circle cx="52" cy="50" r="6.2" fill="{ac}"/>'

CONCEPTS=[
 (i01,'Iránytű-G – alap','A tű a G nyílásán át mutat kifelé.'),
 (i02,'Szélrózsa-G','Négyágú szélrózsa, az arany ág mutatja a kiutat.'),
 (i03,'Iránytű égtáj-jelekkel','Három finom égtáj-jel a gyűrű belsejében.'),
 (i04,'Iránytű északi jellel','Arany háromszög jelöli az északot a G tetején.'),
 (i05,'Klasszikus iránytű-G','Elegáns talpas G, karcsú arany tűvel.'),
 (i06,'Műszerlap','Vékony belső kör, mint egy iránytű számlapja.'),
 (i07,'Arany tű','Teljesen arany, farok nélküli tű.'),
 (i08,'Iránytű jelvény','Sötétkék jelvényben fehér G, arany tű.'),
 (i09,'Felfelé mutató iránytű','A G nyílása felül, a tű egyenesen felfelé mutat.'),
 (i10,'Iránytű + út','A tű egy kifutó út irányába mutat.'),
 (u01,'Út-G – alap','Maga a G egy út, szaggatott felezővonallal.'),
 (u02,'Út-G folytonos vonallal','Folytonos arany felezővonal.'),
 (u03,'Perspektivikus út','Az út a kifutás felé elkeskenyedik – a távolba vezet.'),
 (u04,'Aranyba futó út','A kifutó szakasz aranyszínű: ott a megoldás.'),
 (u05,'Kontúros út','Két szélvonal között arany felezővonal.'),
 (u06,'Karcsú út','Vékonyabb, elegánsabb út.'),
 (u07,'Út jelvényben','Sötétkék körben fehér út.'),
 (u08,'Út a célig','Az út végén arany pont: a cél.'),
 (u09,'Út + iránytű','Az út közepén iránytű mutatja az irányt.'),
 (u10,'Kiindulópont','Arany pont a szár elején: innen indul az út.'),
]
