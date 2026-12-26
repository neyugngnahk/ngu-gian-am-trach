// Compare both WebGL builds without changing either camera in the live game.
const path=require('path')
let chromium
try {chromium=require('playwright-core').chromium}
catch {chromium=require('../../../research/node_modules/playwright-core').chromium}
const samples=[
 ['exterior',-5.16,7.866,25.078,0,0,0,40.22,0],
 ['shrine',9.18,1.65,6.03,9.79,1.39,3,64,5],
 ['yard',9.58,1.47,17.68,9.58,1.53,12,66,0],
 ['well',5.7,1.47,16,3.2,.8,14,63,0],
 ['detail',10.86,1.65,4.44,10.12,1.54,3.2,60,5],
 ['altar',9.75,1.65,2.91,8.97,1.14,1.83,68,5],
 ['base',9.51,1.65,4.56,9.93,.32,3.38,67,5],
 ['dawn',9.58,1.47,17.68,9.58,1.53,12,66,6]
]
;(async()=>{
 const b=await chromium.launch({headless:true,channel:'chrome',args:['--enable-unsafe-swiftshader']})
 const base=process.argv[2]==='01',folder=base?'game':'game02'
 try{
  const p=await b.newPage({viewport:{width:1344,height:756}})
  p.on('pageerror',e=>{console.error(e);process.exitCode=1})
  p.on('console',msg=>{if(msg.type()==='error'){console.log(msg.text().slice(0,2000));process.exitCode=1}})
  await p.route('**/favicon.ico',route=>route.fulfill({status:204}))
  await p.goto((process.env.HOUSE_SERVER||(base?'http://127.0.0.1:8765':'http://127.0.0.1:8766'))+'/'+folder+'/house.js')
  await p.evaluate(async dir=>{
   document.body.innerHTML='';document.body.style.margin='0'
   const T=await import('/'+dir+'/three.js'),h=await import('/'+dir+'/house.js')
   const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true})
   r.setSize(1344,756);document.body.appendChild(r.domElement)
   const cam=new T.PerspectiveCamera(66,16/9,.027,90),s=new T.Scene(),house=await h.createHouse(s,cam,r)
   const lantern=new T.PointLight(0xffad54,4.4,6.6,1.58)
   s.add(lantern)
   window.shot=([name,x,y,z,tx,ty,tz,fov,chapter])=>{
    cam.position.set(x,y,z)
    cam.fov=fov;cam.updateProjectionMatrix()
    if(name==='exterior')cam.rotation.set(-.25018,-.735225,0,'YXZ')
    else cam.lookAt(tx,ty,tz)
    lantern.intensity=z>10?0:4.4
    lantern.position.set(-.28,-.48,-.2).applyQuaternion(cam.quaternion).add(cam.position)
    for(let i=0;i<(chapter===6?180:21);i++)house.update(.05,{x,z,floor:'ground'},{chapter,rings:chapter===5?4:0,done:chapter===6?['powder']:[]})
    r.render(s,cam)
    return [r.info.render.calls,r.info.render.triangles]
   }
  },folder)
  for (const sample of samples){
   const name=sample[0]
   if(process.argv.length>3&&!process.argv.slice(3).includes(name))continue
   console.log(name,await p.evaluate(s=>window.shot(s),sample))
   await p.screenshot({path:path.join(__dirname,'../reports/house-'+(base?'01':'02')+'-'+name+'.jpg'),quality:94})
  }
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

