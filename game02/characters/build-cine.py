"""Build the dedicated Cycles shots from the same 3 GLBs as the game.
Lighting, lenses and surface work authored in the live Blender 4.5 MCP session.
Run as a background build. Never run in an open project.
"""
import bpy
from pathlib import Path
from mathutils import Quaternion
if not bpy.app.background:raise RuntimeError('Background Blender only')
base=str(Path(__file__).resolve().parent)
bpy.ops.wm.read_factory_settings(use_empty=True)
default=bpy.context.scene
bpy.context.preferences.filepaths.save_version=0
import bpy
from mathutils import Vector
import math
def intake(k,name):
    s=bpy.data.scenes.new('Chân dung '+k+' · '+name)
    bpy.context.window.scene=s
    bpy.ops.import_scene.gltf(filepath=base+'/'+name+'.glb')
    arm=next(o for o in s.objects if o.type=='ARMATURE')
    arm.name='Nhân vật '+k
    print(k,len(s.objects),arm.name,[a.name for a in arm.animation_data.nla_tracks], arm.animation_data.action)
    print([(o.name, o.data.materials[0].name) for o in s.objects if o.type=='MESH' and o.name.endswith(('_Head','_Neck','HairCap','Eye_L','LanternGlobe'))])
intake('01','01_DangNhatMinh')
intake('08','08_QuyTrung_Hao')
intake('10','10_ThiLua_MoHai')
bpy.data.scenes.remove(default)
# In the reference the left wrist is relaxed under the weight of the mirror.
# Change the elbow in the studio's Idle action only and keep the disk vertical.
arm=bpy.data.objects['Nhân vật 10']
turn=Quaternion((1,0,0),.417)
action=arm.animation_data.action
for bone,delta in [('l_elbow',turn),('l_wrist',turn.inverted())]:
    b=arm.pose.bones[bone]
    frame=(arm.matrix_world@b.bone.matrix_local).to_quaternion()
    base_rot=b.rotation_quaternion.copy()
    local_rot=frame.inverted()@delta@frame@base_rot
    path=b.path_from_id('rotation_quaternion')
    curves=[c for c in action.fcurves if c.data_path==path]
    assert len(curves)==4
    for c in curves:
        for key in c.keyframe_points:
            key.co.y=local_rot[c.array_index]
        c.update()
import bpy,math
from mathutils import Vector
cast={'01':(1.72,1.603,-.051,.247),'08':(2.30,2.161,-.289,.142),'10':(1.58,1.4725,-.014,.224)}
for s in bpy.data.scenes:
    if not s.name.startswith('Chân dung '):continue
    k=s.name.split(' ')[2]
    h,z,y,angle=cast[k]
    arm=bpy.data.objects['Nhân vật '+k]
    s.name='02 · '+{'01':'Minh','08':'Quỷ Trùng','10':'Thị Lụa'}[k]
    s['Mã']=k
    s.render.fps=24
    s.frame_start=1
    s.frame_end=57
    s.frame_set(1)
    s.render.engine='CYCLES'
    s.render.resolution_x=864
    s.render.resolution_y=1152
    s.render.resolution_percentage=100
    s.cycles.samples=48;s.cycles.use_denoising=True
    s.cycles.max_bounces=5;s.cycles.transparent_max_bounces=6
    s.render.image_settings.file_format='PNG'
    s.render.filepath='//cine-'+k+'.png'
    s.view_settings.look='AgX - Medium High Contrast'
    s.view_settings.exposure=-.34
    s.world=bpy.data.worlds.new('Đêm '+k)
    s.world.use_nodes=True
    bg=next(n for n in s.world.node_tree.nodes if n.type=='BACKGROUND')
    bg.inputs[0].default_value=(.09,.126,.16,1)
    bg.inputs[1].default_value=.47
    def aim(o,src,dst):
        o.location=src
        o.rotation_euler=(Vector(dst)-Vector(src)).to_track_quat('-Z','Y').to_euler()
    def camera(label,lens,target,distance,angle,fstop,raiseby,focus):
        d=bpy.data.cameras.new(label)
        d.sensor_fit='VERTICAL';d.sensor_height=32;d.lens=lens;d.clip_start=.025
        c=bpy.data.objects.new(label,d)
        s.collection.objects.link(c)
        src=Vector(target)+Vector((-math.sin(angle)*distance,-math.cos(angle)*distance,raiseby))
        aim(c,src,target)
        d.dof.use_dof=True;d.dof.aperture_fstop=fstop;d.dof.aperture_blades=9
        d.dof.focus_distance=(src-Vector(focus)).length
        return c
    eyes=(0,y-.094,z)
    s.camera=camera('Toàn thân '+k,81,(.018 if k=='01' else 0,-.04,.51*h),h*2.95,angle,4.5,.155*h,eyes)
    camera('Cận mặt '+k,95,(0,y,z-.04),h*.82,angle,6.3,.028,eyes)
    def light(label,src,target,power,color,w,d):
        a=bpy.data.lights.new(label,'AREA')
        a.shape='RECTANGLE';a.size=w;a.size_y=d
        a.energy=power;a.color=color
        o=bpy.data.objects.new(label,a);s.collection.objects.link(o)
        aim(o,src,target)
    light('Cửa phải '+k,(1.11,-1.48,h+.64),(0,y,z-.33),92 if k!='08' else 124,(1,.855,.727),1.02,1.44)
    light('Hắt vải '+k,(-1.71,-1.16,h-.12),(0,0,z-.14),29,(.77,.86,.99),1.67,2.3)
    light('Viền tóc '+k,(-1.26,.76,h+.69),(0,0,z-.33),64,(.53,.73,1.),.48,2.1)
    light('Mép vai '+k,(1.28,.25,h+.59),(0,0,z-.35),36,(.65,.83,1.),.37,1.52)
    light('Đáy mắt '+k,(-.46,-1.93,z+.42),eyes,4,(1,.9,.79),.31,.14)
    light('Sàn ướt '+k,(.3,-.72,1.34),(0,0,0),7,(.55,.71,.88),1.53,.67)
    light('Phông '+k,(0,1.16,1.43),(0,2.39,1.19),56,(.38,.59,.72),1.85,1.95)
    print(s.name,s.camera.name)
