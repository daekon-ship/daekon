import sys; sys.path.insert(0,'.')
exec(open('/tmp/kapu3.py').read().split('vs=[1,2]')[0])
from glyphs import text_path
def M(fg,ac,bg): return ajto(fg,ac,bg,1)
def lock(fg,ac,bg,sub):
    d,w=text_path('lora-var.woff',600,'G-Factor',30,112,54)
    d2,w2=text_path('manrope-var.woff',600,'KÖNYVELÉS · GÖDÖLLŐ',8.2,113,70,tracking=2.2)
    return f'{M(fg,ac,bg)}<path d="{d}" fill="{fg}"/><path d="{d2}" fill="{sub}"/>'
h=('<body style="margin:0;width:1200px;height:760px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:380px 324px 56px;font-family:Georgia,serif">'
   f'<div style="background:#FFFFFF;display:grid;place-items:center"><svg viewBox="0 0 100 100" width="300" height="300">{M("#132A45","#A88A58","#FFFFFF")}</svg></div>'
   f'<div style="background:#132A45;display:grid;place-items:center"><svg viewBox="0 0 100 100" width="300" height="300">{M("#FFFFFF","#C2A578","#132A45")}</svg></div>'
   f'<div style="background:#FAF9F6;display:grid;place-items:center;border-top:1px solid #DCE2EA"><svg viewBox="0 6 250 88" width="520" height="183">{lock("#132A45","#A88A58","#FAF9F6","#56657A")}</svg></div>'
   f'<div style="background:#0E1F35;display:grid;place-items:center"><svg viewBox="0 6 250 88" width="520" height="183">{lock("#FFFFFF","#C2A578","#0E1F35","#C9CFD8")}</svg></div>'
   '<div style="grid-column:1/3;background:#0E1F35;color:#C9CFD8;display:flex;justify-content:space-between;align-items:center;padding:0 28px;font-size:17px"><b style="color:#C2A578">F · Kapu a fény felé – a G-ben kitárt, fénylő ajtó</b><span>G-Factor · logókoncepció</span></div></body>')
open('/tmp/kapuprev.html','w').write(h)
