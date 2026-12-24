"""Pakuje klatki z sprite_gry.py do plikow gry. python -B pakuj.py <katalog npz> <katalog wyjsciowy> [nazwa]
Tworzy <nazwa> i <nazwa>-fal: .gmz (kolor+glebia+punkty glowy i wylotu), .gms (cien), .fst (bez powtorzen), .p16; potem czyta je z powrotem."""
import sys, os; HE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HE)
from ow_sprites import *
AX, AY = 104, 88
def srgb(x): x = np.clip(x, 0, 1); return np.where(x <= .0031308, x*12.92, 1.055*x**(1/2.4)-.055)*255
def finish(rgb, kl, sharp=.1, sat=1.15):
    C = (rgb*255*1.25).astype(np.float32); m = (kl == 0); s = np.zeros_like(C); n = np.zeros(m.shape+(1,), np.float32)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1): mm = np.roll(m, (dy, dx), (0, 1))[..., None]; s += np.roll(C, (dy, dx), (0, 1))*mm; n += mm
    D = np.where(m[..., None], C+sharp*(C-s/np.maximum(n, 1)), C); g = D.mean(-1, keepdims=True); return np.clip(g+(D-g)*sat, 0, 255)
def near(p, c): return np.concatenate([((p[i:i+4000, None]-c[None])**2).sum(2).argmin(1) for i in range(0, len(p), 4000)]) if len(p) else np.zeros(0, int)
def kmeans(p, k, it=8):
    r = np.random.default_rng(7); u, c = np.unique((p//5).astype(int), axis=0, return_counts=True); u = (u*5+2).astype(np.float32); w = np.sqrt(c); k = min(k, len(u)); ce = [u[w.argmax()]]; d = ((u-ce[0])**2).sum(1)
    for q in range(k-1): i = (d*w).argmax() if q % 2 else r.choice(len(u), p=d*w/(d*w).sum()); ce.append(u[i]); d = np.minimum(d, ((u-u[i])**2).sum(1))
    ce = np.array(ce, np.float32)
    for _ in range(it):
        l = near(u, ce); t = np.bincount(l, w, k); n = np.stack([np.bincount(l, w*u[:, j], k) for j in range(3)], 1); ce = np.where(t[:, None] > 0, n/np.maximum(t, 1e-9)[:, None], ce).astype(np.float32)
    return ce
def to565(c): c = np.clip(c, 0, 255); return (np.minimum(np.rint(c[:, 0]/8), 31).astype(int) << 11) | (np.minimum(np.rint(c[:, 1]/4), 63).astype(int) << 5) | np.minimum(np.rint(c[:, 2]/8), 31).astype(int)
HEADS = None
def head_up(ix, g, h, d, i, wsz=False, cz=None):       # glebia glowy: w przysiadzie, kleku i lezeniu podniesiona tak, by kolnierz nie zaslanial glowy (w oryginale nigdy nie zaslania)
    global HEADS
    if HEADS is None: HEADS = read_gmz(HE+'/../../../../People/'+GL+'.gmz')
    f = HEADS[head_frame(d, i)]; hi, hd = decode(f); y, x = np.nonzero(hi); Y, X = y+AY+int(round(float(h[1])))+f[0][1], x+AX+int(round(float(h[0])))+f[0][0]; q = (ix[Y, X] > 0) & ~cz[Y, X]
    if not (wsz or 50 <= i < 81): q = q & False
    n = int((g[Y, X][q].astype(int)-hd[y, x][q].astype(int)).max()) if q.any() else -999; h = (h[0], h[1], max(int(round(float(h[2]))), n)); q = cz[Y, X]; g[Y[q], X[q]] = np.clip(np.maximum(g[Y[q], X[q]].astype(int), hd[y[q], x[q]].astype(int)+h[2]+1), 0, 255); return h      # czapka zawsze nad glowa
def crop(m): y, x = np.nonzero(m); return y.min(), y.max()+1, x.min(), x.max()+1
def enc_z(ix, dp):
    of, b = [], bytearray()
    for r in range(ix.shape[0]):
        of.append(len(b)); x = 0; w = ix.shape[1]
        while x < w:
            if ix[r, x]: b += bytes((int(ix[r, x]), int(dp[r, x]))); x += 1
            else:
                n = 0
                while x < w and not ix[r, x] and n < 255: n += 1; x += 1
                b += bytes((0, n))
    return struct.pack('<%dI' % len(of), *of)+bytes(b)
def enc_s(m):
    m = m.reshape(-1); e = np.concatenate([[0], np.flatnonzero(m[1:] != m[:-1])+1, [len(m)]]); b = bytearray()
    for s, t in zip(e, e[1:]):
        n = int(t-s); v = 128 if m[s] else 0
        while n > 0: b.append(v | min(n, 127)); n -= 127
    return bytes(b)
def dec_s(b, w, h):
    o = np.zeros(w*h, bool); q = 0
    for c in b: o[q:q+(c & 127)] = c > 127; q += c & 127
    assert q == w*h; return o.reshape(h, w)
def rd(path, kind):
    d = open(path, 'rb').read(); assert d[6:7] == kind; N = struct.unpack_from('<H', d, 7)[0]; p = 9; F = []
    for _ in range(N): L = struct.unpack_from('<H', d, p)[0]; pt = struct.unpack_from('<%dh' % (L//2), d, p+2); w, h, s = struct.unpack_from('<HHI', d, p+2+L); F.append((pt, w, h, d[p+10+L:p+10+L+s])); p += 10+L+s
    assert p == len(d); return F
def kwant(ref):       # kwantyle jasnosci oryginalu: indeksy ramp strony i skory, jasnosc ubrania
    F = rd(HE+'/../../../../People/%s.gmz' % ref, b'Z'); p = read_p16(HE+'/../../../../People/%s.p16' % ref, {0: SIDE, 1: SKIN}).astype(float); I = np.concatenate([(lambda i: i[i > 0])(decode(f)[0]) for f in F]); fal = ref.endswith('fal'); g = I[I > (168 if fal else 48)]
    Q = np.linspace(1, 99, 25); return {0: np.percentile(p[g].mean(1), Q), 1: np.percentile(I[I < 25], Q), 2: np.percentile(I[(I > 24) & (I < 49)]-24, Q), 3: np.percentile(I[(I > 24*WL) & (I < 25+24*WL)]-24*WL, Q) if fal else np.linspace(3, 20, 25)}
def krzywe(fr, ref):       # krzywa: jasnosc renderu -> jasnosc oryginalu
    q = kwant(ref); Q = np.linspace(1, 99, 25); o = {}
    for k in range(4): v = np.concatenate([(c[l == k].mean(1) if k == 0 else c[l == k].max(1)) for c, l, *_ in fr]); o[k] = (np.maximum.accumulate(np.percentile(v, Q)+np.arange(25)*1e-3).tolist() if len(v) else [0, 1], np.asarray(q[k]).tolist() if len(v) else [0, 1])
    return o
def main(T, OUT, name):
    os.makedirs(OUT, exist_ok=True); K = [np.load(T+'/k%d.npz' % d) for d in range(6)]; K = [{k: z[k] for k in z.files} for z in K]
    for z in K: s = z['cien']; z['cien'] = s | np.roll(s, 1, 1) | np.roll(s, -1, 1) | np.roll(s, 1, 2) | np.roll(s, -1, 2)      # cien w oryginale wystaje o piksel wokol stop
    CZA = {name: [K[d]['kl'][i] == 4 for d in range(6) for i in range(86)], name+'-fal': None}
    for z in K: z['kl'][z['kl'] == 4] = 0
    for nm, rg, first, ref in ((name, range(86), 49, SOL), (name+'-fal', range(86, 98), 169, SOL+'-fal')):
        fr = [(finish(K[d]['rgb'][i], K[d]['kl'][i]), K[d]['kl'][i], K[d]['gl'][i], K[d]['cien'][i], K[d]['glowa'][i], K[d]['wylot'][i]) for d in range(6) for i in rg]
        kp = HE+'/pozy/krzywa_%s%s.json' % (NP, '-fal' if first > 97 else ''); import json
        if name.endswith('sol'): KRZ = krzywe(fr, ref); json.dump(KRZ, open(kp, 'w'))
        else: KRZ = {int(a): b for a, b in json.load(open(kp)).items()}      # saper dostaje te sama krzywa co zolnierz
        CZ = CZA[nm]
        for c, k, *_ in fr:
            y = c[k == 0]; m0 = np.maximum(y.mean(1), 1); c[k == 0] = np.clip(y*(np.interp(m0, *KRZ[0])/m0)[:, None], 0, 255)
        px = np.concatenate([c[k == 0] for c, k, *_ in fr]); ce = kmeans(px, 256-first); raw = np.frombuffer(open(HE+'/../../../../People/%s.p16' % ref, 'rb').read(), '<u2').copy().astype(int); v = to565(ce); raw[first:first+len(v)] = v
        pal = np.stack([(raw >> 11)*8, ((raw >> 5) & 63)*4, (raw & 31)*8], 1).astype(np.float32)
        # rampy: srednia jasnosc jak w oryginale (indeks ok. 13 z 24)
        st = {k: np.concatenate([c[q == k].max(1) for c, q, *_ in fr]) for k in (1, 2, 3)}; sc = {k: 14.5/max(1, s.mean()) if len(s) else 0 for k, s in st.items()}; rs = {1: 1, 2: 25, 3: 1+24*WL}
        gz = bytearray(b'\xffG.Z\0\0Z'+struct.pack('<H', len(fr))); gs = bytearray(b'\xffGMS\0\0S'+struct.pack('<H', len(fr))); keep = []; OR = rd(HE+'/../../../../People/%s.gmz' % ref, b'Z')
        for num, (c, k, g, s, h, m) in enumerate(fr):
            ix = np.zeros(k.shape, np.uint8); q = k == 0; ix[q] = first+near(c[q], pal[first:first+len(v)])
            for j in (1, 2, 3): q = k == j; ix[q] = rs[j]-1+np.clip(np.rint(np.interp(c[q].max(1), *KRZ[j])), 1, 24).astype(int)
            if first < 97: o_ = OR[num][0][5:8]; h, m = OR[num][0][2:5], (tuple(a+b for a, b in zip(o_, m)) if any(o_) else o_)      # punkt glowy i wylotu wprost z oryginalu: pozy sa do niego dopasowane
            if first < 97: h = head_up(ix, g, h, num//86, num % 86, False, CZ[num])      # saper: plecak nigdy nie zaslania glowy
            y0, y1, x0, x1 = crop(ix > 0); assert y0 > 0 and x0 > 0 and y1 < ix.shape[0] and x1 < ix.shape[1], 'klatka ucieta'
            pt = (x0-AX, y0-AY)+(() if first > 97 else tuple(int(round(float(t))) for t in (*h, *m))+(0, 0, 0)); b = enc_z(ix[y0:y1, x0:x1], g[y0:y1, x0:x1])
            gz += struct.pack('<H%dhHHI' % len(pt), 2*len(pt), *pt, x1-x0, y1-y0, len(b))+b
            a0, a1, b0, b1 = crop(s); assert a0 > 0 and b0 > 0 and a1 < s.shape[0] and b1 < s.shape[1], 'cien uciety'; e = enc_s(s[a0:a1, b0:b1]); gs += struct.pack('<HhhHHI', 4, b0-AX, a0-AY, b1-b0, a1-a0, len(e))+e; keep.append((ix[y0:y1, x0:x1], g[y0:y1, x0:x1], s[a0:a1, b0:b1], pt))
        P = OUT+'/'+nm; open(P+'.gmz', 'wb').write(gz); open(P+'.gms', 'wb').write(gs); open(P+'.p16', 'wb').write(struct.pack('<256H', *raw)); open(P+'.fst', 'wb').write(struct.pack('<%dH' % (len(fr)+1), len(fr), *[0]*len(fr)))
        A, Q = rd(P+'.gmz', b'Z'), rd(P+'.gms', b'S'); O = rd(HE+'/../../../../People/%s.gmz' % ref, b'Z'); ok = len(A) == len(Q) == len(O) == len(fr)
        for a, s, o, (ix, g, m, pt) in zip(A, Q, O, keep): i, dd = decode(a); ok &= bool((i == ix).all() and (dd == np.where(ix > 0, g, 0)).all() and (dec_s(s[3], s[1], s[2]) == m).all() and a[0] == pt and len(a[0]) == len(o[0]))
        lum = lambda F, p: np.mean([p[(lambda i: i[i > 0])(decode(f)[0])].mean() for f in F[::7]]); cp = read_p16(P+'.p16', {0: SIDE, 1: SKIN}); op = read_p16(HE+'/../../../../People/%s.p16' % ref, {0: SIDE, 1: SKIN})
        print(nm, 'klatek', len(A), 'odczyt zgodny' if ok else 'BLAD ODCZYTU', 'rozmiar', len(gz), len(gs), 'kolory', len(v), 'jasnosc', round(lum(A, cp), 1), 'oryginal', round(lum(O, op), 1), 'glebia max', max(int(k[1].max()) for k in keep))
        if first < 97:
            D = np.array([np.subtract(a[0][2:5], o[0][2:5]) for a, o in zip(A, O)]); w = [(i % 86, i//86, D[i].tolist()) for i in np.abs(D[:, :2]).max(1).argsort()[::-1][:6]]; print('punkt glowy: max roznica x,y,glebia', np.abs(D).max(0).tolist(), 'srednia', np.abs(D).mean(0).round(1).tolist(), 'najgorsze (klatka, kierunek, roznica)', w)
        assert ok
if __name__ == '__main__': main(*sys.argv[1:])
