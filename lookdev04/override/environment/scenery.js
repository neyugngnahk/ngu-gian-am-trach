import * as T from '../three.js'
import {shrine} from './shrine.js'
import {court} from './court.js'
import {rand} from './patina.js'
const v=(...xyz)=>new T.Vector3(...xyz),up=v(0,1,0)
export function dress(add){
 function box(key,x,y,z,w,h,d,col=null,channel='fixed',roll=0,tilt=0){
  add(new T.BoxGeometry(w,h,d).rotateX(tilt).rotateZ(roll).translate(x,y,z),key,'',col,channel)
 }
 function tube(key,a,b,r,rt=r,col=null,channel='fixed',sides=8){
  const A=v(...a),B=v(...b),mid=A.clone().lerp(B,.5),axis=B.clone().sub(A)
  add(new T.CylinderGeometry(rt,r,axis.length(),sides).applyQuaternion(new T.Quaternion().setFromUnitVectors(up,axis.normalize())).translate(...mid.toArray()),key,'',col,channel)
 }
 function orb(key,x,y,z,a,b,c,col,channel='fixed'){
  add(new T.SphereGeometry(1,9,6).scale(a,b,c).translate(x,y,z),key,'',col,channel)
 }
 function ring(key,x,y,z,r,t,rot=0,col=null,channel='fixed'){
  add(new T.TorusGeometry(r,t,5,22).rotateX(rot).translate(x,y,z),key,'',col,channel)
 }
 // Hatch latches and the single-board doors are absent from the open greybox.
 for(const [x,c] of [[1.9,1],[18.1,2]]){
  const channel='front'+c
  box('LimWood_Dark',x,1.265,7.51,1.16,2.03,.088,null,channel)
  for(const dx of [-.39,-.13,.13,.39])box('Wood_Panel',x+dx,1.265,7.566,.25,1.91,.05,null,channel)
  for(const y of [.57,2.02])box('LimWood_Dark',x,y,7.61,1.15,.126,.05,null,channel)
  for(const dx of [-.47,.47])for(const y of [.57,2.02])orb('Brass_Old',x+dx,y,7.638,.023,.023,.013,null,channel)
  box('Iron_Rust',x,1.29,7.621,.44,.24,.049,null,channel)
  for(const dx of [-.14,-.045,.045,.14])tube('Brass_Old',[x+dx-.039,1.29,7.668],[x+dx+.039,1.29,7.668],.066,.066,null,channel,10)
  ring('Brass_Old',x,1.14,7.652,.082,.014,0,null,channel)
 }
 for(const [x,c] of [[3.8,3],[7.8,5],[12.2,5],[16.2,4]]){
  box('Wood_Panel',x,1.265,3.75,.074,2.03,1.16,null,'front'+c)
  for(const sign of [-1,1])box('LimWood_Dark',x+.053*sign,1.23,3.75,.05,.1,1.17,null,'front'+c)
 }
 for(const x of [5.8,10,14.2]){
  const ch='front'+(x===10?5:x<10?3:4)
  for(const dx of [-.13,.13]){
   orb('Brass_Old',x+dx,1.35,7.573,.065,.071,.018,null,ch)
   ring('Brass_Old',x+dx,1.289,7.596,.063,.01,0,null,ch)
  }
 }
 for(const dx of [-.08,.08])box('Talisman_Yellow',10+dx,1.64,7.612,.053,.58,.005,null,'front5',dx*5)
 // Courtyard. Reinforce the nailed box, scatter fruit and replace opaque greybox crowns with leaves.
 for(const x of [12.71,13.29])box('LimWood_Aged',x,.15,13.8,.076,.58,.039)
 box('LimWood_Aged',13,.15,13.815,.74,.076,.039,null,'fixed',.64)
 for(const y of [-.08,.37])for(const x of [12.71,13.29])orb('Nail_New',x,y,13.825,.014,.014,.011)
 for(const [x,z] of [[14.28,14],[12.75,12.21],[13.68,12.3],[15.19,13.3],[13.76,14.35],[15.44,14.5]])
  orb('Fabric_Aged',x,-.067,z,.109,.123,.109,0xb59543)
 for(const dx of [-.46,.46])box('LimWood_Aged',1.38+dx,1.138,11.5,.08,.053,1.36)
 for(const dx of [-.6,.6])box('LimWood_Aged',1.38+dx,1.078,11.5,.2,.07,1.37)
 for(let i=0;i<6;i++)tube('Red_Silk',[8.17+rand()*.08,.98,12.14],[8.12+rand()*.16,1.29+rand()*.06,12.11],.005)
 for(const dx of [-.39,.39]){
  const x=8.2+dx
  tube('Brass_Old',[x,.86,12.16],[x,.943,12.16],.095,.056)
  tube('Candle_Wax',[x,.944,12.16],[x,1.103,12.16],.032,.03)
  orb('Candle_Flame',x,1.13,12.16,.018,.048,.018)
 }
 // Clues and functional props, including the missing coil (#13) and alcove (#41).
 box('LimWood_Aged',3.25,1.97,4.53,.86,.097,.116)
 for(let i=0;i<8;i++)ring('Wood_Panel',3.23,1.693-i*.006,4.53+.018*i,.253+i*.01,.016,0,0xc69d6c,'pick-cord')
 tube('Wood_Panel',[3,1.62,4.6],[3.1,.89,4.56],.015,.015,0xd29855,'pick-cord')
 box('Red_Lacquer',9.28,.697,1.9,.448,.135,.27)
 orb('Brass_Old',9.28,.7,2.049,.025,.025,.027)
 // Three jars, each with the actual number of tied knots. The reference mesh contained two.
 for(const [i,count] of [3,5,2].entries()){
  const x=1.53+i*.363
  tube('Ceramic_Sanh',[x,.873,.437],[x,1.11,.437],.133,.112,null,'fixed',14)
  ring('Bamboo_Dark',x,1.092,.437,.111,.012,Math.PI*.5,0xe0b974)
  ring('Ceramic_Sanh',x,1.121,.437,.108,.014,Math.PI*.5)
  for(let j=0;j<count;j++)orb('Fabric_Aged',x+(j-(count-1)*.5)*.043,1.083,.562,.016,.031,.014,0xffcb77)
 }
 // Collectible props are separate batches, hidden only after the matching action has resolved.
 box('Paper_Do',8.17,.887,12.427,.255,.011,.136,null,'pick-letter')
 box('Talisman_Yellow',8.19,.899,12.431,.04,.01,.046,0x9c301e,'pick-letter')
 tube('Ceramic_Sanh',[17.79,.33,15.37],[17.79,.56,15.37],.086,.075,0x738353,'pick-fuel')
 tube('Ceramic_Sanh',[17.79,.56,15.37],[17.79,.63,15.37],.045,.031,0x918361,'pick-fuel')
 box('Iron_Rust',17.53,.357,15.4,.227,.043,.068,null,'pick-fuel')
 for(const z of [12.27,12.045])box('Brass_Old',1.8,1.338,z-.94,.019,.34,.026,null,'lamp')
 ring('Iron_Rust',1.8,1.47,11.206,.088,.012,0,null,'lamp')
 // Hinge and lock details.
 for(const z of [5.81,6.38])box('Iron_Rust',.58,.656,z,.818,.044,.063)
 box('Brass_Old',1.006,.424,6.11,.031,.16,.147)
 for(const dx of [-1,1]){
  box('Iron_Rust',10+dx*.446,.072,4.7,.082,.027,1.36)
  box('Iron_Rust',.8+dx*.428,.061,3.8,.061,.023,1.15)
 }
 ring('Iron_Rust',10.02,.098,5.14,.097,.018,Math.PI*.5)
 // Three groups of cuts, 3–5–2, on the kitchen wall.
 for(const [k,total] of [3,5,2].entries())for(let i=0;i<total;i++)
  box('Wood_Panel',.036,1.2+.09*rand(),5.53+k*.42+i*.06,.016,.32,.019,0x261810,'fixed',0,-.2)
 for(const x of [9.08,10.92]){
  tube('Brass_Old',[x,1.32,.76],[x,1.57,.76],.09,.052)
  tube('Candle_Wax',[x,1.57,.76],[x,1.87,.76],.035)
  orb('Candle_Flame',x,1.908,.76,.021,.051,.021)
 }
 shrine(add,box,tube,orb,ring)
 court(add,box,tube,orb,ring)
 box('Paper_Do',1.2,3.765,1.05,.195,.01,.207,null,'pick-page2')
 for(let i=0;i<4;i++)box('LimWood_Aged',5.8,3.756,2.44+i*.856,2.27,.041,.27)
 // Walkable braces go around the columns at the trusses.
 for(const x of [3.8,7.8,12.2]){
  for(const z of [2.56,4.94]){
   box('LimWood_Aged',x,3.721,z,1.67,.091,.51)
   for(const dx of [-.67,.67])box('Iron_Rust',x+dx,3.772,z,.042,.008,.49)
  }
 }
 for(const z of [2.15,5.35]){
  box('LimWood_Aged',5.8,3.66,z,.32,.16,.86)
 }
 // Weather-beaten slats over the exposed rafters, with gaps for rain and moonlight.
 for(const x of [9.54,9.92,10.31])box('LimWood_Dark',x,4.342,6.55,.056,.068,1.13,null,'fixed',0,.5)
 for(const z of [6.24,6.53,6.82])box('LimWood_Aged',10,4.44-(z-6.55)*.55,z,1.32,.048,.055)
 // Dowry chest lattice and attic partition ensure no stepping between independent lofts.
 for(const y of [3.92,4.28])box('Brass_Old',18.21,y,4.763,1.13,.021,.023)
 for(const x of [17.79,18.6])box('Brass_Old',x,4.005,4.76,.037,.693,.023)
 for(let i=0;i<28;i++){
  const z=.34+i*.253,H=2.07-Math.abs(3.72-z)*.552
  if(H>.12)box('Wood_Panel',16.2,3.67+H*.5,z,.072,H,.235)
 }
 // Woven leaves, grass and distant silhouettes share a single static draw.
 const foliage=[],crowns=[],canes=[],sideCanes=[]
 function leaf(x,y,z,theta,length,w,rise){
  const a=Math.cos(theta),b=Math.sin(theta),u=x+a*length*.43,v=z+b*length*.43,mid=y+rise*.58+length*.12
  const p=[x,y,z],q=[u+w*b,mid,v-w*a],r=[x+a*length,y+rise,z+b*length],s=[u-w*b,mid,v+w*a]
  foliage.push(...p,...q,...r,...p,...r,...s)
 }
 for(let i=0;i<39;i++){
  const a=i*2.4,R=.48+1.24*rand(),x=14+Math.cos(a)*R,z=13+Math.sin(a)*R,y=2.66+1.9*rand()-.67*R
  crowns.push([x,y,z])
  tube('LimWood_Dark',[14,1.55+rand()*.83,13],[x,y,z],.036,.012)
  if(i%4===0)orb('Fabric_Aged',x,y-.11,z,.113,.128,.115,0xb9a037)
  for(let j=0;j<48;j++){
   const b=rand()*6.28,r=rand()*.54
   leaf(x+Math.cos(b)*r,y+rand()*.55-.27,z+Math.sin(b)*r,b,.17+.123*rand(),.055+rand()*.05,rand()*.23-.15)
  }
 }
 for(let i=0;i<31;i++){
  const x=18.45+rand()*1.71,z=10.48+rand()*3.31,y=2.8+rand()*4.18
  canes.push([x,y,z])
  tube('Bamboo_Dark',[x,-.2,z],[x,y,z],.036,.019)
  for(let j=0;j<12;j++){
   const a=rand()*6.28,Y=y*.34+y*rand()*.66
   for(let k=0;k<6;k++)leaf(x+Math.sin(a)*k*.084,Y+k*.037,z+Math.cos(a)*k*.084,a+rand()*2-.7,.41,.042,-.22*rand())
  }
 }
 for(let i=0;i<335;i++){
  const theta=rand()*6.28
  let x=3.2+Math.cos(theta)*1.05,z=14+Math.sin(theta)*1.05
  if(i>40){x=rand()*19.78;z=rand()*.52+(i>179?18.76:9.9)}
  if(x>8.3&&x<11.67||x<3&&z<11)continue
  for(let j=0;j<9;j++)leaf(x,-.175,z,rand()*6.28,.08+rand()*.19,.025,rand()*.24+.04)
 }
 // The model ends at the veranda. Close both open gable ends and ground the tree line
 // with a continuous collar of damp earth, never spanning the cellar or either hatch.
 const soil=[],rim=120,rows=[0,.33,.91,1.65,3,5,8,11,15,22]
 for(const d of rows){
  for(let i=0;i<rim;i++){
   const a=i*2*Math.PI/rim,sx=Math.cos(a),sz=Math.sin(a),R=1/Math.max(Math.abs(sx),Math.abs(sz))
   const x=10+sx*R*(9.92+d),z=9.75+sz*R*(9.67+d)
   const original=-.28+Math.min(1,d*.38)*(.37+.29*Math.sin(a*17)+rand()*.3)+d*(.115+.04*Math.cos(a*8))
   const boundary=T.MathUtils.smoothstep(z,8,9.4)*(1-T.MathUtils.smoothstep(d,3,8))
   const approach=z>19?1-T.MathUtils.smoothstep(Math.abs(x-10),.93,1.63):0
   const berm=-.109+.055*d+.059*Math.sin(5*x+3*z)*Math.min(1,d)
   const path=-.163+.029*d+.015*Math.sin(3*x+z)
   const y=T.MathUtils.lerp(original,T.MathUtils.lerp(berm,path,approach),boundary)
   soil.push(x,y,z)
  }
 }
 const bank=new T.BufferGeometry(),faces=[]
 for(let j=0;j<rows.length-1;j++)for(let i=0;i<rim;i++){
  const a=j*rim+i,b=j*rim+(i+1)%rim
  faces.push(a,b,a+rim,b,b+rim,a+rim)
 }
 bank.setAttribute('position',new T.Float32BufferAttribute(soil,3))
 // Reserve a repeat offset so the merged stone draw can identify only this bank.
 const bankUV=[]
 for(let i=0;i<soil.length;i+=3)bankUV.push(64+soil[i]/2.35,soil[i+2]/2.35)
 bank.setAttribute('uv',new T.Float32BufferAttribute(bankUV,2))
 bank.setIndex(faces);bank.computeVertexNormals()
 add(bank,'Dirt_Basement','earthen bank',0x323c29)
 // Anchor tufts on actual vertices of the outer slope rather than a constant elevation.
 for(let j=4;j<7;j++)for(let i=0;i<rim;i++){
  const k=(j*rim+i)*3
  if(Math.abs(soil[k+2]-8.5)>7.9)continue
  for(let n=0;n<11;n++)leaf(soil[k],soil[k+1]-.09,soil[k+2],n*2.4,.31+rand()*.64,.053+rand()*.061,.15+rand()*.74)
 }
 for(const sign of [-1,1]){
  const edge=sign<0?0:20
  // Moss-stained low lime wall with a broken brick course and cap.
  box('Plaster_Damp',edge+.11*sign,.315,8.48,.265,1.06,2.12,0x8f8d7b)
  for(let j=0;j<8;j++){
   const z=7.56+j*.253
   box('Ridge_Mortar',edge+.112*sign,.86+.018*rand(),z,.316,.087,.243,0x6a7162)
   if(j===3||j===4||j===7)box('Dirt_Basement',edge-.025*sign,.751,z,.029,.097,.237,0x6e3b2d)
  }
  for(let i=0;i<33;i++){
   // Keep a clear strip along the western gable. The playable bamboo patch is to the east.
   const x=edge+sign*(.4+rand()*3.21),z=(sign<0?.28:6.04)+rand()*5.23,h=2.88+rand()*3.27
   const lean=(rand()-.28)*.75
   sideCanes.push([x+sign*lean,h,z+.14])
   tube('Bamboo_Dark',[x,-.34,z],[x+sign*lean,h,z+.14],.035,.018,0x496037,'fixed',5)
   for(let j=0;j<7;j++){
    const k=.22+rand()*.75,Y=k*h,b=rand()*6.28
    for(let l=0;l<4;l++)leaf(x+sign*lean*k+Math.cos(b)*l*.079,Y+l*.038,z+k*.14+Math.sin(b)*l*.079,b+rand()-.5,.19+rand()*.18,.029,.09-rand()*.21)
   }
  }
  for(let i=0;i<94;i++){
   const x=edge+sign*(.64+rand()*2.05),z=7.33+rand()*2.65,y=-.19
   for(let k=0;k<9;k++)leaf(x,y,z,k*2.4,.19+rand()*.36,.032+.036*rand(),.27+rand()*.69)
  }
  for(let i=0;i<12;i++){
   const x=edge-.037*sign,z=7.56+rand()*1.82
   for(let k=0;k<7;k++)leaf(x,.87,z,k*.84,.11+rand()*.21,.037,.15-rand()*.32)
  }
 }
 // Append to the same batch. A private stream leaves shared procedural geometry unchanged.
 let foliageSeed=9217
 const next=()=>((foliageSeed=Math.imul(1664525,foliageSeed)+1013904223>>>0)/4294967296)
 function cane(x,y,z,X,Y,Z,w){
  const s=[x-w,y,z],t=[x+w,y,z],u=[X+w*.53,Y,Z],v=[X-w*.53,Y,Z]
  foliage.push(...s,...t,...u,...s,...u,...v)
 }
 function spray(x,y,z,theta,len,up){
  const dx=len*Math.cos(theta),dz=len*Math.sin(theta)
  cane(x,y,z,x+dx,y+up,z+dz,.009)
  for(let j=0;j<11;j++){
   const k=(j+2)/13
   const a=theta+(j%2?1:-1)*(.21+next()*.86)
   leaf(x+k*dx,y+k*up,z+k*dz,a,.16+next()*.29,.017+next()*.023,next()*.17-.21*k)
  }
 }
 for(const [x,y,z] of canes){
  const dx=next()*.96-.48,dz=next()*.62-.31,h=.45+next()*1.65
  cane(x,y-.11,z,x+dx,y+h,z+dz,.024)
  for(let i=0;i<14;i++){
   const k=i/13
   spray(x+dx*k,y+h*k,z+dz*k,2.4*i+next(),(.19+.47*next())*(1-.36*k),next()*.37+.11)
  }
 }
 for(const [x,y,z] of sideCanes){
  for(let i=0;i<4;i++)spray(x,y-i*.12,z,2.4*i+next(),.18+.15*next(),.09+next()*.17)
 }
 for(const [x,y,z] of crowns){
  for(let i=0;i<9;i++){
   const a=i*2.4+next(),dx=Math.cos(a)*.37,dz=Math.sin(a)*.37
   const h=.18+next()*.44
   for(let j=0;j<6;j++){
    const k=j/6
    leaf(x+dx*k,y+h*k,z+dz*k,a+(j%2?1:-1)*next(),.14+next()*.16,.045+next()*.043,.14-.25*next())
   }
  }
 }
 // Broad rosettes on the wet bank and along the outside of the boundary.
 for(let i=0;i<126;i++){
  const a=next()*6.28,R=1.01+next()*.26
  const x=i<28?3.2+Math.cos(a)*R:i<70?-.38-next()*1.5:next()*20
  const z=i<28?14+Math.sin(a)*R:i<70?10+next()*9:19.8+next()*1.2
  if(z>19&&x>8&&x<12)continue
  for(let j=0;j<12;j++)leaf(x,-.21,z,a+j*2.4,.17+next()*.36,.035+.034*next(),.12+next()*.27)
 }
 // Clumps planted on interpolated bank triangles break up the exposed soil edges.
 for(let j=1;j<5;j++)for(let i=0;i<rim;i++){
  const a=3*(j*rim+i),b=3*(j*rim+(i+1)%rim)
  if(soil[a+2]<7||soil[a+2]>20&&Math.abs(soil[a]-10)<2)continue
  for(let n=0;n<6;n++){
   const u=next(),v=next()*(1-u)
   const pt=k=>soil[a+k]*(1-u-v)+u*soil[b+k]+v*soil[a+rim*3+k]
   const x=pt(0),y=pt(1),z=pt(2)
   if(Math.abs(x-10)<2&&z>19)continue
   for(let q=0;q<6;q++)leaf(x,y-.035,z,q*2.4+u,.11+next()*.26,.019+.024*next(),.07+next()*.18)
  }
 }
 // Short weeds grow in the damp joint, away from the gate threshold.
 for(let j=0;j<560;j++){
  const along=j<370,x=along?next()*20:-.26-next()*.29,z=along?19.62+next()*.42:10+next()*9.4
  if(along&&Math.abs(x-10)<1.44)continue
  const h=.05+.14*next()
  for(let n=0;n<7;n++)leaf(x,-.126,z,n*2.4+next(),.05+next()*.11,.009+next()*.012,h*(.42+next()))
 }
 const g=new T.BufferGeometry()
 g.setAttribute('position',new T.Float32BufferAttribute(foliage,3));g.computeVertexNormals()
 add(g,'Foliage_Night','',0x4c6d3d)
}
