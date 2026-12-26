"""Portrait pass for cast 02. Blender 4.5 in background, called by build.actor.

Local millimetres in each actor's head pose, Z=0 through the two canthi,
positive X toward anatomical left. Existing GLB node names are stable.
"""
import bpy
import numpy as np
from mathutils import Euler
from math import pi

# Reference rotations in scripts/characters/batch{1,2,3}_characters.py
POSE = [(0, 0, 0), (-3, 0, 0), (2, 0, 0), (-6, 0, 8), (2, -3, 0),
        (4, 0, 0), (6, 0, 0), (9, 0, -5), (-10, 8, 0), (-8, -5, 0),
        (-5, 0, 0), (2, 0, 6), (0, 0, 0), (-4, 0, 0), (4, 7, 8)]
# Skin response in display RGB, softened to account for the wet forehead.
PALETTE = ('', 'c29a7e','bc9378','ba9780','c79b7b','d9bea8','be9071',
           'd8a98a','846955','b9b7a8','d4d5d3','cfa88c','c2b9af','b8a592','b89072')
# Orbital width, jaw, nasal width and chin block shared between related actors.
BONES = {
    'HungMinh': (31.7, .929, 1.02, .966), 'HaoTin': (30.7, .896, .92, .98),
    '02': (32, 1.13, 1.09, 1.02), '03': (30, .96, 1.10, 1.00),
    '05': (33, .96, .82, .88), '06': (32.3, 1.14, 1.12, 1.02),
    '08': (31, .91, .94, 1.035), '10': (31, .86, .87, .97),
    '11': (32.4, .94, .88, .93), '12': (30, .94, 1.01, 1.02),
    '13': (30.3, .86, 1.1, 1.04), '14': (32, 1.12, 1.14, .98),
}


def rgb(code):
    return np.array(tuple(bytes.fromhex(code))) / 255.


def image(label, data, raw=False):
    h, w = data.shape[:2]
    im = bpy.data.images.new(label, w, h, alpha=False)
    if raw:
        im.colorspace_settings.name = 'Non-Color'
    im.pixels.foreach_set(np.dstack((np.clip(data, 0., 1.), np.ones((h,w)))).astype('f').ravel())
    im.update()
    im.pack()
    return im


def pbr(mat, color, rough=.62, relief=None, glow=0., subsurface=0., spec=.28):
    mat.use_nodes = True
    mat.use_backface_culling = False
    graph = mat.node_tree
    shader = next(n for n in graph.nodes if n.type == 'BSDF_PRINCIPLED')
    for n in list(graph.nodes):
        if n.type in ('TEX_IMAGE', 'NORMAL_MAP'):
            graph.nodes.remove(n)
    inputs = shader.inputs
    inputs['Roughness'].default_value = rough
    inputs['Metallic'].default_value = 0.
    inputs['Coat Weight'].default_value = 0.
    inputs['Coat Roughness'].default_value = .48
    inputs['Specular IOR Level'].default_value = spec
    inputs['Subsurface Weight'].default_value = subsurface
    inputs['Subsurface Scale'].default_value = .0016
    inputs['Emission Strength'].default_value = glow
    if isinstance(color, str):
        color = rgb(color)
    if color.ndim == 1:
        inputs['Base Color'].default_value = (*(((color + .055) / 1.055) ** 2.4), 1)
    else:
        albedo = graph.nodes.new('ShaderNodeTexImage')
        albedo.location = (-830, 240)
        albedo.image = image(mat.name + ' • color', color)
        graph.links.new(albedo.outputs[0], inputs['Base Color'])
        if glow:
            graph.links.new(albedo.outputs[0], inputs['Emission Color'])
    if relief is not None:
        gy, gx = np.gradient(relief)
        normals = np.stack((-gx, -gy, np.ones_like(gx)), -1)
        normals *= .5 / np.linalg.norm(normals, axis=2, keepdims=True)
        source = graph.nodes.new('ShaderNodeTexImage')
        source.location = (-830, -120)
        source.image = image(mat.name + ' • relief', normals + .5, True)
        n = graph.nodes.new('ShaderNodeNormalMap')
        n.location = (-480, -120)
        graph.links.new(source.outputs[0], n.inputs['Color'])
        graph.links.new(n.outputs[0], inputs['Normal'])
    return mat


def grid(cols, rows):
    return np.meshgrid(np.linspace(0,1,cols), np.linspace(0,1,rows))


def bell(x):
    return np.exp(-x*x)


def ease(x):
    t = np.clip(x, 0, 1)
    return t*t*(3-2*t)


def spline(t, knots):
    """Piecewise cubic, nearly uniform spacing except for the skull profile."""
    a = np.asarray(knots, float).T
    u = a[0]
    n = np.clip(np.searchsorted(u,t)-1, 0, len(u)-2)
    h = u[n+1]-u[n]
    f = np.clip((t-u[n])/h, 0, 1)
    for y in a[1:]:
        tangent = np.gradient(y,u)
        yield (y[n]*(1-f)**2*(1+2*f) + y[n+1]*f*f*(3-2*f)
               + h*f*(1-f)*((1-f)*tangent[n] - f*tangent[n+1]))


