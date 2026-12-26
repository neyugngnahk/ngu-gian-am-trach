"""Rebuild the studio created via Blender MCP in an isolated background session."""
import bpy
from pathlib import Path
if not bpy.app.background:raise RuntimeError('Background Blender only')
bpy.ops.wm.read_factory_settings(use_empty=True)
default=bpy.context.scene
import bpy
from mathutils import Vector
# Lighting for the two camera positions. Distances in metres.
scene=bpy.data.scenes.new('Ngũ Gian · phòng chụp 02')
bpy.context.window.scene=scene
studio=bpy.data.collections.new('Đèn chân dung 02')
scene.collection.children.link(studio)
def area(label,x,source,target,size,power,tint,ratio):
    data=bpy.data.lights.new(label,'AREA')
    data.energy=power
    data.shape='RECTANGLE'
    data.size=size
    data.size_y=size*ratio
    data.color=tint
    ob=bpy.data.objects.new(label,data)
    studio.objects.link(ob)
    ob.location=Vector(source)+Vector((x,0,0))
    ob.rotation_euler=(Vector(target)-Vector(source)).to_track_quat('-Z','Y').to_euler()
for i,x in enumerate([-6.4,-3.2,0,3.2,6.4]):
    area('Lụa tản · cửa chớp '+str(i),x,(1.36,-1.94,3.32),(0,0,1.24),1.65,104,(1,.86,.70),.76)
    area('Viền tóc · mưa '+str(i),x,(-1.3,.92,2.72),(0,0,1.46),.59,69,(.53,.75,.95),2.45)
    area('Hắt · nền đá '+str(i),x,(-1.4,-2.76,1.35),(0,0,1.07),2.04,19,(.72,.79,.95),1.15)
    area('Màn sương '+str(i),x,(0,.89,1.34),(0,2.4,1.44),1.67,37,(.37,.60,.75),1.45)
print(len(studio.objects),scene.name)
bpy.data.scenes.remove(default)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(Path(__file__).resolve().with_name('Lighting.blend')),compress=True)
