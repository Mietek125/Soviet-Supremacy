# Bron milicji: dlugi karabin z drewnianym lozem (RU, AM) albo krotka strzelba (AR). Chwyt w (0,0,0), lufa w -Y.
def rurka(name, y0, y1, z, r, mt): return mk(name, *grid(tube([V((0, y0, z)), V((0, y1, z))], [(r, r)]*2, 10, up=V((0, 0, 1))), True, True), mt, wr)
if NAC != 'a':
    WYL = .74
    kb('karabin_kolba', .170, .012, .230, .036, .088, M_DREW, 9, .010); kb('karabin_szyjka', .035, .024, .110, .034, .050, M_DREW, 14, .008); kb('karabin_stopka', .288, -.007, .012, .036, .098, M_ST, 9)
    kb('karabin_loze', -.225, .040, .440, .042, .052, M_DREW, 0, .010); kb('karabin_komora', -.085, .078, .220, .032, .030, M_ST); kb('karabin_nakladka', -.350, .078, .190, .034, .026, M_DREW, 0, .008)
    kb('karabin_magazynek', -.130, .002, .090, .028, .036, M_ST); kb('karabin_oslona_spustu', -.035, -.010, .060, .012, .014, M_ST); kb('karabin_zamek', -.060, .086, .030, .062, .012, M_LUFA)
    kb('karabin_okucie', -.440, .054, .024, .046, .070, M_ST); rurka('karabin_rura', -.43, -.71, .056, .0125, M_LUFA); rurka('karabin_wycior', -.43, -.60, .034, .009, M_LUFA); kb('karabin_muszka', -.690, .080, .016, .012, .040, M_ST); kb('karabin_celownik', -.200, .098, .030, .018, .014, M_ST)
    mk('karabin_hamulec', *grid(tube([V((0, -.69, .056)), V((0, -.70, .056)), V((0, -WYL, .056))], [(.013, .013), (.017, .017), (.017, .017)], 10, up=V((0, 0, 1))), True, True), M_LUFA, wr)
    pk = [V((.012*sin(pi*i/14), .235-.655*i/14, -.022+.052*i/14-.105*sin(pi*i/14))) for i in range(15)]; mk('karabin_pas', *grid([[p+V((-.011, 0, 0)), p+V((.011, 0, 0)), p+V((.011, 0, .006)), p+V((-.011, 0, .006))] for p in pk], True, True), M_PAS, wr)
else:
    WYL = .47
    kb('karabin_komora', -.085, .044, .270, .050, .074, M_DREW, 0, .010); kb('karabin_szyna', -.130, .090, .300, .026, .014, M_ST); kb('karabin_celownik', -.030, .106, .060, .026, .024, M_ST); kb('karabin_chwyt', .012, -.022, .036, .030, .092, M_ST, 18, .008)
    kb('karabin_kolba', .125, .026, .170, .036, .056, M_DREW, 8, .008); kb('karabin_stopka', .212, .012, .020, .040, .104, M_ST, 8); kb('karabin_bok', -.090, .046, .150, .058, .028, M_LUFA)
    rurka('karabin_rura', -.21, -.44, .064, .019, M_LUFA); rurka('karabin_tuba', -.21, -.425, .024, .018, M_ST); kb('karabin_pompa', -.300, .024, .130, .054, .050, M_DREW, 0, .010)
    for i in range(3): kb('karabin_zebro%d' % i, -.262-.038*i, .024, .010, .060, .056, M_ST)
    kb('karabin_klamra', -.405, .045, .022, .046, .076, M_ST); kb('karabin_muszka', -.430, .092, .014, .012, .020, M_ST)
    mk('karabin_hamulec', *grid(tube([V((0, -.43, .064)), V((0, -.435, .064)), V((0, -WYL, .064))], [(.019, .019), (.025, .025), (.025, .025)], 10, up=V((0, 0, 1))), True, True), M_ST, wr)
