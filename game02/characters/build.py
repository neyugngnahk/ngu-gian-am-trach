"""Blender 4.5+, run in a separate background process only.
blender -b --factory-startup --python-exit-code 1 -P game02/characters/build.py
Optional -- 08 10 etc. rebuilds individual GLBs for inspection.
"""
import bpy, math, re, sys, json, struct, tempfile, os
from pathlib import Path
import numpy as np
from mathutils import Vector, Quaternion, Matrix
from math import pi, sin, cos, exp, atan2
if not bpy.app.background: raise RuntimeError("Background Blender only")
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[1]
sys.path.insert(0,str(OUT))
import portrait as face_detail, wardrobe, performance
RIG=json.loads((ROOT/'storyboard/rig.json').read_text('utf8'))
COLORS=dict(re.findall(r'"([^"]+)": "(#[0-9a-fA-F]{6})"',(ROOT/'storyboard/colors.js').read_text('utf8')))
COLORS.update(RedDye='#8E1C24',JadeRingMat='#5F9E7D',BotDo_Red='#AC1522',HemWax='#952821',GlassesMetal='#68635C',
              Buckle='#998149',ShoeMat='#292524',EarStud='#FFBA7D')
HEROES={'01':'03_Char_DangNhatMinh','08':'04_Char_QuyTrung_Hao','10':'05_Char_ThiLua_MoHai'}
def linear(v):
    rgb=np.array([int(v[i:i+2],16) for i in (1,3,5)])/255.
    return np.where(rgb<=.04045,rgb/12.92,((rgb+.055)/1.055)**2.4)
def change(m, key, v):
    shader=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    shader.inputs[key].default_value=v
def smooth(x):
    x=max(0.,min(1.,x))
    return x*x*(3-2*x)
def xyz(a): return Vector((a[0],-a[2],a[1]))
def png(label, data):
    # A packed procedural texture. No source images are altered.
    n=data.shape[0]
    im=bpy.data.images.new(label,n,n,alpha=False)
    im.pixels.foreach_set(np.dstack([data,np.ones((n,n))]).astype(np.float32).ravel())
    im.update()
    im.pack()
    return im
def sample(k,mat,color,kind):
    seed=sum((i+1)*ord(c) for i,c in enumerate(mat.name))
    rng=np.random.default_rng(seed)
    size=256
    v,u=np.mgrid[:size,:size]/size
    def fbm(n):
        grid=rng.normal(size=(n,n))
        ff=np.fft.fftshift(np.fft.fft2(grid))
        out=np.zeros(u.shape,dtype=complex)
        j=(size-n)//2;out[j:j+n,j:j+n]=ff
        ar=np.fft.ifft2(np.fft.ifftshift(out)).real
        return ar/ar.std()
    o=fbm(12); f=fbm(36);g=fbm(80);detail=rng.normal(size=u.shape)
    weave=sin(1)*np.sin(2*pi*(u*92+.05*o))*np.cos(2*pi*(v*96+.02*g))
    stain=np.maximum(.0,.29*o+.21*f+.10*detail-.20)
    if kind=='face':
        # UV origin halfway between pupils. Distances are measured in half eye spacings.
        a=np.abs((u-.5)*7);b=(v-.5)*10
        aged=k in ('02','03','06','08','12','13','14')
        def gauss(x,y,w,h):
            return np.exp(-.5*(((a-x)/w)**2+((b-y)/h)**2))
        worn=.67 if aged else .44 if k in ('01','04','09','10') else .23
        sockets=gauss(1.,.07,.57,.35)+.48*gauss(1,-.29,.50,.19)
        cheek=gauss(1.34,-.63,.51,.39)
        jaw=gauss(1.65,-1.5,.48,.68)
        ridge=gauss(0,.08,.25,.67)
        nostril=gauss(.26,-1.03,.102,.059)
        mouth=gauss(0,-1.83,.68,.134)
        canthus=gauss(1.48,-.08,.18,.13)
        ageing=(np.cos(28*b+2*a-1.1*a*a+.16*o)*.066*gauss(.82,1.05,.91,.41)
             +.055*np.cos(37*(b+.26)-8*a*a+.22*o)*gauss(1.45,-.25,.62,.24)) if aged else 0.
        lum=(.91-worn*.83*sockets-.47*nostril-.20*mouth-.29*canthus+.07*ridge
             -.34*worn*jaw+.04*cheek+ageing+.024*o+.015*f+.018*detail)
        grain=.07*detail+.14*ageing+.025*g
        if k=='08':
            fib=2*pi*(u*19+o*.14+f*.038)
            fissure=np.maximum(0,np.sin(fib))**7
            lum=lum*1.26-.36*fissure+.11*g+.095*f+.095*detail-.31*jaw
            grain=.4*g+.15*detail+.35*o-1.35*fissure
        rgb=np.where(color<.0031308,color*12.92,1.055*color**(1/2.4)-.055)
        rgb=lum[:,:,None]*rgb
        rgb[:,:,0]+=.048*cheek+.032*mouth
        rgb[:,:,1]-=.019*cheek+.044*mouth
        rgb[:,:,2]+=.032*sockets
        base=png(mat.name+' · Face',np.clip(rgb,.006,1))
        gy,gx=np.gradient(grain)
        nrm=np.stack([-gx,-gy,np.ones_like(gx)],axis=-1)
        nm=png(mat.name+' · Pores',.5+.5*nrm/np.linalg.norm(nrm,axis=2,keepdims=True))
        nm.colorspace_settings.name='Non-Color'
        return base,nm
    # Coherent commercial cloth, 1996 shirt check, 1906 brocade and bark ridges.
    lum=.93+.04*o+.036*f+.025*g+.034*detail+.085*weave
    grain=.28*weave+.12*f+.09*g+.11*detail
    if kind=='eye':
        r=np.sqrt((u-.5)**2+(v-.5)**2)
        rgb=np.ones((*u.shape,3))*[.75,.70,.63]
        if k=='08':rgb[:]=[.11,.045,.04]
        rgb[r<.245]=[.20,.12,.07] if k!='08' else [.95,.15,.07]
        rgb[r<.15]=[.043,.032,.028] if k!='08' else [1.,.49,.1]
        if k=='03' and mat.name.endswith('_R'):rgb[r<.245]=[.60,.60,.57]
        rgb[(u-.426)**2+(v-.598)**2<.0016]=[.99,.96,.9]
        return png(mat.name+' · Iris',rgb),None
    if kind=='bark':
        fib=2*pi*(u*22+o*.15+f*.07)
        fissure=np.maximum(0,np.sin(fib))**8
        lum=.97+.10*o+.09*g+.07*detail+.08*f-.46*fissure
        grain=.35*g+.16*detail+.27*o-1.15*fissure
    if kind=='hair':
        hair=np.cos(2*pi*(u*70+o*.09))
        lum=1+.18*o+.28*hair+.15*f
        grain=.37*hair+.08*f
    if kind=='skin':
        lum=.985+.015*o+.010*f+.013*detail
        grain=.045*detail
    if kind=='metal':
        lum=.91+.06*o+.04*g-.22*stain
        grain=.07*detail+.18*stain
    if 'PlaidShirt' in mat.name:
        lum*=np.where((u*6%1<.19) | (v*6%1<.19),.67,1.)
        lum*=np.where((u*6%1<.06) | (v*6%1<.06),.76,1.)
    if 'GamCham' in mat.name or 'Scarf' in mat.name or 'BagMaroon' in mat.name:
        d=np.abs(u*5%1-.5)+np.abs(v*5%1-.5)
        lum*=np.where((d<.1)|(np.abs(d-.34)<.04)|(np.abs(d-.48)<.02),1.46,.93)
    if k in ('08','09','13','14','01') and kind=='cloth': lum-=stain*.28
    if 'HuyetDu' in mat.name:
        lum*=.83
        color=color*.75+.25*np.mean(color)*np.array([1.,.54,.49])
    if 'Jacket' in mat.name or 'Khaki' in mat.name or 'TuThan' in mat.name:
        lum*=.87
    display=np.where(color<.0031308,color*12.92,1.055*color**(1/2.4)-.055)
    base=png(mat.name+' · Color',np.clip(display*lum[:,:,None],.001,1.))
    ny,nx=np.gradient(grain)
    norm=np.stack([-nx,-ny,np.ones_like(nx)],axis=-1)
    norm=norm/np.linalg.norm(norm,axis=2,keepdims=True)
    nm=png(mat.name+' · Relief',norm*.5+.5)
    nm.colorspace_settings.name='Non-Color'
    return base,nm
