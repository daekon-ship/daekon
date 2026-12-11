import sys, math, os; sys.path.insert(0,'.')
from glyphs import text_path, bounds
B=os.path.abspath('fonts/bodonimoda-var.woff')
x0,y0,x1,y1,_=bounds(B,760,'G',86); gx=50-(x0+x1)/2-6; base=50-(y0+y1)/2
GD,_=text_path(B,760,'G',86,gx,base)
def G(fg): return f'<path d="{GD}" fill="{fg}"/>'
def P(cx,cy,r,a): t=math.radians(a); return cx+r*math.cos(t), cy+r*math.sin(t)
def arc(cx,cy,r,a0,a1,col,w):
    span=(a1-a0)%360; xa,ya=P(cx,cy,r,a0); xb,yb=P(cx,cy,r,a1)
    return f'<path d="M{xa:.2f} {ya:.2f} A{r} {r} 0 {1 if span>180 else 0} 1 {xb:.2f} {yb:.2f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
# A – útvesztő a G belsejében, arany kiút a nyíláson át
def A(fg,ac):
    cx,cy=43,47
    o=G(fg)
    o+=arc(cx,cy,9.4,28,332,fg,1.5)        # külső fal – rés jobbra
    o+=arc(cx,cy,4.6,208,152,fg,1.5)      # belső fal – rés balra
    xa,ya=P(cx,cy,7,180); xb,yb=P(cx,cy,7,0)
    o+=(f'<path d="M{cx} {cy} L{xa:.2f} {ya:.2f} A7 7 0 0 1 {xb:.2f} {yb:.2f} L90 {cy}" fill="none" stroke="{ac}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
    o+=f'<circle cx="{cx}" cy="{cy}" r="1.9" fill="{ac}"/>'
    o+=f'<path d="M86.5 {cy-3.4} L91 {cy} L86.5 {cy+3.4}" fill="none" stroke="{ac}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
    return o
# B – út a horizont felé: a G szárától induló út a távoli fény felé
def Bh(fg,ac):
    o=G(fg); hy=30; vx=90
    o+=f'<line x1="74" y1="{hy}" x2="102" y2="{hy}" stroke="{ac}" stroke-width="1"/>'
    o+=f'<path d="M54 57 L{vx-1} {hy} M80 57 L{vx+1} {hy}" stroke="{ac}" stroke-width="1.5" fill="none"/>'
    o+=f'<path d="M67 57 L{vx} {hy}" stroke="{ac}" stroke-width="1.4" stroke-dasharray="3 2.4" fill="none"/>'
    o+=f'<path d="M{vx-4.4} {hy} A4.4 4.4 0 0 1 {vx+4.4} {hy} Z" fill="{ac}"/>'
    for a in (200,235,270,305,340):
        x1_,y1_=P(vx,hy,6.4,a); x2_,y2_=P(vx,hy,9,a)
        o+=f'<line x1="{x1_:.2f}" y1="{y1_:.2f}" x2="{x2_:.2f}" y2="{y2_:.2f}" stroke="{ac}" stroke-width=".9" stroke-linecap="round"/>'
    return o
# C – a G szára nyílként fut ki
def C(fg,ac):
    o=G(fg)
    o+=f'<rect x="46" y="56.9" width="47" height="1.8" fill="{ac}"/>'
    o+=f'<path d="M87.5 51.8 L94.6 57.8 L87.5 63.8" fill="none" stroke="{ac}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
    return o
# D – ösvény felfelé: kanyargó pontsor a G belsejéből ki és fel, a végén arany csillag
def D(fg,ac):
    o=G(fg)
    path='M40 72 C 30 62, 52 56, 58 48 S 74 30, 90 16'
    o+=f'<circle cx="40" cy="72" r="2" fill="{ac}"/>'
    o+=f'<path d="{path}" fill="none" stroke="{ac}" stroke-width="2" stroke-linecap="round" stroke-dasharray="0.1 3.6"/>'
    o+=f'<path d="M93 7.5 L94.3 11.2 L98 12.5 L94.3 13.8 L93 17.5 L91.7 13.8 L88 12.5 L91.7 11.2 Z" fill="{ac}"/>'
    return o
cs=[('A · Útvesztő, belőle kiút',A),('B · Út a horizont felé',Bh),('C · G, ami nyíllá fut ki',C),('D · Ösvény felfelé',D)]
h='<body style="margin:0;background:#FAF9F6;font:600 15px Georgia,serif;color:#132A45;width:1240px">'
for n,f in cs:
    h+=(f'<div style="display:inline-block;vertical-align:top;margin:8px;width:292px;text-align:center">'
        f'<div style="background:#fff;border:1px solid #DCE2EA;padding:14px"><svg viewBox="4 4 100 92" width="250" height="230">{f("#132A45","#A88A58")}</svg></div>'
        f'<div style="background:#132A45;padding:14px;margin-top:8px"><svg viewBox="4 4 100 92" width="250" height="230">{f("#FFFFFF","#C2A578")}</svg></div>'
        f'<div style="padding:8px 0">{n}</div><svg viewBox="4 4 100 92" width="48" height="44">{f("#132A45","#A88A58")}</svg> <svg viewBox="4 4 100 92" width="24" height="22">{f("#132A45","#A88A58")}</svg></div>')
open('/tmp/c4.html','w').write(h+'</body>')

# egyenkénti előnézetek
for i,(n,f) in enumerate(cs):
    hh=(f'<body style="margin:0;width:1200px;height:640px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 56px;font-family:Georgia,serif">'
        f'<div style="background:#FAF9F6;display:grid;place-items:center"><svg viewBox="4 4 100 92" width="420" height="386">{f("#132A45","#A88A58")}</svg></div>'
        f'<div style="background:#132A45;display:grid;place-items:center"><svg viewBox="4 4 100 92" width="420" height="386">{f("#FFFFFF","#C2A578")}</svg></div>'
        f'<div style="grid-column:1/3;background:#0E1F35;color:#C9CFD8;display:flex;justify-content:space-between;align-items:center;padding:0 28px;font-size:17px"><span><b style="color:#C2A578">{n}</b></span><span>G-Factor · logókoncepció</span></div></body>')
    open(f'/tmp/koncepcio_{i}.html','w').write(hh)
