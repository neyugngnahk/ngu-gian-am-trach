"""Garments and hand-held tools, in the bind pose (metres, Z up).

Called after build.reshape and before assigning armature weights. Keep the names
used by the storyboard and the first-person lamp. All detail is mesh or PBR so
the GLB and the Blender master use the same folds and hardware.
"""
from math import sin, cos, exp, pi, atan2, sqrt
import random

import bpy
import bmesh
from mathutils import Vector as V
import numpy as np


def _spline(knots, n):
    """Cubic resampling through the supplied points, including their radii."""
    a = np.array(knots, dtype=float)
    t = np.linspace(0, len(a)-1, n)
    j = np.minimum(t.astype(int), len(a)-2)
    t = (t-j)[:, None]
    p, q, r, s = a[np.maximum(j-1, 0)], a[j], a[j+1], a[np.minimum(j+2, len(a)-1)]
    return q + .5*t*((r-p) + t*((2*p-5*q+4*r-s) + t*(3*(q-r)+s-p)))


def _soft(t):
    t = min(1., max(0., t))
    return t*t*(3-2*t)


def _gauss(t):
    return exp(-t*t)


def _bsdf(m):
    return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')


def _fabric(m, rgb, mode):
    """Tileable woven bands or a single weathered field with V up the garment."""
    size = 512
    v, u = np.mgrid[:size, :size]/size
    rng = np.random.default_rng(187 + sum(map(ord, mode)))

    def noise(n):
        f = np.fft.fftshift(np.fft.fft2(rng.standard_normal((n, n))))
        a = (size-n)//2
        r = np.fft.ifft2(np.fft.ifftshift(np.pad(f, a))).real
        return r / r.std()

    broad, mid, grit = noise(12), noise(52), noise(128)
    speck = rng.standard_normal(u.shape)
    weave = np.sin(2*pi*(u*167 + .03*grit))*np.cos(2*pi*(v*192 + .06*mid))
    value = .91 + .056*broad + .042*mid + .036*grit + .060*speck + .084*weave
    if mode == 'bag':
        # Alternating hooked lozenges, braided stripes and narrow selvedges.
        a = np.abs((u*5)%1-.5)
        b = np.abs((v*4)%1-.5)
        edge = np.minimum(u, 1-u)
        pattern = ((abs(a+b-.42)<.047) | (abs(a+b-.20)<.035) | (a+b<.085))
        braid = ((abs(b-.39)<.025) | (abs(b-.48)<.021) |
                 (abs(b-.306-.050*np.cos(u*90*pi))<.028))
        value *= np.where((braid & (b>.25)) | (pattern & (b<.25)), 1.53, .91)
        value *= np.where((edge<.08) & (np.cos(u*163)>.35), 1.55, 1.)
        value *= np.where((edge<.018) | (abs(edge-.11)<.02), .58, 1.)
    elif mode == 'bronze':
        value = .88 + .12*broad + .07*mid + .06*grit + .04*speck
    elif mode in ('mud', 'khaki', 'rain'):
        crude = .16*broad + .13*mid + .1*grit + .097*speck
        soil = np.clip(1.02-3.9*v + crude, 0, 1)
        if mode == 'rain':
            value += .061*(1-v)*mid + .045*np.sin(2*pi*(u*62+broad))
        elif mode == 'mud':
            value = value*.75 + .042*broad + .047*mid + .041*speck
    out = value[:, :, None]*np.asarray(rgb)
    if mode == 'mud':
        out = out*.76 + .24*value[:,:,None]*[67,49,42]
    if mode in ('mud', 'khaki', 'rain'):
        dirt = (.56+.10*mid+.081*grit+.14*speck)[:, :, None]*[88, 70, 49]
        a = soil[:, :, None]*(.95 if mode == 'mud' else .57)
        out = out*(1-a) + dirt*a
    if mode == 'cotton':
        weather = np.maximum(0, .16*broad+.085*mid+.081*grit+.13*speck)
        out *= 1-np.clip((.96-1.7*v+weather)*.36,0,.48)[:,:,None]
    if mode == 'bronze':
        a = np.clip(.35*broad+.18*mid+.14*grit-.24, 0, .81)[:, :, None]
        out = out*(1-a) + a*[69, 89, 68]
    im = bpy.data.images.new(m.name+' · Woven', size, size, alpha=False)
    data = np.dstack([np.clip(out/255, .005, 1.), np.ones(u.shape)])
    im.pixels.foreach_set(data.astype(np.float32).ravel())
    im.update()
    im.pack()
    bs = _bsdf(m)
    if bs.inputs['Base Color'].is_linked:
        tex = bs.inputs['Base Color'].links[0].from_node
    else:
        tex = m.node_tree.nodes.new('ShaderNodeTexImage')
        tex.location = (-800, 275)
        m.node_tree.links.new(tex.outputs['Color'], bs.inputs['Base Color'])
    tex.image = im


