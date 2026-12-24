"""python -B paczka.py : sklada ../piechota-paczka.zip dla innych modow (pliki gry, portrety, modele, instrukcja)"""
import os, zipfile, re
D = os.path.dirname(os.path.abspath(__file__)); rd = lambda p: open(D+'/'+p, encoding='latin-1', newline='').read().replace('\r\n', '\n').rstrip('\n')
UP = {'x': '5 1', 'u': '0 5', 'r': '0 2'}
def klasa(nr, nazwa, sprite, ubr, styl, reszta):
    o = ['CLASS %d' % nr, '  NAME "E(%s)C(%s)"' % (nazwa, nazwa), '  CLASS_TYPE 1', '  CLOTHES '+ubr]+['  '+x for x in styl]+['  SYMBOLS']+['    %s-%s' % (s, p) for s in sprite for p in 'mf']+['  FALL_DIRECTIONS']+['    '+k for s in sprite for k in UP[s[0]].split()]+['  ANIM_COUNT 86']+['  '+x for x in reszta]+['  COMMBUTTONPAGE 1', '  CANCRAWL 1']
    return '\n'.join('      '+x for x in o)
def atak(dzw, zas, fr, dmg, eff, an, rt=None): return ['SOUND_NAME '+dzw, 'SOUND_CYCLE 0', 'ATTACKS 1', 'ATTACK 1', '  MINMAX_RANGE '+zas, '  FREQUENCY '+fr, '  DAMAGE '+dmg, '  EFF '+eff, '  ANIM '+an]+(['  RENDER_TYPE %d' % rt] if rt else [])+['END_OF_ATTACK']
LUD = '\n'.join([
 klasa(41, 'Laser soldier', ('u-las', 'x-las', 'u-las'), 'sol', ['ARMOR_BONUS 2 5'], atak('machineGun', '1 8', '30 45', '22 16 6', '22 16 6', '1 8 2', 1)),
 klasa(42, 'Laser sniper', ('u-lsn', 'x-lsn', 'u-lsn'), 'lsn', ['SIGHT_BONUS 1 4'], atak('sniper', '2 14', '60 60', '400 48 24', '34 6 4', '1 29 1', 3)),
 klasa(43, 'Rocket rifleman', ('x-rak',)*3, 'rak', ['ARMOR_BONUS 3 10', 'SPEED_BONUS 5 -3'], atak('bazuka', '4 13', '1 140', '100 250 200', '10 25 20', '1 4 3')),
 klasa(44, 'Flamethrower', ('u-ogn', 'x-ogn', 'r-ogn'), 'ogn', ['ARMOR_BONUS 2 5'], atak('machineGun', '2 8', '40 60', '64 24 30', '40 18 15', '1 10 2', 1)),
 klasa(45, 'Civilian', ('u-cyw', 'x-cyw', 'r-cyw'), 'doc', [], ['SOUND_NAME none', 'SOUND_CYCLE 0', 'ATTACKS 0']),
 klasa(46, 'Uzbek soldier', ('r-uzb',)*3, 'sol', [], atak('machineGun', '1 8', '45 45', '15 10 3', '15 10 3', '1 1 2'))])