def refine(k, col, P, meshes):
    num = int(k)
    family = 'HungMinh' if k in ('01','04') else 'HaoTin' if k in ('07','09') else k
    orbit, jaw, nose, chin = BONES[family]
    ghost, timber = k == '10', k == '08'
    soft = k in ('05','10','11')
    age = {'02':.72,'03':1.35,'06':.74,'08':1.6,'12':.85,'13':1.,'14':.92}.get(k,0.)
    hollow = {'01':.24,'04':.24,'03':.6,'05':-.7,'06':-.44,'07':-.35,'08':1.45,
              '09':.72,'10':.10,'11':-.5,'12':.36,'13':.88,'14':-.18}.get(k,0.)
    rnd = np.random.default_rng(num + 441)
    objs = {obj.name.split('_',1)[1]:obj for obj in meshes}
    prefix = objs['Head'].name[:-4]
    def mat(name):
        return objs[name].data.materials[0]

    def fresh(name, color, rough=.68):
        return pbr(bpy.data.materials.new(prefix+name), color, rough)

    center = np.array(P['head_center'])
    unit = (P['H']-center[2])/112
    rotation = np.array(Euler(np.radians(POSE[num]), 'XYZ').to_matrix())
    def world(xyz):
        return center + ((xyz + np.array([0.,0.,3.])) * unit) @ rotation.T

    def patch(name, xyz, material, uv=None, flip=False):
        """One or many parametric patches, with a single draw per material."""
        if isinstance(xyz, tuple):
            xyz = np.stack(np.broadcast_arrays(*xyz), axis=-1)
        rows, cols = xyz.shape[-3:-1]
        coords = world(xyz.reshape(-1,3))
        index = np.arange(len(coords)).reshape(-1,rows,cols)[:,:-1,:-1].ravel()
        polys = index[:,None] + np.array([0,1,cols+1,cols])
        if flip:
            polys = polys[:,::-1]
        if name in objs:
            obj = objs[name]
            m = obj.data
            m.clear_geometry()
            m.materials.clear()
        else:
            m = bpy.data.meshes.new(prefix+name)
            obj = bpy.data.objects.new(prefix+name,m)
            col.objects.link(obj)
            objs[name] = obj
            meshes.append(obj)
        m.from_pydata(coords.tolist(), [], polys.tolist())
        m.materials.append(material)
        m.polygons.foreach_set('use_smooth', np.ones(len(polys),dtype=bool))
        if uv is not None:
            values = np.stack(np.broadcast_arrays(*uv), -1).reshape(-1,2)
            layer = m.uv_layers.new(name='Portrait')
            layer.data.foreach_set('uv', values[polys].astype('f').ravel())
        m.update()
        return obj

    def morph(obj, name, delta):
        value = np.broadcast_arrays(*delta)
        offsets = np.stack(value, -1).reshape(-1,3)
        if obj.data.shape_keys is None:
            obj.shape_key_add(name="Basis")
        key = obj.shape_key_add(name=name,from_mix=False)
        co = np.empty(3*len(key.data),dtype='f')
        obj.data.vertices.foreach_get('co',co)
        key.data.foreach_set('co', (co.reshape(-1,3)+unit*offsets @ rotation.T).astype('f').ravel())

    # Front/back skull silhouette, chin projects forward of the neck.
    profile = [(-110,.1,72,-71), (-108,15,83,-49), (-104,26,88,-30),
               (-96,39,90,-3), (-86,50,89,19), (-77,56,91,40), (-67,59,93,58),
               (-56,61,94,74), (-44,64,93,86), (-29,68,91,94), (-15,71,90,98),
               (0,70,90,101), (17,69,91,103), (34,70,90,102), (50,69,86,98),
               (65,66,79,91), (80,59,67,79), (94,47,48,62), (103,30,27,43),
               (108,14,8,23), (109,.1,-7,7.5)]

    def skull(z):
        w, front, back = spline(z / np.where(z<0, chin, 1.), profile)
        w *= 1 + (jaw-1)*bell((z+76)/32) - .065*hollow*bell((z+48)/22) - .031*bell((z-14)/18)
        return w, front, back

    def surface(x,z):
        w, f, b = skull(z)
        side = np.clip(abs(x)/np.maximum(.1,w),0,1)
        arc = np.sqrt(1.-side*side)
        # Anterior facial plane is flatter than the occiput.
        mask = ease((z+108)/20)*ease((95-z)/35)
        y = -f + (1-arc) * (.5*(f+b)) * (1-.57*mask*arc**1.38)
        a = abs(x)
        def g(x0,z0,rx,rz):
            return bell((a-x0)/rx)*bell((z-z0)/rz)
        y += (8.6+age*2.5+max(0,hollow)*2.9+(2.5 if ghost else 0))*g(orbit,1,19,12)
        y -= (4.7 if soft else 6.3)*g(27,14+.09*a,25,8.4)
        y += 2.1*g(55,13,14,15)
        y -= (7.1+max(0,hollow)*1.9)*g(40,-20,22,15)
        y -= 1.95*g(orbit,-9,13,3.2)
        y += 1.2*g(29,-13+.013*(a-32)**2,12,2.1)
        y += hollow*10.6*g(47,-49,18,20)
        y -= (1.7 if soft else 3)*g(0,-68,26,15)
        y += 2.5*g(0,-80,16,4.5)
        y -= 2.1*g(0,-94,23,10)
        # Columella, bridge, wings, nostril rims and philtrum.
        height = .88 if soft else 1.03
        n = a / nose
        j = z / (.87 if k=='05' else .95 if soft else 1)
        def nasal(x0,z0,rx,rz):
            return bell((n-x0)/rx)*bell((j-z0)/rz)
        y -= height*(12*nasal(0,-19,9.8,27) + 15*nasal(0,-36,10.4,9.2)
                     + 5.6*nasal(0,-42,4,7) + 9.5*nasal(12,-40,5.3,6.4))
        y += height*(3.4*nasal(9,-44+.13*n,4.1,2.25) + 1.8*nasal(18,-40,2.3,7))
        if family == 'HungMinh' or ghost:
            y -= 2.6*nasal(13,-39,4.8,5.7)
            y += 1.18*nasal(17.5,-39.7,1.86,4.7)
            y += .93*g(0,-52,3.4,6.1)
            y -= 1.36*g(4.8,-52.8,2.1,6.2)
            y -= 1.05*g(0,-34,6,4.6)
        y -= 1.2*g(4.4,-52,2.6,7)
        y += (.8+age*1.55)*g(18-(z+42)*.42,-55,2.8,16)
        if timber:
            y += 12*g(2,-70,22,11) + 2.3*np.sin(.51*x+.085*z)*np.cos(.11*z)*g(30,-40,40,60)
        return y

    def skin_uv(x,z):
        return .5+x/180, .5+z/246

    def skin_map(size):
        u,v = grid(size,size)
        x,z = (u-.5)*180, (v-.5)*246
        a = abs(x)
        def g(x0,z0,rx,rz):
            return bell((a-x0)/rx)*bell((z-z0)/rz)
        def noise(n):
            # Periodic bandlimited fields for mottling, cork and fine pores.
            f = np.fft.fft2(rnd.normal(size=(n,n)))
            pad = (size-n)//2
            field = np.fft.ifft2(np.fft.ifftshift(np.pad(np.fft.fftshift(f), pad))).real
            return field / field.std()
        base,mid,fine = noise(18), noise(64), noise(142)
        grain = rnd.normal(size=z.shape)
        sockets = g(orbit,2,20,11)
        bags = g(orbit,-9+.012*(a-31)**2,16,7)
        cheek = g(43,-28,20,12)
        muzzle = g(0,-69,30,12)
        nostrils = g(9*nose,(-44+1.2)*(.87 if k=='05' else .95 if soft else 1),4.1,1.95)
        brow = g(30,14+.08*a,24,4)
        shadow = g(15,-18,6,20)+.68*g(17,-38,8,7)
        folds = (g(18-(z+42)*.42,-55,2.2,17) + g(27,-13+.019*(a-32)**2,12,1.25))
        tired = {'01':.28,'02':.31,'05':.05,'08':.4,'09':.3,'10':.23,'11':.04,'13':.37}.get(k,.14)
        # Variance in age lines is tied to muscle insertions.
        wrinkles = np.zeros_like(z)
        if age:
            for h in (32,39,45,54):
                wrinkles += g(12,h+.002*x*x+np.cos(x*.22+h/13)+.43*base,37,.75)
            for j in (-.44,-.19,.09):
                wrinkles += g(49,-2+j*(a-44)+.28*mid,9,.73)
            wrinkles += g(5+.095*(z-12)+.36*base,17,1.3,10)
        value = (.993 - .34*sockets - tired*bags - .19*brow - .152*shadow - .81*nostrils
                 - .12*muzzle - .205*g(23,-65,3.2,2) - .11*g(0,-47,16,4.8) - .13*g(0,-80,14,4.5)
                 - .13*max(.1,hollow)*g(47,-49,19,19) - .09*folds
                 - age*.115*wrinkles + .016*base + .014*mid + .013*fine + .017*grain)
        relief = .082*grain + .065*fine - .16*wrinkles*age
        if k in ('01','02','04','09','13','14'):
            stubble = g(25,-90,36,21)+.74*g(7,-56,15,6)+g(56,-47,9,37)
            value -= (.089+.15*np.maximum(.0,grain-1.0))*stubble
            relief += .105*stubble*grain
        if timber:
            line = np.sin(.51*x+.059*z+.39*base+.16*mid+.075*fine+np.sin(.22*x+.048*z))
            splits = np.maximum(0.,line)**15 * np.clip(.88+.31*base,0,1)
            pores = np.clip(-.05-.53*mid-.39*grain,0,1)**2
            value += (.055*base+.049*mid+.061*fine+.065*grain-.65*splits-.17*pores
                      -.46*sockets-.39*muzzle-.31*g(49,-49,14,17))
            relief += .21*grain+.22*fine+.27*mid - 1.94*splits - .57*pores
        color = rgb(PALETTE[num])*value[...,None]
        color += (.041*cheek+.034*bags+.044*g(0,-38,18,9)+.024*muzzle)[...,None]*[.72,-.70,-.43]
        color += (.039*bags + .027*sockets)[...,None]*[-.4,-.47,.95]
        if family == 'HungMinh' or ghost:
            # Alar fold, philtral ridge and vermilion feather into the skin.
            warm = g(13,-40,6,6)+.65*g(0,-35,11,7)
            warm += .82*g(0,-62,23,7) + .35*g(36,-23,18,10)
            color += warm[...,None]*[.038,-.022,-.018]
            color += (g(4.5,-52,1.72,6)-g(0,-52,2.35,6))[...,None]*[.04,.044,.043]
            color -= (.112*g(17.8,-39.7,1.95,4.7)+.08*g(12,-44,4.6,1.7))[...,None]
            color -= .083*g(14,15,10,4.9)[...,None]
            color -= .059*g(orbit,-1,17,4)[...,None]
        if ghost:
            color += (g(orbit,-3,19,9)+g(17,0,5,4))[...,None]*[.028,-.084,-.065]
        return color, relief

    portrait = mat('Head')
    color, relief = skin_map(512 if k in ('01','08','10') else 384)
    pbr(portrait,color, .64 if timber else .46 if ghost else .53, relief,
        subsurface=0 if timber else .095)
    # Concentrate tessellation around the eyes, nose and chin, leaving the back sparse.
    zknots = np.r_[[-110,-109,-107,-104],np.arange(-101,-49,2.6),
                   np.arange(-49,-35,1.15),np.arange(-35,23,2.1),
                   np.arange(24,94,4),[95,99,102,105,107,108,109]]
    angles = np.r_[np.linspace(-pi,-1.12,19)[:-1], np.linspace(-1.12,1.12,99),
                   np.linspace(1.12,pi,19)[1:]]
    angle,z = np.meshgrid(angles,zknots*np.where(zknots<0,chin,1))
    width, f, b = skull(z)
    x = width*np.sin(angle)
    y = np.where(np.cos(angle)>0,surface(x,z),.5*(b-f)-np.cos(angle)*.5*(f+b))
    # Pin posterior UVs to the edge, avoiding a second face behind the skull.
    uv = skin_uv(np.where(np.cos(angle)>0,x, np.sign(x)*np.maximum(width,79)),z)
    head = patch('Head',(x,y,z),portrait,uv)
    head['NG_profile'] = family
    head['NG_sculpt_source'] = 'storyboard/rig.json#'+k+' / '+P['solo']
    head['NG_portrait_02'] = '02'
    down = 6.5*ease((-z-61)/18)*ease((y*-1+9)/67)
    morph(head,'Speak',(0,-.16*down,-down))
    skin = mat('Neck')
    for side,tag in ((1,'L'),(-1,'R')):
        a, t = grid(25,10)
        a *= 2*pi
        r = np.sin(t*pi*.5)
        x = side*(69+8*r*np.cos(a)+2.6*np.sin(a)*r)
        y = -4+12*np.cos(a)*r + 3.7*np.sin(a)*r + 6*bell((r-.52)/.18)-3*bell((r-.87)/.11)
        z = -16+30*r*np.sin(a)
        patch('Ear_'+tag,(x,y,z),skin,(a*.16,t),side<0)
    if ghost:
        # One continuous skin surface from beneath the yếm to the jaw.
        # The old overlap at the base of the neck produced a sharp shading seam.
        # Keep a clean underlying neck for the memories before the haunting.
        for vert in objs['Torso'].data.vertices:
            amount = ease((vert.co.z-1.210)/.074)
            vert.co.x *= 1-.25*amount
            vert.co.y *= 1-.22*amount

        def neck_form(phi,h,mark=False):
            width, depth, cy = spline(h,[
                (1200,129,87,-7), (1228,120,83,-7), (1254,113,78,-7),
                (1279,104,69,-7.2), (1295,89,62,-7.4), (1307,66,55,-8.1),
                (1321,50,46,-9.), (1341,43,41,-9.5), (1362,39,39,-10.4),
                (1390,37,37,-10.4), (1420,33,32,-9.8), (1446,20,20,-6)])
            # A pair of sternocleidomastoid ridges runs into the clavicles.
            x = width*np.sin(phi)
            front = np.maximum(0.,np.cos(phi))
            relief = 2.6*bell((abs(x)-22-.21*(h-1320))/7)*bell((h-1323)/49)
            relief -= 3.6*bell(x/13)*bell((h-1287)/14)
            relief += 3.1*bell((h-1281-.30*abs(x))/6)*bell((abs(x)-40)/22)
            if mark:
                # Slight pressure groove, offset just clear of the plain skin.
                d = (h-1348.5-2.5*np.sin(phi)-1.7*np.cos(3*phi))
                overlap = .02 + .94*ease((h-1325)/10)*ease((1375-h)/10) - .76*bell(d/1.8)
                depth += overlap
                width += overlap
                x = width*np.sin(phi)
            y = cy-depth*np.cos(phi)-front*relief
            xyz = np.stack((x,y,h),-1)*.001
            return ((xyz-center) @ rotation)/unit - np.array([0.,0.,3.])

        levels = np.r_[np.arange(1200.,1325.,5.),np.arange(1325.,1376.),
                       np.arange(1380.,1447.,6.)]
        phi,h = np.meshgrid(np.linspace(-pi,pi,65),levels)
        uv = (.5+phi/(2*pi),(h-1200)/246)
        tex_u,tex_v = grid(384,384)
        seed = np.random.default_rng(101906)
        micro = seed.normal(size=tex_u.shape)
        angle = (tex_u-.5)*2*pi
        altitude = 1200+tex_v*246
        tint = rgb('d4d5d3')*(1+.016*micro+.011*np.sin(angle*21+altitude*.14))[...,None]
        clean = pbr(skin.copy(),tint,.58,micro*.066,subsurface=.072)
        clean.name = prefix+'NeckSkin'
        patch('Neck',neck_form(phi,h),clean,uv)
        # Uneven pressure and broken hemp-fibre traces lose contrast gradually.
        d = altitude-1348.5-2.5*np.sin(angle)-1.7*np.cos(3*angle)
        d += .37*micro+.27*np.sin(angle*27)
        mottling = .89+.18*np.cos(angle*15+altitude*.47)+.17*micro
        discolor = bell(d/8.2)*mottling
        pressure = bell(d/1.71)*(.82+.12*np.cos(47*angle)+.08*micro)
        trace = discolor[...,None]*[.137,.226,.202]+pressure[...,None]*[.31,.38,.33]
        bruised = pbr(mat('NeckMark'),tint-trace,.58,.066*micro-.52*pressure+.16*discolor,
                      subsurface=.072)
        strip = slice(25,76)
        patch('NeckMark',neck_form(phi[strip],h[strip],True),bruised,
              (uv[0][strip],uv[1][strip]))
    if k in ('03','12'):
        for label,obj in objs.items():
            if not label.startswith(('Glasses','LensRim','BridgeThread','TempleThread')):
                continue
            for v in obj.data.vertices:
                pos = (np.array(v.co)-center) @ rotation /unit
                pos[2] -= 6
                pos[1] -= 7*ease((-pos[1]-10)/60)
                if 'Thread' in label:
                    pos[2] -= 2
                v.co = center + pos*unit @ rotation.T
            if 'Thread' in label:
                mean = np.asarray([v.co[:] for v in obj.data.vertices]).mean(0)
                for vert in obj.data.vertices:
                    vert.co = mean + .52*(np.array(vert.co)-mean)
    details(k, objs, mat, fresh, patch, portrait, surface, skin_uv, rnd, orbit, nose, age, morph)
    hair(k, objs, mat, fresh, patch, surface, skull, rnd, world, unit, rotation)



