"""Wysokosc wylotu lufy w Vehicles/w-u-art.gmz: 172 -> 40. Z tej liczby gra bierze glebokosc pocisku (wylot + pojazd + luk 85), a bufor Z
porownuje tylko jeden bajt, wiec powyzej 255 pocisk trafial 'pod ziemie' i znikal w locie. Piksele i polozenie wylotu na ekranie zostaja."""
import os, struct, shutil
T = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(T, '..', '..', '..', '..', 'Vehicles', 'w-u-art.gmz'); NOWA = 40
d = bytearray(open(P, 'rb').read()); o = 6+struct.unpack_from('<H', d, 4)[0]; n = struct.unpack_from('<H', d, o+1)[0]; o += 3; zm = 0
for _ in range(n):
    L = struct.unpack_from('<H', d, o)[0]; assert L >= 10
    if struct.unpack_from('<h', d, o+10)[0] == 172: struct.pack_into('<h', d, o+10, NOWA); zm += 1
    o += 10+L+struct.unpack_from('<I', d, o+6+L)[0]
assert o == len(d), (o, len(d)); print('klatek', n, 'zmienionych', zm)
if zm:
    k = os.path.join(T, 'kopie', 'w-u-art.gmz')
    if not os.path.exists(k): shutil.copy2(P, k)
    open(P, 'wb').write(d)
