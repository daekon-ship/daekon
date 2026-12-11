"""G-Factor – prémium jelek (3. kör): kidolgozott iránytű- és út-emblémák."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from koncepciok20 import P, arcd, stroke, glyph, BODONI
from glyphs import text_path
MAN='manrope-var.woff'

def defs(u, dark):
    g1,g2,g3=('#F1E2C2','#C9A86E','#8C6B3A') if not dark else ('#F6EBD2','#D4B57E','#9C7A45')
    n1,n2=('#1E3A5F','#0E1F35') if not dark else ('#2B4C75','#16304F')
    return (f'<defs><linearGradient id="au{u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{g1}"/><stop offset=".55" stop-color="{g2}"/><stop offset="1" stop-color="{g3}"/></linearGradient>'
            f'<linearGradient id="ad{u}" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{g2}"/><stop offset="1" stop-color="{g3}"/></linearGradient>'
            f'<linearGradient id="nv{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{n1}"/><stop offset="1" stop-color="{n2}"/></linearGradient></defs>')
def facet_point(c,ang,L,W,light,dark,base=0.0):
    tx,ty=P(L,ang,c); lx,ly=P(W,ang-90,c); rx,ry=P(W,ang+90,c); cx,cy=c
    if base: cx,cy=P(base,ang,c)
    return (f'<path d="M{tx:.2f} {ty:.2f} L{lx:.2f} {ly:.2f} L{c[0]:.2f} {c[1]:.2f} Z" fill="{light}"/>'
            f'<path d="M{tx:.2f} {ty:.2f} L{rx:.2f} {ry:.2f} L{c[0]:.2f} {c[1]:.2f} Z" fill="{dark}"/>')
def ticks(c,r_out,r_in,step,major,col,wmin=.35,wmaj=.7,skip=None):
    o=''
    for a in range(0,360,step):
        if skip and skip(a): continue
        big=a%major==0
        x1,y1=P(r_out,a,c); x2,y2=P(r_in if big else (r_out+r_in)/2+ (r_out-r_in)*0.15,a,c)
        o+=f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{col}" stroke-width="{wmaj if big else wmin}"/>'
    return o
def arc_text(text,size,tr,R,top,color,c=(50,50),w=700):
    ws=[text_path(MAN,w,ch,size,0,0)[1] if ch!=' ' else size*0.3 for ch in text]
    L=sum(ws)+tr*(len(text)-1); out=''; pos=0
    for ch,wd in zip(text,ws):
        mid=pos+wd/2-L/2
        if ch!=' ':
            d,_=text_path(MAN,w,ch,size,-wd/2,0)
            th=(mid/R*180/math.pi) if top else (180-mid/R*180/math.pi)
            out+=f'<path transform="translate({c[0]} {c[1]}) rotate({th:.2f}) translate(0 {-R:.2f}){"" if top else " rotate(180)"}" d="{d}" fill="{color}"/>'
        pos+=wd+tr
    return out
def bodoniG(col,S=46,cx=50,cy=50,outline=None,ow=1.6):
    d,_=glyph(BODONI,760,'G',S,cx=cx,cy=cy)
    o=f'<path d="{d}" fill="none" stroke="{outline}" stroke-width="{ow}" stroke-linejoin="round"/>' if outline else ''
    return o+f'<path d="{d}" fill="{col}"/>'

# ---------- P1 Iránytű-pecsét: fokbeosztás, szélrózsa, Bodoni G, a kiút-ág áttöri a keretet ----------
def p1(fg,ac,bg,dark=False,u='1'):
    c=(50,50); A=f'url(#au{u}{int(dark)})'; Ad=f'url(#ad{u}{int(dark)})'
    o=defs(u+str(int(dark)),dark)
    o+=f'<circle cx="50" cy="50" r="47.5" fill="none" stroke="{fg}" stroke-width="1.3"/><circle cx="50" cy="50" r="45.6" fill="none" stroke="{fg}" stroke-width=".45"/>'
    o+=ticks(c,45,41,3,15,fg,skip=lambda a: 300<=a<=330)
    o+=f'<circle cx="50" cy="50" r="39.6" fill="none" stroke="{fg}" stroke-width=".45"/>'
    for a in (0,90,180):  # mellék-égtájak sötéten
        o+=facet_point(c,a,30,4.2,fg,fg if dark else '#2B4C75')
    for a in (45,135,225,315):
        o+=facet_point(c,a,17,3,fg,'#2B4C75' if not dark else '#9FB0C6')
    o+=facet_point(c,270,30,4.2,Ad,A)
    # a kiút: arany ág ÉK felé, áttöri a pecsét keretét (a korong és a G alatta indul)
    o+=f'<circle cx="{P(43,-45)[0]:.2f}" cy="{P(43,-45)[1]:.2f}" r="6.5" fill="{bg}"/>'
    o+=facet_point(c,-45,57,5.2,A,Ad)
    o+=f'<circle cx="50" cy="50" r="15.5" fill="{bg}"/><circle cx="50" cy="50" r="15.5" fill="none" stroke="{A}" stroke-width="1.1"/>'
    o+=bodoniG(fg,S=22.5,cx=50.4,cy=50.3)
    return o
# ---------- P2 Szélrózsa-monogram: nagy fazettás szélrózsa, középen fehér korong és G ----------
def p2(fg,ac,bg,dark=False,u='2'):
    c=(50,50); A=f'url(#au{u}{int(dark)})'; Ad=f'url(#ad{u}{int(dark)})'
    o=defs(u+str(int(dark)),dark)
    for a in (22.5,67.5,112.5,157.5,202.5,247.5,292.5,337.5):
        o+=facet_point(c,a,24,3,fg,'#2B4C75' if not dark else '#9FB0C6')
    for a in (0,90,180,270):
        o+=facet_point(c,a,40,7,fg,'#2B4C75' if not dark else '#9FB0C6')
    o+=facet_point(c,-45,48,7.5,A,Ad)
    for a in (45,135,225):
        o+=facet_point(c,a,30,5.5,fg,'#2B4C75' if not dark else '#9FB0C6')
    o+=f'<circle cx="50" cy="50" r="17" fill="{bg}"/><circle cx="50" cy="50" r="17" fill="none" stroke="{A}" stroke-width="1.4"/><circle cx="50" cy="50" r="14.6" fill="none" stroke="{fg}" stroke-width=".4"/>'
    return o+bodoniG(fg,S=23.5,cx=50.3,cy=50.2)
# ---------- P3 Útcímer: pajzs, perspektivikus út a horizontig, felkelő nap, G ----------
def p3(fg,ac,bg,dark=False,u='3'):
    A=f'url(#au{u}{int(dark)})'; N=f'url(#nv{u}{int(dark)})'
    o=defs(u+str(int(dark)),dark)
    sh='M50 4 L88 15 V46 C88 72 70 88 50 96 C30 88 12 72 12 46 V15 Z'
    o+=f'<path d="{sh}" fill="{N if not dark else "#0B192B"}"/><path d="{sh}" fill="none" stroke="{A}" stroke-width="1.6"/>'
    o+=f'<path d="M50 8.6 L84.4 18.4 V46 C84.4 69.6 68 84.2 50 91.6 C32 84.2 15.6 69.6 15.6 46 V18.4 Z" fill="none" stroke="{A}" stroke-width=".45"/>'
    o+=f'<defs><clipPath id="cs{u}{int(dark)}"><path d="M50 8.6 L84.4 18.4 V46 C84.4 69.6 68 84.2 50 91.6 C32 84.2 15.6 69.6 15.6 46 V18.4 Z"/></clipPath></defs><g clip-path="url(#cs{u}{int(dark)})">'
    hy=58
    o+=f'<path d="M{50-6.5} {hy} A6.5 6.5 0 0 1 {50+6.5} {hy} Z" fill="{A}"/>'
    for a in range(195,350,15):
        x1,y1=P(9,a,(50,hy)); x2,y2=P(40,a,(50,hy)); o+=f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{A}" stroke-width=".35"/>'
    o+=f'<line x1="10" y1="{hy}" x2="90" y2="{hy}" stroke="{A}" stroke-width=".7"/>'
    o+=f'<path d="M48.6 {hy} L51.4 {hy} L66 96 L34 96 Z" fill="{A}"/>'
    for i in range(6):
        y0=hy+3+i*i*1.15+i*2.4; h=1.2+i*0.75; w=0.35+i*0.22
        o+=f'<rect x="{50-w/2:.2f}" y="{y0:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{"#0E1F35" if not dark else "#0B192B"}"/>'
    o+='</g>'
    o+=bodoniG('#FFFFFF',S=27,cx=50.5,cy=33)
    return o
# ---------- P4 Fazettás G: metszett felületű G, a kifutó vége arany drágakőként ----------
def p4(fg,ac,bg,dark=False,u='4'):
    A=f'url(#au{u}{int(dark)})'
    o=defs(u+str(int(dark)),dark)
    Ro,Ri,Rm=40,26,33
    l1,l2=('#1E3A5F','#132A45') if not dark else ('#FFFFFF','#C9D3E0')
    segs=list(range(0,300,30))+[300]
    a_list=[-2]+[a for a in range(28,300,30)]+[298]
    pts_o=[P(Ro,a) for a in a_list]; pts_i=[P(Ri,a) for a in a_list]; pts_m=[P(Rm,a) for a in a_list]
    for k in range(len(a_list)-1):
        o+=f'<path d="M{pts_o[k][0]:.2f} {pts_o[k][1]:.2f} L{pts_o[k+1][0]:.2f} {pts_o[k+1][1]:.2f} L{pts_m[k+1][0]:.2f} {pts_m[k+1][1]:.2f} L{pts_m[k][0]:.2f} {pts_m[k][1]:.2f} Z" fill="{l1}"/>'
        o+=f'<path d="M{pts_m[k][0]:.2f} {pts_m[k][1]:.2f} L{pts_m[k+1][0]:.2f} {pts_m[k+1][1]:.2f} L{pts_i[k+1][0]:.2f} {pts_i[k+1][1]:.2f} L{pts_i[k][0]:.2f} {pts_i[k][1]:.2f} Z" fill="{l2}"/>'
    # szár, fazettásan
    yo=pts_o[0][1]
    o+=f'<path d="M{pts_o[0][0]:.2f} {yo:.2f} L56 {yo:.2f} L56 {yo+7:.2f} L{pts_m[0][0]:.2f} {pts_m[0][1]:.2f} Z" fill="{l1}"/>'
    o+=f'<path d="M56 {yo+7:.2f} L{pts_m[0][0]:.2f} {pts_m[0][1]:.2f} L{pts_i[0][0]+1:.2f} {yo+14:.2f} L56 {yo+14:.2f} Z" fill="{l2}"/>'
    # arany kifutó drágakő
    e_o,e_m,e_i=pts_o[-1],pts_m[-1],pts_i[-1]; tip=P(50,-48)
    o+=f'<path d="M{e_o[0]:.2f} {e_o[1]:.2f} L{tip[0]+12:.2f} {tip[1]-6:.2f} L{e_m[0]:.2f} {e_m[1]:.2f} Z" fill="{A}"/>'
    o+=f'<path d="M{e_m[0]:.2f} {e_m[1]:.2f} L{tip[0]+12:.2f} {tip[1]-6:.2f} L{e_i[0]:.2f} {e_i[1]:.2f} Z" fill="url(#ad{u}{int(dark)})"/>'
    return o
# ---------- P5 Térbeli Út-G: kiemelkedő út, oldalfallal, arany felezővonal, a végén csillag ----------
def p5(fg,ac,bg,dark=False,u='5'):
    from koncepciok20b import road_pts, poly
    A=f'url(#au{u}{int(dark)})'
    o=defs(u+str(int(dark)),dark)
    pts=road_pts(R=31,ex=(30,-16)); d=poly(pts)
    side='#0B192B' if not dark else '#8FA3BC'; top='#1E3A5F' if not dark else '#FFFFFF'
    o+=f'<g transform="translate(1.6 3)">'+stroke(d,side,12.5,join='round')+f'<circle cx="52" cy="50" r="6.25" fill="{side}"/></g>'
    o+=stroke(d,top,12.5,join='round')+f'<circle cx="52" cy="50" r="6.25" fill="{top}"/>'
    o+=stroke(d,top,12.5,join='round')
    o+=stroke(poly(pts[:-6]),A,1.2,extra='stroke-dasharray="2.8 2.2"')
    ex,ey=pts[-1]
    star=''.join(facet_point((ex+4,ey-3),a,7 if a%90==0 else 3.4,1.5,A,f'url(#ad{u}{int(dark)})') for a in range(0,360,45))
    return o+star
# ---------- P6 Óralap-iránytű: kettős arany keret, perc-beosztás, fazettás tű, É jel ----------
def p6(fg,ac,bg,dark=False,u='6'):
    c=(50,50); A=f'url(#au{u}{int(dark)})'; Ad=f'url(#ad{u}{int(dark)})'
    o=defs(u+str(int(dark)),dark)
    # G mint kettős keretű lünetta
    o+=stroke(arcd(39,-4,-60),fg,9)+stroke(arcd(43.8,-4,-60),A,0.9)+stroke(arcd(34.2,-4,-60),A,0.6)
    ya=P(39,-4)[1]
    o+=f'<rect x="66" y="{ya-4.5:.2f}" width="{50+43.5-66:.2f}" height="9" fill="{fg}"/>'
    o+=ticks(c,32,28.5,6,30,fg,skip=lambda a: 290<=a<=360 or a==0)
    d,w=text_path(MAN,700,'É',5.4,0,0); o+=f'<path d="{text_path(MAN,700,"É",5.4,50-w/2,26.5)[0]}" fill="{fg}"/>'
    o+=facet_point(c,-42,47,4.4,A,Ad)+facet_point(c,138,17,4.4,fg,'#2B4C75' if not dark else '#9FB0C6')
    o+=f'<circle cx="50" cy="50" r="3" fill="{A}"/><circle cx="50" cy="50" r="1.2" fill="{bg}"/>'
    return o
CONCEPTS=[(p1,'Iránytű-pecsét','Fokbeosztásos pecsét, szélrózsa, klasszikus G – az arany kiút-ág áttöri a keretet.'),
          (p2,'Szélrózsa-monogram','Fazettás szélrózsa, középen G; a leghosszabb arany ág a kiút irányába mutat.'),
          (p3,'Útcímer','Pajzs, felkelő nap, a horizontig futó arany út, fölötte a G.'),
          (p4,'Metszett G','Drágakőszerűen fazettált G, a kifutó vége arany.'),
          (p5,'Térbeli Út-G','Kiemelkedő, oldalfalas út-G, arany felezővonallal, a végén csillag.'),
          (p6,'Óralap-iránytű','Kettős arany keret, perc-beosztás, fazettás tű, É jel.')]
