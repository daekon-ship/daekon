import math
CAR='#E6A245'; LIGHT='#F8D38E'; DARK='#B0611D'; HOLE='#4E250B'; SHADE='#C77A2A'
def kurtos_flat(cx,top,h,tilt=-14,uid='f',steam=None,outline=None,ratio=0.42):
    """designer flat kürtős: hollow, gently tapered, broad spiral ribbons, flat 2-tone shading"""
    w=h*ratio; rx=w/2; ry=rx*0.30; out=''; y0=top
    if steam:
        sh=h*0.24; sw=h*0.022
        for dx,k in ((-rx*0.28,0.85),(rx*0.32,1.0)):
            x=cx+dx; yb=y0+sh; hh=sh*k
            out+=(f'<path d="M{x:.1f},{yb:.1f} C{x-h*.045:.1f},{yb-hh*.3:.1f} {x+h*.045:.1f},{yb-hh*.55:.1f} {x:.1f},{yb-hh*.8:.1f} S{x+h*.012:.1f},{yb-hh*.96:.1f} {x+h*.006:.1f},{yb-hh:.1f}" fill="none" stroke="{steam}" stroke-width="{sw:.1f}" stroke-linecap="round" opacity=".85"/>')
        y0+=sh+h*0.05
    ty=y0+ry; by=y0+h-ry; rxb=rx*1.06; L=by-ty
    n=5; p=L/n
    # silhouette with soft dough bulges
    body=f'M{cx-rx:.2f},{ty:.2f} A{rx:.2f},{ry:.2f} 0 0 1 {cx+rx:.2f},{ty:.2f} '
    for i in range(n):
        y1=ty+p*i; y2=ty+p*(i+1); r1=rx+(rxb-rx)*i/n; r2=rx+(rxb-rx)*(i+1)/n
        body+=f'Q{cx+(r1+r2)/2+w*0.045:.2f},{(y1+y2)/2:.2f} {cx+r2:.2f},{y2:.2f} '
    body+=f'A{rxb:.2f},{ry*1.05:.2f} 0 0 1 {cx-rxb:.2f},{by:.2f} '
    for i in range(n,0,-1):
        y1=ty+p*i; y2=ty+p*(i-1); r1=rx+(rxb-rx)*i/n; r2=rx+(rxb-rx)*(i-1)/n
        body+=f'Q{cx-(r1+r2)/2-w*0.045:.2f},{(y1+y2)/2:.2f} {cx-r2:.2f},{y2:.2f} '
    body+='Z'
    g=''
    # broad light ribbons + thin dark seams, curved like the cylinder front
    for i in range(-1,n+2):
        yl=ty+p*(i+0.5)+p*0.34; yr=yl-p*0.68; d=ry*1.0
        top_l=yl-p*0.62; top_r=yr-p*0.62
        g+=(f'<path d="M{cx-rxb*1.3:.2f},{top_l:.2f} C{cx-rx*0.4:.2f},{top_l+d:.2f} {cx+rx*0.4:.2f},{top_r+d:.2f} {cx+rxb*1.3:.2f},{top_r:.2f} '
            f'L{cx+rxb*1.3:.2f},{top_r+p*0.34:.2f} C{cx+rx*0.4:.2f},{top_r+p*0.34+d:.2f} {cx-rx*0.4:.2f},{top_l+p*0.34+d:.2f} {cx-rxb*1.3:.2f},{top_l+p*0.34:.2f}Z" fill="{LIGHT}"/>')
        g+=(f'<path d="M{cx-rxb*1.3:.2f},{yl:.2f} C{cx-rx*0.4:.2f},{yl+d:.2f} {cx+rx*0.4:.2f},{yr+d:.2f} {cx+rxb*1.3:.2f},{yr:.2f}" fill="none" stroke="{DARK}" stroke-width="{p*0.13:.2f}" stroke-linecap="round"/>')
    # flat shading strip on the right
    g+=f'<path d="M{cx+rx*0.42:.2f},{ty-ry*2:.2f} L{cx+rxb*1.4:.2f},{ty-ry*2:.2f} L{cx+rxb*1.4:.2f},{by+ry*2:.2f} L{cx+rxb*0.48:.2f},{by+ry*2:.2f}Z" fill="{SHADE}" opacity=".38"/>'
    tr=f' transform="rotate({tilt} {cx:.1f} {(ty+by)/2:.1f})"' if tilt else ''
    out+=f'<defs><clipPath id="kf{uid}"><path d="{body}"/></clipPath></defs><g{tr}>'
    if outline: out+=f'<path d="{body}" fill="none" stroke="{outline}" stroke-width="{h*0.05:.1f}" stroke-linejoin="round"/>'
    out+=f'<path d="{body}" fill="{CAR}"/><g clip-path="url(#kf{uid})">{g}</g>'
    out+=f'<ellipse cx="{cx:.2f}" cy="{ty:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="{LIGHT}"/>'
    out+=f'<ellipse cx="{cx:.2f}" cy="{ty+ry*0.1:.2f}" rx="{rx*0.74:.2f}" ry="{ry*0.66:.2f}" fill="{HOLE}"/>'
    out+='</g>'
    return out, by+ry
