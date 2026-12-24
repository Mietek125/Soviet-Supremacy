"""python -B zestawienie.py : zolnierz z gry i saper obok siebie, wszystkie wersje (zlozone z plikow gry, to nie zrzut ekranu)"""
import sys, os, subprocess
HE = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) > 2:
    from porownaj import *
    A = [load(p) for p in (PE+N+'-sol', G+N+'-sap')]
    np.save(sys.argv[2], np.hstack([np.vstack([cel(a, d, i)[:, 6:] for a in A]) for d, i in ((2, 0), (3, 0), (4, 0), (0, 0), (5, 0), (1, 12), (3, 27), (1, 54), (1, 77))]))
else:
    import numpy as np; from ow_sprites import write_png, upscale
    T = os.environ.get('TMPDIR', '.'); V = [v for v in ('u-m', 'u-f', 'a-m', 'a-f', 'r-m', 'r-f') if os.path.exists(HE+'/do-gry/%s-sap-fal.p16' % v)]; R = []
    for v in V: subprocess.run([sys.executable, '-B', __file__, v, T+'/zest_%s.npy' % v], check=True); R.append(np.load(T+'/zest_%s.npy' % v))
    for k in range(0, len(V), 2): write_png(HE+'/rendery/saperzy_%s_x3.png' % V[k][0], upscale(np.vstack(R[k:k+2]), 3))
    L = R[0].shape[1]//9; write_png(HE+'/rendery/saperzy_wszyscy_x4.png', upscale(np.vstack([np.hstack([r[:, c*L:(c+1)*L] for r in R]) for c in (1, 3)]), 4))
