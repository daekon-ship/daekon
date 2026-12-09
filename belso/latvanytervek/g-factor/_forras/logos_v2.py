"""G-Factor V2 arculat – „kivezető út” G-jel (ügyfél ötlete, 2026.12.09.), sötétkék + pezsgőarany + fehér.
Kimenet: public/latvanytervek/g-factor/arculat/ (+ valtozatok/)."""
import os, math, glob
from glyphs import text_path, bounds
OUT='/home/claude/daekon/public/latvanytervek/g-factor/arculat/'
VOUT=OUT+'valtozatok/'
NAVY='#132A45'; NAVY_D='#0E1F35'; GOLD='#C2A578'; GOLD_D='#A88A58'; WHITE='#FFFFFF'
SERIF='lora-var.woff'; SANS='manrope-var.woff'
BODONI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts/bodonimoda-var.woff')
PAL={'vilagos':dict(fg=NAVY, ac=GOLD_D, sub='#56657A'), 'sotet':dict(fg=WHITE, ac=GOLD, sub='#C9CFD8')}

def gjel(fg, ac, size=100, x=0, y=0, sw=8.5, end=290, exitlen=30, dot=True):
    """A G egyetlen vonal: a középpontból (arany pont = kiindulás) indul, körbejár,
    és a végén aranyszínű egyenesként kilép a körből – a kivezető, megoldás felé vezető út."""
    r=30; by=52
    th0=math.degrees(math.asin((by-50)/r))
    sx=50+r*math.cos(math.radians(th0))
    t=math.radians(end); ex,ey=50+r*math.cos(t),50+r*math.sin(t); tx,ty=-math.sin(t),math.cos(t)
    o=(f'<path d="M50 {by} H{sx:.2f} A{r} {r} 0 1 1 {ex:.3f} {ey:.3f}" fill="none" stroke="{fg}" stroke-width="{sw}"/>'
       f'<path d="M{ex:.3f} {ey:.3f} l{tx*exitlen:.3f} {ty*exitlen:.3f}" fill="none" stroke="{ac}" stroke-width="{sw}"/>')
    if dot: o+=f'<circle cx="{50-sw*0.9:.2f}" cy="{by}" r="{sw*0.55:.2f}" fill="{ac}"/>'
    # optikai középre igazítás (a kilépő szakasz jobbra nyúlik)
    return f'<g transform="translate({x:g} {y:g}) scale({size/100:g}) translate(-2.5 0)">{o}</g>'

def gf_monogram(fg, ac, size=100, x=0, y=0):
    S=42; w=620; gap=6
    _,a0,_,a1,_=bounds(BODONI,w,'G',S); S=S*30/(a1-a0)
    gx,gy0,gx1,gy1,_=bounds(BODONI,w,'G',S); fx,fy0,fx1,fy1,_=bounds(BODONI,w,'F',S)
    tot=(gx1-gx)+2*gap+(fx1-fx); x0=50-tot/2; base=50-(gy0+gy1)/2
    gd,_=text_path(BODONI,w,'G',S,x0-gx,base); lx=x0+(gx1-gx)+gap
    fd,_=text_path(BODONI,w,'F',S,lx+gap-fx,base)
    return (f'<g transform="translate({x:g} {y:g}) scale({size/100:g})"><circle cx="50" cy="50" r="47.2" fill="none" stroke="{ac}" stroke-width="1.1"/>'
            f'<path d="{gd}" fill="{fg}"/><rect x="{lx-0.6:.2f}" y="{base+gy0-3:.2f}" width="1.2" height="{gy1-gy0+6:.2f}" fill="{ac}"/><path d="{fd}" fill="{ac}"/></g>')

def name(fg, size, x, base):  # „G-Factor” szó
    return text_path(SERIF,600,'G-Factor',size,x,base)
def tag(text, size, x, base, tr):
    return text_path(SANS,600,text,size,x,base,tracking=tr)

# ---------- változatok: (w, h, body) ----------
def v_jel(p,u): return 100,100,gjel(p['fg'],p['ac'])
def v_jel_kor(p,u):
    return 100,100,f'<circle cx="50" cy="50" r="48" fill="none" stroke="{p["ac"]}" stroke-width="1"/>'+gjel(p['fg'],p['ac'],size=72,x=14,y=14)
def v_fekvo(p,u, h=56):
    b=gjel(p['fg'],p['ac'],size=h)
    d,w=name(p['fg'],h*0.44,h*1.12,h*0.53); d2,w2=tag('KÖNYVELÉS · GÖDÖLLŐ',h*0.13,h*1.13,h*0.80,h*0.032)
    return h*1.12+max(w,w2)+1,h,b+f'<path d="{d}" fill="{p["fg"]}"/><path d="{d2}" fill="{p["sub"]}"/>'
def v_allo(p,u):
    d,w=name(p['fg'],30,0,0); d2,w2=tag('KÖNYVELÉS · GÖDÖLLŐ',7.4,0,0,1.9); W=max(w,w2,70)+4
    b=gjel(p['fg'],p['ac'],size=70,x=(W-70)/2,y=0)
    b+=f'<path d="{name(p["fg"],30,(W-w)/2,100)[0]}" fill="{p["fg"]}"/><rect x="{W/2-12:g}" y="110" width="24" height="1.3" fill="{p["ac"]}"/>'
    b+=f'<path d="{tag("KÖNYVELÉS · GÖDÖLLŐ",7.4,(W-w2)/2,126,1.9)[0]}" fill="{p["sub"]}"/>'
    return W,130,b
def v_mobil(p,u, h=40):
    d,w=name(p['fg'],h*0.5,h*1.1,h*0.66)
    return h*1.1+w+1,h,gjel(p['fg'],p['ac'],size=h)+f'<path d="{d}" fill="{p["fg"]}"/>'
