import * as T from '../three.js'
import {contacts} from './shadows.js'
import {rand} from './patina.js'
function radial(pow){
 const c=document.createElement('canvas')
 c.width=c.height=128
 const ctx=c.getContext('2d'),g=ctx.createRadialGradient(64,64,0,64,64,64)
 for(let i=0;i<=15;i++)g.addColorStop(i/15,'rgba(255,255,255,'+Math.pow(1-i/15,pow)+')')
 ctx.fillStyle=g;ctx.fillRect(0,0,128,128)
 const tex=new T.CanvasTexture(c)
 return tex
}
function firmament(scene){
 const sphere=new T.SphereGeometry(52,30,16)
 const sky=new T.Mesh(sphere,new T.ShaderMaterial({
  side:T.BackSide,depthWrite:false,uniforms:{tick:{value:0},morning:{value:0}},
  vertexShader:`varying vec3 d;
  void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
  fragmentShader:`varying vec3 d;
  uniform float tick, morning;
  float hash(vec2 v){vec3 p=fract(vec3(v.xyx)*vec3(.1031,.1030,.0973));p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
  float noise(vec2 v){
   vec2 i=floor(v),f=fract(v);f=f*f*(3.-2.*f);
   return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x),f.y);
  }
  void main(){
   vec3 dir=normalize(d);
   float cloud=0.,k=.5;
   vec2 skyUV=vec2(atan(dir.x,-dir.z),dir.y);
   vec2 p=skyUV*vec2(4.8,9.8)+vec2(.005*tick,.002*tick);
   p+=.73*vec2(noise(p+.52),noise(p*1.31));
   float veil=noise(skyUV*vec2(7.,14.)+vec2(1.-.006*tick,3.));
   for(int i=0;i<6;i++){
    cloud+=k*noise(p);p=mat2(1.6,-1.21,1.21,1.6)*p+vec2(17.,4.);k*=.52;
   }
   float moon=max(dot(dir,normalize(vec3(1.76,.29,-1.))),0.);
   vec3 col=mix(vec3(.006,.014,.023),vec3(.082,.134,.19),smoothstep(.23,.92,cloud));
   col+=vec3(.24,.33,.44)*pow(moon,12.)*smoothstep(.28,.74,cloud);
   col+=vec3(.41,.48,.52)*pow(moon,182.)*smoothstep(.39,.8,cloud);
   float opening=smoothstep(.27,.76,cloud*.76+.24*veil);
   vec3 horizon=mix(vec3(.025,.045,.065),vec3(.106,.154,.198),opening);
   col=mix(horizon,col,smoothstep(.08,.46,dir.y));
   col+=vec3(.121,.176,.218)*pow(moon,15.)*(.26+opening);
   col+=vec3(.28,.37,.45)*pow(moon,178.)*opening;
   float fringe=noise(skyUV*vec2(19.,28.)+cloud*2.);
   float wisps=noise(skyUV*vec2(42.,67.)+fringe*1.61);
   col*=.86+.27*wisps;
   col*=.79+.31*veil+.16*fringe;
   col+=vec3(.026,.038,.045)*smoothstep(.1,.68,cloud);
   col=mix(vec3(.042,.066,.084),col,smoothstep(-.21,.063,dir.y));
   col=mix(col,vec3(.25,.42,.52)+vec3(.7,.42,.24)*cloud*(1.-dir.y),morning);
   gl_FragColor=vec4(col,1.);
   #include <tonemapping_fragment>
   #include <colorspace_fragment>
  }`
 }))
 sky.renderOrder=-8;sky.frustumCulled=false;scene.add(sky)
 return sky
}
// Canopy silhouettes. One procedural atlas on a ring behind the gables, no solid balls or detached leaf geometry.
function grove(scene){
 const c=document.createElement('canvas');c.width=2048;c.height=768
 const ctx=c.getContext('2d')
 function twig(x,y,angle,len,width,depth,col){
  const u=x+Math.cos(angle)*len,v=y+Math.sin(angle)*len
  ctx.beginPath();ctx.moveTo(x,y);ctx.quadraticCurveTo((x+u)*.5+(rand()-.5)*len*.25,(y+v)*.5,u,v)
  ctx.lineWidth=width;ctx.strokeStyle=col;ctx.stroke()
  if(depth>0){
   const r=rand()
   twig(u,v,angle-.2-r*.5,len*(.6+rand()*.2),width*.73,depth-1,col)
   twig(u,v,angle+.22+rand()*.43,len*(.61+rand()*.208),width*.65,depth-1,col)
   if(r>.61)twig(u,v,angle+(rand()-.5)*.36,len*.91,width*.63,depth-1,col)
  }else{
   for(let j=0;j<56;j++){
    const a=rand()*6.28,R=rand()*31
    ctx.fillStyle=rand()<.72?col:'#11251e'
    ctx.beginPath();ctx.ellipse(u+Math.cos(a)*R,v+Math.sin(a)*R,1.6+rand()*6.4,1.25+rand()*3.1,rand()*6.28,0,6.28)
    ctx.fill()
   }
  }
 }
 for(let i=0;i<27;i++)twig((i+.3)*80,781,-1.57+rand()*.29-.145,100+rand()*75,10+rand()*13,5,i%3?'#071c1b':'#102c2d')
 // A jagged understory blends trunks into the far bank even when viewed from above.
 ctx.fillStyle='#132722'
 ctx.beginPath();ctx.moveTo(0,768)
 for(let x=0;x<=2048;x+=4)ctx.lineTo(x,606+19*Math.sin(x*.014)+12*Math.cos(x*.069)-rand()*21)
 ctx.lineTo(2048,768);ctx.closePath();ctx.fill()
 // Crossfade the wrap seam and thin the highest leaves before the atlas edge.
 const strip=ctx.getImageData(0,0,2048,768),pixels=strip.data
 for(let y=0;y<768;y++)for(let x=0;x<2048;x++){
  const k=4*(2048*y+x)
  if(x<128){
   const w=.5+.5*Math.cos(Math.PI*x/128)
   for(let i=0;i<4;i++)pixels[k+i]+=w*(pixels[4*(y*2048+2047-x)+i]-pixels[k+i])
  }
  pixels[k+3]*=Math.min(1,y/68)
 }
 ctx.putImageData(strip,0,0)
 const canopy=new T.CanvasTexture(c);canopy.colorSpace=T.SRGBColorSpace;canopy.wrapS=T.RepeatWrapping;canopy.repeat.set(5,1)
 const wall=new T.Mesh(new T.CylinderGeometry(20.5,20.5,10.9,56,1,true),new T.MeshBasicMaterial({map:canopy,side:T.BackSide,alphaTest:.07,transparent:true,depthWrite:false}))
 wall.position.set(10,3.71,10);scene.add(wall)
 const far=wall.clone();far.scale.set(1.47,1.01,1.47);far.renderOrder=-2;wall.renderOrder=-1;far.rotation.y=.7;far.position.y=1.83;far.material=wall.material.clone();far.material.color.setHex(0x9eafb4);far.material.opacity=.52;wall.add(far)
 return wall
}
export function atmosphere(scene,camera,renderer,boxes){
 const sky=firmament(scene),trees=grove(scene)
 scene.background=new T.Color(0x2a3642)
 scene.fog=new T.FogExp2(0x34495a,.036)
 const ambient=new T.HemisphereLight(0xbcd2e1,0x917b67,1.05)
 const moon=new T.DirectionalLight(0xbadfff,2.44)
 moon.position.set(15.2,15,4.5);moon.target.position.set(10,0,12.48)
 scene.add(ambient,moon,moon.target)
 renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFShadowMap
 moon.castShadow=true
 Object.assign(moon.shadow.camera,{left:-15,right:15,top:14,bottom:-14,near:.8,far:38})
 moon.shadow.camera.updateProjectionMatrix()
 moon.shadow.bias=-.00016;moon.shadow.normalBias=.021
 moon.shadow.mapSize.set(2048,2048)
 // Only static scenery casts the moon shadow. Invalidate after a door or ladder change.
 moon.shadow.autoUpdate=false;moon.shadow.needsUpdate=true
 const halo=radial(3.2)
 const sources=[
  [8.2,1.38,12.15,6.7,0xffad55,0],[.85,1.01,1.3,2.7,0xff7736,0],
  [1.91,1.73,7.94,4.72,0xffad60,0],[4.52,1.35,5.61,2.83,0xff8545,0],
  [9.89,2.16,1.86,5.7,0xffd8ac,0],[17.1,1.83,3.6,2.25,0x97bcfc,0],
  [14.81,1.58,5.37,3.2,0xffac61,0],[2.05,.49,3.1,4.4,0xffad52,1],
  [17.35,.48,6.15,4.4,0xffad52,2],[5.8,.47,6.55,4.4,0xffad52,3],
  [14.2,.49,6.55,4.4,0xffad52,4],[10.11,1.65,2.24,4.6,0xffab65,5],
  [12.51,1.58,3.79,3.5,0x9bbfe9,0],[9.36,2.78,3.94,3.1,0xb4cde2,0],
  [8.49,4.72,2.26,1.65,0x92bdf4,0],[18.09,4.93,4.16,1.8,0x92bdf4,0]
 ].map(([x,y,z,power,color,ring])=>({pos:new T.Vector3(x,y,z),power,color,ring,weight:0}))
 const lamps=Array.from({length:4},()=>{
  const l=new T.PointLight(0xffb964,0,4.36,1.91)
  scene.add(l);return l
 })
 // This small local light must not displace the side doorway's moonlight
 // from the nearest-light pool when passing the post.
 const postLight=new T.PointLight(0xff813e,0,1.62,1.91)
 const sealGlow=scene.getObjectByName('Âm Trạch · seal|fixed')?.material.userData.sealGlow
 postLight.position.set(9.86,1.62,3.76)
 scene.add(postLight)
 const glows=[]
 for(const [x,y,z,size,ring] of [[7.81,1.13,12.16,.92,0],[8.59,1.13,12.16,.92,0],[.85,.69,1.21,.9,0],
 [9.08,1.9,.76,.17,0],[10.92,1.9,.76,.17,0],[9.775,1.193,1.795,.59,0],[4.35,1,5.7,.57,0],[1.9,2.16,7.79,1,0],
 [2.05,.27,3.1,1.16,1],[17.35,.29,6.15,1.16,2],[5.8,.29,6.55,1.16,3],[14.2,.27,6.55,1.16,4],[10,1.24,1.8,1,5],[9.91,1.61,3.353,.663,3]]){
  const glow=new T.Sprite(new T.SpriteMaterial({map:halo,color:0xff8e36,transparent:true,depthWrite:false,blending:T.AdditiveBlending}))
  glow.position.set(x,y,z);glow.scale.setScalar(size);scene.add(glow)
  if(ring===3 && z<4){
   // Diffuse scatter on the post is elongated by the grain. The point light
   // does most of the work and the soft halo stays behind the front cords.
   glow.scale.set(.39,.81,1)
  }
  glows.push({glow,ring})
 }
 // Grounded shadows under furniture and wall bases, kept in one draw.
 const planes=[]
 for(const [x1,z1,x2,z2] of boxes){
  if(z1>8&&z1<9.8)continue
  const g=new T.PlaneGeometry((x2-x1)*1.47+.66,(z2-z1)*1.46+.61)
  g.rotateX(-Math.PI*.5);g.translate((x1+x2)*.5,z1>=9.8?-.173:.007,(z1+z2)*.5);planes.push(g)
 }
 const ao=new T.Mesh(T.mergeGeometries(planes,false),new T.MeshBasicMaterial({map:radial(.68),color:0x09070a,transparent:true,opacity:.82,depthWrite:false}))
 scene.add(ao)
 contacts(scene)
 const rain=new Float32Array(6*1130)
 for(let i=0;i<rain.length;i+=6){
  rain[i]=rand()*22-1;rain[i+3]=rain[i]+.012
  rain[i+1]=rand()*10;rain[i+4]=rain[i+1]+.048+rand()*.098
  rain[i+2]=rand()*10+10.39;rain[i+5]=rain[i+2]+.015
 }
 const rainGeo=new T.BufferGeometry()
 rainGeo.setAttribute('position',new T.BufferAttribute(rain,3).setUsage(T.DynamicDrawUsage))
 const drizzle=new T.LineSegments(rainGeo,new T.LineBasicMaterial({color:0xabcbec,transparent:true,opacity:.18,depthWrite:false,blending:T.AdditiveBlending}))
 scene.add(drizzle)
 const dust=new Float32Array(840*3)
 for(let i=0;i<dust.length;i+=3){dust[i]=rand()*20;dust[i+1]=rand()*4.69;dust[i+2]=rand()*8.8}
 const dustGeo=new T.BufferGeometry()
 dustGeo.setAttribute('position',new T.BufferAttribute(dust,3))
 const motes=new T.Points(dustGeo,new T.PointsMaterial({size:.029,color:0xdec395,map:halo,opacity:.53,transparent:true,depthWrite:false,blending:T.AdditiveBlending}))
 scene.add(motes)
 let t=0,day=0
 const silver=new T.Color(0xbadfff),apricot=new T.Color(0xffce95),nightFog=new T.Color(0x34495a),pale=new T.Color(0xbab7aa)
 return (dt,player,state,dirty)=>{
  t+=dt
  if(dirty)moon.shadow.needsUpdate=true
  sky.position.copy(camera.position);sky.material.uniforms.tick.value=t
  const indoors=player.z<8.7,below=player.floor==='cellar'
  day+=((state.done?.includes('powder')?1:0)-day)*Math.min(1,dt*.49)
  sky.material.uniforms.morning.value=day
  moon.intensity=2.18+day*2.36;moon.color.lerpColors(silver,apricot,day)
  scene.fog.color.lerpColors(nightFog,pale,day)
  drizzle.material.opacity=.057*(1-day)
  const target=(below?.23:indoors?.71:.97)+day*.91
  ambient.intensity+=(target-ambient.intensity)*Math.min(1,dt*4)
  scene.fog.density=below?.061:indoors?.021:.019
  const rings=state.rings||0,k=.94+.05*Math.sin(t*7.1)+.037*Math.sin(t*14.31)+.031*Math.sin(t*24.31)
  postLight.intensity=below||rings<3?0:1.24*k
  if(sealGlow)sealGlow.value=postLight.intensity>0?1:0
  for(const {glow,ring} of glows){
   glow.visible=ring<=rings
   glow.material.opacity=(ring===3 && glow.position.z<4 ? .31 : glow.position.z===.76 ? .34 : .77)*k
  }
  for(const f of sources)f.weight=below||f.ring>rings?0:f.power/(1.8+camera.position.distanceToSquared(f.pos))
  sources.sort((a,b)=>b.weight-a.weight)
  for(let i=0;i<lamps.length;i++){
   const f=sources[i],l=lamps[i]
   l.position.copy(f.pos);l.color.setHex(f.color);l.intensity=f.weight>0?f.power*k:0
  }
  motes.position.set(.06*Math.sin(.47*t),.15*Math.cos(.23*t),.12*Math.sin(t*.26))
  trees.visible=sky.visible=!below
  drizzle.visible=!below&&day<.98
  if(!below){
   for(let i=0;i<rain.length;i+=6){
    const shift=rain[i+1]<-.46?10:-(5.88+(i%11)*.25)*dt
    rain[i+1]+=shift;rain[i+4]+=shift
   }
   rainGeo.attributes.position.needsUpdate=true
  }
  return 1-day
 }
}
