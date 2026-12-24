"""arkusz_gry.py <katalog z Buildings> <ident> <wynik.png>: wszystkie klatki z gotowych plikow gry (wiersze) w 6 kierunkach (kolumny)"""
import sys; from ow_sprites import *; from podglad_dymu import gms_czyt
P, ID, OUT = sys.argv[1:4]; w = []
for st in range(len(read_gmz('%s/Us/b-%s/b-%s_0.gmz' % (P, ID, ID)))):
    k = []
    for d in range(6):
        b = '%s/Us/b-%s/b-%s_%d' % (P, ID, ID, d); C = np.full((170, 180, 3), (110, 120, 90), float); x, y, s = gms_czyt(b+'.gms', st); yy, xx = np.nonzero(s); C[(yy+y+115).clip(0, 169), (xx+x+75).clip(0, 179)] *= .55
        f = read_gmz(b+'.gmz')[st]; a = rgba(f, read_p16(b+'.p16', {0: (30, 60, 220)})); yy, xx = np.nonzero(a[..., 3]); C[yy+f[0][1]+115, xx+f[0][0]+75] = a[yy, xx, :3]; k.append(C)
    w.append(np.hstack(k))
write_png(OUT, upscale(np.vstack(w).clip(0, 255).astype(np.uint8), 2))
