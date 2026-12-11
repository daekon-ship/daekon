"""Végleges logó csiszolt változata (2026-12-11): kék jelvény + HONOSÍTÁS + A-TÓL Z-IG.
Csiszolás: optikai igazítás a jelvény magasságához, az alcím pontosan a név szélességére feszítve,
élesebb út-részletek a jelvényben, álló változat, egyszínű változatok."""
import sys, io
from build2 import text, bbox, INK, PAPER, PLAT, PLATD, BLUE, WHITE
_o = sys.stdout; sys.stdout = io.StringIO()
from build4 import mark as _mark_v3
sys.stdout = _o
OUT = "/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/arculat/logo"
IMG = "/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/img"
import os; os.makedirs(OUT, exist_ok=True)

PAL = {
  "vilagos": dict(fg=INK, sub="#4E5866", rule="#10151D", ro=.18, tile=BLUE, tfg=WHITE, tac="#CFE0FF", tdash="#9DBBFF", acc=BLUE),
  "sotet":   dict(fg=PAPER, sub="#AEB8C6", rule="#F7F8FA", ro=.22, tile=BLUE, tfg=WHITE, tac="#CFE0FF", tdash="#9DBBFF", acc="#7EA4FF"),
  "fekete":  dict(fg=INK, sub=INK, rule=INK, ro=.35, tile=INK, tfg=WHITE, tac=WHITE, tdash=WHITE, acc=INK),
  "feher":   dict(fg=WHITE, sub=WHITE, rule=WHITE, ro=.4, tile=WHITE, tfg=INK, tac=INK, tdash=INK, acc=WHITE),
}
KW = dict(key="archivo", wght=700, wdth=112)
SZ, TRK = 40, .035

# ---- jel V4: vastagabb szárak, kevesebb, de jól látható útszaggatás (kis méretben is olvasható) ----
VP4 = 22.0
def _in(y, side): return 50 + side * 27.0 * (y - VP4) / (100 - VP4)
def _out(y, side): return 50 + side * (5.5 + 42.0 * y / 100)
def _hw(y): return 3.3 * (y - VP4) / (100 - VP4)
def mark(p):
    outer = f"M{_out(0,-1):.2f} 0H{_out(0,1):.2f}L{_out(100,1):.2f} 100H{_out(100,-1):.2f}Z"
    inner = f"M50 {VP4}L{_in(100,1):.2f} 100H{_in(100,-1):.2f}Z"
    body = f'<path d="{outer} {inner}" fill="{p["fg"]}" fill-rule="evenodd"/>'
    y1, y2 = 57.0, 66.5
    bar = f'<path d="M{_in(y1,-1):.2f} {y1}H{_in(y1,1):.2f}L{_in(y2,1):.2f} {y2}H{_in(y2,-1):.2f}Z" fill="{p["ac"]}"/>'
    dashes = ""
    for a, b in [(75, 100), (35, 50)]:
        dashes += f'<path d="M{50-_hw(a):.2f} {a}H{50+_hw(a):.2f}L{50+_hw(b):.2f} {b}H{50-_hw(b):.2f}Z" fill="{p["dash"]}"/>'
    return body + bar + dashes, 100, 100

def tile(p, S=100, rx=.22, pad=.185):
    m = S * (1 - 2 * pad)
    mp = dict(fg=p["tfg"], ac=p["tac"], dash=p["tdash"])
    return (f'<rect width="{S}" height="{S}" rx="{S*rx:.2f}" fill="{p["tile"]}"/>'
            f'<g transform="translate({S*pad:.2f} {S*pad*1.02:.2f}) scale({m/100:.4f})">{mark(mp)[0]}</g>')

def name(p):
    """HONOSÍTÁS, az Í ékezete a jel útszaggatásából képzett kék ék. Visszaad: (svg, vizuális bal, vizuális jobb, cap, ékezet teteje)."""
    g = TRK * SZ
    d1, w1 = text("HONOS", 0, 0, SZ, track=TRK, **KW)
    di, wi = text("I", w1 + g, 0, SZ, **KW)
    d3, w3 = text("TÁS", w1 + g + wi + g, 0, SZ, track=TRK, **KW)
    bi = bbox("I", SZ, **KW); cx = w1 + g + (bi[0] + bi[2]) / 2
    cap = -bbox("H", SZ, **KW)[1]
    ba = bbox("Á", SZ, **KW); top = ba[1]; bot = -cap - .07 * SZ; s = SZ
    acc = f'<path d="M{cx-.10*s:.2f} {bot:.2f}L{cx+.02*s:.2f} {top:.2f}H{cx+.13*s:.2f}L{cx+.01*s:.2f} {bot:.2f}Z" fill="{p["acc"]}"/>'
    body = f'<path d="{d1}{di}{d3}" fill="{p["fg"]}"/>' + acc
    xl = bbox("H", SZ, **KW)[0]
    bs = bbox("S", SZ, **KW); xr = w1 + g + wi + g + (w3 - (text("S", 0, 0, SZ, **KW)[1])) + bs[2]
    return body, xl, xr, cap, -top

