"""para_krio.py <katalog z oryginalnymi efektami> [--zapisz]: jasna para (biel z lekkim cyjanem) rozbudowy kriogenicznej 104.
Nowe zestawy krio_para1..3.gma (Buildings/efects i Buildings_small/efects), przemalowane z Kour_para1, Kour_para2 i KOUR_sedy_vysoky. Oryginaly bez zmian.
Kolor piksela w .gma jest juz pomnozony przez krycie (0-8). Wpisy dochodza na koniec buildings_efects.txt, wiec numery innych efektow zostaja. Punkty pracy ustawia animacje_rozbudow.py."""
import glob, os, struct, sys
import numpy as np
T = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T)))); KOL = np.array([228., 252., 255.]); LISTA = M+'/Data/GameInit/buildings_efects.txt'
ZRODLA = {'krio_para1': ('kour_para1', 1.2), 'krio_para2': ('kour_para2', 1.2), 'krio_para3': ('kour_sedy_vysoky', 1.1)}
def przemaluj(b, moc):
    d = bytearray(b); q = 9; w = []
    for _ in range(struct.unpack_from('<H', d, 7)[0]):
        s = struct.unpack_from('<I', d, q+10)[0]; q += 14; e = q+s
        while q < e:
            if d[q] < 128: q += 1
            else: w.append(q); q += 3
        assert q == e
    assert q == len(d); L = []
    for p in w: v = d[p+1] | d[p+2] << 8; k = max(d[p] & 127, 1); L.append(((v >> 11)*8.2*.3+((v >> 5) & 63)*4*.59+(v & 31)*8.2*.11)*8/k)
    L = np.array(L); lo, hi = np.percentile(L, [5, 95]); t = ((L-lo)/max(hi-lo, 1)).clip(0, 1)
    for p, u in zip(w, t):
        k = min(max(int(round((d[p] & 127)*moc)), 1), 8); c = KOL*(.9+.1*u)*k/8; v = int(c[0]*31/255) << 11 | int(c[1]*63/255) << 5 | int(c[2]*31/255); d[p] = 128 | k; d[p+1:p+3] = struct.pack('<H', v)
    return bytes(d)
def nowe(E):
    r = {}
    for kat in ('Buildings', 'Buildings_small'):
        pl = {os.path.basename(p).lower()[:-4]: p for p in glob.glob(glob.escape(E)+'/'+kat+'/efects/*.gma')}
        for n, (z, m) in ZRODLA.items(): r['%s/efects/%s.gma' % (kat, n)] = przemaluj(open(pl[z], 'rb').read(), m)
    return r
if __name__ == '__main__':
    R = nowe(sys.argv[1]); a = open(LISTA, 'rb').read(); k = b'END_OF_BUILDINGS_EFECTS'; assert a.count(k) == 1; b = a
    for n in ZRODLA:
        if n.encode() not in b: i = b.index(k); b = b[:i]+b'K %s.gma\r\n' % n.encode()+b[i:]
    N = [l.split(None, 1)[1].strip().strip(b'"').decode() for l in b.split(b'\n')[2:] if l[:1] in (b'N', b'P', b'K') and len(l.split()) > 1]; print({n: N.index(n+'.gma') for n in ZRODLA}, 'razem', len(N))
    if '--zapisz' in sys.argv:
        assert open(LISTA, 'rb').read() == a
        for p, q in R.items(): os.makedirs(os.path.dirname(M+'/'+p), exist_ok=True); open(M+'/'+p, 'wb').write(q)
        if a != b: os.makedirs(T+'/kopie/0_przed_para_krio', exist_ok=True); open(T+'/kopie/0_przed_para_krio/buildings_efects.txt', 'wb').write(a); open(LISTA, 'wb').write(b)
        print('zapisane')
