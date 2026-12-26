import * as T from '../three.js'
// Two feather widths for static ambient occlusion and cast shadows. All sizes in metres.
export function contacts(scene){
 const cards=[[],[]]
 function spot(x,y,z,w,d,alpha=.76,yaw=0,soft=0,wall=null){
  const g=new T.PlaneGeometry(w,d)
  if(wall!==null)g.rotateY(wall)
  else g.rotateX(-Math.PI/2).rotateY(yaw)
  g.translate(x,y,z)
  const C=[]
  for(let i=0;i<4;i++)C.push(.0015,.001,.001,alpha)
  g.setAttribute('color',new T.Float32BufferAttribute(C,4))
  cards[soft].push(g)
 }
 spot(10,.003,3.1,1.14,1.14,.83)
 spot(10,.003,3.48,1.07,1.47,.53,0,1)
 spot(10,.183,3.1,.661,.661,.86,0,0)
 spot(10,.003,1.2,3.53,2.61,.64)
 spot(10,.003,.61,4.12,1.38,.9,0,1)
 spot(10,.497,.027,3.46,1.72,.87,0,0,0)
 spot(10,1.18,.028,3.41,.62,.72,0,1,0)
 for(const x of [9.55,9.85,10.15]){
  spot(x-.052,1.472,.026,.29,.54,.55,0,0,0)
  spot(x,1.323,.5,.28,.171,.89)
 }
 for(const x of [9.08,10.92])spot(x,1.323,.76,.31,.263,.72)
 for(const z of [2.25,3.15])spot(8.15,.004,z,.54,.346,.95)
 for(const side of [-1,1]){
  const a=10+1.55*side,b=10+.9*side,c=10+1.253*side
  spot(a,.003,2.05,.79,.911,.96,0,1)
  spot(a,.005,2.05,.596,.708,.96)
  const offset=10+1.77*side
  spot(offset,.71,.03,.62,1.24,.42,0,1,0)
  spot(offset,1.27,.032,.16,.87,.38,0,1,0)
  spot(offset+.055*side,1.61,.034,.32,.18,.35,0,1,0)
  for(const z of [.256,1.044,1.304,1.994]){
   const X=z>1.1?b:c
   spot(X,.004,z,.261,.216,.96)
   spot(X+.051*side,.005,z+.215,.221,.67,.66,.24*side,1)
  }
  const x=10+2.125*side
  spot(x,.003,1.706,.83,4.94,.9,0,1)
  spot(x,.003,5.75,.62,4.95,.89,0,1)
  const yaw=-Math.PI*.5*side
  spot(x,1.18,2.626,1.013,1.02,.88,0,1,yaw)
  spot(x,.638,2.626,.398,1.53,.6,0,1,yaw)
  spot(x,1.65,2.788,.4,.835,.68,0,1,yaw)
  spot(x,.242,1.53,3.05,1.24,.65,0,1,yaw)
  for(const z of [11.86,12.54])spot(8.2+.574*side,-.177,z,.33,.322,.96,0,1)
  spot(10+side*10,-.175,14.502,1.56,15,.876)
 }
 spot(3.2,-.177,14,2.815,2.713,.74,0,1)
 for(const [x,z] of [[14.28,14],[12.75,12.21],[13.68,12.3],[15.19,13.3],[13.76,14.35],[15.44,14.5]]){
  spot(x,-.174,z,.277,.268,.95)
  spot(x-.061,-.175,z+.046,.52,.44,.59,.34,1)
 }
 spot(13,-.176,13.46,1.05,1.04,.92)
 spot(3.2,-.177,14,2.051,2.042,.86)
 spot(1.32,-.177,11.5,2.66,2.25,.92)
 spot(10,-.176,9.77,29,.96,.87)
 spot(10,.003,7.58,28,1.85,.85)
 for(const x of [3.8,7.8,12.2,16.2]){
  spot(x,.004,9.5,.846,.74,.94)
  spot(x,.003,9.27,.85,1.75,.7,0,1)
 }
 for(let i=0;i<cards.length;i++){
  const c=document.createElement('canvas');c.width=c.height=128
  const ctx=c.getContext('2d'),img=ctx.createImageData(128,128),p=i===0?7:2
  for(let j=0;j<128*128;j++){
   const r=Math.pow(Math.abs((j%128-64)/64)**p+Math.abs((Math.floor(j/128)-64)/64)**p,1/p)
   img.data.fill(255,4*j,4*j+3)
   img.data[4*j+3]=255*(1-T.MathUtils.smoothstep(r,i===0?.57:.12,1))
  }
  ctx.putImageData(img,0,0)
  const mat=new T.MeshBasicMaterial({vertexColors:true,map:new T.CanvasTexture(c),transparent:true,depthWrite:false})
  scene.add(new T.Mesh(T.mergeGeometries(cards[i],false),mat))
 }
}
