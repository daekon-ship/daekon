"""Fog-Alom monokróm koncepciólogó – szöveg körvonalazva (img-ként is helyes betűvel jelenik meg).
Futtatás: python3 logo.py <fog-alom mappa>"""
import sys, re
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
S='/mnt/skills/examples/canvas-design/canvas-fonts/'
D=sys.argv[1]
def text_path(fontfile, txt, x, y, size, track=0):
    f=TTFont(fontfile); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm
    hmtx=f['hmtx']; sc=size/upm; out=[]; cx=x
    for ch in txt:
        g=cmap[ord(ch)]; pen=SVGPathPen(gs)
        tp=TransformPen(pen,(sc,0,0,-sc,cx,y)); gs[g].draw(tp)
        out.append(pen.getCommands()); cx+=hmtx[g][0]*sc+track
    return ' '.join(out), cx
MARK=open(D+'/arculat/jel.svg').read()
MARK=re.search(r'<svg[^>]*>(.*)</svg>',MARK,re.S).group(1)
name,w1=text_path(S+'InstrumentSans-Regular.ttf','FOG-ALOM',58,25,18.5,0.9)
sub,w2=text_path(S+'GeistMono-Regular.ttf','FOGTECHNIKAI LABOR · GYULA',58.5,39,7.6,1.3)
W=int(max(w1,w2)+2)
for v,c,c2 in (('sotet','#F5F5F3','#B9BDC3'),('vilagos','#101114','#5B5F66')):
    open(f'{D}/arculat/logo-fekvo-{v}.svg','w').write(
f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 48" width="{W}" height="48" role="img" aria-label="FOG-ALOM – fogtechnikai labor, Gyula"><g color="{c}">{MARK}</g><path fill="{c}" d="{name}"/><path fill="{c2}" d="{sub}"/></svg>')
print(W)