def iris(k, cloudy, rnd):
    u,v = grid(160,160)
    x = (u-.5)*34
    z = (v-.5)*26
    # A small lateral glance in the elder, and lowered tired eyes in Tín.
    dx = x - {'03':-2.7,'14':1.7,'07':.8}.get(k,0.)
    dz = z - {'01':.65,'03':-.5,'05':1,'09':-1.,'10':.5,'13':.75}.get(k,.9)
    r = np.hypot(dx,dz)
    theta = np.arctan2(dz,dx)
    if k == '08':
        glow = bell(r/5)
        return rgb('0e0505') + glow[...,None]*rgb('c4141b') + bell(r/2.4)[...,None]*rgb('ff9575')
    # The shaded sclera is slightly warm, with capillaries at the outer corners.
    vignette = 1-.32*(x/15)**2-.11*(z/6)**2-.32*ease((z-1)/4)
    veins = bell((np.sin(3*z+.35*x+np.sin(x)))/.19) * ease((abs(x)-6)/7)
    eye = vignette[...,None]*rgb('958b83')
    eye += (veins[...,None]*[.09,-.28,-.25]) * (1 if k=='02' else .33)
    iris_r = 6.65 if k in ('05','10','11') else 6.3
    striae = np.sin(68*theta+.47*r)+.43*np.cos(113*theta-.9*r)+.34*rnd.normal(size=x.shape)
    rings = .6 + .42*bell((r-3.6)/1.6) + .12*striae
    brown = rgb('362119')*rings[...,None] if k!='10' else rgb('251d1c')*rings[...,None]
    brown *= (.33+.67*ease((r-2.6)/.67))[...,None]*(1-.7*ease((r-4.8)/1.2))[...,None]
    if cloudy:
        brown = rgb('929393')*(1.-.2*(r/6)**2+.028*striae)[...,None]
    mask = ease((iris_r-r)/.55)[...,None]
    eye = brown*mask+eye*(1-mask)
    eye += (bell((dx+1.65)/.66)*bell((dz-1.36)/.73))[...,None]*rgb('efe6d9')
    return eye


