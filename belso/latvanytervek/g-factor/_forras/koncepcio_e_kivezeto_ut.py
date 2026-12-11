import math
def pts(R=32,end=282,exit_len=34,exit_rise=-16,n=260):
    """középvonal: szár (befelé→kifelé), ív az óramutató irányában, kifutás"""
    P=[]
    # szár: 52,50 -> 82,50
    for i in range(30): P.append((52+30*i/29,50.0))
    a0=0; a1=end
    for i in range(1,160):
        a=math.radians(a0+(a1-a0)*i/159); P.append((50+R*math.cos(a),50+R*math.sin(a)))
    # kifutás: érintő irányból fokozatosan a cél felé (kvadratikus Bezier)
    t=math.radians(end); x1,y1=P[-1]; tx,ty=-math.sin(t),math.cos(t)
    cx,cy=x1+tx*14,y1+ty*14; ex,ey=x1+exit_len,y1+exit_rise
    for i in range(1,71):
        u=i/70; P.append(((1-u)**2*x1+2*(1-u)*u*cx+u*u*ex,(1-u)**2*y1+2*(1-u)*u*cy+u*u*ey))
    return P
def ribbon(P,w0,w1,ease=1.6):
    L=[0]
    for i in range(1,len(P)): L.append(L[-1]+math.dist(P[i-1],P[i]))
    T=L[-1]; left=[]; right=[]
    for i,(x,y) in enumerate(P):
        a=P[max(i-1,0)]; b=P[min(i+1,len(P)-1)]; dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or 1
        nx,ny=-dy/d,dx/d; u=L[i]/T; w=w0+(w1-w0)*(u**ease)
        left.append((x+nx*w/2,y+ny*w/2)); right.append((x-nx*w/2,y-ny*w/2))
    poly=left+right[::-1]
    return 'M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in poly)+' Z'
def mark(fg,ac,w0=15,w1=1.2,ease=1.4,line=True,lw=1.1,**k):
    P=pts(**k)
    o=f'<path d="{ribbon(P,w0,w1,ease)}" fill="{fg}"/>'
    if line:
        o+=f'<path d="{ribbon(P,lw,0.3,1)}" fill="{ac}"/>'
    return o
vs=[dict(),dict(w0=17,ease=1.1),dict(line=False),dict(w0=14,w1=0.8,ease=2,exit_len=40,exit_rise=-20),dict(end=290,exit_len=36,exit_rise=-10)]
h='<body style="margin:0;background:#FAF9F6;font:12px sans-serif">'
for i,v in enumerate(vs):
    h+=f'<div style="display:inline-block;margin:6px;text-align:center"><svg viewBox="10 4 100 92" width="220" height="202">{mark("#132A45","#C2A578",**v)}</svg><br><svg viewBox="10 4 100 92" width="40" height="37">{mark("#132A45","#C2A578",**v)}</svg><br>{i+1} {v}</div>'
h+='<div style="background:#132A45;padding:8px">'+''.join(f'<svg viewBox="10 4 100 92" width="200" height="184" style="margin:0 12px">{mark("#FFFFFF","#C2A578",**v)}</svg>' for v in vs)+'</div>'
open('/tmp/taper.html','w').write(h+'</body>')

def ribbon_part(P,w0,w1,ease,i0,i1):
    L=[0]
    for i in range(1,len(P)): L.append(L[-1]+math.dist(P[i-1],P[i]))
    T=L[-1]; left=[]; right=[]
    for i in range(i0,i1):
        x,y=P[i]; a=P[max(i-1,0)]; b=P[min(i+1,len(P)-1)]; dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or 1
        nx,ny=-dy/d,dx/d; u=L[i]/T; w=w0+(w1-w0)*(u**ease)
        left.append((x+nx*w/2,y+ny*w/2)); right.append((x-nx*w/2,y-ny*w/2))
    poly=left+right[::-1]; return 'M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in poly)+' Z'
def mark2(fg,ac,w0=15,w1=0.7,ease=1.4,gold_from=None,R=32,end=282,exit_len=34,exit_rise=-16):
    P=[]
    st=0
    for i in range(0,200):
        a=math.radians(st+(end-st)*i/199); P.append((50+R*math.cos(a),50+R*math.sin(a)))
    t=math.radians(end); x1,y1=P[-1]; tx,ty=-math.sin(t),math.cos(t)
    cx,cy=x1+tx*14,y1+ty*14; ex,ey=x1+exit_len,y1+exit_rise
    for i in range(1,81):
        u=i/80; P.append(((1-u)**2*x1+2*(1-u)*u*cx+u*u*ex,(1-u)**2*y1+2*(1-u)*u*cy+u*u*ey))
    n=len(P)
    # szár: téglalap, a jobb vége lefedi a sarkot
    o=(f'<rect x="51" y="{50-w0/2:.2f}" width="{R-0.8:.2f}" height="{w0:.2f}" fill="{fg}"/>'
       f'<rect x="{50+R-1:.2f}" y="{50-w0/2:.2f}" width="{w0/2+1:.2f}" height="{w0/2+0.3:.2f}" fill="{fg}"/>')
    if gold_from is None:
        o+=f'<path d="{ribbon_part(P,w0,w1,ease,0,n)}" fill="{fg}"/>'
    else:
        k=200  # az ív vége
        o+=f'<path d="{ribbon_part(P,w0,w1,ease,0,k+1)}" fill="{fg}"/><path d="{ribbon_part(P,w0,w1,ease,k,n)}" fill="{ac}"/>'
    return o
vs2=[dict(),dict(gold_from=1),dict(w0=13,ease=1.2,gold_from=1),dict(w0=16,ease=1.7,exit_len=38,exit_rise=-20,gold_from=1)]
h='<body style="margin:0;background:#FAF9F6;font:12px sans-serif">'
for i,v in enumerate(vs2):
    h+=f'<div style="display:inline-block;margin:6px;text-align:center"><svg viewBox="10 4 100 92" width="250" height="230">{mark2("#132A45","#B08F5A",**v)}</svg><br><svg viewBox="10 4 100 92" width="40" height="37">{mark2("#132A45","#B08F5A",**v)}</svg> <svg viewBox="10 4 100 92" width="20" height="18">{mark2("#132A45","#B08F5A",**v)}</svg><br>{i+1} {v}</div>'
h+='<div style="background:#132A45;padding:8px">'+''.join(f'<svg viewBox="10 4 100 92" width="230" height="212" style="margin:0 20px">{mark2("#FFFFFF","#C2A578",**v)}</svg>' for v in vs2)+'</div>'
open('/tmp/taper2.html','w').write(h+'</body>')
