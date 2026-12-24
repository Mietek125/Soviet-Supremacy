from v1 import *
import sys
G=sys.argv[1];R=rpng(G+'/Rus/buttons.png');B=R.copy();z=np.load('rus_213.npz')
for k in z.files:cell(B,int(k))[:]=z[k]
wpng('j_Rus.png',B);assert (rpng('j_Rus.png')==B).all();print('Q duze zmienione',[i for i in range(340) if (cell(R,i)!=cell(B,i)).any()])
s=rpng('rus_male.png');o=rpng(G+'/Rus/Buttons_Small.png');print('Q male zmienione',[i for i in range(250) if (s[i*28:i*28+28]!=o[i*28:i*28+28]).any()])