class _Tailor:
    def __init__(self, k, col, p, meshes):
        self.k, self.col, self.p, self.meshes = k, col, p, meshes
        self.part = {o.name.split('_', 1)[1]: o for o in meshes}
        self.prefix = meshes[0].name.split('_', 1)[0]+'_'

    def material(self, name):
        return self.part[name].data.materials[0]

    def mesh(self, name, grids, material=None):
        """One skin binding and one draw call for all strips with this material."""
        vertices, uv, faces = [], [], []
        for rows in grids:
            w = len(rows[0])
            for i, row in enumerate(rows):
                for j, (xyz, texcoord) in enumerate(row):
                    n = len(vertices)
                    vertices.append(xyz)
                    uv.append(texcoord)
                    if i and j:
                        faces.append((n-w-1, n-w, n, n-1))
        data = bpy.data.meshes.new(self.prefix+name+' · 02')
        data.from_pydata(vertices, [], faces)
        data.materials.append(material or self.material(name))
        layer = data.uv_layers.new(name='Weave')
        indices = np.empty(len(data.loops), dtype=np.int32)
        data.loops.foreach_get('vertex_index', indices)
        layer.data.foreach_set('uv', np.asarray(uv, dtype=np.float32)[indices].ravel())
        data.polygons.foreach_set('use_smooth', np.ones(len(data.polygons), dtype=bool))
        data.update()
        if name in self.part:
            obj = self.part[name]
            old = obj.data
            obj.data = data
            if not old.users:
                bpy.data.meshes.remove(old)
        else:
            obj = bpy.data.objects.new(self.prefix+name, data)
            self.col.objects.link(obj)
            self.meshes.append(obj)
            self.part[name] = obj
        return obj

    def trails(self, name, paths, source=None, sides=8, **kw):
        mat = self.material(source) if source else None
        return self.mesh(name, [_sweep(path, sides=sides, **kw) for path in paths], mat)


def _sweep(knots, sides=8, n=None, first=None, bark=0., repeat=1.):
    """Parallel transport along a spine. Each point is (x, y, z, radius[, depth])."""
    a = _spline(knots, n or max(6, len(knots)*2))
    rows = []
    prev = V(first) if first else None
    for i, p in enumerate(a):
        t = i/(len(a)-1)
        d = V(a[min(i+1, len(a)-1), :3] - a[max(0, i-1), :3]).normalized()
        x = d.orthogonal() if prev is None else prev-d*d.dot(prev)
        prev = x = x.normalized()
        y = d.cross(x)
        row = []
        for j in range(sides+1):
            u = j/sides
            ang = u*2*pi
            grain = 1+bark*(.12*sin(5*ang+7*t)+.1*cos(3*ang-9*t)+.065*cos(9*ang+4*t))
            loc = V(p[:3]) + grain*(x*max(.00015,p[3])*cos(ang) + y*max(.00015,p[-1])*sin(ang))
            row.append((loc, (u, .006+.988*t*repeat)))
        rows.append(row)
    return rows


def _piping(path, r):
    return [(*v, r) for v in path]


def _hem(rows, i, r):
    return _piping([p for p, uv in rows[i]], r)


# Measurements at hem, hip, waist, armhole and neckline. The last column is
# half the opening in radians. The yếm and tee are closed around the back.
_COATS = {
    'Windbreaker': [
        (.776,.197,.161,.011,.347),(.805,.201,.164,.010,.343),(.909,.199,.166,.010,.343),
        (1.035,.184,.165,.012,.335),(1.172,.186,.158,.006,.333),(1.29,.203,.158,-.005,.33),
        (1.37,.196,.139,-.024,.36),(1.411,.158,.119,-.029,.407),
        (1.436,.106,.097,-.029,.61),(1.47,.107,.093,-.030,.72)],
    'AoTuThan': [
        (.229,.303,.248,.012,.445),(.27,.299,.243,.011,.449),(.54,.239,.211,.007,.394),
        (.806,.181,.173,.003,.39),(.978,.162,.156,.003,.423),(1.15,.162,.150,-.003,.431),
        (1.24,.157,.129,-.009,.453),(1.28,.143,.113,-.010,.461),
        (1.305,.110,.094,-.011,.61),(1.319,.089,.081,-.010,.76)],
    'AoHuyetDu': [
        (.32,.373,.305,.043,.54),(.48,.353,.286,.052,.53),(.85,.297,.236,.067,.516),
        (1.15,.256,.207,.052,.539),(1.4,.223,.208,.018,.584),(1.62,.247,.240,-.034,.59),
        (1.766,.251,.234,-.070,.675),(1.862,.226,.183,-.122,.72),
        (1.914,.170,.147,-.15,.859)],
    'InnerTee': [
        (.859,.173,.141,.010,0),(.89,.175,.145,.010,0),(.947,.172,.145,.01,0),
        (1.024,.159,.14,.01,0),(1.157,.159,.137,.007,0),(1.28,.179,.14,-.004,0),
        (1.368,.165,.118,-.015,0),(1.405,.109,.095,-.023,0),(1.427,.079,.081,-.028,0)],
    'YemSen': [
        (.818,.147,.145,.008,0),(.891,.146,.138,.008,0),(.961,.134,.134,.005,0),
        (1.038,.134,.13,.004,0),(1.132,.142,.128,-.001,0),(1.188,.137,.126,-.005,0),
        (1.246,.117,.111,-.007,0)]
}


