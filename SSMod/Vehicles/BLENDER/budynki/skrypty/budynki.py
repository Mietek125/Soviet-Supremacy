"""Wspolny opis pieciu budynkow: numery w grze, uszkodzenia i miejsca dymu i ognia. Uzywaja go scena.py (rendery) i dodaj_do_gry.py."""
# ob = obrot modelu; ciosy = kule (x, y, z, promien) wyciete w modelu; tnij = wysokosc, powyzej ktorej prawie zniszczony budynek nie istnieje
B = {
 'wieza_syberyt': dict(nr=102, kind=48, ident='u-betapower', en='Am. lattice tower', pl='Wieża z kratownicy', h=108, ob=0, tnij=126, flek=1, arg=['3'], stara='u-siberiumpower', stara_klatka=3, stara_et=('B1',), ciecie={'B1': .3, 'B2': .78}, b3=.93, ruszt={'B1': 58, 'B2': 96},
    M2=[(14, -26, 104, 12), (-31, 2, 70, 10)], M3=[(15, -25, 100, 18), (-31, 0, 74, 15), (12, 24, 106, 18), (-28, -10, 22, 11), (30, 6, 40, 11)]),
 'hangar': dict(nr=103, kind=53, ident='u-hangar', en='Am. hangar', pl='Hangar', h=80, b3=.88, ob=60, tnij=None, flek=2, arg=[],
    M2=[(20, -4, 76, 12), (-64, 16, 70, 10)], M3=[(26, 0, 78, 20), (-66, -6, 70, 16), (-10, 8, 78, 13), (66, 20, 70, 18), (12, -34, 32, 13), (12, 34, 32, 13)]),
 'wieza_cisnien': dict(nr=104, kind=50, ident='u-watertower', en='Am. criogenic ext', pl='Wieża ciśnień', h=110, ob=-120, tnij=None, flek=1, arg=[],
    M2=[(10, -21, 102, 10), (-25, 6, 75, 9)], M3=[(6, -14, 108, 17), (-24, -9, 72, 13), (22, 12, 80, 14), (10, -26, 58, 8), (-6, 25, 70, 11)]),
 'pieciokat': dict(nr=105, kind=18, ulepsza=9, moc=10, ident='u-rockettower', en='Am. rocket tower', pl='Wieża rakietowa', h=62, ob=0, tnij=None, flek=1, arg=[], stara='u-rocketext', ciecie={'B1': .2, 'B2': .6}, b3=.94, ruszt={'B1': 40},
    dym=[(-7.3, -2.2, 60, 144)],
    M2=[(-29, -3, 60, 10), (11, 28, 54, 8)], M3=[(-23, -9, 60, 16), (8, 30, 52, 13), (18, -9, 42, 12), (-36, 9, 28, 10), (-9, -23, 25, 10)]),
 'szyby': dict(nr=106, kind=13, ident='u-glasshouse', en='Am. glass building', pl='Budynek ze szklanym dachem', h=70, ob=60, tnij=None, flek=2, arg=[],
    M2=[(-30, -17, 60, 12), (34, 12, 63, 11)], M3=[(-32, -10, 63, 19), (34, 4, 64, 17), (4, -29, 32, 11), (64, -10, 46, 14), (-10, 29, 34, 11)])}
# stara = budynek z gry, na ktorym stawia sie ulepszenie (klatki budowy); ruszt = wysokosc rusztowania; dym = (x, y, wysokosc, efekt) z rakiet, tylko podczas pracy (IFW)
# skos = prawie zniszczony: zostaje tylko to, co ponizej plaszczyzny z = z0 + kx*x + ky*y (zawalony rog)
SKOS = {'wieza_syberyt': (72, .55, .15), 'hangar': (70, -.42, .1), 'wieza_cisnien': (84, -.7, -.1), 'pieciokat': (49, .4, -.1), 'szyby': (56, .3, .15)}

