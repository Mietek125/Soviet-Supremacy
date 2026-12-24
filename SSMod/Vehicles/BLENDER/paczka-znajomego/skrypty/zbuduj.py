"""python -B zbuduj.py <katalog z plikami wyciagnietymi z paczek gry>: sklada osobny mod Mods/PaczkaXenianie z gotowych czesci (pojazdy, bronie, laser, piechota, milicja, glowy, portrety, budynki cywilne). Niczego nie zmienia w SSMod."""
import sys, os, re, shutil, glob, struct
T = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(T+'/../..'); SS = os.path.abspath(B+'/../..'); MODS = os.path.dirname(SS); G = os.path.abspath(sys.argv[1]); M = MODS+'/PaczkaXenianie'
sys.path[:0] = [B+'/xenianie/skrypty', B+'/piechota-ek/skrypty']; import numpy as np
from ow_sprites import *; import paczka as PI
L1 = dict(encoding='latin1', newline=''); czyt = lambda p: open(p, **L1).read().replace('\r\n', '\n')
def pisz(p, t, enc='latin1'): os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding=enc, newline='').write(t.replace('\n', '\r\n'))
def kop(a, b): os.makedirs(os.path.dirname(b), exist_ok=True); shutil.copy2(a, b)
if os.path.isdir(M): assert os.path.exists(M+'/zbudowane_skryptem.txt'); [shutil.rmtree(M+'/'+x) for x in os.listdir(M) if os.path.isdir(M+'/'+x) and x != 'Missions']
os.makedirs(M, exist_ok=True); open(M+'/zbudowane_skryptem.txt', 'w').write('Folder sklada skrypt, zmiany reczne zostana nadpisane.\n')
CZ = {}      # fragmenty do instrukcji: nazwa -> tekst
# --- pojazdy i bronie
for v in ('Vehicles', 'Vehicles_small'): shutil.copytree(B+'/xenianie/gra/'+v, M+'/'+v, dirs_exist_ok=True)
w = czyt(B+'/xenianie/gra/wpisy_vehicles.txt'); kawalki = re.split(r'\{--- (?:WHEELS_AND_TRACKS|CHASSIS|WEAPONS) ---\}\n', w)[1:]
kawalki[2] = re.sub(r' *\{CUSTOMLASER[^\n]*', '        CUSTOMLASER 5', kawalki[2])
v = czyt(G+'/Data/GameInit/vehicles.txt'); podw = sorted({int(x) for x in re.findall(r'CHASSIS_TYPE +(\d+)', v+kawalki[1])})
kawalki[2] = re.sub(r' *\{tylko na budynki[^\n]*', '        DENY_CHASSIS '+' '.join(map(str, podw)), kawalki[2])
for k, kon, nz in zip(kawalki, ('WHEELS_AND_TRACKS', 'CHASSIS', 'WEAPONS'), ('kola', 'podwozia', 'bronie')):
    k = k.strip('\n')+'\n'; assert '{' not in k, k[-300:]; CZ[nz] = k; i = v.index(re.search(r'(?m)^ *END_OF_%s\b' % kon, v)[0]+'\n'); v = v[:i]+k+v[i:]
