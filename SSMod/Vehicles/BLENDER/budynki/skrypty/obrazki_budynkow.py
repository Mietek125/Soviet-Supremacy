"""obrazki_budynkow.py <katalog z Buildings z gry> <katalog z editor/xx_x.png (tla moda, tylko do podgladu)> <podglad.png> [--zapisz]: obrazki budynkow do interfejsu (80x80), robione ze sprite'ow.
1) Interface/Faces/<ICON>.png (przezroczyste) dla budynkow z listy B; gra i edytor biora nazwe z pola ICON w buildings.txt i same dokladaja tlo nacji (editor/xx_bud.png).
2) Interface/SGUI/labs/<nacja>_<rodzaj modulu 1>_<rodzaj modulu 2>.png (tez bez tla, tlo editor/xx_bud.png dokłada Lua): laboratorium z konkretnymi modulami, pokazuje je Lua (game_info.lua, ssLabPicture), bo exe zna tylko numer budynku 17-19 itd.
Uklad laboratorium wg create_building: modul 1 ma kierunek D+3 i stoi o heksy D+1, D+2 od srodka, modul 2 kierunek D i heksy D+4, D+5."""
import sys, os, re, time, shutil; from ow_sprites import *; from dodaj_do_gry import KZ, GLEB
T = os.path.dirname(os.path.abspath(__file__)); M = T+'/../../../../'; HX = [(14, -18), (28, 0), (14, 18), (-14, 18), (-28, 0), (-14, -18)]
GRA, TLA, PODG = sys.argv[1:4]
# numer: (nazwa obrazka, sprite, kierunek)
B = {2: ('1WarehouseOld', 'u-warehouse', 2), 21: ('1LabWeapon', 'u-weaponlab', 2), 22: ('1LabSiberium', 'u-siberiumlab', 2), 23: ('1LabComputer', 'u-computerlab', 2), 24: ('1LabOpto', 'u-optolab', 5),
     52: ('2LabWeapon', 'a-weaponlab', 2), 53: ('2LabSiberium', 'a-siberiumlab', 2), 54: ('2LabBio', 'a-biologicallab', 2), 55: ('2LabOpto', 'a-optolab', 2), 107: ('2LabChemical', 'a-chemicallab', 2),
     81: ('3LabWeapon', 'r-weaponlab', 2), 82: ('3LabSiberium', 'r-siberiumlab', 2), 83: ('3LabComputer', 'r-computerlab', 2), 84: ('3LabSpacetime', 'r-spacetimelab', 2), 108: ('3LabChemical', 'r-chemicallab', 2),
     # 97, 98, 121, 122, 43 i 93 maja obrazki Mietka (1FE_Solar, 2FE_Solar, 1FE_Radio, 2FE_Radio, 2FE_Stitch, 3FE_Radar), ich nie robimy
     104: ('1FE_Criogenic', 'u-watertower', 0), 105: ('1FE_Rocket2', 'u-rockettower', 2), 102: ('1PowerPlantSiberium2', 'u-betapower', 2), 103: ('1Hangar', 'u-hangar', 2), 106: ('1GlassBuilding', 'u-glasshouse', 2),
     100: ('2RemoteTurret', 'a-remoteturret', 2), 123: ('3PowerPlantTesla', 'r-teslapower', 2), 109: ('3FE_Advanced', 'r-advancedext', 0)}
KN = {1: {9: 'u-basiclab', 10: 'u-weaponlab', 11: 'u-siberiumlab', 12: 'u-computerlab', 15: 'u-optolab', 13: 'u-glasshouse', 53: 'u-hangar'}, 2: {9: 'a-basiclab', 10: 'a-weaponlab', 11: 'a-siberiumlab', 13: 'a-biologicallab', 15: 'a-optolab', 53: 'a-chemicallab'},
      3: {9: 'r-basiclab', 10: 'r-weaponlab', 11: 'r-siberiumlab', 12: 'r-computerlab', 14: 'r-spacetimelab', 53: 'r-chemicallab'}}
