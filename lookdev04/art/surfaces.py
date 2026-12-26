"""Run with py -3.13. PNG top row at v=1 (Three TextureLoader flipY=true).
UV0: seal circumference x 2.92 m, plaster 2.35 m square. White tint.
Base sRGB, NR linear straight alpha. Tangent +Y, alpha = roughness.
"""
from pathlib import Path
import numpy as np
from scipy.ndimage import map_coordinates
from PIL import Image
out=Path(__file__).resolve().parents[1]/'override'/'textures'
N=1024
y,x=np.indices((N,N),dtype='f')/N
rng=np.random.default_rng(42703)
def noise(w,h=None,u=x,v=y):
    h=h or w
    return map_coordinates(rng.standard_normal((h,w),dtype='f'),[v*h,u*w],order=3,mode='grid-wrap')
def sat(a):return np.clip(a,0,1)
def rgb(a):return a[...,None]
def save(tag,col,z,r,aspect):
    dx=(np.roll(z,1,1)-np.roll(z,-1,1))*.5*aspect
    dy=(np.roll(z,-1,0)-np.roll(z,1,0))*.5
    inv=1/np.sqrt(1+dx*dx+dy*dy)
    nr=np.stack([.5+.5*dx*inv,.5+.5*dy*inv,.5+.5*inv,r],axis=-1)
    for suffix,data in [('base',col/255),('nr',nr)]:
        f=out/(tag+'-'+suffix+'.png')
        arr=np.rint(sat(data)*255).astype('uint8')
        Image.fromarray(arr).save(f)
        a=np.asarray(Image.open(f))
        assert np.array_equal(a,arr)
        if suffix=='nr':
            assert np.abs(np.linalg.norm(a[:,:,:3]/127.5-1,axis=2)-1).max()<.007
        print(f.name,a.shape,a.min((0,1)),a.mean((0,1)).round(1),a.max((0,1)))
        for axis in [0,1]:
            b=np.abs(a.astype(float)-np.roll(a,1,axis))
            print('edge/mean',round(b.take(0,axis).mean()/b.mean(),2))
def seal():
    u=x+.009*noise(5,4)+.002*noise(13,11)+.0007*noise(45,42)+.0003*noise(122,153)
    ring=33*u+.41*noise(13,5,u)+.09*noise(51,21,u)
    veins=np.exp(-9*np.sin(np.pi*ring)**2)
    grain=noise(305,24,u)+.52*noise(510,96,u)
    fiber=noise(114,9,u)
    dust=noise(760)
    wear=noise(12,14,u)+.64*noise(38,44,u)+.41*noise(105,133,u)+.25*grain+.21*dust
    flake=sat((wear-1.48)*3)
    resin=sat((noise(66,19,u)+.32*grain-1.65)*4)*(1-flake)
    crack=np.zeros_like(x)
    for i in range(32):
        d=abs((u-rng.random()+.5+.0011*noise(3,35))%1-.5)
        length=abs((y-rng.random()+.5)%1-.5)/rng.uniform(.03,.41)
        crack=np.maximum(crack,sat((1-length**1.7)*rng.uniform(.75,3.4)-d*N+.17*dust))
    pore=sat((-grain-1.48)*2)
    checks=sat(1.25-abs(noise(48,21,u)+.13*noise(117,85,u)+.038*dust)*10)*sat(.55+wear*.55)
    resin*=sat(noise(69,66,u)+.45)*(1-crack)
    tone=43+5*noise(10,4,u)+3*fiber+3*grain+4*dust-5*veins+4*wear+15*flake-11*pore-19*checks
    col=rgb(np.maximum(tone,15)*(1-.71*crack))*[1,.846,.729]+rgb(flake)*[0,3,5]+rgb(resin)*[5,0,-2]
    z=.12*fiber+.068*grain-.08*veins-.18*pore+.065*dust-.24*flake-.86*crack+.23*resin-.48*checks
    # Independent periodic fracture cells keep plaster's seed unchanged.
    from scipy.spatial import cKDTree
    local=np.random.default_rng(407)
    size=np.array([49,37])
    tree=cKDTree(local.random((1540,2))*size,boxsize=size)
    coords=np.stack([u+.0009*grain,y+.002*wear],axis=-1)%1
    dist,idx=tree.query(coords*size,k=2)
    edge=dist[:,:,1]-dist[:,:,0]
    foot=sat(1.3-abs((y-.87+.5)%1-.5)*8)
    split=sat(1.45-edge*14)*sat(.73+.38*wear+.32*foot)
    plate=local.standard_normal(1540)[idx[:,:,0]]*sat(edge*13)
    pitch=sat((fiber+.54*wear-.62)*1.8)*(1-split)
    col=col*rgb((1-.59*split)*(1-.44*pitch)*(.94-.22*foot))+rgb(4*plate+1.8*grain)
    z+=.098*plate-.63*split+.13*pitch+.04*grain
    rough=.67+.034*wear+.025*grain+.08*flake+.17*crack-.43*resin-.36*pitch+.08*foot+.14*split
    save('seal',np.maximum(col,4),z,np.clip(rough,.17,.96),1.86)
def plaster():
    dust=noise(915)
    sand=noise(365)+.68*dust
    haze=noise(4)+.6*noise(9)+.37*noise(21)+.26*noise(53)+.18*noise(116)
    drip=noise(42,5)+.5*noise(112,12)
    damp=sat((haze+.48*drip-.24)*.48)
    field=.34*haze+.94*noise(6,4)+.29*noise(21,14)+.14*noise(63)+.065*noise(160)+.025*sand
    chip=sat((field-1.18)*16)
    rim=sat(1-abs(field-1.14)*9)
    pits=sat((sand-1.86)*2)
    fissure=sat(1-abs(noise(6)+.074*noise(34)+.024*noise(129))*32)*sat(field+.08)
    tone=176-4*haze-13*damp-42*chip+13*rim-5*drip+3*noise(90)+4*sand-14*pits-42*fissure
    col=rgb(tone)*[1,.921,.802]-rgb(damp)*[0,5,7]+rgb(chip)*[0,1,6]
    z=.48*noise(32)+.18*noise(116)+.09*sand-1.32*chip+.22*rim-.36*pits-.63*fissure
    save('plaster',col,z,np.clip(.857-.18*damp+.043*sand+.065*chip,.49,.99),1)
seal()
plaster()
