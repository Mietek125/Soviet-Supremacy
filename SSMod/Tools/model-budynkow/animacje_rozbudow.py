"""animacje_rozbudow.py [--zapisz] [podglad.png efekty klatka]: animacje pracy (IFW) rozbudow fabryki 97 (zaawansowana US, obrazek u-solarext), 98 (poduszkowce Ar, a-solarext) i 104 (kriogeniczna US, wieza cisnien).
102 ma zielony rdzen starej elektrowni (EKRAN). Zmienia tylko te bloki w buildings_anim_cfg.txt i te rekordy w buildings_anim.bin. Mozna powtarzac. Na zyczenie Mietka 97 i 98 maja same swiatelka, bez dymu i pary.
Punkty PRACA sa w ukladzie kierunku 1 (fabryka po prawej): x, y, wysokosc; skrypt obraca je na 6 kierunkow. Dym i ogien uszkodzen 97 i 98 zostaje taki, jaki gra pokazywala do tej pory (z rekordu .bin).
Pola POINT: x y z efekt styl(0 petla, 1 tam i z powrotem) tryb 0 100 szybkosc% opoznienie przerwa przerwa2 0 0 IFO IFW (draw_building_effect). Faza musi miec flagi MAIN WORKING OCCUPY, inaczej pracujacy budynek jej nie pokaze."""
import sys; from dodaj_do_gry import *
SW_ = lambda x, y, h, o: (x, y, h, (16, 1, 0, 0, 100, 60, o, 10, 0, 0, 0))      # migajace swiatelko jak w rozbudowie komputerowej
PARA = lambda x, y, h, ef, sz, o, p=0: (x, y, h, (ef, 0, 0, 0, 100, sz, o, p, 0, 0, 0))
PRACA = {97: [SW_(20, y, 35, 4*i) for i, y in enumerate((-22, -8, 8, 22))]+[SW_(5+a, b, 46, 5*i) for i, (a, b) in enumerate(((-11, -11), (11, -11), (11, 11), (-11, 11)))]+[SW_(0, s*50, 8, 6) for s in (-1, 1)],
         98: [],
         104: [PARA(-29.5, -2, 96, 227, 80, 0), PARA(-29.5, -2, 96, 226, 80, 16, 8)]}      # tylko z konca rury (wylot na 83, klatki pary siegaja nizej niz ich punkt, stad 96; 'szyjka' w wieza_cisnien.py)
PRZOD = {104: 118}      # gdy punkt jest po stronie widza, para ma glebie tej wysokosci, inaczej zaslonilaby ja kopula zbiornika
# 102 (elektrownia syberytowa USA, poziom 2): zielony rdzen 172/173 jak w budynku 27, w punktach ekranu (y, glebia), na dwoch gornych pietrach
EKRAN = {102: ((0, 21), (-24, 41))}; PRACA[102] = []
OB = {102: 'Us/b-u-betapower', 97: 'Us/b-u-solarext', 98: 'Ar/b-a-solarext', 104: 'Us/b-u-watertower'}; NAZW = {102: 'Am. siberium power level 2', 97: 'Am. advanced ext', 98: 'Ar. hovercraft ext', 104: 'Am. criogenic ext'}
def rzut(q, d, prz=0): a = math.radians(60-60*d); x, y, h, r = q; X, Y = x*math.cos(a)-y*math.sin(a), x*math.sin(a)+y*math.cos(a); return (round(X), round(-(Y*KY+h*KZ)), round((max(h, prz) if Y < 0 else h)*GLEB)+3)+r+(b'NO', b'IFW')
def czyt_bin(b):      # rekord .bin -> [(litera, nr, ile, [6 list punktow])]
    p = 6; f = []
    while b[p:p+2] != b'\x61\x1e':
        nr, lit, a, c, fl, zn, ma = struct.unpack_from('<HcHH3sHB', b, p); assert zn == 1234; p += 13; dirs = [[] for _ in range(6)]
        for l in dirs if ma else ():
            n = struct.unpack_from('<H', b, p)[0]; p += 2
            for _ in range(n): v = struct.unpack_from('<5h2B2Bi6h', b, p); p += 30; l.append(v[:7]+v[9:]+(b'IFO' if v[7] else b'NO', b'IFW' if v[8] else b'NO'))
        assert b[p:p+2] == b'\xe1\x10'; p += 2; f.append((lit.decode(), a, c, fl.decode(), dirs))
    return f
def cfg_blok(nr, f):
    w = ['  BUILDING %d "%s" 1' % (nr, NAZW[nr])]
    for i, (lit, a, c, fl, dirs) in enumerate(f):
        w += ['    PHASE %d' % i, '      TYPE %s %d %d %s' % (lit, a, c, ' '.join(n if z != 'N' else 'NO' for z, n in zip(fl, ('MAIN', 'WORKING', 'OCCUPY'))))]
        for d, l in enumerate(dirs): w += ['      DIR %d' % d]+['      POINT '+' '.join(x.decode() if isinstance(x, bytes) else str(x) for x in q) for q in l]+['      END_POINTS']
        w.append('    END_PHASE')
    return '\r\n'.join(w+['  END_BUILDING', '']).encode()
