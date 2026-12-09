"""10 logóváltozat (GF monogram-család + szólogó + embléma) → arculat/valtozatok/ és PNG-előnézetek."""
import os, math, sys, io, contextlib
sys.path.insert(0, os.path.dirname(__file__))
with contextlib.redirect_stdout(io.StringIO()):
    import logos_v1 as L
from glyphs import text_path, bounds
OUT=L.OUT+'valtozatok/'; os.makedirs(OUT, exist_ok=True)
COR, MAN = L.COR, L.MAN
PAL={'vilagos':dict(fg=L.GREEN, ac=L.GOLD_D, sub='#5A6B65'), 'sotet':dict(fg=L.IVORY, ac=L.GOLD, sub='#C9C3B4')}

def mono(p,uid,size,ring=True,x=0,y=0):
    return f'<g transform="translate({x:g},{y:g})">'+L.monogram(p['fg'],p['ac'],uid,ring=ring,size=size)+'</g>'

def v01(p,u):  # GF monogram körrel
    return 100,100, mono(p,u,100)
def v02(p,u):  # GF monogram keret nélkül
    return 100,100, mono(p,u,100,ring=False)
def v03(p,u):  # négyzetes keret + kettős összegzővonal
    b=f'<rect x="1" y="1" width="98" height="118" fill="none" stroke="{p["ac"]}" stroke-width="1.2"/>'
    b+=mono(p,u,100,ring=False,y=0)
    b+=f'<rect x="30" y="94" width="40" height="1.6" fill="{p["ac"]}"/><rect x="30" y="98.4" width="40" height="1.6" fill="{p["ac"]}"/>'
    d,w=text_path(MAN,700,'KÖNYVELÉS',6.2,0,0,tracking=1.6)
    b+=f'<path d="{text_path(MAN,700,"KÖNYVELÉS",6.2,50-w/2,111,tracking=1.6)[0]}" fill="{p["sub"]}"/>'
    return 100,120,b
def v04(p,u):  # fekvő
    w,b=L.lockup(p['fg'],p['ac'],p['sub'],u); return w,56,b
def v05(p,u):  # álló
    b=mono(p,u,64,x=0,y=0)
    d,w=text_path(COR,600,'G-Factor',30,0,0)
    d2,w2=text_path(MAN,600,'KÖNYVELÉS · GÖDÖLLŐ',7.4,0,0,tracking=1.9)
    W=max(w,w2,64)+4
    b=mono(p,u,64,x=(W-64)/2,y=0)
    b+=f'<path d="{text_path(COR,600,"G-Factor",30,(W-w)/2,100)[0]}" fill="{p["fg"]}"/>'
    b+=f'<rect x="{W/2-12:g}" y="110" width="24" height="1.3" fill="{p["ac"]}"/>'
    b+=f'<path d="{text_path(MAN,600,"KÖNYVELÉS · GÖDÖLLŐ",7.4,(W-w2)/2,126,tracking=1.9)[0]}" fill="{p["sub"]}"/>'
    return W,130,b
def v06(p,u):  # szólogó arany vonallal
    w,b=L.wordmark(p['fg'],p['ac'],p['sub']); return w,64,b
def v07(p,u):  # név + kettős összegzővonal
    d,w=text_path(COR,600,'G-Factor',44,0,40)
    b=f'<path d="{d}" fill="{p["fg"]}"/>'
    b+=f'<rect x="0" y="52" width="{w:g}" height="1.8" fill="{p["ac"]}"/><rect x="0" y="57" width="{w:g}" height="1.8" fill="{p["ac"]}"/>'
    d2,w2=text_path(MAN,600,'KÖNYVELÉS · GÖDÖLLŐ',8,0,0,tracking=2.4)
    b+=f'<path d="{text_path(MAN,600,"KÖNYVELÉS · GÖDÖLLŐ",8,(w-w2)/2,76,tracking=2.4)[0]}" fill="{p["sub"]}"/>'
    return w,80,b
