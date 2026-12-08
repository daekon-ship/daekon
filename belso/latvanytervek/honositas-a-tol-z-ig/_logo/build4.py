"""HONOSÍTÁS A-tól Z-ig – végleges „Út” logó (V3, finomított).
Jel: tömör A-sziluett, amelynek háromszög alakú belső tere maga az út. A felezővonal szaggatásai és
a kék célvonal (keresztszár) ugyanarra az enyészpontra futnak. Szóvédjegy: Hanken Grotesk,
az í ékezete a jel útszaggatásából képzett kék ék."""
import os, math
from build2 import text, bbox, font, INK, PAPER, PLAT, PLATD, BLUE, BLUEL, WHITE

OUT = "/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/arculat/vegleges"
IMG = "/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/img"
os.makedirs(OUT, exist_ok=True)

V = {
  "vilagos": dict(fg=INK, sub=PLATD, ac=BLUE, dash="#B8C1CD", bg=WHITE),
  "sotet":   dict(fg=PAPER, sub=PLAT, ac=BLUEL, dash="#5E6979", bg=INK),
  "fekete":  dict(fg=INK, sub=INK, ac=INK, dash=INK, bg=WHITE),
  "feher":   dict(fg=WHITE, sub=WHITE, ac=WHITE, dash=WHITE, bg=INK),
}

# ---------- a jel 100×100-as rácson ----------
VP = 15.0           # az út (belső háromszög) csúcsa = enyészpont
def inner_x(y, side):  # a belső (útszél) él x-e adott magasságban
    t = (y - VP) / (100 - VP)
    return 50 + side * 31.5 * t
def outer_x(y, side):
    t = y / 100
    return 50 + side * (5.0 + 42.0 * t)
def hw(y):  # felezővonal félszélessége (perspektíva)
    return 2.6 * (y - VP) / (100 - VP)

def mark(p):
    # A-sziluett: külső trapéz, lapos csúccsal (11 egység széles)
    outer = f"M{outer_x(0,-1):.2f} 0H{outer_x(0,1):.2f}L{outer_x(100,1):.2f} 100H{outer_x(100,-1):.2f}Z"
    # belső tér (út) – kivágás evenodd szabállyal
    inner = f"M50 {VP}L{inner_x(100,1):.2f} 100H{inner_x(100,-1):.2f}Z"
    body = f'<path d="{outer} {inner}" fill="{p["fg"]}" fill-rule="evenodd"/>'
    # kék célvonal: az útszélek közé illesztett trapéz
    y1, y2 = 58.0, 66.5
    bar = (f'<path d="M{inner_x(y1,-1):.2f} {y1}H{inner_x(y1,1):.2f}L{inner_x(y2,1):.2f} {y2}H{inner_x(y2,-1):.2f}Z" fill="{p["ac"]}"/>')
    # felezővonal: perspektivikusan rövidülő szaggatás (a célvonal alatt és felett)
    dashes = ""
    for a, b in [(76, 100), (39, 50), (26, 31.5), (19.5, 22)]:
        dashes += f'<path d="M{50-hw(a):.2f} {a}H{50+hw(a):.2f}L{50+hw(b):.2f} {b}H{50-hw(b):.2f}Z" fill="{p["dash"]}"/>'
    return body + bar + dashes, 100, 100

# ---------- szóvédjegy ----------
def wordmark(p, size=100):
    kw = dict(key="hanken", wght=700, wdth=None)
    # „honos” + pont nélküli ı + „tás” – az ékezetet külön, kék ékként rajzoljuk
    trk = -.012
    d1, w1 = text("honos", 0, 0, size, track=trk, **kw)
    g = trk * size
    di, wi = text("ı", w1 + g, 0, size, **kw)
    d3, w3 = text("tás", w1 + g + wi + g, 0, size, track=trk, **kw)
    W = w1 + g + wi + g + w3
    bb = bbox("ı", size, "hanken", 700); cx = w1 + g + (bb[0] + bb[2]) / 2
    xh = -bb[1]  # x-magasság
    # ék: a jel útszaggatásának ferde, keskenyedő változata
    asc = -bbox("h", size, "hanken", 700)[1]
    top = -asc; bot = top + .175*size
    acc = (f'<path d="M{cx-.055*size:.2f} {bot:.2f}L{cx+.075*size:.2f} {top:.2f}H{cx+.165*size:.2f}L{cx+.035*size:.2f} {bot:.2f}Z" fill="{p["ac"]}"/>')
    s = f'<path d="{d1}" fill="{p["fg"]}"/><path d="{di}" fill="{p["fg"]}"/><path d="{d3}" fill="{p["fg"]}"/>' + acc
    return s, W, xh

