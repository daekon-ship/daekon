"""Az ügyfél eredeti logójának (fekete táska nyomdai PDF, beágyazott PNG) vektorizálása.
Forma változatlan; két réteg: 'fog' (kék) és 'feher' (ív, implantátum, csillag, fénycsík).
Futtatás: python3 -I vektor.py <logo_rgba.png> <kimeneti mappa>"""
import sys, cv2, numpy as np
src, out = sys.argv[1], sys.argv[2]
im = cv2.imread(src, cv2.IMREAD_UNCHANGED)          # BGRA
a = im[:, :, 3].astype(np.float32) / 255
b, g, r = [im[:, :, i].astype(np.float32) for i in range(3)]
# csak a jel (a felirat fölött)
rows = np.where(a.max(axis=1) > .5)[0]
H = im.shape[0]
# a jel alsó széle: az első üres sávsor a felső részben
prof = (a > .5).sum(axis=1)
cut = None
for y in range(int(H*.55), H):
    if prof[y] == 0: cut = y; break
a[cut:, :] = 0
blue = ((b - r) > 60) & (a > .5)
white = (r > 200) & (g > 200) & (b > 200) & (a > .5)
S = 3
def paths(mask):
    m = cv2.resize(mask.astype(np.uint8)*255, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC)
    m = cv2.GaussianBlur(m, (0, 0), 2.2)
    _, m = cv2.threshold(m, 127, 255, cv2.THRESH_BINARY)
    cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    d = []
    for c in cs:
        if cv2.contourArea(c) < 40*S*S: continue
        c = cv2.approxPolyDP(c, 2.4, True).reshape(-1, 2) / S
        d.append('M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in c) + 'Z')
    return ''.join(d)
pb, pw = paths(blue), paths(white)
ys, xs = np.where(blue | white)
x0, y0, x1, y1 = xs.min()-6, ys.min()-6, xs.max()+6, ys.max()+6
vb = f'{x0} {y0} {x1-x0} {y1-y0}'
open(out + '/jel-paths.txt', 'w').write(f'{vb}\n{pb}\n{pw}\n')
print(vb, len(pb), len(pw), 'cut', cut)
