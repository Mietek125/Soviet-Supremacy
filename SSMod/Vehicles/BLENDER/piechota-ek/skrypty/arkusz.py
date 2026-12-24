"""python -B arkusz.py : rendery/milicja_modele.png (3D, z rendery/<n>-mil_widoki.png); arkusz z plikow gry robi arkusz_glowa.py"""
from ow_sprites import *
V = ('r-m', 'r-f', 'u-m', 'u-f', 'a-m', 'a-f'); D = 'rendery/'
A = [read_png(D+v+'-mil_widoki.png')[:, :, :3] for v in V]
write_png(D+'milicja_modele.png', np.vstack([np.hstack([a[:, c*480:(c+1)*480][::2, ::2] for a in A]) for c in (1, 3)]))