def tagline(p, size):
    d, w = text("a-tól z-ig", 0, 0, size, "hanken", 500, None, .02)
    return f'<path d="{d}" fill="{p["sub"]}"/>', w

def svg(body, w, h, pad=0):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad:.1f} {-pad:.1f} {w+2*pad:.1f} {h+2*pad:.1f}" width="{w+2*pad:.1f}" height="{h+2*pad:.1f}">{body}</svg>'

def fekvo(p):
    # jel 100 magas; a „honosítás” felső széle (h felszára) a jel tetejével, a tagline alapvonala a jel aljával egy vonalban
    ws = 58.0
    bb_h = bbox("h", ws, "hanken", 700); asc = -bb_h[1]
    wm, ww, xh = wordmark(p, ws)
    tg, tw = tagline(p, 24.0)
    x0 = 100 + 28
    base1 = 12 + asc            # a felszár teteje y=12-n
    s = mark(p)[0] + f'<g transform="translate({x0} {base1:.2f})">{wm}</g><g transform="translate({x0+2} {base1+33:.2f})">{tg}</g>'
    return s, x0 + max(ww, tw + 2), 100

def allo(p):
    ws = 54.0; wm, ww, xh = wordmark(p, ws); tg, tw = tagline(p, 25)
    W = max(ww, 100)
    s = (f'<g transform="translate({(W-100)/2:.2f} 0)">{mark(p)[0]}</g>'
         f'<g transform="translate({(W-ww)/2:.2f} 168)">{wm}</g><g transform="translate({(W-tw)/2:.2f} 202)">{tg}</g>')
    return s, W, 208

def szo(p):  # csak szóvédjegy (pl. nagyon széles, alacsony helyre)
    ws = 54.0; wm, ww, xh = wordmark(p, ws)
    bb_h = bbox("h", ws, "hanken", 700); asc = -bb_h[1]
    return f'<g transform="translate(0 {asc:.2f})">{wm}</g>', ww, asc + .23*ws

def icon(bg, p, pad=.2, rx=.22):
    S = 512; m = S * (1 - 2*pad)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}"><rect width="{S}" height="{S}" rx="{S*rx:.0f}" fill="{bg}"/>'
            f'<g transform="translate({S*pad:.1f} {S*pad:.1f}) scale({m/100:.4f})">{mark(p)[0]}</g></svg>')

for v, p in V.items():
    for name, fn in [("ut-fekvo", fekvo), ("ut-allo", allo), ("jel-ut", mark), ("ut-szovedjegy", szo)]:
        b, w, h = fn(p)
        open(f"{OUT}/04-{name}-{v}.svg", "w").write(svg(b, w, h))
ikon = icon(INK, V["sotet"]); ikon_kek = icon(BLUE, dict(V["feher"], ac="#BCD0FF", dash="#BCD0FF"))
open(f"{OUT}/04-ikon.svg", "w").write(ikon); open(f"{OUT}/04-ikon-kek.svg", "w").write(ikon_kek)
# weboldal
b, w, h = fekvo(V["sotet"]); open(f"{IMG}/logo-sotet.svg", "w").write(svg(b, w, h))
b, w, h = fekvo(V["vilagos"]); open(f"{IMG}/logo-vilagos.svg", "w").write(svg(b, w, h))
b, w, h = mark(V["sotet"]); open(f"{IMG}/logo-jel-sotet.svg", "w").write(svg(b, w, h))
open(f"{IMG}/favicon.svg", "w").write(icon(INK, V["sotet"], pad=.16))
print("kész")
