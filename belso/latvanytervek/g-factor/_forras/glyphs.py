"""Glyph-kivonás a logókhoz (Cormorant Garamond / Manrope, OFL 1.1)."""
import sys, json
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
F='/home/claude/daekon/public/latvanytervek/g-factor/fonts/'
_cache={}
def font(name, wght):
    k=(name,wght)
    if k not in _cache:
        t=TTFont(name if name.startswith('/') else F+name)
        _cache[k]=instantiateVariableFont(t,{'wght':wght}) if 'fvar' in t else t   # statikus betűnél nincs tengely
    return _cache[k]
def text_path(name, wght, text, size, x=0, y=0, tracking=0, kern=None):
    """returns (d, width) – y is baseline, y-down coordinates"""
    t=font(name,wght); gs=t.getGlyphSet(); cm=t.getBestCmap(); upm=t['head'].unitsPerEm
    s=size/upm; pen=SVGPathPen(gs, ntos=lambda v: ('%.2f'%v).rstrip('0').rstrip('.')); cx=x
    for i,ch in enumerate(text):
        g=cm[ord(ch)]
        tp=TransformPen(pen,(s,0,0,-s,cx,y)); gs[g].draw(tp)
        cx+=gs[g].width*s+tracking
        if kern and i in kern: cx+=kern[i]
    return pen.getCommands(), cx-x-tracking
def bounds(name,wght,ch,size):
    t=font(name,wght); gs=t.getGlyphSet(); cm=t.getBestCmap(); upm=t['head'].unitsPerEm
    bp=BoundsPen(gs); gs[cm[ord(ch)]].draw(bp); s=size/upm
    xmin,ymin,xmax,ymax=bp.bounds; return (xmin*s,-ymax*s,xmax*s,-ymin*s, gs[cm[ord(ch)]].width*s)
