"""opisy_broni.py: rodzaj obrotu (uklad klatek) i wyloty luf w ukladzie broni"""
RODZAJ = dict(qmg='Free', dlg='Free', dgun='Free', dgg='Limited', tgun='Limited', dlas='Free_gyro', dflame='Limited', rocket='Free_gyro', radmort='Free_gyro', art='Limited')
import math
def _p(x, y, z, st, o): t = math.radians(st); return (o[0]+x*math.cos(t)-z*math.sin(t), y, o[2]+x*math.sin(t)+z*math.cos(t))
_g = [(25, s*10.4+2.5*math.cos(math.radians(60*i+30)), 18+2.5*math.sin(math.radians(60*i+30))) for i in (0, 2, 4) for s in (-1, 1)]
WYLOTY = dict(qmg=[(27, -3.6, 10), (27, 3.6, 10), (27, -3.6, 6), (27, 3.6, 6)], dlg=[(33, -4, 7.6), (33, 4, 7.6)], dgun=[(40, -5.8, 9), (40, 5.8, 9)], dgg=_g, tgun=[(42, -8.4, 8.6), (42, 8.4, 8.6), (46, 0, 10.6)], dlas=[(26, -5.6, 8.6), (26, 5.6, 8.6)], dflame=[(28.4, -6, 8.6), (28.4, 6, 8.6)],
              rocket=[_p(16, -8.2, 1.7, 14, (0, 0, 11)), _p(16, 8.2, 1.7, 14, (0, 0, 11))], radmort=[_p(21, 0, 0, 48, (0, 0, 13))], art=[_p(60, 0, 0, 22, (-3, 0, 15))])
NAZWY = dict(qmg='w-x-qmg', dlg='w-x-dlg', dgun='w-x-dgun', dgg='w-x-dgg', tgun='w-x-tgun', dlas='w-x-dlas', dflame='w-x-dflame', rocket='w-x-rocket', radmort='w-x-radmort', art='w-x-art')
