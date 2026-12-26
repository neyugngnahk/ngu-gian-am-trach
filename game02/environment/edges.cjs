// Render the shipping camera and HUD in a disposable Chrome profile. No game save is modified.
const path=require('node:path'),assert=require('node:assert/strict')
let chromium
try{chromium=require('playwright-core').chromium}catch{chromium=require('../../../research/node_modules/playwright-core').chromium}
;(async()=>{
 const b=await chromium.launch({headless:true,channel:'chrome',args:['--enable-unsafe-swiftshader']})
 try{
  const page=await b.newPage({viewport:{width:1040,height:680}}),errors=[]
  page.on('pageerror',e=>errors.push(String(e)))
  page.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
  await page.route('**/game02/game.js',async r=>{
   const res=await r.fetch()
   await r.fulfill({response:res,body:await res.text()+`
    window.edgeTest=(position)=>{
     if(!position){
      while(current(s).id!=='lock'){
       press('KeyH')
       for(let i=0;i<500&&auto&&mode==='play';i++){now+=.08;travel(.08)}
       render(.016);advance(s);updateGoal()
      }
      press('KeyH')
      for(let i=0;i<500&&auto&&mode==='play';i++){now+=.08;travel(.08)}
     }else{
      const [x,z,yaw,pitch,floor='ground']=position
      Object.assign(p,{x,z,yaw,pitch,floor})
     }
     render(.016)
     return [mode,current(s).id,renderer.info.render.calls,renderer.info.render.triangles]
    }`})
  })
  await page.goto((process.env.HOUSE_SERVER||'http://127.0.0.1:8766')+'/game02/')
  await page.click('[data-id=start]');await page.click('[data-id=enter]')
  const views={lock:null,west:[.99,8.51,Math.PI*.5,-.15],east:[19.02,8.76,-Math.PI*.5,-.24],corner:[6.89,11.49,1.1,.055],gate:[10.01,16.26,Math.PI,.39],gable:[1.21,2.07,1.55,-.02,'attic']}
  for(const [name,position] of Object.entries(views)){
   const stats=await page.evaluate(p=>window.edgeTest(p),position)
   assert.equal(stats[0],'play');assert.equal(stats[1],'lock')
   await page.waitForTimeout(150)
   await page.screenshot({path:path.join(__dirname,'../reports/house-edge-'+name+'.jpg'),quality:88})
   console.log(name,stats)
  }
  assert.deepEqual(errors,[])
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
