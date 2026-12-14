"""FOG-ALOM logóváltozatok az ügyfél eredeti jeléből (vektorizált forma, változatlan) + FOG-ALOM felirat görbékkel.
Futtatás: python3 logo.py <fog-alom mappa> <jel-paths.txt>"""
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
S='/mnt/skills/examples/canvas-design/canvas-fonts/'
D=sys.argv[1]
vb,pb,pw=open(sys.argv[2]).read().split('\n')[:3]
x0,y0,w,h=map(float,vb.split())
def text_path(fontfile, txt, x, y, size, track=0):
    f=TTFont(fontfile); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm
    hmtx=f['hmtx']; sc=size/upm; out=[]; cx=x
    for ch in txt:
        g=cmap[ord(ch)]; pen=SVGPathPen(gs)
        tp=TransformPen(pen,(sc,0,0,-sc,cx,y)); gs[g].draw(tp)
        out.append(pen.getCommands()); cx+=hmtx[g][0]*sc+track
    return ' '.join(out), cx
VARI={ # név: (fog, fehér elemek, felirat, alfelirat)
 'eredeti':('#5AABDA','#FFFFFF','#F5F5F3','#B9BDC3'),
 'sotet':  ('#8E939A','#FFFFFF','#F5F5F3','#B9BDC3'),
 'vilagos':('#A9ADB3','#101114','#101114','#5B5F66'),
}
for n,(cf,cw,ct,cs) in VARI.items():
    mark=f'<path fill="{cf}" fill-rule="evenodd" d="{pb}"/><path fill="{cw}" fill-rule="evenodd" d="{pw}"/>'
    open(f'{D}/arculat/jel-{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{int(w/10)}" height="{int(h/10)}" role="img" aria-label="FOG-ALOM jel">{mark}</svg>')
    # fekvő: jel 48 px magas
    sc=48/h; mw=w*sc; tx=mw+10
    name,w1=text_path(S+'InstrumentSans-Regular.ttf','FOG-ALOM',tx,25,18.5,0.9)
    sub,w2=text_path(S+'GeistMono-Regular.ttf','FOGTECHNIKAI LABOR · GYULA',tx+.5,39,7.6,1.3)
    W=int(max(w1,w2)+2)
    open(f'{D}/arculat/logo-fekvo-{n}.svg','w').write(
      f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 48" width="{W}" height="48" role="img" aria-label="FOG-ALOM – fogtechnikai labor, Gyula">'
      f'<g transform="scale({sc:.5f}) translate({-x0} {-y0})">{mark}</g>'
      f'<path fill="{ct}" d="{name}"/><path fill="{cs}" d="{sub}"/></svg>')
# favicon: eredeti színek sötét négyzeten
sc=40/max(w,h)
open(f'{D}/img/favicon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="6" fill="#101114"/><g transform="translate({(48-w*sc)/2:.2f} {(48-h*sc)/2:.2f}) scale({sc:.5f}) translate({-x0} {-y0})"><path fill="#5AABDA" fill-rule="evenodd" d="{pb}"/><path fill="#FFFFFF" fill-rule="evenodd" d="{pw}"/></g></svg>')
print('ok',W)
