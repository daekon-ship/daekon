"""„Fog-alom Kft.” fekvő logóváltozat (Tamás kérése, 2026.12.21.) – az eredeti jel változatlan, csak a felirat bővül.
Futtatás: python3 logo_kft.py <fog-alom mappa> <jel-paths.txt>"""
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
for n,(cf,cw,ct,cs) in {'eredeti':('#5AABDA','#FFFFFF','#F5F5F3','#B9BDC3'),'vilagos':('#A9ADB3','#101114','#101114','#5B5F66')}.items():
    mark=f'<path fill="{cf}" fill-rule="evenodd" d="{pb}"/><path fill="{cw}" fill-rule="evenodd" d="{pw}"/>'
    sc=48/h; mw=w*sc; tx=mw+10
    name,w1=text_path(S+'CrimsonPro-Regular.ttf','Fog-alom Kft.',tx,26,24,0.1)
    sub,w2=text_path(S+'InstrumentSans-Regular.ttf','fogtechnikai labor · Gyula',tx+.6,40,9.2,0.25)
    W=int(max(w1,w2)+2)
    open(f'{D}/arculat/logo-fekvo-kft-{n}.svg','w').write(
      f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 48" width="{W}" height="48" role="img" aria-label="Fog-alom Kft. – fogtechnikai labor, Gyula">'
      f'<g transform="scale({sc:.5f}) translate({-x0} {-y0})">{mark}</g>'
      f'<path fill="{ct}" d="{name}"/><path fill="{cs}" d="{sub}"/></svg>')
    print(n,W)

# Fejléc-változat (2026.12.22.): kisebb, kiegyensúlyozott – jel + „Fog-alom Kft.” egy sorban, függőlegesen a jel közepére igazítva, alcím nélkül
for n,(cf,cw,ct) in {'fejlec':('#5AABDA','#FFFFFF','#F5F5F3')}.items():
    mark=f'<path fill="{cf}" fill-rule="evenodd" d="{pb}"/><path fill="{cw}" fill-rule="evenodd" d="{pw}"/>'
    H=40; sc=H/h; mw=w*sc; tx=mw+9
    name,w1=text_path(S+'CrimsonPro-Regular.ttf','Fog-alom Kft.',tx,H/2+6.6,20,0.15)
    W=int(w1+2)
    open(f'{D}/arculat/logo-fekvo-kft-{n}.svg','w').write(
      f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Fog-alom Kft.">'
      f'<g transform="scale({sc:.5f}) translate({-x0} {-y0})">{mark}</g><path fill="{ct}" d="{name}"/></svg>')
    print(n,W,H)
