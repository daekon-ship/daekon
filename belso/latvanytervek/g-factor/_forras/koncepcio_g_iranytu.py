import math
def P(R,a,c=(50,50)): t=math.radians(a); return c[0]+R*math.cos(t), c[1]+R*math.sin(t)
# ---- Iránytű-G
def iranytu(fg,ac,bg,R=34,sw=10.5,a0=-6,a1=-62,needle=True,ticks=True):
    xa,ya=P(R,a0); xb,yb=P(R,a1)
    o=f'<path d="M{xa:.2f} {ya:.2f} A{R} {R} 0 1 1 {xb:.2f} {yb:.2f}" fill="none" stroke="{fg}" stroke-width="{sw}"/>'
    o+=f'<rect x="69" y="{ya-sw/2+0.4:.2f}" width="{50+R+sw/2-64:.2f}" height="{sw-0.8:.2f}" fill="{fg}"/>'
    if ticks:  # finom beosztás a gyűrű belső oldalán
        for a in range(0,360,30):
            if -66<=((a+180)%360-180)<=-2: continue
            x1,y1=P(R-sw/2-2.2,a); x2,y2=P(R-sw/2-5.2 if a%90==0 else R-sw/2-3.8,a)
            o+=f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{fg}" stroke-width="{1.2 if a%90==0 else .8}"/>'
    if needle:
        ang=-42  # a nyílás közepe felé
        L1,L2,W=47,19,4.8
        tx,ty=P(L1,ang); bx,by=P(L2,ang+180); lx,ly=P(W,ang-90); rx,ry=P(W,ang+90)
        o+=f'<path d="M{tx:.2f} {ty:.2f} L{lx:.2f} {ly:.2f} L50 50 Z" fill="{ac}"/><path d="M{tx:.2f} {ty:.2f} L{rx:.2f} {ry:.2f} L50 50 Z" fill="{ac}" opacity=".78"/>'
        o+=f'<path d="M{bx:.2f} {by:.2f} L{lx:.2f} {ly:.2f} L50 50 Z" fill="{fg}"/><path d="M{bx:.2f} {by:.2f} L{rx:.2f} {ry:.2f} L50 50 Z" fill="{fg}" opacity=".75"/>'
        o+=f'<circle cx="50" cy="50" r="2.6" fill="{bg}"/><circle cx="50" cy="50" r="1.3" fill="{ac}"/>'
    return o
# ---- Kivájt út: tömör kör, benne G alakú csatorna a középtől a szélig
def kivajt(fg,ac,bg,ch=7.5):
    o=f'<circle cx="50" cy="50" r="46" fill="{fg}"/>'
    R=24
    xs,ys=P(R,0); xe,ye=P(R,295); t=math.radians(295); tx,ty=-math.sin(t),math.cos(t)
    # csatorna: középről jobbra (G szára), körív, majd kifut a kör szélén túlra
    d=f'M50 50 H{xs:.2f} A{R} {R} 0 1 1 {xe:.2f} {ye:.2f} L{xe+tx*40:.2f} {ye+ty*40:.2f}'
    o+=f'<path d="{d}" fill="none" stroke="{bg}" stroke-width="{ch}" stroke-linejoin="round"/>'
    o+=f'<circle cx="50" cy="50" r="{ch*0.5:.2f}" fill="{ac}"/>'
    o+=f'<path d="{d}" fill="none" stroke="{ac}" stroke-width="1.1" stroke-dasharray="0.1 2.6" stroke-linecap="round"/>'
    return f'<defs><clipPath id="cl{fg[1:]}"><circle cx="50" cy="50" r="46"/></clipPath></defs><g clip-path="url(#cl{fg[1:]})">{o}</g><circle cx="50" cy="50" r="46" fill="none" stroke="{fg}" stroke-width="0"/>'
cs=[('Iránytű-G, beosztás nélkül',lambda f,a,b:iranytu(f,a,b,ticks=False))]
h='<body style="margin:0;background:#FAF9F6;font:600 14px Georgia;color:#132A45">'
for n,f in cs:
    h+=f'<div style="display:inline-block;vertical-align:top;margin:10px;width:380px;text-align:center"><svg viewBox="0 0 100 100" width="260" height="260" style="background:#fff">{f("#132A45","#A88A58","#FFFFFF")}</svg><svg viewBox="0 0 100 100" width="100" height="100" style="background:#132A45;margin-left:8px">{f("#FFFFFF","#C2A578","#132A45")}</svg><br><svg viewBox="0 0 100 100" width="32" height="32">{f("#132A45","#A88A58","#FAF9F6")}</svg><br>{n}</div>'
open('/tmp/uj.html','w').write(h+'</body>')
import sys; sys.path.insert(0,'.')
from glyphs import text_path
def M(fg,ac,bg): return iranytu(fg,ac,bg,ticks=False)
def lock(fg,ac,bg,sub):
    d,w=text_path('lora-var.woff',600,'G-Factor',30,112,54)
    d2,w2=text_path('manrope-var.woff',600,'KÖNYVELÉS · GÖDÖLLŐ',8.2,113,70,tracking=2.2)
    return f'{M(fg,ac,bg)}<path d="{d}" fill="{fg}"/><path d="{d2}" fill="{sub}"/>'
h=('<body style="margin:0;width:1200px;height:760px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:380px 324px 56px;font-family:Georgia,serif">'
   f'<div style="background:#FFFFFF;display:grid;place-items:center"><svg viewBox="0 0 100 100" width="300" height="300">{M("#132A45","#A88A58","#FFFFFF")}</svg></div>'
   f'<div style="background:#132A45;display:grid;place-items:center"><svg viewBox="0 0 100 100" width="300" height="300">{M("#FFFFFF","#C2A578","#132A45")}</svg></div>'
   f'<div style="background:#FAF9F6;display:grid;place-items:center;border-top:1px solid #DCE2EA"><svg viewBox="0 6 250 88" width="520" height="183">{lock("#132A45","#A88A58","#FAF9F6","#56657A")}</svg></div>'
   f'<div style="background:#0E1F35;display:grid;place-items:center"><svg viewBox="0 6 250 88" width="520" height="183">{lock("#FFFFFF","#C2A578","#0E1F35","#C9CFD8")}</svg></div>'
   '<div style="grid-column:1/3;background:#0E1F35;color:#C9CFD8;display:flex;justify-content:space-between;align-items:center;padding:0 28px;font-size:17px"><b style="color:#C2A578">G · Iránytű-G – a tű a G nyílásán át mutatja az utat</b><span>G-Factor · logókoncepció</span></div></body>')
open('/tmp/ujprev.html','w').write(h)
