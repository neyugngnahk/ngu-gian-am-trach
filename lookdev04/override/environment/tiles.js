import * as T from '../three.js'
import {rand} from './patina.js'

// A local UV band identifies the bank without changing the number of batches.
function wetEarth(scene){
 const material=scene.children.find(o=>o.name.endsWith('stone|fixed'))?.material
 if(!material)return
 const prepare=material.onBeforeCompile,cacheKey=material.customProgramCacheKey()
 material.onBeforeCompile=shader=>{
  prepare.call(material,shader)
  shader.fragmentShader=shader.fragmentShader.replace('#include <opaque_fragment>',`
   if(vMapUv.x>40. && houseP.z>8.){
    vec2 earth=houseP.xz;
    vec2 scatter=texture2D(map,earth*.53).rg;
    float grit=texture2D(map,mat2(.83,-.55,.55,.83)*earth*2.04+scatter*.19).r;
    float rut=texture2D(map,earth*vec2(.94,.37)).r;
    float stain=texture2D(map,earth*.37).r;
    float approach=abs(earth.x-10.+.16*sin(earth.y*2.)+.49*(rut-.4)+.12*grit);
    float road=(1.-smoothstep(.83,1.58,approach))*smoothstep(19.,19.6,earth.y);
    float green=smoothstep(.29,.61,stain+.27*grit)*(1.-road);
    float chips=smoothstep(.52,.78,grit);
    vec3 humus=mix(vec3(.038,.032,.023),vec3(.012,.028,.009),green);
    humus=mix(humus,vec3(.069,.055,.044),road);
    float damp=smoothstep(.2,.58,.62*stain+.38*rut);
    float lightness=.25+.78*grit+.37*rut+.54*chips;
    vec3 diffuseEarth=humus*lightness*(1.-.49*damp);
    float waterLine=abs(approach-.56+.1*grit);
    float wetPatch=smoothstep(.44,.68,.54*stain+.29*grit+.24*rut);
    vec3 reflection=vec3(.047,.073,.103)*road*(.18+.82*wetPatch)*(.28+.72*smoothstep(.0,.1,.14-waterLine));
    float fade=smoothstep(8.,10.,earth.y)*(1.-smoothstep(23.,27.,earth.y));
    outgoingLight=mix(outgoingLight,(diffuseEarth*(.56+.31*road)+reflection)*mix(.38,1.,smoothstep(19.54,20.96,earth.y))+outgoingLight*.24,fade);
   }
   #include <opaque_fragment>
  `)
 }
 material.customProgramCacheKey=()=>cacheKey+'-bank04'
}
// One mesh, rounded shoe-shaped toes with a shaded lip and a sloping wet face.
export function tiles(scene,stone){
 wetEarth(scene)
 const pos=[],rgb=[],uv=[],clay=new T.Color(),moss=new T.Color(0x535337)
 function triangle(a,b,c,L,M,N){
  pos.push(...a,...b,...c)
  for(const l of [L,M,N])rgb.push(clay.r*l,clay.g*l,clay.b*l)
  for(const p of [a,b,c])uv.push(p[0]/2.9,p[2]/2.9)
 }
 function course(x1,x2,z1,z2,y,slope,hole){
  const rows=Math.round((z2-z1)/.164),cols=Math.round((x2-x1)/.222)
  const w=(x2-x1)/cols,d=(z2-z1)/rows
  for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){
   let x=x1+w*(i+.5+.47*(j%2))+.006*(rand()-.5),z=z1+j*d
   const r=hole?Math.hypot((x-10.01-.18*(z-6.5))/.625,(z-6.54)/.655):9
   if(r<.794+rand()*.427)continue
   const edge=r<1.937,broken=edge?rand()<.61:rand()<.009
   const tilt=(rand()-.5)*(broken?.74:.074)
   if(broken){x+=.104*(rand()-.5);z+=.13*rand()}
   const streak=Math.sin(x*4.1+Math.cos(z*1.7+x)*1.2)*.23+Math.sin(x*1.93+z*.81)*.19
     +.16*Math.sin(x*11.1+z*3.3)+.11*Math.sin(z*7.8-x)
   const damp=T.MathUtils.clamp(streak+rand()*.49+(edge?.58:0)-.09,0,1)
   clay.setHex(rand()<.35?0xb56b48:0x93533e).lerp(moss,damp).multiplyScalar((.47+1.1*rand())*(1-.74*damp))
   const Y=y-(z-z1)*Math.abs(slope)+.011*rand()+(broken?.067:0)
   // Trim only after the original random draws, preserving the downstream scene seed.
   if(hole&&r<1.42+.19*Math.sin(17*x+5*z))continue
   const run=Math.sin(x*3.8+z*.9+.5*Math.sin(z*3.5))+Math.sin(8*x-z*.58)
   const aged=T.MathUtils.smoothstep(run+.37*Math.cos(i*7+j*12),.59,1.88)
   clay.lerp(moss,.61*aged).multiplyScalar(.74-.51*aged)
   if((i*23+j*47)%13===0)clay.lerp(new T.Color(0x563c32),.44)
   const chip=Math.sin(i*46.21+j*85.41)
   const roll=tilt+.045*chip
   const fracture=broken||chip>.977
   const p=(u,v,h)=>[x+u*w+roll*v*d,Y+v*(.023-d*slope)+h+roll*u*.13,z+v*d-u*roll*w]
   const a=p(-.49,-.32,0),b=p(.49,-.32,0),c=p(-.49,.71,.001),k=p(.49,.71,.001)
   const center=p(0,.36,.0065),rim=[c,p(-.36,.947,0),p(-.12,1.056,.003),p(.12,fracture?.59:1.056,.004),p(.36,.947,0),k]
   triangle(a,c,center,.11,.81,.91);triangle(b,a,center,.12,.12,.91);triangle(k,b,center,.81,.12,.91)
   for(let n=0;n<rim.length-1;n++){
    const u=rim[n],v=rim[n+1],l=[u[0],u[1]-.027,u[2]],m=[v[0],v[1]-.027,v[2]]
    triangle(center,u,v,.91,1.12,1.12)
    triangle(u,l,v,.59,.24,.59);triangle(v,l,m,.59,.24,.24)
   }
  }
 }
 course(-.59,20.59,3.83,10.38,5.995,.55,true)
 course(8.12,11.88,19.54,20.41,3.21,.502,false)
 // Exposed split bamboo in the existing breach, under the tile lips.
 function lath(x,z,dx,dz,width,lift,tint){
  const len=Math.hypot(dx,dz)
  function pt(t,w,h){
   const Z=z+dz*t+dx*w/len
   return [x+dx*t-dz*w/len,5.995-(Z-3.83)*.55+lift+h,Z]
  }
  const a=pt(0,-width,0),b=pt(0,width,0),c=pt(1,width,0),d=pt(1,-width,0)
  clay.setHex(tint)
  triangle(a,b,c,.63,1.35,1.12);triangle(a,c,d,.63,1.12,.64)
  const u=pt(0,width,-.039),v=pt(1,width,-.039)
  triangle(b,u,c,.52,.21,.46);triangle(c,u,v,.46,.21,.22)
 }
 for(let i=0;i<4;i++)lath(9.32+i*.389,5.57,.082+i*.029,i===1?.71:1.88,.035,-.006,0xd0ab84)
 for(let i=0;i<5;i++)lath(9.09,5.89+i*.32,i===3?1.07:1.88,.106*Math.sin(8*i),.02,.024,0xdab894)
 lath(9.42,6.28,.82,.49,.028,.046,0x80634c)
 const g=new T.BufferGeometry()
 g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.computeVertexNormals()
 g.setAttribute('color',new T.Float32BufferAttribute(rgb,3))
 g.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
 const mat=new T.MeshStandardMaterial({vertexColors:true,map:stone.map,normalMap:stone.normalMap,roughness:.53,normalScale:new T.Vector2(.44,.44)})
 mat.onBeforeCompile=shader=>{
  shader.fragmentShader=shader.fragmentShader.replace('#include <roughnessmap_fragment>',`
   vec2 patchUV=mat2(.82,.57,-.57,.82)*vMapUv;
   float runoff=.55*texture2D(map,patchUV*.83).g+.45*texture2D(map,patchUV*3.17).g;
   float roughnessFactor=mix(.45,.78,smoothstep(.18,.63,runoff));
  `).replace('#include <opaque_fragment>',`
   vec3 highlights=reflectedLight.directSpecular;
   float peak=max(highlights.r,max(highlights.g,highlights.b));
   outgoingLight-=highlights*(1.-.82/(1.+peak*7.));
   float skyGap=smoothstep(2.95,5.35,vMapUv.x)*(1.-smoothstep(6.22,7.6,vMapUv.x));
   vec3 V=normalize(vViewPosition);
   vec3 skyDir=mat3(viewMatrix)*normalize(vec3(.74,.55,-.39));
   float F=pow(1.-clamp(dot(normal,V),0.,1.),3.);
   float alignment=max(dot(normal,normalize(V+skyDir)),0.);
   float moisture=1.-smoothstep(.17,.64,runoff);
   float flecks=texture2D(map,patchUV*7.83).g;
   float sheen=skyGap*(1.-smoothstep(.21,.55,runoff))*smoothstep(.17,.48,texture2D(map,vMapUv*4.7).g);
   float edgeLight=smoothstep(.13,.42,texture2D(map,vMapUv*2.3).g);
   float glint=pow(alignment,22.)*smoothstep(.42,.75,flecks)*(.62+.7*edgeLight);
   float cracks=smoothstep(.02,.14,vColor.r+.6*vColor.g);
   float breach=smoothstep(.52,.94,length((vMapUv*2.9-vec2(10.,6.54))*vec2(1.,.95)));
   skyGap*=mix(.25,1.,breach)*(.39+.61*cracks);
   float crust=texture2D(map,patchUV*1.35).g;
   float lichen=smoothstep(.42,.63,crust*.67+.33*flecks);
   float west=1.-smoothstep(2.9,4.9,vMapUv.x);
   outgoingLight*=mix(vec3(1.),vec3(.51,.72,.38),lichen*.69);
   outgoingLight*= (.84+.22*edgeLight)*(1.-.068*west)*vec3(1.12,1.005,.91);
   outgoingLight+=vec3(.028,.025,.019)*(1.-breach)*cracks;
   outgoingLight+=vec3(.77,.89,1.)*(.021*sheen+skyGap*(.54+F*1.7)*(.032+.103*moisture+.513*glint));
   #include <opaque_fragment>
  `)
 }
 mat.customProgramCacheKey=()=> 'roof-03'
 const roof=new T.Mesh(g,mat)
 // The thick backing already casts the moon shadow. Avoid a second pass over all the scallops.
 roof.name='Ngói mũi hài';roof.receiveShadow=true;scene.add(roof)
 return roof
}
