"""HONOSÍTÁS A-tól Z-ig – 10 logóirány (V2). Minden szöveg görbére alakítva (Archivo, Hanken Grotesk, IBM Plex Mono – OFL)."""
import os, math
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

F = {
    "archivo": "/home/claude/daekon/public/latvanytervek/automentes-mohacs/fonts/archivo-var.woff",
    "hanken": "/home/claude/daekon/public/latvanytervek/balogh-beatrix/fonts/hanken-var.woff",
    "mono": "/home/claude/daekon/public/latvanytervek/automentes-mohacs/fonts/plex-mono-medium.woff",
}
OUT = "/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/arculat/v2"
os.makedirs(OUT, exist_ok=True)
_c = {}
def font(key, wght=None, wdth=None):
    k = (key, wght, wdth)
    if k not in _c:
        f = TTFont(F[key])
        if "fvar" in f:
            loc = {}
            for a in f["fvar"].axes:
                if a.axisTag == "wght" and wght: loc["wght"] = wght
                if a.axisTag == "wdth" and wdth: loc["wdth"] = wdth
            f = instancer.instantiateVariableFont(f, loc)
        _c[k] = f
    return _c[k]

def text(s, x, y, size, key="archivo", wght=700, wdth=100, track=0.0):
    f = font(key, wght, wdth); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    sc = size / upm; pen = SVGPathPen(gs); cx = 0.0
    for ch in s:
        g = cmap.get(ord(ch))
        if g is None: cx += size * .28; continue
        gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, x + cx, y)))
        cx += f["hmtx"][g][0] * sc + track * size
    return pen.getCommands(), cx - track * size

def bbox(s, size, key="archivo", wght=700, wdth=100, track=0.0):
    f = font(key, wght, wdth); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    sc = size / upm; bp = BoundsPen(gs); cx = 0
    for ch in s:
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(bp, (sc, 0, 0, -sc, cx, 0)))
        cx += f["hmtx"][g][0] * sc + track * size
    return bp.bounds  # xmin, ymin(top, neg), xmax, ymax

def glyph(ch, size, key="archivo", wght=700, wdth=100):
    return text(ch, 0, 0, size, key, wght, wdth)

INK = "#10151D"; PAPER = "#F7F8FA"; PLAT = "#A8B1BE"; PLATD = "#5B6573"; BLUE = "#2563EB"; BLUEL = "#7EA4FF"; EUB = "#1E44C8"; WHITE = "#FFFFFF"
def pal(dark):
    return dict(fg=PAPER if dark else INK, sub=PLAT if dark else PLATD, ac=BLUEL if dark else BLUE, bg=INK if dark else WHITE, soft=PLATD if dark else "#C5CCD6")

def stars(cx, cy, r, n=12, dot=1.0, col="#FFD54A"):
    return "".join(f'<circle cx="{cx + r*math.cos(2*math.pi*i/n):.2f}" cy="{cy + r*math.sin(2*math.pi*i/n):.2f}" r="{dot}" fill="{col}"/>' for i in range(n))

# ---------------- szóvédjegy-stílusok ----------------
def W_A(x, H, p):  # Archivo verzál + Hanken alcím
    d, w = text("HONOSÍTÁS", x, H/2 + 3, 23, "archivo", 700, 86, .075)
    d2, w2 = text("A-tól Z-ig", x, H/2 + 22, 13, "hanken", 500, None, .02)
    return f'<path d="{d}" fill="{p["fg"]}"/><path d="{d2}" fill="{p["sub"]}"/>', max(w, w2)
def W_B(x, H, p):  # Hanken kisbetű
    d, w = text("honosítás", x, H/2 + 5, 30, "hanken", 700, None, -.01)
    d2, w2 = text("a-tól z-ig", x + 1, H/2 + 24, 14.5, "hanken", 500, None, .01)
    return f'<path d="{d}" fill="{p["fg"]}"/><path d="{d2}" fill="{p["ac"]}"/>', max(w, w2)
def W_C(x, H, p):  # széles, ritkított verzál + mono alcím
    d, w = text("HONOSÍTÁS", x, H/2 + 2, 19, "archivo", 600, 100, .16)
    d2, w2 = text("A-TÓL Z-IG", x + 1, H/2 + 20, 10, "mono", None, None, .32)
    return f'<path d="{d}" fill="{p["fg"]}"/><path d="{d2}" fill="{p["sub"]}"/>', max(w, w2)