def tagline(p, width, size=15, trk=.24):
    """A-TÓL Z-IG, utána az út felezővonala (szaggatott) a név jobb széléig."""
    t = "A-TÓL Z-IG"
    d, _ = text(t, 0, 0, size, "mono", None, None, trk)
    b = bbox(t, size, "mono", None, None, trk)
    capm = -bbox("A", size, "mono", None, None)[1]
    x = b[2] - b[0] + 14; y = -capm / 2 - 1.1
    dash = ""
    L, G = 9.0, 6.0
    while x + 3 < width:
        w = min(L, width - x)
        dash += f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="2.2" rx="1.1"/>'
        x += L + G
    return d, b, dash

def fekvo(p):
    S = 100; body = tile(p, S)
    nm, xl, xr, cap, acc_top = name(p)
    x0 = S + 24 - xl
    base1 = 14 + acc_top
    td, tb, dash = tagline(p, xr - xl)
    base2 = 84
    body += f'<g transform="translate({x0:.2f} {base1:.2f})">{nm}</g>'
    body += f'<g transform="translate({x0+xl-tb[0]:.2f} {base2})"><path d="{td}" fill="{p["sub"]}"/></g>'
    body += f'<g transform="translate({x0+xl:.2f} {base2})" fill="{p["acc"]}">{dash}</g>'
    return body, x0 + xr, S

def allo(p):
    """Álló: kisebb jelvény középen, alatta a név, alatta középre zárt alcím két oldalán útfelező-szaggatással."""
    nm, xl, xr, cap, acc_top = name(p)
    W = xr - xl; S = round(W * .36)
    body = f'<g transform="translate({(W-S)/2:.2f} 0)">{tile(p, S, pad=.17)}</g>'
    base1 = S + 24 + acc_top
    body += f'<g transform="translate({-xl:.2f} {base1:.2f})">{nm}</g>'
    size, trk = 13.5, .3
    t = "A-TÓL Z-IG"
    d, _ = text(t, 0, 0, size, "mono", None, None, trk)
    tb = bbox(t, size, "mono", None, None, trk); tw = tb[2] - tb[0]
    capm = -bbox("A", size, "mono", None, None)[1]
    base2 = base1 + 30
    tx = (W - tw) / 2
    body += f'<g transform="translate({tx-tb[0]:.2f} {base2:.2f})"><path d="{d}" fill="{p["sub"]}"/></g>'
    y = base2 - capm / 2 - 1.1; L, G = 8.0, 5.5; dash = ""
    x = tx - 12
    while x - L > -0.5:
        dash += f'<rect x="{x-L:.2f}" y="{y:.2f}" width="{L}" height="2.2" rx="1.1"/>'; x -= L + G
    x = tx + tw + 12
    while x + L < W + .5:
        dash += f'<rect x="{x:.2f}" y="{y:.2f}" width="{L}" height="2.2" rx="1.1"/>'; x += L + G
    body += f'<g fill="{p["acc"]}">{dash}</g>'
    return body, W, base2 + 2

def svg(body, w, h, pad=0):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad:.1f} {-pad:.1f} {w+2*pad:.1f} {h+2*pad:.1f}" width="{w+2*pad:.1f}" height="{h+2*pad:.1f}">{body}</svg>'

if __name__ == "__main__":
    for v in PAL:
        b, w, h = fekvo(PAL[v]); open(f"{OUT}/honositas-logo-fekvo-{v}.svg", "w").write(svg(b, w, h, 12))
        b, w, h = allo(PAL[v]); open(f"{OUT}/honositas-logo-allo-{v}.svg", "w").write(svg(b, w, h, 22))
    open(f"{OUT}/honositas-logo-ikon.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">{tile(PAL["sotet"], 100, rx=.22, pad=.16)}</svg>')
    # weboldal fejléce és favicon
    for v in ("sotet", "vilagos"):
        b, w, h = fekvo(PAL[v]); open(f"{IMG}/logo-fejlec-{v}.svg", "w").write(svg(b, w, h))
    open(f"{IMG}/favicon.svg", "w").write(open(f"{OUT}/honositas-logo-ikon.svg").read())
    print("ok", fekvo(PAL["sotet"])[1])
