"""fazy.py <katalog z Vehicles*> <wynik.png>: trzy fazy jazdy (kolumny) w kilku kierunkach i na pochylosci, ostatnia kolumna to poprzednia wersja"""
import sys; from podglad import *
T=sys.argv[1]; S=dict(W=170,H=150,AX=85,AY=82); nw=zest(T+'/Vehicles/','r-minesweep','wh-r-minesweepl','n-trawl-r-minesweep',k2='wh-r-minesweepr'); st=zest('kopie/wersja2/Vehicles/','r-minesweep','wh-r-minesweep','n-trawl-r-minesweep')
write_png(sys.argv[2],upscale(np.vstack([np.hstack([rys(poj(nw,n,f),**S) for f in range(3)]+[rys(poj(st,n),**S)]) for n in (6,10,14,20,33,1,57,40)]),2))
