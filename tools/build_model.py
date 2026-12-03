"""Blender background entry point. Design dimensions are proposed, not surveyed."""
import bpy, math, json, sys
from pathlib import Path
from mathutils import Vector

ROOT=Path(__file__).resolve().parents[1]
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
scene=bpy.context.scene
scene.render.engine='CYCLES'
scene.cycles.device='CPU'; scene.cycles.samples=24
scene.cycles.use_denoising=True
scene.render.resolution_x=1440; scene.render.resolution_y=960; scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.world.color=(0.8,0.8,0.8)
scene.view_settings.view_transform='Standard'
scene.render.film_transparent=False

def mat(name,c):
    m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);return m
stone=mat('light_warm_stone',(0.71,0.68,0.61));pathmat=mat('continuous_gray_path',(0.49,0.53,0.53))
wood=mat('timber',(0.53,0.30,0.15));metal=mat('warm_gray_frame',(0.30,0.34,0.32))
grass=mat('planting',(0.28,0.41,0.29));leaf=mat('tree_canopy',(0.20,0.37,0.22))
trunk=mat('tree_trunk',(0.30,0.22,0.15));white=mat('background',(0.89,0.89,0.86))
personmat=mat('people_slate',(0.25,0.32,0.39));skin=mat('people_skin',(0.68,0.50,0.38))

def box(name,loc,size,material):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
    o=bpy.context.object;o.name=name;o.dimensions=size
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(material)
    be=o.modifiers.new('subtle_edge','BEVEL');be.width=0.035;be.segments=2
    o.modifiers.new('weighted_normals','WEIGHTED_NORMAL')
    return o
def sphere(name,loc,scale,material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,location=loc)
    o=bpy.context.object;o.name=name;o.scale=scale;o.data.materials.append(material)
    for f in o.data.polygons:f.use_smooth=True
    return o
def cylinder(name,loc,r,depth,material):
    bpy.ops.mesh.primitive_cylinder_add(vertices=16,radius=r,depth=depth,location=loc)
    o=bpy.context.object;o.name=name;o.data.materials.append(material);return o
box('ground',(0,0,-.22),(34,23,.3),white)
box('node',(0,0,-.06),(24,12,.18),stone)
box('unbroken_path',(0,-4.5,.045),(24,3,.035),pathmat)
for x in [-8,8]:
    box('side_planting',(x,2.5,.10),(4.7,5.7,.22),grass)
box('rest_platform',(0,.5,.035),(10,6,.06),stone)
trees=[(-8,1),(8,1),(0,4.7)]
for i,(x,y) in enumerate(trees,1):
    cylinder(f'T{i}_trunk',(x,y,1.75),.13,3.5,trunk)
    sphere(f'T{i}_canopy',(x,y,3.8),(1.75,1.6,1.8),leaf)
for x in [-3.8,3.8]:
    for y in [-1.3,2.3]:box('pergola_post',(x,y,1.58),(.15,.15,3.16),metal)
for y in [-1.3,2.3]:box('pergola_beam',(0,y,3.18),(8.0,.16,.22),metal)
for i in range(17):box('roof_slat',(-4+i*.5,.5,3.35),(.16,4.5,.17),wood)
for j,y in enumerate([-1.0,2.0],1):
    for x in [-2.6,0,2.6]:box(f'bench{j}_leg',(x,y,.22),(.12,.50,.44),metal)
    for k in range(4):box(f'bench{j}_seat',(0,y-.27+k*.18,.47),(6.3,.14,.08),wood)
    box(f'bench{j}_back',(0,y+.35,.76),(6.3,.08,.35),wood)

def human(name,x,y,sitting=False):
    z=.9 if sitting else 1.56
    sphere(name+'_head',(x,y,z),(.13,.13,.16),skin)
    if sitting:
        box(name+'_torso',(x,y,.72),(.36,.22,.40),personmat)
        box(name+'_thigh',(x,y-.20,.48),(.32,.40,.15),personmat)
        for dx in [-.10,.10]:box(name+'_leg',(x+dx,y-.39,.25),(.10,.10,.42),personmat)
    else:
        box(name+'_torso',(x,y,1.15),(.34,.22,.56),personmat)
        for dx in [-.11,.11]:box(name+'_leg',(x+dx,y,.49),(.11,.13,.90),personmat)
human('P1',-9,-4.5);human('P2',5,-4.5)
human('P3',-1,-1.0,True);human('P4',1,2.0,True)

ld=bpy.data.lights.new('key','AREA');lo=bpy.data.objects.new('key',ld);scene.collection.objects.link(lo)
lo.location=(1,-5,14);ld.energy=1700;ld.size=11
sun=bpy.data.lights.new('sun','SUN');so=bpy.data.objects.new('sun',sun);scene.collection.objects.link(so)
so.rotation_euler=(math.radians(25),math.radians(-20),math.radians(-20));sun.energy=2
def camera(name,pos,target,ortho=None):
    d=bpy.data.cameras.new(name);o=bpy.data.objects.new(name,d);scene.collection.objects.link(o);o.location=pos
    o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
    if ortho:d.type='ORTHO';d.ortho_scale=ortho
    else:d.lens=45
    return o
camera('CAM_PLAN',(0,0,40),(0,0,0),29)
camera('CAM_SECTION',(0,-35,2.0),(0,0,2.0),29)
camera('CAM_PERSPECTIVE',(25,-31,22),(0,0,1))
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'model/node-v01.blend'))
meta={
 'project':'黑沙环公园临街公共空间微更新设计',
 'geometry_status':'方案设定的节点模型，不是场地测绘成果，也不表示公园现状位置和尺寸',
 'site_reference':'examples/input/site-context.png',
 'dimensions_m':{'node':[24,12],'main_path_width':3,'pergola_span':[8,4.5],'pergola_top':3.435,'bench_length':6.3},
 'anchors':{'trees_xy':trees,'pergola_posts_xy':[[-3.8,-1.3],[-3.8,2.3],[3.8,-1.3],[3.8,2.3]],'bench_centers_xy':[[0,-1],[0,2]],'main_path_y':[-6,-3]},
 'views':{'plan':'CAM_PLAN','section':'CAM_SECTION','perspective':'CAM_PERSPECTIVE'},
 'section':{'cut_plane':'y=0','view_direction':'+y','display':'cut and geometry beyond plane'},
 'material_baseline':{'bench_seat':'natural timber','pergola_slats':'natural timber','frame':'warm gray metal','paving':'light warm stone'},
 'version':'node-v01'
}
(ROOT/'model/scene-manifest.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2))
print('MODEL_READY',ROOT/'model/node-v01.blend')
