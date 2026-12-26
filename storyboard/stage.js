import {tint} from './colors.js'
import * as T from './vendor/three.js'
const clamp=x=>Math.max(0,Math.min(1,x)), smooth=x=>clamp(x)**2*(3-2*clamp(x))
const vec=a=>new T.Vector3(...a)
const cache=new Map(),loader=new T.GLTFLoader()
const left=/Lantern|BronzeMirror|GiaPha|MedBox|MedicineBox|TinDraggedChain|CarvingNail|MoGo|MoSlit|ShoulderPatch/
const right=/Key(Ring|Teeth|Stem)|Cassette|RecButtons|RecWindow|Reel|Cane|Bell|SilverBracelet/
const face=/Head|Ear|Eye|Lid|Lip|Hair|Brow|Lash|Mouth|Bang|Whisker|Chin|Glasses|Temple|Turban|Beard|Mustache|Bun|Lock|FaceDrape|Curtain|SideSweep|BobBack|Plum|TramGo|BridgeThread|SilverSide|Pin|Clip|BotDo|Birthmark|Stitch|Lens|Spectacle/
function bind(scene,s) {
 const model=new T.Group(),bones=[],index={},b={}
 function add(name,parent){
  const obj=b[name]=new T.Bone()
  index[name]=bones.length; bones.push(obj)
  obj.position.copy(vec(s[name])).sub(parent?vec(s[parent]):new T.Vector3())
  ;(b[parent]||model).add(obj)
 }
 add('pelvis');add('waist','pelvis');add('neck_base','waist')
 for(const side of ['l_','r_']){
  add(side+'sh','waist');add(side+'elbow',side+'sh');add(side+'wrist',side+'elbow')
  add(side+'hip','pelvis');add(side+'knee',side+'hip');add(side+'ankle',side+'knee')
 }
 model.updateMatrixWorld(true)
 const skeleton=new T.Skeleton(bones)
 scene.updateMatrixWorld(true)
 scene.traverse(o=>{
  if(!o.isMesh)return
  const n=o.name.slice(o.name.indexOf('_')+1),g=o.geometry.clone().applyMatrix4(o.matrixWorld)
  const a=g.attributes.position,i=[],w=[],side=/_L($|_)/.test(n)?'l_':'r_'
  const elbow=vec(s[side+'elbow']),dir=vec(s[side+'wrist']).sub(vec(s[side+'sh'])).normalize()
  const mix=(one,two,t)=>{i.push(index[one],index[two],0,0);w.push(1-t,t,0,0)}
  const fixed=j=>mix(j,j,0)
  for(let v=0;v<a.count;v++){
   const p=new T.Vector3().fromBufferAttribute(a,v),y=p.y/s.H
   if(/Arm_|Sleeve_/.test(n))mix(side+'sh',side+'elbow',smooth(.5+p.sub(elbow).dot(dir)/(.09*s.H)))
   else if(/Hand_|Jade|Pinky/.test(n))fixed(side+'wrist')
   else if(/Leg_/.test(n))mix(side+'knee',side+'hip',smooth((p.y-s[side+'knee'][1])/(s.H*.1)+.5))
   else if(/Foot_|Ankle|Clog/.test(n))fixed(/Ankle/.test(n)?'r_ankle':side+'ankle')
   else if(left.test(n))fixed('l_wrist')
   else if(right.test(n))fixed('r_wrist')
   else if(/Rice|Basket|Draw|TinBox/.test(n))mix('l_wrist','r_wrist',.5)
   else if(/FloorHair/.test(n))mix('waist','neck_base',smooth((y-.63)/.23))
   else if(face.test(n))fixed('neck_base')
   else if(/Neck/.test(n))mix('waist','neck_base',smooth((y-.8)/.07))
   else if(y<.48 && /Ao|Vay|WaxDrop|Trim/.test(n))mix('pelvis',p.x>0?'l_hip':'r_hip',.58*smooth((.48-y)/.26))
   else mix('pelvis','waist',smooth((y-.51)/.17))
  }
  g.setAttribute('skinIndex',new T.Uint16BufferAttribute(i,4))
  g.setAttribute('skinWeight',new T.Float32BufferAttribute(w,4))
  tint(o.material)
  const m=new T.SkinnedMesh(g,o.material);m.name=n
  m.frustumCulled=false;m.bind(skeleton,new T.Group().matrixWorld);model.add(m)
 })
 return {model,b,s}
}
function pose({model,b,s},act,t,fps) {
 const H=s.H,id=act.id.slice(0,2),m=act.motion
 const p=smooth(t/.68),q=smooth((t-.67)/.33),beat=Math.sin(t*Math.PI),pulse=Math.sin(2*Math.PI*t),jab=Math.sin(Math.PI*smooth((t-.22)/.62))
 const step=Math.sin(t*Math.PI*2*(m==='run'?3:2)),v=p-.35*q
 let nod=.05*beat,yaw=0,tilt=0,lean=.022*pulse,twist=0,down=0,l=0,r=0,le=0,re=0,out=0,stride=0,knee=0,travel=0,z=0,spin=0
 switch(m){
 case 'walk':case 'run':case 'limp':{
  const fast=m==='run',limp=m==='limp'
  stride=step*(fast?.59:limp?.16:.34)
  travel=(t-.5)*(fast?.83:.53);spin=.87;lean=fast?.30:limp?.25:.08
  if(limp)tilt=.17*Math.max(0,step)
  r=stride*.68;l=-r*.6;twist=-stride*.29;re=fast?.48:0;le=re;break}
 case 'crouch':case 'hide':down=.16*v;lean=.48*v;yaw=-.8*p;twist=.32*v;nod=-.27*v;l=.18*v;r=.38*v;break
 case 'turn':yaw=.96*Math.sin(4.2*t);twist=.68*v;spin=.45*p;break
 case 'listen':yaw=.72*v;tilt=-.30*p;lean=.2*v;twist=.21*v;nod=-.1*p;break
 case 'reach':case 'left':case 'point':case 'offer':{
  const k=m==='point'?p:jab+.15*q,side=m==='left'?1:-1
  lean=.31*k;twist=-side*.32*k;nod=.24*k
  if(m==='offer'){l=r=.37*k;le=re=.12*k;twist=0}
  else if(side>0){l=.63*k;le=.35*k}
  else {r=(id==='01'?1.14:.55)*k;re=.24*k}
  break}
 case 'mirror':case 'raise':l=(id==='10'?.62:.28)*v;le=(id==='10'?.75:.32)*v;twist=-.38*p;yaw=.86*v;nod=.14*v;break
 case 'kneel':case 'fall':down=(m==='fall'?.38:.28)*p;lean=.76*p;nod=.43*v;r=.61*v;l=.66*v;out=.32*v;break
 case 'bow':case 'weep':nod=.58*p;lean=.46*v;tilt=-.17*v;twist=m==='weep'?.05*Math.sin(28*t)*p:0;break
 case 'write':case 'draw':nod=.48*v;lean=.36*v;twist=.14*pulse
  if(id==='09'){l=.25*v;le=.12*Math.sin(t*18)}
  else {r=(id==='01'?.65:.19)*v;re=.16*Math.sin(t*18)}break
 case 'tap':r=(.26+.2*Math.sin(t*6*Math.PI))*beat;re=.23*beat;lean=.14*v;nod=.18*beat;break
 case 'shake':yaw=.42*Math.sin(t*5*Math.PI)*beat;r=.34*p;re=.16*Math.sin(28*t)*beat;break
 case 'freeze':twist=-.32*smooth(t/.29);yaw=.57*smooth(t/.23);nod=0;lean=0;break
 case 'look':yaw=-.84*v;nod=-.27*p;twist=-.26*p;break
 case 'cough':lean=.4*jab+.08*Math.sin(t*22)*beat;nod=.43*jab;r=.27*beat;re=.5*beat;break
 case 'pray':l=r=.36*v;le=re=.47*v;nod=.34*p;lean=.19*v;break
 case 'pull':r=1.02*jab;re=.7*p;lean=.37*jab-.18*q;twist=.36*pulse;break
 case 'lunge':{const hit=smooth((t-.38)/.36);lean=.49*beat+.26*hit;down=.09*beat;r=1.22*hit;l=.79*hit;out=.23*hit;z=.78*hit;twist=-.45*beat;nod=-.34*hit;break}
 case 'fade':yaw=-.48*p;spin=-.8*p;z=-.44*t;break
 case 'hold':l=.14*v;r=.19*v;nod=.33*v;tilt=.09*p;break
 default:yaw=.23*pulse;nod=.12*beat;lean=.04*beat
 }
 // Nhịp riêng cho các cử chỉ mang manh mối.
 switch(act.id){
 case '01A':r=1.04*v;re=.9*v;l=-.22*v;nod=.35*v;twist=.2*v;break
 case '01AA':lean=.7*jab;nod=.55*jab;r=.72*jab;z=-.16*q;break
 case '01B':r=1.15*v;re=.25*v;l=.15*p;twist=.32*beat;nod=.3*beat;break
 case '01I':l=-.44*v;le=.32*v;r=.76*jab;twist=.46*jab;nod=.25*jab;break
 case '01O':r=.87*beat;re=1.1*beat;nod=.3*v;tilt=.2*p;break
 case '01K':l=.45*v;r=1.25*v;lean=.38*v;twist=-.34*pulse;break
 case '01L':r=1.1*beat;re=1.28*beat;lean=.26*v;down=.21*v;break
 case '01Q':r=.93*v;re=.4*jab;lean=.47*beat;down=.11*v;break
 case '01S':r=1.08*p;re=1.12*p;nod=.33*v;break
 case '01TA':l=.55*beat;r=.51*beat;nod=-.34*p;yaw=.56*v;break
 case '01ZB':l=1.22*p;out=.63*p;twist=-.82*p;break
 case '02E':r=.15*p;l=1.57*p;le=.28*p;lean=.47*p;nod=.53*beat-.65*q;break
 case '04F':l=.87*v;r=0;lean=.16+.17*beat;break
 case '05G':spin=2.93*jab;nod=.21*jab;tilt=-.12*v;z=0;break
 case '05D':down=.19*p;nod=.31*v;tilt=.27*p;break
 case '07A':re=.37*Math.abs(Math.sin(3*Math.PI*t));r=.06*beat;nod=-.14*p;break
 case '08D':r=.89*beat;re=.17*Math.sin(6*Math.PI*t);tilt=-.26*p;break
 case '08F':down=.19*v;lean=.58*v;tilt=.25*v;nod=-.18*v;break
 case '09C':l=.47*v;le=.34*beat;twist=-.24*p;break
 case '09D':l=.13*v;le=.17*v;spin=2.98*p;yaw=.58*v;nod=.31*p;break
 case '10B':r=.48*beat;twist=.36*Math.sin(4*Math.PI*t);nod=.34*v;break
 case '10G':case '10L':case '10H':l=le=nod=twist=yaw=lean=spin=z=0;break
 case '11B':l=r=.13*pulse;le=re=.21*beat;nod=.32*beat;twist=.25*pulse;break
 case '12C':r=.14*beat;re=-.29*v;lean=.27*v;nod=.35*beat;break
 case '13H':lean=.18*jab;nod=-.15*jab;break
 case '13E':tilt=.23*v;yaw=-.8*v;nod=-.15*v;break
 case '14B':tilt=.28*v;yaw=.61*v;lean=.21*p;break
 case '14C':l=-.6*(1-p);le=.12*beat;twist=.67*pulse;break
 }
 if(['03','05','11'].includes(id)){l=r=(l+r)*.26;le=re=(le+re)*.26;out=0}
 if(id==='10' && act.mode==='AI' && /đổi chỗ|dịch|áp sát|di chuyển|nhảy vị trí/i.test(act.name)){
  travel=t<.56?-.23:.19;z=t<.56?0:.32;stride=0;spin=0
 }
 if(fps){
  const swinging=['run','walk'].includes(m)
  // Neo cổ tay vào vùng nhìn, giữ quai đèn thẳng và ngón phải hướng vào vật.
  l=.44+.26*l+(swinging?.09*step:0)
  le=.09+.25*le
  r=.77+.31*r+(swinging?-.14*step:.13*beat)
  re=.21+.32*re
  travel=z=down=spin=0
  lean*=.12;twist*=.25;out*=.18
 }
 // Positive local X pitches the torso forward. Negative X swings a hanging arm up.
 model.position.set(travel*H,0,z*H);model.rotation.y=spin
 b.waist.rotation.set(lean,twist,tilt*.35)
 b.neck_base.rotation.set(nod,yaw,tilt)
 knee=Math.acos(1-Math.min(.98,down/.445))
 let minY=0
 for(const side of ['l_','r_']){
  const L=side==='l_',sign=L?1:-1,delta=stride*sign
  b[side+'sh'].rotation.set(-(L?l:r),0,sign*out)
  b[side+'elbow'].rotation.set(-(L?le:re),0,0)
  b[side+'wrist'].rotation.set(id==='01'&&L?l+le-lean:0,0,m==='write'?.17*pulse:0)
  if(fps&&!L)b.r_elbow.rotation.y=.28+.26*beat
  const kneel=act.id==='02E'
  const bend=kneel?1.6*p:knee*2+Math.max(0,-delta)*.8
  b[side+'hip'].rotation.set(-(kneel?.08*p:knee)-delta,0,0);b[side+'knee'].rotation.set(bend,0,0)
  b[side+'ankle'].rotation.set((kneel?.25*p:knee+delta-bend),0,0)
 }
 b.pelvis.position.copy(vec(s.pelvis))
 model.updateMatrixWorld(true)
 minY=Math.min(...['l_ankle','r_ankle'].map(j=>b[j].getWorldPosition(new T.Vector3()).y-s[j][1]))
 b.pelvis.position.y-=minY
}
export function createStage(canvas){
 const renderer=new T.WebGLRenderer({canvas,alpha:true,antialias:true,preserveDrawingBuffer:true})
 const scene=new T.Scene(),camera=new T.PerspectiveCamera(31,1,.01,90)
 const key=new T.DirectionalLight(0xffdfbd,1.8),rim=new T.DirectionalLight(0xa5d9ff,2.4)
 key.position.set(-3,4,4);rim.position.set(2,3,-3)
 const lamp=new T.PointLight(0xff9933,1.4,4)
 scene.add(key,rim,lamp,new T.HemisphereLight(0xc6dfff,0x948570,1.0))
 const black=new T.MeshBasicMaterial({color:0x080808})
 let current
 return {
  async load(id) {
   if(!cache.has(id)){
    const s=(await (await fetch('rig.json')).json())[id]
    const glb=await loader.loadAsync('../exports/characters/'+s.file)
    cache.set(id,bind(glb.scene,s))
   }
   return cache.get(id)
  },
  paint(rig,act,t,angle=0,silhouette=false,zoom=1,fps=false){
   if(current!==rig){if(current)scene.remove(current.model);scene.add(rig.model);current=rig}
   const width=Math.min(1440,Math.round((canvas.clientWidth||740)*Math.min(1.5,devicePixelRatio))),height=Math.round(width*(canvas.clientHeight||400)/(canvas.clientWidth||740))
   if(canvas.width!==width||canvas.height!==height)renderer.setSize(width,height,false)
   camera.aspect=width/height;camera.fov=fps?Math.max(62,87/camera.aspect):31;camera.up.set(0,1,0);camera.updateProjectionMatrix()
   pose(rig,act,t,fps)
   const h=rig.s.H,theta=angle-.30+.16*t,dist=h*2.14/zoom
   // Đạo cụ biến mất khi nhân vật đã buông chúng.
   for(const part of rig.model.children){
    if(!part.isMesh)continue
    part.visible=!fps||/Arm_|Hand_|Sleeve|Lantern/.test(part.name)
    if(act.id==='05G' && /BotDo|Birthmark/.test(part.name)){
     part.material.transparent=true;part.material.opacity=1-smooth((t-.45)/.26)
    }else if(/BotDo|Birthmark/.test(part.name))part.material.opacity=1
    if(/^12[A-F]$/.test(act.id)&&/Stitch|Thread|Suture/.test(part.name))part.visible=false
    if(/^10[AB]$/.test(act.id)&&/NeckMark|FloorHairCape|FaceDrape|BronzeMirror/.test(part.name))part.visible=false
    if(act.id==='10D' && !/Leg|Foot|Linh|HairCape/.test(part.name))part.visible=false
    if(act.id.startsWith('11')&&act.id!=='11B'&&/Rice|Basket/.test(part.name))part.visible=false
    if(act.id==='01ZB'&&/Lantern/.test(part.name)&&t>.68)part.visible=false
    if(act.id==='10L'&&/BronzeMirror/.test(part.name))part.visible=false
    if(act.id==='01I'&&/LanternGlobe/.test(part.name)&&t>.55)part.visible=false
   }
   const y=h*(.51+Math.min(.36,(zoom-1)*.38))
   camera.position.set(Math.sin(theta)*dist,y+.04*h,Math.cos(theta)*dist)
   camera.lookAt(0,y,0)
   if(act.id==='10D'){camera.position.set(0,.17*h,.7*h);camera.lookAt(0,.16*h,0)}
   if(act.id==='09D' && t>.3){const close=smooth((t-.3)/.65);camera.position.lerp(new T.Vector3(-.09*h,.86*h,.52*h),close);camera.lookAt(0,y+(.85*h-y)*close,0)}
   if(act.id==='13H'){
    if(t<.23||t>.9){
     camera.position.set(0,.09*h,.58*h);camera.lookAt(0,.06*h,0)
    }else{
     const fall=smooth((t-.24)/.31)-smooth((t-.7)/.2)
     camera.position.set(0,.83*h,.61*h)
     camera.up.set(0,-1,0)
     camera.lookAt(0,(.65+fall*.26)*h,0)
    }
   }
   if(fps){
    const sway=Math.sin(t*4*Math.PI)*(['run','walk'].includes(act.motion)?.022:.004)
    camera.position.set(0,1.65+sway,.085)
    camera.lookAt(.035+sway,.96+.07*Math.sin(Math.PI*t),1)
   }
   scene.overrideMaterial=silhouette?black:null
   lamp.position.set(.48*h,.69*h,.54*h);lamp.intensity=(/lantern|candle/.test(act.prop)?1.48:.52)*h*(1+.05*Math.sin(36*t))
   if(act.id==='10L'||act.id==='01I')lamp.intensity*=1-smooth((t-.35)/.3)
   if(fps){lamp.position.set(.33,1.21,.46);lamp.intensity*=.095}
   renderer.render(scene,camera)
  }
 }
}
