"""python -B kolory_stron.py <katalog wyjsciowy>: oficer i r-m-sol w kolorach stron z sides.txt, cieniowanie rampy jak w grze"""
import sys, os, re; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pakuj import *
PE = HE+'/../../../../../People/'; T = open(HE+'/../../../../../Data/GameInit/sides.txt', 'rb').read().decode('latin1')
C = [(int(c[4:6], 16), int(c[2:4], 16), int(c[0:2], 16)) for c in re.findall(r'^\s*COLOR\s+([0-9a-fA-F]{6})', T, re.M)][1:10]      # zapis BGR, strony 1-9
HD = read_gmz(PE+'m-1head.gmz'); hp = read_p16(PE+'m-1head.p16', {0: (96, 48, 48), 1: SKIN, 2: HAIR, 3: SKIN, 4: SKIN, 5: SKIN, 6: SKIN}); W, H, AX, AY = 58, 58, 28, 48
A = [(rd(p+'.gmz', b'Z'), p+'.p16', rd(p+'-fal.gmz', b'Z'), p+'-fal.p16') for p in (PE+'r-m-sol', HE+'/do-gry/r-m-ofi')]; rows = []
for d, i in ((3, 0), (0, 0), (1, 28), (2, 77), (3, 'u')):
    for F, p, G, g in A:
        r = []
        for c in C:
            k = np.full((H, W, 3), (92, 104, 82), np.uint8)
            if i == 'u': f = G[d*12+8]; paste(k, rgba(f, read_p16(g, {0: c, 1: SKIN, 4: HAIR})), (W-f[1])//2, (H-f[2])//2)
            else:
                f = F[d*86+i]; pt = f[0]; paste(k, rgba(f, read_p16(p, {0: c, 1: SKIN})), AX+pt[0]-6*(d == 1), AY+pt[1]); h = HD[head_frame(d, i)]; paste(k, rgba(h, hp), AX+pt[2]+h[0][0]-6*(d == 1), AY+pt[3]+h[0][1])
            r.append(k)
        rows.append(np.hstack(r))
write_png(sys.argv[1]+'/kolory_stron_x3.png', upscale(np.vstack(rows), 3)); print('strony RGB', C)
