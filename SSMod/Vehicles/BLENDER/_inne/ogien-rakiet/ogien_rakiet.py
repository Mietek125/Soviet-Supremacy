"""Ogien na koncu rakiety. Tryb 1 i 10 (Bazooka) w OW_DRAW_ATTACK_EX rysuje rakiete i plomien efects/missiles/projektil_end.gma
w TYM SAMYM punkcie zaczepienia. Odstep plomienia jest wpisany w projektil_end.gma i pasuje tylko do american_bazooka,
wiec dluzsze rakiety trzeba przesunac do przodu tak, zeby ich ogon wypadl tam, gdzie ogon american_bazooka.
Zmienia tylko x, y (i punkt ogona, jesli jest) w naglowkach klatek; piksele zostaja. Mozna uruchamiac wielokrotnie.
  python ogien_rakiet.py podglad <plik.png>   arkusz: przed / po, bez zapisu
  python ogien_rakiet.py zapisz               kopia do kopie/ i zapis
"""
import sys, os, struct, shutil, numpy as np
T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T)
from ow_sprites import read_gmz, decode, read_p16, write_png, upscale
M = os.path.join(T, '..', '..', '..', '..', 'efects', 'missiles'); WZOR = 'american_bazooka'
RAKIETY = ['american_rocket', 'arabian_rocket', 'russian_rocket', 'arabian_bazooka', 'russian_bazooka', 'american_rocket_big', 'american_rocket_long', 'russian_rocket_long']
A = np.radians(np.arange(72)*5); OS = np.stack([-np.sin(A), np.cos(A)*18/(28*3**.5/2)], 1); J = OS/np.hypot(*OS.T)[:, None]   # kierunek ogona na ekranie
def ogon(n):      # koniec rakiety w kazdej klatce: elipsa dopasowana do wszystkich 72 klatek (bez drgan o piksel)
    K = []
    for i, f in enumerate(read_gmz(os.path.join(M, n+'.gmz'))):
        y, x = np.nonzero(decode(f)[0]); X, Y = x+f[0][0], y+f[0][1]; p = X*J[i, 0]+Y*J[i, 1]; s = p > p.max()-1.5; K.append((X[s].mean(), Y[s].mean()))
    K = np.array(K); R = np.zeros((144, 3)); R[:72, 0] = 1; R[72:, 1] = 1; R[:72, 2] = OS[:, 0]; R[72:, 2] = OS[:, 1]
    c = np.linalg.lstsq(R, K.T.reshape(-1), rcond=None)[0]; return c[:2]+c[2]*OS, c
def przesun(d, S):
    d = bytearray(d); o = 9; assert struct.unpack_from('<H', d, 7)[0] == 72
    for i in range(72):
        L = struct.unpack_from('<H', d, o)[0]; q = list(struct.unpack_from('<%dh' % (L//2), d, o+2)); q[0] += S[i][0]; q[1] += S[i][1]
        if L == 10: q[2] += S[i][0]; q[3] += S[i][1]
        struct.pack_into('<%dh' % (L//2), d, o+2, *q); o += 10+L+struct.unpack_from('<I', d, o+6+L)[0]
    assert o == len(d); return bytes(d)
def gma(p):
    d = open(p, 'rb').read(); o = 9; F = []
    for _ in range(struct.unpack_from('<H', d, 7)[0]):
        L, x, y = struct.unpack_from('<Hhh', d, o); w, h, s = struct.unpack_from('<HHI', d, o+2+L); b = d[o+10+L:o+10+L+s]; o += 10+L+s; a = np.zeros((h*w, 4)); k = p = 0
        while p < len(b):
            if b[p] < 128: k += b[p]; p += 1
            else: v = b[p+1] | b[p+2] << 8; a[k] = (v >> 11)*8, ((v >> 5) & 63)*4, (v & 31)*8, (b[p]-128)/8; k += 1; p += 3
        assert k == w*h, (k, w, h); F.append((x, y, a.reshape(h, w, 4)))
    return F
def przesuniecie(n): return np.rint(ogon(WZOR)[0]-ogon(n)[0]).astype(int)
def podglad(out):
    fl = gma(os.path.join(M, 'projektil_end.gma')); W = []; kl = [0, 9, 18, 27, 36, 45, 54, 63]
    for n in [WZOR]+RAKIETY:
        f = read_gmz(os.path.join(M, n+'.gmz')); pal = read_p16(os.path.join(M, n+'.p16'), {0: (190, 30, 30)}); S = przesuniecie(n)
        for po in ((0, 1) if n != WZOR else (0,)):
            r = []
            for i in kl:
                c = np.full((110, 110, 3), 95.); I = decode(f[i])[0]; x, y = f[i][0][:2]
                if po: x += S[i][0]; y += S[i][1]
                c[55+y:55+y+I.shape[0], 55+x:55+x+I.shape[1]][I > 0] = pal[I][I > 0]; x, y, a = fl[i]; q = c[55+y:55+y+a.shape[0], 55+x:55+x+a.shape[1]]; q += (a[..., :3]-q)*a[..., 3:]; r.append(c)
            W.append(np.concatenate(r, 1))
    write_png(out, upscale(np.concatenate(W).astype(np.uint8), 2))
if __name__ == '__main__':
    for n in [WZOR]+RAKIETY: print(n, 'srodek (%.1f, %.1f), dlugosc do ogona %.1f' % tuple(ogon(n)[1]), 'przesuniecie klatek 0/18/36/54:', [tuple(map(int, przesuniecie(n)[i])) for i in (0, 18, 36, 54)])
    if sys.argv[1:2] == ['podglad']: podglad(sys.argv[2])
    if sys.argv[1:2] == ['zapisz']:
        os.makedirs(os.path.join(T, 'kopie'), exist_ok=True)
        for n in RAKIETY:
            p = os.path.join(M, n+'.gmz'); k = os.path.join(T, 'kopie', n+'.gmz'); S = przesuniecie(n)
            if not S.any(): print(n, 'juz poprawiona'); continue
            if not os.path.exists(k): shutil.copy2(p, k)
            d = przesun(open(p, 'rb').read(), S); open(p, 'wb').write(d); print(n, 'zapisana')