# ---------------- jelek: (svg, szélesség, magasság) ----------------
def m1(p):  # Import – sablonbetűs „AZ” ládajelölés
    a, wa = text("A", 9, 47, 40, "archivo", 800, 70); z, wz = text("Z", 9 + wa + 3, 47, 40, "archivo", 800, 70)
    W = 9 + wa + 3 + wz + 9
    mid = 'm1mask' + str(id(p) % 9999)
    mask = (f'<mask id="{mid}" maskUnits="userSpaceOnUse"><rect width="{W}" height="64" fill="#fff"/>'
            f'<rect x="0" y="31.5" width="{W}" height="3.2" fill="#000"/>'
            f'</mask>')
    s = (f'<defs>{mask}</defs><rect x="1.5" y="1.5" width="{W-3:.1f}" height="61" rx="3" fill="none" stroke="{p["fg"]}" stroke-width="3"/>'
         f'<g mask="url(#{mid})"><path d="{a}" fill="{p["fg"]}"/><path d="{z}" fill="{p["ac"]}"/></g>')
    return s, W, 64

def m2(p):  # Négyzetes tábla – két sor: A-TÓL / Z-IG
    r1, w1 = text("A-TÓL", 0, 0, 19, "archivo", 700, 62, .04); r2, w2 = text("Z-IG", 0, 0, 19, "archivo", 700, 62, .04)
    W = 22 + max(w1, w2) + 9
    s = (f'<rect x="1.5" y="1.5" width="{W-3:.1f}" height="57" rx="6" fill="{WHITE if p["bg"]==WHITE else "none"}" stroke="{p["fg"]}" stroke-width="3"/>'
         f'<rect x="5" y="5" width="13" height="50" rx="2" fill="{EUB}"/>' + stars(11.5, 16, 4.2, dot=.7) +
         f'<path d="{text("H", 7.6, 49, 9, "archivo", 700, 80)[0]}" fill="#fff"/>'
         f'<g transform="translate(23 27)"><path d="{r1}" fill="{p["fg"]}"/></g><g transform="translate(23 50)"><path d="{r2}" fill="{p["fg"]}"/></g>')
    return s, W, 60

def m3(p):  # Rendszám-szóvédjegy – a teljes név egy táblán
    t, w = text("HONOSÍTÁS", 0, 0, 30, "archivo", 700, 62, .05)
    W = 26 + w + 16
    sub, ws = text("A-TÓL Z-IG", 0, 0, 10.5, "mono", None, None, .36)
    s = (f'<rect x="1.5" y="1.5" width="{W-3:.1f}" height="45" rx="5" fill="{WHITE if p["bg"]==WHITE else "none"}" stroke="{p["fg"]}" stroke-width="3"/>'
         f'<rect x="5" y="5" width="15" height="38" rx="2" fill="{EUB}"/>' + stars(12.5, 16, 4.6, dot=.75) +
         f'<path d="{text("H", 9, 39, 10, "archivo", 700, 80)[0]}" fill="#fff"/>'
         f'<g transform="translate(28 36)"><path d="{t}" fill="{p["fg"]}"/></g>'
         f'<g transform="translate({(W-ws)/2:.1f} 66)"><path d="{sub}" fill="{p["sub"]}"/></g>')
    return s, W, 68

def m4(p):  # Út-A – perspektivikus út, kék célvonal mint keresztszár
    s = (f'<path d="M0 64L25 1H31L14 64Z" fill="{p["fg"]}"/><path d="M64 64L39 1H33L50 64Z" fill="{p["fg"]}"/>'
         f'<path d="M17.6 44H46.4L45 40H19Z" fill="{p["ac"]}"/>'
         f'<rect x="30.4" y="50" width="3.2" height="10" fill="{p["soft"]}"/><rect x="31" y="28" width="2" height="6" fill="{p["soft"]}"/><rect x="31.4" y="15" width="1.2" height="4" fill="{p["soft"]}"/>')
    return s, 64, 64

def m5(p):  # Pontsor – A-tól Z-ig, a végén a célnégyzet (önálló szóvédjegy)
    d, w = text("HONOSÍTÁS", 0, 24, 26, "archivo", 650, 92, .1)
    a, wa = text("A", 0, 47, 11, "mono", None, None); z, wz = text("Z", 0, 47, 11, "mono", None, None)
    x0 = wa + 9; x1 = w - wz - 9 - 9; n = 6; step = (x1 - x0) / n
    dots = ""
    for i in range(n):
        op = .25 + .75 * i / (n - 1)
        dots += f'<circle cx="{x0 + i*step + 3:.1f}" cy="43" r="3" fill="{p["ac"]}" fill-opacity="{op:.2f}"/>'
    dots += f'<rect x="{x1+2:.1f}" y="38" width="10" height="10" rx="1.5" fill="{p["ac"]}"/>'
    s = (f'<path d="{d}" fill="{p["fg"]}"/><path d="{a}" fill="{p["sub"]}"/>'
         f'<g transform="translate({w-wz:.1f} 0)"><path d="{z}" fill="{p["sub"]}"/></g>' + dots)
    return s, w, 50