def v_ikon(p,u):
    bg=NAVY if p['fg']==WHITE else WHITE
    return 100,100,f'<rect width="100" height="100" rx="20" fill="{bg}"/>'+gjel(p['fg'],p['ac'],size=84,x=8,y=8,sw=9.5)
def v_gf(p,u): return 100,100,gf_monogram(p['fg'],p['ac'])
def v_szologo(p,u):
    d,w=name(p['fg'],44,0,40)
    b=f'<path d="{d}" fill="{p["fg"]}"/><rect x="0" y="52" width="{w:g}" height="1.8" fill="{p["ac"]}"/><rect x="0" y="57" width="{w:g}" height="1.8" fill="{p["ac"]}"/>'
    d2,w2=tag('KÖNYVELÉS · GÖDÖLLŐ',8,0,0,2.4)
    b+=f'<path d="{tag("KÖNYVELÉS · GÖDÖLLŐ",8,(w-w2)/2,76,2.4)[0]}" fill="{p["sub"]}"/>'
    return w,80,b
def _arc(text,size,tr,R,top,color):
    ws=[text_path(SANS,700,c,size,0,0)[1] if c!=' ' else size*0.3 for c in text]
    L=sum(ws)+tr*(len(text)-1); out=''; pos=0
    for c,w in zip(text,ws):
        mid=pos+w/2-L/2
        if c!=' ':
            d,_=text_path(SANS,700,c,size,-w/2,0)
            th=(mid/R*180/math.pi) if top else (180-mid/R*180/math.pi)
            out+=f'<path transform="translate(60 60) rotate({th:.2f}) translate(0 {-R:.2f}){"" if top else " rotate(180)"}" d="{d}" fill="{color}"/>'
        pos+=w+tr
    return out
def v_pecset(p,u):
    b=f'<circle cx="60" cy="60" r="59" fill="none" stroke="{p["ac"]}" stroke-width="1"/><circle cx="60" cy="60" r="40" fill="none" stroke="{p["ac"]}" stroke-width="1"/>'
    b+=_arc('G-FACTOR KFT.',8.6,2.4,46.6,True,p['fg'])+_arc('KÖNYVELÉS · GÖDÖLLŐ',7.4,1.5,53.4,False,p['fg'])
    b+=f'<circle cx="10.5" cy="60" r="1.6" fill="{p["ac"]}"/><circle cx="109.5" cy="60" r="1.6" fill="{p["ac"]}"/>'
    return 120,120,b+gjel(p['fg'],p['ac'],size=58,x=31,y=31)
def v_keretes(p,u):
    b=f'<rect x="1" y="1" width="98" height="118" fill="none" stroke="{p["ac"]}" stroke-width="1.2"/>'+gjel(p['fg'],p['ac'],size=68,x=16,y=10)
    b+=f'<rect x="30" y="88" width="40" height="1.6" fill="{p["ac"]}"/><rect x="30" y="92.4" width="40" height="1.6" fill="{p["ac"]}"/>'
    d,w=tag('KÖNYVELÉS',6.4,0,0,1.6); b+=f'<path d="{tag("KÖNYVELÉS",6.4,50-w/2,108,1.6)[0]}" fill="{p["sub"]}"/>'
    return 100,120,b

VARS=[('01','g-jel','G-jel – „kivezető út” (javasolt)',v_jel),('02','g-jel-korben','G-jel körben',v_jel_kor),
      ('03','fekvo-logo','Fekvő logó (G-jel + név)',v_fekvo),('04','allo-logo','Álló logó',v_allo),
      ('05','kompakt-logo','Kompakt / mobil logó',v_mobil),('06','ikon','Alkalmazásikon, favicon',v_ikon),
      ('07','keretes','Keretes jel kettős összegzővonallal',v_keretes),('08','pecset','Pecsét, körbefutó felirattal',v_pecset),
      ('09','szologo','Szólogó kettős összegzővonallal',v_szologo),('10','gf-monogram','GF monogram (Bodoni) – alternatíva',v_gf)]
PAD=6
def svg(w,h,b,title,pad=PAD):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-pad} {w+2*pad:.1f} {h+2*pad:.1f}" width="{w+2*pad:.0f}" height="{h+2*pad:.0f}" role="img" aria-labelledby="t">'
            f'<title id="t">{title}</title>{b}</svg>\n')
if __name__=='__main__':
    os.makedirs(VOUT,exist_ok=True)
    for f in glob.glob(OUT+'*.svg')+glob.glob(VOUT+'*.svg'): os.remove(f)
    for no,slug,title,fn in VARS:
        for mode,p in PAL.items():
            w,h,b=fn(p,no+mode); open(f'{VOUT}{no}-{slug}-{mode}.svg','w').write(svg(w,h,b,f'G-Factor – {title} (arculati javaslat)'))
    # weboldalon használt fájlok
    for mode,p in PAL.items():
        w,h,b=v_fekvo(p,'h'); open(f'{OUT}logo-fekvo-{mode}.svg','w').write(svg(w,h,b,'G-Factor',pad=2))
        w,h,b=v_mobil(p,'m'); open(f'{OUT}logo-mobil-{mode}.svg','w').write(svg(w,h,b,'G-Factor',pad=2))
        w,h,b=v_jel(p,'j'); open(f'{OUT}g-jel-{mode}.svg','w').write(svg(w,h,b,'G-Factor G-jel',pad=0))
    w,h,b=v_ikon(PAL['sotet'],'f'); open(f'{OUT}favicon.svg','w').write(svg(w,h,b,'G-Factor',pad=0))
    print(sorted(os.listdir(OUT)), len(os.listdir(VOUT)))