def surface(m,k):
    name=m.name
    c=COLORS.get(name) or next((COLORS[s] for s in COLORS if name.endswith('_'+s)),None)
    if name.endswith('HairMat'): c={'02':'#8D8D92','03':'#CFCAC0','05':'#3A2B22','06':'#505253','14':'#514B46'}.get(k,'#171516')
    if name.endswith('LipMat') and k in ('10','09'): c='#947C79'
    if name.endswith('BrowMat') and k in ('01','04'):c='#231810'
    if name.endswith('BeardMat') and k in ('03','06','12'): c='#DEDBD2'
    if name.endswith('ShoeMat') and k=='05': c='#C5AD8A'
    b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    rgb=linear(c) if c else np.array(b.inputs['Base Color'].default_value[:3])
    if name.endswith('_Portrait'):
        kind='face';rgb=linear(COLORS[name.split('_Portrait')[0]])
    elif 'EyeMat' in name: kind='eye'
    elif re.search('HairMat|BeardMat',name):kind='hair'
    elif re.search('BarkSkin|IronwoodRoots',name):kind='bark'
    elif 'Skin' in name:kind='skin'
    elif re.search('Brass|Bronze|Metal|SilverBangle|Chain|LanternIron|TinBox|Bell|HammerIron',name):kind='metal'
    elif name in COLORS and name.startswith('Mat_') or re.search('BagMaroon|RottedPants|PatchMat|TurbanMat',name):kind='cloth'
    else:kind='trim'
    rough={'face':.57,'eye':.20,'metal':.36,'skin':.56,'bark':.72,'hair':.37,'cloth':.77,'trim':.58}[kind]
    if re.search('LinhDen|Jacket|LuaMoGa|AoTheDen|YemSen|JadeRing',name):rough=.35
    change(m,'Roughness',rough)
    change(m,'Metallic',.77 if kind=='metal' else 0.)
    m.diffuse_color=(*rgb,1.)
    m.use_backface_culling=False
    change(m,'Sheen Weight',.012 if kind=='cloth' else 0.)
    change(m,'Subsurface Weight',.04 if kind=='skin' else 0.)
    change(m,'Specular IOR Level',.28 if kind=='skin' else .36)
    change(m,'Base Color',(*rgb,1.))
    m['NG_kind']=kind
    if name.endswith(('LanternGlow','PaperGlow')):
        change(m,'Emission Color',(1,.40,.06,1));change(m,'Emission Strength',2.4)
    if kind=='eye' and k=='08':
        change(m,'Emission Strength',.0)
    if kind=='trim':return
    base,nm=sample(k,m,rgb,kind)
    for im,y in [(base,280),(nm,-240)]:
        if not im:continue
        tex=m.node_tree.nodes.new('ShaderNodeTexImage')
        tex.image=im;tex.location=(-810,y)
        if im is base:
            m.node_tree.links.new(tex.outputs[0],b.inputs['Base Color'])
            if kind=='eye' and k=='08':
                m.node_tree.links.new(tex.outputs[0],b.inputs['Emission Color'])
                change(m,'Emission Strength',1.55)
        else:
            node=m.node_tree.nodes.new('ShaderNodeNormalMap')
            node.location=(-460,y)
            node.inputs['Strength'].default_value=.77
            m.node_tree.links.new(tex.outputs[0],node.inputs['Color'])
            m.node_tree.links.new(node.outputs[0],b.inputs['Normal'])
