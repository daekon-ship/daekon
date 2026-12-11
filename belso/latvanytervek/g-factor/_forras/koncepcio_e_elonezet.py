import sys; sys.path.insert(0,'.'); sys.path.insert(0,'/tmp')
exec(open('/tmp/taper.py').read().split("vs=[dict()")[0])
exec('def ribbon_part'+open('/tmp/taper.py').read().split('def ribbon_part')[1].split('vs2=')[0])
from glyphs import text_path
import re
src=open('/tmp/taper.py').read()
def M(fg,ac): 
    s=mark2(fg,ac,w0=16,ease=1.7,exit_len=38,exit_rise=-20,gold_from=1)
    return s.replace('width="{:.2f}"'.format(32+8-1),'')
def lock(fg,ac,sub):
    m=M(fg,ac)
    d,w=text_path('lora-var.woff',600,'G-Factor',30,118,52)
    d2,w2=text_path('manrope-var.woff',600,'KÖNYVELÉS · GÖDÖLLŐ',8.2,119,68,tracking=2.2)
    return f'<g transform="translate(-6 0)">{m}</g><path d="{d}" fill="{fg}"/><path d="{d2}" fill="{sub}"/>'
h=('<body style="margin:0;width:1200px;height:760px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:380px 324px 56px;font-family:Georgia,serif">'
   f'<div style="background:#FAF9F6;display:grid;place-items:center"><svg viewBox="10 4 100 92" width="330" height="304">{M("#132A45","#A88A58")}</svg></div>'
   f'<div style="background:#132A45;display:grid;place-items:center"><svg viewBox="10 4 100 92" width="330" height="304">{M("#FFFFFF","#C2A578")}</svg></div>'
   f'<div style="background:#FFFFFF;display:grid;place-items:center;border-top:1px solid #DCE2EA"><svg viewBox="0 4 260 92" width="520" height="184">{lock("#132A45","#A88A58","#56657A")}</svg></div>'
   f'<div style="background:#0E1F35;display:grid;place-items:center"><svg viewBox="0 4 260 92" width="520" height="184">{lock("#FFFFFF","#C2A578","#C9CFD8")}</svg></div>'
   '<div style="grid-column:1/3;background:#0E1F35;color:#C9CFD8;display:flex;justify-content:space-between;align-items:center;padding:0 28px;font-size:17px"><b style="color:#C2A578">E · A G maga a kivezető út</b><span>G-Factor · logókoncepció</span></div></body>')
open('/tmp/final.html','w').write(h)