if bpy.data.collections.get('glTF_not_exported'):
    bpy.data.collections['glTF_not_exported'].hide_render=True
import bpy,math
from mathutils import Vector
def floor(s,k):
    # Sweep with a rolled edge to avoid an artificial horizon.
    p=[(-10,0),(1.35,0)]+[(1.35+1.05*math.sin(j*math.pi/36),1.05*(1-math.cos(j*math.pi/36))) for j in range(1,19)]+[(2.4,9)]
    m=bpy.data.meshes.new('Đá phiến '+k)
    m.from_pydata([(x,y,z-.002) for y,z in p for x in (-9,9)],[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(p)-1)])
    for f in m.polygons:f.use_smooth=True
    ob=bpy.data.objects.new('Phông liền sàn '+k,m)
    s.collection.objects.link(ob)
    mat=bpy.data.materials.new('Đá sau mưa '+k)
    m.materials.append(mat);mat.use_nodes=True
    nodes=mat.node_tree.nodes
    shader=next(n for n in nodes if n.type=='BSDF_PRINCIPLED')
    coord=nodes.new('ShaderNodeTexCoord');coord.location=(-1000,120)
    rough=nodes.new('ShaderNodeTexNoise');rough.location=(-791,153)
    rough.inputs['Scale'].default_value=3.3;rough.inputs['Detail'].default_value=6.7;rough.inputs['Roughness'].default_value=.72
    mat.node_tree.links.new(coord.outputs['Object'],rough.inputs['Vector'])
    pal=nodes.new('ShaderNodeValToRGB');pal.location=(-500,255)
    for pt,col,pos in zip(pal.color_ramp.elements,[(.005,.008,.011,1),(.034,.046,.053,1)],[.23,.79]):
        pt.color=col;pt.position=pos
    mat.node_tree.links.new(rough.outputs[0],pal.inputs[0]);mat.node_tree.links.new(pal.outputs[0],shader.inputs['Base Color'])
    mat.node_tree.links.new(rough.outputs[0],shader.inputs['Roughness'])
    texture=nodes.new('ShaderNodeTexNoise');texture.location=(-770,-280)
    texture.inputs['Scale'].default_value=36;texture.inputs['Roughness'].default_value=.69
    texture.inputs['Detail'].default_value=6.
    mat.node_tree.links.new(coord.outputs['Object'],texture.inputs['Vector'])
    bump=nodes.new('ShaderNodeBump');bump.location=(-255,-217)
    bump.inputs['Distance'].default_value=.013;bump.inputs['Strength'].default_value=.28
    mat.node_tree.links.new(texture.outputs[0],bump.inputs['Height']);mat.node_tree.links.new(bump.outputs[0],shader.inputs['Normal'])
    shader.inputs['Specular IOR Level'].default_value=.21
