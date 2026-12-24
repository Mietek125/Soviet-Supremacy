# Klasy piechoty EK / RWR: opis, flagi i materialy. Wczytywane z postac.py.
OPIS, BRON, GOLEF, RKF, NOGI, MANK, OPR = {
 'x-las': ('Xenianin z karabinem laserowym', 'laser', True, .175, 'but', 0, 0), 'x-lsn': ('Xenianin, snajper laserowy', 'snajper', False, 9, 'but', 0, 0),
 'x-rak': ('Xenianin z karabinem rakietowym', 'rakiety', False, 9, 'but', 0, 0), 'x-ogn': ('Xenianin z miotaczem ognia', 'ogien', False, 9, 'but', 0, 1), 'x-cyw': ('Xenianin, cywil', 'teczka' if not KOB else 'brak', KOB, .12, 'gole' if KOB else 'proste', not KOB, 0),
 'u-las': ('Amerykanin z karabinem laserowym', 'laser', False, 9, 'but', 0, 1), 'u-lsn': ('Amerykanin, snajper laserowy', 'snajper', False, 9, 'but', 0, 0), 'u-ogn': ('Amerykanin z miotaczem ognia', 'ogien', False, 9, 'but', 0, 0), 'u-cyw': ('Amerykanin, cywil', 'brak', KOB, .12, 'proste', 0, 0),
 'r-ogn': ('Rosjanin z miotaczem ognia', 'ogien', True, .245, 'but', 0, 0), 'r-cyw': ('Rosjanin, cywil', 'brak', False, 9, 'gole' if KOB else 'proste', 1, 0), 'r-uzb': ('Zolnierz uzbekistanski', None, True, .245, 'but', 0, 0)}[KLASA]
def gm(gora, dol, buty, fg=1.): return tk('gora', gora, None, fg), tk('dol', dol, None, 1.), tk('buty', buty, None, .5, rough=.6)
GRAN, CZAR, WAN = (30, 42, 92), (26, 27, 30), (222, 208, 166); M_KOSZ = tk('koszula', (214, 213, 206), None, .3)
if MIL:
    M_BRON, M_BRON2, M_LUFA = mat('bron', (74, 80, 94), .45, .4), mat('bron2', (34, 36, 42), .6, .2), mat('lufa', (132, 140, 150), .35, .5); M_PAS = tk('paski', (44, 42, 42), None, .3)
    M_SKORA = tk('pas_skora', (36, 34, 34), None, .3); M_KAM = tk('kamizelka', (72, 76, 74), None, .6); M_GUZ = mat('guziki', (150, 146, 130), .4, .5)
M_SWIATLO = mat('laser', (70, 130, 255), .2); _b = M_SWIATLO.node_tree.nodes['Principled BSDF']; _b.inputs['Emission Color'].default_value = (.05, .18, 1, 1); _b.inputs['Emission Strength'].default_value = 1.5
M_ZB = mat('zbiornik', (150, 48, 34) if KLASA != 'x-ogn' else (96, 100, 106), .45, .3); M_WAZ = mat('waz', (28, 28, 28), .7)
if KLASA == 'x-las': M_GORA, M_DOL, M_BUT = gm((34, 35, 38), (26, 27, 30), (48, 50, 54)); M_PANC, M_PANC2 = tk('pancerz', GRAN, None, .3, spec=.35, rough=.5), tk('pancerz2', (18, 24, 52), None, .3)
elif KLASA == 'x-lsn': M_GORA, M_DOL, M_BUT = gm(CZAR, CZAR, (44, 44, 48), 1.3)
elif KLASA == 'x-rak': M_GORA, M_DOL, M_BUT = gm((30, 32, 38), (30, 32, 38), (22, 30, 62)); M_PANC, M_PANC2 = tk('pancerz', GRAN, None, .2, spec=.4, rough=.45), tk('pancerz2', (18, 24, 52), None, .2)
elif KLASA == 'x-ogn': M_GORA, M_DOL, M_BUT = gm((28, 28, 30), (24, 24, 26), (50, 50, 52), 1.3)
elif KLASA == 'x-cyw': M_GORA, M_DOL, M_BUT = gm((176, 22, 26), (176, 22, 26), (24, 22, 22), .8)
elif KLASA == 'u-las': M_GORA, M_DOL, M_BUT = gm(WAN, WAN, (150, 140, 116), 1.5); M_PANC = tk('pancerz', (236, 226, 192), None, .4)
elif KLASA in ('u-lsn', 'u-ogn'): M_GORA, M_DOL, M_BUT = gm((92, 104, 122), (92, 104, 122), (58, 58, 60), 1.3); M_GUM = tk('gumowe', (52, 60, 72), None, .4)
elif KLASA == 'u-cyw': M_GORA, M_DOL, M_BUT = gm((176, 22, 26) if KOB else GRAN, (28, 28, 32) if KOB else GRAN, (30, 30, 34), .5)
elif KLASA == 'r-cyw': M_GORA, M_DOL, M_BUT = gm((104, 104, 106) if KOB else (104, 68, 40), (34, 62, 44) if KOB else (62, 62, 66), (44, 34, 28), 1.1); M_GORA2 = tk('gora_ciemna', (82, 82, 84) if KOB else (80, 50, 28), None, .4)
elif KLASA == 'r-uzb':
    B_ = (141, 143, 112); M_GORA, M_DOL = tk('gora_uz', B_, None, 1.2), tk('dol_uz', (130, 132, 102), None, 1.1); M_GORA2 = tk('gora_uz2', (120, 121, 94), None, .5); M_KAM = tk('kamizelka', (112, 100, 70), None, .5)
M_REK = M_GORA
