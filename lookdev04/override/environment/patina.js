import * as T from '../three.js'
// Repeatable grain fields in local metres. Keep procedural maps ready while the authored pair loads.
import {water} from './water.js'
import {tiles} from './tiles.js'
import {joinery} from './joinery.js'
import {finishGrain, sampleSheet} from './surface-grain.js'
let state=31051996
export function rand(){state=(Math.imul(1664525,state)+1013904223)>>>0;return state/4294967296}
const lattice=Float32Array.from({length:65536},rand)
function h(x,y){return lattice[(x&255)+((y&255)<<8)]}
const frac=t=>t-Math.floor(t),clamp=t=>Math.max(0,Math.min(1,t))
function n(x,y,m,k=m){
 x*=m;y*=k;const i=Math.floor(x),j=Math.floor(y)
 let u=x-i,v=y-j;u*=u*(3-2*u);v*=v*(3-2*v)
 const x1=(i+1)%m,y1=(j+1)%k,a=h(i,j),b=h(x1,j),c=h(i,y1),d=h(x1,y1)
 return (a+(b-a)*u)*(1-v)+(c+(d-c)*u)*v
}
function mapped(data,N,srgb=false){
 const t=new T.DataTexture(data,N,N)
 if(srgb)t.colorSpace=T.SRGBColorSpace
 t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter
 t.wrapS=t.wrapT=T.RepeatWrapping;t.generateMipmaps=true
 t.anisotropy=4;t.needsUpdate=true
 return t
}
function build(kind){
 const N=kind==='roof'?512:kind==='metal'?256:512,size=N*N
 const color=new Uint8ClampedArray(size*4),normal=new Uint8ClampedArray(size*4)
 const heights=new Float32Array(size)
 for(let i=0;i<size;i++){
  const u=i%N/N,v=Math.floor(i/N)/N
  const d1=n(u,v,4),d2=n(u,v,8),d3=n(u,v,16),d4=n(u,v,32),d5=n(u,v,64),d6=n(u,v,128),fine=rand()-.5
  const fbm=.29*d1+.23*d2+.17*d3+.14*d4+.1*d5+.07*d6, broad=fbm-.5
  const pits=clamp(1.15-2*d6+fine*.45)
  let l=189+broad*219+fine*40,green=0,blue=0,height=fbm*3+pits*.25+fine*.1,rough=.83
  if(kind==='seal'||kind==='wood'){
   const grain=u+.009*Math.sin(v*12.566)+.012*(d2-.5)+.004*(d4-.5)
   const G=n(frac(grain),v,128,6),F=n(frac(grain+fine*.001),v,246,32)
   const scratch=Math.abs(Math.sin((grain*150+d2)*Math.PI))
   const crack=clamp((.15-scratch)*10)*clamp((F-.46)*12)
   const plank=frac(7*u+.003*(d6-.5)),edge=Math.min(plank,1-plank)
   const seam=clamp((.031-edge)*43),patch=h(Math.floor(7*u),77)-.5
   l=181+72*patch+115*broad+100*(G-.5)+72*(F-.5)+fine*65-99*crack-147*seam
   blue=18*broad; height=.15*F+.43*G+fbm*.34-.42*crack-1.5*seam+.1*fine;rough=.69+.3*broad
   if(kind==='seal'){
    const split=clamp((n(frac(grain+.009*d4),v,75,4)-.77)*9)*clamp(4*(d2-.3))
    l=163+125*broad+116*(G-.5)+94*(F-.5)+fine*72-133*split-87*crack
    height=.38*F+.37*G+.48*fbm-.61*crack-1.08*split+.18*fine
    rough=.569+.54*broad+.24*split
   }
  }else if(kind==='clay'||kind==='roof'){
   const roof=kind==='roof',rows=roof?10:6
   const gy=v*rows,gx=u*rows+(roof?.5*(Math.floor(gy)%2):0)
   const dx=Math.abs(frac(gx)-.5),dy=frac(gy)
   const edge=roof?Math.min(.5-dx,dy,.82+.18*Math.sqrt(Math.max(0,1-4*dx*dx))-dy):Math.min(.5-dx,dy,1-dy)
   const chip=clamp((.053-edge+(d5-.6)*.053+pits*.021)*26)
   const pat=h(Math.floor(gx),Math.floor(gy)+28)
   const moss=clamp((fbm+.12*pits-.65)*10)
   l=180+(pat-.44)*77+141*broad+fine*23+pits*15-110*chip-72*moss
   green=72*moss; blue=23*moss;height=.14*d6+.13*d5+.18*d4+.26*fbm-1.6*chip+fine*.067+(roof?1.1*dy:0)
   rough=roof?.68+.24*broad:.24+.45*clamp(3*(fbm-.4))+.1*pits+.17*chip
  }else if(kind==='plaster'){
   const run=n(u,v,96,7)
   const damp=clamp(6.8*(.59-fbm+.14*(run-.5))),scar=clamp(75*(.412-fbm-.046*(run-.5)-fine*.037))
   l=210+136*broad+fine*35-48*damp-53*scar+20*run
   green=damp*10;blue=-damp*8; height=3*fbm-.65*scar+fine*.25
  }else{
   const oxide=clamp((.45-fbm+.09*fine)*12);l-=65*oxide;green=60*oxide;blue=51*oxide;rough=.43+.4*oxide
  }
  const j=4*i
  color[j]=l;color[j+1]=l+green;color[j+2]=l+blue;color[j+3]=255
  heights[i]=height;normal[j+3]=255*rough
 }
 for(let i=0;i<size;i++){
  const right=i%N===N-1?i-N+1:i+1,up=(i+N)%size
  const dx=heights[i]-heights[right],dy=heights[i]-heights[up],inv=127/Math.sqrt(1+dx*dx+dy*dy)
  normal[4*i]=128+dx*inv;normal[4*i+1]=128+dy*inv;normal[4*i+2]=128+inv
 }
 const map=mapped(new Uint8Array(color.buffer),N,true)
 const normalMap=mapped(new Uint8Array(normal.buffer),N)
 return {map,normalMap}
}
const palette={
 SealTimber:['seal',0x655450],SealStone:['stone',0x71899b],
 Bamboo_Dark:['wood',0x596549],Wood_Panel:['wood',0x927056],LimWood_Aged:['wood',0x78513b],LimWood_Dark:['wood',0x523b30],Wood_Floor:['wood',0xa68067],
 MoonWindow_Glow:['stone',0x7993a7],BatTrang_Floor:['clay',0x97533c],Yard_WetBrick:['wet',0x9a5e47],
 Brass_Old:['metal',0xbb944f],Paper_Do:['stone',0xeddcb4],Talisman_Yellow:['stone',0xe9b754],Gold_Aged:['metal',0xd09b50],
 Blood_Resin:['resin',0x7d1b12],Fabric_Aged:['stone',0xb8a483],Iron_Rust:['metal',0x5c4840],Red_Lacquer:['wood',0x9a3625],
 Plaster_Damp:['stone',0xb2afa3],Ridge_Mortar:['stone',0x898983],Roof_NgoiMuiHai:['roof',0x754b3e],
 Ceramic_Sanh:['ceramic',0x8c5941],Bluestone_Moss:['stone',0x687775],Red_Silk:['wood',0xb82316],Dirt_Basement:['stone',0x766152],
 CotTran_Cursed:['wood',0x4d3027],HuyetHuyet_Earth:['stone',0x7d4431],Ember_Glow:['ember',0xff9a42],Foliage_Night:['plant',0x37553d],
 Nail_New:['metal',0x9a9590],Candle_Wax:['stone',0xffdfb2],Candle_Flame:['fire',0xffda92],Mirror_Old:['metal',0xc5cebe],Well_Water:['water',0x223e4d]
}
// Swap both maps together. Partial or invalid pairs leave the procedural material intact.
async function loadPair(material,kind){
 const loader=new T.TextureLoader()
 const pair=await Promise.allSettled(['base','nr'].map(part=>
  loader.loadAsync(new URL('../textures/'+kind+'-'+part+'.png',import.meta.url).href)))
 const [base,nr]=pair.map(item=>item.value)
 if(!base||!nr||base.image.width!==nr.image.width||base.image.height!==nr.image.height){
  base?.dispose();nr?.dispose()
  return
 }
 for(const t of [base,nr]){
  t.wrapS=t.wrapT=T.RepeatWrapping
  t.anisotropy=8
 }
 base.colorSpace=T.SRGBColorSpace
 nr.colorSpace=T.NoColorSpace
 material.map=base
 material.normalMap=nr
 material.color.setHex(0xffffff)
 material.metalness=0
 material.roughness=1
 material.needsUpdate=true
}
// Merged fixed meshes use house coordinates. Keep rain wash off interior plaster.
function weatherSurface(material,tag){
 const previous=material.onBeforeCompile
 if(tag==='seal')material.userData.sealGlow={value:0}
 material.onBeforeCompile=shader=>{
  previous.call(material,shader)
  shader.vertexShader='varying vec3 houseP;\n'+shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n houseP=position;')
  shader.fragmentShader='varying vec3 houseP;\n'+shader.fragmentShader
  if(tag==='lime'){
   shader.fragmentShader=shader.fragmentShader.replace('#include <color_fragment>',`
    #include <color_fragment>
    if(houseP.z<.5){
     float bounce=1.-smoothstep(1.34,2.7,abs(houseP.x-10.));
     diffuseColor.rgb*=1.+bounce*vec3(.52,.66,.72);
    }
    if(houseP.z>9.){
     float t=houseP.x+houseP.z;
     float elevation=houseP.y;
     float grain=texture2D(map,vMapUv*2.8).g;
     float drip=texture2D(map,vec2(t*.92+.12*grain,elevation*.28)).r;
     float patchiness=.12*sin(t*2.8)+.09*cos(t*8.3)+grain*.55+drip*.55;
     float baseWet=1.-smoothstep(.04,.58,elevation-patchiness*.62);
     float rimWet=smoothstep(1.02,1.94,elevation+patchiness*.89);
     float stain=clamp(baseWet+rimWet+.23*drip,0.,1.);
     float moss=smoothstep(.23,.55,patchiness)*stain;
     diffuseColor.rgb*=mix(vec3(.86,.92,.94),vec3(.39,.51,.47),stain);
     diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.021,.038,.019)*(.45+grain),moss*.73);
    }
   `)
  }else if(tag==='seal'){
   shader.uniforms.sealGlow=material.userData.sealGlow
   shader.fragmentShader='uniform float sealGlow;\n'+shader.fragmentShader
   shader.fragmentShader=shader.fragmentShader.replace('#include <opaque_fragment>',`
    // Indirect warm light near the altar. Tint the return by the wood reflectance.
    vec3 lanternDelta=vec3(9.93,1.67,3.85)-houseP;
    float bounce=.17+.83*max(dot(normal,mat3(viewMatrix)*normalize(lanternDelta)),0.);
    float knots=clamp(.135+diffuseColor.r*12.4,.14,1.42);
    float wick=exp(-abs(houseP.y-1.61)*5.7);
    vec3 ember=mix(vec3(.067,.051,.042),vec3(.243,.079,.035),wick);
    float edge=smoothstep(.90,1.50,houseP.y)*(1.-smoothstep(1.72,2.43,houseP.y));
    ember*=1.+.26*edge+wick*wick*.98;
    outgoingLight+=ember*bounce/(.44+dot(lanternDelta,lanternDelta))*knots*sealGlow;
    #include <opaque_fragment>
   `)
  }else{
   shader.fragmentShader=shader.fragmentShader.replace('#include <opaque_fragment>',`
    float beamZ=houseP.z-.26*(13.4-houseP.x)-.52*houseP.y;
    float spread=.08+texture2D(map,vMapUv*1.83).r*.093;
    float slant=1.-smoothstep(.09,.26+spread,abs(beamZ-3.43));
    float panes=.46+.54*smoothstep(.017,.05,abs(beamZ-3.36));
    float reach=smoothstep(9.98,10.79,houseP.x)*(1.-smoothstep(13.4,13.7,houseP.x));
    float spill=exp(-1.8*abs(beamZ-3.43));
    float receiver=${tag==='wood'?'1.-smoothstep(.01,.065,abs(houseP.y))':'smoothstep(12.95,13.13,houseP.x)*(1.-smoothstep(.64,1.47,houseP.y))'};
    outgoingLight+=vec3(.060,.063,.071)*(slant*panes+spill*.58*(1.-smoothstep(.08,.19,abs(houseP.y))))*reach*receiver*(.28+texture2D(map,vMapUv).r);
    #include <opaque_fragment>
   `)
  }
 }
 material.customProgramCacheKey=()=> 'house-03-'+tag
}
export function batches(scene){
 const samples=sampleSheet()
 const groups=new Map(),materials={},tex={},exterior={rain:{clock:{value:0},force:{value:1}}}
 function mat(tag){
  const kind=({wet:'clay',ceramic:'metal',stone:'plaster',lime:'plaster',plant:'plaster'})[tag]||tag
  if(tag==='fire'||tag==='ember')return new T.MeshBasicMaterial({vertexColors:true,toneMapped:false})
  const options={vertexColors:true,roughness:.8,metalness:0}
  if(['seal','clay','wood','roof','metal','plaster'].includes(kind)){
   if(!tex[kind])tex[kind]=build(kind)
   Object.assign(options,tex[kind])
  }
  if(tag==='metal')Object.assign(options,{metalness:.53,roughness:.43})
  if(tag==='wet'||tag==='clay'||tag==='roof')options.roughness=tag==='wet'?.94:1.26
  if(tag==='wood')options.roughness=.86
  if(tag==='ceramic'||tag==='resin'||tag==='water')options.roughness=.29
  if(tag==='plant')Object.assign(options,{side:T.DoubleSide,roughness:.42,normalScale:new T.Vector2(.27,.27)})
  if(tag==='seal')Object.assign(options,{roughness:.85,metalness:.12})
  if(tag==='resin')options.roughness=.17
  const m=new T.MeshStandardMaterial(options)
  if(tag==='lime'||['seal','clay','wood','roof'].includes(kind)){
   m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <roughnessmap_fragment>','float roughnessFactor = clamp(roughness * texture2D(normalMap,vNormalMapUv).a,0.1,1.0);')}
   m.customProgramCacheKey=()=> 'patina'
  }
  if(tag==='water'||tag==='wet')water(m,tag==='water',exterior.rain)
  if(tag==='seal'||tag==='lime'){
   m.color.setHex(palette[tag==='seal'?'SealTimber':'Plaster_Damp'][1])
   loadPair(m,tag==='seal'?'seal':'plaster')
  }
  if(['wood','stone','lime','seal'].includes(tag))weatherSurface(m,tag)
  if(['wood','wet','lime','seal','stone'].includes(tag))finishGrain(m,tag,samples)
  return m
 }
 // Preserve authored UVs across de-indexing. Project meshes without UVs.
 function add(geom,key,name='',tone=null,channel='fixed'){
  const [surface,hex]=palette[key]||palette.LimWood_Aged
  const tag=key==='Plaster_Damp'&&/^(Wall_|Yard_Wall_)/.test(name)?'lime':surface
  const screen=name.startsWith('Prop33_Paper_')
  const drawer=name.startsWith('Prop23_Drw')
  const color=new T.Color(tag==='lime'||tag==='seal'?0xffffff:screen?0xd29d66:drawer?0x99694b:(tone??hex))
  const g=geom.index?geom.toNonIndexed():geom
  // Stock Three primitives from dress() carry unit UVs unrelated to the house scale.
  const source=geom.type==='BufferGeometry'||geom.userData.keepUV?g.attributes.uv:null
  const leafTip=tag==='plant'?new T.Color(0x94a365):null
  for(const a of Object.keys(g.attributes))if(a!=='position'&&a!=='normal')g.deleteAttribute(a)
  const p=g.attributes.position,n=g.attributes.normal,uv=new Float32Array(p.count*2),rgb=new Float32Array(p.count*3)
  const scale=tag==='wood'?1.72:tag==='roof'?1.43:tag==='wet'||tag==='clay'?1.8:tag==='metal'?.56:2.35
  const beam=tag==='wood'&&/Beam|Truss|Rail|Skirt|Trung|Lintel|Pole|Rung|Top|Cross|Thresh|Coil/.test(name)
  const shift=name.startsWith('Floor_GianGiua')?.34:rand()*.54
  for(let j=0;j<p.count;j+=3){
   const ax=Math.abs(n.getX(j)),ay=Math.abs(n.getY(j)),az=Math.abs(n.getZ(j)),horizontal=ay>ax&&ay>az
   for(let i=j;i<j+3;i++){
    const x=p.getX(i),y=p.getY(i),z=p.getZ(i)
    const u=horizontal?x:(ax>az?z:x),v=horizontal?z:y
    const flip=tag==='wood'&&(beam||horizontal)
    if(source){
     uv[i*2]=source.getX(i);uv[i*2+1]=source.getY(i)
    }else{
     uv[i*2]=(flip?v:u)/scale+(tag==='wood'?shift:0)
     uv[i*2+1]=(flip?u:v)/scale
     if(tag==='seal'){
      let a=Math.atan2(x-10,z-3.1)/(2*Math.PI)
      const j0=Math.atan2(p.getX(j)-10,p.getZ(j)-3.1)/(2*Math.PI)
      a-=Math.round(a-j0)
      uv[i*2]=a;uv[i*2+1]=y/2.92
     }
    }
    const shade=tag==='seal'?.59+.65*Math.min(1,y*1.57):(tag==='stone'||tag==='lime'||tag==='wood')?(.69+.31*Math.min(1,Math.abs(y)*2.1))*(.87+.18*shift):1
    // The paper screen at the side door sits in the lee of the eaves.
    let light=screen?shade*.50:key==='Red_Silk'?shade*.60:shade
    if(key==='Red_Lacquer'&&x>8&&x<12&&z<2.5)light*=1.26
    if(drawer)light*=2.25
    if(name.startsWith('Prop23_Pull')||name==='Drawer_ring')light*=2.45
    if(tag==='plant'){
     const cluster=.5+.25*Math.sin(4*x+3*y-z)+.25*Math.sin(6*z-5*y)
     light=(.56+.84*cluster+.53*clamp(n.getY(i)))*(.74+.51*h(j/3,53))
     color.setHex(tone??hex).lerp(leafTip,.19*cluster)
    }
    rgb[i*3]=color.r*light;rgb[i*3+1]=color.g*light;rgb[i*3+2]=color.b*light
   }
  }
  g.setAttribute('uv',new T.BufferAttribute(uv,2));g.setAttribute('color',new T.BufferAttribute(rgb,3))
  const id=tag+'|'+channel
  if(!groups.has(id))groups.set(id,[])
  groups.get(id).push(g)
 }
 function finish(){
  const seed=state
  joinery(add)
  state=seed
  const channels={}
  for(const [id,arr] of groups){
   const [tag,channel]=id.split('|')
   const g=T.mergeGeometries(arr,false)
   const m=new T.Mesh(g,materials[tag]??=mat(tag))
   m.name='Âm Trạch · '+id;m.receiveShadow=true
   m.castShadow=!['fire','ember','water','resin','wet','clay'].includes(tag)
   if(channel==='fixed')scene.add(m)
   else{
    if(!channels[channel]){channels[channel]=new T.Group();scene.add(channels[channel])}
    channels[channel].add(m)
   }
   for(const part of arr)part.dispose()
  }
  groups.clear()
  exterior.roof=tiles(scene,tex.plaster)
  return channels
 }
 return {add,finish,exterior}
}

