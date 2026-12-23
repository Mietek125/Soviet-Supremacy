"""Arkusz porownawczy: oryginalne bronie na wiezyczkach i podwoziach USA"""
from ow_sprites import *
def kl(p,i,kol=(190,30,30)):
    f=read_gmz(p+'.gmz'); i%=len(f); return f[i][0],rgba(f[i],read_p16(p+'.p16',{0:kol})),len(f)
