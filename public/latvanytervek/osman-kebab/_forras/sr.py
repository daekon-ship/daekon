"""Real-ESRGAN realesr-general-x4v3 (SRVGGNetCompact) futtatása tisztán numpy-val, torch nélkül.
használat: sr.py be.jpg ki.png [tile]"""
import sys, zipfile, pickle, numpy as np, cv2, time, os

def load_pth(path):
    z = zipfile.ZipFile(path)
    root = [n for n in z.namelist() if n.endswith('data.pkl')][0].rsplit('/', 1)[0]
    class Storage:
        def __init__(s, key, dtype): s.key, s.dtype = key, dtype
    dmap = {'FloatStorage': np.float32, 'HalfStorage': np.float16}
    def rebuild(storage, offset, size, stride, *a):
        buf = np.frombuffer(z.read(f'{root}/data/{storage.key}'), dtype=storage.dtype)
        st = [s * buf.itemsize for s in stride]
        return np.lib.stride_tricks.as_strided(buf[offset:], shape=size, strides=st).astype(np.float32).copy()
    class U(pickle.Unpickler):
        def find_class(s, mod, name):
            if name == '_rebuild_tensor_v2': return rebuild
            if name in dmap: return name
            if name == 'OrderedDict':
                import collections; return collections.OrderedDict
            return super().find_class(mod, name)
        def persistent_load(s, pid):
            _, typ, key, loc, n = pid
            return Storage(key, dmap[typ if isinstance(typ, str) else typ.__name__])
    d = U(z.open(f'{root}/data.pkl')).load()
    return d.get('params', d)

W = load_pth(sys.argv[3] if len(sys.argv) > 3 and sys.argv[3].endswith('.pth') else '/tmp/sr/x4v3.pth')
idx = sorted({int(k.split('.')[1]) for k in W})
layers = []
for i in idx:
    w = W[f'body.{i}.weight']
    if w.ndim == 4: layers.append(('conv', w, W[f'body.{i}.bias']))
    else: layers.append(('prelu', w))

def conv3(x, w, b):
    # x: H,W,C ; w: O,C,3,3
    H, Wd, C = x.shape
    p = np.pad(x, ((1, 1), (1, 1), (0, 0)), mode='edge')
    cols = np.lib.stride_tricks.sliding_window_view(p, (3, 3), axis=(0, 1))  # H,W,C,3,3
    cols = cols.reshape(H * Wd, C * 9)
    out = cols @ w.reshape(w.shape[0], -1).T + b
    return out.reshape(H, Wd, -1)

def run(x):
    h = x
    for L in layers:
        if L[0] == 'conv': h = conv3(h, L[1], L[2])
        else: a = L[1]; h = np.where(h > 0, h, h * a)
    H, Wd, _ = h.shape
    r = 4
    h = h.reshape(H, Wd, 3, r, r).transpose(0, 3, 1, 4, 2).reshape(H * r, Wd * r, 3)
    base = np.repeat(np.repeat(x, r, 0), r, 1)
    return h + base

def tiled(img, tile=160, pad=12):
    H, Wd, _ = img.shape
    out = np.zeros((H * 4, Wd * 4, 3), np.float32)
    n = 0; t0 = time.time()
    tot = ((H + tile - 1) // tile) * ((Wd + tile - 1) // tile)
    for y in range(0, H, tile):
        for x in range(0, Wd, tile):
            y0, x0 = max(0, y - pad), max(0, x - pad)
            y1, x1 = min(H, y + tile + pad), min(Wd, x + tile + pad)
            o = run(img[y0:y1, x0:x1])
            ty, tx = y - y0, x - x0
            hh, ww = min(tile, H - y), min(tile, Wd - x)
            out[y * 4:(y + hh) * 4, x * 4:(x + ww) * 4] = o[ty * 4:(ty + hh) * 4, tx * 4:(tx + ww) * 4]
            n += 1
            if n % 10 == 0: print(f'{n}/{tot} {time.time()-t0:.0f}s', flush=True)
    return out

if __name__ == '__main__':
    src = cv2.imread(sys.argv[1], cv2.IMREAD_COLOR)[:, :, ::-1].astype(np.float32) / 255
    t = time.time()
    out = tiled(src)
    out = np.clip(out * 255 + .5, 0, 255).astype(np.uint8)[:, :, ::-1]
    cv2.imwrite(sys.argv[2], out)
    print('kész', out.shape, f'{time.time()-t:.0f}s')
