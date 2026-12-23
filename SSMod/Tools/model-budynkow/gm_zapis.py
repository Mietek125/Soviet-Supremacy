"""Zapis sprite'ow gry (.gmz typ 4 i 16, .gms, .gmx, .p16) i klatki z renderow. Tylko numpy. Uklad bajtow: OW-knowledge/docs/formaty/formaty-plikow.md"""
import struct, os, numpy as np
from ow_sprites import read_png, ramp
SW, SH, AX, AY, K = 240, 220, 104, 156, 4; LUM = np.array([.3, .59, .11]); KY = 18/(28*3**.5/2); KZ = (1-KY*KY)**.5; GLEB = .5585; DUZY, MALY = 1., .655; GLEB_MALY = .82      # w oryginalach _small obraz x0,655, ale glebia x0,82
def _blk(q): return q.reshape(SH, K, SW, K, -1).swapaxes(1, 2).reshape(SH, SW, K*K, -1).astype(np.float32)
def _zmniejsz(q, sk):      # przeskalowanie obrazu 4x wokol punktu zaczepienia (wersje _small)
    if sk == 1: return q
    h, w = q.shape[:2]; y = np.rint((np.arange(h)+.5-AY*K)/sk+AY*K-.5).astype(int); x = np.rint((np.arange(w)+.5-AX*K)/sk+AX*K-.5).astype(int); o = q[y.clip(0, h-1)][:, x.clip(0, w-1)].copy(); o[(y < 0) | (y >= h)] = 0; o[:, (x < 0) | (x >= w)] = 0; return o
def klatka(kat, pre, et, sk=1., ostrz=.6):
    W = lambda c: _blk(_zmniejsz(read_png('%s/%s_%s_%s.png' % (kat, pre, c, et)), sk)); c, g, t = W('kolor'), W('dane'), W('cien'); al = c[..., 3:]/255; m = al.mean(2)[..., 0] > .42; rgb = (c[..., :3]*al).sum(2)/np.maximum(al.sum(2), 1e-6)
    p = np.pad(rgb*m[..., None], ((1, 1), (1, 1), (0, 0))); w = np.pad(m*1., 1); roz = lambda q: sum(q[1+i:q.shape[0]-1+i, 1+j:q.shape[1]-1+j] for i in (-1, 0, 1) for j in (-1, 0, 1)); sr = roz(p)/np.maximum(roz(w), 1)[..., None]
    rgb = np.clip((rgb+ostrz*(rgb-sr)-7)*1.03, 0, 255); s = m & ((g[..., 1] > 128).mean(2) >= .45); st = np.clip(np.rint(10+(rgb@LUM)*.12), 0, 23).astype(int)+1; z = np.where(g[..., 3] > 128, g[..., 0], 0).max(2)*(1 if sk == 1 else GLEB_MALY)
    return dict(rgb=rgb, m=m, s=s, st=st, z=np.clip(np.rint(z*GLEB), 0, 255).astype(np.uint8), cien=(t[..., 0].mean(2) < 128) & (t[..., 3].mean(2) > 128))
def paleta(kl, rampa, k=231, it=10):      # indeksy 1-24 = kolor strony, 25-255 = k-means
    px = np.concatenate([f['rgb'][f['m'] & ~f['s']] for f in kl]); rng = np.random.default_rng(7); px = px[rng.choice(len(px), min(len(px), 24000), replace=False)].astype(np.float32); o = np.argsort(px@LUM.astype(np.float32)); C = px[o[np.linspace(0, len(px)-1, k).astype(int)]].copy()
    for _ in range(it):
        L = ((px**2).sum(1)[:, None]-2*px@C.T+(C**2).sum(1)[None]).argmin(1); n = np.bincount(L, minlength=k)
        for j in range(3): su = np.bincount(L, px[:, j], k); C[:, j] = np.where(n > 0, su/np.maximum(n, 1), C[:, j])
    v = (np.clip(np.rint(C[:, 0]/8.226), 0, 31).astype(int) << 11) | (np.clip(np.rint(C[:, 1]/4.048), 0, 63).astype(int) << 5) | np.clip(np.rint(C[:, 2]/8.226), 0, 31).astype(int); return np.concatenate([rampa, v]).astype('<u2')
def indeksy(f, p16):
    v = p16.astype(int); C = np.stack([(v >> 11)*8.226, ((v >> 5) & 63)*4.048, (v & 31)*8.226], 1)[25:]; i = np.zeros(f['m'].shape, np.uint8); q = f['rgb'][f['m']]; i[f['m']] = 25+((q**2).sum(1)[:, None]-2*q@C.T+(C**2).sum(1)[None]).argmin(1); i[f['s']] = f['st'][f['s']]; return i
def _kadr(m): y, x = np.nonzero(m); return y.min(), y.max()+1, x.min(), x.max()+1
def gmz(i, z, dod=()):
    a, b, c, d = _kadr(i > 0); i, z = i[a:b, c:d], z[a:b, c:d]; h, w = i.shape; o, r = [], bytearray()
    for y in range(h):
        o.append(len(r)); x = 0
        while x < w:
            if i[y, x]: r += bytes((i[y, x], z[y, x])); x += 1
            else:
                n = 0
                while x < w and not i[y, x] and n < 255: n += 1; x += 1
                r += bytes((0, n))
    B = struct.pack('<%dI' % h, *o)+r; return struct.pack('<H%dhHHI' % (2+len(dod)), 4+2*len(dod), c-AX, a-AY, *dod, w, h, len(B))+B
def gms(m):
    if not m.any(): m = m.copy(); m[AY, AX] = True
    a, b, c, d = _kadr(m); q = m[a:b, c:d].reshape(-1); r = bytearray(); x = 0
    while x < len(q):
        n = 1
        while x+n < len(q) and q[x+n] == q[x] and n < 127: n += 1
        r.append((128 if q[x] else 0) | n); x += n
    return struct.pack('<HhhHHI', 4, c-AX, a-AY, d-c, b-a, len(r))+bytes(r)
def gmx(i):
    a, b, c, d = _kadr(i > 0); q = i[a:b, c:d].reshape(-1); r = bytearray(); x = 0
    while x < len(q):
        n = 1
        if not q[x]:
            while x+n < len(q) and not q[x+n] and n < 127: n += 1
            r.append(n)
        else:
            while x+n < len(q) and q[x+n] and n < 63: n += 1
            r.append(0xC0 | n); r += q[x:x+n].tobytes()
        x += n
    return struct.pack('<HhhHHI', 4, c-AX, a-AY, d-c, b-a, len(r))+bytes(r)
def plik(p, rodz, kl, maly=False):
    os.makedirs(os.path.dirname(p), exist_ok=True); H = {'Z': b'\xffg.z' if maly else b'\xffG.Z', 'S': b'\xffGMS', 'X': b'\xffgmx' if maly else b'\xffGMX'}[rodz]; open(p, 'wb').write(H+b'\0\0'+rodz.encode()+struct.pack('<H', len(kl))+b''.join(kl))
