"""przed_po.py <katalog z broniami z paczek> <wynik.png>: ta sama bron na oryginalnym ciezkim, na wersji 1 i na poprawionym podwoziu"""
import sys; sys.argv.insert(1, '../../../..'); from podglad import *; sys.argv.pop(1)
B = sys.argv[1]+'/Vehicles/w-r-'; M = '../../../../Vehicles/w-r-'; BR = [wcz(p) for p in (B+'hmg', B+'gg', B+'gun', B+'rlaunch', B+'hg', B+'rocket', M+'flame', M+'devastator')]; S = dict(W=158, H=150, AX=78, AY=100)
Z = (zest(WZ, 'r-heavyt', 'wh-r-heavtrack', 'comb', 'man'), zest('kopie/wersja1/Vehicles/', 'r-superheavy', 'wh-r-superheavy', 'comb', 'man'), nw('comb', 'man'))
write_png(sys.argv[2], upscale(np.vstack([np.hstack([rys(poj(z, 20, b), **S) for b in BR]) for z in Z]), 2))
