"""arkusz.py <wynik.png> <kolumny> <pliki...>: sklada zblizenia w jedna plansze"""
import sys; from ow_sprites import *
o=[]; T=np.array((104,112,80.))
for p in sys.argv[3:]:
    a=read_png(p).astype(float); al=a[...,3:]/255; o.append((a[...,:3]*al+T*(1-al)).astype(np.uint8))
n=int(sys.argv[2]); o+= [np.zeros_like(o[0])+100]*(-len(o)%n); write_png(sys.argv[1],np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]))
