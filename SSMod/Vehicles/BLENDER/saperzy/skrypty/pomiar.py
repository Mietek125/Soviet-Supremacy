"""Porownanie liczbowe z oryginalem: python -B pomiar.py <nazwa 3D, np. r-m-sol>: zgodnosc sylwetki (IoU) klatka po klatce, jasnosci ramp i kontrast."""
import sys, os; os.environ['NACJA'], os.environ['PLEC'] = sys.argv[1][0], sys.argv[1][2]
from pakuj import *
PE = HE+'/../../../../People/'; F = rd(PE+SOL+'.gmz', b'Z'); G = rd(HE+'/do-gry/'+sys.argv[1]+'.gmz', b'Z'); pf, pg = read_p16(PE+SOL+'.p16', {0: SIDE, 1: SKIN}), read_p16(HE+'/do-gry/'+sys.argv[1]+'.p16', {0: SIDE, 1: SKIN})
def full(f): i, _ = decode(f); c = np.zeros((144, 208), np.uint8); y, x = 88+f[0][1], 104+f[0][0]; c[y:y+f[2], x:x+f[1]] = i; return c
A = [full(f) for f in F]; C = [full(f) for f in G]; I = np.array([((a > 0) & (c > 0)).sum()/((a > 0) | (c > 0)).sum() for a, c in zip(A, C)]).reshape(6, 86)
print('IoU srednio %.3f' % I.mean(), 'wg klatek', ' '.join('%d:%.2f' % (i, v) for i, v in enumerate(I.mean(0))))
print('pole pikseli oryg/3D', np.mean([(a > 0).sum() for a in A]).round(), np.mean([(c > 0).sum() for c in C]).round())
for n, a, b in (('strona', 1, 25), ('skora', 25, 49)):
    for nm, S in (('oryg', A), ('3D', C)): v = np.concatenate([s[(s >= a) & (s < b)]-a+1 for s in S]); print(n, nm, 'liczba', len(v)//516, 'kwantyle', np.percentile(v, [5, 25, 50, 75, 95]).tolist())
for nm, S, p in (('oryg', A, pf), ('3D', C, pg)):
    v = np.concatenate([p[s[s > 48]].astype(float).mean(1) for s in S]); d = []
    for s in S[::7]:
        g = p[s].astype(float).mean(-1); m = s > 48; d += [np.abs(g-np.roll(g, 1, k))[m & np.roll(m, 1, k)].mean() for k in (0, 1)]
    print('ubranie', nm, 'kwantyle', np.percentile(v, [5, 25, 50, 75, 95]).round().tolist(), 'kontrast sasiadow %.1f' % np.mean(d))

fs = np.frombuffer(open(PE+SOL+'.fst', 'rb').read(), '<u2')[1:].astype(int); S0, S1 = rd(PE+SOL+'.gms', b'S'), rd(HE+'/do-gry/'+sys.argv[1]+'.gms', b'S')
def cs(s): c = np.zeros((160, 240), bool); y, x = 88+s[0][1], 104+s[0][0]; c[y:y+s[2], x:x+s[1]] = dec_s(s[3], s[1], s[2]); return c
Q = [(cs(S0[fs[k]-1 if fs[k] else k]), cs(S1[k])) for k in range(0, 516, 5)]; print('cien IoU %.3f' % np.mean([(a & b).sum()/(a | b).sum() for a, b in Q]), 'pole', np.mean([a.sum() for a, b in Q]).round(), np.mean([b.sum() for a, b in Q]).round())