def reshape(o,k,P):
    mesh=o.data
    n=o.name.split('_',1)[1]
    m=mesh.materials[0]
    kind=m['NG_kind']
    verts=mesh.vertices
    coords=np.empty(3*len(verts),dtype=np.float32)
    verts.foreach_get('co',coords); coords=coords.reshape(-1,3)
    lo,hi=coords.min(0),coords.max(0)
    x,y,z=coords.T
    X,Y,Z=(lo+hi)/2
    sx,sy,sz=hi-lo
    h=P['H']
    if n.startswith('Foot_') and (n.endswith(('_L','_R','_Sole','_BareFoot'))):
        # The source tube puts the wide shoe axis on Z. Restore a flat sole.
        sole=n.endswith('_Sole')
        thick= .011 if sole else .040 if k=='14' else .051 if k in ('08','09','10','11') else .057
        x[:]=X+(x-X)*h*(.064 if sole else .060)/sx
        z[:]=(z-lo[2])/sz*h*thick + (.044 if k=='14' else .0)
        z[:]=np.maximum(z,0.)
        if not sole:
            # Shape the instep and sole, widen the front into a toe box.
            t=(y-lo[1])/sy
            x[:]=X+(x-X)*(1.28-.38*t)
            z[:]=z*(.50+.56*t)+(.012*h if k not in ('08','09','10','11','14') else 0)
            z[:]+=np.maximum(.0,.018*h*(1-abs(t-.71)*3))
        else:x[:]=X+(x-X)*1.12
    if k=='10' and n.startswith('BronzeMirror'):
        # Bring the shaft into the palm; the disk remains outside the fingers.
        if n.endswith('Handle'):
            y[:]+=.039-(z-.68)*.30
            z[:]=.716+(z-.681)*1.72
        else:
            y[:]+=.022;z[:]+=.074
    if k=='10' and n.startswith('Hand_L_') and 'Palm' not in n:
        y[:]+=.025*np.clip((.763-z)/.05,0,1)
        x[:]+=(.263-x)*.42*np.clip((.778-z)/.063,0,1)
    if k=='08' and n.startswith('Arm_'):
        side='l_' if '_L' in n else 'r_'
        sh=P[side+'sh'];wrist=P[side+'wrist']
        a=(z-lo[2])/sz
        x[:]+=np.sign(x)*.006*np.cos(128*z+13*y)
        z[:]+=.035*np.maximum(a-.75,0)*4.-.03*np.maximum(.19-a,0)*5
    if k=='08' and n=='Hand_L_LongPinkyNail':
        z[:]=hi[2]+(z-hi[2])*.15
    if k=='08' and n=='TinDraggedChain':z[:]=np.maximum(z,.002)
    if n.startswith('Eye_'):
        x[:]=X+(x-X)*1.13
        z[:]=Z+(z-Z)*(.68 if k in ('08','13') else .54)
        y[:]-=.0083
    if 'Lid_' in n or 'Lash_' in n:
        y[:]-=.010
    if 'Brow_' in n:
        y[:]-=.002
        z[:]=Z+(z-Z)*1.24
    if n.startswith(('UpperLip','LowerLip','MouthLine')):
        x[:]=X+(x-X)*1.1
        z[:]=Z+(z-Z)*1.35
    if n=='Head':
        # Retain the established family structure; soften the chin on these aged proxies.
        x[:]*=1+.144*np.exp(-((z-Z+.066)/.042)**2)
        z[:]+=.014*np.exp(-((z-lo[2])/.036)**2)
    if n in ('MouthCavity','MouthLine','LowerLip','UpperLip'): y[:]-=.003
    if n=='MouthCavity':y[:]-=.013
    if k=='10' and n=='YemSen':
        y[:]-=.013
    if 'Pelvis' in n:
        y[:]=Y+(y-Y)*.86
        z[:]-=.035
    if n in ('Torso','InnerTee') and k in ('01','08','10'):
        if n=='Torso': y[:]=Y+(y-Y)*.87
        if n=='InnerTee':
            y[:]-=.010;z[:]-=.035*np.clip(1-(z-lo[2])/.25,0.,1.)
    if n=='WaistBelt' and k=='10': y[:]-=.012
    if n=='YemSen' and k=='10': y[:]-=.0015
    if n in ('YemSen','InnerTee'):
        y[:]+=.061*np.clip((abs(x)-.041)/.053,0.,1.)
    if n in ('Windbreaker','AoTuThan'):
        y[:]-=.012*np.clip((-y-.03)/.035,.0,1.)
    if k=='01' and n.startswith('BagStrapF'):
        y[:]-=.008
    if k=='01' and n=='BagBody':
        x[:]-=.012
    if k=='08' and n.startswith('LimRoot_') and n[-1].isnumeric():
        mask=np.clip((z-1.84)/.26,0.,1.)
        x[:]+=mask*.06*np.sin(25*z)
        z[:]-=mask*.049
    if k=='08' and n.startswith('HuyetDu_Sleeve'):
        z[:]+=.049*np.clip((z-1.67)/.19,0.,1.)
    if k in ('01','10','08') and n=='HairCap':
        y[:]-=.002*np.cos(264*x+54*z)
    if k=='10' and n=='BronzeMirrorDisc':
        y[:]=Y+(y-Y)*.77+.016
    if 'PantLeg' in n:
        # Keep the legs connected to the pelvis and break up the cylindrical fall.
        blend=np.clip((z-lo[2])/sz,0,1)
        z[:]+=np.maximum(0.,blend-.65)*.13*h
        x[:]=X+(x-X)*(1.02+.065*np.cos(32*z+.5))
    if n=='BagStrapF':y[:]-=.011
    if kind=='cloth' and sz>.21:
        # Fine directed wrinkles with extra compression at the elbows and knees.
        cenX=0 if sx>.26 else X;cenY=0 if sy>.25 else Y
        theta=np.arctan2(x-cenX,y-cenY)
        amp=.0028*np.sin(theta*16+z*14)+.0017*np.sin(theta*26+z*21)
        amp+=.004*np.sin(z*86+theta*3)*np.exp(-((z-Z)/(.32*sz))**2)
        x[:]+=amp*np.sin(theta);y[:]+=amp*np.cos(theta)
        if k=='08' and 'HuyetDu' in n:
            z[:]-=np.clip(1-(z-lo[2])/.18,0,1)*np.abs(np.sin(52*theta))*.054
    if n.startswith('Brow') and k in ('01','04'):z[:]=Z+(z-Z)*1.32
    verts.foreach_set('co',coords.ravel())
    if kind=='trim':return
    if kind=='face':
        centered=coords-P['eye']
        uv=np.column_stack([.5+(centered@P['right'])/(P['dist']*7),.5+(centered@P['up'])/(P['dist']*10)])
    elif kind=='eye':
        uv=np.column_stack([.5+.95*(x-X)/sx,.5+.91*(z-Z)/sz])
    else:
        q={'metal':7,'hair':5,'skin':6,'cloth':3.4,'bark':3.8}[kind]
        uv=np.column_stack([q*(x+.63*y),q*(z+.20*y-.08*x)])
    if not mesh.uv_layers: mesh.uv_layers.new(name='Textile')
    loop_indices=np.empty(len(mesh.loops),dtype=np.int32);mesh.loops.foreach_get('vertex_index',loop_indices)
    mesh.uv_layers.active.data.foreach_set('uv',np.ascontiguousarray(uv[loop_indices],dtype=np.float32).ravel())
    mesh.update()


