import * as T from '../three.js'

// Attach in glTF rest space. The original skin, side and unit scale are preserved.
function mount(bone){
 const group=new T.Group()
 group.matrixAutoUpdate=false
 group.matrix.copy(bone.matrixWorld).invert()
 bone.add(group)
 return group
}
export async function shotProps(id,{root,b,parts}){
 if(id==='02'){
  const holder=mount(b.l_wrist),photo=new T.Group()
  const paper=new T.Mesh(new T.BoxGeometry(.156,.200,.002),new T.MeshStandardMaterial({color:0xe5ce98,roughness:.9}))
  const tex=await new T.TextureLoader().loadAsync('../renders_characters/Face_ThuThao.png')
  tex.colorSpace=T.SRGBColorSpace
  const portrait=new T.Mesh(new T.PlaneGeometry(.141,.166),new T.MeshBasicMaterial({map:tex,color:0xffdfb0}))
  portrait.position.set(0,.008,.0015);photo.add(paper,portrait)
  root.add(photo)
  const keys=new T.Group()
  for(const part of parts.filter(p=>/_Key(Ring|Stem|Teeth)/.test(p.name))){
   const mesh=new T.Mesh(part.geometry,part.material)
   mesh.position.set(.17,-.929,-.262);keys.add(mesh)
  }
  root.add(keys)
  const point=new T.Vector3()
  return (a,t)=>{
   keys.visible=a.id==='02E'
   photo.visible=keys.visible&&t>.36
   if(!keys.visible)return
   const drop=T.MathUtils.clamp(t/.34,0,1)
   keys.position.set(-.17-.16*drop,.928*(1-drop*drop)+.012,.26+.13*drop)
   keys.rotation.set(1.57*drop,drop*.31,-drop*.5)
   if(!photo.visible)return
   point.set(.241,.733,.06)
   root.worldToLocal(holder.localToWorld(point))
   const lift=T.MathUtils.smoothstep(t,.36,.54)
   photo.scale.setScalar(lift)
   photo.position.copy(point).add(new T.Vector3(.052*lift,.081*lift,.012))
   photo.rotation.set(-.14+.036*Math.sin(40*t),-.26,.086+.025*Math.sin(54*t))
  }
 }
 if(id==='09'){
  const nape=mount(b.neck_base)
  const hair=new T.MeshStandardMaterial({color:0x0e1115,roughness:.82})
  const cap=new T.Mesh(new T.SphereGeometry(1,32,20),hair)
  cap.scale.set(.083,.091,.072)
  cap.position.set(0,1.604,.033);nape.add(cap)
  for(let i=0;i<49;i++){
   const x=(i-24)*.0033
   const end=x<-.007?1.404+.036*Math.sin(i*57):1.507+.014*Math.cos(i*8)+.009*Math.sin(i*1.2)
   const curve=new T.CatmullRomCurve3([
    new T.Vector3(x*.74,1.666,-.01),new T.Vector3(x,1.608,-.041+.026*Math.abs(x/.075)),
    new T.Vector3(x-.01+.004*Math.cos(i*7),1.549,-.037+.023*Math.abs(x/.075)),
    new T.Vector3(x-.022+.004*Math.sin(i*2),end,-.013+.013*Math.sin(i*3))])
   const tube=new T.TubeGeometry(curve,16,.0037+.0014*Math.sin(i*12),6,false)
   const pos=tube.attributes.position,point=new T.Vector3()
   for(let j=0;j<=16;j++){
    const t=j/16,axis=curve.getPointAt(t)
    for(let v=0;v<7;v++){
     const index=j*7+v
     point.fromBufferAttribute(pos,index).lerp(axis,.99*Math.pow(t,8))
     pos.setXYZ(index,point.x,point.y,point.z)
    }
   }
   tube.computeVertexNormals()
   const strand=new T.Mesh(tube,hair)
   nape.add(strand)
  }
  const vertices=[],indices=[]
  for(let i=0;i<=28;i++){
   const u=i/28,y=1.444+.032*u
   const w=.0084*Math.sqrt(Math.max(0,1-(2*u-1)**2))*(1.29-1.18*u)
   for(const sign of [-1,1]){
    const x=.029+sign*w+.003*u*u
    vertices.push(x,y,.006+.43*(y-1.46)+.60*(x-.029))
   }
   if(i)indices.push(i*2-2,i*2-1,i*2,i*2,i*2-1,i*2+1)
  }
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.Float32BufferAttribute(vertices,3));geo.setIndex(indices)
  geo.computeVertexNormals()
  const drop=new T.Mesh(geo,new T.MeshStandardMaterial({color:0x991421,side:T.DoubleSide,roughness:.99}))
  nape.add(drop)
  const aim=new T.Vector3(),target=new T.Vector3()
  const update=(a,t)=>{nape.visible=a.id==='09D'}
  update.frame=(cam,t)=>{
   const p=T.MathUtils.smoothstep(t,.22,.69)
   nape.localToWorld(aim.set(.03,1.46,.006))
   nape.localToWorld(target.set(.232,1.48,-.35))
   cam.position.lerp(target,p)
   cam.lookAt(new T.Vector3(0,.87,0).lerp(aim,p))
  }
  return update
 }
}

