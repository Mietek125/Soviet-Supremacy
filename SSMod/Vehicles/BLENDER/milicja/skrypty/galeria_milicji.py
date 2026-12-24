"""python -B galeria_milicji.py [zapisz] : Gallery/SSMilicja.xgl, 16 twarzy rosyjskiej milicji w kaszkietach (1-8 mezczyzni, 9-16 kobiety), zlozonych z czesci portretow z ru.xgl.
Bez argumentu tylko podglad rendery/galeria_milicji.png. Uzywa jej PrepareMilitia w Libraries/Soviet_Functions.src."""
import sys, os, re; HE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HE+'/../../_inne/portret-oficera'); from xr import *
R = HE+'/../../../..'; CZ = '67605C'      # kolor czapki BBGGRR, ten sam szary co na mapie i na kurtce modelu
src = open(R+'/Gallery/ru.xgl', encoding='latin-1', newline='').read().replace('\r', ''); BL = re.findall(r'  PORTRET\n.*?  END_OF_PORTRET\n', src, re.S)
typ = lambda b, t: re.search(r'      TYP %s\n.*?      END_OF_TYP\n' % t, b, re.S)[0]
bar = lambda s: re.search(r'BARVY (.*)', s)[1].split(); comp = lambda s: re.search(r'COMP (.*)', s)[1].strip()
def ustaw(s, i, k): b = bar(s); b[2*i:2*i+2] = k; return re.sub(r'BARVY .*', lambda m: 'BARVY '+' '.join(b), s)
out = []; opis = []
for sx in ('male', 'female'):
    B = [b for b in BL if 'PAK %s\n' % sx in b]; n = len(B); krok = 3 if n > 8 else 1
    for i in range(8):
        b = B[(i*krok+1) % n]; sk = bar(typ(b, 'OBLICEJE'))[:2]; nb = re.sub(r'    VOICE .*\n', '', b)
        for j, t in enumerate(('OCI', 'NOSY', 'PUSY', 'OBOCI')):      # rysy z innych portretow, skora z tego
            z = typ(B[(i*krok+4+3*j) % n], t); z = ustaw(z, 0, sk)
            if t == 'OBOCI': z = ustaw(z, 1, bar(typ(b, 'OBOCI'))[2:4])
            if t == 'PUSY': z = ustaw(z, 1, sk)
            nb = nb.replace(typ(nb, t), z)
        v = typ(nb, 'VLASY'); nv = ustaw(re.sub(r'POSUN .*', 'POSUN 0 0', re.sub(r'ROZESUN .*', 'ROZESUN 0 0', re.sub(r'COMP .*', 'COMP kaszkiet', v))), 1, [CZ, '85']); nb = nb.replace(v, nv)
        for x, y in (('SATY', 'Rusol'), ('BRYLE', 'zadne')):      # mundur rosyjski, bez ciemnych okularow
            if x == 'SATY' or comp(typ(nb, x)).startswith('bl'): nb = nb.replace(typ(nb, x), next(typ(q, x) for q in B if comp(typ(q, x)) == y))
        nb = re.sub(r'NAZEV .*', 'NAZEV Milicja%d' % (len(out)+1), nb); out.append(nb); opis.append([comp(typ(nb, t)) for t in ('OBLICEJE', 'VOUSY', 'SATY', 'BRYLE')])
t = 'GALLERY\n'+''.join(out)+src[src.rindex('  END_OF_PORTRET\n')+len('  END_OF_PORTRET\n'):]; P = (R+'/Gallery/SSMilicja.xgl') if 'zapisz' in sys.argv else os.environ['TMPDIR']+'/SSMilicja.xgl'
open(P, 'w', encoding='latin-1', newline='').write(t.replace('\n', '\r\n')); G = gallery(P); assert len(G) == 16 and [q['pak'] for q in G] == ['male']*8+['female']*8
K = {x: Pak(R+'/'+x) for x in ('male', 'female')}; png(HE+'/rendery/galeria_milicji.png', sheet([render(K[q['pak']], q) for q in G], 8, 1)); print(P, repr(t[-40:])); [print(i+1, o) for i, o in enumerate(opis)]