LINKS={'pelvis':('waist',None),'waist':('neck_base','pelvis'),'neck_base':('head_center','waist')}
for s in ('l_','r_'):
    for key,tip,parent in [('sh','elbow','waist'),('elbow','wrist',s+'sh'),('wrist','hand',s+'elbow'),
                           ('hip','knee','pelvis'),('knee','ankle',s+'hip'),('ankle','toe',s+'knee')]:
        LINKS[s+key]=(s+tip,parent)
def armature(k,name,P,col):
    arm=bpy.data.armatures.new(name+' · 15')
    ob=bpy.data.objects.new(name,arm);col.objects.link(ob)
    bpy.context.view_layer.objects.active=ob
    ob.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    for side in ('l_','r_'):
        P[side+'hand']=P[side+'wrist']+(P[side+'wrist']-P[side+'elbow']).normalized()*.12
        P[side+'toe']=P[side+'ankle']+Vector((0,-.13,-.04))
    for key,(tip,parent) in LINKS.items():
        b=arm.edit_bones.new(key)
        b.head=P[key];b.tail=P[tip]
        if parent:
            b.parent=arm.edit_bones[parent];b.use_connect=(b.head-b.parent.tail).length < .00001
    bpy.ops.object.mode_set(mode='OBJECT')
    arm.display_type='STICK'
    ob['id']=k
    ob['source']=f"storyboard/rig.json#{k}"
    ob['reference']='Lookdev_'+HEROES[k]+'.jpg' if k in HEROES else RIG[k]['solo']
    ob['height_m']=P['H']
    return ob
