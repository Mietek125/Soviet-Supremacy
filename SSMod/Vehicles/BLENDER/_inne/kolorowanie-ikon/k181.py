import numpy as np
W=dict(np.load('maski2_przed181.npz'));q=W['181'].copy()
q=np.delete(q,[19,21,24],0);q=np.vstack([q,np.zeros((3,41),q.dtype)])   # czasza nizsza o 3 wiersze
q[27:]=0
q[27,13:28]=1                 # dolny brzeg czaszy
q[28,12:17]=1;q[28,19:26]=1
q[29:32,12:15]=1              # nozka
q[31,11:16]=1
q[32,10:18]=1;q[33:35,9:20]=1 # stopa
q&=np.hypot(*(np.mgrid[:41,:41]-20))<=17.3
W['181']=q;np.savez('maski2.npz',**W)
for y in range(6,37):print('Z%2d'%y,''.join('#' if v else '.' for v in q[y]))
