"""spakuj.py: z renderow robi pliki gry Vehicles/w-u-longrocket.gmz + .p16 i wersje Vehicles_small (36 katow, wyloty obu rakiet w polach klatki)"""
import gm_zapis as gz, podglad as pg, os
from gm_zapis import *
MALY, GLEB_MALY = .66, .82      # zmierzone na oryginalnych broniach (glebia.py): obraz _small x0,66, glebia x0,82
NAZWA = 'w-u-longrocket'; MOD = os.path.abspath('../../../..'); WYL = eval(open('rendery/warstwy/wyloty.txt').read())
def pkt(i, sk):
    t = np.radians(60-10*i); o = []
    for x, y, z in WYL: X, Y = x*np.cos(t)-y*np.sin(t), x*np.sin(t)+y*np.cos(t); o += [X*sk, -(Y*KY+z*KZ)*sk, z*GLEB*(1 if sk == 1 else GLEB_MALY)]
    return tuple(int(round(v)) for v in o)+(0,)*6
if __name__ == '__main__':
    rampa = np.frombuffer(open('wzor/Vehicles/w-u-rocket.p16', 'rb').read(), '<u2')[:25]; rp = pg.read_png
    for sk, kat, m in ((DUZY, 'Vehicles', False), (MALY, 'Vehicles_small', True)):
        pg.read_png = lambda p: gz._zmniejsz(rp(p), sk); F = [pg.klatka(i) for i in range(36)]
        for f in F: f['z'] = np.clip(np.rint(f["z"]*(1 if sk == 1 else GLEB_MALY)), 0, 255).astype(np.uint8)
        p = paleta(F, rampa); b = '%s/%s/%s' % (MOD, kat, NAZWA); plik(b+'.gmz', 'Z', [gmz(indeksy(f, p), f['z'], pkt(i, sk)) for i, f in enumerate(F)], m); open(b+'.p16', 'wb').write(p.tobytes()); print(b, os.path.getsize(b+'.gmz'), pkt(0, sk), pkt(27, sk))
