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

def gjel(fg, ac, size=100, x=0, y=0, band=13, dw=1.6, sw=None, **_):
    """„Kivezető út” – Út-G (V2c, 2026.12.09.): maga a G egy út. A G szárától indul
    (a kiindulópont), körbejárja a betűt, majd a G nyílásánál kifut a képből – a megoldás felé.
    Középen arany szaggatott felezővonal. Az ügyfél kérése: „a kivezető utat, a megoldás felé vezető utat szimbolizálja”."""
    if sw: band=sw*1.6; dw=sw*0.22
    R=32; end=284
    t0=0; x0,y0=50+R,50.0
    t=math.radians(end); x1,y1=50+R*math.cos(t),50+R*math.sin(t); tx,ty=-math.sin(t),math.cos(t)
    ex=(32,-14); L=math.hypot(*ex); ux,uy=ex[0]/L,ex[1]/L; X3,Y3=x1+ex[0],y1+ex[1]
    path=(f'M52 50 H{x0:.2f} A{R} {R} 0 1 1 {x1:.2f} {y1:.2f} '
          f'C{x1+tx*12:.2f} {y1+ty*12:.2f} {X3-ux*12:.2f} {Y3-uy*12:.2f} {X3:.2f} {Y3:.2f}')
    o=(f'<path d="{path}" fill="none" stroke="{fg}" stroke-width="{band}" stroke-linejoin="round"/>'
       f'<path d="{path}" fill="none" stroke="{ac}" stroke-width="{dw}" stroke-dasharray="{dw*2:.2f} {dw*1.6:.2f}"/>'
       f'<circle cx="52" cy="50" r="{band/2:.2f}" fill="{fg}"/>')
    return f'<g transform="translate({x:g} {y:g}) scale({size/100:g}) translate(-8 4)">{o}</g>'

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
    return 100,100,f'<rect width="100" height="100" rx="20" fill="{bg}"/>'+gjel(p['fg'],p['ac'],size=84,x=8,y=8,sw=9)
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
