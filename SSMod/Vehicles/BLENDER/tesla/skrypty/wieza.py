"""Wieza Tesli (budynek 123, r-teslapower). blender -b --factory-startup --python wieza.py -- <katalog renderow> <etap B1 B2 B3 M1 M2 M3> [plik.blend]
KIER=0,2 ogranicza kierunki, DUZY=1 robi zblizenia modelu. 1 jednostka = 1 piksel gry."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pomoc import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = os.path.abspath(a[0]); ETAP = a[1]; os.makedirs(OUT, exist_ok=True); SC = czysto()
beton = material('beton', C(102, 102, 66), .55, .22, (5., 2.2, .45), 0, .9, .5); beton2 = material('beton_ciemny', C(80, 80, 52), .5, .3, None, 0, .9, .5)
stal = material('stal_zielona', C(74, 94, 76), .5, .3, (6., 1.6, .45), .2, .5, .35); stal2 = material('stal_ciemna', C(56, 68, 56), .5, .35, None, .25, .5, .35)
jas = material('stal_jasna', C(112, 122, 110), .3, .3, (7., 1.4, .4), .45, .32, .2); miedz = material('miedz', C(136, 76, 40), .35, .4, None, .35, .4, .2); miedz2 = material('miedz_ciemna', C(80, 46, 28), .3, .4, None, .3, .5, .2)
cer = material('ceramika', C(140, 138, 116), .25, .5, None, 0, .35, .1); cie = material('ciemny', C(24, 25, 24), .4, .5); kab = material('kabel', C(40, 40, 38), .3, .6, None, 0, .5); dre = material('drewno', C(118, 92, 60), .5, .3, (6., .9, .6), 0, .9, .5)
strona = material('ow_side', C(205, 30, 26), .12, .3, None, 0, .6, .1); blask = swieci('blask', C(120, 200, 255), 1.6 if ETAP == 'M1' else .0)
NOGI = (30, 150, 270); TRAFO = (90, 210, 330)
# cokol
toczony('Cokol', [(39, 0), (39, 2.6), (37.6, 4), (27, 4)], beton2, 24, gladki=False)
toczony('Beben', [(27, 3.6), (27, 7), (25, 8.4), (24, 24), (26, 25.6), (26, 29), (23.6, 31), (0, 31)], beton, 36)
torus('Strona_beben', 24.8, 1.9, 31, strona, k=8)
for i in range(12): klocek('Zebro%02d' % i, 23.8, 26.4, -1.3, 1.3, 7, 25.6, stal2, obrot(i*30+15), .4)
for i, s in enumerate((60, 180, 300)): klocek('Wentyl%d' % i, 24.2, 26.6, -5, 5, 11, 21, stal, obrot(s), .5); [klocek('Wentyl%d_%d' % (i, k), 26.4, 27.2, -4.2, 4.2, 12+k*2.6, 13.2+k*2.6, cie, obrot(s)) for k in range(4)]
# uzwojenie pierwotne i kolumna
for i in range(4): torus('Pierw%d' % i, 19.5-i*2.6, 1.15, 33+i*1.5, (miedz, miedz2)[i % 2], k=6)
toczony('Izol_dol', [(12, 31), (12.4, 33), (9.6, 34), (12, 36), (12, 37.4), (8.6, 38.6)], cer, 24)
toczony('Kolumna', [(8.2, 37), (7.6, 83)], miedz2, 28)
for i in range(16): torus('Zwoj%02d' % i, 7.9-i*.03, 1.45, 40+i*2.7, miedz, seg=24, k=6)
toczony('Kolnierz', [(9.8, 81.5), (10.4, 83.4), (8, 84.6), (6.4, 85)], cer, 24); toczony('Szyjka', [(5.4, 84), (5.4, 91)], blask, 20)
torus('Toroid', 15.5, 5.6, 93, jas, seg=40, k=14); toczony('Toroid_talerz', [(12, 90.6), (12, 95.4), (6, 96.6), (0, 96.8)], stal, 28); torus('Strona_toroid', 21, .95, 93, strona, seg=40, k=6)
toczony('Iglica', [(2.2, 96), (1.6, 103)], jas, 12); kula('Iglica_kula', (0, 0, 105), 3.6, jas)
# trzy nogi z kratownica
for i, s in enumerate(NOGI):
    for w in (-6, 6): rura('Noga%d_%d' % (i, w > 0), [P(37, s+w, 2), P(26.5, s+w*.9, 38), P(12.5, s+w*.9, 78)], 1.5, stal)
    for k, (r, z) in enumerate(((33.4, 14), (29.8, 27), (25.8, 40), (21, 54), (16.4, 67))): rura('Noga%d_p%d' % (i, k), [P(r, s-6, z), P(r, s+6, z)], .95, stal2)
    klocek('Noga%d_stopa' % i, 33, 41, -6.6, 6.6, 0, 5, beton, obrot(s), .6); klocek('Noga%d_pas' % i, 34.6, 38, -5.6, 5.6, 5, 7.4, strona, obrot(s), .3)
torus('Obrecz_dol', 27.6, 1.0, 36, stal2, k=6); torus('Obrecz_gora', 13.6, 1.5, 78, stal, k=8); torus('Obrecz_srodek', 20.6, .95, 56, stal2, k=6)
for i, s in enumerate(NOGI): rura('Obrecz_wsp%d' % i, [P(13, s, 78), P(8.5, s, 78)], 1.1, stal2)
# transformatory
for i, s in enumerate(TRAFO):
    x, y, _ = P(33.4, s, 0); m = M.Translation((x, y, 0)) @ obrot(s)
    toczony('Trafo%d_kadz' % i, [(9, 0), (9, 1.6), (8.2, 2.4), (8.2, 7), (8.9, 7.6), (8.2, 8.2), (8.2, 17), (8.8, 17.8), (8, 19.4), (3, 20.8), (0, 21)], stal, 20, mtx=m); toczony('Trafo%d_pas' % i, [(8.6, 9.6), (8.8, 10), (8.8, 13), (8.6, 13.4)], strona, 20, mtx=m)
    for k in range(5): klocek('Trafo%d_zebro%d' % (i, k), 8, 10.4, -.8, .8, 2.6, 16.6, stal2, m @ obrot(-70+35*k), .3)
    for k, (u, v) in enumerate(((-3.6, -3.4), (-3.6, 3.4), (3.4, 0))):
        q = m @ M.Translation((u, v, 0)); toczony('Trafo%d_izol%d' % (i, k), [(1.4, 19), (2.4, 21), (1.3, 22), (2.4, 23.4), (1.3, 24.4), (2.1, 25.8), (1.1, 26.8), (1.1, 28.6), (0, 28.8)], cer, 12, mtx=q)
    p = m @ V((-3.6, 0, 28)); rura('Trafo%d_kabel' % i, [m @ V((-3.6, 3.4, 28)), m @ V((-7, 1, 36)), P(17, s, 37), P(14, s, 34)], .85, kab); rura('Trafo%d_kabel2' % i, [m @ V((-3.6, -3.4, 28)), m @ V((-6, -4, 33)), P(24, s-16, 34), P(20, s-20, 32)], .85, kab)
# rozdzielnia i rury
km = obrot(0); klocek('Szafa', 28, 37, -6.5, 6.5, 3, 18, stal2, km, .7); klocek('Szafa_dach', 27.4, 37.8, -7.2, 7.2, 18, 19.4, stal, km, .4); klocek('Szafa_drzwi', 36.8, 37.6, -5, 5, 5, 16, stal, km, .2); klocek('Szafa_zegar', 37.4, 38, -3.4, 3.4, 11.4, 14.2, blask, km)
for i, w in enumerate((118, 242)): rura('Rura%d' % i, [P(25, w, 20), P(33, w, 20), P(34, w, 14), P(34, w, 3)], 1.9, stal); torus('Rura%d_pierscien' % i, 2.2, .7, 9, jas, M.Translation(P(34, w, 0)), 12, 6)
gora = ('Toroid', 'Strona_toroid', 'Iglica', 'Szyjka', 'Kolnierz')
if ETAP == 'B1':
    usun(*gora, 'Kolumna', 'Zwoj', 'Izol', 'Pierw', 'Trafo', 'Szafa', 'Rura', 'Obrecz', 'Strona', 'Wentyl', 'Noga0_p', 'Noga1_p', 'Noga2_p', 'Noga0_0', 'Noga0_1', 'Noga1_0', 'Noga1_1', 'Noga2_0', 'Noga2_1', 'Noga1_pas', 'Beben')
    toczony('Beben_dol', [(27, 3.6), (27, 7), (25, 8.4), (24.6, 15), (20.4, 15), (20.4, 4), (0, 4)], beton, 36); gruz('Material', 12, 6, 34, (stal, dre, beton2)); [klocek('Deska%d' % i, -13, 13, -1.5, 1.5, 4+i*1.6, 5.4+i*1.6, dre, M.Translation((2-i*2, 4+i*3, 0)) @ obrot(20+i*24)) for i in range(4)]
elif ETAP == 'B2':
    usun(*gora, 'Kolumna', 'Zwoj', 'Izol', 'Pierw', 'Trafo2', 'Trafo0_izol', 'Trafo0_kabel', 'Trafo1_kabel', 'Szafa', 'Rura', 'Obrecz_gora', 'Obrecz_sr', 'Obrecz_wsp', 'Noga0_p3', 'Noga0_p4', 'Noga1_p3', 'Noga1_p4', 'Noga2_p2', 'Noga2_p3', 'Noga2_p4', 'Noga0_0', 'Noga0_1', 'Noga1_0', 'Noga1_1', 'Noga2_0', 'Noga2_1', 'Strona_beben')
    for i, s in enumerate(NOGI):
        for w in (-6, 6): rura('Noga%d_k%d' % (i, w > 0), [P(37, s+w, 2), P(31, s+w*.95, 24), P((25, 24, 29)[i], s+w*.9, (43, 45, 30)[i])], 1.5, stal)
    gruz('Material', 6, 8, 20, (stal, dre)); pochyl(('Material',), (0, 0, 0), (0, 0, 0), (0, 0, 31))
elif ETAP == 'B3':
    usun(*gora, 'Trafo0_kabel', 'Trafo2_kabel', 'Zwoj09', 'Zwoj1', 'Szafa_zegar', 'Obrecz_wsp1'); toczony('Trzon_gora', [(3, 82), (3, 88), (0, 88)], stal2, 12)
elif ETAP == 'M2':
    osmal(.47, .2); usun('Trafo0_kabel', 'Zwoj06', 'Zwoj11', 'Wentyl1', 'Noga1_p3', 'Pierw2', 'Rura1', 'Strona_toroid', 'Iglica_kula'); pochyl(('Toroid', 'Iglica'), (11, -13, 0), (0, 0, 88), (2, -1, -1)); pochyl(('Trafo0',), (6, 9, 0), P(33, 90, 0)); gruz('Gruz', 8, 27, 42, (stal2, beton2, cie))
elif ETAP == 'M3':
    osmal(.53, .14); usun('Strona_toroid', 'Szyjka', 'Kolnierz', 'Trafo0_kabel', 'Trafo1_kabel', 'Trafo2_kabel', 'Trafo0_izol', 'Trafo2_izol1', 'Iglica', 'Wentyl', 'Pierw1', 'Pierw3', 'Obrecz_gora', 'Obrecz_sr', 'Obrecz_wsp', 'Rura', 'Zwoj1', 'Zwoj04', 'Zwoj07', 'Zwoj09', 'Kolumna', 'Noga1_p3', 'Noga1_p4', 'Noga1_1', 'Noga2_p2', 'Noga0_p4', 'Strona_beben', 'Beben', 'Zebro01', 'Zebro06', 'Szafa_dach', 'Szafa_drzwi')
    toczony('Beben_wrak', [(27, 3.6), (27, 7), (25, 8.4), (24, 24), (25.4, 25.6)], beton, 30, 20, 320, 2.2); toczony('Beben_dno', [(20, 14), (0, 17)], cie, 24); [toczony('Strona_wrak%d' % i, [(24, 24.6), (26.4, 25.4), (26, 27.4), (23.6, 27)], strona, 10, *q) for i, q in enumerate(((40, 110), (190, 250)))]
    toczony('Kolumna_wrak', [(8.2, 12), (7.9, 62), (6, 64), (3, 58)], miedz2, 20); pochyl(('Kolumna', 'Zwoj', 'Izol', 'Pierw'), (-8, 14, 0), (0, 0, 31), (0, 0, -5)); pochyl(('Noga0_0', 'Noga0_1', 'Noga0_p'), (0, 12, 8), P(37, 30, 2)); pochyl(('Noga2_0', 'Noga2_1', 'Noga2_p'), (17, 6, 0), P(37, 270, 2)); pochyl(('Toroid',), (58, 20, 0), (0, 0, 93), (22, -27, -78)); pochyl(('Trafo0',), (28, 12, 0), P(33, 90, 0), (0, 0, -1)); pochyl(('Szafa',), (0, 22, 10), (33, 0, 3)); gruz('Gruz', 20, 8, 42, (stal2, beton2, beton, cie, stal))
cam = kamera(SC); swiatlo(SC, float(os.environ.get('MOC', 3.3)), .12, .035); SC.eevee.taa_render_samples = 16; SC.render.filter_size = .5; root = wieszak()
if len(a) > 2: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a[2]))
if os.environ.get('DUZY'): zblizenie(OUT, cam, 48, 130); sys.exit()
def ustaw(d): root.rotation_euler.z = math.radians(-60*d)
przebiegi(OUT, ETAP, [('p%02d' % int(d), int(d)) for d in os.environ.get('KIER', '0,1,2,3,4,5').split(',')], ustaw)