pisz(M+'/Data/GameInit/vehicles.txt', v)
# --- granatowy laser: przebarwiony z lasera nr 3 z gry
def laser(a, b):
    d = bytearray(open(a, 'rb').read()); n = struct.unpack_from('<H', d, 7)[0]; p = 9
    for _ in range(n):
        ln, = struct.unpack_from('<H', d, p); assert ln == 4 or ln == 12, ln; w_, h, sz = struct.unpack_from('<HHI', d, p+6); q = p+14; e = q+sz; sumy = 0
        while q < e:
            if d[q] < 128: sumy += d[q]; q += 1; continue
            c, = struct.unpack_from('<H', d, q+1); r, g, bl = (c >> 11)*8, (c >> 5 & 63)*4, (c & 31)*8; s = max(r, g, bl)/248; j = min(r, g, bl)/248
            r, g, bl = 40*s+190*j**2, 60*s+190*j**2, 120*s+135*min(1, s*1.1); struct.pack_into('<H', d, q+1, int(min(r, 255))//8 << 11 | int(min(g, 255))//4 << 5 | int(min(bl, 255))//8); q += 3; sumy += 1
        assert q == e and sumy == w_*h, (sumy, w_, h); p = e
    assert p == len(d); os.makedirs(os.path.dirname(b), exist_ok=True); open(b, 'wb').write(d)
for e in ('Efects', 'Efects_small'):
    for x in ('lasseg_', 'lasseg_end_'): laser('%s/%s/lasers/%s3.gma' % (G, e, x), '%s/%s/lasers/%s5.gma' % (M, e, x))
# --- piechota, milicja, glowy
for n in PI.KLA:
    for f in ('', '-fal'):
        for e in ('fst', 'gms', 'gmz', 'p16'): kop('%s/piechota-ek/skrypty/do-gry/%s%s.%s' % (B, n, f, e), '%s/People/%s%s.%s' % (M, n, f, e))
for f in glob.glob(SS+'/People/?-?-mil*.*'): kop(f, M+'/People/'+os.path.basename(f))
GL = ('m-4', 'm-5', 'm-6', 'm-7', 'w-7', 'w-9')
for g in GL:
    for e in ('gmz', 'p16'): kop('%s/People/%shead.%s' % (SS, g, e), '%s/People/%shead.%s' % (M, g, e))
kop(SS+'/Gallery/SSMilicja.xgl', M+'/Gallery/SSMilicja.xgl')
CZ['klasy'] = PI.LUD+'\n'
s = czyt(SS+'/Data/GameInit/people.txt'); mil = re.search(r'(?m)^ *CLASS 33 *\n(?:(?! *CLASS \d| *END_OF_CLASSES).*\n)*', s)[0]; mil = re.sub(r'SOUND_NAME \S+', 'SOUND_NAME machineGun', mil); CZ['milicja'] = mil
p = czyt(G+'/Data/GameInit/people.txt'); i = re.search(r'(?m)^ *END_OF_CLASSES', p).start(); pisz(M+'/Data/GameInit/people.txt', p[:i]+mil+CZ['klasy']+p[i:])
# --- nazwy
NP = {40: ('Xenian light trike', 'Lekki trójkołowiec Xenian'), 41: ('Xenian medium hovercraft', 'Średni poduszkowiec Xenian'), 42: ('Xenian light morphling', 'Lekki morfling Xenian'), 43: ('Xenian half-track', 'Pojazd półgąsienicowy Xenian'), 44: ('Xenian heavy tracked', 'Ciężki pojazd gąsienicowy Xenian')}
NB = {180: ('Quad machine gun', 'Poczwórny karabin maszynowy'), 181: ('Double light gun', 'Podwójne lekkie działo'), 182: ('Double gun', 'Podwójne działo'), 183: ('Double Gatling gun', 'Podwójny karabin Gatlinga'), 184: ('Triple heavy gun', 'Trójlufowe ciężkie działo'), 185: ('Double laser', 'Podwójny laser'), 186: ('Double flamethrower', 'Podwójny miotacz ognia'), 187: ('Rocket launcher', 'Wyrzutnia rakiet'), 188: ('Radioactive mortar', 'Moździerz radioaktywny'), 189: ('Artillery gun', 'Działo artyleryjskie')}
NL = {33: ('Militia', 'Milicjant'), 41: ('Laser soldier', 'Żołnierz z karabinem laserowym'), 42: ('Laser sniper', 'Snajper laserowy'), 43: ('Rocket rifleman', 'Żołnierz z karabinem rakietowym'), 44: ('Flamethrower', 'Miotacz ognia'), 45: ('Civilian', 'Cywil'), 46: ('Uzbek soldier', 'Żołnierz uzbekistański')}
for j, d in enumerate(('', '#POL/')):
    a = ''.join('Chassis %d "%s"\n' % (k, x[j]) for k, x in NP.items())+''.join('Weapon %d "%s"\n' % (k, x[j]) for k, x in NB.items()); b = ''.join('%d "%s"\n' % (k, x[j]) for k, x in NL.items()); CZ['nazwy_poj'+str(j)], CZ['nazwy_ludzi'+str(j)] = a, b
    for f, x in (('VehicleNames.wri', a), ('PeopleNames.wri', b)): t = open('%s/Data/GameInit/%s%s' % (G, d, f), 'rb').read().decode('utf-16').replace('\r\n', '\n').rstrip('\n \0')+'\n'+x; q = '%s/Data/GameInit/%s%s' % (M, d, f); os.makedirs(os.path.dirname(q), exist_ok=True); open(q, 'wb').write(b'\xff\xfe'+t.replace('\n', '\r\n').encode('utf-16-le'))
# --- portrety: czesci i cmp zlozone z oryginalow gry
VL = dict(male=('kaszkiet', 'czapka', 'uszanka'), female=('kaszkiet', 'kaszkiet_kr', 'kaszkiet_dl', 'czapka', 'czapka_kr', 'czapka_dl', 'uszanka'), ape=('czapka', 'uszanka')); DR = dict(male=dict(satek=3, rambo=1, thorgal=1, noble1=1), female=dict(vlasy17=2), ape={})
def koniec(c, typ): a = re.search(r'(?m)^ *TYP %s\b' % typ, c).start(); return a+re.search(r'(?m)^ *END_OF_TYP', c[a:]).start()
def komp(t): t = t.strip('\n'); t = t if re.match(r' *COMP ', t) else '    COMP '+t; return t+('' if re.search(r'END_OF_COMP\s*$', t) else '\n    END_OF_COMP')+'\n'
for s, cz_ in VL.items():
    ma = czyt(SS+'/%s/cmp' % s); c = czyt(G+'/%s/cmp' % s); dod = ''
    for n in cz_:
        x = re.search(r'(?m)^ *COMP %s *\n(?:.*\n)*? *END_OF_COMP *\n' % n, ma)[0]; dod += x      # aktualne DRUH i REF z moda
        for f in glob.glob('%s/%s/vla/%s_s0?' % (SS, s, n)): kop(f, '%s/%s/vla/%s' % (M, s, os.path.basename(f)))
        assert all(os.path.exists('%s/%s/vla/%s' % (M, s, pf)) for pf in re.findall(r'PICFILE \d (\S+)', x)), n
    CZ['vlasy_'+s] = dod; i = koniec(c, 'VLASY'); c = c[:i]+dod+c[i:]
    for n, nr in DR[s].items(): c, k = re.subn(r'(?m)^( *COMP %s *\n(?:(?! *END_OF_COMP).*\n)*? *DRUH )\d+' % n, r'\g<1>%d' % nr, c); assert k == 1, (s, n, k)
    if s != 'ape':
        x = czyt('%s/piechota-ek/skrypty/portret/%s-gra/cmp_saty.txt' % (B, s)).strip('\n')+'\n'; CZ['saty_'+s] = x; i = koniec(c, 'SATY'); c = c[:i]+x+c[i:]
        for f in glob.glob('%s/piechota-ek/skrypty/portret/%s-gra/*_s0?' % (B, s)): kop(f, '%s/%s/sat/%s' % (M, s, os.path.basename(f)))
        assert all(os.path.exists('%s/%s/sat/%s' % (M, s, pf)) for pf in re.findall(r'PICFILE \d (\S+)', x))
    pisz(M+'/%s/cmp' % s, c)
# --- budynki cywilne
C = MODS+'/BudynkiCywilne'
for g in ('Buildings', 'Buildings_small', 'GroundBI'): shutil.copytree(C+'/'+g, M+'/'+g, dirs_exist_ok=True)
for f in ('buildings_anim_cfg.txt', 'buildings_small_anim_cfg.txt', 'GameInit/buildings.txt', 'GameInit/buildings_anim.bin', 'GameInit/buildings_small_anim.bin'): kop(C+'/Data/'+f, M+'/Data/'+f)
CZ['budynki'] = ''.join(re.search(r'(?m)^[ \t]*BUILDING +%d *\n(?:(?![ \t]*BUILDING +\d|[ \t]*END_OF_BUILDINGS).*\n)*' % n, czyt(C+'/Data/GameInit/buildings.txt'))[0] for n in (97, 98))
# --- obrazki czesci (dla modow z fabryka w stylu RHM)
from podglad import *; import opisy_broni as OB
pam.clear(); sys.modules['podglad'].N = M+'/Vehicles/'
def obraz(W, S, plik_):
    a = rys(W, W=260, H=230, AX=130, AY=130).astype(float); tlo = a[0, 0]; m = np.abs(a[..., :3]-tlo[:3]).sum(-1) > 0; ys, xs = m.nonzero(); a = np.dstack([a[..., :3], m*255.])[ys.min():ys.max()+1, xs.min():xs.max()+1]; h, w_ = a.shape[:2]; o = np.zeros((S[1], S[0], 4)); sk = max(1, h/(S[1]-6), w_/(S[0]-6))
    H, W2 = int(h/sk), int(w_/sk); yy = np.linspace(0, h, H+1); xx = np.linspace(0, w_, W2+1); k = np.zeros((H, W2, 4)); a[..., :3] *= a[..., 3:]/255
    for y in range(H):
        for x in range(W2): f = a[int(yy[y]):max(int(yy[y])+1, int(np.ceil(yy[y+1]))), int(xx[x]):max(int(xx[x])+1, int(np.ceil(xx[x+1])))].reshape(-1, 4).mean(0); k[y, x] = f; k[y, x, :3] = f[:3]/max(f[3]/255, .01)
    y, x = (S[1]-H)//2, (S[0]-W2)//2; o[y:y+H, x:x+W2] = k; os.makedirs(os.path.dirname(plik_), exist_ok=True); write_png(plik_, o.clip(0, 255).astype(np.uint8))
V_ = M+'/Interface/SGUI/vehComponents/'
for i, q in enumerate(KOLA): z = poj(q, 12, 'comb', 'man'); obraz([x for j, x in enumerate(z) if j <= len(KOLA[q])], (136, 103), V_+'chassis/%d.png' % (40+i))
for i, q in enumerate(OB.NAZWY.values()): obraz([(*sys.modules['podglad'].w(q), 12, (0, 0, 0))], (113, 86), V_+'weapons/%d.png' % (180+i))
open(MODS+'/PaczkaXenianie.ini', 'w', newline='\r\n').write('[Main]\nMod=Paczka Xenianie (EK, RWR)\nMod_Ver=0.1\nReq_Ver=3.0.16.373\nMulti_Name=\n')
import json; json.dump(CZ, open(T+'/fragmenty.json', 'w', encoding='utf8'), ensure_ascii=False)
print({k: len(x.splitlines()) for k, x in CZ.items()}); print(sum(len(f) for _, _, f in os.walk(M)), 'plikow')
