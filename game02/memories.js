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
// Close-up hands use the actors' skin palettes. Each cross section describes
// [centre x,y,z, half width, half depth, tone] in local metres, wrist at zero.
function form(parent,material,rows,folds=0){
 const sides=36,vertices=[],colors=[],faces=[]
 for(const [k,[x,y,z,w,h,tone=1]] of rows.entries()){
  for(let i=0;i<sides;i++){
   const a=i*Math.PI*2/sides,c=Math.cos(a),s=Math.sin(a)
   const r=1+folds*(Math.sin(9*a+15*y)+.4*Math.sin(17*a-19*y))
   vertices.push(x+c*w*r,y,z+s*h*r)
   const v=tone*(.84+.16*s)*(1+.016*Math.cos(4*a+k*.8))
   colors.push(v,v*(.88+.12*tone),v*(.84+.16*tone))
   if(k){
    const j=k*sides+i,l=k*sides+(i+1)%sides
    faces.push(j-sides,j,l,l,l-sides,j-sides)
   }
  }
 }
 const g=new T.BufferGeometry()
 g.setAttribute('position',new T.Float32BufferAttribute(vertices,3))
 g.setAttribute('color',new T.Float32BufferAttribute(colors,3))
 g.setIndex(faces);g.computeVertexNormals()
 const mesh=new T.Mesh(g,material);parent.add(mesh);return mesh
}
function handStudy(hero,role){
 const dyed=role==='lua',doctor=role==='can',hao=role==='hao'
 const hand=new T.Group(),digits=[]
 const find=s=>hero.parts.find(m=>m.name.endsWith('Hand_R_'+s)).material
 const skin=new T.MeshStandardMaterial({color:find('Palm').color.clone().multiply(new T.Color(doctor?0xae7d62:dyed?0xe1c4b2:0xdba780)),vertexColors:true,roughness:.72})
 const nail=new T.MeshStandardMaterial({color:dyed?0x7d2724:hao?0xe3ba9b:0xc59782,roughness:.37})
 const sleeve=new T.MeshStandardMaterial({color:dyed?0x764028:doctor?0x312d2a:0xc5ab76,roughness:.89,vertexColors:true})
 const end=dyed?-.095:-.023
 form(hand,sleeve,[[0,-.36,0,.086,.063],[0,end-.075,0,.054,.039],[0,end-.012,0,.044,.035],[0,end-.009,0,.043,.034,.53],[0,end-.007,0,.044,.035],[0,end,0,.043,.033],[0,end+.001,0,.03,.022,.47]],.041)
 form(hand,skin,[[0,end-.01,0,.033,.027,.55],[0,end+.009,0,.031,.025,.86],
   [0,-.005,0,.028,.021],[0,.005,0,.029,.021],[.002,.022,0,.032,.022],
   [.004,.045,.001,.038,.022],[.004,.059,0,.039,.02],[.001,.073,-.001,.037,.016],
   [0,.081,-.002,.033,.011,.93],[0,.084,-.004,.027,.003,.68],[0,.084,-.004,0,0]])
 // Thumb grows out of the radial edge, leaving a web below the index.
 form(hand,skin,[[.014,.008,-.004,.009,.012],[.021,.024,-.004,.015,.017],
  [.029,.041,-.002,.017,.016],[.039,.055,-.001,.014,.013],[.046,.063,0,.011,.011],
  [.053,.071,0,.009,.01,.85],[.054,.075,-.001,.0095,.01],[.054,.086,-.004,.008,.008],
  [.054,.09,-.005,.006,.006],[.054,.093,-.006,0,0]])
 const thumb=pad(hand,nail,.054,.083,.005,.0055,.006,.0014);thumb.rotation.x=-.21
 for(const [i,[x,y,w,len,spread]] of [[.025,.074,.009,.068,.064],[.008,.077,.0094,.074,.028],[-.009,.075,.0087,.069,-.042],[-.025,.068,.0078,.056,-.16]].entries()){
  const finger=new T.Group();digits.push(finger);hand.add(finger)
  finger.position.set(x,y-.005,0);finger.rotation.z=-spread
  const curve=doctor&&i<3?.025:dyed?.014:.011
  const sections=[[0,1.06,.89],[.1,1.03],[.31,.91],[.39,.98],[.41,.94,.77],[.43,.98],[.48,.97],[.61,.86],[.69,.91],[.71,.88,.79],[.73,.92],[.79,.9],[.91,.83],[.97,.64],[1,.28],[1.005,0]]
  const surface=skin.clone()
  if(dyed)surface.color.lerp(new T.Color(0xb8856b),.13)
  const part=form(finger,surface,sections.map(([u,r,t])=>[0,u*len,-curve*u*u,r*w,r*w*1.13,t]))
  if(dyed){
   const color=part.geometry.attributes.color
   for(let j=0;j<color.count;j++){
    const stain=T.MathUtils.smoothstep(sections[Math.floor(j/36)][0],.61,.87)
    color.setXYZ(j,color.getX(j)*(1-.66*stain),color.getY(j)*(1-.96*stain),color.getZ(j)*(1-.94*stain))
   }
  }
  const long=hao&&i===3
  const tip=pad(finger,nail,0,len*.88+(long?.009:0),w*.94-curve*.77-(long?.004:0),w*.62,long?.018:.007,.0013)
  tip.rotation.x=-Math.atan(curve*1.6/len)
  if(hao&&i===3){
   const jade=new T.MeshStandardMaterial({color:0x42835a,roughness:.21,metalness:.12})
   const ring=new T.Mesh(new T.TorusGeometry(.009,.0037,16,48),jade)
   ring.rotation.x=1.47;ring.position.set(0,.014,-.0008);finger.add(ring)
   for(const side of [-1,1]){
    const rim=new T.Mesh(new T.TorusGeometry(.0098,.00078,8,40),new T.MeshStandardMaterial({color:0xdbb372,metalness:.45,roughness:.29}))
    rim.position.z=side*.0032;ring.add(rim)
   }
  }
 }
 hand.scale.x=-1
 hand.userData.digits=digits
 return hand
}
function contact(root,x,y,z,w,h){
 const c=document.createElement('canvas');c.width=c.height=64
 const ctx=c.getContext('2d'),grad=ctx.createRadialGradient(32,32,0,32,32,32)
 grad.addColorStop(0,'#170c08d9');grad.addColorStop(.62,'#170c0860');grad.addColorStop(1,'#170c0800')
 ctx.fillStyle=grad;ctx.fillRect(0,0,64,64)
 const obj=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false}))
 obj.position.set(x,y,z);root.add(obj);return obj
}
function medicine(root){
 const bowl=new T.Group()
 const clay=new T.MeshStandardMaterial({color:0xad996e,roughness:.32,side:T.DoubleSide})
 const glaze=new T.MeshStandardMaterial({color:0x3e625c,roughness:.23})
 const liquid=new T.MeshStandardMaterial({color:0x341609,roughness:.15})
 const shape=[[0,0],[.026,0],[.027,.007],[.045,.022],[.056,.043],[.058,.055],[.055,.055],[.052,.044],[.043,.025],[.026,.014],[0,.014]]
 bowl.add(new T.Mesh(new T.LatheGeometry(shape.map(p=>new T.Vector2(...p)),64),clay))
 for(const [r,y,material] of [[.0566,.055,clay],[.0565,.049,glaze],[.052,.044,liquid]]){
  const lip=new T.Mesh(new T.TorusGeometry(r,.0015,8,64),material)
  lip.rotation.x=Math.PI/2;lip.position.y=y;bowl.add(lip)
 }
 const tea=new T.Mesh(new T.CylinderGeometry(.053,.047,.009,64),liquid);tea.position.y=.039;bowl.add(tea)
 bowl.rotation.x=Math.PI/2;bowl.position.set(-.128,.125,-.074)
 root.add(bowl);contact(root,-.14,.1,-.073,.16,.14)
}
export async function closeUp(kind,load){
 if(cache.has(kind))return cache.get(kind)
 const slit=kind==='slit',pulse=kind==='pulse',hero=await load(slit||pulse?'10':'07','memory')
 const root=new T.Group(),hand=handStudy(hero,slit||pulse?'lua':'hao'),wood=plank(slit)
 root.add(hand)
 const box=(x,y,z,w,h,d,m)=>{
  const obj=new T.Mesh(new T.BoxGeometry(w,h,d),m)
  obj.position.set(x,y,z);root.add(obj);return obj
 }
 const dark=new T.MeshStandardMaterial({color:0x170d08})
 const amber=new T.MeshBasicMaterial({color:0xffbc6b})
 const sash=new T.MeshStandardMaterial({color:0x84472f,roughness:.77})
 if(pulse){
  const forearm=handStudy(await load('12','memory'),'can')
  root.add(forearm);medicine(root)
  box(0,0,-.094,.95,.7,.04,wood)
  hand.rotation.z=-1.61;hand.position.set(.012,.022,-.041)
  contact(root,-.04,.016,-.073,.48,.122)
  contact(root,.024,-.10,-.072,.17,.34)
  const cut={root,s:{H:.24},close(a,t,camera,light){
   const glance=T.MathUtils.smoothstep(t,.55,.76)-T.MathUtils.smoothstep(t,.8,.99)
   camera.position.set(.04-.014*glance,-.067,.46);camera.lookAt(.004-.022*glance,.006+.012*glance,0)
   light.position.set(-.13,.15,.14);light.intensity=.05
   const press=T.MathUtils.smoothstep(t,.1,.3)-T.MathUtils.smoothstep(t,.89,.99)
   forearm.position.set(-.014,-.114+.004*press,.067-.054*press)
   forearm.rotation.z=-.132
   for(const [i,finger] of forearm.userData.digits.entries()){
    const touch=T.MathUtils.smoothstep(t,.19+.065*i,.30+.065*i)-T.MathUtils.smoothstep(t,.84-i*.04,.94-i*.04)
    finger.rotation.x=i===3?.43-.16*press:.32*(1-touch)
    if(i===3)finger.rotation.z=.41
   }
   const beat=t>.64?2:t>.46?1:0
   if(beat&&beat!==cut.beat)fx('chase')
   cut.beat=beat
  }}
  cache.set(kind,cut);return cut
 }
 const trim=box(0,.09,-.057,1,.002,.012,amber)
 let left,right,cloth
 if(slit){
  trim.visible=false
  left=box(-.275,0,.115,.445,.62,.035,wood)
  right=box(.275,0,.115,.445,.62,.035,wood)
  left.rotation.z=.035;right.rotation.z=-.015
  box(0,0,-.1,1,.7,.03,dark)
  cloth=box(.045,-.029,-.07,.27,.59,.025,sash)
  cloth.rotation.z=-.39
  for(let j=0;j<8;j++){
   const fold=pad(cloth,sash,-.115+j*.032,0,.009,.021,.36,.008+j%3*.004)
   fold.rotation.z=.033*Math.sin(23*j)
  }
 }else{
  box(0,.377,-.075,1,.57,.031,wood)
  box(0,-.195,-.075,1,.566,.031,wood)
  contact(root,.028,-.046,-.058,.225,.27)
 }
 const cut={root,s:{H:.23},close(a,t,camera,light){
   camera.position.set(0,0,.52);camera.lookAt(0,0,0)
   light.position.set(.075,.081,.032)
   const d=Math.sin(Math.PI*t)
   const sound=(a.id==='07D'&&t>.39&&t<.69)?Math.floor((t-.39)*10):a.id==='06C'&&t>.35?5:a.id==='14I'&&t>.6?7:-1
   if(sound!==-1&&cut.sound!==sound)fx('wood')
   cut.sound=sound
   if(slit){
    const shut=a.id==='14H'?t:a.id==='14I'?1:0
    hand.visible=['11D','10A'].includes(a.id)
    hand.position.set(.061-.124*t,.128-.045*d,0);hand.rotation.z=Math.PI-.2+.35*d
    cloth.position.x=.06-.112*t
    right.position.x=.275-.118*shut
    left.position.x=-.275+.017*d
    light.intensity=.028*(1-shut)+.003
   }else{
    const tap=sound>=0&&sound<3?Math.cos(20*Math.PI*(t-.39)):0
    hand.position.set(-.022,-.057+(a.id==='07E'?-.18*t*t:0),-.015-.008*tap)
    hand.rotation.set(-.05-.046*tap,-.3+.14*d,-.32+.13*d)
    hand.userData.digits[3].rotation.x=-.15-.15*tap
    trim.scale.y=a.id==='06C'?Math.max(.02,1-t):a.id==='07E'?.03:1
    light.intensity=.009*trim.scale.y+.001
   }
 }}
 cache.set(kind,cut)
 return cut
}
