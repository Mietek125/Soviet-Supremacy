"""przycisk_ulepszenia.py: przycisk ulepszenia dobudowki rakietowej w Interface/CommButtons.dat. Mozna uruchamiac wielokrotnie.
Panel dla dobudowki podlaczonej do fabryki pokazuje strone FABRYKI (Uuidata.zjisti_tlacitka podmienia fictive_building), dlatego przycisk 'UpgradeRocketExt' (komenda SAIL 111) jest na stronie Factory (15) Amerykanow.
Strona FE_Rocket (43) ma zwykly UpgradeBuilding, widac go tylko przy dobudowce bez fabryki."""
import os, struct
P = os.path.dirname(os.path.abspath(__file__))+'/../../../../Interface/CommButtons.dat'; d = bytearray(open(P, 'rb').read()); st = open(P, 'rb').read(); s, b = struct.unpack_from('<2I', d); bo = 8+199*s
naz = lambda i: bytes(d[bo+117*i+1:bo+117*i+1+d[bo+117*i]])
def wpisz(rid, pole, nr):
    i, = [i for i in range(s) if struct.unpack_from('<H', d, 8+199*i)[0] == rid]; o = 8+199*i+55+2*(18+pole); w = struct.unpack_from('<H', d, o)[0]; assert w in (0, nr+1), (rid, w); struct.pack_into('<H', d, o, nr+1)
assert naz(41) == b'UpgradeBuilding'; wpisz(43, 2, 41)
nr = next((i for i in range(b) if naz(i) == b'UpgradeRocketExt'), b)
if nr == b:
    e = bo+117*b; assert d[e:e+4] == b'CBEx' and len(d) == e+6+2*b
    n = b'UpgradeRocketExt'; c = b'111'; r = bytes([len(n)])+n.ljust(50, b'\0')+struct.pack('<4HBH', 19, 0, 0, 0, 0, 248)+bytes([len(c)])+c.ljust(50, b'\0')+struct.pack('<2H', 25014, 0); assert len(r) == 117
    d[e:e] = r; d += struct.pack('<H', 0); struct.pack_into('<I', d, 4, b+1)
wpisz(15, 12, nr); assert open(P, 'rb').read() == st; open(P, 'wb').write(d); print('numer przycisku', nr)
