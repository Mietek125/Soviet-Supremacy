"""python -B czapki_paczka.py : sklada ../do-paczki-czapki/ (glowy na mape, czesci portretow, modele, OPIS.txt) dla innych modow"""
import os, re, shutil
D = os.path.dirname(os.path.abspath(__file__)); R = D+'/../../../..'; X = R+'/../../XICHTED/data_big'; W = D+'/../do-paczki-czapki'
kop = lambda a, b: (os.makedirs(os.path.dirname(b), exist_ok=True), shutil.copyfile(a, b))
def czesci(p):
    t = open(p, encoding='latin-1', newline='').read().replace('\r\n', '\n'); t = t[t.index('  TYP VLASY'):t.index('  TYP VOUSY')]
    return {m[1]: m[0] for m in re.finditer(r'    COMP ((?:kaszkiet|czapka|uszanka)\w*)\n.*?    END_OF_COMP\n', t, re.S)}
FR = {}
for s in ('male', 'female', 'ape'):
    for kat, cel in ((R, 'mod'), (X, 'xichted/data_big')):
        c = czesci(f'{kat}/{s}/cmp'); FR[s, cel] = ''.join(c.values()); print(s, cel, list(c))
        for n in c:
            pl = re.findall(r'PICFILE \d (\S+)', c[n])
            for f in pl: kop(f'{kat}/{s}/vla/{f}', f'{W}/{cel}/{s}/vla/{f}')
    open(f'{W}/xichted/dopisz-{s}.txt', 'w', encoding='latin-1', newline='').write(FR[s, 'xichted/data_big'].replace('\n', '\r\n'))
for n in ('m-4', 'm-5', 'm-6', 'm-7', 'w-7', 'w-9'):
    for e in ('gmz', 'p16'): kop(f'{R}/People/{n}head.{e}', f'{W}/mod/People/{n}head.{e}')
for n in ('czapka-z-daszkiem', 'uszanka', 'glowa-czapka-f', 'glowa-czapka-m', 'glowa-czapka-malpa', 'glowa-kaszkiet-f', 'glowa-kaszkiet-m', 'glowa-uszanka-f', 'glowa-uszanka-m', 'glowa-uszanka-malpa'): kop(f'{D}/../{n}.blend', f'{W}/blender/{n}.blend')
B = lambda s: '----- początek -----\n'+s.rstrip('\n')+'\n----- koniec -----'
T = f'''KASZKIETY, CZAPKI Z DASZKIEM I USZANKI
======================================
Nie trzeba zmieniać żadnego pliku .exe. Nie sprawdzano jeszcze w grze.
Kopia przed zmianami: male\\cmp, female\\cmp, ape\\cmp oraz podane niżej pliki z People.

1. SKOPIUJ mod\\ do folderu moda.
   Głowy na mapie (People\\...head.gmz i .p16) zastępują głowy z gry (w-9head jest nowa):
     m-5head  mężczyzna w kaszkiecie (także czapka z daszkiem)
     w-9head  kobieta w kaszkiecie (także czapka z daszkiem)
     m-6head  mężczyzna w uszance        w-7head  kobieta w uszance
     m-7head  małpa w bordowej czapce    m-4head  małpa w uszance

2. DOPISZ CZĘŚCI PORTRETÓW w sekcji "TYP VLASY", tuż przed jej END_OF_TYP.
   Jeśli mod nie ma plików cmp, najpierw skopiuj do niego całe pliki cmp z gry.
   Wiersz DRUH to numer głowy na mapie.

   male\\cmp:
{B(FR['male', 'mod'])}

   female\\cmp ("_kr" = krótkie włosy, "_dl" = długie):
{B(FR['female', 'mod'])}

   ape\\cmp:
{B(FR['ape', 'mod'])}

3. ZMIEŃ NUMERY FRYZUR, które używały zastąpionych głów (wiersz DRUH w sekcji TYP VLASY):
     male\\cmp:    rambo 4 -> 1,  satek 5 -> 3,  thorgal 6 -> 1,  noble1 7 -> 1
     female\\cmp:  vlasy17 7 -> 2
   Bez tego postacie z tymi fryzurami dostaną na mapie czapkę.

4. XICHTED (tylko gdy go używasz): skopiuj xichted\\data_big do Original War\\XICHTED
   i dopisz treść plików xichted\\dopisz-*.txt do cmp w XICHTED\\data_big, tak jak w punkcie 2.

Kolor czapki na portrecie wybiera się w XichtEd. Na mapie kolor jest stały.
Modele źródłowe (Blender 5.3) są w blender\\, do gry niepotrzebne.
'''
open(W+'/OPIS.txt', 'w', encoding='utf-8-sig', newline='\r\n').write(T)
zle = [f for d, _, fs in os.walk(W) for f in fs if re.search(rb'Users[\\/]miete', open(d+'/'+f, 'rb').read())]; print(sum(len(f) for _, _, f in os.walk(W)), 'plikow, sciezki:', zle)
