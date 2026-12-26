"""Rebuild both outputs with blender -b --factory-startup -P game/ritual/create.py."""
from pathlib import Path
import bpy
if not bpy.app.background:
    raise RuntimeError("Only run this rebuild script in background Blender.")
OUT=Path(__file__).resolve().parent.as_posix()
from math import sin, cos, tau
def make_tray(folder):
    scene=bpy.data.scenes.new('NGAT · Ngũ hành')
    scene['source']='Thiết kế căn nhà §4, ban và mâm nến · GP §1'
    scene['design']='Mâm đồng gờ cánh sen, năm chân đèn là đề xuất tạo hình.'
    made=[]
    def mat(name,rgb,metal=0,rough=.46):
        m=bpy.data.materials.new('NGAT.'+name)
        m.use_nodes=True
        bs=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
        bs.inputs['Base Color'].default_value=(*rgb,1)
        bs.inputs['Metallic'].default_value=metal
        bs.inputs['Roughness'].default_value=rough
        m.diffuse_color=(*rgb,1)
        made.append(m)
        return m
    brass=mat('Đồng',(.31,.14,.038),.82,.35)
    gold=mat('Khảm',(.72,.385,.10),.74,.28)
    green=mat('Ten',(.069,.105,.077),.65)
    coal=mat('Bấc',(.016,.011,.008))
    wax=mat('Sáp',(.82,.49,.2),0,.68)
    def lathe(name,profile,m,x=0,y=0,n=48,petals=0):
        vs=[];fs=[]
        for j,(r,z) in enumerate(profile):
            for i in range(n):
                a=i*tau/n
                q=max(.00008,r)*(1+petals*cos(10*a))
                vs.append((x+q*cos(a),y+q*sin(a),z))
                if j:
                    s=(j-1)*n+i;t=(j-1)*n+(i+1)%n
                    fs.append((s,t,t+n,s+n))
        last=len(vs)-n
        fs.extend([tuple(reversed(range(n))),tuple(range(last,last+n))])
        mesh=bpy.data.meshes.new('NGAT.'+name)
        mesh.from_pydata(vs,[],fs)
        mesh.materials.append(m)
        for p in mesh.polygons:p.use_smooth=len(p.vertices)==4
        o=bpy.data.objects.new(mesh.name,mesh)
        scene.collection.objects.link(o)
        made.extend([mesh,o])
    lathe('Sen',[(.132,0),(.14,.004),(.13,.014),(.23,.035),(.236,.044),(.229,.048),(.2,.036),(.135,.029),(.002,.029)],brass,n=120,petals=.025)
    for r,z,m in [(.231,.047,gold),(.216,.042,green),(.138,.03,gold),(.115,.03,green),(.073,.03,gold),(.046,.031,gold)]:
        lathe('Viền',[(r-.002,z-.002),(r+.002,z-.002),(r+.002,z),(r,z+.002),(r-.002,z)],m,n=120,petals=.025)
    for i in range(5):
        a=tau*i/5
        x=.164*cos(a); y=.164*sin(a)
        h=.164-.012*(i%3)
        lathe('Đài'+str(i),[(.036,.03),(.04,.038),(.02,.045),(.013,.056),(.036,.065),(.039,.071),(.035,.072),(.026,.065)],gold,x,y,40,.04)
        lathe('Nến'+str(i),[(.02,.065),(.018,h),(.013,h-.004),(.003,h-.01)],wax,x,y,32)
        for k in range(4):
            u=1.3*k+i
            lathe('Giọt',[(0,h-.034-.018*sin(u)),(.003,h-.03-.018*sin(u)),(.002,h-.01),(0,h-.003)],wax,x+.018*cos(u),y+.018*sin(u),10)
        lathe('Wick'+str(i),[(.0016,h-.014),(.0014,h+.006)],coal,x,y,10)
    lathe('Lư',[(.045,.03),(.03,.047),(.057,.068),(.06,.089),(.052,.094),(.042,.085)],green)
    lathe('Miệng',[(.056,.086),(.063,.09),(.063,.096),(.053,.096)],gold)
    for i in (-1,0,1):
        lathe('Hương',[(.0014,.085),(.001,.22-.014*abs(i))],brass,i*.008,0,10)
    try:
        print('NGAT',len(scene.objects),sum(len(o.data.polygons) for o in scene.objects))
        bpy.data.libraries.write(folder+'/Mam-Ngu-Hanh.blend',{scene},compress=True)
        with bpy.context.temp_override(scene=scene,view_layer=scene.view_layers[0]):
            bpy.ops.export_scene.gltf(filepath=folder+'/mam.glb',use_active_scene=True,export_animations=False)
    finally:
        bpy.data.scenes.remove(scene)
        bpy.data.batch_remove(ids=made)
make_tray(OUT)

