"""zestaw.py wyjscie.png widoki|pozy nazwa...: sklejka podgladow po dwie w rzedzie"""
import sys, zlib, struct, numpy as np; from ow_sprites import *
def rd(p):
    d = open(p, 'rb').read(); w, h = struct.unpack('>II', d[16:24]); c = {2: 3, 6: 4}[d[25]]; i = 8; z = b''
    while i < len(d):
        n = struct.unpack('>I', d[i:i+4])[0]
        if d[i+4:i+8] == b'IDAT': z += d[i+8:i+8+n]
        i += 12+n
    a = np.frombuffer(zlib.decompress(z), 'u1').reshape(h, 1+w*c); assert not a[:, 0].any(); return a[:, 1:].reshape(h, w, c)[..., :3]
A = [rd('rendery/%s_%s.png' % (n, sys.argv[2]))[::2, ::2] for n in sys.argv[3:]]
if len(A) % 2: A.append(A[0]*0+112)
write_png(sys.argv[1], np.vstack([np.hstack(A[i:i+2]) for i in range(0, len(A), 2)]))
