"""blender -b plik.blend --python ren.py -- wyjscie az el skala cx cz"""
import bpy, sys, math, numpy as np
from mathutils import Vector as V
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; az,el,scale,cx,cz=map(float,a[1:6])
SC=bpy.context.scene; AO=bpy.data.objects['Oficer_Szkielet']
for o in bpy.data.objects:
    if o.type=='LIGHT': o.hide_render=True
AO.animation_data.action=bpy.data.actions['Gra_86']; AO.animation_data.action_slot=bpy.data.actions['Gra_86'].slots[0]; SC.frame_set(1)
for o in bpy.data.objects:
    if o.type=='MESH':
        if o.name.startswith('patka_gw'):      # gwiazdki na patkach wieksze, zeby bylo je widac w 160x200
            vs=o.data.vertices; c=sum((v.co for v in vs),V())/len(vs)
            for v in vs: v.co=c+(v.co-c)*1.45
W,H=1440,720; SC.render.resolution_x,SC.render.resolution_y=W,H; SC.render.resolution_percentage=100
SC.render.engine='BLENDER_EEVEE'; SC.eevee.taa_render_samples=48; SC.view_settings.view_transform='Raw'; SC.render.film_transparent=True
SC.render.image_settings.file_format='OPEN_EXR'; SC.render.image_settings.color_mode='RGBA'; SC.render.image_settings.color_depth='32'
def sun(d,e,sh=True,ang=6):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=math.radians(ang); l.use_shadow=sh; o=bpy.data.objects.new('s',l); SC.collection.objects.link(o); o.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler()
az0,e=math.radians(az),math.radians(el); d=V((math.sin(az0)*math.cos(e),-math.cos(az0)*math.cos(e),math.sin(e))); right=V((math.cos(az0),math.sin(az0),0))
up=right.cross(-d)
def L(r,u,f): return -(right*r+V((0,0,1))*u+d*f)   # skad swieci: prawo, gora, do kamery
sun(L(-.75,.8,.35),3.6); sun(L(.95,.25,-.1),.9,False); sun(L(-.2,.2,1),.3,False)
w=SC.world or bpy.data.worlds.new('W'); SC.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(1,1,1,1); bg.inputs[1].default_value=.10
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); SC.collection.objects.link(cam); SC.camera=cam; cd.type='ORTHO'; cd.ortho_scale=scale
cam.location=V((0,0,cz))+right*cx+d*10; cam.rotation_euler=d.to_track_quat('Z','Y').to_euler()
neck=[]
for o in bpy.data.objects:
    if o.type=='MESH' and any(s.material and s.material.name in('ow_skin',) for s in o.material_slots): neck.append(o.name); o.hide_render=True
print('NECK',neck); print('OBJ',[(o.name,[s.material.name for s in o.material_slots if s.material]) for o in bpy.data.objects if o.type=='MESH' and not o.hide_render])
def shot(n): 
    SC.render.filepath=out+n; bpy.ops.render.render(write_still=True)
    i=bpy.data.images.load(out+n+'.exr'); i.colorspace_settings.name='Non-Color'; p=np.empty(W*H*4,np.float32); i.pixels.foreach_get(p); return p.reshape(H,W,4)[::-1]
mats=[m for m in bpy.data.materials if m.use_nodes]
# szary odcien: wszystkie materialy na jasny kolor, zeby jasnosc byla samym swiatlem
for m in mats:
    b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
    if b:
        for l in list(b.inputs['Base Color'].links): m.node_tree.links.remove(l)
        b.inputs['Base Color'].default_value=(.6,.6,.6,1); b.inputs['Metallic'].default_value=0
light=shot('light')
ids=[m.name for m in mats]
SC.eevee.taa_render_samples=1; SC.render.filter_size=.01
for k,m in enumerate(mats):
    nt=m.node_tree; o=next((n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'),None)
    if not o: continue
    em=nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=((k+1)/64,0,0,1); g=nt.nodes.new('ShaderNodeNewGeometry')
    dp=nt.nodes.new('ShaderNodeVectorMath'); dp.operation='DOT_PRODUCT'; dp.inputs[1].default_value=d; nt.links.new(g.outputs['Position'],dp.inputs[0])
    cm=nt.nodes.new('ShaderNodeCombineColor'); cm.inputs[0].default_value=(k+1)/64; ad=nt.nodes.new('ShaderNodeMath'); ad.inputs[1].default_value=2
    nt.links.new(dp.outputs['Value'],ad.inputs[0]); nt.links.new(ad.outputs[0],cm.inputs[1]); nt.links.new(cm.outputs[0],em.inputs[0]); nt.links.new(em.outputs[0],o.inputs['Surface'])
idp=shot('id')
np.savez_compressed(out+'r.npz',light=light[...,:3].mean(-1),id=np.where(idp[...,3]>.5,np.rint(idp[...,0]*64),0).astype(int),depth=idp[...,1]-2,names=ids)
import json
print('IDS',{n:int((np.rint(idp[...,0]*64)*(idp[...,3]>.5)==k+1).sum()) for k,n in enumerate(ids)})
