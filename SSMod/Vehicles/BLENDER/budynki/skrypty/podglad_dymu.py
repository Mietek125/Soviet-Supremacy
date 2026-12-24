"""podglad_dymu.py <katalog renderow> <katalog z Buildings> <katalog z plikami efektow> <katalog wynikow> [klatka]: z GOTOWYCH plikow gry sklada kazdy budynek w 3 stanach i 6 kierunkach z cieniem, dymem i ogniem (glebia jak w silniku)"""
import sys, os, glob; from dodaj_do_gry import *; from ow_sprites import *; from gm_zapis import SW, SH
def gms_czyt(p, n):
    d = open(p, 'rb').read(); q = 9
    for i in range(struct.unpack_from('<H', d, 7)[0]):
        t, x, y, w, h, s = struct.unpack_from('<HhhHHI', d, q); q += 14
        if i == n:
            o = []; [o.extend([c >> 7]*(c & 127)) for c in d[q:q+s]]; return x, y, np.array(o, bool).reshape(h, w)
        q += s
def gma(p):
    d = open(p, 'rb').read(); q = 9; o = []
    for _ in range(struct.unpack_from('<H', d, 7)[0]):
        L, x, y, w, h, s = struct.unpack_from('<HhhHHI', d, q); q += 14; e = q+s; im = np.zeros((w*h, 4)); i = 0
        while q < e:
            c = d[q]; q += 1
            if c < 128: i += c
            else: v = d[q] | d[q+1] << 8; q += 2; im[i] = ((v >> 11)*8.2, ((v >> 5) & 63)*4, (v & 31)*8.2, (c & 127)/8); i += 1
        o.append((x, y, im.reshape(h, w, 4)))
    return o
if __name__ == '__main__':
    [(B.clear(), B.update({sys.argv[6]: B_[sys.argv[6]]})) for _ in sys.argv[6:7]]; R, PAK, EFK, OUT = sys.argv[1:5]; kl = int(sys.argv[5]) if len(sys.argv) > 5 else 6; NAZ = [l.split(None, 1)[1].strip().strip('"') for l in open(G+'buildings_efects.txt', encoding='latin1').read().split('\n')[2:] if l[:1] in 'NPK' and len(l.split()) > 1]
    pliki = {os.path.basename(p).lower(): p for p in glob.glob(EFK+'/Buildings/efects/*.gma')}; EFE = {i: gma(pliki[NAZ[i].lower()]) for i in {x[1] for v in EF.values() for x in v} | {q[3] for b in B.values() for q in b.get('praca', ())} | {q[3] for b in B.values() for q in b.get('dym', ())}}
    for n, q in ((n, q) for n, q in B.items() if len(sys.argv) < 7 or n in sys.argv[6]):
        H2, CX, CY = SH+20, SW//2, AY+18; w = []
        for st in range(q['et'].index('M1'), len(q['et'])):
            k = []
            for d in range(6):
                C = np.full((H2, SW, 3), (110, 120, 90), float); Z = np.full((H2, SW), -1); b = PAK+'/Buildings/%s/b-%s/b-%s_%d' % (q['nac'], q['ident'], q['ident'], d); x, y, s = gms_czyt(b+'.gms', st); yy, xx = np.nonzero(s); ok = (yy+y+CY < H2) & (xx+x+CX < SW) & (xx+x+CX >= 0); C[yy[ok]+y+CY, xx[ok]+x+CX] *= .5
                f = read_gmz(b+'.gmz')[st]; i, z = decode(f); a = rgba(f, read_p16(b+'.p16', {0: (30, 60, 220)})); yy, xx = np.nonzero(i); C[yy+f[0][1]+CY, xx+f[0][0]+CX] = a[yy, xx, :3]; Z[yy+f[0][1]+CY, xx+f[0][0]+CX] = z[yy, xx]
                for x, y, zz, ef, *re_ in punkty(R, n, st, d):
                    g = EFE[ef]; ax, ay, im = g[(kl+re_[6]) % len(g)]
                    for j, i in zip(*np.nonzero(im[..., 3])):
                        Y, X = CY+y+ay+j, CX+x+ax+i
                        if 0 <= Y < H2 and 0 <= X < SW and zz >= Z[Y, X]: t = min(im[j, i, 3], 1); C[Y, X] = C[Y, X]*(1-t)+im[j, i, :3]*t
                k.append(C)
            w.append(np.hstack(k))
        write_png(OUT+'/'+n+'_w_grze.png', upscale(np.vstack(w).clip(0, 255).astype(np.uint8), 2))
