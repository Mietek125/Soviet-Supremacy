"""podglad.py <katalog z Vehicles*> <wynik.png>: nowe podwozie z silnikami i broniami jak w grze, w ostatnim rzedzie oryginalne ciezkie gasienicowe i Behemot"""
import sys; from zloz import *
T = sys.argv[1]; O = (0, 0, 0); WZ = '../../tral/skrypty/wzor/Vehicles/'; S = dict(W=170, H=190, AX=85, AY=120); K = (6, 10, 14, 18, 24, 32, 2)
def zest(b, s, k, e, c): return [wcz(b+x) for x in ('p-'+s, k, 'e-%s-%s' % (s, e), 'c-%s-%s' % (s, c))]
def poj(z, n, br=None, faza=0):
    p, k, e, c = z; q = p[0][n][0]; po = lambda t: q[2+3*t:5+3*t]; return [(*p, n, O), (*k, n+72*faza, po(2)), (*k, n+72*faza, po(3)), (*e, n, O), (*c, n, O)]+([(*br, n, po(1))] if br else [])
N = T+'/Vehicles/'; nw = lambda e, c: zest(N, 'r-superheavy', 'wh-r-superheavy', e, c); br = {x: wcz(WZ+x) for x in ('w-r-gun', 'w-r-gg', 'w-r-rocket')}
if __name__ == '__main__':
    st = zest(WZ, 'r-heavyt', 'wh-r-heavtrack', 'comb', 'man'); be = wcz(WZ+'p-r-behemoth')
    R = [np.hstack([rys(poj(nw(e, c), n, b), **S) for n in K]) for e, c, b in (('comb', 'man', None), ('comb', 'man', br['w-r-gun']), ('siber', 'comp', br['w-r-gg']), ('tesla', 'man', br['w-r-rocket']))]
    R.append(np.hstack([rys(poj(st, n, br['w-r-gun']), **S) for n in K[:5]]+[rys([(*be, n, O)], **S) for n in K[5:]])); write_png(sys.argv[2], upscale(np.vstack(R), 2))
    write_png(sys.argv[2][:-4]+'_ruch.png', upscale(np.vstack([np.hstack([rys(poj(nw('comb', 'man'), n, br['w-r-gun'], f), **S) for n in (14, 20, 27, 37, 41, 49, 57, 64)]) for f in range(3)]), 2))
    for z, nm in ((st, 'stary'), (nw('comb', 'man'), 'nowy')):
        for t in range(4): F, P = z[t]; a = np.concatenate([decode(F[i])[0].ravel() for i in range(0, 36, 3)]); a = a[a > 24]; print(nm, 'pkec'[t], P[a].mean(0).round(), np.percentile(P[a]@np.array([.3, .59, .11]), [10, 50, 90]).round())
