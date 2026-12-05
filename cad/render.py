"""Render the supplied print meshes in a fresh background Blender session.
blender -b -y --factory-startup --python cad/render.py
"""
import math
from pathlib import Path

import bpy
from mathutils import Vector

root = Path(__file__).resolve().parents[1]
if not bpy.app.background:
    raise RuntimeError("Run this script in a new background Blender process.")
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()
scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
scene.unit_settings.scale_length = 0.001
scene.render.engine = 'CYCLES'
scene.cycles.samples = 20
scene.cycles.use_denoising = True
scene.render.resolution_x, scene.render.resolution_y = 1120, 800
scene.render.resolution_percentage = 100
scene.world.color = (.34, .34, .34)

def material(name, color, rough=.4, metal=0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    node = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    node.inputs['Base Color'].default_value = (*color, 1)
    node.inputs['Roughness'].default_value = rough
    node.inputs['Metallic'].default_value = metal
    return m

case = material('Graphite polymer', (.042,.052,.063))
dark = material('Black glass', (.008,.025,.034), .16)
metal = material('Brushed metal', (.48,.52,.55), .26,.8)
blue = material('Sensor blue', (.018,.32,.63))
green = material('Circuit board', (.018,.16,.13))
ink = material('Pale display lettering', (.72,.94,.98))
floor = material('Studio surface', (.47,.56,.58))

def mesh(name, mat):
    bpy.ops.wm.stl_import(filepath=str(root/'cad'/('case_'+name+'.stl')))
    o = bpy.context.object
    o.name = 'Source STL - '+name
    o.data.materials.append(mat)
    return o

body = mesh('body', case)
lid = mesh('lid', case)
lid.rotation_euler.x = math.pi
lid.location = (0,97.3,30)

def box(name, pos, size, mat, bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=pos)
    o=bpy.context.object
    o.name=name
    o.dimensions=size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(mat)
    if bevel:
        m=o.modifiers.new('Edge radius','BEVEL')
        m.width=bevel
        m.segments=3
        o.modifiers.new('Normals','WEIGHTED_NORMAL')
    return o

def label(name, text, pos, size, rot=(0,0,0)):
    bpy.ops.object.text_add(location=pos,rotation=rot)
    o=bpy.context.object
    o.name=name
    o.data.body=text
    o.data.size=size
    o.data.align_x='CENTER'
    o.data.align_y='CENTER'
    o.data.materials.append(ink)
    return o

details=[]
def add(name, pos, size, mat, bevel=.25):
    o=box(name,pos,size,mat,bevel)
    details.append(o)
    return o

add('Illustrative screen', (34.1,48.65,27.65),(28,17,1),dark)
details.append(label('Illustrative startup screen','Starting...',(34.1,48.65,28.18),2.5,(0,0,math.pi)))
add('Rocker bezel',(78.55,97.9,15),(16,2,23),case,.8)
add('Rocker paddle',(78.55,99.3,15),(12.8,2.6,19),dark,.8)
details.append(label('Rocker mark','O',(78.55,100.7,19),3.5,(math.pi/2,0,math.pi)))
details.append(label('Rocker mark','I',(78.55,100.7,11),3.5,(math.pi/2,0,math.pi)))
add('Illustrative exterior sensor board',(-1.2,26,12),(1.8,23,19),green)
add('Sensor interior',(-4,26,12),(4.5,14,15),dark)
for i in range(6):
    add('Sensor grille rib',(-6,19+i*2.8,12),(2,.95,16),blue,.16)
for i in range(5):
    add('Sensor grille crossbar',(-6.2,26,4+i*4),(2,15,1),blue,.16)
for x in (5.6,92.6):
    for y in (5.6,91.7):
        bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=2.15,depth=.5,location=(x,y,29.65))
        o=bpy.context.object
        o.name='Illustrative screw head'
        o.data.materials.append(metal)
        details.append(o)
        add('Screw slot',(x,y,29.92),(2.8,.48,.08),dark,.01)
box('Ground',(49,49,-2),(2000,2000,4),floor)
def aim(o,p):
    o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,pos,power,size):
    bpy.ops.object.light_add(type='AREA',location=pos)
    o=bpy.context.object
    o.name=name
    o.data.energy=power
    o.data.shape='DISK'
    o.data.size=size
    aim(o,(48,48,12))
light('Softbox',(-70,125,175),650000,140)
light('Rim',(145,-70,120),850000,110)
light('Fill',(145,150,75),260000,110)
bpy.ops.object.camera_add()
cam=bpy.context.object
scene.camera=cam
cam.data.type='ORTHO'
cam.data.clip_end=2000
def render(name,target,offset,scale):
    cam.location=Vector(target)+Vector(offset)
    aim(cam,target)
    cam.data.ortho_scale=scale
    scene.render.filepath=str(root/'figures'/(name+'.png'))
    bpy.ops.render.render(write_still=True)
render('finished-concept',(48,49,13),(-120,178,125),168)
# Save the editable product scene with a vertical lid-travel study.
moving = [lid] + [o for o in details if 'screw' in o.name.lower()]
for obj in moving:
    obj.keyframe_insert(data_path='location', frame=1)
    obj.location.z += 39
    obj.keyframe_insert(data_path='location', frame=60)
scene.frame_end = 60
scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'cad'/'monitor-assembly.blend'),compress=True)
for o in details:
    o.hide_render=True
lid.hide_render=True
render('body-interior',(49,48,11),(-110,145,175),160)
lid.hide_render=False
scene.frame_set(60)
render('lid-exploded',(49,48,35),(-110,160,110),195)
