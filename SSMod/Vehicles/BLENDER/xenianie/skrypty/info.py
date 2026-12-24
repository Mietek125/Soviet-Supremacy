import sys,glob
from ow_sprites import *
for p in sorted(glob.glob('wzor/Vehicles/*.gmz')):
    f=read_gmz(p); print(p[14:-4],len(f),'f0',f[0][0][:18],'f27',f[min(27,len(f)-1)][0][:18],f[0][1:3])
