"""Fejléc-lockupok a végleges „Út” jelhez (2026-12-08). A jel geometriája változatlan (build4.mark)."""
from build2 import text, bbox, INK, PAPER, PLAT, PLATD, BLUE, BLUEL, WHITE
import sys, io
_o=sys.stdout; sys.stdout=io.StringIO()
from build4 import mark, wordmark, svg, V
sys.stdout=_o
IMG = "/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/img"

def caps(p, size, wdth=112, wght=700, trk=.035, acc=None):
    """HONOSÍTÁS – az Í ékezete a jel útszaggatásából képzett ék."""
    kw = dict(key="archivo", wght=wght, wdth=wdth)
    g = trk*size
    d1, w1 = text("HONOS", 0, 0, size, track=trk, **kw)
    di, wi = text("I", w1+g, 0, size, **kw)
    d3, w3 = text("TÁS", w1+g+wi+g, 0, size, track=trk, **kw)
    W = w1+g+wi+g+w3
    bi = bbox("I", size, **kw); cx = w1+g+(bi[0]+bi[2])/2
    cap = -bbox("H", size, **kw)[1]
    # ék: a Á ékezetével azonos magasságban
    ba = bbox("Á", size, **kw); top = ba[1]; bot = -cap - .07*size
    s = size
    a = (f'<path d="M{cx-.10*s:.2f} {bot:.2f}L{cx+.02*s:.2f} {top:.2f}H{cx+.13*s:.2f}L{cx+.01*s:.2f} {bot:.2f}Z" fill="{acc or p["ac"]}"/>')
    body = f'<path d="{d1}" fill="{p["fg"]}"/><path d="{di}" fill="{p["fg"]}"/><path d="{d3}" fill="{p["fg"]}"/>' + a
    return body, W, cap, -top

def tile(p, S=100, bg=BLUE, rx=.2, pad=.19, border=None):
    m = S*(1-2*pad)
    pp = dict(p, fg=WHITE, ac="#BCD0FF", dash="#8FB0FF") if bg == BLUE else p
    b = f' stroke="{border}" stroke-width="{S*.02:.2f}"' if border else ""
    return (f'<rect x="{S*.01 if border else 0:.2f}" y="{S*.01 if border else 0:.2f}" width="{S*(.98 if border else 1):.2f}" height="{S*(.98 if border else 1):.2f}" rx="{S*rx:.1f}" fill="{bg}"{b}/>'
            f'<g transform="translate({S*pad:.2f} {S*pad*1.02:.2f}) scale({m/100:.4f})">{mark(pp)[0]}</g>')

def mono(s, size, col, trk=.2):
    d, w = text(s, 0, 0, size, "mono", None, None, trk)
    return f'<path d="{d}" fill="{col}"/>', w

def h1(p):  # kék jelvény + verzál név + mono alcím
    S = 100; body = tile(p, S)
    wm, ww, cap, top = caps(p, 40)
    x0 = S + 26
    y1 = 14 + top            # ékezet teteje a jelvény felső részénél
    tg, tw = mono("A-TÓL Z-IG", 18, p["sub"], .26)
    rule = f'<rect x="{x0}" y="{y1+20:.2f}" width="{ww:.2f}" height="1.6" fill="{p["sub"]}" opacity=".35"/>'
    body += f'<g transform="translate({x0} {y1:.2f})">{wm}</g>' + rule + f'<g transform="translate({x0} {y1+48:.2f})">{tg}</g>'
    return body, x0+max(ww, tw), S

def h2(p):  # jel + verzál név | a-tól z-ig, egy sorban
    wm, ww, cap, top = caps(p, 46)
    body = f'<g transform="scale(1)">{mark(p)[0]}</g>'
    x0 = 100 + 30; base = 100 - 24
    body += f'<g transform="translate({x0} {base})">{wm}</g>'
    x1 = x0 + ww + 22
    body += f'<rect x="{x1}" y="{base-cap-2:.2f}" width="2" height="{cap+4:.2f}" fill="{p["sub"]}" opacity=".5"/>'
    d, tw = text("A-tól Z-ig", 0, 0, 34, "hanken", 500, None, 0)
    body += f'<g transform="translate({x1+22} {base})"><path d="{d}" fill="{p["sub"]}"/></g>'
    return body, x1+22+tw, 100

def h3(p):  # sötét jelvény kerettel + kisbetűs név + kék mono alcím
    S = 100; body = tile(p, S, bg="#161B24", border="rgba(247,248,250,.18)")
    wm, ww, xh = wordmark(p, 50)
    asc = -bbox("h", 50, "hanken", 700)[1]
    x0 = S + 24; b1 = 16 + asc
    tg, tw = mono("A-TÓL Z-IG", 16, p["ac"], .28)
    body += f'<g transform="translate({x0} {b1:.2f})">{wm}</g><g transform="translate({x0+2} {b1+34:.2f})">{tg}</g>'
    return body, x0+max(ww, tw), S

if __name__ == "__main__":
    for n, fn in [("h1", h1)]:
        for v in ("sotet", "vilagos"):
            b, w, h = fn(V[v]); open(f"{IMG}/logo-fejlec-{v}.svg", "w").write(svg(b, w, h))
    print("ok")
    # favicon a fejléc-jelvényhez igazítva (kék alap)
    from build2 import BLUE as _B
    open(f"{IMG}/favicon.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{tile(V["sotet"], 100, rx=.22, pad=.16)}</svg>')