LAB = {18: (1, 10, 9), 19: (1, 10, 12), 49: (2, 10, 9), 50: (2, 10, 13), 78: (3, 10, 9), 79: (3, 10, 12)}; DL = 0
CFG = open(M+'Data/buildings_anim_cfg.txt', 'rb').read().decode('latin1'); ID = dict((x[1], x[0]) for x in re.findall(r'(?ms)^[ \t]*BUILDING +(\d+)[ \t]*\r?$.*?^[ \t]*IDENT +(\S+)', open(M+'Data/GameInit/buildings.txt', 'rb').read().decode('latin1')))
def klatka(id_):      # pierwsza klatka calego budynku bez pracy: faza M 1 (radio 121 i 122 ma w cfg inny zapis, tez klatka 2)
    f = re.findall(r'TYPE (\S) (\d)', re.search(r'(?ms)^ *BUILDING %s ".*?END_BUILDING' % ID[id_], CFG)[0]); return 2 if 'radioext' in id_ else f.index(('M', '1'))
def kat(id_): return next(k for k in ('%s/Buildings/%s/b-%s/' % (r, {'u': 'Us', 'a': 'Ar', 'r': 'Ru'}[id_[0]], id_) for r in (M, GRA)) if os.path.exists(k+'b-%s_0.gmz' % id_))
def rys(C, G, id_, d, cx=150, cy=170):
    k = kat(id_)
    for n in ['b-'+id_]+['a-%s_%d' % (id_, i) for i in (1, 2, 3)]:
        b = '%s%s_%d' % (k, n, d)
        if not os.path.exists(b+'.gmz'): continue
        fr = read_gmz(b+'.gmz'); f = fr[klatka(id_) if n[0] == 'b' else 0]
        i, z = decode(f); a = rgba(f, read_p16(b+'.p16', {0: (135, 140, 148)})); y, x = np.nonzero(i); Y, X = y+f[0][1]+cy, x+f[0][0]+cx; g = Y+z[y, x]/GLEB*KZ; ok = g >= G[Y, X]; C[Y[ok], X[ok], :3] = a[y[ok], x[ok], :3]; C[Y[ok], X[ok], 3] = 255; G[Y[ok], X[ok]] = g[ok]
