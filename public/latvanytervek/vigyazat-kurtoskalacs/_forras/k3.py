import math, random
CAR='#E09A3E'; LIGHT='#F7CF85'; DARK='#9A5216'; DEEP='#6E3510'; HOLE='#3E1C08'; SUG='#FFF4DC'
def seam_pts(cx,yc,r_at,ry_k,p,n=28):
    pts=[]
    for i in range(n+1):
        th=-math.pi/2+math.pi*i/n
        y0=yc - p*(th+math.pi/2)/(2*math.pi)
        r=r_at(y0); x=cx+r*math.sin(th); y=y0+r*ry_k*math.cos(th)
        pts.append((x,y))
    return pts
def pl(pts): return 'M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in pts)
def kurtos3(cx,top,h,uid='k',tilt=-8,steam=None,strip=True,outline=None,sugar=True):
    """realistic flat kürtőskalács: helical dough bands, scalloped edge, hollow top, unwinding strip"""
    rt=h*0.205; rb=h*0.235; ry_k=0.30; p=h*0.175
    out=''; y0=top
    if steam:
        sh=h*0.22; sw=h*0.026
        for dx,k in ((-rt*0.35,0.85),(rt*0.3,1.0)):
            x=cx+dx; yb=y0+sh; hh=sh*k
            out+=(f'<path d="M{x:.1f},{yb:.1f} C{x-h*.04:.1f},{yb-hh*.3:.1f} {x+h*.04:.1f},{yb-hh*.55:.1f} {x:.1f},{yb-hh*.8:.1f} S{x+h*.01:.1f},{yb-hh*.96:.1f} {x+h*.005:.1f},{yb-hh:.1f}" fill="none" stroke="{steam}" stroke-width="{sw:.1f}" stroke-linecap="round"/>')
        y0+=sh+h*0.04
    ty=y0+rt*ry_k; by=y0+h-rb*ry_k
    r_at=lambda y: rt+(rb-rt)*max(0,min(1,(y-ty)/(by-ty)))
    bulge=p*0.11
    # silhouette: right side seams at yc - p/2 + k p ; left side at yc + k p (phase 0 at ty)
    def side(sign,phase):
        ys=[]; y=ty+phase
        while y>ty: y-=p
        while y<by+p: ys.append(y); y+=p
        ys=[ty]+[v for v in ys if ty<v<by]+[by]
        d=''
        for a,b in zip(ys[:-1],ys[1:]):
            ra=r_at(a); rbb=r_at(b); xm=cx+sign*((ra+rbb)/2+bulge*2); 
            d+=f' Q{xm:.2f},{(a+b)/2:.2f} {cx+sign*rbb:.2f},{b:.2f}'
        return d,ys
    rd,rys=side(1,p*0.5)
    ld,lys=side(-1,0)
    body=f'M{cx-rt:.2f},{ty:.2f} A{rt:.2f},{rt*ry_k:.2f} 0 0 1 {cx+rt:.2f},{ty:.2f}'+rd
    body+=f' A{rb:.2f},{rb*ry_k:.2f} 0 0 1 {cx-rb:.2f},{by:.2f}'
    # left side upward: reverse
    lpts=list(reversed(lys))
    for a,b in zip(lpts[:-1],lpts[1:]):
        ra=r_at(a); rbb=r_at(b); xm=cx-((ra+rbb)/2+bulge*2)
        body+=f' Q{xm:.2f},{(a+b)/2:.2f} {cx-rbb:.2f},{b:.2f}'
    body+='Z'
    g=''
    k0=-2
    while True:
        yc=ty+k0*p+p*0.02
        if yc-p>by+p: break
        pts=seam_pts(cx,yc,r_at,ry_k,p)
        hl=[(x,y+p*0.2) for x,y in pts]
        g+=f'<path d="{pl(hl)}" fill="none" stroke="{LIGHT}" stroke-width="{p*0.34:.2f}" stroke-linecap="round"/>'
        g+=f'<path d="{pl(pts)}" fill="none" stroke="{DARK}" stroke-width="{p*0.15:.2f}" stroke-linecap="round"/>'
        k0+=1
    g+=f'<path d="M{cx+rt*0.38:.1f},{ty-h:.1f} L{cx+rb*1.6:.1f},{ty-h:.1f} L{cx+rb*1.6:.1f},{by+h:.1f} L{cx+rb*0.45:.1f},{by+h:.1f}Z" fill="{DEEP}" opacity=".22"/>'
    g+=f'<path d="M{cx-rb*1.6:.1f},{ty-h:.1f} L{cx-rt*0.72:.1f},{ty-h:.1f} L{cx-rb*0.74:.1f},{by+h:.1f} L{cx-rb*1.6:.1f},{by+h:.1f}Z" fill="#fff" opacity=".10"/>'
    if sugar:
        random.seed(uid)
        for _ in range(55):
            yy=random.uniform(ty+p*0.2,by); rr=r_at(yy)*0.92
            g+=f'<circle cx="{cx+random.uniform(-rr,rr):.1f}" cy="{yy:.1f}" r="{h*random.uniform(.005,.009):.2f}" fill="{SUG}" opacity=".85"/>'
    tr=f' transform="rotate({tilt} {cx:.1f} {(ty+by)/2:.1f})"' if tilt else ''
    o=f'<defs><clipPath id="c3{uid}"><path d="{body}"/></clipPath></defs><g{tr}>'
    if outline: o+=f'<path d="{body}" fill="none" stroke="{outline}" stroke-width="{h*0.045:.1f}" stroke-linejoin="round"/>'
    o+=f'<path d="{body}" fill="{CAR}"/><g clip-path="url(#c3{uid})">{g}</g>'
    # hollow top
    o+=f'<ellipse cx="{cx:.2f}" cy="{ty:.2f}" rx="{rt:.2f}" ry="{rt*ry_k:.2f}" fill="{LIGHT}"/>'
    o+=f'<ellipse cx="{cx:.2f}" cy="{ty+rt*ry_k*0.08:.2f}" rx="{rt*0.72:.2f}" ry="{rt*ry_k*0.66:.2f}" fill="{HOLE}"/>'
    if strip:
        # unwinding dough strip from the top-right rim, curling outward and down
        sx=cx+rt*0.55; sy=ty-rt*ry_k*0.7
        d=f'M{sx:.1f},{sy:.1f} C{cx+rt*0.95:.1f},{sy-p*0.85:.1f} {cx+rt*1.62:.1f},{sy-p*0.6:.1f} {cx+rt*1.58:.1f},{sy+p*0.3:.1f} S{cx+rt*1.38:.1f},{sy+p*1.05:.1f} {cx+rt*1.22:.1f},{sy+p*1.2:.1f}'
        if outline: o+=f'<path d="{d}" fill="none" stroke="{outline}" stroke-width="{p*0.52+h*0.045:.1f}" stroke-linecap="round"/>'
        o+=f'<path d="{d}" fill="none" stroke="{CAR}" stroke-width="{p*0.52:.1f}" stroke-linecap="round"/>'
        o+=f'<path d="{d}" fill="none" stroke="{LIGHT}" stroke-width="{p*0.2:.1f}" stroke-linecap="round" transform="translate(0 {-p*0.1:.1f})"/>'
        o+=f'<path d="{d}" fill="none" stroke="{DARK}" stroke-width="{p*0.07:.1f}" stroke-linecap="round" transform="translate(0 {p*0.2:.1f})" opacity=".8"/>'
    o+='</g>'
    bbox=(cx-rb-bulge*2, top, cx+rt*2.4, by+rb*ry_k)
    return out+o, bbox
