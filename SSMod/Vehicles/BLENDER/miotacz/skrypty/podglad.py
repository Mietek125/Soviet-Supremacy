"""podglad.py: klatki gry z renderow, arkusz obrotu i zestawienie z oryginalna wyrzutnia rakiet na bunkrze i pojazdach USA"""
from ark import *
SW, SH, AX, AY, K = 192, 208, 96, 164, 4; LUM = np.array([.3, .59, .11]); GLEB = .5585; KY = 18/(28*3**.5/2); KZ = (1-KY*KY)**.5
R = 'rendery/warstwy/'; blk = lambda q: q.reshape(SH, K, SW, K, -1).swapaxes(1, 2).reshape(SH, SW, K*K, -1).astype(np.float32)
def klatka(i, ostrz=.6):
    c, g = blk(read_png(R+'w%03d_kolor.png' % i)), blk(read_png(R+'w%03d_dane.png' % i)); al = c[..., 3:]/255; m = al.mean(2)[..., 0] > .42; rgb = (c[..., :3]*al).sum(2)/np.maximum(al.sum(2), 1e-6)
    p = np.pad(rgb*m[..., None], ((1, 1), (1, 1), (0, 0))); w = np.pad(m*1., 1); roz = lambda q: sum(q[1+a:q.shape[0]-1+a, 1+b:q.shape[1]-1+b] for a in (-1, 0, 1) for b in (-1, 0, 1)); sr = roz(p)/np.maximum(roz(w), 1)[..., None]
    rgb = np.clip(rgb+ostrz*(rgb-sr), 0, 255); s = m & ((g[..., 1] > 128).mean(2) >= .45); st = np.clip(np.rint(6+(rgb@LUM)*.19), 0, 23).astype(int)+1; z = np.where(g[..., 3] > 128, g[..., 0], 0).max(2)-16
    return dict(rgb=rgb, m=m, s=s, st=st, z=np.clip(np.rint(z*GLEB), 0, 255).astype(np.uint8))
def obraz(f, kol=(190, 30, 30)): return np.dstack([np.where(f['s'][..., None], ramp(kol)[f['st']-1], f['rgb']), f['m']*255.]).astype(np.uint8)
def stat(n, im, bez=None):
    m = im[..., 3] > 0
    if bez is not None: m &= ~bez
    l = im[..., :3].astype(float)@LUM; mm = m[:, 1:] & m[:, :-1]; print('%-18s sr %5.1f odch %5.1f p5/50/95 %s lokalny %.1f rgb %s' % (n, l[m].mean(), l[m].std(), np.percentile(l[m], [5, 50, 95]).round(), np.abs(np.diff(l, axis=1))[mm].mean(), im[..., :3][m].mean(0).round()))
if __name__ == '__main__':
    import sys; I = (1, 6, 10, 15, 19, 24, 28, 33); F = {i: klatka(i) for i in I}; V = 'wzor/Vehicles/'; TLO = (90, 100, 80)
    c = np.full((2*70, 8*70, 3), TLO, np.uint8)
    for k, i in enumerate(I):
        pt, im, n = kl(V+'w-a-flame', i); paste(c, im, k*70+35+pt[0], 40+pt[1]); paste(c, obraz(F[i]), k*70+35-AX, 110-AY)
    write_png('rendery/porownanie.png', upscale(c, 3))
    for i in (6, 19, 28):
        stat('nowa %d' % i, obraz(F[i]), F[i]['s'])
        for n in ('w-a-flame', 'w-a-gun', 'w-a-gg'): f = read_gmz(V+n+'.gmz')[i]; J, D = decode(f); stat(n+' %d' % i, rgba(f, read_p16(V+n+'.p16')), J < 25)
    f = read_gmz(V+'w-a-flame.gmz')[6]; J, D = decode(f); print('glebia max', F[6]['z'].max(), D.max(), 'strona %', round(F[6]['s'].sum()/F[6]['m'].sum(), 2), round(((J > 0) & (J < 25)).sum()/(J > 0).sum(), 2))
