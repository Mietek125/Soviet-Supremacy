"""Blysk strzalu amerykanskiej artylerii: strelbaH.gma, 3 fazy po 36 kierunkow (jak strelbaT), ale wzdluz lufy uniesionej o ok. 36 stopni.
Klatka d w fazie: kierunek 30+10*d stopni zgodnie z zegarem, tak jak klatki w-u-art.gmz. Silnik (kresli_vystrel_, typ 2) rysuje:
SHOOTING_PHASE 1-3 -> faza druga (klatki 37-72), 4-6 -> pierwsza (1-36), 7-9 -> druga, 10-12 -> trzecia (73-108). Punkt (0, 0) = wylot lufy.
python blysk.py <strelbaH.gma> <podglad.png>"""
import sys, os, struct, numpy as np; T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T)
from ow_sprites import read_gmz, decode, read_p16, write_png, upscale
KY, KZ, E = .59, .81, np.radians(36.5); S, N = 3, 192; C0 = N//2      # rzut zmierzony na w-u-art.gmz, nadprobkowanie, plotno
R = np.random.default_rng(11); YY, XX = np.mgrid[0:N*S, 0:N*S]/S-C0
def rzut(p, a):      # p = (wzdluz lufy, w bok, w gore)
    o = np.array([np.cos(E)*np.sin(a), np.cos(E)*np.cos(a), np.sin(E)]); u = np.array([np.cos(a), -np.sin(a), 0]); q = p @ np.stack([o, u, np.cross(u, o)]); return np.stack([q[:, 0], -q[:, 1]*KY-q[:, 2]*KZ], 1)
def pole(xy, r, w):      # suma miekkich plam
    F = np.zeros((N*S, N*S))
    for (x, y), q, v in zip(xy, r, w):
        k = 3*q; a, b, c, d = [int(np.clip((t+C0)*S, 0, N*S)) for t in (y-k, y+k, x-k, x+k)]; F[a:b, c:d] += v*np.exp(-((XX[a:b, c:d]-x)**2+(YY[a:b, c:d]-y)**2)/(q*q))
    return F
def chmura(n, dl, sz, r0, r1, start=0., pot=1.):
    s = R.random(n)**pot; k = R.random(n)*2*np.pi; o = sz*np.sqrt(R.random(n)); return np.stack([start+s*dl, o*np.cos(k), o*np.sin(k)], 1), r0+(r1-r0)*R.random(n), s
def stozek(n, dl, sz):      # plomien: szeroki przy 1/3 dlugosci, poszarpany czubek
    s = R.random(n)**1.25; prof = np.where(s < .3, .35+.65*s/.3, ((1-s)/.7)**.8); k = R.random(n)*2*np.pi; o = sz*prof*np.sqrt(R.random(n)); return np.stack([s*dl, o*np.cos(k), o*np.sin(k)], 1), 1.1+2.6*prof*(.5+.7*R.random(n)), .5+.6*prof
RAMPA = np.array([[0, 92, 26, 8], [.25, 200, 70, 14], [.5, 250, 140, 24], [.8, 255, 212, 70], [1.25, 255, 244, 168], [2, 255, 255, 236]], float)
kol = lambda t: np.stack([np.interp(t, RAMPA[:, 0], RAMPA[:, i]) for i in (1, 2, 3)], -1)
FAZY = [dict(og=stozek(170, 50, 9), sila=.17, dy=chmura(26, 46, 13, 5, 9, 4), dym=.17, isk=chmura(34, 74, 15, .5, .8, 8)),
        dict(og=stozek(75, 27, 5.5), sila=.17, dy=chmura(30, 40, 11, 4, 8, 2), dym=.13, isk=chmura(20, 58, 13, .4, .7, 8)),
        dict(og=None, sila=0, dy=chmura(44, 40, 11, 4, 8, 3, .9), dym=.2, isk=None)]
ziarno = R.normal(size=(N, N))
def klatka(f, a):
    A = np.zeros((N*S, N*S)); K = np.zeros((N*S, N*S, 3))
    p, r, _ = f['dy']; d = pole(rzut(p, a), r, np.full(len(r), f['dym'])); A = np.minimum(d, .62); K[:] = 74, 70, 64; K += (24*np.clip(-YY/40, -1, 1))[..., None]
    if f['og']:
        p, r, w = f['og']; t = pole(rzut(p, a), r, w*f['sila']); b = np.clip((t-.12)/.3, 0, 1); K = K*(1-b[..., None])+kol(t-.1)*b[..., None]; A = A+(1-A)*b
    if f['isk']:
        p, r, _ = f['isk']; t = np.minimum(pole(rzut(p, a), r, np.ones(len(r))), 1)*.8; K = K*(1-t[..., None])+np.array([255, 170, 50])*t[..., None]; A = np.maximum(A, t)
    q = lambda v: v.reshape(N, S, N, S, -1).mean((1, 3)); al = q(A)[..., 0]; k = q(K*A[..., None])/np.maximum(al, 1e-6)[..., None]
    return np.clip(k*(1+.07*ziarno[..., None]), 0, 255), np.clip(np.rint(al*8*(1+.12*ziarno*(al < .75))), 0, 8).astype(int)
def gma(kl):
    o = b'\xffGMA\0\0A'+struct.pack('<H', len(kl))
    for k, a in kl:
        y, x = np.nonzero(a); y0, y1, x0, x1 = y.min(), y.max()+1, x.min(), x.max()+1; k, a = k[y0:y1, x0:x1].reshape(-1, 3), a[y0:y1, x0:x1].reshape(-1); v = np.rint(k/[8.226, 4.048, 8.226]).astype(int); v = v[:, 0] << 11 | v[:, 1] << 5 | v[:, 2]; b = bytearray(); i = 0
        while i < len(a):
            if a[i]: b += bytes((128+a[i], v[i] & 255, v[i] >> 8)); i += 1
            else:
                n = 0
                while i < len(a) and not a[i] and n < 127: n += 1; i += 1
                b.append(n)
        o += struct.pack('<HhhHHI', 4, x0-C0, y0-C0, x1-x0, y1-y0, len(b))+bytes(b)
    return o
if __name__ == '__main__':
    kl = [klatka(f, np.radians(30+10*d)) for f in FAZY for d in range(36)]; open(sys.argv[1], 'wb').write(gma(kl))
    B = read_gmz(os.path.join(T, '..', '..', '..', '..', 'Vehicles', 'w-u-art.gmz')); pal = read_p16(os.path.join(T, '..', '..', '..', '..', 'Vehicles', 'w-u-art.p16'), {0: (40, 80, 170)}); r = []
    for f in (1, 0, 2):
        for d in range(0, 36, 5):
            c = np.full((190, 190, 3), (96, 104, 74), float); g = B[d]; I = decode(g)[0]; x, y = g[0][0]+95, g[0][1]+130; c[y:y+I.shape[0], x:x+I.shape[1]][I > 0] = pal[I][I > 0]
            k, a = kl[f*36+d]; X, Y = g[0][2]+95-C0, g[0][3]+130-C0; Q = np.pad(c, ((200, 200), (200, 200), (0, 0))); s = Q[200+Y:200+Y+N, 200+X:200+X+N]; s += (k-s)*a[..., None]/8; r.append(Q[200:390, 200:390])
    write_png(sys.argv[2], np.concatenate([np.concatenate(r[i:i+8], 1) for i in (0, 8, 16)]).clip(0, 255).astype(np.uint8))