def refinements(k,col,P,meshes):
    """Small interlocking geometry to close the gaps on the original proxy."""
    orig={o.name.split('_',1)[1]:o for o in meshes}
    prefix=meshes[0].name.split('_')[0]+'_'
    def material(pattern):
        return next(o.data.materials[0] for n,o in orig.items() if re.search(pattern,n))
    h=P['H'];skin=material('^Neck$')
    def avg(part):
        vs=orig[part].data.vertices
        return np.asarray(sum((v.co for v in vs),Vector()))/len(vs)
    eye_l,eye_r=avg('Eye_L'),avg('Eye_R')
    P['eye']=(eye_l+eye_r)*.5
    P['dist']=np.linalg.norm(eye_l-eye_r)*.5
    P['right']=(eye_l-eye_r)/(2*P['dist'])
    P['up']=np.cross(P['right'],np.array([0.,1.,0.]))
    P['up']/=np.linalg.norm(P['up'])
    def build(label,trails,m,segments=8):
        verts=[];faces=[]
        for xyz,radii in trails:
            pts=[Vector(p) for p in xyz]
            prev=None
            for i,(p,r) in enumerate(zip(pts,radii)):
                direction=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized()
                a=direction.orthogonal().normalized() if prev is None else (prev-direction*direction.dot(prev)).normalized()
                b=direction.cross(a)
                prev=a
                index=len(verts)
                if not isinstance(r,tuple):r=r,r
                for j in range(segments):
                    theta=2*pi*j/segments
                    verts.append(p+a*cos(theta)*r[0]+b*sin(theta)*r[1])
                if i==0:faces.append(tuple(index+j for j in reversed(range(segments))))
                else:
                    for j in range(segments):
                        A=index+j;B=index+(j+1)%segments
                        faces.append((A-segments,B-segments,B,A))
            faces.append(tuple(index+j for j in range(segments)))
        mesh=bpy.data.meshes.new(prefix+label);mesh.from_pydata(verts,[],faces);mesh.update()
        for p in mesh.polygons:p.use_smooth=True
        mesh.materials.append(m)
        o=bpy.data.objects.new(prefix+label,mesh);col.objects.link(o)
        meshes.append(o)
    for side,s,sign in [('L','l_',1),('R','r_',-1)]:
        sh,el,wr=P[s+'sh'],P[s+'elbow'],P[s+'wrist']
        cuff=material('Sleeve_'+side)
        # Join the upper sleeve into the collar without changing the shoulder pivot.
        start=P['neck_base']+Vector((sign*h*.029,0,-.016*h))
        p=[start,start.lerp(sh,.42),start.lerp(sh,.78),sh.lerp(el,.085),sh.lerp(el,.18)]
        radii=[h*w for w in (.023,.031,.034,.030,.021)]
        build('Sleeve_'+side+'_Yoke',[(p,radii)],skin if k=='08' else cuff,12)
        palm=orig.get('Hand_'+side+'_Palm')
        if palm:
            center=sum([v.co for v in palm.data.vertices],Vector())/len(palm.data.vertices)
            build('Arm_'+side+'_Carpal',[([wr.lerp(el,.16),wr,wr.lerp(center,.55),center],
                   [h*.011,h*.0128,h*.0135,h*.009])],skin,12)
        if k=='08':
            trails=[]
            for j in range(9):
                path=[]
                for i in range(11):
                    t=i/10
                    angle=j*2*pi/9+t*.91
                    v=(sh.lerp(el,.075+t*.24) if j%2 else wr.lerp(el,t*.53))
                    v+=Vector((cos(angle),sin(angle),0))*h*(.037 if j%2 else .0134)
                    path.append(v)
                trails.append((path,[.0015+.007*sin(i*pi/10) for i in range(11)]))
            build('Arm_'+side+'_RootVeins',trails,material('LimRoot'),6)
        if k not in ('10','08','09','11','14'):
            # An outsole and toe box under the imported upper.
            a=P[s+'ankle']
            pts=[(a.x+sign*h*.006*t, a.y+h*(.042-.163*t),h*(.019+.002*sin(pi*t))) for t in (0,.05,.15,.35,.56,.72,.84,.94,.99)]
            widths=[.015,.021,.024,.025,.029,.032,.031,.025,.011]
            material_shoe=material('^Foot_'+side+'$')
            cube=[]
            rings=16
            for p,w in zip(pts,widths):
                for i in range(rings):
                    a0=2*pi*i/rings
                    cube.append((p[0]+w*h*cos(a0),p[1],max(.001,p[2]+h*.023*sin(a0))))
            fs=[]
            for i in range(len(pts)-1):
                for j in range(rings):
                    a0=i*rings+j; a1=i*rings+(j+1)%rings
                    fs.append((a0,a1,a1+rings,a0+rings))
            fs.append(tuple(reversed(range(rings))))
            fs.append(tuple(range(len(cube)-rings,len(cube))))
            name=prefix+'Foot_'+side+'_Welt'
            mesh=bpy.data.meshes.new(name);mesh.from_pydata(cube,[],fs);mesh.update()
            for p in mesh.polygons:p.use_smooth=True
            mesh.materials.append(material_shoe)
            obj=bpy.data.objects.new(name,mesh);col.objects.link(obj);meshes.append(obj)
        if k in ('10','08','09','11'):
            toes=[]
            ank=P[s+'ankle']
            for j in range(5):
                w=.0062*h*(1-j*.082)
                x=ank.x+sign*(j-1.44)*.0108*h
                y=ank.y-(.117-.0018*j)*h
                path=[(x,y+h*.03,.013*h),(x,y+h*.011,.011*h),(x,y,.009*h),(x,y-h*.003,.008*h)]
                toes.append((path,[w*.75,w,w*.87,w*.24]))
            build('Foot_'+side+'_Digits',toes,skin,9)
    if k in ('08','10','09','01'):
        strands=[]
        rng=np.random.default_rng(int(k))
        center=P['head_center']; H=h-center.z
        for sig in (-1,1):
            for j in range(24):
                x=rng.uniform(.69,.845);drag=rng.uniform(-.012,.019)
                y=rng.uniform(-.59,.28);phase=rng.uniform(0,pi*2)
                path=[]
                length=rng.uniform(.34,.67) if k!='01' else rng.uniform(.056,.092)
                for i in range(17):
                    t=i/16
                    if k=='01':
                        v=Vector((sig*H*(x-.40-.23*t),-H*(.23+.64*sin(t*pi*.47)),H*(1.01-.64*t)))
                    else:
                        v=Vector((sig*H*(x+.29*t-.20*exp(-12*t)),H*y+drag*t,H*.64-length*t))
                    v.x+=.007*sin(phase+t*8)*t
                    v.y+=.006*sin(phase+t*6)
                    if k=='08':v.y+=.08*t
                    path.append(v+center)
                strands.append((path,[.00025+.003*(1-(i/16)**2) for i in range(17)]))
        build('Hair_Wisps',strands,material('HairCap'),5)
    if k=='10':
        lip=avg('MouthLine')
        pts=[lip+np.array([x,-.005,.0018*abs(x/.018)]) for x in np.linspace(-.017,.017,9)]
        build('Mouth_Enamel',[(pts,[.0007,.0025,.003,.0034,.0035,.0034,.003,.0025,.0007])],material('HairCap'),7)
    if k=='08':
        lip=avg('MouthCavity')
        teeth=[]
        for i in range(-3,4):
            p=lip+np.array([i*.0053,-.025+.002*abs(i),.0085])
            teeth.append(([p,p+np.array([0,0,-.003]),p+np.array([0,.0005,-.005-.002*cos(i*2)])],[.001,.002,.0018]))
        build('Mouth_Tooth',teeth,material('LongPinkyNail'),6)
    if k=='08':
        # Diverging rootlets curl down across the collarbone, never the scalp.
        trails=[]
        for sig in (-1,1):
            for j in range(6):
                path=[]
                for i in range(17):
                    u=i/16
                    z=1.69-j*.063+.036*sin(pi*u)-.059*u+.005*sin(u*11-j*.8)+.015*sin(j*1.7+sig)*u
                    path.append((sig*(.018+u*(.195-.009*j)),-.205-.036*sin(pi*u)-.016*cos(5*u+j),z))
                trails.append((path,[.003+.013*sin(pi*(.09+i/18)) for i in range(17)]))
            for j in range(9):
                path=[]
                for i in range(15):
                    t=i/14
                    path.append((sig*(.011*j+.024*sin(t*6+j*.7)+.12*t*t*cos(1.4*j+sig)),-.215-.037*t+.028*cos(5*t+j),1.56-.019*j-(.16+.27*abs(sin(j*3.5+sig)))*t))
                trails.append((path,[.0004+.009*(1-i/14) for i in range(15)]))
        build('LimRoot_Ribs',trails,material('LimRoot'),8)
    if k=='01':
        # Lift the bag strap out of the windbreaker and carry it up over the shoulder.
        strap=orig['BagStrapF']
        for v in strap.data.vertices:
            p=v.co
            p.y=min(p.y,-.136-.027*sin((p.z-.82)*pi/.63)) if .87<p.z<1.36 else p.y-.019
        for n,obj in orig.items():
            if n.startswith('Lantern'):
                for v in obj.data.vertices:v.co.z+=.017
            if n.startswith('Hand_L_') and not ('Palm' in n or 'Thumb'in n):
                for v in obj.data.vertices:
                    amt=smooth((-v.co.y-.425)/.074)
                    v.co.z-=.025*amt;v.co.y+=.054*amt
    if k=='10':
        rim=[]
        for rad in (.050,.055):
            pts=[(.259+rad*cos(j*pi/24),-.255,.867+rad*sin(j*pi/24)) for j in range(49)]
            rim.append((pts,[.0017]*len(pts)))
        build('BronzeMirror_Rim',rim,material('BronzeMirrorDisc'),7)
