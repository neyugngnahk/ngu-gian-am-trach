"""Modal deformation for hair ends and loose panels shared by Blender and the player."""
import re
import numpy as np
from math import sin,pi
from mathutils import Vector
HAIR=re.compile('Hair_Wisps|FaceDrape|FloorHairCape|HairSide|MessyLock|BobBack|WetBang|Curtain90|LooseLock|StrayHair|SideSweep')
HEM=re.compile('^Ao|^Vay|Windbreaker|JacketZip|YemSen|InnerTee|ShirtBody|WaxDrop|QuanLinh_PantLeg|Skirt|^Tunic')
def secondary(o,k,P):
    name=o.name.split('_',1)[-1]
    hair=HAIR.search(name)
    if not hair and (not HEM.search(name) or 'Sleeve' in name):return
    xyz=np.empty(len(o.data.vertices)*3,np.float32)
    o.data.vertices.foreach_get('co',xyz)
    xyz=xyz.reshape(-1,3)
    x,y,z=xyz.T
    h=P['H']
    if hair:
        # Cantilever weighting. Roots stay still and the taper absorbs the sway.
        locked=P['head_center'].z+(.069 if ('Bang' in name or 'Curtain' in name or k=='01') else .012)
        span=locked-z.min()
        if span<=.008:return
        falloff=np.clip((locked-z)/max(.08,min(.65,span)),0,1)**2
        d=min(.034,span*.055)*falloff
        delta=np.column_stack((d*(.85+.13*np.cos(6*z)),d*(.26+.43*np.sin(7*z)),d*x*.41))
        label='Lag'
    else:
        # A continuous wave across a shell, piping and folded lining avoids split seams.
        long=k in ('08','10') or 'AoDai' in name or 'Vay' in name
        f=np.clip(((.55 if long else .65)-z/h)/(.46 if long else .22),0,1)
        d=(.031 if long else .0085)*f*f
        if d.max()<.00015:return
        delta=np.column_stack((d*(.77+.23*np.sin(10*z+3*y)),d*(.32+np.sin(11*x+6*z)*.51),d*.15*np.sin(7*x+3*y)))
        label='Draft'
    if o.data.shape_keys is None:o.shape_key_add(name='Basis',from_mix=False)
    key=o.shape_key_add(name=label,from_mix=False)
    key.slider_min=-1
    key.data.foreach_set('co',np.ascontiguousarray(xyz+delta,dtype=np.float32).ravel())
    o.data.update()

def animate(o,k):
    # Authored after GLB export. The game drives the same controls from action time.
    if not o.data.shape_keys:return
    for key in o.data.shape_keys.key_blocks:
        if key.name=='Blink' and k not in ('08','10'):
            frame=17+(int(k)*17)%37
            curve=[(1,0),(frame-3,0),(frame,1),(frame+2,.45),(frame+5,0),(73,0)]
        elif key.name in ('Lag','Draft'):
            phase=.63*int(k)+(.94 if key.name=='Lag' else .0)
            curve=[(f+1,.32*sin(f*pi/36+phase)+.13*sin(f*pi/18+phase-.6)) for f in range(0,73,3)]
        else:continue
        for frame,value in curve:
            key.value=value
            key.keyframe_insert('value',frame=frame)
        key.value=0.