def finish(s):
    k=s['Mã']
    mats=set()
    for obj in list(s.objects):
        if obj.type!='MESH' or not obj.parent:continue
        mat=obj.data.materials[0]
        if mat in mats:continue
        mats.add(mat)
        node=next((n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
        if not node:continue
        p=node.inputs
        if 'EyeMat' in mat.name:
            p['Roughness'].default_value=.215;p['Specular IOR Level'].default_value=.26
        elif 'Skin' in mat.name and k!='08':
            p['Subsurface Weight'].default_value=.14
            p['Subsurface Scale'].default_value=.0023
            p['Specular IOR Level'].default_value=.36
            p['Roughness'].default_value=.49
        elif 'Hair' in mat.name:
            p['Anisotropic'].default_value=.46;p['Roughness'].default_value=.42
        elif 'LanternGlow' in mat.name:
            p['Roughness'].default_value=.16;p['Transmission Weight'].default_value=.42
            p['Coat Weight'].default_value=.17;p['Alpha'].default_value=.45
        elif any(x in obj.name for x in ('AoTu','AoHuyet','Sleeve','Windbreaker','YemSen','Leg_','Torso')):
            p['Sheen Weight'].default_value=.06 if k=='01' else .1
            p['Sheen Roughness'].default_value=.57
    if k=='01':
        a=bpy.data.lights.new('Đèn dầu','POINT')
        a.energy=1.24;a.color=(1,.41,.11);a.shadow_soft_size=.052
        lamp=bpy.data.objects.new(a.name,a);s.collection.objects.link(lamp);lamp.location=(.327,-.391,.926)
    floor(s,k)
    print(s.name,len(mats))
for s in bpy.data.scenes:
    if s.get('Mã'):finish(s)
import bpy
for s in bpy.data.scenes:
    if not s.get("Mã"):continue
    k=s["Mã"]
    s.view_settings.exposure=-.55 if k=='10' else -.43
    for o in s.objects:
        if o.type=="LIGHT":
            if o.name.startswith('Hắt vải'):o.data.energy=14
            if o.name.startswith('Cửa phải'):
                o.location.x=1.47;o.location.z+=.05
                o.data.energy=104 if k!='08' else 138
                o.data.size=.93
            if o.name.startswith("Viền tóc"):o.data.energy=83
            if o.name.startswith("Mép vai"):o.data.energy=17
            if o.name.startswith("Phông"):o.data.energy=29
        if o.type!="MESH" or not o.parent:continue
        mat=o.data.materials[0]
        if mat.get('Cine'):continue
        mat['Cine']=True
        tree=mat.node_tree
        bs=next((n for n in tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
        if not bs:continue
        if 'LanternGlow' in mat.name:
            bs.inputs['Alpha'].default_value=.22
            bs.inputs['Emission Strength'].default_value=.12
            bs.inputs['Specular IOR Level'].default_value=.48
        if not ('Skin' in mat.name or 'Portrait' in mat.name or 'EyeMat' in mat.name or 'LanternIron' in mat.name or 'Hair' in mat.name or 'Ao' in mat.name or 'LimRoot' in mat.name or 'Windbreaker' in mat.name or 'YemSen' in mat.name):continue
        color=bs.inputs['Base Color']
        ao=tree.nodes.new('ShaderNodeAmbientOcclusion')
        ao.samples=5
        ao.inputs['Distance'].default_value=.058 if k!='08' else .097
        ao.location=(bs.location.x-365,bs.location.y+188)
        if color.is_linked:tree.links.new(color.links[0].from_socket,ao.inputs['Color'])
        else:ao.inputs['Color'].default_value=color.default_value
        tree.links.new(ao.outputs['Color'],color)
        if ('Skin' in mat.name or 'Portrait' in mat.name) and k!='08':
            tex=tree.nodes.new('ShaderNodeTexNoise')
            tex.inputs['Scale'].default_value=210.;tex.inputs['Detail'].default_value=3.7
            tex.location=(bs.location.x-700,bs.location.y-475)
            bump=tree.nodes.new('ShaderNodeBump')
            bump.inputs['Strength'].default_value=.17
            bump.inputs['Distance'].default_value=.00025
            bump.location=(bs.location.x-290,bs.location.y-481)
            if bs.inputs['Normal'].is_linked:
                tree.links.new(bs.inputs['Normal'].links[0].from_socket,bump.inputs['Normal'])
            tree.links.new(tex.outputs[0],bump.inputs['Height'])
            tree.links.new(bump.outputs[0],bs.inputs['Normal'])
    print(k, s.view_settings.exposure)
import bpy,math
for s in bpy.data.scenes:
    if not s.get('Mã'):continue
    k=s['Mã']
    arm=bpy.data.objects['Nhân vật '+k]
    print(s.name,arm.animation_data.action.name, arm.animation_data.action.frame_range)
    for o in s.objects:
        if o.type!='MESH' or not o.data.shape_keys:continue
        for key in o.data.shape_keys.key_blocks:
            if key.name in ('Lag','Draft'):
                key.slider_min=-1.
                offs=.87 if key.name=='Lag' else .0
                curve=[(f+1,.31*math.sin(math.pi*f/28+offs)+.16*math.sin(math.pi*f/14+offs)) for f in range(0,57,4)]
            elif key.name=='Blink' and k=='01':
                curve=[(1,0),(19,0),(21,1),(22,.76),(25,0),(57,0)]
            elif key.name=='Speak' and k!='01':
                curve=[(1,0),(27,.22),(48,.06),(57,0)]
            else:continue
            for f,value in curve:
                key.value=value;key.keyframe_insert('value',frame=f)
            key.value=0
    s.frame_set(1)
    for c in [c for c in s.objects if c.type=='CAMERA']:
        c.data.passepartout_alpha=1.
    print('rig',s.camera.name,len(s.objects))
bpy.context.window.scene=bpy.data.scenes['02 · Minh']
for area in bpy.context.window.screen.areas:
    if area.type=='VIEW_3D':
        area.spaces.active.overlay.show_overlays=False
        area.spaces.active.region_3d.view_perspective='CAMERA'
bpy.ops.wm.save_as_mainfile(filepath=base+'/DienAnh-02.blend',compress=True)
print(bpy.data.filepath)
