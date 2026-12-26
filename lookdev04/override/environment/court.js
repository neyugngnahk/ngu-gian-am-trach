import * as T from '../three.js'
import {rand} from './patina.js'
export function court(add,box,tube,orb,ring){
 // Irregular courses of separate laterite blocks, with a chamfer along each edge.
 const stone='Bluestone_Moss',wood='LimWood_Aged',moss='Foliage_Night'
 for(let k=0;k<4;k++)for(let i=0;i<14;i++){
  const centre=(i+k*.5)*Math.PI/7,a=centre-.22,b=centre+.22
  const R=.934+.013*rand(),r=.697+.016*rand(),y=-.17+.195*k
  const outlines=[]
  for(const [h,e] of [[0,.015],[.012,0],[.182,0],[.194,.016]]){
   const shape=[]
   for(const [t,d] of [[a+e,R-e],[b-e,R-e],[b-e,r+e],[a+e,r+e]])
    shape.push([3.2+d*Math.cos(t),y+h+rand()*.008,14+d*Math.sin(t)])
   outlines.push(shape)
  }
  const xyz=[]
  for(let j=0;j<3;j++)for(let m=0;m<4;m++){
   const U=outlines[j],V=outlines[j+1],n=(m+1)%4
   xyz.push(...U[m],...V[m],...V[n],...U[m],...V[n],...U[n])
  }
  const top=outlines[3]
  xyz.push(...top[0],...top[2],...top[1],...top[0],...top[3],...top[2])
  const g=new T.BufferGeometry()
  g.setAttribute('position',new T.Float32BufferAttribute(xyz,3));g.computeVertexNormals()
  const light=rand()>.39
  const stain=.5+.5*Math.sin(centre*5.1+k*.34)
  const tint=new T.Color(light?0x969487:0x7b8377)
   .lerp(new T.Color(0x384531),(.16+.59*stain)*(1-k/4))
   .multiplyScalar(.58+k*.17)
  add(g,stone,'wash',tint.getHex())
  for(let j=0;j<4;j++){
   const t=centre+(rand()-.5)*.36,L=R+(rand()-.5)*.016
   if(rand()<.28)continue
   const tuft=new T.IcosahedronGeometry(1,0).scale(.022,rand()*.024+.012,.062).rotateY(-t).translate(3.2+Math.cos(t)*L,y+.002,14+Math.sin(t)*L)
   add(tuft,moss,'',rand()<.6?0x4e5c29:0x354526)
  }
 }
 for(const y of [.799,.995])ring('Iron_Rust',3.2,y,14,y>.9?.143:.156,.011,Math.PI/2,0x48372c,'pick-well')
 for(let i=0;i<6;i++)add(new T.TorusGeometry(.081,.012,6,18).rotateY(Math.PI/2).translate(3.13+.025*i,2.16,14),'Wood_Panel','',0xa5855a,'pick-well')
 // Reed courses follow the two measured slopes of the existing shed.
 const thatch=[]
 const roof=(x,z)=>2.013+.177*(x-17.8)-.286*(z-16)
 for(let j=0;j<6;j++){
  const z=14.64+.443*j
  for(let i=0;i<162;i++){
   const x=16.14+.0203*i,l=.515+.196*rand(),k=.033*(rand()-.5)
   if(Math.hypot(x-17.2,z-15.22)<.45+.14*rand())continue
   const Y=roof(x,z)+.015*rand()
   thatch.push(x-.022,Y,z,x+k,roof(x+k,z+l)-.07*rand(),z+l,x+.022,Y+.006,z)
  }
 }
 const reeds=new T.BufferGeometry()
 reeds.setAttribute('position',new T.Float32BufferAttribute(thatch,3));reeds.computeVertexNormals()
 add(reeds,'Foliage_Night','',0x897348)
 for(const Z of [14.82,15.5,16.19,16.91])tube(wood,[16.09,roof(16.09,Z)+.033,Z],[19.48,roof(19.48,Z)+.033,Z],.023,.018,0x917259)
 // Water surface and a dark recessed shaft below the coping.
 add(new T.CylinderGeometry(.723,.723,.76,36,1,true).scale(-1,1,1).translate(3.2,.21,14),stone,'',0x26352c)
 tube('Well_Water',[3.2,.12,14],[3.2,.265,14],.719,.719,null,'fixed',48)
 // Repair the table feet which used to end above the sunken courtyard.
 for(const x of [7.625,8.775])for(const z of [11.86,12.54])tube(wood,[x,-.18,z],[x,.1,z],.049,.046)
 for(let i=0;i<8;i++)box(wood,.505+i*.24,1.153+rand()*.012,11.52,.224,.052,1.61,0x67533c,'fixed',(rand()-.5)*.091)
 tube(wood,[.79,1.213,11.84],[1.42,1.222,11.37],.022,.034,0x976a42)
 orb('Ceramic_Sanh',1.505,1.22,11.32,.116,.064,.114,0x6d4933)
 ring('Wood_Panel',1.505,1.259,11.32,.096,.009,Math.PI/2)
 // Soft folds replace the box's vertical drape.
 const folds=new T.PlaneGeometry(1.34,.32,92,6),p=folds.attributes.position
 for(let i=0;i<p.count;i++){
  const x=p.getX(i),y=p.getY(i),t=(.16-y)*3.125
  p.setXYZ(i,x,.715+y-.044*t*Math.cos(x*11),.007+t*(.038+.022*Math.cos(x*39)+.016*Math.sin(x*77)))
 }
 folds.computeVertexNormals()
 add(folds.translate(8.2,0,12.612),'Red_Silk','',0xa1322a)
 for(const x of [7.98,8.43]){
  tube('Brass_Old',[x,.873,12.065],[x,.908,12.065],.061,.098,0x99754c)
  for(let i=0;i<3;i++)orb('Fabric_Aged',x+.043*Math.cos(i*2.1),.93,12.065+.04*Math.sin(i*2.1),.031,.035,.033,0xdb9d45)
 }
 // Broken courses of exposed brick and the mossy lime cap.
 function wall(X,Z,N,across){
  const part=(key,l,h,w,t,d,col)=>box(key,X+(across?l:0),h,Z+(across?0:l),across?w:d,t,across?d:w,col)
  for(let i=0;i<N;i++){
   const l=i*.296
   part(stone,l,1.873+.01*rand(),.293,.061,.304,rand()<.6?0x777f64:0x646548)
   if(Math.sin(i*.51)+Math.sin(i*1.1)<.56)continue
   for(let j=0;j<rand()*6;j++)if(rand()>.2)part('Ridge_Mortar',l+(j%2)*.147,.002+j*.09,.283,.078,across?.292:.272,rand()>.47?0x713e2f:0x805549)
  }
 }
 wall(-.12,9.61,34,false);wall(20.12,9.61,34,false);wall(.04,19.5,29,true);wall(11.65,19.5,29,true)
 // Broken narrow battens and splinters stick out of the opening.
 for(const x of [9.41,9.75,10.12,10.42]){
  tube(wood,[x,4.715,6.03],[x+rand()*.124,4.009,7.305],.026,.021,0x9c7451)
 }
 for(const z of [6.2,6.49,6.84]){
  const y=6.018-(z-3.75)*.55
  tube(wood,[9.28,y,z],[10.68,y-.067,z+.09],.027,.024,0x9a704c)
 }
 for(let j=0;j<18;j++){
  const x=9.37+1.26*rand(),z=7.05+.42*rand()
  const shard=new T.BoxGeometry(rand()*.053+.038,.034,.147+rand()*.19).rotateY((rand()-.5)*1.57).rotateX(.51)
  add(shard.translate(x,6.09-(z-3.75)*.55,z),'Ridge_Mortar','',rand()>.36?0x7c5038:0x4a5429)
 }
 // Sparse litter collects where runoff reaches a change of level.
 const leaves=[]
 for(let i=0;i<1250;i++){
  const x=.16+rand()*19.62,z=9.88+rand()*9.37
  if(z>10.29&&x>1.2&&x<18.9&&z<18.66&&Math.hypot(14-x,13-z)>2.17&&rand()>.13)continue
  const y=-.172,r=.029+.047*rand(),a=rand()*Math.PI*2,u=r*Math.cos(a),v=r*Math.sin(a)
  leaves.push(x-u,y,z-v,x-.44*v,y+.009,z+.44*u,x+u,y,z+v,x-u,y,z-v,x+u,y,z+v,x+.37*v,y+.012,z-.37*u)
 }
 const litter=new T.BufferGeometry()
 litter.setAttribute('position',new T.Float32BufferAttribute(leaves,3));litter.computeVertexNormals()
 add(litter,moss,'',0x8b743c)
}
