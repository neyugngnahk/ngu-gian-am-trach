import * as T from '../three.js'
import {rand} from './patina.js'

// One mesh, rounded shoe-shaped toes with a shaded lip and a sloping wet face.
export function tiles(scene,stone){
 const pos=[],rgb=[],uv=[],clay=new T.Color(),moss=new T.Color(0x43502e)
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
   const streak=Math.sin(x*5+Math.cos(z*.7))*.24+Math.sin(x*1.93+z*.81)*.18
   const damp=T.MathUtils.clamp(streak+rand()*.49+(edge?.72:0)-.175,0,1)
   clay.setHex(rand()<.35?0xba7256:0x9b6050).lerp(moss,damp).multiplyScalar((.58+.94*rand())*(1-.674*damp))
   const Y=y-(z-z1)*Math.abs(slope)+.011*rand()+(broken?.067:0)
   const p=(u,v,h)=>[x+u*w+tilt*v*d,Y+v*(.023-d*slope)+h+tilt*u*.13,z+v*d-u*tilt*w]
   const a=p(-.49,-.32,0),b=p(.49,-.32,0),c=p(-.49,.71,.001),k=p(.49,.71,.001)
   const center=p(0,.36,.0065),rim=[c,p(-.36,.947,0),p(-.12,1.056,.003),p(.12,broken?.75:1.056,.004),p(.36,.947,0),k]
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
 const g=new T.BufferGeometry()
 g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.computeVertexNormals()
 g.setAttribute('color',new T.Float32BufferAttribute(rgb,3))
 g.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
 const mat=new T.MeshStandardMaterial({vertexColors:true,map:stone.map,normalMap:stone.normalMap,roughness:.64,normalScale:new T.Vector2(.63,.63)})
 const roof=new T.Mesh(g,mat)
 // The thick backing already casts the moon shadow. Avoid a second pass over all the scallops.
 roof.name='Ngói mũi hài';roof.receiveShadow=true;scene.add(roof)
 return roof
}
