import math, random
def kurtos_food(cx,top,h,tilt=0,steam=None,sleeve=True,uid='a',sprinkles=False,dot=None):
    """colour food illustration of a kürtőskalács in a paper napkin. returns svg, bottom"""
    w=h*0.44; rx=w/2; ry=rx*0.34; out=''; y0=top
    if steam:
        sh=h*0.24; sw=h*0.02
        for dx,k in ((-rx*0.5,0.8),(0,1.0),(rx*0.5,0.8)):
            x=cx+dx; yb=y0+sh; hh=sh*k
            out+=(f'<path d="M{x:.1f},{yb:.1f} C{x-h*.07:.1f},{yb-hh*.25:.1f} {x+h*.07:.1f},{yb-hh*.45:.1f} {x:.1f},{yb-hh*.65:.1f} '
                  f'S{x+h*.035:.1f},{yb-hh*.92:.1f} {x+h*.01:.1f},{yb-hh:.1f}" fill="none" stroke="{steam}" stroke-width="{sw:.1f}" stroke-linecap="round" opacity=".7"/>')
        y0+=sh+h*0.04
    ty=y0+ry; by=y0+h-ry
    C1='#E7A646'; C2='#B9661F'; C3='#F6CF83'; HOLE='#4A230C'; WALL='#8A4716'
    g=f'<g transform="rotate({tilt} {cx:.1f} {(ty+by)/2:.1f})">' if tilt else '<g>'
    # body with soft dough bulges: build outline with small outward arcs per band
    n=5; L=by-ty; p=L/n
    left=[]; right=[]
    body=(f'M{cx-rx:.1f},{ty:.1f} A{rx:.1f},{ry:.1f} 0 0 1 {cx+rx:.1f},{ty:.1f} ')
    for i in range(n):
        y1=ty+p*i; y2=ty+p*(i+1)
        body+=f'Q{cx+rx+w*0.06:.1f},{(y1+y2)/2:.1f} {cx+rx:.1f},{y2:.1f} '
    body+=f'A{rx:.1f},{ry:.1f} 0 0 1 {cx-rx:.1f},{by:.1f} '
    for i in range(n,0,-1):
        y1=ty+p*i; y2=ty+p*(i-1)
        body+=f'Q{cx-rx-w*0.06:.1f},{(y1+y2)/2:.1f} {cx-rx:.1f},{y2:.1f} '
    body+='Z'
    defs=(f'<linearGradient id="sh{uid}" x1="0" x2="1"><stop offset="0" stop-color="#5A2A08" stop-opacity=".45"/><stop offset=".3" stop-color="#fff" stop-opacity=".18"/>'
          f'<stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#5A2A08" stop-opacity=".5"/></linearGradient>'
          f'<clipPath id="cl{uid}"><path d="{body}"/></clipPath>')
    bands=''
    for i in range(-1,n+2):
        yl=ty+p*(i+0.5)+p*0.32; yr=yl-p*0.64
        # dough ribbon highlight (light, broad) and seam (dark, thin)
        bands+=(f'<path d="M{cx-rx-4:.1f},{yl-p*0.42:.1f} C{cx-rx*0.5:.1f},{yl-p*0.42+ry*1.1:.1f} {cx+rx*0.5:.1f},{yr-p*0.42+ry*1.1:.1f} {cx+rx+4:.1f},{yr-p*0.42:.1f}" fill="none" stroke="{C3}" stroke-width="{p*0.26:.1f}" stroke-linecap="round" opacity=".85"/>')
        bands+=(f'<path d="M{cx-rx-4:.1f},{yl:.1f} C{cx-rx*0.5:.1f},{yl+ry*1.1:.1f} {cx+rx*0.5:.1f},{yr+ry*1.1:.1f} {cx+rx+4:.1f},{yr:.1f}" fill="none" stroke="{C2}" stroke-width="{p*0.16:.1f}" stroke-linecap="round"/>')
    random.seed(hash(uid)%1000)
    sugar=''
    for _ in range(int(70)):
        x=cx+random.uniform(-rx,rx); y=random.uniform(ty+ry*0.3,by+ry*0.5); r=h*random.uniform(0.006,0.011)
        sugar+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#FFF6E0" opacity=".9"/>'
    if sprinkles:
        cols=['#E0413B','#F2C14E','#5BA4D9','#7BC47F','#F08BB4']
        for _ in range(60):
            x=cx+random.uniform(-rx,rx); y=random.uniform(ty+ry*0.3,by+ry*0.5)
            sugar+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{h*0.012:.1f}" fill="{random.choice(cols)}"/>'
    out+=f'<defs>{defs}</defs>'+g
    out+=f'<path d="{body}" fill="{C1}"/><g clip-path="url(#cl{uid})">{bands}{sugar}<rect x="{cx-rx-w*0.1:.1f}" y="{ty-ry:.1f}" width="{w*1.2:.1f}" height="{L+ry*3:.1f}" fill="url(#sh{uid})"/></g>'
    # open top: rim + hollow
    out+=f'<ellipse cx="{cx:.1f}" cy="{ty:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{C3}"/>'
    out+=f'<ellipse cx="{cx:.1f}" cy="{ty+ry*0.06:.1f}" rx="{rx*0.78:.1f}" ry="{ry*0.70:.1f}" fill="{HOLE}"/>'
    out+=f'<path d="M{cx-rx*0.78:.1f},{ty+ry*0.06:.1f} A{rx*0.78:.1f},{ry*0.70:.1f} 0 0 0 {cx+rx*0.78:.1f},{ty+ry*0.06:.1f} A{rx*0.78:.1f},{ry*0.42:.1f} 0 0 1 {cx-rx*0.78:.1f},{ty+ry*0.06:.1f}Z" fill="{WALL}"/>'
    if sleeve:
        sy=by-L*0.30; sb=by+ry*1.25
        sl=(f'M{cx-rx*1.12:.1f},{sy:.1f} L{cx-rx*0.62:.1f},{sy+ry*0.55:.1f} L{cx-rx*0.15:.1f},{sy+ry*0.15:.1f} L{cx+rx*0.3:.1f},{sy+ry*0.6:.1f} L{cx+rx*0.75:.1f},{sy+ry*0.05:.1f} L{cx+rx*1.12:.1f},{sy+ry*0.35:.1f} '
            f'L{cx+rx*1.06:.1f},{sb-ry:.1f} Q{cx:.1f},{sb+ry*0.2:.1f} {cx-rx*1.06:.1f},{sb-ry:.1f} Z')
        out+=f'<path d="{sl}" fill="#FFFFFF" stroke="#E2DCD3" stroke-width="{h*0.008:.1f}"/>'
        out+=f'<path d="M{cx-rx*1.08:.1f},{sb-ry*1.7:.1f} Q{cx:.1f},{sb-ry*0.5:.1f} {cx+rx*1.08:.1f},{sb-ry*1.7:.1f}" fill="none" stroke="#D0141B" stroke-width="{h*0.03:.1f}"/>'
        out+=f'<path d="M{cx+rx*0.55:.1f},{sy+ry*0.4:.1f} L{cx+rx*0.7:.1f},{sb-ry*1.2:.1f}" stroke="#000" stroke-opacity=".06" stroke-width="{h*0.04:.1f}"/>'
        bottom=sb
    else: bottom=by+ry
    out+='</g>'
    if dot:
        dr=rx*0.62; out+=f'<circle cx="{cx:.1f}" cy="{bottom+h*0.12+dr:.1f}" r="{dr:.1f}" fill="{dot}"/>'; bottom+=h*0.12+2*dr
    return out,bottom
