"""Model Mietka (projektil-w-r-rocketa.blend) -> rendery/model_XXXX.png (kolor) i ...s.png (kolor strony), 4x wieksze niz w grze.
blender -b --disable-autoexec ../../../../Vehicles/BLENDER/dluga-rakieta-ru/projektil-w-r-rocketa.blend --python renderuj.py"""
import bpy, bmesh, os
from bpy_extras.object_utils import world_to_camera_view as wv
from mathutils import Vector
s = bpy.context.scene; s.render.resolution_percentage = 400; s.cycles.samples = 48; T = os.path.dirname(os.path.abspath(__file__))
for n in s.compositing_node_group.nodes if hasattr(s, 'compositing_node_group') else s.node_tree.nodes:
    if n.type == 'OUTPUT_FILE': print('SL wyjscie', getattr(n, 'directory', getattr(n, 'base_path', '')), getattr(n, 'file_name', ''))
def nos_w_kolorze_strony():      # czerwone pola przy nosie (Material.003) do osobnego obiektu ustawionego tak jak pierscien przy dyszy
    o, wz = bpy.data.objects['GUN.022'], bpy.data.objects['GUN.001']; nr = [m.name for m in o.data.materials].index('Material.003'); n = o.copy(); n.data = o.data.copy(); n.name = 'Nos_strony'; o.users_collection[0].objects.link(n)
    for q, zost in ((o, False), (n, True)):
        b = bmesh.new(); b.from_mesh(q.data); bmesh.ops.delete(b, geom=[f for f in b.faces if (f.material_index == nr) != zost], context='FACES'); b.to_mesh(q.data); b.free()
    n.data.materials.clear(); n.pass_index = wz.pass_index; print('SL pola nosa', len(n.data.polygons))
nos_w_kolorze_strony()
p = wv(s, s.camera, Vector((0, 0, 0))); print('SL punkt (0,0,0) na obrazie', p.x*256, (1-p.y)*224)
s.render.filepath = os.path.join(T, 'rendery', 'tmp_')
for f in [int(q) for q in os.environ.get('KLATKI', ','.join(map(str, range(72)))).split(',')]: s.frame_set(f); s.render.filepath = os.path.join(T, 'rendery', 'tmp'); bpy.ops.render.render(write_still=False)
