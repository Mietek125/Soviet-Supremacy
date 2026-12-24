"""bronie.py <katalog z broniami z paczek> <wynik.png> [_small]: rosyjskie bronie na oryginalnym ciezkim (gorny rzad pary) i na superciezkim (dolny rzad)"""
import sys; from podglad import *
B, q = sys.argv[1], (sys.argv[3] if len(sys.argv) > 3 else ''); MOD = '../../../../'; NW = sys.argv[4] if len(sys.argv) > 4 else MOD; W2 = B+'/Vehicles%s/' % q
st = zest(W2 if q else WZ, 'r-heavyt', 'wh-r-heavtrack', 'comb', 'man'); nw = zest(NW+'/Vehicles%s/' % q, 'r-superheavy', 'wh-r-superheavy', 'siber', 'man')
BR = [wcz(W2+'w-r-'+x) for x in ('hmg', 'gg', 'gun', 'rlaunch', 'hg', 'rocket', 'srocket', 'lapser')]+[wcz(MOD+'Vehicles%s/w-r-' % q+x) for x in ('flame', 'devastator') if not q]
S = dict(W=190, H=200, AX=95, AY=125); R = []
for n in (6, 20, 33): R += [np.hstack([rys(poj(z, n, b), **S) for b in BR]) for z in (st, nw)]
for d in (6, 12, 18, 27): R.append(np.hstack([rys(poj(nw, 20)+[(*b, (20+d) % 36, nw[0][0][20][0][5:8])], **S) for b in BR]))      # bron obrocona
write_png(sys.argv[2], upscale(np.vstack(R), 1 if q == '' else 1)); print([len(b[0]) for b in BR])
