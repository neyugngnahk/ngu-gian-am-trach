"""Run in Blender 4.5 on DienAnh-02.blend. Optional -- proof for small inspection frames."""
import bpy, sys
from pathlib import Path
out=Path(__file__).resolve().parent
assert bpy.app.background
proof='proof' in sys.argv
for s in bpy.data.scenes:
    if not s.get('Mã'):continue
    k=s['Mã']
    if '--' in sys.argv:
        selection=[x for x in sys.argv[sys.argv.index('--')+1:] if x in ('01','08','10')]
        if selection and k not in selection:continue
    s.frame_set(1)
    for framing,cam in [('full','Toàn thân '),('face','Cận mặt ')]:
        s.camera=bpy.data.objects[cam+k]
        s.render.resolution_percentage=44 if proof else 100
        s.cycles.samples=4 if proof else 20
        s.cycles.adaptive_threshold=.045
        s.render.image_settings.file_format='JPEG'
        s.render.image_settings.quality=97
        s.render.filepath=str((out.parents[2]/'research' if proof or 'staging' in sys.argv else out)/('cine-'+k+'-'+framing+'.jpg'))
        bpy.ops.render.render(write_still=True,scene=s.name)

