"""Os Z punktu wystrzalu we wszystkich klatkach Vehicles/w-a-atg.gmz (arabskie HG, bron 85) = 100, zeby strzal rysowal sie nad modelem.
Suma wylot + pojazd + luk musi byc ponizej 256 (bufor Z porownuje jeden bajt)."""
import os, struct, shutil
T = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(T, '..', '..', '..', '..', 'Vehicles', 'w-a-atg.gmz'); NOWA = 100
d = bytearray(open(P, 'rb').read()); o = 6+struct.unpack_from('<H', d, 4)[0]; n = struct.unpack_from('<H', d, o+1)[0]; o += 3; zm = 0
for _ in range(n):
    L = struct.unpack_from('<H', d, o)[0]; assert L >= 10
    if struct.unpack_from('<h', d, o+10)[0] != NOWA: struct.pack_into('<h', d, o+10, NOWA); zm += 1
    o += 10+L+struct.unpack_from('<I', d, o+6+L)[0]
assert o == len(d), (o, len(d)); print('klatek', n, 'zmienionych', zm)
if zm:
    k = os.path.join(T, 'kopie', 'w-a-atg.gmz')
    if not os.path.exists(k): shutil.copy2(P, k)
    open(P, 'wb').write(d)
