import * as T from './three.js'
import {performanceFor} from './performance.js'
import {pose} from './pose.js'
import {shotProps} from './characters/shot-props.js'
import {minh} from '../storyboard/minh.js'
import {propSVG} from '../storyboard/props.js'
import {fx} from './sound.js'
import {closeUp} from './memories.js'
const json=file=>fetch('../storyboard/'+file+'.json').then(r=>r.json())
const loader=new T.GLTFLoader(),cache=new Map()
export const actions={}
let specs
export const ready=Promise.all(['rig','cast','threats'].map(json)).then(([r,c,t])=>{
 specs=r
 for(const a of [...minh,...c,...t])actions[a.id]=a
})
export function actor(id,slot='film'){
 const tag=id+slot
 if(!cache.has(tag))cache.set(tag,ready.then(async()=>{
  const s=specs[id],glb=await loader.loadAsync('./characters/'+s.file)
  const model=glb.scene,b={},rest=[],parts=[]
  const root=new T.Group();root.add(model);root.updateMatrixWorld(true)
  model.traverse(o=>{
   if(o.isBone){
    b[o.name]=o
    const w=o.getWorldQuaternion(new T.Quaternion())
    rest.push([o,o.quaternion.clone(),w.clone().invert(),w])
   }
   if(o.isMesh){parts.push(o);o.frustumCulled=false}
  })
  for(const part of parts){
   if(part.name.endsWith('LanternGlobe')){part.material.transparent=true;part.material.opacity=.36;part.material.depthWrite=false}
   if(part.name.includes('BronzeMirrorDisc')){part.material.metalness=.41;part.material.roughness=.47}
  }
  const motion=performanceFor(id,parts)
  const rig={root,model,s,b,parts,motion,clips:glb.animations}
  if(id==='10'&&slot==='gallery'){
   const turn=new T.Quaternion().setFromAxisAngle(new T.Vector3(1,0,0),.417)
   rig.restMirror=()=>{
    for(const [bone,q,inv,w] of rest){
     if(bone===b.l_elbow||bone===b.l_wrist)
      bone.quaternion.copy(q).multiply(inv).multiply(bone===b.l_elbow?turn:turn.clone().invert()).multiply(w)
    }
   }
  }
  const detail=slot==='gallery'?null:await shotProps(id,rig)
  rig.shotFrame=detail?.frame
  const local=new T.Matrix4(),foot=new T.Vector3()
  const sole=side=>foot.setFromMatrixPosition(b[side].matrixWorld).applyMatrix4(local).y-s[side][1]
  rig.act=(a,t,world=false)=>{
   // The storyboard only translates the pelvis. Start its rotation at zero
   // before converting the shot from world axes to the Blender bind axes.
   b.pelvis.quaternion.identity()
   pose(rig,a,t,false)
   motion(a,t,b)
   if(a.id==='02E'){
    const glance=T.MathUtils.smoothstep(t,.54,.76)
    b.neck_base.rotation.x-=glance*(.69-.29*T.MathUtils.smoothstep(t,.78,1))
   }
   if(a.id==='08F'){
    // The original crouch puts Hào's long fingers under the floor beam.
    // Fold the arms during the descent while keeping both feet planted.
    const fold=Math.max(0,-b.r_hip.rotation.x)
    b.r_elbow.rotation.x-=1.03*fold
    b.r_sh.rotation.x-=.31*fold
    b.l_elbow.rotation.x-=.64*fold
   }
   for(const [bone,q,inv,w] of rest)bone.quaternion.premultiply(inv).multiply(w).premultiply(q)
   if(world){model.position.setScalar(0);model.rotation.set(0,0,0)}
   b.pelvis.updateWorldMatrix(true,true)
   local.copy(model.matrixWorld).invert()
   b.pelvis.position.y-=Math.min(sole('l_ankle'),sole('r_ankle'))
   detail?.(a,t)
   if(!world)for(const part of parts){
    const name=part.name
    part.visible=!( (a.id==='02E'&&/_Key(Ring|Stem|Teeth)/.test(name))||
     (a.id==='09D'&&/BotDo_Birthmark/.test(name))||
     (/^12[A-F]$/.test(a.id)&&/Stitch|Thread|Suture/.test(name))||
     (/^10[AB]$/.test(a.id)&&/NeckMark|FloorHairCape|FaceDrape|BronzeMirror/.test(name))||
     (a.id==='10D'&&!/Leg|Foot|Linh|HairCape/.test(name))||
     (a.id.startsWith('11')&&a.id!=='11B'&&/Rice|Basket/.test(name))||
     (a.id==='10L'&&/BronzeMirror/.test(name)) )
    if(a.id==='05G'&&/BotDo|Birthmark/.test(name))part.visible=t<.65
   }
  }
  return rig
 }))
 return cache.get(tag)
}
export async function handLamp(camera){
 const {parts}=await actor('01','fps')
 const hand=new T.Group(),body=new T.Group(),grip=new T.Group()
 const copy=part=>{
  const o=new T.Mesh(part.geometry,part.material.clone())
  o.name=part.name;o.applyMatrix4(part.matrixWorld)
  o.renderOrder=20;o.material.depthTest=true
  return o
 }
 for(const m of parts.filter(m=>/Lantern/.test(m.name)&&!m.name.includes('LanternFlame')))body.add(copy(m))
 const bounds=new T.Box3().setFromObject(body),center=bounds.getCenter(new T.Vector3()),size=bounds.getSize(new T.Vector3())
 const globe=body.children.find(o=>/Globe|LanternGlow/.test(o.name+' '+o.material.name)).material
 const iron=body.children.find(o=>/LanternBail/.test(o.name)).material
 iron.metalness=.48;iron.roughness=.48
 const brass=new T.MeshStandardMaterial({color:0xbe803d,metalness:.52,roughness:.32})
 const detail=(geometry,material,x,y,z)=>{
  const mesh=new T.Mesh(geometry,material)
  mesh.position.set(x,y,z);body.add(mesh)
  return mesh
 }
 const wire=(points,thickness,material=iron)=>{
  const path=new T.CatmullRomCurve3(points.map(([x,y,z])=>new T.Vector3(x,y,z)))
  return detail(new T.TubeGeometry(path,18,thickness,6,false),material,center.x,0,center.z)
 }
 for(const sign of [-1,1]){
  wire([[sign*.053,1.025,0],[sign*.053,1.011,0],[sign*.045,1.003,0]],.0028)
  detail(new T.SphereGeometry(.0056,10,6),brass,center.x+sign*.051,1.01,center.z)
  wire([[sign*.052,.983,0],[sign*.043,.968,-.029],[0,.925,-.055],
        [-sign*.043,.883,-.029],[-sign*.052,.864,0]],.0017,iron)
 }
 for(const [radius,y] of [[.069,.842],[.054,.865],[.057,.989],[.042,1.017]]){
  detail(new T.TorusGeometry(radius,.0023,6,32),brass,center.x,y,center.z).rotation.x=Math.PI*.5
 }
 detail(new T.CylinderGeometry(.013,.037,.024,18),brass,center.x,.882,center.z)
 detail(new T.CylinderGeometry(.005,.006,.014,10),iron,center.x,.899,center.z)
 const flame=detail(new T.SphereGeometry(.012,18,14),new T.MeshBasicMaterial({color:0xffe8ac,toneMapped:false}),center.x,.924,center.z)
 const glowTexture=document.createElement('canvas');glowTexture.width=glowTexture.height=96
 const brush=glowTexture.getContext('2d'),gradient=brush.createRadialGradient(48,48,0,48,48,48)
 gradient.addColorStop(0,'rgba(255,222,139,.95)')
 gradient.addColorStop(.24,'rgba(255,162,54,.48)')
 gradient.addColorStop(.54,'rgba(255,131,40,.14)')
 gradient.addColorStop(1,'rgba(252,106,28,0)')
 brush.fillStyle=gradient;brush.fillRect(0,0,96,96)
 const halo=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(glowTexture),blending:T.AdditiveBlending,depthWrite:false,transparent:true,toneMapped:false}))
 halo.position.set(center.x,.925,center.z-.043);halo.scale.set(.34,.34,1);halo.renderOrder=24;body.add(halo)
 globe.transparent=true;globe.depthWrite=false;globe.side=T.FrontSide
 globe.roughness=.23;globe.metalness=.05
 for(const part of parts.filter(m=>m.name.includes('Hand_L_')))grip.add(copy(part))
 const palm=grip.children.find(m=>m.name.endsWith('Hand_L_Palm'))
 const wrist=new T.Vector3(.327,1.083,.352)
 const fabric=parts.find(m=>/Jacket_Sleeve_L/.test(m.name)).material.clone()
 const axis=new T.Vector3(.21,-.124,-.34)
 function sleeve(top,bottom,from,to,material){
  const mesh=new T.Mesh(new T.CylinderGeometry(top,bottom,axis.length()*(to-from),22,5),material)
  mesh.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),axis.clone().normalize())
  mesh.position.copy(wrist).addScaledVector(axis,.5*(from+to));grip.add(mesh)
 }
 sleeve(.032,.024,-.015,.16,palm.material)
 sleeve(.075,.044,.095,1.32,fabric)
 sleeve(.046,.045,.08,.14,fabric)
 body.position.copy(center).negate();grip.position.copy(body.position)
 const held=new T.Group();held.add(body,grip);held.rotation.y=Math.PI+.16
 hand.add(held)
 const lamp=new T.PointLight(0xffad54,0,6.6,1.58)
 camera.add(hand,lamp)
 return (p,t=0,wave=0,panic=0)=>{
  hand.visible=!!p.hasLamp
  if(!hand.visible){lamp.intensity=0;return}
  const distance=.32,half=distance*Math.tan(camera.getEffectiveFOV()*Math.PI/360)
  const width=half*camera.aspect,amount=Math.min(1,camera.aspect*1.19)
  hand.scale.setScalar(.515*amount*half/size.y)
  hand.position.set(-.689*width+Math.sin(wave)*.013*half,
    half*(-.55+.018*Math.sin(2*wave)+panic*.014*Math.sin(t*31)),-distance)
  hand.rotation.z=.04*Math.sin(wave+.4)
  lamp.position.set(-.16,-.12,-.66)
  lamp.intensity=p.lit?4.4+.25*Math.sin(t*11)+.11*Math.sin(t*23):0
  globe.opacity=p.lit?.38:.58
  globe.color.set(p.lit?0x9b480c:0x453b2f)
  globe.emissive.set(p.lit?0xff9328:0)
  globe.emissiveIntensity=p.lit?.78+.09*Math.sin(11*t):0
  flame.visible=halo.visible=!!p.lit
  flame.scale.set(.83,1.93+.2*Math.sin(t*17),.87)
  flame.rotation.z=.1*Math.sin(12*t)
  halo.material.opacity=.84+.07*Math.sin(23*t)
 }
}
const substitutes={lantern:'lantern',bamboo:'wood',almanac:'letter',jars:'jar',rice:'rice',dowry:'letter',butterfly:'keys',portrait:'photo',recipe:'letter',drawers:'medicine',weigh:'scale',extra:'medicine',mix:'bowl',wax:'candle',offer:'tablet',name:'tablet',reflection:'well'}
async function makeTray(){
 const root=(await loader.loadAsync('ritual/mam.glb')).scene
 const fire=[],glow=document.createElement('canvas');glow.height=glow.width=64
 const ctx=glow.getContext('2d'),g=ctx.createRadialGradient(32,32,0,32,32,32)
 g.addColorStop(0,'#ffefab');g.addColorStop(.2,'#ffae4166');g.addColorStop(1,'#ff7c1900')
 ctx.fillStyle=g;ctx.fillRect(0,0,64,64)
 const halo=new T.SpriteMaterial({map:new T.CanvasTexture(glow),blending:T.AdditiveBlending,depthWrite:false})
 for(let i=0;i<5;i++){
  const a=2*Math.PI*i/5
  const flame=new T.Group(),tip=new T.Mesh(new T.SphereGeometry(.0053,10,8),new T.MeshBasicMaterial({color:0xffefb5}))
  tip.position.y=.012;tip.scale.y=2.6
  const aura=new T.Sprite(halo);aura.scale.set(.108,.13,1);aura.position.y=.014
  flame.add(tip,aura);flame.position.set(.164*Math.cos(a),.168-.012*(i%3),-.164*Math.sin(a));root.add(flame);fire.push(flame)
 }
 return {root,s:{H:.26},fire}
}
let stage,canvas,cam,light,tray,model,token=0,seq,theta=0,shadow,projector,contacts
const focus=new T.Vector3(),remote=new T.Vector3()
function studio(){
 if(stage)return
 stage=new T.Scene();cam=new T.PerspectiveCamera(34,1,.01,30)
 canvas=new T.WebGLRenderer({alpha:true,antialias:true})
 const cold=new T.DirectionalLight(0xa6d2ff,2.36),warm=new T.DirectionalLight(0xffe3c9,2.13)
 warm.position.set(2.6,4.4,3.6);cold.position.set(-2,3,-3.1)
 const bounce=new T.DirectionalLight(0xc2d1e3,.58)
 bounce.position.set(-1.7,1.8,3.6);stage.add(bounce)
 light=new T.PointLight(0xffb368,1,4)
 stage.add(cold,warm,light,new T.HemisphereLight(0xc5dbef,0x977b69,1.03))
 projector=warm
 canvas.shadowMap.enabled=true;canvas.shadowMap.type=T.PCFSoftShadowMap
 warm.castShadow=true
 Object.assign(warm.shadow.camera,{left:-1.6,right:1.6,top:2.45,bottom:-.75,near:.2,far:12})
 warm.shadow.camera.updateProjectionMatrix()
 warm.shadow.mapSize.set(1024,1024);warm.shadow.bias=-.00022;warm.shadow.normalBias=.0035
 shadow=new T.Mesh(new T.PlaneGeometry(12,12),new T.ShadowMaterial({opacity:.12,depthWrite:false}))
 shadow.rotation.x=-Math.PI/2;shadow.position.y=-.001;shadow.receiveShadow=true;stage.add(shadow)
 const surface=document.createElement('canvas')
 surface.width=surface.height=128
 const g=surface.getContext('2d'),blur=g.createRadialGradient(64,64,0,64,64,64)
 blur.addColorStop(0,'#000e');blur.addColorStop(.38,'#000a');blur.addColorStop(1,'#0000')
 g.fillStyle=blur;g.fillRect(0,0,128,128)
 const mat=new T.MeshBasicMaterial({map:new T.CanvasTexture(surface),transparent:true,depthWrite:false})
 contacts=['l_ankle','r_ankle','pelvis'].map((bone,i)=>{
  const plane=new T.Mesh(new T.PlaneGeometry(i===2?1.37:.41,i===2?.84:.64),mat)
  plane.name=bone;plane.rotation.x=-Math.PI/2;plane.renderOrder=-1;stage.add(plane);return plane
 })
}
function present(){
 for(const plane of contacts){
  plane.visible=!!model.b
  if(!plane.visible)continue
  model.b[plane.name].getWorldPosition(plane.position)
  const lift=plane.position.y-model.s[plane.name][1]
  plane.scale.setScalar(plane.name==='pelvis'?1:1-Math.min(.9,Math.max(lift*5,0)))
  plane.position.y=.001
  if(plane.name!=='pelvis')plane.position.z+=.043
 }
 canvas.render(stage,cam)
}
function mountStage(obj,place){
 model=obj;stage.add(obj.root);place.replaceChildren(canvas.domElement)
 shadow.visible=!!obj.b
 projector.castShadow=!!obj.b
 for(const part of obj.parts||[])part.castShadow=part.receiveShadow=true
}
async function showShot(){
 const {step,idx,place,line}=seq,a=actions[step.shots[idx]]||{id:'',duration:4,prop:substitutes[step.id]||'letter',beats:[]}
 const k=++token,id=a.id.slice(0,2),candle=(step.ring||step.extinguish)&&(!id||id==='01')
 const memory=step.id==='slit'||step.id==='knock'
 const pov=a.id==='12C'||step.id==='knock'||step.id==='slit'&&['11D','10A','14H'].includes(a.id)
 const body=!memory&&specs[id]&&id!=='01'&&!['Âm thanh','Vật chứng'].includes(a.mode)&&!['04G','11A','08L'].includes(a.id)
 if(model){stage.remove(model.root);model=null}
 theta=0
 place.innerHTML=propSVG(a,.65)
 line.textContent=a.beats[0]||''
 seq.a=a;seq.time=0;seq.start=performance.now();seq.loaded=false
 if(candle||body||pov){
  studio()
  const obj=pov?await closeUp(a.id==='12C'?'pulse':step.id,actor):candle?(tray??=await makeTray()):await actor(id)
  if(k!==token)return
  mountStage(obj,place)
 }
 if(k===token){seq.loaded=true;seq.start=performance.now()}
}
export function film(step){
 const place=document.querySelector('.scene'),line=document.querySelector('#shotline')
 place.classList.toggle('locked',['knock','slit','pulse'].includes(step.id))
 seq={step,place,line,idx:0}
 let grab
 place.onpointerdown=e=>{place.setPointerCapture(e.pointerId);grab=e.clientX}
 place.onpointermove=e=>{if(grab!=null){theta+=(e.clientX-grab)*.013;grab=e.clientX}}
 place.onlostpointercapture=()=>grab=null
 showShot().catch(console.error)
}
export function stopFilm(){token++;seq=null}
export async function showCast(id,portrait,clip,place,rotate=0){
 const index=++token
 seq=null;studio()
 if(model){stage.remove(model.root);model=null}
 place.textContent='Đang mở phòng chụp…'
 const obj=await actor(id,'gallery')
 if(index!==token)return
 if(!obj.mixer)obj.mixer=new T.AnimationMixer(obj.model)
 obj.mixer.stopAllAction()
 const action=obj.clips.find(c=>c.name===clip)
 obj.mixer.clipAction(action).reset().play()
 mountStage(obj,place)
 theta=rotate
 let drag
 place.onpointerdown=e=>{place.setPointerCapture(e.pointerId);drag=e.clientX}
 place.onpointermove=e=>{if(drag!=null){theta+=(e.clientX-drag)*.011;drag=e.clientX}}
 place.onlostpointercapture=()=>drag=null
 seq={gallery:true,id,place,portrait,action,start:performance.now(),loaded:true}
}
function paintCast(time){
 const {id,place,portrait,action,start}=seq
 const w=place.clientWidth,h=place.clientHeight
 if(w<2||h<2)return
 const ratio=Math.min(1.6,devicePixelRatio||1)
 if(canvas.domElement.width!==Math.floor(w*ratio)||canvas.domElement.height!==Math.floor(h*ratio))canvas.setSize(Math.floor(w*ratio),Math.floor(h*ratio),false)
 const t=((time-start)/1000/action.duration)%1,H=model.s.H
 model.mixer.setTime(t*action.duration)
 if(action.name==='Idle')model.restMirror?.()
 model.motion({id:id+'_',motion:({Idle:'idle',Gesture:'offer',Walk:'walk'})[action.name],duration:action.duration},t)
 cam.aspect=w/h;cam.fov=17;cam.updateProjectionMatrix();cam.up.set(0,1,0)
 if(portrait){
  model.b.neck_base.getWorldPosition(focus)
  focus.y+=model.s.head_center[1]-model.s.neck_base[1]-.037;focus.z+=.026
 }else focus.set(id==='01'?.045:0,H*.512,0)
 const dist=(portrait?.98:4.085)*H*Math.max(1,(portrait?.68:.54)/cam.aspect)
 cam.position.set(Math.sin(theta)*dist,portrait?.033:.183*H,Math.cos(theta)*dist).add(focus)
 cam.lookAt(focus)
 if(id==='01'){
  model.b.l_wrist.getWorldPosition(remote);light.position.copy(remote);light.position.y-=.125;light.position.z+=.041;light.intensity=.062
 }else{light.position.set(-.35,H*.87,1.3);light.intensity=.29}
 present()
}
export function paintFilm(time){
 if(!seq?.loaded)return
 if(seq.gallery)return paintCast(time)
 const {step,a,place,line,start}=seq,t=Math.min(1,Math.max(0,(time-start)/1000/a.duration))
 if(t>=1&&step.shots.length>1){
  seq.idx=(seq.idx+1)%step.shots.length;showShot().catch(console.error);return
 }
 if(t>=1&&!step.ring&&!step.extinguish)seq.start=time
 const frame=Math.min(3,Math.floor(t*4))
 line.textContent=a.id==='14H'&&frame===2?'Tiếng cười khàn. Ánh đèn khép dần.':a.beats[frame]||''
 if(step.extinguish)line.textContent=t<.85?'Dập từng bấc trên mâm nến thứ '+step.extinguish+'.':'Tàn khói tan dần.'
 if(!model){
  if(time-(seq.drawn||0)>80){
   place.innerHTML=propSVG(a,t);seq.drawn=time
   if(theta)place.firstElementChild.style.transform='perspective(600px) rotateY('+theta+'rad)'
  }
  return
 }
 const w=place.clientWidth,h=place.clientHeight
 if(w<2||h<2)return
 if(canvas.domElement.width!==w||canvas.domElement.height!==h)canvas.setSize(w,h,false)
 cam.fov=34;cam.aspect=w/h;cam.updateProjectionMatrix()
 const H=model.s.H,dist=H*1.94*Math.max(1,.65/cam.aspect),angle=-.16+.2*t+theta
 cam.up.set(0,1,0);cam.position.set(Math.sin(angle)*dist,.55*H,Math.cos(angle)*dist)
 cam.lookAt(0,H*.51,0)
 model.act?.(a,t)
 if(model.close)model.close(a,t,cam,light)
 else if(model===tray){
  tray.fire.forEach((f,i)=>{
   f.visible=step.extinguish?t<i*.14+.2:t>.08+i*.13
   f.scale.y=1+.11*Math.sin(time*.021+i*2)
   f.rotation.z=.08*Math.sin(time*.017+i)
  })
  cam.position.set(Math.sin(angle)*.91,.65,Math.cos(angle)*.91);cam.lookAt(0,.08,0)
  light.position.set(.02,.24,.05);light.intensity=(.12+Math.sin(time*.01)*.023)*tray.fire.filter(f=>f.visible).length/5
 }else{
  light.position.set(.55*H,.58*H,.59*H);light.intensity=.75*H
  if(a.id==='10D'){cam.position.set(0,.17*H,.7*H);cam.lookAt(0,.16*H,0)}
  if(a.id==='02E'){
   const follow=T.MathUtils.smoothstep(t,.14,.72)
   cam.position.x-=.88*follow
   cam.position.y=1.35-.18*follow
   cam.position.z+=.12-.51*follow
   cam.position.z+=Math.max(0,1/Math.max(.65,cam.aspect)-1)*2.2*follow
   cam.lookAt(.092*follow,.81-.26*follow,.1)
  }
  if(a.id==='09D')model.shotFrame(cam,t)
  if(a.id==='13H'&&t>.23&&t<.9){cam.up.y=-1;cam.position.set(0,.83*H,.61*H);cam.lookAt(0,.79*H,0)}
 }
 present()
}
