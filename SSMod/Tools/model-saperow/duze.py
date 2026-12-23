import sys; from wzor import *
n, d, sc = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); idx = eval(sys.argv[4]); C = int(sys.argv[5]); z = zest(n); fal = len(sys.argv) > 6
if fal:
    F = read_gmz(PE+n+'-sol-fal.gmz'); p = read_p16(PE+n+'-sol-fal.p16', {0: SIDE, 1: SKIN, 3 if n[2] == 'f' else 4: HAIR})
    def c1(i): c = np.full((74, 92, 3), BG, np.uint8); f = F[d*12+i]; paste(c, rgba(f, p), 46+f[0][0], 52+f[0][1]); return c
    r = [c1(i) for i in idx]
else: r = [cel(*z, d, i, 80, 74, 40, 54, head=False) for i in idx]
while len(r) % C: r.append(np.zeros_like(r[0]))
write_png(HE+'/wzor/duze.png', upscale(np.vstack([np.hstack(r[k:k+C]) for k in range(0, len(r), C)]), sc))
