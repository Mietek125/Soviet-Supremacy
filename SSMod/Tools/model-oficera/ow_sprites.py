"""Dekoder .gmz/.p16 (tylko odczyt) i prosty zapis/odczyt PNG. Wymaga tylko numpy."""
import struct, zlib, numpy as np

def read_gmz(path):
    d = open(path, 'rb').read()
    p = 6 + struct.unpack_from('<H', d, 4)[0]
    assert d[p:p+1].upper() == b'Z', d[:9]
    n = struct.unpack_from('<H', d, p + 1)[0]; p += 3
    fr = []
    for _ in range(n):
        L = struct.unpack_from('<H', d, p)[0]; p += 2
        pts = struct.unpack_from('<%dh' % (L // 2), d, p); p += L
        w, h, sz = struct.unpack_from('<HHI', d, p); p += 8
        fr.append((pts, w, h, d[p:p+sz])); p += sz
    return fr

def decode(f):
    pts, w, h, b = f
    idx = np.zeros((h, w), np.uint8); dep = np.zeros((h, w), np.uint8)
    if not (w and h): return idx, dep
    off = struct.unpack_from('<%dI' % h, b, 0)
    for r in range(h):
        q = 4*h + off[r]; x = 0
        while x < w:
            c, v = b[q], b[q+1]; q += 2
            if c == 0: x += v
            else: idx[r, x] = c; dep[r, x] = v; x += 1
    return idx, dep

def ramp(col, n=24):
    out = []
    for i in range(n):
        L = (i/n)**1.2*n
        v = [(L+1)*c/n for c in col]; m = max(v) or 1
        out.append([x if c == max(col) else m*(x/m)**((n-L-1)/12+1) for x, c in zip(v, col)])
    return np.clip(np.rint(out), 0, 255).astype(np.uint8)

def read_p16(path, ramps={}):
    v = np.frombuffer(open(path, 'rb').read(512), '<u2').astype(int)
    pal = np.stack([(v >> 11)*8, ((v >> 5) & 63)*4, (v & 31)*8], 1).astype(np.uint8)
    for k, c in ramps.items(): pal[1+24*k:25+24*k] = ramp(c)
    return pal

def write_png(path, a):
    a = np.asarray(a, np.uint8); h, w, c = a.shape
    raw = b''.join(b'\0' + a[y].tobytes() for y in range(h))
    ch = lambda t, x: struct.pack('>I', len(x)) + t + x + struct.pack('>I', zlib.crc32(t + x))
    open(path, 'wb').write(b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, {3: 2, 4: 6}[c], 0, 0, 0))
                           + ch(b'IDAT', zlib.compress(raw, 6)) + ch(b'IEND', b''))

def read_png(path):
    d = open(path, 'rb').read(); p = 8; z = b''
    while p < len(d):
        L, t = struct.unpack_from('>I4s', d, p)
        if t == b'IHDR': w, h, bd, ct = struct.unpack_from('>IIBB', d, p+8)
        if t == b'IDAT': z += d[p+8:p+8+L]
        p += 12 + L
    c = {2: 3, 6: 4}[ct]; bpp = c*bd//8; s = w*bpp; raw = np.frombuffer(zlib.decompress(z), np.uint8).reshape(h, s+1)
    out = np.zeros((h, s), np.uint8); prev = np.zeros(s, np.uint8)
    for y in range(h):
        f = raw[y, 0]; l = raw[y, 1:]
        if f == 0: cur = l.copy()
        elif f == 2: cur = l + prev
        elif f == 1:
            cur = np.cumsum(l.reshape(-1, bpp), 0, dtype=np.uint8).reshape(-1)
        else:
            cur = bytearray(l.tobytes()); pv = prev.tolist()
            for i in range(s):
                A = cur[i-bpp] if i >= bpp else 0; B = pv[i]
                if f == 3: cur[i] = (cur[i] + (A+B)//2) & 255
                else:
                    C = pv[i-bpp] if i >= bpp else 0; q = A+B-C; pa, pb, pc = abs(q-A), abs(q-B), abs(q-C)
                    cur[i] = (cur[i] + (A if pa <= pb and pa <= pc else B if pb <= pc else C)) & 255
            cur = np.frombuffer(bytes(cur), np.uint8)
        out[y] = prev = cur
    if bd == 16: out = out[:, ::2]
    return out.reshape(h, w, c)

def upscale(a, k): return a.repeat(k, 0).repeat(k, 1)

SKIN, SIDE, HAIR = (200, 150, 110), (190, 30, 30), (90, 60, 30)
def paste(canvas, img, x, y):
    h, w = img.shape[:2]; x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x+w, canvas.shape[1]), min(y+h, canvas.shape[0])
    if x1 <= x0 or y1 <= y0: return
    s = img[y0-y:y1-y, x0-x:x1-x]; m = s[..., 3] > 0
    canvas[y0:y1, x0:x1][m] = s[..., :3][m]

def rgba(f, pal):
    i, d = decode(f); return np.dstack([pal[i], (i > 0)*255]).astype(np.uint8)

# 72 klatki glowy = dwa pelne obroty co 10 stopni: 0-35 glowa prosto, 36-71 glowa pochylona do przodu (lezenie, klatki 51-74).
# Kierunek ciala d to klatka d*6 (sprawdzone na glowach wrysowanych w u-m-sol-fal), NIE d*12. YAW = obrot ciala w klatce wzgledem kierunku.
YAW_LEZY = [0, -18, 0, 4, 19, 9, -15, -18, 10, 37, 69, 59, 29, 20, -21, -12, -30, -30, -43, -66, -67, 0, -23]
FAN = (25, 15, 5, -5, -15, -25)
def head_frame(d, i=0):
    a = YAW_LEZY[i-52] if 52 <= i < 75 else FAN[i-25] if 25 <= i < 31 else FAN[i-75] if 75 <= i < 81 else 0
    return (d*6-int(round(a/10))) % 36+(36 if 51 <= i < 75 else 0)

# OF_PLEC=K w srodowisku = wersja kobieca
import os as _os
KOB = _os.environ.get('OF_PLEC') == 'K'; GL, SOL, OFI, DG, WL = ('w-1head', 'r-f-sol', 'r-f-ofi', '/kobieta/do-gry', 3) if KOB else ('m-1head', 'r-m-sol', 'r-m-ofi', '/do-gry', 4)      # glowa, zolnierz, oficer, katalog, rampa wlosow w upadku
