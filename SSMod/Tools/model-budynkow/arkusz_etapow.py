"""arkusz_etapow.py <katalog renderow budynku> <wynik.png> [kierunki] [skala]: etapy w wierszach, kierunki w kolumnach, z cieniem"""
import sys, os; from gm_zapis import *; from ow_sprites import *; from budynki import ETL, ET as ET0; ET = ETL[:2]+ET0[2:3]+ETL[2:]
kat, wy = sys.argv[1:3]; kier = [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else '0,3').split(',')]; w = []
for d in kier:
    k = []
    for e in ET:
        if not os.path.exists('%s/p%02d_kolor_%s.png' % (kat, d, e)): continue
        f = klatka(kat, 'p%02d' % d, e); c = np.full((SH, SW, 3), (100, 108, 74), np.uint8); c[f['cien']] = c[f['cien']]//2; c[f['m']] = f['rgb'][f['m']].astype(np.uint8); r = ramp((30, 60, 220)); c[f['s']] = r[f['st'][f['s']]-1]; b = f['m']; print(d, e, 'brzeg' if b[0].any() or b[-1].any() or b[:, 0].any() or b[:, -1].any() else 'ok', 'lum %.0f' % (f['rgb'][b]@LUM).mean(), end=' | '); k.append(c)
    w.append(np.hstack(k))
print(); write_png(wy, upscale(np.vstack(w), int(sys.argv[4]) if len(sys.argv) > 4 else 3))