SKOS.update(lab_ar=(80, .5, .1), lab_ru=(63, -.45, .1))
# moduly laboratorium: 7 klatek jak w grze (2 etapy budowy, gotowy, gotowy w trakcie pracy, uszkodzony, uszkodzony w trakcie pracy, prawie zniszczony); wzor = budynek z gry, z ktorego bierze sie obrys, fazy i koszty
ET = ('B1', 'B2', 'B3', 'M1', 'M2', 'M3'); ETL = ('B1', 'B2', 'M1', 'M1W', 'M2', 'M2W', 'M3')
B['lab_ar'] = dict(nr=107, kind=53, ident='a-chemicallab', nac='Ar', wzor=53, en='Ar. chemical lab', pl='Laboratorium chemiczne', h=84, ob=60, tnij=None, flek=2, arg=['ar'], skr='lab_chemiczny', et=ETL, ciecie={'B1': .3, 'B2': .62}, swiatlo={'ciecz': 2.4, 'ciecz2': 2.2, 'zar': 3, 'plotno': .45, 'ciemny': (255, 150, 50, 1.)},
    M2=[(-38, -14, 76, 10), (30, 18, 72, 10)], M3=[(-36, -4, 78, 17), (12, -22, 70, 13), (46, 4, 86, 15), (-8, 26, 56, 11)], praca=[(-15, 16, 118, 176)], praca2=[(-15, 16, 90, 176)])
B['lab_ru'] = dict(nr=108, kind=53, ident='r-chemicallab', nac='Ru', wzor=82, en='Ru. chemical lab', pl='Laboratorium chemiczne', h=74, ob=60, tnij=None, flek=2, arg=['ru'], skr='lab_chemiczny', et=ETL, ciecie={'B1': .24, 'B2': .56}, swiatlo={'ciecz': 2.2, 'szklo': 1.1, 'okno': 1.3},
    M2=[(38, 2, 75, 10), (-46, -22, 51, 10)], M3=[(37, 5, 77, 18), (-4, -24, 53, 12), (-50, -10, 53, 15), (-34, 8, 81, 11)], praca=[(-18.7, 21.4, 83, 176), (18.7, 21.4, 92, 176)], praca2=[(-18.7, 21.4, 83, 176), (18.7, 21.4, 79, 176)])
# rosyjska rozbudowa zaawansowana: ten sam rodzaj co amerykanska 97 (KIND 44), osobno = dodaje ja rozbudowa_ru.py, a nie dodaj_do_gry.py
B['zaaw_ru'] = dict(osobno=True, nr=109, kind=44, ident='r-advancedext', nac='Ru', wzor=76, en='Ru. advanced ext', pl='Rozbud. zaaw. tech.', h=70, ob=60, tnij=None, flek=1, arg=[], wnetrze=29, et=('B1', 'B2', 'M1', 'M2', 'M3'), ciecie={'B1': .2, 'B2': .52},
    M2=[(-17, -18, 28, 9), (12, 20, 32, 8)], M3=[(-14, -16, 32, 15), (14, 16, 32, 12), (0, 40, 26, 9), (4, -4, 58, 12), (-34, 0, 18, 7)])
SKOS['zaaw_ru'] = (44, .5, .2)
# szklany budynek jest modulem amerykanskiego laboratorium biologicznym (rodzaj 13; na razie bez badan), wzor = laboratorium syberytowe 22; w czasie pracy swieca szyby
B['szyby'].update(wzor=22, en='Am. biological lab', pl='Laboratorium biologiczne', et=ETL, ciecie={'B1': .24, 'B2': .56}, swiatlo={'szyba': .75, 'szyba_tyl': .7, 'szyba_odbicie': .8, 'okno': 1.5}, praca=[], praca2=[])
# 'hangar' to amerykanskie laboratorium chemiczne (rodzaj 53; Mietek 23.12)
B['hangar'].update(wzor=22, en='Am. chemical lab', pl='Laboratorium chemiczne', et=ETL, ciecie={'B1': .24, 'B2': .56}, swiatlo={'szklo': (150, 200, 216, .55), 'szklo_ciemne': (120, 178, 235, .85)}, praca=[], praca2=[])
# stary magazyn amerykanski: tylko nowy obrazek i miejsca dymu budynku 2 z gry (Mietek 24.12), wpisu w buildings.txt nie rusza
B['magazyn'] = dict(osobno=True, nr=2, kind=1, ident='u-warehouse', wzor=2, en='Am. warehouse', pl='Magazyn', h=80, ob=60, tnij=None, flek=2, arg=[], et=ETL, swiatlo={'szczeliny': .5},
    M2=[(24, -12, 74, 11), (-54, 20, 74, 10)], M3=[(28, 4, 76, 19), (-30, -10, 74, 18), (-54, 22, 68, 14), (54, -26, 56, 13), (0, 31, 36, 12)], praca=[], praca2=[])
SKOS['magazyn'] = (70, -.4, .1)
for n_, q_ in B.items(): q_['skos'] = SKOS[n_]; q_.setdefault('nac', 'Us'); q_.setdefault('et', ET)