def nowe():
    b, cfg = open(BIN, 'rb').read(), open(CFG, 'rb').read(); h, r, k = W.bincyt(b); D = dict(r); N = dict(D); c2 = cfg; F = {}
    for nr in PRACA:
        f = czyt_bin(D[nr]); st = W.blok(cfg, nr); assert cfg.count(st) == 1; sw = {}
        if nr == 98:       # swiatelka ustawione wczesniej w buded (byly tylko w cfg i z flagami, ktore wylaczaly je w czasie pracy)
            for m, cz in re.findall(rb'TYPE M ([12]) 3.*?\n(.*?)END_PHASE', st, re.S): sw[int(m)] = [[tuple(int(x) for x in q.split()[:14])+(b'NO', b'IFW') for q in re.findall(rb'POINT (.*?IFW)', x) if q.split()[3] == b'16'] for x in re.split(rb'DIR \d\r?\n', cz)[1:]]
        for lit, a, c, fl, dirs in f:
            if lit == 'M' and a < 3:
                for d in range(6): dirs[d][:] = [q for q in dirs[d] if q[-1] != b'IFW']+(sw[a][d] if sw else [])+[rzut(q, d, PRZOD.get(nr, 0)) for q in PRACA[nr]]+[(0, y, z, 172+d % 2, 1, 0, 0, 100, 60, 0, 0, 20, 0, 0, b'NO', b'IFW') for y, z in EKRAN.get(nr, ())]
                assert max(map(len, dirs)) <= 20
        nb = cfg_blok(nr, f); st2 = nb if st.rstrip().endswith(b'END_BUILDING') else None; assert st2; ogon = st[len(st.rstrip()):]; nb = nb.rstrip()+ogon; c2 = c2.replace(st, nb); N[nr] = W.bin_z_cfg(nb, D[nr], nr); assert czyt_bin(N[nr]) == f; F[nr] = f
    return b, cfg, h+b''.join(N[i] for i, _ in r)+k, c2, F
if __name__ == '__main__':
    b, cfg, b2, c2, F = nowe(); D, E = dict(W.bincyt(b)[1]), dict(W.bincyt(b2)[1]); print('zmienione rekordy bin:', [i for i in D if D[i] != E[i]], '| bloki cfg:', [i for i in D if W.blok(cfg, i) != W.blok(c2, i)], '| punkty pracy:', {n: [sum(q[-1] == b'IFW' for l in x[4] for q in l) for x in f] for n, f in F.items()})
    if '--zapisz' in sys.argv:
        kop = T+'/kopie/'+time.strftime('%Y%m%d_%H%M%S'); os.makedirs(kop); [shutil.copy2(q, kop) for q in (BIN, CFG)]; assert open(BIN, 'rb').read() == b and open(CFG, 'rb').read() == cfg; open(BIN, 'wb').write(b2); open(CFG, 'wb').write(c2); print('zapisane, kopia w', kop)
    else:
        from podglad_dymu import *; OUT, EFK, kl = sys.argv[1], sys.argv[2], int(sys.argv[3]); P = {os.path.basename(p).lower(): p for p in glob.glob(EFK+'/Buildings/efects/**/*.gma', recursive=True)}; NAZ = [l.split(None, 1)[1].strip().strip('"') for l in open(G+'buildings_efects.txt', encoding='latin1').read().split('\n')[2:] if l[:1] in 'NPK' and len(l.split()) > 1]; w = []; C_ = {}
        for nr, f in F.items():
            for st in (i for i, x in enumerate(f) if x[0] == 'M' and x[1] == 1):
                k = []
                for d in range(6):
                    bb = '%s/%s/%s_%d' % ((W.M if nr in (102, 104) else T+'/wzor')+'/Buildings', OB[nr], OB[nr][3:], d); C = np.full((190, 200, 3), (110, 120, 90), float); Z = np.full((190, 200), -1); fr = read_gmz(bb+'.gmz')[st]; i, z = decode(fr); a = rgba(fr, read_p16(bb+'.p16', {0: (30, 60, 220)})); yy, xx = np.nonzero(i); C[yy+fr[0][1]+140, xx+fr[0][0]+100] = a[yy, xx, :3]; Z[yy+fr[0][1]+140, xx+fr[0][0]+100] = z[yy, xx]
                    for q in f[st][4][d]:
                        g = C_.setdefault(q[3], gma(P[NAZ[q[3]].lower()]) if NAZ[q[3]].lower() in P else None)
                        if not g: print('brak efektu', q[3], NAZ[q[3]]); continue
                        ax, ay, im = g[0 if q[3] == 16 else (kl+q[9]//3) % len(g)]
                        for j, i_ in zip(*np.nonzero(im[..., 3])):
                            Y, X = 140+q[1]+ay+j, 100+q[0]+ax+i_
                            if 0 <= Y < 190 and 0 <= X < 200 and q[2] >= Z[Y, X]: t = min(im[j, i_, 3], 1); C[Y, X] = C[Y, X]*(1-t)+im[j, i_, :3]*t
                    k.append(C)
                w.append(np.hstack(k))
        write_png(OUT, upscale(np.vstack(w).clip(0, 255).astype(np.uint8), 2))