def zmniejsz(C, n=80, m=2):      # dokladne usrednianie pol, alfa przemnozona
    y, x = np.nonzero(C[..., 3]); C = C[y.min():y.max()+1, x.min():x.max()+1]; h, w = C.shape[:2]; s = min((n-2*m)/max(h, w), 1); nh, nw = max(1, round(h*s)), max(1, round(w*s))
    def os_(a, k): c = np.concatenate([np.zeros((1,)+a.shape[1:]), a.cumsum(0)]); p = np.linspace(0, len(a), k+1); i = np.minimum(p.astype(int), len(a)-1); v = c[i]+(p-i)[:, None, None]*a[i]; return np.diff(v, axis=0)*k/len(a)
    P = np.dstack([C[..., :3]*(C[..., 3:]/255), C[..., 3]]); P = os_(os_(P, nh).transpose(1, 0, 2), nw).transpose(1, 0, 2); al = P[..., 3:]; r = P[..., :3]/np.maximum(al/255, 1e-6)
    rz = np.pad(r*(al > 0)+(al == 0)*r[al[..., 0] > 0].mean(0), ((1, 1), (1, 1), (0, 0)), 'edge'); roz = sum(rz[1+a:rz.shape[0]-1+a, 1+b:rz.shape[1]-1+b] for a in (-1, 0, 1) for b in (-1, 0, 1))/9; r = r+.45*(r-roz)
    O = np.zeros((n, n, 4)); O[(n-nh)//2:(n-nh)//2+nh, (n-nw)//2:(n-nw)//2+nw] = np.dstack([r, al]); return O.clip(0, 255).round().astype(np.uint8)
def nowy(): return np.zeros((320, 300, 4)), np.full((320, 300), -1e9)
def jeden(id_, d): C, G = nowy(); rys(C, G, id_, d); return zmniejsz(C)
def lab(n, a, b, D=DL):
    C, G = nowy(); h = lambda i, j: (150+HX[(D+i) % 6][0]+HX[(D+j) % 6][0], 170+HX[(D+i) % 6][1]+HX[(D+j) % 6][1]); nn = 'uar'[n-1]
    rys(C, G, nn+('-bridgebasic' if a == b == 9 else '-bridgeupg'), D); rys(C, G, KN[n][a], (D+3) % 6, *h(1, 2)); rys(C, G, KN[n][b], D, *h(4, 5)); return zmniejsz(C)
TLO = {n: read_png('%s/editor/%s_x.png' % (TLA, x))[..., :3].astype(float) for n, x in ((1, 'us'), (2, 'ar'), (3, 'ru'))}
def naloz(o, n): al = o[..., 3:]/255; return (TLO[n]*(1-al)+o[..., :3]*al).round().astype(np.uint8)
if __name__ == '__main__':
    PL = {'Interface/Faces/%s.png' % v[0]: jeden(*v[1:]) for v in B.values()}
    for nr, v in LAB.items(): PL['Interface/Faces/%dLab%s.png' % (v[0], 'Full' if nr in (19, 50, 79) else 'Half')] = lab(*v)
    n1 = len(PL)
    for n, K in KN.items():
        for a in K:
            for b in K:
                if (a, b) != (9, 9): PL['Interface/SGUI/labs/%d_%d_%d.png' % (n, a, b)] = lab(n, a, b)
    L = [naloz(o, int(p.split('/')[-1][0])) for p, o in PL.items()]; k = 12; W = np.full((84*-(-len(L)//k), 84*k, 3), 40, np.uint8)
    for i, o in enumerate(L): W[i//k*84:i//k*84+80, i % k*84:i % k*84+80] = o
    write_png(PODG, W); print(n1, 'obrazkow ICON,', len(PL)-n1, 'laboratoriow')
    GOT = {97: '1FE_Solar', 98: '2FE_Solar', 121: '1FE_Radio', 122: '2FE_Radio', 43: '2FE_Stitch', 93: '3FE_Radar'}
    ic = {nr: v[0] for nr, v in B.items()}; ic.update({nr: '%dLab%s' % (v[0], 'Full' if nr in (19, 50, 79) else 'Half') for nr, v in LAB.items()})
    ic.update(GOT); p = M+'Data/GameInit/buildings.txt'; t = open(p, 'rb').read(); t0 = t
    for nr, naz in ic.items():
        m = re.findall(rb'(?m)^[ \t]*BUILDING +%d[ \t]*\r?\n(?:(?![ \t]*BUILDING +\d|[ \t]*END_OF_BUILDINGS).*\n)*' % nr, t); assert len(m) == 1, nr; s = m[0]
        z = re.sub(rb'(?m)^([ \t]*ICON +)\S+', lambda q: q[1]+naz.encode(), s) if re.search(rb'(?m)^[ \t]*ICON ', s) else re.sub(rb'(?m)^(?=[ \t]*IDENT )', b'      ICON %s\r\n' % naz.encode(), s, count=1)
        assert z.count(b'ICON '+naz.encode()) == 1; t = t.replace(s, z)
    print('buildings.txt', 'zmiana' if t != t0 else 'bez zmian')
    if '--zapisz' in sys.argv:
        kop = T+'/kopie/'+time.strftime('%Y%m%d_%H%M%S')+'_obrazki'; os.makedirs(kop); shutil.copy2(p, kop); os.makedirs(M+'Interface/SGUI/labs', exist_ok=True)
        for q, o in PL.items():
            if os.path.exists(M+q): shutil.copy2(M+q, kop)
            write_png(M+q, o)
        open(p, 'wb').write(t); print('zapisane, kopia w', kop)
