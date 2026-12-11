import math
def P(R,a): t=math.radians(a); return 50+R*math.cos(t), 50+R*math.sin(t)
def ring(fg,R=34,sw=12,a0=-8,a1=-52,bar_x=62):
    xa,ya=P(R,a0); xb,yb=P(R,a1)
    o=f'<path d="M{xa:.2f} {ya:.2f} A{R} {R} 0 1 1 {xb:.2f} {yb:.2f}" fill="none" stroke="{fg}" stroke-width="{sw}"/>'
    o+=f'<rect x="{bar_x}" y="{ya-sw/2+0.6:.2f}" width="{50+R+sw/2-bar_x:.2f}" height="{sw-1:.2f}" fill="{fg}"/>'
    return o
def ajto(fg,ac,bg,variant=1):
    o=ring(fg,bar_x=63)
    if variant==1: L,R_,T,B=35,54,41,67
    else: L,R_,T,B=36,53,40,68
    r=(R_-L)/2
    door=f'M{L} {B} V{T} A{r} {r} 0 0 1 {R_} {T} V{B} Z'
    o+=f'<path d="{door}" fill="{ac}"/>'
    # fény a padlón: rövid, a küszöbtől kissé jobbra kiszélesedik
    o+=f'<path d="M{L} {B+2} L{R_} {B+2} L{R_+6} {B+8} L{L+5} {B+8} Z" fill="{ac}"/>'
    # kitárt ajtószárny a bal oldalon
    o+=f'<path d="M{L-1.6} {T-r+0.5} L{L-8} {T-r-3.5} L{L-8} {B+5.5} L{L-1.6} {B} Z" fill="{fg}"/>'
    return o
vs=[1,2]
h='<body style="margin:0;background:#FAF9F6;font:12px sans-serif">'
for v in vs:
    h+=f'<div style="display:inline-block;margin:10px;text-align:center"><svg viewBox="0 0 100 100" width="280" height="280" style="background:#fff">{ajto("#132A45","#A88A58","#fff",v)}</svg> <svg viewBox="0 0 100 100" width="140" height="140" style="background:#132A45">{ajto("#fff","#C2A578","#132A45",v)}</svg> <svg viewBox="0 0 100 100" width="32" height="32" style="background:#fff">{ajto("#132A45","#A88A58","#fff",v)}</svg><br>{v}</div>'
open('/tmp/kapu3.html','w').write(h+'</body>')