def m6(p):  # Ékezet – az Í ékezete kék „EU-sáv”
    size = 34; kw = dict(key="archivo", wght=700, wdth=78, track=.06)
    d1, w1 = text("HONOS", 0, 42, size, **kw)
    gap = .06 * size
    di, wi = text("I", w1 + gap, 42, size, **kw)
    d3, w3 = text("TÁS", w1 + gap + wi + gap, 42, size, **kw)
    W = w1 + gap + wi + gap + w3
    ix = w1 + gap; bb = bbox("I", size, "archivo", 700, 78)
    cx = ix + (bb[0] + bb[2]) / 2
    acc = f'<path d="M{cx-2:.1f} 12.5L{cx+6.5:.1f} 2H{cx+13:.1f}L{cx+4.5:.1f} 12.5Z" fill="{p["ac"]}"/>'
    sub, ws = text("A-TÓL Z-IG", 0, 0, 10, "mono", None, None, .42)
    s = (f'<path d="{d1}" fill="{p["fg"]}"/><path d="{di}" fill="{p["fg"]}"/><path d="{d3}" fill="{p["fg"]}"/>' + acc +
         f'<rect x="0" y="52" width="{W:.1f}" height="1" fill="{p["sub"]}"/>'
         f'<g transform="translate({W-ws:.1f} 68)"><path d="{sub}" fill="{p["sub"]}"/></g>')
    return s, W, 70

def m7(p):  # H – a keresztszár egy kis rendszámtábla
    az, waz = text("A–Z", 0, 0, 10.5, "archivo", 700, 70, .02)
    s = (f'<rect x="0" y="0" width="12" height="62" rx="1" fill="{p["fg"]}"/><rect x="50" y="0" width="12" height="62" rx="1" fill="{p["fg"]}"/>'
         f'<rect x="6" y="22" width="50" height="18" rx="3" fill="{WHITE}" stroke="{p["fg"]}" stroke-width="2.5"/>'
         f'<rect x="9" y="25" width="7" height="12" rx="1" fill="{EUB}"/>'
         f'<g transform="translate({19 + (34-waz)/2:.1f} 35)"><path d="{az}" fill="{INK}"/></g>')
    return s, 62, 62

def m8(p):  # Okmány – hajtott sarkú irat, kivágott Z, kék sarok
    s = (f'<path d="M0 0H34L50 16V64H0Z" fill="{p["fg"]}"/><path d="M34 0V16H50Z" fill="{p["ac"]}"/>'
         f'<path d="M12 25H37L13 51H38" fill="none" stroke="{p["bg"]}" stroke-width="6.5" stroke-linejoin="miter" stroke-miterlimit="10"/>')
    return s, 50, 64

def m9(p):  # Átlépés – két négyzet: külföldi (körvonal) és magyar (kék)
    s = (f'<rect x="22" y="0" width="38" height="38" rx="3" fill="{p["ac"]}"/>'
         f'<rect x="1.75" y="21.75" width="38" height="38" rx="3" fill="none" stroke="{p["fg"]}" stroke-width="3.5"/>'
         f'<path d="M22 20H41.5V38H22Z" fill="{p["fg"]}"/>')
    return s, 60, 60

def m10(p):  # Embléma – körirat, közepén mini rendszám
    cx = cy = 44; R = 42; rb = 31; size = 10.4; kw = dict(key="archivo", wght=700, wdth=80)
    s = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{p["fg"]}" stroke-width="2.5"/><circle cx="{cx}" cy="{cy}" r="27" fill="none" stroke="{p["fg"]}" stroke-width="1"/>'
    def arc(txt, top=True):
        out = ""; tr = .2 * size
        advs = []
        for ch in txt:
            d, a = glyph(ch, size, **kw); advs.append((d, a))
        total = sum(a for _, a in advs) + tr * (len(advs) - 1)
        r = rb if top else rb + 7.8
        span = total / r; ang = (-math.pi/2 - span/2) if top else (math.pi/2 + span/2)
        for d, a in advs:
            mid = ang + (a/2)/r * (1 if top else -1)
            x = cx + r*math.cos(mid); y = cy + r*math.sin(mid)
            rot = math.degrees(mid) + (90 if top else -90)
            out += f'<g transform="translate({x:.2f} {y:.2f}) rotate({rot:.2f}) translate({-a/2:.2f} 0)"><path d="{d}" fill="{p["fg"]}"/></g>'
            ang += ((a + tr)/r) * (1 if top else -1)
        return out
    s += arc("HONOSÍTÁS", True) + arc("A-TÓL Z-IG", False)
    s += f'<circle cx="{cx-R+8.5}" cy="{cy}" r="1.8" fill="{p["ac"]}"/><circle cx="{cx+R-8.5}" cy="{cy}" r="1.8" fill="{p["ac"]}"/>'
    az, waz = text("A–Z", 0, 0, 13, "archivo", 700, 66, .03)
    s += (f'<rect x="{cx-20}" y="{cy-9}" width="40" height="18" rx="3" fill="{WHITE}" stroke="{p["fg"]}" stroke-width="2"/>'
          f'<rect x="{cx-17.5}" y="{cy-6.5}" width="6.5" height="13" rx="1" fill="{EUB}"/>'
          f'<g transform="translate({cx-8+(25-waz)/2:.1f} {cy+5})"><path d="{az}" fill="{INK}"/></g>')
    return s, 88, 88

