"""Measure screen space in the live geometry of the Cycles file at frame 1.
The JPG landmarks were read by eye, in pixels. No reference image is modified.
"""
from pathlib import Path
import bpy, json
from bpy_extras.object_utils import world_to_camera_view
assert bpy.app.background
inputs={
 '01':{'crown':96,'floor':1092,'eyes':165,'chin':235,'prop':566},
 '08':{'crown':73,'floor':1084,'eyes':129,'chin':192,'prop':804},
 '10':{'crown':106,'floor':1095,'eyes':165,'chin':234,'prop':586}
}
def measure(s):
    k=s['Mã']
    with bpy.context.temp_override(scene=s,view_layer=s.view_layers[0]):
        s.frame_set(1)
        dg=bpy.context.evaluated_depsgraph_get()
        dg.update()
        assert dg.scene.name==s.name
        cam=bpy.data.objects['Toàn thân '+k].evaluated_get(dg)
    def pixels(patterns):
        ys=[]
        for obj in s.objects:
            if obj.type!='MESH' or not obj.name.endswith(patterns):continue
            mesh=obj.evaluated_get(dg)
            for v in mesh.data.vertices:
                q=world_to_camera_view(s,cam,mesh.matrix_world @ v.co)
                ys.append((1.-q.y)*1152)
        assert ys,(k,patterns)
        return min(ys),max(ys)
    def center(names):
        a,b=pixels(names)
        return .5*(a+b)
    p={'crown':pixels(('HairCap','Hair_Roots','WetBang_0'))[0],
       'floor':pixels(('Foot_L','Foot_R','Foot_L_Sole','Foot_R_Sole','Foot_L_Digits','Foot_R_Digits'))[1],
       'chin':pixels('_Head')[1],'eyes':center(('Eye_L','Eye_R')),
       'prop':center({'01':'LanternGlobe','08':'Hand_R_JadeRing','10':'BronzeMirrorDisc'}[k])}
    assert 0<p['crown']<p['eyes']<p['chin']<p['prop']<p['floor']<1152, (k,p)
    def ratios(d):return {f:round(100*(d[f]-d['crown'])/(d['floor']-d['crown']),2) for f in ('eyes','chin','prop')}
    ref,model=ratios(inputs[k]),ratios(p)
    return dict(id=k,source_pixels=inputs[k],model_pixels={key:round(v,1) for key,v in p.items()},ref=ref,model=model,
                delta={key:round(model[key]-ref[key],2) for key in ref})
data=[measure(s) for s in bpy.data.scenes if s.get('Mã')]
assert len(data)==3
out=Path(__file__).with_name('landmarks.json')
out.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
print(data)
