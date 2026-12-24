import sys; from ow_sprites import *
z = np.load(sys.argv[1]); write_png(sys.argv[2]+'_widoki.png', z['w']); write_png(sys.argv[2]+'_pozy.png', z['a'])
