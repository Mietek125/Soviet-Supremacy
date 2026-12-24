"""pokaz.py <katalog z broniami z paczek> <katalog wyjsciowy>: plansze broni oraz silnikow i sterowania (podpisy dodaje podpisz.ps1 z opisy.txt)"""
import sys; B, OUT = sys.argv[1]+'/Vehicles/', sys.argv[2]; sys.argv[1] = '../../../..'; from podglad import *
M = '../../../../Vehicles/'; o = []
def plansza(nazwa, pola, kol, sk, kl, S):
    R = []; w, h = S['W']*len(kl), S['H']
    for i, (t, z, b, kolo) in enumerate(pola):
        x0, y0 = (i % kol)*w*sk, (i//kol)*h*sk; o.append((nazwa, 'T', x0+8, y0+6, 0, t)); R.append(np.hstack([rys(poj(z, n)+([(*b, n % len(b[0]), z[0][0][n][0][5:8])] if b else []), **S) for n in kl]))
        if kolo:
            for j, n in enumerate(kl): q = z[0][0][n][0]; o.append((nazwa, 'O', x0+(j*S['W']+S['AX']+q[2])*sk, y0+(S['AY']+q[3]-7)*sk, 15*sk, ''))
    while len(R) % kol: R.append(np.full_like(R[0], (96, 104, 72)))
    write_png(OUT+'/'+nazwa+'.png', upscale(np.vstack([np.hstack(R[i:i+kol]) for i in range(0, len(R), kol)]), sk))
a = nw('siber', 'man'); NZ = dict((int(a), b) for a, b in __import__('re').findall(r'Weapon (\d+) "([^"]*)"', open('../../../../Data/GameInit/#POL/VehicleNames.wri', encoding='utf-16').read())); W = [(NZ.get(k, 'Wyrzutnia po odpaleniu rakiety'), p) for k, p in ((42, B+'w-r-hmg'), (43, B+'w-r-gg'), (44, B+'w-r-gun'), (45, B+'w-r-rlaunch'), (46, B+'w-r-hg'), (47, B+'w-r-rocket'), (48, B+'w-r-srocket'), (55, B+'w-r-srockrem'), (49, B+'w-r-lapser'), (91, M+'w-r-flame'), (95, M+'w-r-devastator'), (52, B+'n-r-crane'), (92, M+'n-r-radar'))]
print(ascii([t for t, p in W]))
plansza('bronie', [(t, a, wcz(p), 0) for t, p in W], 4, 2, (20, 9), dict(W=150, H=145, AX=75, AY=95))
plansza('silniki', [('Silnik syberytowy: zielone kule z tyłu', nw('siber', 'man'), None, 0), ('Silnik Tesli: cewki z tyłu', nw('tesla', 'man'), None, 0), ('Kierowca: właz z przodu', a, None, 1), ('Komputer: czujnik w tym samym miejscu', nw('siber', 'comp'), None, 1)], 2, 3, (32, 18), dict(W=135, H=125, AX=67, AY=85))
open(OUT+'/opisy.txt', 'w', encoding='utf-8-sig').write('\n'.join('|'.join(map(str, q)) for q in o))
