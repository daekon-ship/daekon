"""Természetes hatású 4K: Real-ESRGAN x4 és Lanczos x4 keveréke + finom fotószemcse.
Nincs színállítás, nincs kontraszt-„javítás” – a fotó karaktere marad, csak élesebb és nagyobb."""
import cv2, numpy as np
from PIL import Image
D = '/home/claude/daekon/public/latvanytervek/osman-kebab'
SR = '/home/claude/sr4k'
W = [640, 960, 1440, 1920, 2560, 3840]

def natural(key, src, mix=.55, grain=2.2):
    orig = cv2.imread(f'{D}/_forras/{src}.jpg')
    sr = cv2.imread(f'{SR}/{src}-x4.png')
    lz = cv2.resize(orig, (sr.shape[1], sr.shape[0]), interpolation=cv2.INTER_LANCZOS4)
    out = cv2.addWeighted(sr, mix, lz, 1 - mix, 0)
    blur = cv2.GaussianBlur(out, (0, 0), 1.0)
    out = cv2.addWeighted(out, 1.18, blur, -.18, 0)
    rng = np.random.default_rng(7)
    n = rng.normal(0, grain, out.shape[:2]).astype(np.float32)
    n = cv2.GaussianBlur(n, (0, 0), .6)
    out = np.clip(out.astype(np.float32) + n[..., None], 0, 255).astype(np.uint8)
    h, w = out.shape[:2]
    if w > 3840: out = cv2.resize(out, (3840, round(h * 3840 / w)), interpolation=cv2.INTER_AREA)
    im = Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB))
    for ww in W:
        r = im if ww == im.width else im.resize((ww, round(im.height * ww / im.width)), Image.LANCZOS)
        q_avif = 58 if ww <= 1440 else 50
        r.save(f'{D}/img/{key}-{ww}.avif', quality=q_avif)
        r.save(f'{D}/img/{key}-{ww}.webp', quality=84 if ww <= 1440 else 78, method=5)
        if ww == 1440: r.save(f'{D}/img/{key}-{ww}.jpg', quality=86, progressive=True)
    print(key, im.size, flush=True)

if __name__ == '__main__':
    import sys
    jobs = {'tal-sotet': 'osman-tal-sotet', 'tal-terasz': 'osman-tal-terasz', 'etlap': 'osman-etlap'}
    for k in (sys.argv[1:] or jobs):
        natural(k, jobs[k], **({'mix': .7, 'grain': 0} if k == 'etlap' else {}))
