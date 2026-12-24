"""podglad_gif.py <nr budynku> <Us|Ar|Ru/b-nazwa> <katalog efektow (Buildings/efects)> <wynik.gif> [kierunki 0,1,2]: ruchomy podglad pracy budynku z buildings_anim.bin. Tempo przyblizone (12 klatek na sekunde)."""
import sys, struct, glob; from animacje_rozbudow import *; from podglad_dymu import *
def gif(p, F, op=8):
    h, w = F[0].shape[:2]; K = [((f.astype(int)+16)//33).clip(0, 7) for f in F]; q = [(k[..., 0] >> 0)*32+k[..., 1]*4+k[..., 2]//2 for k in K]; pal = bytes(x for i in range(256) for x in ((i >> 5)*36, ((i >> 2) & 7)*36, (i & 3)*85))
    o = bytearray(b'GIF89a'+struct.pack('<2H', w, h)+b'\xf7\0\0'+pal+b'\x21\xff\x0bNETSCAPE2.0\x03\x01\0\0\0')
    for f in q:
        o += b'\x21\xf9\x04\0'+struct.pack('<H', op)+b'\0\0\x2c'+struct.pack('<4H', 0, 0, w, h)+b'\0\x08'; ac = 0; nb = 0; out = bytearray()
        def kod(c, n):
            nonlocal_[0] |= c << nonlocal_[1]; nonlocal_[1] += n
            while nonlocal_[1] >= 8: out.append(nonlocal_[0] & 255); nonlocal_[0] >>= 8; nonlocal_[1] -= 8
        nonlocal_ = [0, 0]; T_ = {}; n = 9; nast = 258; kod(256, 9); pr = None
        for c in f.ravel().tolist():
            if pr is None: pr = c; continue
            if (pr, c) in T_: pr = T_[pr, c]; continue
            kod(pr, n); T_[pr, c] = nast; nast += 1
            if nast > (1 << n) and n < 12: n += 1
            if nast >= 4095: kod(256, n); T_ = {}; n = 9; nast = 258
            pr = c
        kod(pr, n); kod(257, n)
        if nonlocal_[1]: out.append(nonlocal_[0] & 255)
        for i in range(0, len(out), 255): c = out[i:i+255]; o += bytes([len(c)])+c
        o += b'\0'
    open(p, 'wb').write(o+b';')
if __name__ == '__main__':
    nr, ob, EFK, OUT = int(sys.argv[1]), *sys.argv[2:5]; KI = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else range(6)
    f = czyt_bin(dict(W.bincyt(open(BIN, 'rb').read())[1])[nr]); st = next(i for i, x in enumerate(f) if x[0] == 'M' and x[1] == 1)
    P = {os.path.basename(p).lower(): p for p in glob.glob(EFK+'/Buildings/efects/*.gma')}; NAZ = [l.split(None, 1)[1].strip().strip('"') for l in open(G+'buildings_efects.txt', encoding='latin1').read().split('\n')[2:] if l[:1] in 'NPK' and len(l.split()) > 1]; C_ = {}; tlo = {}
    for d in KI:
        bb = W.M+'/Buildings/%s/%s_%d' % (ob, ob[3:], d); C = np.full((190, 170, 3), (110, 120, 90), float); Z = np.full((190, 170), -1); fr = read_gmz(bb+'.gmz')[st]; i, z = decode(fr); a = rgba(fr, read_p16(bb+'.p16', {0: (200, 40, 30) if ob[:2] == 'Ru' else (30, 60, 220)})); yy, xx = np.nonzero(i); C[yy+fr[0][1]+130, xx+fr[0][0]+85] = a[yy, xx, :3]; Z[yy+fr[0][1]+130, xx+fr[0][0]+85] = z[yy, xx]; tlo[d] = C, Z
    F = []
    for t in range(48):
        k = []
        for d in KI:
            C, Z = tlo[d][0].copy(), tlo[d][1]
            for q in f[st][4][d]:
                g = C_.setdefault(q[3], gma(P[NAZ[q[3]].lower()])); n = len(g); cykl = 2*n-2 if q[4] == 1 else n; cykl = max(cykl, 1); s = int((t*3*q[8]/100+q[9]) % (cykl+q[10])) if q[-1] == b'IFW' else 0
                if s >= cykl: continue
                ax, ay, im = g[s if s < n else 2*n-2-s]
                for j, i_ in zip(*np.nonzero(im[..., 3])):
                    Y, X = 130+q[1]+ay+j, 85+q[0]+ax+i_
                    if 0 <= Y < 190 and 0 <= X < 170 and q[2] >= Z[Y, X]: a_ = min(im[j, i_, 3], 1); C[Y, X] = C[Y, X]*(1-a_)+im[j, i_, :3]*a_
            k.append(C)
        F.append(upscale(np.hstack(k).clip(0, 255).astype(np.uint8), 2))
    gif(OUT, F); print(OUT, len(F), {q: len(v) for q, v in C_.items()}); write_png(OUT[:-4]+'_klatki.png', np.vstack(F[::8][:4]))
