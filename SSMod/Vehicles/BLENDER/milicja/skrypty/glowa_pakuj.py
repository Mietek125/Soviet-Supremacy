"""python -B glowa_pakuj.py <npz> <wyjscie bez rozszerzenia>: uklada 72 klatki .gmz + .p16 w formacie People/m-Nhead i czyta je z powrotem."""
import sys, os; HE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HE)
from pakuj import *
AX, AY, PZ = 16, 22, 39.3*.5585; Z = np.load(sys.argv[1]); al, sw, kl, z = Z['al'], Z['sw'], Z['kl'], Z['z']; PE = HE+'/../../../../People/'
WZ = {'f': 'w-1head', 'm': 'm-1head', 'a': 'm-8head'}[sys.argv[3]]; O = read_gmz(HE+'/portret/m-5head_przed.gmz'); IND = lambda O: np.concatenate([(lambda i: i[i > 0])(decode(f)[0]).astype(int)-1 for f in O]); oi = IND(O); oh = IND(read_gmz(PE+'m-8head.gmz')) if sys.argv[3] == 'a' else oi; Q = np.linspace(1, 99, 25)
op = al.mean(3) > .35; cn = np.stack([((kl == k) & al).sum(3) for k in range(8)], -1); cl = cn.argmax(-1); ms = (kl == cl[..., None]) & al; n = np.maximum(ms.sum(3), 1); j = (sw*ms).sum(3)/n; g = np.clip(np.rint((z*ms).sum(3)/n*PZ), 0, 40).astype(np.uint8)
ix = np.zeros(op.shape, np.uint8)
for grp in ((1,), (3,), (2, 4, 5, 6, 7)):      # jasnosc osobno dla czapki i glowy, rozklad jak w glowie 5 z gry
    m = op & np.isin(cl, grp); src = oi if grp[0] in (1, 3) else oh; m.any() or print('brak rampy', grp); rg = (1,) if grp == (3,) else grp; ref = src[np.isin(src//24+1, rg)] % 24+1; x = np.maximum.accumulate(np.percentile(j[m] if m.any() else [0, 1], Q)+np.arange(25)*1e-5); ix[m] = ((cl[m]-1)*24+np.clip(np.rint(np.interp(j[m], x, np.percentile(ref, Q))), 1, 24)).astype(np.uint8)
CZ0 = 176; c1 = (ix > 0) & (ix <= 24); c3 = (ix > 48) & (ix <= 72); ix[c3] += 152; ix[c1] += CZ0      # czapka: indeksy 177-200, ktorych gra nie przebarwia (rampa 1 bylaby zawsze brazowa)
gz = bytearray(b'\xffG.Z\0\0Z'+struct.pack('<H', 72)); keep = []
for i in range(72):
    y0, y1, x0, x1 = crop(ix[i] > 0); assert y0 and x0 and y1 < 32 and x1 < 32; a, d = ix[i, y0:y1, x0:x1], g[i, y0:y1, x0:x1]; b = enc_z(a, d); gz += struct.pack('<H2hHHI', 4, x0-AX, y0-AY, x1-x0, y1-y0, len(b))+b; keep.append(((x0-AX, y0-AY), a, d))
P = sys.argv[2]; open(P+'.gmz', 'wb').write(gz); pal = np.frombuffer(open(PE+'m-1head.p16', 'rb').read(), '<u2').copy(); r = ramp((116, 26, 44) if 'czapka-malpa' in P else (92, 96, 103)).astype(int); pal[CZ0+1:CZ0+25] = (r[:, 0] >> 3 << 11) | (r[:, 1] >> 2 << 5) | (r[:, 2] >> 3); r = ramp((112, 98, 84)).astype(int); c3.any() and pal.__setitem__(slice(CZ0+25, CZ0+49), (r[:, 0] >> 3 << 11) | (r[:, 1] >> 2 << 5) | (r[:, 2] >> 3)); open(P+'.p16', 'wb').write(pal.astype('<u2').tobytes())      # reszta pikseli jest w rampach 2-7, ktore przebarwia gra
F = read_gmz(P+'.gmz'); ok = len(F) == 72 and all(f[0] == p and (decode(f)[0] == a).all() and (decode(f)[1] == np.where(a > 0, d, 0)).all() for f, (p, a, d) in zip(F, keep)); I = np.concatenate([decode(f)[0].ravel() for f in F]); I = I[I > 0]
r0 = lambda f: np.array([f[0][0]+f[1]/2, f[0][1], f[0][1]+f[2]]); D = np.array([r0(a)-r0(b) for a, b in zip(F, read_gmz(PE+WZ+'.gmz'))])
print('odczyt zgodny' if ok else 'BLAD', 'rampy', np.bincount((I-1)//24, minlength=10).tolist(), 'wzor', np.bincount(oi//24, minlength=7).tolist(), 'glebia max', max(int(k[2].max()) for k in keep), 'roznica do', WZ, '(srodek x, gora, dol): prosto', D[:36].mean(0).round(2).tolist(), 'pochylona', D[36:].mean(0).round(2).tolist()); assert ok