def details(k, objs, mat, fresh, patch, portrait, surface, skin_uv, rnd, orbit, nose, age, morph):
    timber, ghost = k=='08', k=='10'
    young = k in ('05','11')
    soft = ghost or young
    edge = fresh('Nostril', '231210' if not timber else '0c0706')
    browmat = pbr(mat('Brow_L'),{'02':'46352e','03':'8a7866','06':'746757',
                      '10':'544140','12':'807670','14':'3e342c'}.get(k,'221816'),.77)
    lashmat = pbr(mat('Lash_L'),'241719' if not timber else '130b09',.75)
    for side,tag in ((1,'L'),(-1,'R')):
        eye = mat('Eye_'+tag)
        if tag=='L' or k=='03':
            pbr(eye,iris(k,k=='03' and tag=='R',rnd),.37,glow=1.67 if timber else 0.,spec=.055)
        # Almond opening. All three meshes sample the same exposed corneal dome.
        # The closed pose slides the ridges over its surface and hides the sclera.
        width = 15.8 if timber else 15.2 if young else 14.85
        upper = {'01':4.12,'02':3.3,'03':3.4,'06':3.12,'08':7.6,'09':3.75,
                 '10':5.,'13':6.7,'14':.3 if side==1 else 4.4}.get(k,5.1)
        lower = 5.9 if timber else 4.4 if soft else 3.7
        def aperture(t):
            q = t*2-1
            outer = np.maximum(1-q*q, .0001)**.77
            x = side*(orbit + width*q)
            mid = q*(.66 if k not in ('03','09','10') else -.26)-.21+.23*side
            top = mid + upper*outer*(1-.28*q)
            base = mid - lower*outer*(1+.17*q)
            closed = mid - lower*.58*outer
            return x,top,base,closed

        def cornea(x,z):
            q = (abs(x)-orbit)/width
            return surface(x,z) - .66 - (5.33+1.12*age)*(1-q*q)*bell(z/10)

        u,v = grid(31,11)
        x, top, base, closed = aperture(u)
        z = base+(top-base)*v
        y = cornea(x,z)
        ob = patch('Eye_'+tag, (x,y,z),eye,(.5+(x-side*orbit)/34,.5+z/26),side<0)
        morph(ob,'Blink',(0,cornea(x,closed)-y+.6,closed-z))
        for sign,name in ((1,'UpperLid_'),(-1,'LowerLid_'),(1,'Lash_')):
            lash = name=='Lash_'
            u,v = grid(31,3 if lash else 11)
            x, top, base, closed = aperture(u)
            arch = np.sin(pi*u)**.45
            width_lid = (1.05 if soft else .70) if lash else (10 if sign>0 else 8.5)
            rim = top if sign>0 else base
            def lid(blink):
                boundary = closed if blink else rim
                target_z = rim+sign*width_lid*(.52+.48*arch)
                z = boundary+(target_z-boundary)*v
                if lash:
                    z = boundary + (v-.25)*width_lid*(.40+.60*arch)
                    return cornea(x,z)-.53-np.sin(v*pi)*.37, z
                base_y = surface(x,z)
                # Anatomical double fold and the minute ridge of the lower waterline.
                mask = (1-ease(v))**1.23
                y = base_y + (cornea(x,z)-base_y)*mask
                y -= (.32+1.15*arch*np.sin(v*pi)**.76)*(1-v)
                y += arch*(1.22 if sign>0 else .73)*bell((v-.57)/.13)
                y += .56*ease((v-.73)/.27)
                return y,z
            y,z = lid(False)
            y_closed,z_closed = lid(True)
            ob = patch(name+tag,(x,y,z),lashmat if lash else portrait,
                       None if lash else skin_uv(x,z),sign*side<0)
            morph(ob,'Blink',(0,y_closed-y,z_closed-z))
        # Thin layered brow with irregular hair strokes along the outer tail.
        thick = {'01':3.26,'04':3.26,'10':1.78,'08':1.1,'03':2.85}.get(k,2.8 if soft else 3.5)
        lift = {'01':-2.36,'04':-1.58,'08':4.5,'09':4.,'10':3.,'13':-.6,'14':-2}.get(k,0)
        t,h = grid(32,5)
        def brow(t,h):
            x = side*(11+44*t)
            z = 13.3+4.7*np.sin(2.96*t)-1.1*t + lift*(1-2*t)+.52*side
            z += thick*(h*2-1)*(.061+.68*np.maximum(0,np.sin(pi*t))**.61)*(1-t**2.7)
            return x,surface(x,z)-.28-.17*np.sin(pi*h),z
        if k in ('01','04','10'):
            # A soft mask in the face atlas lies under the individual strands.
            bx,by,bz = brow(t,h)
            patch('Brow_'+tag,(bx,by+.17,bz),portrait,skin_uv(bx,bz),flip=side<0)
        else:
            patch('Brow_'+tag,brow(t,h),browmat,flip=side<0)
        t,h = grid(4,2)
        q = rnd.random((161 if k in ('01','04') else 97,1,1))
        t = q*.87 + t*(.13+.026*q)
        a = rnd.uniform(-.71,1.42,q.shape)
        h = a+(t-q*.87)*(.58-q)*6.7+(h-.5)*.089
        x,y,z = brow(t,h)
        patch('Brow_Fine_'+tag,(x,y-.35,z),browmat,flip=side<0)
        u,v = grid(15,4)
        n = u*2-1
        x = side*(9.0+n*4.9)*nose
        z = (-43.15+1.1*n-.61*n*n+(v-.5)*(1-n*n)**.56*2.56)*(.87 if k=='05' else .95 if soft else 1.)
        y = surface(x,z)-.67
        patch('Head_Naris_'+tag,(x,y,z),edge,flip=side<0)

    mouth = 'MouthCavity' if timber else 'MouthCrease' if k=='12' else 'MouthLine'
    inside = pbr(mat(mouth),'120907' if timber else '240d11',.86)
    lipmat = fresh('LipSurface',{'08':'463127','09':'927b72','10':'a77e7c','01':'ad7261','04':'aa7360',
                    '05':'b67b71','11':'b67364','12':'886b68'}.get(k,'9e7060'),.52)
    upper_mat = fresh('LipShade',{'08':'36271e','09':'78645f','10':'896468','01':'82463f','04':'884e44',
                      '05':'aa7265','11':'a6625b','12':'73575b'}.get(k,'865b50'),.64)
    length = 26.5 if timber else 22.5 if soft else 23.3
    parted = 19 if timber else 4.8 if ghost else .9
    corner = {'01':-1.4,'02':-2,'03':-3,'04':2.,'05':1.6,'07':3.6,'08':-5,
              '09':-2,'10':-2.1,'11':.45,'14':2.9}.get(k,-1.1)
    def seam(x):
        t = x/length
        fall = np.maximum(0,1-t*t)**.77
        mid = (-62 if k in ('01','04','10') else -66 if k!='05' else -60)+corner*t*t-.6*bell(t/.18)+.25*np.cos(2*pi*t)
        if k in ('07','14'):
            mid += 2.8*t
        return mid,fall

    for s,name,m in ((0,mouth,inside),(1,'UpperLip',upper_mat),(-1,'LowerLip',lipmat)):
        t,v = grid(37,8)
        x = (2*t-1)*length
        mid,fall = seam(x)
        if s:
            thick = 5.6+1.46*bell((abs(x)-6)/3.7)-.73*bell(x/3.6) if s==1 else 7.26
            z = mid+s*fall*(parted*.5 + v*thick*(.77 if k in ('07','09') else 1))
            y = surface(x,z)-fall*((1-v)*3.5+1.87*np.sin(pi*v))
            y += .51*v**3
            down = np.zeros_like(x) if s==1 else 6.55*fall+v*1.05*(1-fall)
        else:
            z = mid+(v-.5)*fall*(parted+1)
            y = surface(x,z)-fall*1.8-.5
            down = 6.65*fall*(1-v)
        if s:
            # Fine radial creases and a feathered transition into the philtrum.
            p,q = grid(128,64)
            tint = np.array(next(node for node in m.node_tree.nodes if node.type=='BSDF_PRINCIPLED').inputs['Base Color'].default_value[:3])
            tint = 1.055*tint**(1/2.4)-.055
            tips = ease((q-.46)/.54)*.72+.13*(2*p-1)**2
            crease = np.sin(p*214+np.sin(42*p+q*.65))+rnd.normal(size=p.shape)*.61
            shade = (1.-.21*bell(q/.28)+.036*crease+.061*bell((q-.54)/.17)*bell((p-.48)/.33))[...,None]
            base = (rgb(PALETTE[int(k)])*.87 if not timber else rgb('644f42'))
            pbr(m,shade*(tint+(base-tint)*tips[...,None]),.55,.072*crease)
        ob = patch(name,(x,y,z),m,(t,v) if s else None,flip=s==-1)
        morph(ob,'Speak',(0,-.16*down,-down))
    if timber or ghost:
        u,v = grid(7,4)
        n = np.arange(-3,4).reshape(-1,1,1)
        x = (n+u-.5)*(5.55 if timber else 4.33)
        mid,fall = seam(x)
        z = mid+parted*fall*.5-(3.1+1.25*np.cos(n*2.65+.4) if timber else 1.9)*v+.37*np.cos(2*pi*u)+.53*np.sin(n*1.6)
        y = surface(x,z)-fall*2.91+.55*np.cos(2*pi*u)
        tooth = fresh('Mouth_Dentin','867460' if timber else '191417',.42)
        patch('Mouth_Tooth' if timber else 'Mouth_Enamel',(x,y,z),tooth,flip=True)
    if k=='12':
        for n in range(-2,3):
            t,h = grid(5,12)
            x = n*4.5+.79*np.cos(t*pi*2)+1.43*(h-.5)
            z = -66+(h-.5)*16
            y = surface(x,z)-4.8*np.sin(pi*h)-.8*np.sin(t*pi*2)
            obj = patch('LipThread_'+str(n),(x,y,z),mat('LipThread_'+str(n)))
            morph(obj,'Speak',(0,0,-6.3*(1-h)))