def weights(o,P,arm):
    n=o.name.split('_',1)[1]
    s='l_' if re.search(r'_L($|_)',n) else 'r_'
    h=P['H']
    groups={}
    def attach(v,key,w=1.):
        if w<=0:return
        if key not in groups: groups[key]=o.vertex_groups.new(name=key)
        groups[key].add([v.index],min(1.,w),'REPLACE')
    def bend(v,key1,key2,t):
        blend=smooth(t)
        attach(v,key1,1-blend);attach(v,key2,blend)
    vdir=(P[s+'wrist']-P[s+'sh']).normalized()
    # Bind props to the hand which actually carries them. Two-hand props share both bones.
    for v in o.data.vertices:
        p=v.co;t=p.z/h
        if re.search('Arm_|Sleeve_',n):
            bend(v,s+'sh',s+'elbow',.5+(p-P[s+'elbow']).dot(vdir)/(.094*h))
        elif re.search('Hand_|Jade|Pinky',n):attach(v,s+'wrist')
        elif 'Leg_' in n:bend(v,s+'knee',s+'hip',.5+(p.z-P[s+'knee'].z)/(.1*h))
        elif re.search('Foot_|Ankle|Clog',n):attach(v,'r_ankle' if 'Ankle' in n else s+'ankle')
        elif 'TinDraggedChain' in n:
            if p.z<P['l_wrist'].z:bend(v,'pelvis','l_wrist',p.z/P['l_wrist'].z)
            else:bend(v,'waist','l_wrist',1-(p.z-P['l_wrist'].z)/(.32*h))
        elif re.search('Lantern|BronzeMirror|GiaPha|MedBox|MedicineBox|CarvingNail|MoGo|MoSlit',n):attach(v,'l_wrist')
        elif re.search('Key(Ring|Teeth|Stem)|Cassette|RecButtons|RecWindow|Reel|Cane|Bell|SilverBracelet',n):attach(v,'r_wrist')
        elif re.search('Rice|Basket|Draw|TinBox',n):bend(v,'l_wrist','r_wrist',.5)
        elif 'FloorHair' in n:bend(v,'waist','neck_base',(t-.66)/.23)
        elif o.get('head_detail',False) or re.search('Nose|Cheek|Pupil|Iris|TeethFace|Philtrum|Face_|Jaw|Nostril|Head|Ear_|Eye|Lid|Lip|Hair|Brow|Lash|Mouth|Bang|Whisker|Chin|Glasses|Temple|Turban|Beard|Mustache|Bun|Lock|FaceDrape|Curtain|SideSweep|BobBack|Plum|TramGo|BridgeThread|SilverSide|Pin|Clip|BotDo|Birthmark|Stitch|Lens|Spectacle',n):attach(v,'neck_base')
        elif 'Neck' in n:bend(v,'waist','neck_base',(t-.80)/.065)
        elif t<.48 and re.search('Ao|Vay|WaxDrop|Trim',n):
            w=.68*smooth((.48-t)/.26)
            attach(v,'pelvis',1-w)
            left=smooth((p.x/h+.055)/.11)
            attach(v,'l_hip',left*w);attach(v,'r_hip',(1-left)*w)
        else:bend(v,'pelvis','waist',(t-.51)/.17)
    o.parent=arm
    mod=o.modifiers.new('Pose','ARMATURE');mod.object=arm
    assert min(len(v.groups) for v in o.data.vertices)>0,o.name
def clips(arm,k,P):
    # Cyclic poses and a per-actor action. For chapter beats the runtime also
    # has the original shot-specific pose curves in storyboard/stage.js.
    names=['Idle','Walk','Gesture']
    bones=arm.pose.bones
    for label,frames in zip(names,(72,30,54)):
        data=arm.animation_data_create()
        data.action=act=bpy.data.actions.new(label)
        act.use_fake_user=True
        for f in range(0,frames+1,3):
            t=f/frames
            phase=t*2*pi
            pulse=sin(phase);beat=sin(pi*t)**2
            bend=.017*pulse
            roll,yaw,twist,nod=.0,.064*pulse,.0,.016*beat
            lift=.0
            l=r=le=re=step=.0
            if label=='Walk':
                step=pulse*({'08':.34,'09':.18,'10':.0,'13':.21,'14':.23}.get(k,.31))
                lift=.008*abs(pulse)
                bend=.068+.014*cos(phase*2)
                twist=-step*.32
                l,r=-step*.44,step*.65
                if k=='10':
                    bend=roll=yaw=nod=0
                    lift=.016*beat  # Glide rather than footfall when out of view.
            elif label=='Gesture':
                nod=.19*beat;twist=.12*pulse
                if k=='01':r=1.06*beat;re=.34*beat;l=.095*pulse
                if k=='02':bend=.34*beat;nod=.37*beat;r=.32*beat;re=.18*beat
                if k=='03':bend=.29*beat+.058*beat*sin(phase*3);nod=.37*beat
                if k=='04':r=.34*beat;re=.15*beat;yaw=.22*beat
                if k=='05':l=r=.09*beat;le=re=.09*beat;roll=-.14*beat
                if k=='06':r=.08*beat;re=.08*beat;nod=-.16*beat;yaw=-.36*beat
                if k=='07':r=.16*beat;re=.38*abs(sin(phase*1.5))*beat;nod=-.13*beat
                if k=='08':r=.86*beat;re=.18*sin(phase*3)*beat;roll=.26*beat;bend=.28*beat
                if k=='09':l=.45*beat;le=.32*beat;twist=-.25*beat
                if k=='10':l=.58*beat;le=.61*beat;twist=-.29*beat;yaw=.44*beat
                if k=='11':l=r=.065*pulse;le=re=.16*beat;bend=.21*beat
                if k=='12':r=.15*beat;re=-.29*beat;bend=.27*beat;nod=.35*beat
                if k=='13':roll=.23*beat;yaw=-.8*beat;nod=-.15*beat
                if k=='14':roll=.28*beat;yaw=.61*beat;bend=.21*beat
            if k in ('03','05','11'):l=r=.5*(l+r);le=re=.5*(le+re)
            # Stagger anticipation, transfer of weight and recovery.
            shift=0.
            if label=='Idle':
                shift=.0065*sin(phase)*float(k!='10')
                yaw=.046*sin(phase+.38)+.018*sin(2*phase)
                roll=.012*sin(phase-.4)
                nod=.013*cos(phase-.65)
                bend=.010*sin(phase-.2)
                if k=='08':roll+=.095+.029*sin(phase);nod+=.033*sin(phase*2+.5)
                if k=='10':yaw*=.27;roll=nod=bend=0
            if label=='Walk' and k!='10':
                shift=.034*cos(phase)
                roll=.021*cos(phase-.41)
                lift=.016*cos(phase)**2
                yaw=.042*sin(phase+.4);nod=-bend*.45
            if label=='Gesture':
                early=sin(pi*min(1,t*1.23))**2
                lag=sin(pi*max(0,(t-.12)/.88))**2
                if k in ('01','08','10'):
                    yaw+=(-.21 if k!='10' else .24)*(early-lag)
                    nod-=.09*early
                    shift=(-.018 if k!='10' else .012)*beat
                    if k=='08':
                        twist-=.29*early
                        re+=.27*(early-lag)
                    if k=='01':re+=.23*(early-lag)
                    if k=='10':le+=.33*(lag-early)
            def key(name,x=0,y=0,z=0):
                b=bones[name]
                rot=b.bone.matrix_local.to_quaternion()
                q=Quaternion((1,0,0),x)@Quaternion((0,1,0),y)@Quaternion((0,0,1),z)
                b.rotation_quaternion=rot.inverted()@q@rot
                b.keyframe_insert('rotation_quaternion',frame=f+1,group=name)
            key('waist',bend,0,twist);key('neck_base',nod,roll,yaw);key('pelvis')
            for side,forward,upper,lower,sign in [('l_',step,l,le,1),('r_',-step,r,re,-1)]:
                key(side+'sh',-upper,0,0)
                key(side+'elbow',-lower)
                key(side+'wrist',upper+lower-bend if side=='l_' and k in ('01','14') else 0)
                flex=.35*max(0,-cos(phase)*sign)**2 if label=='Walk' and k!='10' else 0.
                key(side+'hip',-forward-.5*flex);key(side+'knee',flex);key(side+'ankle',forward-.5*flex)
            bones['pelvis'].location=bones['pelvis'].bone.matrix_local.to_quaternion().inverted()@Vector((shift,0,lift))
            bones['pelvis'].keyframe_insert('location',frame=f+1,group='pelvis')
        data.action=None
        track=data.nla_tracks.new()
        track.name=label
        track.strips.new(label,1,act)
        track.mute=True
        for b in bones:b.matrix_basis=Matrix.Identity(4)