CONCEPTS = [
    (1, "import", "Import", m1, W_C),
    (2, "negyzetes-tabla", "Négyzetes tábla", m2, W_A),
    (3, "rendszam-szovedjegy", "Rendszám-szóvédjegy", m3, None),
    (4, "ut", "Út", m4, W_B),
    (5, "pontsor", "Pontsor", m5, None),
    (6, "ekezet", "Ékezet", m6, None),
    (7, "h-tabla", "H-tábla", m7, W_A),
    (8, "okmany", "Okmány", m8, W_B),
    (9, "atlepes", "Átlépés", m9, W_C),
    (10, "emblema", "Embléma", m10, None),
]

def svg(body, w, h, pad=0, bg=None):
    W = w + 2*pad; H = h + 2*pad
    b = f'<rect width="{W:.1f}" height="{H:.1f}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {H:.1f}" width="{W:.1f}" height="{H:.1f}">{b}<g transform="translate({pad} {pad})">{body}</g></svg>'

def lockup(m, wfn, p):
    s, w, h = m(p)
    if not wfn: return s, w, h
    H = max(h, 56); gap = 18
    ws, ww = wfn(w + gap, H, p)
    return f'<g transform="translate(0 {(H-h)/2:.1f})">{s}</g>{ws}', w + gap + ww, H

def favicon(m, p):
    s, w, h = m(p)
    S = 100; k = min(70 / w, 70 / h)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}"><rect width="{S}" height="{S}" rx="20" fill="{INK}"/><g transform="translate({(S-w*k)/2:.2f} {(S-h*k)/2:.2f}) scale({k:.4f})">{s}</g></svg>'

FAVMARK = {3: m2, 5: None, 6: None, 10: None}
def fav5(p):
    s = "".join(f'<circle cx="{14 + i*14}" cy="50" r="5" fill="{BLUEL}" fill-opacity="{.3 + .7*i/3:.2f}"/>' for i in range(4)) + f'<rect x="70" y="43" width="15" height="15" rx="2" fill="{BLUEL}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="20" fill="{INK}"/>{s}</svg>'
def fav6(p):
    d, w = text("I", 0, 0, 64, "archivo", 700, 78); bb = bbox("I", 64, "archivo", 700, 78)
    cx = (bb[0] + bb[2]) / 2; x = 50 - cx
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="20" fill="{INK}"/>'
            f'<g transform="translate({x:.1f} 84)"><path d="{d}" fill="{PAPER}"/></g><path d="M44 30L58 12H70L56 30Z" fill="{BLUEL}"/></svg>')
def fav10(p):
    az, waz = text("A–Z", 0, 0, 22, "archivo", 700, 66, .03)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="20" fill="{INK}"/>'
            f'<circle cx="50" cy="50" r="38" fill="none" stroke="{PAPER}" stroke-width="3.5"/>'
            f'<rect x="20" y="36" width="60" height="28" rx="4" fill="{WHITE}"/><rect x="24" y="40" width="10" height="20" rx="1.5" fill="{EUB}"/>'
            f'<g transform="translate({38+(38-waz)/2:.1f} 58)"><path d="{az}" fill="{INK}"/></g></svg>')

for n, slug, name, m, wfn in CONCEPTS:
    for dark in (False, True):
        p = pal(dark); body, w, h = lockup(m, wfn, p)
        open(f"{OUT}/logo-{n:02d}-{slug}-{'sotet' if dark else 'vilagos'}.svg", "w").write(svg(body, w, h))
    pd = pal(True)
    if n == 5: fv = fav5(pd)
    elif n == 6: fv = fav6(pd)
    elif n == 10: fv = fav10(pd)
    elif n == 3: fv = favicon(m2, pd)
    else: fv = favicon(m, pd)
    open(f"{OUT}/jel-{n:02d}-{slug}.svg", "w").write(fv)
print(len(os.listdir(OUT)), "fájl")
