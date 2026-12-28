"""python -B upadki_arkusz.py <n-p> <wyj.png> <skala> <kierunki> <prefiks...>: 12 klatek upadku; dla kazdego kierunku po wierszu na zestaw"""
import sys, os; os.environ['NACJA'], os.environ['PLEC'] = sys.argv[1][0], sys.argv[1][2]
import porownaj; from porownaj import *; porownaj.W, porownaj.H, porownaj.ax, porownaj.ay = 116, 88, 58, 58
A = [load(p+'-fal') for p in sys.argv[5:]]
write_png(sys.argv[2], upscale(np.vstack([np.hstack([cel(a, d, i, 12) for i in range(12)]) for d in map(int, sys.argv[4].split(',')) for a in A]), int(sys.argv[3])))