def readglb(f):
    with open(f,'rb') as fp:
        fp.seek(12);n,typ=struct.unpack('<II',fp.read(8))
        assert typ==0x4E4F534A
        return json.loads(fp.read(n))
def actor(k,tmp):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    scene.render.fps=30
    f=RIG[k]['file']
    path=ROOT/'exports/characters'/f
    src=readglb(path)
    bpy.ops.import_scene.gltf(filepath=str(path))
    bpy.context.view_layer.update()
    meshes=[o for o in scene.objects if o.type=='MESH']
    for o in meshes:
        matrix=o.matrix_world.copy()
        o.parent=None
        o.matrix_world=Matrix.Identity(4)
        o.data.transform(matrix)
    for o in list(scene.objects):
        if o.type!='MESH':bpy.data.objects.remove(o,do_unlink=True)
    col=bpy.data.collections.new(Path(f).stem)
    scene.collection.children.link(col)
    head=next(o for o in meshes if o.name.endswith('_Head'))
    portrait=head.data.materials[0].copy()
    portrait.name=head.data.materials[0].name+'_Portrait'
    head.data.materials[0]=portrait
    for m in bpy.data.materials:
        if m.users and m.use_nodes:surface(m,k)
    P={key:xyz(v) if type(v)==list else v for key,v in RIG[k].items()}
    arm=armature(k,Path(f).stem,P,col)
    refinements(k,col,P,meshes)
    for o in meshes:
        for c in list(o.users_collection):c.objects.unlink(o)
        col.objects.link(o)
        reshape(o,k,P)
    face_detail.refine(k,col,P,meshes)
    wardrobe.refine(k,col,P,meshes)
    if k=='01':
        lantern=next(o for o in meshes if o.name.endswith('LanternGlobe'))
        m=lantern.data.materials[0]
        change(m,'Alpha',.29);change(m,'Emission Strength',.32)
        change(m,'Roughness',.28);m.surface_render_method='BLENDED'
        # A separate flame gives the glass a translucent amber edge and a hot core.
        bpy.ops.object.select_all(action='DESELECT')
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=14,location=(.327,-.392,.926))
        wick=bpy.context.object
        wick.name='Minh_LanternFlame'
        wick.scale=(.012,.012,.027)
        bpy.ops.object.transform_apply(location=True,rotation=False,scale=True)
        for v in wick.data.vertices:
            t=(v.co.z-.926)/.027
            v.co.x=.327+(v.co.x-.327)*(1-.45*t)+.004*t*t
            v.co.y=-.392+(v.co.y+.392)*(1-.45*t)
        flame=bpy.data.materials.new('Đèn · lõi lửa')
        flame.use_nodes=True
        change(flame,'Emission Color',(1,.51,.15,1));change(flame,'Emission Strength',7.5)
        wick.data.materials.append(flame)
        for c in list(wick.users_collection):c.objects.unlink(wick)
        col.objects.link(wick);meshes.append(wick)
    for o in meshes:
        if not col.objects.get(o.name):col.objects.link(o)
        weights(o,P,arm)
        performance.secondary(o,k,P)
    clips(arm,k,P)
    scene.frame_set(1)
    bpy.context.view_layer.update()
    out=tmp/f
    bpy.ops.export_scene.gltf(filepath=str(out),export_format='GLB',export_image_format='AUTO',
        export_morph=True,export_morph_normal=True,export_animations=True,export_animation_mode='NLA_TRACKS',export_frame_step=3,
        export_force_sampling=True,export_rest_position_armature=True,export_extras=True,
        export_frame_range=False,export_tangents=False,export_optimize_animation_size=True)
    data=readglb(out)
    check={n['name'] for n in src['nodes'] if 'mesh'in n}-{n['name'] for n in data['nodes'] if 'mesh'in n}
    assert not check,check
    assert len(data['skins'][0]['joints'])==15
    names=[a['name'] for a in data['animations']]
    assert set(names)=={'Idle','Walk','Gesture'},names
    assert all('skin'in n for n in data['nodes'] if 'mesh'in n)
    assert len(data['images'])>=3
    for o in meshes:performance.animate(o,k)
    for a in bpy.data.actions:a.name=k+'_'+a.name
    for t in arm.animation_data.nla_tracks:t.mute=t.name!='Idle'
    bpy.data.libraries.write(str(tmp/(k+'.blend')),{col},compress=True)
    os.replace(out,OUT/f)
    stat=dict(id=k,file=f,meshes=len(meshes),vertices=sum(len(o.data.vertices) for o in meshes),
              bones=15,targets={n:sum(n in m.get('extras',{}).get('targetNames',[]) for m in data['meshes']) for n in ('Blink','Speak','Draft','Lag')},textures=len(data['images']),animations=names,
              birthmark=any('BotDo_Birthmark' in o.name for o in meshes),
              huyetDu=any('HuyetDu' in o.name for o in meshes),bytes=(OUT/f).stat().st_size)
    print('VERIFIED',stat,flush=True)
    return stat


