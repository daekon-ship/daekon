"""HONOSÍTÁS A-tól Z-ig – végleges csomag a 3. (Rendszám-szóvédjegy) és 4. (Út) irányhoz."""
import os, math, sys
sys.argv = ["x"]
from build2 import text, bbox, stars, INK, PAPER, PLAT, PLATD, BLUE, BLUEL, EUB, WHITE

OUT = "/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/arculat/vegleges"
os.makedirs(OUT, exist_ok=True)

# Változatok: színes világos / színes sötét / fekete egyszínű / fehér negatív
V = {
  "vilagos": dict(fg=INK, sub=PLATD, ac=BLUE, plate=WHITE, band=EUB, bandtxt=WHITE, star="#FFD54A", dash="#C5CCD6", bg=WHITE),
  "sotet":   dict(fg=PAPER, sub=PLAT, ac=BLUEL, plate="none", band=EUB, bandtxt=WHITE, star="#FFD54A", dash=PLATD, bg=INK),
  "fekete":  dict(fg=INK, sub=INK, ac=INK, plate="none", band=INK, bandtxt=WHITE, star=WHITE, dash=INK, bg=WHITE),
  "feher":   dict(fg=WHITE, sub=WHITE, ac=WHITE, plate="none", band=WHITE, bandtxt=INK, star=INK, dash=WHITE, bg=INK),
}

def svg(body, w, h, pad=0, bg=None):
    W = w + 2*pad; H = h + 2*pad
    b = f'<rect width="{W:.1f}" height="{H:.1f}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {H:.1f}" width="{W:.1f}" height="{H:.1f}">{b}<g transform="translate({pad} {pad})">{body}</g></svg>'

# ---------- 3. Rendszám-szóvédjegy ----------
def plate3(p, sub=True):
    t, w = text("HONOSÍTÁS", 0, 0, 30, "archivo", 700, 62, .05)
    W = 26 + w + 16
    s = (f'<rect x="1.5" y="1.5" width="{W-3:.1f}" height="45" rx="5" fill="{p["plate"]}" stroke="{p["fg"]}" stroke-width="3"/>'
         f'<rect x="5" y="5" width="15" height="38" rx="2" fill="{p["band"]}"/>' + stars(12.5, 16, 4.6, dot=.75, col=p["star"]) +
         f'<path d="{text("H", 9, 39, 10, "archivo", 700, 80)[0]}" fill="{p["bandtxt"]}"/>'
         f'<g transform="translate(28 36)"><path d="{t}" fill="{p["fg"]}"/></g>')
    H = 48
    if sub:
        st, ws = text("A-TÓL Z-IG", 0, 0, 10.5, "mono", None, None, .36)
        s += f'<g transform="translate({(W-ws)/2:.1f} 66)"><path d="{st}" fill="{p["sub"]}"/></g>'; H = 68
    return s, W, H

def sq3(p):  # négyzetes jel a 3-as családhoz (profilkép, favicon)
    r1, w1 = text("A-TÓL", 0, 0, 19, "archivo", 700, 62, .04); r2, w2 = text("Z-IG", 0, 0, 19, "archivo", 700, 62, .04)
    W = 22 + max(w1, w2) + 9
    s = (f'<rect x="1.5" y="1.5" width="{W-3:.1f}" height="57" rx="6" fill="{p["plate"]}" stroke="{p["fg"]}" stroke-width="3"/>'
         f'<rect x="5" y="5" width="13" height="50" rx="2" fill="{p["band"]}"/>' + stars(11.5, 16, 4.2, dot=.7, col=p["star"]) +
         f'<path d="{text("H", 7.6, 49, 9, "archivo", 700, 80)[0]}" fill="{p["bandtxt"]}"/>'
         f'<g transform="translate(23 27)"><path d="{r1}" fill="{p["fg"]}"/></g><g transform="translate(23 50)"><path d="{r2}" fill="{p["fg"]}"/></g>')
    return s, W, 60

# ---------- 4. Út ----------
def road(p):  # finomított út-A: tisztább perspektíva, három szaggatott felezővonal
    s = (f'<path d="M0 64L25 0H31L14 64Z" fill="{p["fg"]}"/><path d="M64 64L39 0H33L50 64Z" fill="{p["fg"]}"/>'
         f'<path d="M18.1 43H45.9L44.5 39H19.5Z" fill="{p["ac"]}"/>'
         f'<path d="M30.2 64H33.8L33.4 52H30.6Z" fill="{p["dash"]}"/><path d="M30.9 33H33.1L32.9 26H31.1Z" fill="{p["dash"]}"/><path d="M31.4 17H32.6L32.5 12H31.5Z" fill="{p["dash"]}"/>')
    return s, 64, 64

def word4(x, y, p, size=30):
    d, w = text("honosítás", x, y, size, "hanken", 700, None, -.01)
    d2, w2 = text("a-tól z-ig", x + 1, y + size*.64, size*.48, "hanken", 500, None, .01)
    return f'<path d="{d}" fill="{p["fg"]}"/><path d="{d2}" fill="{p["ac"]}"/>', max(w, w2)

def lock4_h(p):
    m, mw, mh = road(p); H = 64
    ws, ww = word4(mw + 18, 36, p)
    return m + ws, mw + 18 + ww, H

def lock4_v(p):
    m, mw, mh = road(p)
    d, w = text("honosítás", 0, 0, 30, "hanken", 700, None, -.01)
    d2, w2 = text("a-tól z-ig", 0, 0, 14.4, "hanken", 500, None, .01)
    W = max(w, w2, mw)
    s = (f'<g transform="translate({(W-mw)/2:.1f} 0)">{m}</g>'
         f'<g transform="translate({(W-w)/2:.1f} 100)"><path d="{d}" fill="{p["fg"]}"/></g>'
         f'<g transform="translate({(W-w2)/2:.1f} 120)"><path d="{d2}" fill="{p["ac"]}"/></g>')
    return s, W, 124

def icon(markfn, p_dark, bg=INK, rx=20, scale=.7):
    s, w, h = markfn(p_dark); S = 100; k = min(S*scale / w, S*scale / h)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}"><rect width="{S}" height="{S}" rx="{rx}" fill="{bg}"/><g transform="translate({(S-w*k)/2:.2f} {(S-h*k)/2:.2f}) scale({k:.4f})">{s}</g></svg>'

files = {}
def save(name, content):
    open(f"{OUT}/{name}", "w").write(content); files[name] = content

for v, p in V.items():
    b, w, h = plate3(p); save(f"03-rendszam-{v}.svg", svg(b, w, h))
    b, w, h = plate3(p, sub=False); save(f"03-rendszam-alcim-nelkul-{v}.svg", svg(b, w, h))
    b, w, h = sq3(p); save(f"03-jel-negyzetes-{v}.svg", svg(b, w, h))
    b, w, h = lock4_h(p); save(f"04-ut-fekvo-{v}.svg", svg(b, w, h))
    b, w, h = lock4_v(p); save(f"04-ut-allo-{v}.svg", svg(b, w, h))
    b, w, h = road(p); save(f"04-jel-ut-{v}.svg", svg(b, w, h))
save("03-ikon.svg", icon(sq3, V["sotet"]))
save("04-ikon.svg", icon(road, V["sotet"]))
save("04-ikon-kek.svg", icon(road, dict(V["feher"], ac=WHITE, dash="#9DB9FF"), bg=BLUE))
print(len(files), "fájl")
