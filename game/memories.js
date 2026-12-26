import * as T from './three.js'
import {fx} from './sound.js'
const cache=new Map()
function pad(group,material,x,y,z,sx,sy,sz,angle=0){
 const pad=new T.Mesh(new T.SphereGeometry(1,26,18),material)
 pad.position.set(x,y,z);pad.scale.set(sx,sy,sz);pad.rotation.z=angle
 group.add(pad);return pad
}
function plank(vertical){
 const tex=document.createElement('canvas');tex.width=tex.height=512
 const g=tex.getContext('2d')
 const grad=g.createLinearGradient(0,0,0,512)
 grad.addColorStop(0,'#23140b');grad.addColorStop(.45,'#83502d');grad.addColorStop(1,'#361f10')
 g.fillStyle=grad;g.fillRect(0,0,512,512)
 let seed=33
 const rand=()=>((seed=seed*16807%2147483647)/2147483647)
 for(let j=0;j<1760;j++){
  const y=rand()*534-8,x=rand()*625-245
  g.strokeStyle=rand()>.22?'rgba(22,15,12,.23)':'rgba(248,182,106,.13)';g.lineWidth=.12+rand()*1.42
  g.beginPath();g.moveTo(x,y)
  for(let k=0;k<190*rand()+60;k+=4)g.lineTo(x+k,y+Math.sin((x+k)*.023+y*.016)*2+Math.sin((x+k)*.01+y*.042)*6+rand())
  g.stroke()
 }
 const map=new T.CanvasTexture(tex);map.colorSpace=T.SRGBColorSpace
 if(vertical){map.center.set(.5,.5);map.rotation=Math.PI/2}
 return new T.MeshStandardMaterial({map,bumpMap:map,bumpScale:.0018,roughness:.89})
}
export async function closeUp(kind,load){
 if(cache.has(kind))return cache.get(kind)
 const slit=kind==='slit',pulse=kind==='pulse',hero=await load(slit||pulse?'10':'07','memory')
 const root=new T.Group(),hand=new T.Group(),skin=new T.Group()
 const wood=plank(slit)
 const box=(x,y,z,w,h,d,m)=>{
  const obj=new T.Mesh(new T.BoxGeometry(w,h,d),m)
  obj.position.set(x,y,z);root.add(obj);return obj
 }
 const dark=new T.MeshStandardMaterial({color:0x170d08})
 const amber=new T.MeshBasicMaterial({color:0xffbc6b})
 const sash=new T.MeshStandardMaterial({color:0x84472f,roughness:.77})
 for(const m of hero.parts.filter(o=>o.name.includes('Hand_R_'))){
  const mesh=new T.Mesh(m.geometry,m.material)
  mesh.name=m.name;mesh.applyMatrix4(m.matrixWorld);skin.add(mesh)
 }
 skin.position.set(...(slit||pulse?[.267,-.82,-.219]:[.194,-1.181,-.262]))
 hand.add(skin);root.add(hand)
 const flesh=skin.children.find(m=>m.name.endsWith('Palm')).material
 if(slit||pulse){
  pad(hand,flesh,-.004,-.048,.014,.033,.042,.027)
  pad(hand,flesh,.025,-.041,.02,.017,.027,.016,.61)
  for(const o of skin.children){
   if(o.name.endsWith('Thumb'))o.position.x-=.007
   if(!o.name.endsWith('Palm'))o.position.y+=.006
  }
 }
 const sleeve=new T.Mesh(new T.CylinderGeometry(.077,.04,.26,24),slit?sash:dark)
 sleeve.position.y=.114;hand.add(sleeve)
 if(pulse){
  const doctor=await load('12','memory'),palm=new T.Group(),forearm=new T.Group()
  for(const o of doctor.parts.filter(m=>m.name.includes('Hand_R_'))){
   const part=new T.Mesh(o.geometry,o.material)
   part.applyMatrix4(o.matrixWorld);part.name=o.name;palm.add(part)
  }
  palm.rotation.x=-Math.PI/2;palm.position.set(.211,-.315,1.135)
  forearm.add(palm);root.add(forearm)
  const tan=palm.children.find(m=>m.name.endsWith('Palm')).material
  pad(forearm,tan,.006,.035,0,.037,.05,.02)
  pad(forearm,tan,.029,.044,.002,.018,.029,.016,-.58)
  pad(forearm,tan,0,.002,0,.027,.041,.024)
  palm.children.find(m=>m.name.endsWith('Thumb')).position.x-=.012
  palm.children.find(m=>m.name.endsWith('Pinky')).position.z-=.014
  const cuff=new T.Mesh(new T.CylinderGeometry(.032,.068,.23,24),dark)
  cuff.position.y=-.1;forearm.add(cuff)
  box(0,0,-.094,.95,.7,.04,wood)
  sleeve.material=sash;sleeve.position.y=.182
  const arm=new T.Mesh(new T.CylinderGeometry(.032,.022,.12,22),skin.children.find(m=>m.name.endsWith('Palm'))?.material||skin.children[0].material)
  arm.position.y=.038;hand.add(arm)
  hand.rotation.z=1.53;hand.position.set(.015,.036,-.033)
  const cut={root,s:{H:.24},close(a,t,camera,light){
   camera.position.set(.03,-.06,.54);camera.lookAt(0,0,0)
   light.position.set(-.13,.15,.14);light.intensity=.068
   const press=T.MathUtils.smoothstep(t,.11,.44)-T.MathUtils.smoothstep(t,.73,.98)
   forearm.position.set(.03,-.114+.032*press,.102-.076*press)
   forearm.rotation.z=.19
   for(const [i,name] of ['Index','Middle','Ring'].entries()){
    const finger=palm.children.find(m=>m.name.endsWith(name))
    finger.position.y=-.011*(1-T.MathUtils.smoothstep(t,.16+.065*i,.27+.065*i))-.009*T.MathUtils.smoothstep(t,.82-i*.04,.93-i*.04)
   }
   const beat=t>.64?2:t>.46?1:0
   if(beat&&beat!==cut.beat)fx('chase')
   cut.beat=beat
  }}
  cache.set(kind,cut);return cut
 }
 if(!slit){
  skin.rotation.x=-Math.PI/2
  skin.position.set(.194,-.262,1.181)
  pad(hand,flesh,.033,.036,-.023,.037,.043,.022,-.52)
  pad(hand,flesh,.063,.046,-.026,.019,.028,.017,-.88)
  pad(hand,flesh,.006,.005,-.007,.028,.04,.025,-.38)
  skin.children.find(m=>m.name.endsWith('Thumb')).position.x-=.009
  for(const finger of skin.children)if(!/Thumb|Palm/.test(finger.name))finger.position.z-=.009
  const ring=skin.children.find(m=>m.name.includes('JadeRing'))
  if(ring){ring.position.z+=.021;ring.position.x+=.006;ring.position.y-=.006}
  sleeve.position.set(-.05,-.093,.012);sleeve.rotation.z=-.46
 }
 const trim=box(0,.09,-.057,1,.005,.012,amber)
 let left,right,cloth
 if(slit){
  trim.visible=false
  left=box(-.275,0,.115,.445,.62,.035,wood)
  right=box(.275,0,.115,.445,.62,.035,wood)
  box(0,0,-.1,1,.7,.03,dark)
  cloth=box(.045,-.029,-.07,.27,.59,.025,sash)
  cloth.rotation.z=-.39
 }else{
  box(0,.38,-.075,1,.57,.031,wood)
  box(0,-.195,-.075,1,.566,.031,wood)
 }
 const cut={root,s:{H:.23},close(a,t,camera,light){
   camera.position.set(0,0,.59);camera.lookAt(0,0,0)
   light.position.set(-.1,.03,.045)
   const d=Math.sin(Math.PI*t)
   const sound=(a.id==='07D'&&t>.39&&t<.72)?Math.floor((t-.39)*10):a.id==='06C'&&t>.35?5:a.id==='14I'&&t>.6?7:-1
   if(sound!==-1&&cut.sound!==sound)fx('wood')
   cut.sound=sound
   if(slit){
    const shut=a.id==='14H'?t:a.id==='14I'?1:0
    hand.visible=['11D','10A'].includes(a.id)
    hand.position.set(.053-.12*t,.09-.045*d,0);hand.rotation.z=-.2+.35*d
    cloth.position.x=.06-.112*t
    right.position.x=.275-.1*shut
    left.position.x=-.275+.017*d
    light.intensity=.032*(1-shut)+.003
   }else{
    const tap=a.id==='07D'?Math.sin(20*Math.PI*t)*d:0
    hand.position.set(-.018,-.056+(a.id==='07E'?-.18*t*t:0),.04-.011*tap)
    hand.rotation.set(.06+.18*tap,-.45,.22)
    trim.scale.y=a.id==='06C'?Math.max(.02,1-t):a.id==='07E'?.03:1
    light.intensity=.009*trim.scale.y+.002
   }
 }}
 cache.set(kind,cut)
 return cut
}