def hair(k, objs, mat, fresh, patch, surface, skull, rnd, world, unit, rotation):




    # Each curved sheet carries its own longitudinal UV frame. Low-amplitude
    # ridges in the normal map break highlights without transparent hair cards.
    u,v = grid(256,256)
    fiber = u*78+.13*np.sin(2*pi*(u*6+v*1.7))+.21*np.cos(v*2*pi)
    bands = np.cos(2*pi*fiber)
    fibers = 1+.32*bands+.18*np.cos(2*pi*(u*11+v*.3))+.12*rnd.normal(size=u.shape)
    if 'HairCap' in objs:
        shade = {'02':'635d59','03':'aaa293','05':'35231d','06':'45413a',
                 '14':'423a33','10':'17171b','08':'141318'}.get(k,'191619')
        hm = pbr(mat('HairCap'),rgb(shade)*fibers[...,None],.50 if k in ('01','07','08','10') else .62,
                 .39*bands+.13*rnd.normal(size=u.shape),spec=.20)
        def scalp(theta,t,extra=0):
            ang = np.arccos(np.cos(theta))
            front = {'02':66,'03':72,'05':52,'08':75,'10':72,'14':77}.get(k,63)
            low = front - 10*ease((ang-.04)/.55) - (front-6)*ease((ang-.67)/.58)
            low += 16*bell((ang-1.52)/.23)-61*ease((ang-1.7)/.69)
            if k in ('01','04','10'):
                low -= 12*bell((ang-1.23)/.111)+3.2*np.sin(theta*31)*bell((ang-1.12)/.35)
            low += 1.42*np.sin(theta*19)+2.12*np.cos(theta*7)
            z = low+(109-low)*np.cos(t*pi*.5)
            w, f, b = skull(z)
            arc = np.cos(theta)
            x = w*np.sin(theta)
            y = np.where(arc>0,surface(x,z),.5*(b-f)-arc*.5*(f+b))
            thick = (4.6 if k not in ('01','04') else 7.6)+extra+1.24*np.sin(theta*18+t*4)
            thick *= .18+.82*ease((1-t)*5)
            return (x+np.sin(theta)*thick*np.sin(t*pi*.5),
                    y-arc*thick*np.sin(t*pi*.5),z+thick*np.cos(t*pi*.5))
        u,v = grid(111,23)
        patch('HairCap',scalp(u*2*pi,v),hm,(u*4,v),flip=True)
        # Uneven, overlapping hairline. Taper both ends for fine regrowth.
        n = 182 if k in ('01','08','10') else 105
        q,t = grid(3,10)
        theta = rnd.uniform(-pi,pi,(n,1,1))
        alpha = theta + np.sign(theta)*(.27 if k!='01' else .14)*(t-.61)
        alpha += rnd.normal(0,.046,theta.shape)*t
        alpha += (q-.5)*rnd.uniform(.006,.064,theta.shape)*(1-t**3)
        v = .18 + t*rnd.uniform(.815,.895,theta.shape)
        path = scalp(alpha,v,1.9*np.sin(q*pi)+1.5)
        patch('Hair_Roots',path,hm,(theta+.058*q+0*t,t+0*theta),flip=True)

    def tress(name, guides, n, spread, widths, amplitude, material, rows=16, cols=3):
        """Groom around a cubic centreline. X and Y spread in head-local mm."""
        u,t = grid(cols,rows)
        length = rnd.uniform(.85,1.09,(n,1,1))
        x,y,z = spline(np.minimum(1,t*length),guides)
        phase = rnd.uniform(0,2*pi,length.shape)
        wave = amplitude*np.sin(phase+t*8.2)*(.18+.82*t)
        rng = rnd.normal(0,1,length.shape)
        thick = rnd.uniform(*widths,length.shape)*(1-t**2.1)**1.24
        off = spread[0]*rng*(.34+.66*t)
        x += off + wave + thick*(u-.5)
        y += spread[1]*np.cos(phase)+wave*.58 - .22*thick*np.sin(pi*u)
        z += wave*.25 + .59*rng
        patch(name, (x,y,z),material, (phase + .014*thick*u,t+phase),flip=True)

    if k in ('01','04','10'):
        for side in (-1,1):
            side_path = [(0,side*34,-33,98),(.24,side*58,-54,68),
                         (.56,side*65,-54,39),(.82,side*68,-48,15),
                         (1,side*68,-39,-10 if k!='10' else -42)]
            label = 'FaceDrape_Hairline_' if k=='10' else 'Hairline_'
            tress(label+str(side),side_path,28,(4.7,9.7),(.15,2.2),2.27,hm,12,2)
    if k=='01':
        for i,(p,e,h) in enumerate(((-6,-55,18),(11,-31,27),(16,1,16),(23,39,24))):
            path = [(0,p,-36,104),(.24,p-2,-72,85),(.57,.44*p+.56*e,-89,61),
                    (.84,e+4,-93,36),(1,e,-93,h)]
            tress('WetBang_'+str(i),path,12,(4,1.4),(.34,3.5),3.7,hm,14)
        tress('Hair_Wisps',[(0,16,-46,102),(.35,8,-78,81),(.68,-13,-93,50),
                            (1,-36,-96,24)],26,(13,2),(.15,.94),5,hm,14)
    if k in ('08','10'):
        for side in (-1,1):
            direction = rotation.T @ np.array([0.,0.,-1.])
            end = 371 if k=='08' else 445
            name = 'FaceDrape_StrayHair_' if k=='10' else 'StrayHair_'
            # Name contains Hair for the neck-base rig and StrayHair for inertia.
            path = [(0,side*13,-31,105),(.15,side*58,-55,65),
                    (.30,side*78,-49,12),(.49,side*84,-39,-89),
                    (.73,side*99+direction[0]*end*.51,-48,-end*.56),
                    (1,side*131+direction[0]*end,-98,end*direction[2])]
            tress(name+str(side),path,27,(14,17),(.19,1.08),14 if k=='08' else 5,hm,19,2)
    if k in ('02','04','05'):
        for side in (-1,1):
            if side==1 and k!='04':
                continue
            name = {'02':'SideSweep','05':'ChildBangs','04':'Curtain90_'+str(side)}[k]
            x = 20 if k=='02' else 30 if k=='05' else 1
            path = [(0,x,-34,103),(.22,x+18*side,-69,88),(.54,48*side,-74,68),
                    (.8,62*side,-58,44),(1,71*side,-48,18)]
            tress(name,path,31,(6,5),(.53,10.4),2,hm,15)
    if k in ('05','10'):
        # Comb the top of the rear sheet against the scalp. Both long and
        # shoulder-length cuts keep their original world-space hem.
        curtain = objs['FloorHairCape' if k=='10' else 'BobBack']
        for vert in curtain.data.vertices:
            point = np.array(vert.co)
            head = world(np.array([0.,0.,0.]))
            amount = ease(((point[2]-head[2])/unit+107)/165)
            point[:2] = head[:2] + (point[:2]-head[:2])*(1-.49*amount)
            vert.co = point
        if k=='05':
            for label in ('HairClip_Orange','HairClip_Leaf'):
                for vert in objs[label].data.vertices:
                    vert.co.x -= .009
        for side in (-1,1):
            shape = [(0,side*5,-2,106),(.17,side*53,-21,83),(.37,side*77,-14,27),
                     (.52,side*81,-2,-38),(.78,side*93,10,-122),(1,side*108,13,-280 if k=='10' else -208)]
            label = ('FaceDrape_Side_' if k=='10' else 'BobBack_Side_')+str(side)
            tress(label,shape,24,(5.2,26),(.4,14),3,hm,16)
    if k in ('08','09','10'):
        for side,tag in ((1,'L'),(-1,'R')):
            sag = 465 if k=='10' else 339 if k=='08' else 281
            # Correct for the tilted head so the long wisps still follow gravity.
            fall = rotation.T @ np.array([0.,0.,-1.])
            dx,dy = fall[:2]*sag
            side_name = 'FaceDrape_'+str(side) if k=='10' else 'MessyLock_'+str(side)
            path = [(0,side*2,-36,103),(.09,side*32,-60,87),
                    (.19,side*54,-68,54),(.28,side*63,-68,8),
                    (.44,side*74+dx*.19,-74+dy*.25,-78),
                    (.66,side*86+dx*.52,(-118 if k=='10' else -52)+dy*.52,-.48*sag),
                    (1,side*108+dx,(-143 if k=='10' else -43)+dy,-sag)]
            tress(side_name,path,29,(8.6,6),(.44,8.9),4 if k=='10' else 14,hm,23,4)
            if k!='10':
                back = [(0,side*2,18,108),(.12,side*58,3,78),(.28,side*78,2,28),
                        (.45,side*87+dx*.22,9,-62),(.71,side*97+dx*.49,34+dy*.5,-154),
                        (1,side*126+dx,68+dy,-sag)]
                tress('HairSide'+tag,back,37,(11.6,45),(.55,15),17,hm,21,4)
        # No curtains over the eyes. Individual flyaways break up the forehead.
        name = 'FaceDrape_Flyaway' if k=='10' else 'Hair_Wisps'
        path = [(0,-6,-43,102),(.18,-34,-74,75),(.39,-51,-83,41),
                (.57,-55,-83,6),(.73,-59,-75,-42),(1,-67,-78,-112)]
        tress(name,path,19,(7,2.5),(.19,1.37),4 if k=='10' else 8,hm,18)
        if k=='10' and 'Hair_Wisps' in objs:
            # Reuse and rename the generated wisps for the memory visibility filter.
            o = objs['Hair_Wisps']
            o.name = o.name.replace('Hair_Wisps','FaceDrape_Hair_Wisps')
            path = [(0,5,-30,105),(.24,39,-71,75),(.53,57,-79,35),
                    (.73,62,-77,-18),(1,65,-75,-97)]
            tress('Hair_Wisps',path,18,(5,2.9),(.19,1.45),3,hm,18)
    beard = next((mat(n) for n in objs if n.startswith(('ChinTuft','SilverBeard','BeardCenter','Mustache'))),None)
    if beard:
        tone = {'03':'cdc5b8','06':'c7bcad','12':'d7d4ce'}.get(k,'32251d')
        pbr(beard,rgb(tone)*fibers[...,None],.69,.15*bands)
        for side in (-1,1):
            if k=='04':
                continue
            name = ('BeardSide_' if k=='06' else 'SilverSide_' if k=='12' else 'Whisker_')+str(side)
            path = [(0,side*5,-97,-53),(.28,side*14,-99,-57),
                    (.46,side*22,-96,-65),(.76,side*28,-94,-88),
                    (1,side*30,-94,-162 if k in ('06','12') else -106)]
            tress(name,path,22 if k in ('06','12') else 9,(4,3),(.26,3.2),2.4,beard,15)
        if k=='04':
            t,h = grid(17,3)
            x=(t-.5)*46
            z=-53.7-4.7*(x/23)**2+(h-.5)*(3.6-1.9*(x/23)**4)
            patch('Mustache',(x,surface(x,z)-1.56,z),beard,(t,h))
        else:
            name = 'BeardCenter' if k=='06' else 'SilverBeard' if k=='12' else 'ChinTuft'
            L = {'06':197,'12':294,'13':143}.get(k,136)
            path = [(0,0,-91,-83),(.29,0,-95,-106),(.62,0,-98,-108-(L-115)*.54),(1,0,-99,-L)]
            tress(name,path,48 if k in ('06','12') else 15,(11,4),(.38,5.),3.3,beard,16)