def _arc(text, size, tracking, R, top, color):
    ws=[text_path(MAN,700,c,size,0,0)[1] if c!=' ' else size*0.3 for c in text]
    L=sum(ws)+tracking*(len(text)-1); out=''; pos=0
    for c,w in zip(text,ws):
        mid=pos+w/2-L/2
        if c!=' ':
            d,_=text_path(MAN,700,c,size,-w/2,0)
            if top:
                th=mid/R*180/math.pi
                out+=f'<path transform="translate(60 60) rotate({th:.2f}) translate(0 {-R:.2f})" d="{d}" fill="{color}"/>'
            else:
                th=180-mid/R*180/math.pi
                out+=f'<path transform="translate(60 60) rotate({th:.2f}) translate(0 {-R:.2f}) rotate(180)" d="{d}" fill="{color}"/>'
        pos+=w+tracking
    return out
def v08(p,u):  # pecsét: fent a név, lent a tevékenység és a település – mindkettő olvasható irányban
    b=f'<circle cx="60" cy="60" r="59" fill="none" stroke="{p["ac"]}" stroke-width="1"/><circle cx="60" cy="60" r="40" fill="none" stroke="{p["ac"]}" stroke-width="1"/>'
    b+=_arc('G-FACTOR KFT.',8.6,2.4,46.6,True,p['fg'])
    b+=_arc('KÖNYVELÉS · GÖDÖLLŐ',7.4,1.5,53.4,False,p['fg'])
    b+=f'<circle cx="10.5" cy="60" r="1.6" fill="{p["ac"]}"/><circle cx="109.5" cy="60" r="1.6" fill="{p["ac"]}"/>'
    b+=mono(p,u,72,ring=False,x=24,y=24)
    return 120,120,b
def v09(p,u):  # főkönyvi embléma
    return 100,100, L.emblem(p['fg'],p['ac'])
def v10(p,u):  # embléma + név
    b=f'<g transform="translate(-9 -9) scale(0.74)">'+L.emblem(p['fg'],p['ac'])+'</g>'
    d,w=text_path(COR,600,'G-Factor',30,70,36)
    d2,w2=text_path(MAN,600,'KÖNYVELÉS · GÖDÖLLŐ',7,70,52,tracking=1.8)
    b+=f'<path d="{d}" fill="{p["fg"]}"/><path d="{d2}" fill="{p["sub"]}"/>'
    return 70+max(w,w2)+2,56,b

VARS=[('01','gf-monogram-kor','GF monogram, körrel',v01),('02','gf-monogram','GF monogram, keret nélkül',v02),
      ('03','gf-monogram-keretes','GF monogram, keretben, összegzővonallal',v03),('04','fekvo-logo','Fekvő logó (monogram + név)',v04),
      ('05','allo-logo','Álló logó',v05),('06','szologo','Szólogó, arany vonallal',v06),
      ('07','szologo-osszegzovonal','Szólogó kettős összegzővonallal',v07),('08','pecset','Pecsét, körbefutó felirattal',v08),
      ('09','fokonyvi-emblema','Főkönyvi embléma',v09),('10','emblema-fekvo','Embléma + név, fekvő',v10)]
PAD=6
if __name__=='__main__':
    for no,slug,title,fn in VARS:
        for mode,p in PAL.items():
            w,h,b=fn(p,f'v{no}{mode}')
            s=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-PAD} {-PAD} {w+2*PAD:.1f} {h+2*PAD:.1f}" width="{w+2*PAD:.0f}" height="{h+2*PAD:.0f}" role="img" aria-labelledby="t">'
               f'<title id="t">G-Factor – {title} (arculati javaslat)</title>{b}</svg>\n')
            open(f'{OUT}{no}-{slug}-{mode}.svg','w').write(s)
    print(sorted(os.listdir(OUT)))
