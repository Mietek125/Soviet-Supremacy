"""podglad.py <katalog z Vehicles*> <wynik.png> [_small]: pojazdy zlozone z plikow gry, obok oryginaly tej samej klasy"""
import sys; from zloz import *; from opisy import *; import oryg
T, q = sys.argv[1], sys.argv[3] if len(sys.argv) > 3 else ''; O = (0, 0, 0); N = T+'/Vehicles%s/' % q; pam = {}
def w(n):
    if n not in pam: pam[n] = wcz(N+n)
    return pam[n]
def poj(p, n, e, c, b=None, obr=0, blok=0):
    s = SYMBOL[p]; P = w('p-'+s); z = P[0][n][0]; po = lambda t: z[2+3*t:5+3*t]; L = [(*P, n, O)]
    for t, (k, *_) in enumerate(KOLA[p]):
        W = w('wh-'+k); d = len(W[0]); st = 36 if d == 108 else 72; nr = blok*72+n if k != 'x-morph' or blok < 5 else 360+(blok-5)*36+n%36; nr = (blok % 3)*st+n % st if k != 'x-morph' else nr; L.append((*W, nr, po(2+t)))
    L += [(*w('e-%s-%s' % (s, e)), n, O), (*w('c-%s-%s' % (s, c)), n, O) if c != 'rem' else (*w('c-%s-rem' % s), n % 36, po(0))]
    if b: L.append((*w(b), (n+obr) % 36 if n < 36 else n, po(1)))
    return L
if __name__ == '__main__':
    S = dict(W=176, H=170, AX=88, AY=102); K = (6, 12, 18, 24, 30, 0); R = []
    B = dict(lw=('w-x-qmg', 'w-x-dlg'), mh=('w-x-dgun', 'w-x-dlas'), morph=('w-x-dlg', 'w-x-qmg'), ht=('w-x-dgg', 'w-x-rocket'), heavyt=('w-x-tgun', 'w-x-art'))
    for p in KOLA:
        for e, c, b in zip(SILNIKI[p]+SILNIKI[p], ('man', 'comp'), B[p]): R.append(np.hstack([rys(poj(p, n, e, c, b, blok=6 if b == 'w-x-qmg' and p == 'morph' else 0), **S) for n in K]))
    write_png(sys.argv[2], upscale(np.vstack(R), 2))
    So = dict(W=176, H=150, AX=88, AY=92); W = [[('p', p) for p in KOLA], [('o', r) for r in (0, 1, 3, 4, 5)]]
    write_png(sys.argv[2][:-4]+'_obok.png', upscale(np.vstack([np.hstack([rys(poj(p, n, 'comb', 'man', b[0]), **So) for p, b in B.items()]+[]) if t == 0 else np.hstack([rys(oryg.poj(*oryg.R[r][:4], n, oryg.R[r][4]), **So) for r in (0, 1, 3, 4, 5)]) for n in (12, 24) for t in (0, 1)]), 2))
    br = ['w-x-qmg', 'w-x-dlg', 'w-x-dgun', 'w-x-dgg', 'w-x-tgun', 'w-x-dlas', 'w-x-dflame', 'w-x-rocket', 'w-x-radmort', 'w-x-art']; S2 = dict(W=130, H=130, AX=65, AY=80); mi = len(q) > 0
    write_png(sys.argv[2][:-4]+'_bronie.png', upscale(np.vstack([np.hstack([rys([(*w(x), n, O)], **S2) for x in br]) for n in (12, 24, 30)]), 2))
    for n, F, P in [('nowy '+p, *w('p-'+SYMBOL[p])) for p in KOLA]+[('oryg '+s, *wcz('wzor/Vehicles/p-'+s)) for s in ('u-mediumw', 'u-heavyt', 'a-lw')]:
        a = np.concatenate([decode(F[i])[0].ravel() for i in range(0, 36, 6)]); a = a[a > 24]; print(n, P[a].mean(0).round(), np.percentile(P[a]@np.array([.3, .59, .11]), [10, 50, 90]).round())
