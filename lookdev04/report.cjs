// Reproduce the offline comparison from the current run, refusing mixed build outputs.
const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path')
const {pathToFileURL}=require('node:url'),{createHash}=require('node:crypto')
const {chromium}=require('playwright-core')
const root=(...parts)=>path.join(__dirname,...parts)
const log=require('./qa/shots/loads.json'),run=require('./playtest.json'),measure=require('./qa/metrics.json')
function check(file,hash){
 const actual=createHash('sha256').update(fs.readFileSync(file)).digest('hex')
 assert.equal(actual,hash,'Unexpected file '+file)
}
assert.equal(log.date,measure.capture_date)
assert(run.passed&&run.easyConfirmed&&run.errors.length===0)
assert.equal(run.fps.length,2)
for(const pose of run.fps)check(root('qa',pose.file),pose.sha256)
assert.notEqual(run.fps[0].sha256,run.fps[1].sha256)
assert.equal(Object.keys(log.frames).length,8)
for(const [key,frame] of Object.entries(log.frames)){
 check(root('qa','shots',key+'.jpg'),frame.sha256)
 // The close-up of the well excludes the interior column from its frustum.
 const pairs=key==='well'?['plaster']:['plaster','seal']
 for(const name of pairs)for(const part of ['base','nr'])
  assert(frame.verified.some(u=>u.endsWith('/'+name+'-'+part+'.png')),key+' '+name+' '+part)
}
const loaded=[...Object.values(log.sources),...log.textures]
for(const {url,sha256} of loaded){
 const key=new URL(url).pathname
 assert.equal(run.sources[key],sha256,key)
 check(key.startsWith('/game02/')?root('override',key.slice(8)):root('..',key),sha256)
}
assert.equal(loaded.length,Object.keys(run.sources).length)
const data={frames:Object.keys(log.frames).length,regions:0,steps:run.result.steps,puzzles:run.puzzles,wins:new Set(run.result.wins).size,sources:loaded.length,errors:run.errors.length,views:{}}
for(const [name,v] of Object.entries(measure.views)){
 const inputs=['concept','03','04'].map(k=>v[k])
 for(const it of inputs)check(root('..',it.path),it.sha256)
 assert.equal(v['04'].sha256,log.frames[name].sha256)
 const rows={'Toàn khung':inputs.map(o=>o.full.median_y)}
 for(const region of Object.keys(v.boxes)){
  rows[region]=inputs.map(o=>o.regions[region].median_y)
  data.regions++
 }
 data.views[name]={paths:inputs.map(o=>o.path),rows}
}
fs.writeFileSync(root('evidence.js'),'const evidence='+JSON.stringify(data,null,2)+'\n')
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true})
 try{
  const errors=[]
  for(const width of [1480,390]){
   const p=await browser.newPage({viewport:{width,height:width===390?844:1030}})
   p.on('pageerror',e=>errors.push(e.message))
   p.on('requestfailed',r=>errors.push(r.url()))
   await p.goto(pathToFileURL(root('index.html')).href)
   await p.evaluate(()=>document.fonts.ready)
   assert.equal(await p.locator('main img').count(),15)
   assert(await p.evaluate(()=>[...document.querySelectorAll('main img')].every(i=>i.complete&&i.naturalWidth>0)))
   assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
   if(width>400){
    for(const [id,file] of Object.entries({proof:'preview0',others:'preview1',fps:'gameplay',measure:'numbers'}))
     await p.locator('#'+id).screenshot({path:root('qa',file+'.jpg'),type:'jpeg',quality:96})
   }
   for(const c of await p.locator('.rowTitle button').all()){
    await c.click()
    await p.locator('#old').click()
    await p.locator('#front').evaluate(e=>e.decode())
    assert.match(await p.locator('#front').getAttribute('src'),/lookdev03/)
    await p.locator('#concept').click()
    await p.locator('#front').evaluate(e=>e.decode())
    await p.locator('input').press('ArrowRight')
    assert.equal(await p.locator('input').inputValue(),'51')
    assert(await p.locator('dialog').evaluate(e=>e.scrollWidth<=e.clientWidth))
    await p.keyboard.press('Escape')
   }
   await p.locator('#hud .pic').last().click()
   await p.locator('#base').evaluate(e=>e.decode())
   assert.equal(await p.locator('input').isVisible(),false)
   await p.locator('#close').click()
   assert(!await p.locator('dialog').isVisible())
   await p.close()
   console.log('OK',width)
  }
  assert.deepEqual(errors,[])
  console.log('Sources',data.sources,'Regions',data.regions)
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