B = lambda s: '----- początek -----\n'+s+'\n----- koniec -----'
TXT = f'''PIECHOTA DO EK I RWR - JAK DODAĆ DO MODA
========================================
Original War 3.0.16.373. Nie trzeba zmieniać żadnego pliku .exe.
"TwójMod" to folder moda: Original War\\Mods\\TwójMod
Przed zmianami zrób kopię: Data\\GameInit\\people.txt, male\\cmp, female\\cmp.
Paczka nie była jeszcze sprawdzona w grze. Najpierw wypróbuj ją na kopii moda.

CO JEST W PACZCE
  mod\\       pliki do skopiowania do folderu moda
  xichted\\   części portretów dla programu XichtEd (tylko gdy go używasz)
  blender\\   modele źródłowe .blend (Blender 5.3), do gry niepotrzebne

  Nazwa modelu: nacja - klasa - płeć. Do każdego jest też plik "-fal" (upadek i śmierć).
    x = Xenianie, u = Amerykanie, r = Rosjanie; m = mężczyzna, f = kobieta
    las = karabin laserowy          lsn = laserowy karabin snajperski
    rak = karabin rakietowy         ogn = miotacz ognia
    cyw = cywil                     uzb = żołnierz uzbekistański
  Modele nie mają głów, bo gra dokłada głowę sama. Wyjątek: x-rak ma zamknięty hełm,
  który zakrywa głowę z gry.
  Kolor strony ustawia gra. Na obrazkach jest to czerwony.


KROK 1. SKOPIUJ PLIKI
  Zawartość folderu mod\\ wrzuć do folderu TwójMod. Niczego z gry nie zastępuje.


KROK 2. DODAJ KLASY
  Plik: TwójMod\\Data\\GameInit\\people.txt
  Wklej blok przed wierszem END_OF_CLASSES. Niepotrzebne klasy możesz pominąć.
  Jeśli numery 41-46 są zajęte, wpisz inne wolne (najwyżej 99).

{B(LUD)}

  W SYMBOLS jest sześć wierszy: AM mężczyzna i kobieta, AR, RU.
  Tutaj Xenianie stoją w miejscu Arabów. Puste miejsca zajmuje najbliższy model,
  żeby gra zawsze miała co pokazać (np. Rosjanin z laserem wygląda jak Amerykanin).
  Jeśli Xenianie są u Ciebie osobną nacją, zrób im osobne klasy: wpisz model x-
  we wszystkich sześciu wierszach, w FALL_DIRECTIONS trzy razy 5 i 1,
  a w CLOTHES "xlsn" zamiast "lsn" i "xogn" zamiast "ogn".

  Obrażenia i zasięgi to wartości początkowe, dopasuj je do swojego moda.
  Dźwięki strzału to zwykłe dźwięki z gry. Własny plik .wav włóż do
  Sound\\Effects\\People\\Weapons i wpisz jego nazwę w SOUND_NAME, bez rozszerzenia.
  Cywil nie ma ataku (ATTACKS 0). Gdyby gra źle to znosiła, daj mu atak żołnierza
  z zerami w DAMAGE i EFF.


KROK 3. DODAJ CZĘŚCI PORTRETÓW
  Snajperzy laserowi mają gogle bazukarza, miotacze ognia maskę gazową,
  a rakietowiec zamknięty hełm. Gra wybiera je sama po słowie z CLOTHES.
  Jeśli mod nie ma plików male\\cmp i female\\cmp, najpierw skopiuj do niego
  całe pliki cmp z danych gry (pakiety male i female, np. programem PakView).

  a) TwójMod\\male\\cmp: znajdź sekcję "TYP SATY" i na jej końcu,
     tuż przed jej END_OF_TYP, wklej:

{B(rd('portret/male-gra/cmp_saty.txt'))}

  b) TwójMod\\female\\cmp: w tym samym miejscu wklej:

{B(rd('portret/female-gra/cmp_saty.txt'))}

  XichtEd (tylko gdy go używasz): skopiuj xichted\\data_big do Original War\\XICHTED
  i tak samo dopisz do XICHTED\\data_big\\male\\cmp oraz female\\cmp treść plików
  xichted\\dopisz-male.txt i xichted\\dopisz-female.txt.


KROK 4. DODAJ NAZWY KLAS
  Plik: TwójMod\\Data\\GameInit\\PeopleNames.wri (i jego wersja #POL)
  Dopisz na końcu, zachowując kodowanie UTF-16:

    41 "Żołnierz z karabinem laserowym"
    42 "Snajper laserowy"
    43 "Żołnierz z karabinem rakietowym"
    44 "Miotacz ognia"
    45 "Cywil"
    46 "Żołnierz uzbekistański"


KROK 5. TWORZENIE W MISJI (SAIL)

{B("""   uc_side := 2;
   uc_nation := nation_russian;
   hc_sex := sex_male;
   hc_class := 44;
   hc_name := '';
   hc_gallery := '';
   hc_skills := [3, 0, 0, 0];
   hc_attr := [10, 10];
   un := CreateHuman;""")}
'''
KLA = [k+'-'+p for k in 'x-las x-lsn x-rak x-ogn x-cyw u-las u-lsn u-ogn u-cyw r-ogn r-cyw r-uzb'.split() for p in 'mf']
if __name__ == '__main__':
    with zipfile.ZipFile(D+'/../piechota-paczka.zip', 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for n in KLA:
            for f in ('', '-fal'):
                for e in ('fst', 'gms', 'gmz', 'p16'): z.write(f'{D}/do-gry/{n}{f}.{e}', f'mod/People/{n}{f}.{e}')
            z.write(f'{D}/../{n}.blend', f'blender/{n}.blend')
        for sx in ('male', 'female'):
            for nm, c in (('gra', f'mod/{sx}/sat/'), ('duzy', f'xichted/data_big/{sx}/sat/')):
                for f in sorted(os.listdir(f'{D}/portret/{sx}-{nm}')):
                    if f != 'cmp_saty.txt': z.write(f'{D}/portret/{sx}-{nm}/{f}', c+f)
            z.write(f'{D}/portret/{sx}-duzy/cmp_saty.txt', f'xichted/dopisz-{sx}.txt')
        for f in ('piechota_xenianie', 'piechota_am', 'piechota_ru', 'portret_klas_male', 'portret_klas_female'): z.write(f'{D}/rendery/{f}.png', f'podglad/{f}.png')
        z.writestr('CZYTAJ.txt', '\ufeff'+TXT.replace('\n', '\r\n'))
    open(D+'/../CZYTAJ.txt', 'w', encoding='utf-8-sig', newline='\r\n').write(TXT)
    z = zipfile.ZipFile(D+'/../piechota-paczka.zip'); assert z.testzip() is None; zle = [n for n in z.namelist() if re.search(rb'Users[\\/]miete|OW-knowledge|owlib', z.read(n))]; print(len(z.namelist()), 'plikow', os.path.getsize(D+'/../piechota-paczka.zip'), 'ze sciezka uzytkownika:', zle)
