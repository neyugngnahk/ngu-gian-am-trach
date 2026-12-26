// Run from project directory, with playwright-core installed or the sibling research test environment.
const fs=require('fs'),path=require('path')
let chromium
try{chromium=require('playwright-core').chromium}catch{chromium=require('../../../research/node_modules/playwright-core').chromium}
;(async()=>{
 const b=await chromium.launch({headless:true,channel:'chrome',args:['--enable-unsafe-swiftshader']})
 try{
  const p=await b.newPage({viewport:{width:1100,height:660}})
  p.on('pageerror',e=>console.log(e));p.on('console',msg=>{if(['warning','error'].includes(msg.type()))console.log(msg.text().slice(0,3000))})
  await p.route('**/favicon.ico',route=>route.fulfill({status:204}))
  await p.goto((process.env.HOUSE_SERVER||'http://127.0.0.1:8766')+'/game02/house.js')
  const res=await p.evaluate(async()=>{
   document.body.innerHTML='';document.body.style.margin='0'
   const T=await import('/game02/three.js')
   const h=await import('/game02/house.js')
   const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true})
   r.setSize(1100,660);document.body.appendChild(r.domElement)
   const cam=new T.PerspectiveCamera(68,1100/660,.04,75),s=new T.Scene()
   const t=performance.now(),house=await h.createHouse(s,cam,r)
   const lantern=new T.PointLight(0xffbc73,4,6)
   s.add(lantern)
   window.shot=async(x,z,tx,tz,targetY,f='ground',chapter=5)=>{
    const y=house.height(x,z,f)+house.eye(x,z,f)
    cam.position.set(x,y,z);cam.lookAt(tx,targetY,tz)
    lantern.intensity=z>10?0:4
    lantern.position.set(x-.28,y-.48,z-.2)
    house.update(.5,{x,z,floor:f},{chapter,rings:Math.max(0,chapter-1)})
    r.render(s,cam)
    return [r.info.render.calls,r.info.render.triangles]
   }
   return [performance.now()-t,s.children.length,r.capabilities.maxTextures]
  })
  console.log('House loaded',res)
  for(const [name,...args] of [['well',5.7,16,3.2,14,.8,'ground',0],['yard',9.58,17.68,9.58,12,1.53,'ground',0],['shrine',9.65,5.8,9.8,3,1.49],['jars',1.92,1.72,1.9,.44,1.08,'ground',1],['kitchen',1.87,6.35,1.87,.83,1.11],['attic',11.6,2.47,8,2.9,3.93,'attic'],['loom',18.15,6.9,18.1,2.9,1.35],['medicine',5.7,2.87,5.75,.68,1.26],['screen',15.4,6.33,14,3.13,1.2],['cellar',1.97,3.55,1.67,.64,-2.04,'cellar'],['coffin',8.9,4.27,10,4.59,-2.08,'cellar'],['loft',17.88,5.23,18.15,3.63,4.26,'attic']]){
   if(process.argv[2]&&!process.argv.slice(2).includes(name))continue
   console.log(name,await p.evaluate(arr=>window.shot(...arr),args))
   await p.screenshot({path:path.join(__dirname,'../reports/house-'+name+'.jpg'),quality:88})
  }
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
