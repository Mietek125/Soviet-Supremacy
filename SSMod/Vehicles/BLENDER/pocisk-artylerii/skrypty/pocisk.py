"""Pocisk amerykanskiej artylerii: 72 klatki co 5 stopni. Klatka i = nos pod katem i*5 na EKRANIE (0 = gora, dalej zgodnie z zegarem),
bo TStrela.update liczy kat z ruchu po ekranie razem z lukiem lotu. Uruchamianie: bash uruchom.sh pocisk.py"""
import sys, os; T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T)
from scena import *
SC = czysto(); OUT = os.path.join(T, 'rendery')
OLIWKA = material('korpus', C(112, 116, 66), .28, .45, metal=.15, szorst=.5, wyp=.3); ZOLTY = material('pas', C(214, 170, 48), .2, .5, szorst=.55)
MIEDZ = material('miedz', C(190, 104, 52), .2, .6, metal=.35, szorst=.4); STAL = material('stal', C(170, 174, 180), .2, .6, metal=.4, szorst=.35); CIEMNY = material('dno', C(52, 52, 46), .2, .6)
root = bpy.data.objects.new('Pocisk', None); SC.collection.objects.link(root)
def toczony(n, prof, mat, k=24):      # bryla obrotowa wzdluz osi Y (nos w +Y); prof = [(y, r)]
    v = [(r*math.cos(2*math.pi*i/k), y, r*math.sin(2*math.pi*i/k)) for y, r in prof for i in range(k)]; m = len(prof)
    f = [(a*k+i, (a+1)*k+i, (a+1)*k+(i+1) % k, a*k+(i+1) % k) for a in range(m-1) for i in range(k)]+[tuple(range(k)), tuple(range((m-1)*k, m*k))[::-1]]
    o = siatka(n, v, f, mat); o.parent = root
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    return o
toczony('dno', [(-11.5, 2.7), (-11.2, 2.9), (-10.4, 3.1)], CIEMNY)
toczony('tyl', [(-10.4, 3.1), (-8.2, 3.6)], OLIWKA)
toczony('pierscien', [(-8.2, 3.6), (-8.1, 4.05), (-6.5, 4.05), (-6.4, 3.6)], MIEDZ)
toczony('korpus', [(-6.4, 3.6), (1.6, 3.6)], OLIWKA)
toczony('pas', [(1.6, 3.65), (3.3, 3.58)], ZOLTY)
toczony('ostroluk', [(3.3, 3.5), (5, 3.2), (6.6, 2.75), (8, 2.2)], OLIWKA)
toczony('zapalnik', [(8, 2.3), (8.7, 2.15), (10.3, 1.45), (11.5, .7)], STAL)
kamera(SC); swiatlo(SC); SC.eevee.taa_render_samples = 16; SC.render.filter_size = .5
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(T, '../../../../Vehicles/BLENDER/pocisk-artylerii/pocisk_artylerii.blend'))
KY = math.sin(ELEV)
for i in range(72):
    a = math.radians(i*5); root.rotation_euler.z = -math.atan2(math.sin(a), math.cos(a)/KY)
    SC.render.filepath = os.path.join(OUT, '%02d.png' % i); bpy.ops.render.render(write_still=True)
