"""G-Factor – 20 logókoncepció a „kivezető, megoldás felé vezető út” gondolatra (2026.12.11.)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glyphs import text_path, bounds
HERE=os.path.dirname(os.path.abspath(__file__))
BODONI=HERE+'/fonts/bodonimoda-var.woff'
LORA_I='/home/claude/daekon/public/latvanytervek/g-factor/fonts/lora-italic-var.woff'

def P(R,a,c=(50,50)): t=math.radians(a); return c[0]+R*math.cos(t), c[1]+R*math.sin(t)
def arcd(R,a0,a1,c=(50,50),cw=True):
    span=(a1-a0)%360 if cw else (a0-a1)%360
    xa,ya=P(R,a0,c); xb,yb=P(R,a1,c)
    return f'M{xa:.2f} {ya:.2f} A{R} {R} 0 {1 if span>180 else 0} {1 if cw else 0} {xb:.2f} {yb:.2f}'
def stroke(d,col,w,cap='butt',join='miter',extra=''):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="{join}" {extra}/>'
def ringG(fg,R=34,sw=11,a0=-6,a1=-55,bar_x=58,bar=True):
    """geometrikus G: gyűrű a jobb felső nyílással + szár"""
    o=stroke(arcd(R,a0,a1),fg,sw)
    if bar:
        ya=P(R,a0)[1]
        o+=f'<rect x="{bar_x}" y="{ya-sw/2+0.3:.2f}" width="{50+R+sw/2-bar_x:.2f}" height="{sw-0.6:.2f}" fill="{fg}"/>'
    return o
def spiral(r0,r1,t0,t1,n=240,c=(50,50)):
    pts=[]
    for i in range(n+1):
        u=i/n; r=r0+(r1-r0)*u; t=t0+(t1-t0)*u; pts.append(P(r,t,c))
    return 'M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)
def glyph(font,w,ch,S,cx=50,cy=50):
    x0,y0,x1,y1,_=bounds(font,w,ch,S); gx=cx-(x0+x1)/2; base=cy-(y0+y1)/2
    d,_=text_path(font,w,ch,S,gx,base); return d,(gx+x0,base+y0,gx+x1,base+y1)

# ---------------- 20 koncepció ----------------
def c01(fg,ac,bg):  # Befelé vezető út: a G szára befelé, a középpontba vezet – ott a megoldás
    o=stroke(arcd(34,-2,-55),fg,10)
    x0,y0=P(34,-2)
    o+=stroke(f'M{x0+5:.2f} {y0:.2f} H54',fg,10)
    o+=f'<circle cx="50" cy="{y0:.2f}" r="7.5" fill="{ac}"/>'
    return o
def c02(fg,ac,bg):  # Kifelé vezető út: a G közepéből arany ösvény fut ki a nyíláson át
    o=ringG(fg,R=34,sw=10,a0=-6,a1=-58,bar_x=60)
    o+=f'<circle cx="46" cy="46" r="4.6" fill="{ac}"/>'
    o+=stroke('M46 46 C 54 40, 62 34, 70 28 S 86 16, 97 12',ac,3,cap='round')
    return o
def c03(fg,ac,bg):  # Szögletes útvesztő-G, arany kiút
    o=stroke('M80 20 H20 V80 H80 V52 H57',fg,7.5)
    o+=stroke('M46 66 H34 V34 H66 V66 H54',fg,3.4)
    o+=stroke('M50 50 V73 H27 V27 H73 V40 H96',ac,2.6,cap='round',join='round')
    return o+f'<circle cx="50" cy="50" r="3.4" fill="{ac}"/>'
def c04(fg,ac,bg):  # Kerek útvesztő: G-gyűrű + belső fal, arany út kifelé
    o=ringG(fg,R=38,sw=7,a0=-4,a1=-58,bar_x=66)
    o+=stroke(arcd(20,205,155),fg,4)
    xa,ya=P(28,180); xb,yb=P(28,-31)
    o+=stroke(f'M50 50 L{xa:.2f} {ya:.2f} A28 28 0 0 1 {xb:.2f} {yb:.2f} L{P(52,-31)[0]:.2f} {P(52,-31)[1]:.2f}',ac,2.6,cap='round',join='round')
    return o+f'<circle cx="50" cy="50" r="3.4" fill="{ac}"/>'
def c05(fg,ac,bg):  # Út a horizont felé: a G szára a horizont, az út a G belsejében fut felé
    o=ringG(fg,R=36,sw=10,a0=-6,a1=-55,bar_x=50)
    hy=P(36,-6)[1]
    o+=f'<path d="M50 {hy+4.5:.2f} L36 79 L58 79 Z" fill="{ac}"/>'
    o+=stroke(f'M50.6 {hy+9:.2f} L49 77',bg,1.4,extra='stroke-dasharray="3 2.2"')
    return o
def c06(fg,ac,bg):  # Boltíves kapu-G: maga a G egy kapu, mögötte fény
    o=f'<path d="M32 80 V44 A18 18 0 0 1 68 44 V80 Z" fill="{ac}"/>'
    o+=stroke('M71 36 A23 23 0 0 0 27 44 V82 H73 V58 H56',fg,9)
    return o
def c07(fg,ac,bg):  # Lépcső-G: a G belsejében arany lépcső vezet fel a nyílásig
    o=ringG(fg,R=35,sw=10,a0=-6,a1=-58,bar_x=62)
    d='M30 72 H38 V64 H46 V56 H54 V48 H62 V40 H70'
    o+=stroke(d,ac,3.4,join='miter')
    o+=stroke('M70 40 L88 26',ac,3.4,cap='round')
    return o
def c08(fg,ac,bg):  # Hegycsúcs: kanyargó ösvény a csúcsra, zászlóval
    o=ringG(fg,R=36,sw=9,a0=-6,a1=-55,bar_x=64)
    o+=f'<path d="M24 74 L46 36 L58 56 L64 48 L76 74 Z" fill="{fg}" opacity=".16"/>'
    o+=stroke('M34 74 L50 66 L40 58 L50 50 L44 42 L46 37',ac,2.4,cap='round',join='round')
    o+=stroke('M46 37 V22',fg,1.6)+f'<path d="M46 22 L57 25.5 L46 29 Z" fill="{ac}"/>'
    return o
def c09(fg,ac,bg):  # Iránytű-G
    o=ringG(fg,R=34,sw=10.5,a0=-6,a1=-62,bar_x=68)
    ang=-42; tx,ty=P(47,ang); bx,by=P(19,ang+180); lx,ly=P(4.8,ang-90); rx,ry=P(4.8,ang+90)
    o+=f'<path d="M{tx:.2f} {ty:.2f} L{lx:.2f} {ly:.2f} L50 50 Z" fill="{ac}"/><path d="M{tx:.2f} {ty:.2f} L{rx:.2f} {ry:.2f} L50 50 Z" fill="{ac}" opacity=".78"/>'
    o+=f'<path d="M{bx:.2f} {by:.2f} L{lx:.2f} {ly:.2f} L50 50 Z" fill="{fg}"/><path d="M{bx:.2f} {by:.2f} L{rx:.2f} {ry:.2f} L50 50 Z" fill="{fg}" opacity=".75"/>'
    return o+f'<circle cx="50" cy="50" r="2.6" fill="{bg}"/>'
def c10(fg,ac,bg):  # Kibomló csomó: a G szára egy hurokból egyenes arany útként fut ki
    o=stroke(arcd(34,4,-55),fg,8)
    x0,y0=P(34,4)
    o+=stroke(f'M{x0:.2f} {y0:.2f} C 84 70, 62 70, 62 58 C 62 46, 76 46, 76 54 C 76 60, 70 58, 74 54',fg,5,cap='round',join='round')
    o+=stroke('M74 54 C 80 48, 86 48, 98 48',ac,5,cap='round')
    return o
def c11(fg,ac,bg):  # Kézírásos G aláírásvonallal: a G-ből kifutó arany vonal
    d,(l,t,r,b)=glyph(LORA_I,600,'G',78,cx=44,cy=46)
    o=f'<path d="{d}" fill="{fg}"/>'
    o+=stroke(f'M{l+4:.2f} {b+6:.2f} C {l+30:.2f} {b+2:.2f}, {r+10:.2f} {b-4:.2f}, 98 {b-16:.2f}',ac,2.4,cap='round')
    return o
def c12(fg,ac,bg):  # Nyílvégű G: a G felső vége nyílként mutat előre
    o=ringG(fg,R=34,sw=10,a0=-6,a1=-50,bar_x=58)
    x,y=P(34,-50); t=math.radians(-50); tx,ty=-math.sin(t),math.cos(t)
    # a nyíl a G vonalának végén, kifelé-felfelé
    ux,uy=0.55,-0.835
    o+=stroke(f'M{x:.2f} {y:.2f} l{ux*14:.2f} {uy*14:.2f}',ac,6)
    hx,hy=x+ux*20,y+uy*20
    o+=f'<path d="M{hx:.2f} {hy:.2f} L{hx-ux*11+uy*7:.2f} {hy-uy*11-ux*7:.2f} L{hx-ux*11-uy*7:.2f} {hy-uy*11+ux*7:.2f} Z" fill="{ac}"/>'
    return o
def c13(fg,ac,bg):  # Napfelkelte a G nyílásában: a szár a horizont
    o=ringG(fg,R=35,sw=10,a0=-6,a1=-58,bar_x=56)
    hy=P(35,-6)[1]-5
    o+=f'<path d="M{66-11} {hy:.2f} A11 11 0 0 1 {66+11} {hy:.2f} Z" fill="{ac}"/>'
    for a in (200,235,270,305,340):
        x1,y1=P(14,a,(66,hy)); x2,y2=P(19,a,(66,hy)); o+=stroke(f'M{x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f}',ac,1.6,cap='round')
    return o
def c14(fg,ac,bg):  # Kulcs-G: a G a kulcs feje, az arany szár a megoldás kulcsa
    o=ringG(fg,R=26,sw=9,a0=-6,a1=-58,bar_x=48)
    ya=P(26,-6)[1]
    o+=f'<rect x="72" y="{ya-2.6:.2f}" width="26" height="5.2" fill="{ac}"/>'
    o+=f'<rect x="84" y="{ya+2.6:.2f}" width="4" height="7" fill="{ac}"/><rect x="92" y="{ya+2.6:.2f}" width="4" height="10" fill="{ac}"/>'
    return o
def c15(fg,ac,bg):  # Pöttyös ösvény célzászlóval
    o=stroke(arcd(34,4,-52),fg,6,cap='round',extra='stroke-dasharray="0.1 9.2"')
    x0,y0=P(34,4)
    o+=stroke(f'M{x0:.2f} {y0:.2f} H58',fg,6,cap='round',extra='stroke-dasharray="0.1 9.2"')
    o+=f'<circle cx="{P(34,-52)[0]:.2f}" cy="{P(34,-52)[1]:.2f}" r="4" fill="{fg}"/>'
    o+=stroke('M54 52 V30',fg,2)+f'<path d="M54 30 L68 34.5 L54 39 Z" fill="{ac}"/>'
    return o
def c16(fg,ac,bg):  # Szalag-G: a G szalagja a végén megtörik, és aranyban felfelé kifut
    o=ringG(fg,R=34,sw=12,a0=-6,a1=-40,bar_x=58)
    x,y=P(34,-40); t=math.radians(-40)
    nx,ny=math.cos(t),math.sin(t)                 # a szalag szélessége mentén (sugárirány)
    dx,dy=0.42,-0.91                               # kifutás iránya
    a1=(x-nx*6,y-ny*6); a2=(x+nx*6,y+ny*6)
    L=26; b1=(a1[0]+dx*L,a1[1]+dy*L); b2=(a2[0]+dx*L,a2[1]+dy*L)
    o+=f'<path d="M{a1[0]:.2f} {a1[1]:.2f} L{a2[0]:.2f} {a2[1]:.2f} L{b2[0]:.2f} {b2[1]:.2f} L{b1[0]:.2f} {b1[1]:.2f} Z" fill="{ac}"/>'
    o+=f'<path d="M{a1[0]:.2f} {a1[1]:.2f} L{a2[0]:.2f} {a2[1]:.2f} L{a1[0]+dx*9:.2f} {a1[1]+dy*9:.2f} Z" fill="{fg}" opacity=".35"/>'
    return o
def c17(fg,ac,bg):  # Pajzs: bizalom; benne a G, az arany út kilép a pajzsból
    o=f'<path d="M50 6 L86 18 V48 C86 72 68 86 50 94 C32 86 14 72 14 48 V18 Z" fill="{fg}"/>'
    o+=ringG(bg,R=20,sw=7,a0=-6,a1=-55,bar_x=50)
    ya=P(20,-6)[1]
    o+=f'<rect x="{50+20+3.5:.2f}" y="{ya-3.2:.2f}" width="{98-73.5:.2f}" height="6.4" fill="{ac}"/>'
    return o
def c18(fg,ac,bg):  # Főkönyvi sorokból G, az arany sor kivezet
    rows=[(18,82),(18,36),(18,36),(18,36,50,82),(18,36,64,82),(18,36,64,82),(18,82)]
    o=''
    for i,r in enumerate(rows):
        y=17+i*10.8
        o+=f'<rect x="{r[0]}" y="{y:.1f}" width="{r[1]-r[0]}" height="5.4" fill="{fg}"/>'
        if len(r)>2:
            col=ac if i==3 else fg; x2=100 if i==3 else r[3]
            o+=f'<rect x="{r[2]}" y="{y:.1f}" width="{x2-r[2]}" height="5.4" fill="{col}"/>'
    return o
def c19(fg,ac,bg):  # Fényrés: sötétkék lapban a G, a nyílásán át fénycsóva tör ki
    o=f'<rect x="6" y="6" width="88" height="88" rx="10" fill="{fg}"/>'
    o+=ringG(bg,R=28,sw=9,a0=-6,a1=-56,bar_x=52)
    x1,y1=P(33,-52); x2,y2=P(33,-10)
    o+=f'<path d="M{x1:.2f} {y1:.2f} L94 12 L94 44 L{x2:.2f} {y2:.2f} Z" fill="{ac}"/>'
    return o
def c20(fg,ac,bg):  # Út-G: maga a G egy út, felezővonallal
    R=32; end=284; x0=50+R
    t=math.radians(end); x1,y1=P(R,end); tx,ty=-math.sin(t),math.cos(t)
    ex=(32,-14); L=math.hypot(*ex); ux,uy=ex[0]/L,ex[1]/L; X3,Y3=x1+ex[0],y1+ex[1]
    d=f'M52 50 H{x0:.2f} A{R} {R} 0 1 1 {x1:.2f} {y1:.2f} C{x1+tx*12:.2f} {y1+ty*12:.2f} {X3-ux*12:.2f} {Y3-uy*12:.2f} {X3-6:.2f} {Y3+2:.2f}'
    return stroke(d,fg,12,join='round')+stroke(d,ac,1.5,extra='stroke-dasharray="3 2.4"')+f'<circle cx="52" cy="50" r="6" fill="{fg}"/>'

CONCEPTS=[
 (c01,'Befelé vezető út','A G szára befelé, a középpontba vezet – ott a megoldás (arany pont).'),
 (c02,'Kifelé vezető ösvény','A G közepéből arany ösvény fut ki a nyíláson át.'),
 (c03,'Szögletes útvesztő-G','A G maga egy útvesztő; az arany ösvény kivezet belőle.'),
 (c04,'Kerek útvesztő','A G gyűrűjében egy belső fal; az arany út középről kivezet.'),
 (c05,'Út a horizont felé','A G szára a horizont; az arany út a G belsejében fut felé.'),
 (c06,'Kapu-G','Maga a G egy boltíves kapu, mögötte arany fény.'),
 (c07,'Lépcső-G','A G belsejében arany lépcső vezet fel és ki a nyíláson.'),
 (c08,'Hegycsúcs','Kanyargó ösvény a csúcsra, a csúcson arany zászló.'),
 (c09,'Iránytű-G','Az arany tű a G nyílásán át mutatja az irányt.'),
 (c10,'Kibomló csomó','A G vonala a végén egy hurokból egyenes arany útként fut ki.'),
 (c11,'Kézírásos G','Dőlt, kézírásos G, belőle kifutó arany vonal – személyes aláírás.'),
 (c12,'Nyílvégű G','A G felső vége arany nyílként mutat előre.'),
 (c13,'Napfelkelte','A G szára a horizont, a nyílásában arany nap kel fel.'),
 (c14,'Kulcs-G','A G a kulcs feje, az arany szár a megoldás kulcsa.'),
 (c15,'Pöttyös ösvény','Pontokból kirakott G, a végén arany célzászló.'),
 (c16,'Szalag-G','A G szalagja a végén megtörik, és aranyban felfelé kifut.'),
 (c17,'Pajzs','Bizalmat sugalló pajzsban a G, az arany út kilép belőle.'),
 (c18,'Főkönyvi sorok','Könyvelői sorokból kirakott G; az arany sor kivezet.'),
 (c19,'Fényrés','Sötétkék lapban a G, a nyílásán át arany fénycsóva tör ki.'),
 (c20,'Út-G','Maga a G egy út, felezővonallal, és kifut a képből.'),
]
