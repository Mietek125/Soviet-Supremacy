# Materialy milicji. Wczytywane z postac.py przy MIL=1.
M_DREW = mat('bron', (124, 72, 38), .55, .25); M_ST = mat('bron2', (50, 52, 56), .45, .3); M_LUFA = mat('lufa', (98, 104, 110), .35, .2); M_PAS = tk('paski', (112, 106, 66), None, .3)
if NAC == 'r':
    M_GORA = tk('gora', (120, 124, 131), None, 1.3); M_GORA2 = tk('gora_ciemna', (90, 94, 101), None, .5); M_DOL = tk('dol', (32, 32, 35), None, 1.); M_BUT = tk('buty', (40, 37, 36), None, .3, rough=.5, spec=.3)
    M_KOSZ = tk('koszula', (206, 204, 196), None, .3); M_SKORA = tk('pas_skora', (98, 60, 38), None, .3); M_GUZ = mat('guziki', (58, 60, 64), .5); M_CZAP = tk('czapka', (92, 96, 103), None, .15)
elif NAC == 'u':
    M_GORA = tk('gora', (56, 59, 58), [(38, 40, 41), (76, 79, 77)], 1.4); M_DOL = tk('dol', (108, 122, 142), [(84, 96, 114), (128, 142, 160)], 1.1); M_BUT = tk('buty', (46, 47, 48), None, .5, rough=.6)
    M_KAM = tk('kamizelka', (84, 88, 84), None, .6); M_SKORA = tk('pas_skora', (30, 31, 32), None, .3); M_OCH = tk('ochraniacz', (66, 58, 50), None, .6)
else:
    M_GORA = tk('gora', (30, 31, 30), None, .9); M_DOL = tk('dol', (24, 24, 24)); M_BUT = tk('buty', (56, 58, 56), None, .6, rough=.7)
    M_PANC = tk('pancerz', (194, 170, 128), None, .45); M_PANC2 = tk('pancerz2', (92, 75, 50), None, .4); M_SKORA = tk('pas_skora', (52, 50, 46), None, .3)
    M_DREW = mat('strzelba', (62, 66, 72), .45, .2); M_LUFA = mat('lufa2', (92, 98, 106), .4, .2); M_ST = mat('strzelba2', (38, 40, 44), .5, .2)
