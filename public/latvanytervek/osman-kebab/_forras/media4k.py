"""4K képváltozatok: Real-ESRGAN x4 → finom javítás (helyi kontraszt, élénkség, élesítés) → AVIF/WebP/JPG."""
import cv2, numpy as np, os, sys
from PIL import Image
D = '/home/claude/daekon/public/latvanytervek/osman-kebab'
S = D + '/_forras/4k'
OUT = D + '/img'

def enhance(bgr, clahe_amt=.45, vib=1.08, sharp=.35):
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB)
    L, A, B = cv2.split(lab)
    cl = cv2.createCLAHE(clipLimit=1.6, tileGridSize=(8, 8)).apply(L)
    L2 = cv2.addWeighted(L, 1 - clahe_amt, cl, clahe_amt, 0)
    out = cv2.cvtColor(cv2.merge([L2, A, B]), cv2.COLOR_LAB2BGR)
    hsv = cv2.cvtColor(out, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)
    lut = np.clip(np.arange(256) * vib - (vib - 1) * np.arange(256) ** 2 / 255 * .5, 0, 255).astype(np.uint8)
    s = cv2.LUT(s, lut)
    out = cv2.cvtColor(cv2.merge([h, s, v]), cv2.COLOR_HSV2BGR)
    blur = cv2.GaussianBlur(out, (0, 0), 1.4)
    return cv2.addWeighted(out, 1 + sharp, blur, -sharp, 0)

def save(img_bgr, key, widths, jpg_w=1440):
    im = Image.fromarray(cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB))
    for w in widths:
        if w > im.width: continue
        r = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) if w != im.width else im
        r.save(f'{OUT}/{key}-{w}.avif', quality=52 if w <= 1440 else 46)
        r.save(f'{OUT}/{key}-{w}.webp', quality=80 if w <= 1440 else 74, method=5)
        if w == jpg_w: r.save(f'{OUT}/{key}-{w}.jpg', quality=82, progressive=True)
    print(key, im.size)

W = [640, 960, 1440, 1920, 2560, 3840]
def fit3840(img):
    h, w = img.shape[:2]
    if w <= 3840: return img
    return cv2.resize(img, (3840, round(h * 3840 / w)), interpolation=cv2.INTER_AREA)

which = sys.argv[1:] or ['tal-sotet', 'tal-terasz', 'etlap']
if 'tal-sotet' in which:
    x = enhance(cv2.imread(f'{S}/osman-tal-sotet-x4.png'))
    save(fit3840(x), 'tal-sotet', W)
    for key, (a, b, c, d) in {'reszlet-hus': (420, 260, 900, 740), 'reszlet-hasab': (280, 756, 760, 1236), 'reszlet-zoldseg': (100, 0, 580, 480)}.items():
        save(x[b * 4:d * 4, a * 4:c * 4], key, [640, 960, 1440, 1920])
if 'tal-terasz' in which:
    x = enhance(cv2.imread(f'{S}/osman-tal-terasz-x4.png'), vib=1.05)
    save(fit3840(x), 'tal-terasz', W)
    save(fit3840(x[20 * 4:580 * 4, :]), 'terasz-asztalok', W)
if 'etlap' in which:
    x = enhance(cv2.imread(f'{S}/osman-etlap-x4.png'), clahe_amt=.2, vib=1.0, sharp=.25)
    save(fit3840(x), 'etlap', W)
