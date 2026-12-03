"""Run inside Blender. Read model and manifest, render a named view, retain source."""
import argparse, sys, json, hashlib
from pathlib import Path
import bpy, bmesh
from mathutils import Vector

args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
p=argparse.ArgumentParser()
p.add_argument('--model',required=True);p.add_argument('--manifest',required=True)
p.add_argument('--view',choices=['plan','section','perspective'],required=True)
p.add_argument('--out',required=True)
a=p.parse_args(args)
model=Path(a.model).resolve();manifest=Path(a.manifest).resolve();out=Path(a.out).resolve()
if not model.is_file():raise SystemExit('MISSING_INPUT: model file does not exist')
if not manifest.is_file():raise SystemExit('MISSING_INPUT: manifest does not exist')
m=json.loads(manifest.read_text());camera=m.get('views',{}).get(a.view)
if not camera:raise SystemExit('MISSING_INPUT: view has no documented camera')
if a.view=='section' and (m.get('section',{}).get('cut_plane')!='y=0' or m['section'].get('view_direction')!='+y'):
    raise SystemExit('UNSUPPORTED_SECTION: this adapter supports y=0 looking +y')
if out.exists():raise SystemExit('OUTPUT_EXISTS: use a new output filename')
before=hashlib.sha256(model.read_bytes()).hexdigest()
bpy.ops.wm.open_mainfile(filepath=str(model));sc=bpy.context.scene
if camera not in bpy.data.objects:raise SystemExit('MISSING_INPUT: camera not found in model')
sc.camera=bpy.data.objects[camera]
# This environment's Blender was built without OpenImageDenoise.
if sc.render.engine=='CYCLES':
    sc.cycles.use_denoising=False
    print('PORTABLE_RENDER: denoising disabled; retain geometry and source model')
if a.view=='plan':
    for o in bpy.data.objects:
        if o.name.startswith(('roof_slat','pergola_beam')):o.hide_render=True
if a.view in ('plan','section'):
    sc.world.use_nodes=True
    bg=sc.world.node_tree.nodes.get('Background')
    bg.inputs['Color'].default_value=(1,1,1,1)
    bg.inputs['Strength'].default_value=.7
    sc.cycles.samples=64
if a.view=='section':
    sc.render.resolution_y=600
    for o in list(sc.objects):
        if o.type!='MESH':continue
        bm=bmesh.new();bm.from_mesh(o.data)
        local_point=o.matrix_world.inverted() @ Vector((0,0,0))
        local_normal=o.matrix_world.to_3x3().transposed() @ Vector((0,-1,0))
        bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),dist=1e-5,
            plane_co=local_point,plane_no=local_normal,clear_outer=True,clear_inner=False)
        boundary=[e for e in bm.edges if e.is_boundary]
        if boundary:bmesh.ops.holes_fill(bm,edges=boundary,sides=0)
        bm.to_mesh(o.data);bm.free()
out.parent.mkdir(parents=True,exist_ok=True)
sc.render.filepath=str(out);bpy.ops.render.render(write_still=True)
after=hashlib.sha256(model.read_bytes()).hexdigest()
if before!=after:raise SystemExit('SOURCE_CHANGED: source model hash differs')
print(json.dumps({'status':'rendered','view':a.view,'output':str(out),'model_sha256':before,
    'source_unchanged':True,'engine':sc.render.engine,'camera':camera},ensure_ascii=False))
