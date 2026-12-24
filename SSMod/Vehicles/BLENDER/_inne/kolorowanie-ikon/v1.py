from psd import *
P=rpsd('src.psd');F={l.name:full(P,l) for l in P.layers if l.px}
occ={}
for n,a in F.items():
    occ[n]=[i for i in range(340) if a[i%85*41:i%85*41+41,i//85*205:i//85*205+205,3].max()>0]
    print(n,occ[n])
def up(a,k):return a.repeat(k,0).repeat(k,1)
def bg(a,c=(60,60,60)):return (a[...,:3]*(a[...,3:]/255.)+np.array(c)*(1-a[...,3:]/255.)).astype(np.uint8)
def cell(a,i):return a[i%85*41:i%85*41+41,i//85*205:i//85*205+205]
import json
G='0123456789'
font={'0':'757','1':'262','2':'xx'}
D=["111101101101111","010110010010111","111001111100111","111001111001111","101101111001001","111100111001111","111100111101111","111001001001001","111101111101111","111101111001111"]
def num(i):
    o=np.zeros((41,26,3),np.uint8)
    for k,c in enumerate(str(i)):
        g=np.array(list(D[int(c)]),int).reshape(5,3).repeat(2,0).repeat(2,1);o[15:25,1+k*8:7+k*8]=g[...,None]*255
    return o
def sheet(f,arrs,ids,cols,k):
    tiles=[np.hstack([num(i)]+[bg(cell(a,i)) for a in arrs]) for i in ids]
    while len(tiles)%cols:tiles.append(np.zeros_like(tiles[0]))
    wpng(f,up(np.vstack([np.hstack(tiles[r:r+cols]) for r in range(0,len(tiles),cols)]),k))
if __name__=='__main__':
    ids=occ['new_buttons'];
    for q in range(0,len(ids),36):sheet('new%d.png'%(q//36),[F['new_buttons']],ids[q:q+36],3,2)
    sheet('old.png',[F['old_buttons']],occ['old_buttons'][::3][:48],3,2)