def _panels(c, name):
    outer = name not in ('InnerTee','YemSen')
    decayed = c.k == '08'
    jacket = name == 'Windbreaker'
    rows, seams = [], []
    width = 92 if outer else 68
    count = 87 if outer else 59
    for i, (z, rx, ry, cy, gap) in enumerate(_spline(_COATS[name],count)):
        t = i/(count-1)
        row = []
        for j in range(width+1):
            u = j/width
            ang = gap+u*(2*pi-2*gap)
            x, y = sin(ang), -cos(ang)
            # Long folds run away from the shoulder. Compress the inner layers
            # across the abdomen and at the tucked sides, keeping the rim clean.
            ripple = (.56*sin(8*ang+.51*sin(z*6))+.4*sin(13*ang-2*z)+.22*cos(21*ang+7*z))
            disp = (.009 if outer else .004)*ripple*(1-.44*t)
            zz = z + .004*sin(3*ang+2*t)
            if outer:
                d = min(j, width-j)
                disp += .004*_gauss((d-1.2)/.83) - .002*_gauss((d-2.1)/.52)
                disp += .005*cos(62*z+4*x+sin(8*ang))*_gauss((z/c.p['H']-.55)/.081)
                if jacket:
                    disp += .004*sin(15*ang+8*z+2*sin(z*12))
                    disp += .006*_gauss((z-.798)/.01)
                    zz += .016*_soft((t-.78)/.22)*y
                if decayed:
                    zz -= (.04 + .084*abs(sin(57*ang)+.49*cos(31*ang)))*_gauss(t/.096)
                    disp += .005*sin(31*ang+6*z) + .008*sin(18*z+3*x)*_gauss((z-1.44)/.3)
                    if d == 0:
                        disp += .006*sin(z*73)
            else:
                phase = z+.013*sin(5*ang+z*4)+.024*x
                disp += .009*(sin(phase*82)+.33*cos(phase*149))*_gauss((z-.948)/.112)
                if name == 'InnerTee':
                    zz -= .039*_soft((t-.84)/.16)*max(0,-y)**2
                else:
                    zz -= .01*_soft((t-.82)/.18)*max(0,-y)**4
                    disp += .003*sin(27*ang)*_gauss((z-1.24)/.049)
            row.append((V(((rx+disp)*x,cy+(ry+disp)*y,zz)), (u*(2 if outer else 1), .007+.984*t)))
        rows.append(row)
    garment = c.mesh(name,[rows])
    if outer:
        for j in (0,2,-3,-1):
            path = [row[j][0]+V((0,-.001,0)) for row in rows]
            seams.append(_piping(path,.0027 if j in (0,-1) else .00125))
        seams.append(_hem(rows,1,.0024))
        seams.append(_hem(rows,-1,.0027))
        if name == 'AoTuThan':
            needle = []
            for j in (1, -2):
                for i in range(1,len(rows)-1):
                    a,b = rows[i][j][0], rows[i+1][j][0]
                    off = V((.0003*sin(i),-.002,.0001))
                    needle.append(_piping([a+off, a.lerp(b,.52)+off],.00092))
            # Short, warm hand stitches using the existing jacket cloth.
            c.trails('AoTuThan_HemYarn',needle,name,sides=4,n=2)
        if jacket:
            # Yoke seam and diagonally welted pockets.
            for side in (1,-1):
                pick = lambda i,j: rows[i][j if side==1 else -1-j][0]
                seams.append(_piping([pick(51,j) for j in range(15)],.002))
                for j in [0,1]:
                    path = [pick(12+i,5+j+i//5)+V((.001*side,-.003,0)) for i in range(18)]
                    seams.append(_piping(path,.0025))
            c.trails('JacketZip', [seams[0],seams[3]],'LanternBail',sides=6)
        if decayed:
            _fray(garment,width,count,32)
            for j in (1,2,3,6,8,12,19,28,33,45,57,68,74,78,79,83,86,90):
                v = rows[0][j][0]
                seams.append([( *v,.0026),(*v+V((.004,-.006,-.019)),.0019),
                              (*v+V((.011*cos(j),-.008,-.051+.022*sin(j))),.00035)])
    else:
        seams += [_hem(rows,-1,.0054 if c.k=='01' else .0025),_hem(rows,0,.0028)]
    c.trails(name+'_Turnback', seams, name, sides=5)


def _fray(obj,width,count,seed):
    rng = random.Random(seed)
    faces = set()
    for _ in range(width//7):
        i,j = rng.randrange(0,count//8), rng.randrange(1,width-1)
        if width < 40:
            i = count-7-i
        for step in range(rng.randint(2,5)):
            faces.add((i+step)*width+j)
            if rng.random() < .08:
                faces.add((i+step)*width+j+1)
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm,geom=[bm.faces[i] for i in faces],context='FACES')
    # Pull loose strands inwards around the opening, making the ends of
    # a rip narrow and irregular rather than following a hole in a grid.
    for vert in bm.verts:
        if not vert.is_boundary:
            continue
        i,j = divmod(vert.index,width+1)
        if j in (0,width) or i in (0,count-1):
            continue
        across = [e.other_vert(vert).co for e in vert.link_edges if e.is_boundary]
        if len(across)==2:
            vert.co = vert.co.lerp((across[0]+across[1])*.5,rng.uniform(.32,.76))
        vert.co.x += rng.uniform(-.004,.004)
        vert.co.y += rng.uniform(-.004,.004)
        vert.co.z += rng.uniform(-.012,.012)
    bm.to_mesh(obj.data)
    bm.free()


def _sleeve(c,side):
    sign = 1 if side=='L' else -1
    key = side.lower()+'_'
    sh, el, wr = (c.p[key+j] for j in ('sh','elbow','wrist'))
    decay = c.k=='08'
    name = {'01':'Jacket','10':'TuThan','08':'HuyetDu'}[c.k]+'_Sleeve_'+side
    end = el.lerp(wr, {'01':.94,'10':.913,'08':.56}[c.k])
    # A fitted crown above the armhole, eased elbow and loose wrist.
    scale = {'01':.95,'10':.87,'08':1.25}[c.k]
    knots = [
        (*sh+V((-sign*.062*scale,0,.003)),.048),
        (*sh+V((-sign*.013*scale,0,-.003)),.065),
        (*sh.lerp(el,.21),.071),(*sh.lerp(el,.56),.065),
        (*sh.lerp(el,.92),.061), (*el.lerp(end,.13),.063),
        (*el.lerp(end,.51),.057), (*el.lerp(end,.82),.052),
        (*end,.046 if c.k=='01' else .058)]
    body = _spline(knots,61)
    count,width = len(body),32
    rows = []
    previous = V((0,-1,0))
    for i, row in enumerate(body):
        t = i/(count-1)
        d = V(body[min(i+1,count-1),:3]-body[max(i-1,0),:3]).normalized()
        radial = previous = (previous-d*previous.dot(d)).normalized()
        cross = d.cross(radial)
        ring = []
        for j in range(width+1):
            u = j/width
            a = 2*pi*u
            s = t + .029*sin(a+t*5) + .011*cos(2*a-3*t)
            tension = _gauss((t-.537)/.106)+.76*_gauss((t-.83)/.091)
            r = row[3] + .0026*sin(5*a+5*t+.7*sin(t*13))
            r += (.0056*cos(78*s+sign)+.0026*cos(103*s-2*a))*tension
            r += .0029*sin(3*a+7*t)
            if c.k=='01':
                r -= .005*_soft((t-.91)/.04)
                r += .0012*sin(14*a)*_soft((t-.91)/.03)
            tip = (.011*cos(7*a)+.016*sin(11*a)+.004*sin(3*a))*_gauss((1-t)/.066) if decay else 0
            pt = V(row[:3])+float(scale*r)*(cos(a)*radial+sin(a)*cross)+d*tip
            ring.append((pt,(u, .993-.987*t)))
        rows.append(ring)
    obj = c.mesh(name,[rows])
    hems = [_hem(rows,-1,.0029),_hem(rows,16,.0018)]
    if decay:
        _fray(obj,width,count,4+sign)
        # Worn cuffs with a few trailing threads.
        for j in (1,6,12,15,18,23,28):
            v = rows[-1][j][0]
            hems.append([(*v,.0029),(*v+V((.001,.003,-.021)),.0017),
                         (*v+V((.004,.004,-.044+.021*cos(j))),.0004)])
    else:
        hems.append(_hem(rows,-6 if c.k=='01' else -3,.002))
    c.trails(name+'_Hem',hems,name,sides=5)


def _creases(c):
    # Retain the individual blockouts of the other period costumes. Split long
    # triangles before displacing them to keep a smooth contour when they bend.
    p = c.p
    h = p['H']
    for name, obj in c.part.items():
        leg = 'PantLeg_' in name
        sleeve = 'Sleeve_' in name and not name.endswith('Yoke')
        body = name in ('AoDaiBody','AoBaBa','Sweater','ShirtBody','AoCanh','VayDen')
        if not (leg or sleeve or body):
            continue
        if not leg and c.k in ('01','08','10'):
            continue
        bm = bmesh.new()
        bm.from_mesh(obj.data)
        bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=.00001)
        bmesh.ops.subdivide_edges(bm, edges=list(bm.edges), cuts=2 if leg or body else 1, use_grid_fill=True)
        bm.normal_update()
        key = name[-1].lower()+'_'
        sign = 1 if key=='l_' else -1
        if leg or sleeve:
            joint = p[key+('knee' if leg else 'elbow')]
            end = p[key+('ankle' if leg else 'wrist')]
            direction = (end-joint).normalized()
        for v in bm.verts:
            x,y,z = v.co
            if body:
                a = atan2(x,-y)
                waist = (z-p['waist'].z)/h
                length = 1.38 if name in ('AoDaiBody','VayDen') else .82
                r = length*(.0031*sin(12*a+4*z)+.0027*sin(18*a+2*z))
                r += .0039*sin(134*waist+3*sin(a*3)+x*16)*_gauss(waist/.095)
                if c.k=='13':
                    r *= _soft(abs(waist)/.052)
            else:
                rel = v.co-joint
                s = rel.dot(direction)/h
                a = atan2(rel.x, -rel.y)
                t = .35*sign*rel.x/h + .007*sin(2*a+s*9)
                r = .0015*sin(6*a+16*s)+.0011*sin(9*a-26*s)
                if leg:
                    # Fold edges radiating from each side of the bent knee.
                    tension = .34+.66*abs(sin(a+.17))
                    crease = (_gauss((s+t-.024)/.009)-.86*_gauss((s+t-.011)/.007)
                              + .8*_gauss((s-t*.62+.024)/.012)-.73*_gauss((s-t*.62+.037)/.008))
                    below = (v.co.z-end.z)/h
                    gathered = sin(below*152+1.6*cos(a+sign)) * _gauss((below-.052)/.044)
                    r += .0045*crease*tension + .0041*gathered
                    if c.k=='10':
                        r = r*.31 + .0034*sin(7*a+6*s) + .0021*sin(11*a+4*s)
                else:
                    compression = _gauss(s/.064) + .61*_gauss((v.co-end).length/(.088*h))
                    r += (.0027*sin(163*(s+t)+sign)+.0017*sin(193*(s-t)+4*a))*compression
                if leg and c.k=='08' and z<.265:
                    v.co.z -= .038*_gauss((z-.183)/.042)*abs(sin(10*a))
            v.co += v.normal*(r*h)
            if leg and c.k=='10':
                v.co.z = max(.002, v.co.z)
        bm.to_mesh(obj.data)
        bm.free()
        obj.data.update()


def _hands(c):
    # Keep the original right-hand landmarks for the pulse, slit and tapping
    # close-ups. Extend the palm into the thumb muscle and metacarpals.
    for side in ('L','R'):
        name = 'Hand_'+side+'_Palm'
        if name not in c.part or (side=='L' and c.k in ('01','10')):
            continue
        obj = c.part[name]
        verts = obj.data.vertices
        center = sum((v.co for v in verts), V()) / len(verts)
        for v in verts:
            d = v.co - center
            v.co = center + 1.155*d
        for finger in ('Thumb','Index','Middle','Ring','Pinky'):
            part = c.part.get('Hand_'+side+'_'+finger)
            if not part:
                continue
            vs = part.data.vertices
            root = min(vs, key=lambda v: (v.co-center).length).co.copy()
            length = max((v.co-root).length for v in vs)
            for v in vs:
                t = (v.co-root).length/max(.001,length)
                # Extend only at the proximal end. Nail, dye and ring stay put.
                v.co += (center-root)*((.39 if finger=='Thumb' else .18)*_gauss(t/.26))


def _resting_hand(c):
    # A single anatomical profile for the exposed forearm, wrist and palm.
    # Split at the wrist to preserve both animation bindings and the original
    # hand subset used in the slit and pulse close-ups.
    minh = c.k == '01'
    if minh:
        profile = [
            (-.270,-.069,.906,.025,.024),(-.273,-.076,.879,.023,.022),
            (-.277,-.084,.850,.022,.018),(-.279,-.090,.832,.027,.018),
            (-.281,-.095,.810,.034,.019),(-.284,-.099,.787,.037,.017),
            (-.285,-.102,.773,.034,.012),(-.285,-.103,.769,.023,.006),
            (-.285,-.103,.768,.003,.001)]
    else:
        profile = [
            (-.252,-.167,.858,.023,.021),(-.255,-.184,.835,.021,.018),
            (-.260,-.198,.816,.020,.016),(-.262,-.208,.803,.024,.017),
            (-.265,-.222,.786,.031,.017),(-.267,-.235,.769,.034,.014),
            (-.268,-.242,.760,.031,.011),(-.268,-.244,.756,.024,.005),
            (-.268,-.245,.755,.003,.001)]
    rows = _sweep(profile,sides=20,n=33,first=(1,0,0))
    c.mesh('Arm_R_Carpal',[rows[:9]])
    c.mesh('Hand_R_Palm',[rows[8:]])
    # The old arm has a bulb-shaped end cap. Taper the buried end to the
    # forearm axis so it cannot show through the new continuous surface.
    wrist = c.p['r_wrist']
    d = (c.p['r_elbow']-wrist).normalized()
    for v in c.part['Arm_R'].data.vertices:
        r = v.co-wrist
        t = r.dot(d)
        v.co -= (r-d*t)*(.58*(1-_soft((t-.025)/.043)))
    if not minh:
        return
    # Relax the fingers over the bag. Stagger the knuckles and vary the
    # curvature at the two interphalangeal joints of each finger.
    for j, finger in enumerate(('Index','Middle','Ring','Pinky')):
        x = -.2585-.0174*j
        dx = (-.001,.002,.006,.010)[j]
        r = (.0086,.0089,.008,.0071)[j]
        z = (.707,.702,.71,.724)[j]
        y = (-.131,-.129,-.125,-.12)[j]
        path = [(x,-.103,.785,r*.85),(x,-.106,.774,r*1.14),
                (x-dx*.38,-.118,.747+.004*j,r),
                (x-dx*.21,y,z+.019,r*.94),
                (x+dx*.48,y+.002,z+.006,r*.89),
                (x+dx,y+.008,z,r*.66),(x+dx,y+.012,z-.001,.0002)]
        c.trails('Hand_R_'+finger,[path],sides=10,first=(1,0,0))
    c.trails('Hand_R_Thumb',[[(-.269,-.096,.815,.013),
        (-.254,-.101,.8,.012),(-.244,-.116,.784,.011),
        (-.236,-.123,.766,.009),(-.236,-.122,.756,.007),
        (-.239,-.119,.752,.0003)]],sides=10)


def _silk_hem(c):
    # Pull the front edge over the instep while the sides pool on the floor.
    # The existing toe set lies beyond the front of the tapered foot.
    for side in ('L','R'):
        ankle = c.p[side.lower()+'_ankle']
        for v in c.part['QuanLinh_PantLeg_'+side].data.vertices:
            x,y,z = v.co
            front = _soft((-y-.041)/.068)
            arch = _gauss((x-ankle.x)/.087)
            lift = front*(1-_soft((z-.014)/.138))
            v.co.z += lift*(.013+.044*arch)
            v.co.y += lift*(.003+.011*arch)
        for v in c.part['Foot_'+side].data.vertices:
            toe = _soft((-v.co.y-.071)/.082)
            v.co.z *= 1-.4*toe
            v.co.y += .016*toe


def _lantern(c):
    # The bail peaks at x .327, y -.392, z 1.086. The palm bridges the
    # wrist and knuckles, with the fingertips curling under the wire.
    c.trails('Hand_L_Palm', [[
        (.325,-.337,1.084,.019,.018),(.326,-.355,1.091,.027,.021),
        (.326,-.374,1.096,.036,.023),(.327,-.396,1.101,.036,.019),
        (.327,-.408,1.101,.030,.014),(.326,-.411,1.099,.009,.004)]],
        sides=16,first=(1,0,0))
    for j, finger in enumerate(('Index','Middle','Ring','Pinky')):
        x = .3005+j*.0171
        z = 1.086-(.004,.000,.001,.007)[j]
        r = (.0091,.0093,.0089,.0079)[j]
        path = [(x,-.385,z+.019,r*.86),(x,-.405,z+.018,r*1.13),
                (x,-.414,z+.009,r*1.04),(x,-.414,z-.011,r),
                (x,-.407,z-.018,r*.97),(x,-.393,z-.018,r*.91),
                (x,-.382,z-.011,r*.84),(x,-.379,z-.006,r*.3),(x,-.38,z-.005,.00035)]
        c.trails('Hand_L_'+finger,[path],sides=12,first=(1,0,0))
    c.trails('Hand_L_Thumb', [[
        (.315,-.362,1.092,.012),(.302,-.369,1.084,.015),(.29,-.385,1.078,.012),
        (.291,-.405,1.074,.011),(.303,-.416,1.073,.009),(.31,-.416,1.073,.00045)]],sides=12)
    # A turned cap and vented crown, sharing the same centre and height as
    # the lamp in the first person renderer.
    rings = []
    for z, r in ((.813,.061),(.815,.07),(.818,.072),(.822,.072),(.824,.068),
                 (.834,.067),(.845,.064),(.852,.057),(.856,.048),(.86,.049)):
        rings.append([((.32658+r*cos(j*pi/24),-.392+r*sin(j*pi/24),z),(j/24,z*7)) for j in range(49)])
    c.mesh('LanternBase',[rings])
    rings = []
    for z,r in ((.985,.054),(.989,.057),(.993,.057),(.996,.052),
                (1.008,.043),(1.012,.031),(1.015,.032),(1.019,.039),
                (1.022,.039),(1.026,.035),(1.032,.021),(1.034,.002)):
        rings.append([((.32658+r*cos(j*pi/24),-.392+r*sin(j*pi/24),z),(j/24,z*7)) for j in range(49)])
    c.mesh('LanternCap',[rings])
    guards = []
    for sig in (-1,1):
        guards.append([(.32658+sig*.055*cos(j*pi/24),-.392-.055*sin(j*pi/24),.982-.117*j/24,.00158)
                       for j in range(25)])
        # The bail is wider than the vent cap. Seat its ends in the
        # support tubes on both sides of the reservoir.
        guards.append([(.32658+sig*.054,-.392,1.027,.0023),
                       (.32658+sig*.054,-.392,1.015,.0029),
                       (.32658+sig*.046,-.392,1.006,.0039),
                       (.32658+sig*.036,-.392,1.002,.0027)])
    c.trails('LanternGuards',guards,'LanternBail',sides=6)
    _bsdf(c.material('LanternBail')).inputs['Roughness'].default_value = .53


def _bag(c):
    _fabric(c.material('BagBody'), (107,65,46), 'bag')
    # Proper broad side towards the camera. Round out the base under the
    # weight of the contents and fold the mouth under the shoulder strap.
    rows = []
    for z,r in ((.59,.012),(.602,.065),(.617,.082),(.652,.087),(.733,.087),
                (.781,.083),(.813,.078),(.831,.079),(.836,.075),(.838,.001)):
        ring = []
        for j in range(41):
            a = 2*pi*j/40
            x = r*cos(a)
            y = r*.71*sin(a)
            ring.append(((-.236+x+.028*(z-.706),-.047+y-.18*x,z-.012*cos(a)),(j/20,(z-.59)*4)))
        rows.append(ring)
    c.mesh('BagBody',[rows])
    c.trails('BagFlapTrim',[_hem(rows,i,.00163) for i in (2,5,7)])
    for rear in (False,True):
        name = 'BagStrapB' if rear else 'BagStrapF'
        knots = [
            (-.216,.007,.818),(-.197,.084,.875),(-.143,.145,.962),
            (-.034,.174,1.141),(.061,.146,1.314),(.118,.081,1.409),(.124,-.034,1.447)
        ] if rear else [
            (-.198,-.091,.822),(-.168,-.123,.88),(-.108,-.157,.99),
            (-.04,-.169,1.108),(.034,-.179,1.234),(.084,-.18,1.326),
            (.119,-.144,1.399),(.123,-.091,1.439),(.124,-.034,1.447)]
        spine = _spline(knots,48)
        rows = []
        for i,(x,y,z) in enumerate(spine):
            ring = []
            for j in range(9):
                a = (j-4)/4
                ring.append(((x+.0166*a,y+(.0018*a*a)*(-1 if rear else 1),
                            z-.009*a*(1-_soft((z-1.32)/.11))), (j/8,i/14)))
            rows.append(ring)
        c.mesh(name,[rows])
        c.trails(name+'_Selvedge', [_piping([r[j][0] for r in rows],.00132) for j in (0,-1)],name,sides=5)


def _mirror(c):
    _fabric(c.material('BronzeMirrorDisc'),(145,126,83),'bronze')
    _bsdf(c.material('BronzeMirrorDisc')).inputs['Roughness'].default_value = .56
    c.trails('Hand_L_Palm',[[
        (.259,-.192,.823,.019,.014),(.262,-.202,.811,.023,.016),
        (.268,-.217,.794,.029,.018),(.273,-.225,.769,.027,.017),
        (.274,-.23,.748,.022,.012),(.275,-.23,.736,.007,.004)]],sides=14,first=(1,0,0))
    # Handle lies between palm and bent middle phalanges. Model the fabric
    # dye as a continuous fingertip surface with rounded, unbroken ends.
    for j, finger in enumerate(('Index','Middle','Ring','Pinky')):
        r = (.008,.0081,.0077,.0066)[j]
        z = .79-j*.015
        x = .295-.0015*j
        pts = [(x-.012,-.225,z+.002,r*1.06),(x,-.237,z,r*1.18),
               (x-.003,-.257,z-.002,r),(x-.017,-.268,z-.003,r),
               (.259,-.266,z-.004,r*.97),(.251,-.256,z-.004,r*.86),
               (.25,-.249,z-.003,r*.64),(.251,-.246,z-.002,.0003)]
        rows = _sweep(pts,sides=12,n=24)
        c.mesh('Hand_L_'+finger,[rows[:13]])
        c.mesh('Hand_L_'+finger+'_Dye',[rows[12:]])
    c.trails('Hand_L_Thumb', [[
        (.257,-.206,.804,.011),(.248,-.223,.795,.014),(.243,-.24,.786,.011),
        (.243,-.26,.78,.010),(.251,-.27,.777,.009),(.26,-.274,.775,.008),
        (.267,-.273,.775,.0004)]], sides=12)
    # Convert the displaced, spherical-looking disk to a shallow circular
    # bronze plate with a cast double rim and a stepped handle.
    x,y,z = .268,-.249,.864
    c.trails('BronzeMirrorHandle',[[
        (x,y,.694,.001),(x,y,.7,.012),(x,y,.709,.013),(x,y,.717,.008),
        (x,y,.734,.009),(x,y,.779,.01),(x,y,.799,.01),
        (x,y,.805,.015),(x,y,.815,.014),(x,y,.826,.004)]],sides=16)
    rows = []
    for depth,r in ((-.006,.0003),(-.006,.019),(-.005,.045),(-.004,.052),
                    (-.005,.055),(-.004,.056),(.003,.056),(.005,.052),(.006,.04),(.007,.0003)):
        ring = []
        for j in range(65):
            a = 2*pi*j/64
            dx,dz = r*cos(a),r*sin(a)
            ring.append(((x+dx,y+depth,z+dz),(.5+dx*6.7,.5+dz*6.7)))
        rows.append(ring)
    c.mesh('BronzeMirrorDisc',[rows[::-1]])
    rims = []
    for radius,depth,r in ((.048,-.005,.001),(.054,-.005,.0025),(.053,.004,.00175)):
        rims.append([(x+radius*cos(a*pi/32),y+depth,z+radius*sin(a*pi/32),r) for a in range(65)])
    c.trails('BronzeMirror_Rim',rims,sides=8)
    c.trails('YemTie', [[
        (-.041,-.118,1.225,.0028),(-.051,-.099,1.27,.0026),
        (-.062,-.069,1.305,.0026),(-.064,-.005,1.33,.0028),(0,.052,1.332,.003),
        (.064,-.005,1.33,.0028),(.062,-.069,1.305,.0026),(.051,-.099,1.27,.0026),
        (.041,-.118,1.225,.0028)]],sides=8)


def _ironwood(c):
    # Thick anchors, two exposed collarbones and forked roots. The back
    # anchors sit *inside* the shoulders, clear of the head and hair.
    trunks = [
        [(.096,.024,1.756,.036),(.173,.084,1.884,.029),(.231,.072,1.919,.018),
         (.299,.091,1.98,.015),(.34,.084,2.043,.001)],
        [(-.071,.018,1.744,.039),(-.187,.051,1.855,.031),(-.232,.044,1.946,.021),
         (-.285,.029,2.002,.017),(-.368,.02,2.101,.001)],
        [(-.034,-.15,1.67,.049),(.012,-.248,1.668,.036),(.103,-.311,1.699,.023),
         (.193,-.333,1.711,.017),(.255,-.302,1.671,.012),(.332,-.278,1.59,.0006)],
        [(.023,-.144,1.655,.044),(-.045,-.239,1.634,.034),(-.154,-.288,1.646,.023),
         (-.213,-.304,1.638,.017),(-.291,-.317,1.582,.012),(-.326,-.293,1.526,.0005)],
        [(-.056,-.146,1.69,.04),(-.025,-.267,1.597,.031),(.023,-.31,1.516,.028),
         (.058,-.329,1.415,.019),(.017,-.333,1.307,.015),(-.053,-.265,1.21,.009),
         (-.13,-.218,1.065,.00045)],
        [(.12,-.035,1.793,.037),(.249,.012,1.851,.021),(.338,.045,1.871,.015),
         (.392,.064,1.916,.0005)],
        [(-.093,-.041,1.751,.039),(-.189,.059,1.801,.024),(-.316,.086,1.825,.014),
         (-.427,.097,1.906,.001)]
    ]
    forks = []
    rng = random.Random(830)
    for index, knots in enumerate(trunks):
        c.trails('LimRoot_'+str(index),[knots],sides=14,n=38,bark=1.08)
        spine = _spline(knots,33)
        # Fine strands split off at knuckles, not uniformly around the torso.
        for i in rng.sample(range(6,26), 14 if 2<=index<=4 else 3):
            base = V(spine[i,:3])
            aim = V(spine[i+4,:3])-base
            sign = rng.choice((-1,1))
            tangent = V((.035*sign,rng.uniform(-.036,.018),rng.uniform(-.032,.006)))
            a = base + .59*aim + tangent
            b = a + .8*aim + V((rng.uniform(-.025,.025),-.011,-.026))
            tip = b + .8*tangent + V((.009,-.012,-rng.uniform(.016,.085)))
            r = max(.003,spine[i,3]*rng.uniform(.2,.49))
            forks.append([(*base,r),(*a,r*.7),(*b,r*.46),(*tip,.0003)])
            if i%3==0:
                forks.append([(*a,r*.5),(*a+.41*aim-tangent,.002),(*a+.8*aim-1.44*tangent,.0002)])
    c.trails('LimRoot_Ribs',forks,sides=6,bark=.91)
    wood = []
    for sign,side in ((-1,'R'),(1,'L')):
        # Broad ragged plates of exposed bark meet at a split down the sternum.
        for j in range(6):
            z = 1.829-.038*j + .012*sin(4*j+sign)
            y = -.233+.017*j
            width = (.196-.012*j)*(1+.071*sin(3*j))
            wood.append([
                (sign*.007,y+.042,z-.011,.015,.017),
                (sign*.035,y-.024,z-.013,.034,.023),
                (sign*.083,y-.019,z-.011,.038,.025),
                (sign*width*.76,y-.005,z+.011,.035,.023),
                (sign*width,y+.064,z+.029,.019,.022)])
        shoulder = []
        for i in range(9):
            f = i/8
            shoulder.append([
                (sign*.041,-.169,1.848+f*.062,.014),
                (sign*.114,-.212+.012*f,1.835+f*.071,.018),
                (sign*.191,-.225,1.81+.088*f,.021),
                (sign*.258,-.244+.016*f,1.779+.133*f,.021),
                (sign*.295,-.228,1.72+.126*f,.008)])
        c.trails('Sleeve_'+side+'_Yoke',shoulder,sides=8,n=16,bark=1.)
        # Taper the exposed forearm into the wrist and the back of the hand.
        key = side.lower()+'_'
        el,wr = c.p[key+'elbow'],c.p[key+'wrist']
        palm = c.part['Hand_'+side+'_Palm'].data.vertices
        center = sum((v.co for v in palm),V())/len(palm)
        grain = []
        for i in range(11):
            a = i*2*pi/11
            path = []
            for j in range(9):
                t = j/8
                v = el.lerp(wr,.47+t*.53) if j<8 else wr.lerp(center,.68)
                angle = a + .26*sin(5*t+i)
                v += (.041-.012*t)*V((cos(angle),sin(angle),0))
                path.append((*v,.004+.007*sin(pi*t)))
            grain.append(path)
        c.trails('Arm_'+side+'_RootVeins',grain,sides=6,bark=.94)
    c.trails('ChestBark',wood,'Torso',sides=12,n=16,first=(0,1,0),bark=.97)
    # Replace the flat pale nail with a tapered curve continuous with the pinky.
    c.trails('Hand_R_LongPinkyNail', [[
        (-.526,-.718,.685,.005),(-.53,-.734,.675,.0046),(-.532,-.748,.669,.0035),
        (-.535,-.761,.67,.0021),(-.535,-.768,.674,.0005)]],sides=8)


def refine(k,col,P,meshes):
    """Dress an imported character before skinning, in Blender bind space."""
    c = _Tailor(k,col,P,meshes)
    _hands(c)
    _creases(c)
    if k in ('01','08','10'):
        if k != '08':
            _resting_hand(c)
        coat = {'01':'Windbreaker','08':'AoHuyetDu','10':'AoTuThan'}[k]
        _panels(c,coat)
        for side in ('L','R'):
            _sleeve(c,side)
    if k == '01':
        _fabric(c.material('Windbreaker'),(74,90,69),'rain')
        _bsdf(c.material('Windbreaker')).inputs['Roughness'].default_value = .434
        _fabric(c.material('Khaki_PantLeg_L'),(75,68,54),'khaki')
        _panels(c,'InnerTee')
        _bag(c)
        _lantern(c)
        _sneakers(c)
    elif k == '08':
        _fabric(c.material('AoHuyetDu'),(94,16,23),'mud')
        _ironwood(c)
    elif k == '10':
        _fabric(c.material('AoTuThan'),(154,115,85),'cotton')
        _bsdf(c.material('YemSen')).inputs['Roughness'].default_value = .57
        _panels(c,'YemSen')
        _mirror(c)
        _silk_hem(c)


def _sneakers(c):
    # Widths and heights along the insole, back to toe. Slight turnout comes
    # from the x offset along the welt. Both the lace and mud survive GLB.
    sections = [(.079,.0002,.066),(.071,.038,.102),(.022,.052,.128),
                (-.031,.050,.13),(-.079,.052,.101),(-.137,.057,.073),
                (-.169,.053,.062),(-.187,.041,.054),(-.198,.00025,.034)]
    for sign,side in ((1,'L'),(-1,'R')):
        name = 'Foot_'+side
        mat = c.material(name)
        _fabric(mat,(60,58,54),'khaki')
        _bsdf(mat).inputs['Roughness'].default_value = .73
        def cx(y):
            return sign*(.142-.098*y)
        upper, sole, welt = [],[],[]
        for i, (y,w,h) in enumerate(_spline(sections,35)):
            ring, rim, edge = [],[],[]
            for j in range(25):
                a = j*2*pi/24
                x = cx(y)+w*cos(a)
                z = .021 + (h-.021)*max(0,sin(a))**.69
                ring.append(((x,y,z),(j/24,.01+z*5.7)))
                rim.append(((cx(y)+1.065*w*cos(a),y,.012+.011*sin(a)),(j/24,i/34)))
                edge.append(((cx(y)+1.045*w*cos(a),y,.026+.007*sin(a)),(j/24,i/34)))
            upper.append(ring)
            sole.append(rim)
            welt.append(edge)
        for grid in (upper,sole,welt):
            for index in (0,-1):
                x,y,z = grid[index][0][0]
                for j,(p,uv) in enumerate(grid[index]):
                    grid[index][j] = ((cx(y), y, p[2]),uv)
        c.mesh(name,[upper])
        c.mesh(name+'_Sole',[sole])
        c.mesh(name+'_Welt',[welt])
        laces = []
        for i in range(5):
            y = -.048-.016*i
            z = .125-.009*i
            for d in (-1,1):
                laces.append([(cx(y)+d*.029,y,z-.019,.00247),
                              (cx(y),y-.008,z-.002,.00261),
                              (cx(y)-d*.029,y-.016,z-.023,.00228)])
        c.trails(name+'_Laces',laces,name+'_Sole',sides=5)

