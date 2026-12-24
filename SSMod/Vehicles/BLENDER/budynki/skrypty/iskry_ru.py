"""iskry_ru.py [--zapisz]: niebieskie wyladowania miedzy dwiema cewkami a kula w kopule rosyjskiej rozbudowy zaawansowanej 109, tylko w czasie pracy (IFW).
Efekty iskra_ru1..6.gma (po jednym na polozenie cewki na ekranie, bo efekt sie nie obraca) dochodza na koniec buildings_efects.txt. Zmienia tylko rekord 109. Mozna powtarzac.
Po ponownym uruchomieniu rozbudowa_ru.py --zapisz trzeba uruchomic ten skrypt jeszcze raz."""
import random; from animacje_rozbudow import *; from ow_sprites import *
NR = 109; NAZW[NR] = 'Ru. advanced ext'; LISTA = G+'buildings_efects.txt'; KULA = (0, -26); KL = 14
CEWKI = [(35, -8), (-35, -8), (0, 6), (35, -37), (-35, -37), (0, -52)]      # srodki kul cewek na ekranie, wzgledem budynku
def luk(rng, a, b):      # lamana metoda srodkow
    P = [np.array(a, float), np.array(b, float)]; r = .22*np.hypot(*(P[1]-P[0]))
    for _ in range(4):
        N = [P[0]]
        for u, v in zip(P, P[1:]): k = v-u; n = np.array((-k[1], k[0]))/max(np.hypot(*k), 1e-6); N += [(u+v)/2+n*rng.uniform(-r, r), v]
        P = N; r *= .5
    return P
def rysuj(L, sk):      # lista (lamana, jasnosc) -> (x, y, w, h, bajty) wzgledem punktu efektu; piksel = kolor pomnozony przez krycie 1-8
    I = np.zeros((96, 96)); O = 48; yy, xx = np.mgrid[:96, :96]
    for P, m in L:
        for u, v in zip(P, P[1:]):
            u, v = u*sk+O, v*sk+O; k = v-u; t = (((xx-u[0])*k[0]+(yy-u[1])*k[1])/max(k@k, 1e-6)).clip(0, 1); q = np.hypot(xx-u[0]-t*k[0], yy-u[1]-t*k[1]); I = np.maximum(I, m*np.maximum((q < .62)*1., .42*np.exp(-(q/(2.1*sk))**2)))
    K = np.round(I*8).clip(0, 8).astype(int); ys, xs = np.nonzero(K); y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1; o = bytearray(); n = 0
    for k, i in zip(K[y0:y1, x0:x1].ravel(), I[y0:y1, x0:x1].ravel()):
        if not k: n += 1; continue
        while n: s = min(n, 127); o.append(s); n -= s
        c = (np.array((70., 150., 255.))+(np.array((235., 248., 255.))-(70., 150., 255.))*min(max((i-.45)/.5, 0), 1))*k/8; o += bytes([128 | int(k)])+struct.pack('<H', int(c[0]*31/255) << 11 | int(c[1]*63/255) << 5 | int(c[2]*31/255))
    while n: s = min(n, 127); o.append(s); n -= s
    return x0-O, y0-O, x1-x0, y1-y0, bytes(o)
def efekt(i, sk):
    rng = random.Random(100+i); c = np.array(CEWKI[i], float); k = np.array(KULA, float)-c; d = np.hypot(*k); a, b = k/d*2, k*(1-6/d); w = []
    J = (.6, 1, 1, .75, 1, .5, .25, .9, 1, .7, 1, .6, .35, .15)      # jasnosc kolejnych klatek: dwa blyski
    for j in J:
        L = luk(rng, a, b); G_ = [(L, j)]
        if j > .7: p = L[rng.randint(5, 10)]; G_.append((luk(rng, p, p+np.array((rng.uniform(-9, 9), rng.uniform(-9, 5)))), .6))
        w.append(rysuj(G_, sk))
    return bytes(7)+struct.pack('<H', len(w))+b''.join(struct.pack('<HhhHHI', 4, x, y, ww, h, len(q))+q for x, y, ww, h, q in w)