def studio(tmp,records):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    scene.name='Ngũ Gian Âm Trạch · 14 tạo hình'
    scene.render.fps=30
    scene.frame_end=72
    arms={}
    for record in records:
        k=record['id']
        with bpy.data.libraries.load(str(tmp/(k+'.blend')),link=False) as (source,target):
            target.collections=source.collections
        col=target.collections[0]; scene.collection.children.link(col)
        arm=next(o for o in col.objects if o.type=='ARMATURE')
        arms[k]=arm
    scene.world=bpy.data.worlds.new('Than chì')
    scene.world.use_nodes=True
    bg=next(n for n in scene.world.node_tree.nodes if n.type=='BACKGROUND')
    bg.inputs[0].default_value=(.055,.077,.109,1)
    bg.inputs[1].default_value=.55
    scene.render.engine='CYCLES'
    scene.cycles.samples=5;scene.cycles.use_denoising=True;scene.cycles.max_bounces=3
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format='JPEG';scene.render.image_settings.quality=94
    scene.render.film_transparent=False
    scene.view_settings.view_transform='AgX'
    scene.view_settings.look='AgX - Medium High Contrast'
    scene.view_settings.exposure=-.03
    studio=bpy.data.collections.new('Ánh sáng và máy ảnh')
    scene.collection.children.link(studio)
    def face(o,target):
        o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
    with bpy.data.libraries.load(str(OUT/'Lighting.blend'),link=False) as (src,dst):
        dst.collections=['Đèn chân dung 02']
    studio.children.link(dst.collections[0])
    assert len(dst.collections[0].objects)==20
    def camera(name,pos,target,span):
        data=bpy.data.cameras.new(name)
        cam=bpy.data.objects.new(name,data);studio.objects.link(cam)
        cam.location=pos;face(cam,target)
        data.type='ORTHO';data.ortho_scale=span
        return cam
    def plane(label,z,y,wall=False):
        mesh=bpy.data.meshes.new(label)
        mesh.from_pydata([(-18,-10,0),(18,-10,0),(18,10,0),(-18,10,0)],[],[(0,1,2,3)])
        ground=bpy.data.objects.new(label,mesh)
        studio.objects.link(ground);ground.location=(0,y,z)
        if wall: ground.rotation_euler.x=pi/2
        m=bpy.data.materials.new(label)
        m.use_nodes=True;mesh.materials.append(m)
        change(m,'Base Color',(.012,.018,.023,1) if wall else (.018,.023,.027,1))
        change(m,'Roughness',.89 if wall else .53)
        bs=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
        noise=m.node_tree.nodes.new('ShaderNodeTexNoise')
        noise.inputs['Scale'].default_value=38;noise.inputs['Detail'].default_value=6
        noise.location=(-760,-100)
        bump=m.node_tree.nodes.new('ShaderNodeBump')
        bump.inputs['Strength'].default_value=.31
        bump.inputs['Distance'].default_value=.04
        bump.location=(-440,-140)
        m.node_tree.links.new(noise.outputs[0],bump.inputs['Height'])
        m.node_tree.links.new(bump.outputs[0],bs.inputs['Normal'])
    plane('Sàn đá',-.002,0);plane('Phông studio',0,2.4,True)
    # Bounce on Minh's curled fingers and sleeve, locked to his wrist.
    lamp=bpy.data.lights.new('Dầu lạc','POINT')
    lamp.energy=1.32;lamp.color=(1,.49,.14);lamp.shadow_soft_size=.074
    ob=bpy.data.objects.new(lamp.name,lamp)
    studio.objects.link(ob)
    ob.parent=arms['01'];ob.parent_type='BONE';ob.parent_bone='l_wrist'
    bpy.context.view_layer.update()
    ob.matrix_world=Matrix.Translation((.327,-.392,.932))
    line=camera('Tỷ lệ 14 nhân vật',(0,-12,1.59),(0,0,1.13),15.35)
    hero=camera('Minh · Hào · Lụa',(0,-7,1.47),(0,0,1.14),4.27)
    def lineup():
        for idx,k in enumerate(arms):
            a=arms[k]
            a.location=((idx-6.5)*.98+(-.23 if idx<7 else .0 if idx==7 else .57),0,0)
            a.rotation_euler.z=-.105
        scene.camera=line
        scene.render.resolution_x=3200;scene.render.resolution_y=608
        scene.frame_set(1)
    lineup()
    scene['Hướng dẫn']='Đổi rãnh NLA trên từng bộ xương. Idle là chờ, Walk là bước tại chỗ, Gesture là cử chỉ riêng.'
    if (OUT/'Cast.blend').exists():
        bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Cast.blend'),compress=True)
    def render(filename):
        scene.render.filepath=str(OUT/filename)
        bpy.ops.render.render(write_still=True)
    render('lineup.jpg')
    for k,a in arms.items():
        a.location.x={'01':-1.37,'08':-.09,'10':1.31}.get(k,32.)
        a.rotation_euler.z={'01':.23,'08':-.13,'10':-.21}.get(k,0)
    scene.camera=hero;scene.frame_set(1)
    scene.render.resolution_x=1480;scene.render.resolution_y=969;scene.cycles.samples=10
    render('anchors.jpg')
    for k in HEROES:
        a=arms[k]
        for tr in a.animation_data.nla_tracks:tr.mute=tr.name!='Gesture'
    scene.frame_set(28)
    render('gestures.jpg')
    for k in HEROES:
        a=arms[k]
        for tr in a.animation_data.nla_tracks:tr.mute=tr.name!='Idle'
    scene.frame_set(1)
    scene.render.resolution_x=scene.render.resolution_y=776
    for k in ('01','08','10'):
        a=arms[k]
        x=a.location.x; z=RIG[k]['head_center'][1]
        scene.camera=camera('Chân dung '+k,(x+.55,-3.5,z+.04),(x,0,z-.063),.48 if k!='08' else .54)
        render('portrait-'+k+'.jpg')
def main():
    subset=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    with tempfile.TemporaryDirectory() as d:
        tmp=Path(d)
        order=list(HEROES)+sorted(set(RIG)-set(HEROES))
        records=sorted([actor(k,tmp) for k in (subset or order)],key=lambda r:r['id'])
        if subset:return
        assert [r['id'] for r in records if r['birthmark']]==['01','04','05','09']
        assert [r['id'] for r in records if r['huyetDu']]==['08']
        (OUT/'audit.json').write_text(json.dumps(records,indent=2,ensure_ascii=False),'utf8')
        studio(tmp,records)
if __name__=='__main__':main()