WZ = open(W.M+'/Buildings/efects/krio_para1.gma', 'rb').read()[:7]
pl = {'%s/efects/iskra_ru%d.gma' % (kat, i+1): WZ+efekt(i, sk)[7:] for kat, sk in (('Buildings', 1), ('Buildings_small', 2/3)) for i in range(6)}
a = open(LISTA, 'rb').read(); K_ = b'END_OF_BUILDINGS_EFECTS'; assert a.count(K_) == 1; l2 = a
for i in range(6):
    n = b'iskra_ru%d.gma' % (i+1)
    if n not in l2: j = l2.index(K_); l2 = l2[:j]+b'K '+n+b'\r\n'+l2[j:]
NN = [l.split(None, 1)[1].strip().strip(b'"').decode() for l in l2.split(b'\n')[2:] if l[:1] in (b'N', b'P', b'K') and len(l.split()) > 1]; NRY = [NN.index('iskra_ru%d.gma' % (i+1)) for i in range(6)]
b, cfg = open(BIN, 'rb').read(), open(CFG, 'rb').read(); h, r, k = W.bincyt(b); D = dict(r); f = czyt_bin(D[NR]); st = W.blok(cfg, NR); assert cfg.count(st) == 1
Zs = []
for d in range(6):
    bb = W.M+'/Buildings/Ru/b-r-advancedext/b-r-advancedext_%d.gmz' % d
    for lit, a_, c, fl, dirs in f:
        if lit != 'M' or a_ > 2: continue
        l = dirs[d]; cew = [q for q in l if q[3] == 16][4:6]; l[:] = [q for q in l if q[3] not in NRY]; fr = read_gmz(bb)[2]; im, z = decode(fr)
        for nr_, q in enumerate(cew):
            i = min(range(6), key=lambda i: abs(CEWKI[i][0]-q[0])+abs(CEWKI[i][1]-3-q[1])); x, y = CEWKI[i]; assert abs(x-q[0])+abs(y-3-q[1]) <= 4, (d, q)
            L = [np.array((x, y))+(np.array(KULA)-(x, y))*t for t in np.linspace(0, .85, 20)]; zz = max([int(z[int(v)-fr[0][1]+dy, int(u)-fr[0][0]+dx]) for u, v in L for dy in range(-4, 5) for dx in range(-4, 5) if 0 <= int(v)-fr[0][1]+dy < z.shape[0] and 0 <= int(u)-fr[0][0]+dx < z.shape[1] and im[int(v)-fr[0][1]+dy, int(u)-fr[0][0]+dx]]); Zs.append(zz)
            l.append((x, y, zz+1, NRY[i], 0, 0, 0, 100, 80, 11*nr_, 14+5*nr_, 0, 0, 0, b'NO', b'IFW'))
        assert len(l) <= 20
nb = cfg_blok(NR, f).rstrip()+st[len(st.rstrip()):]; c2 = cfg.replace(st, nb); n2 = W.bin_z_cfg(nb, D[NR], NR); assert czyt_bin(n2) == f; b2 = h+b''.join(n2 if i == NR else x for i, x in r)+k
zm = [p for p, q in pl.items() if not os.path.exists(W.M+'/'+p) or open(W.M+'/'+p, 'rb').read() != q]; print('efekty', NRY, 'glebie', sorted(set(Zs)), '| do zmiany: gma', len(zm), 'lista', l2 != a, 'bin', b2 != b, 'cfg', c2 != cfg)
if '--zapisz' in sys.argv:
    kop = T+'/kopie/'+time.strftime('%Y%m%d_%H%M%S')+'_iskry'; os.makedirs(kop); [shutil.copy2(p, kop) for p in (BIN, CFG, LISTA)]
    for p, q in pl.items(): open(W.M+'/'+p, 'wb').write(q)
    for p, q, s in ((LISTA, a, l2), (BIN, b, b2), (CFG, cfg, c2)): assert open(p, 'rb').read() == q; open(p, 'wb').write(s)
    print('zapisane, kopia w', kop)
