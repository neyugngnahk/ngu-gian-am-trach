// Browser test. Only the isolated test page fast-forwards movement between actual interactions.
const {chromium}=require('playwright-core'),assert=require('node:assert/strict'),{join}=require('path')
const {writeFileSync,readFileSync,readdirSync}=require('node:fs')
const {createHash}=require('node:crypto')
const report={difficulty:'easy',easyConfirmed:false,passed:false,moved:0,changes:0,puzzles:0,errors:[]}
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']})
 const errors=report.errors
 try{
 const p=await b.newPage({viewport:{width:1040,height:680}})
 const wanted=new Map()
 for(const dir of ['environment','textures']){
  const base=join(__dirname,'override',dir)
  for(const name of readdirSync(base).filter(n=>/\.(png|js)$/.test(n)))wanted.set('/game02/'+dir+'/'+name,join(base,name))
 }
 for(const rel of ['exports/NguGianAmTrach_FullHouse.glb','.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_02_FPS_GianGiua_CotTran.jpg'])wanted.set('/'+rel,join(__dirname,'..',rel))
 const pending=[]
 report.sources={}
 p.on('response',r=>{
  const key=new URL(r.url()).pathname
  if(!wanted.has(key)||report.sources[key])return
  pending.push(r.body().then(body=>{
   assert(r.ok()&&body.equals(readFileSync(wanted.get(key))),key)
   report.sources[key]=createHash('sha256').update(body).digest('hex')
  }).catch(e=>errors.push(String(e))))
 })
 p.setDefaultTimeout(24000)
 const evalUI=fn=>p.evaluate(fn)
 p.on('pageerror',e=>{errors.push(String(e));console.log(e)})
 p.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
 await p.route('**/game02/game.js',async r=>{
  const res=await r.fetch()
  await r.fulfill({response:res,body:await res.text()+`
  window.testEasy=()=>opt.easy
  // Isolated test page only. The game renders both states with its real lamp, HUD and hand.
  let savedPose=null
  window.inspectPost=lit=>{
   if(lit===null){Object.assign(p,savedPose);render(.016);return}
   if(!savedPose)savedPose={x:p.x,z:p.z,yaw:p.yaw,pitch:p.pitch,lit:p.lit,crouch:p.crouch}
   if(!p.hasLamp||p.floor!=='ground'||mode!=='play')throw Error('Missing FPS lamp or viewpoint')
   Object.assign(p,{x:9.18,z:6.03,yaw:-Math.atan2(.61,3.03),pitch:-.083,crouch:false,lit})
   render(.016)
   return {lamp:p.lit,rings:s.rings,chapter:s.chapter,xyz:camera.position.toArray(),fov:camera.fov}
  }
  window.testState=()=>({mode,s,step:current(s),auto:!!auto})
  window.moveToPoint=()=>{
   press('KeyH')
   for(let i=0;i<500&&auto&&mode==='play';i++){now+=.08;travel(.08)}
   render(.016);return [context()?.title,current(s).title,mode,s.player,s.chapter]
  }
  `})
 })
 await p.goto('http://127.0.0.1:8774/game02/')
 const click=async key=>p.evaluate(k=>{
  const btn=document.querySelector('#page [data-id="'+k+'"]')
  if(!btn||btn.disabled)throw Error('Missing '+k+' '+document.querySelector('#page').innerText)
  btn.click()
 },key)
 await p.click('[data-id=settings]')
 await p.check('[data-opt=easy]');await click('ok')
 await p.click('[data-id=start]');await p.waitForSelector('[data-id=enter]');await click('enter')
 await p.waitForFunction(()=>window.testState?.().mode==='play')
 report.easyConfirmed=await evalUI(()=>window.testEasy())
 assert.equal(report.easyConfirmed,true)
 await p.waitForTimeout(400)
 await Promise.all(pending)
 for(const key of wanted.keys())assert(report.sources[key],'Unverified asset '+key)
 await p.screenshot({path:join(__dirname,'qa','in-game.jpg'),quality:90})
 for(let i=0;i<72;i++){
  const {step,mode}=await evalUI(()=>testState())
  if(mode==='intro')await click('enter')
  if(mode==='choice'){
   for(const j of [0,1,3]){
    await click(j);await click('yes')
    assert.equal((await evalUI(()=>testState())).mode,'end')
    await p.reload();await p.click('[data-id=load]');await p.waitForSelector('#page [data-id="2"]')
   }
   await click(2)
  }
  const a=await evalUI(()=>testState().step)
  if(a.id==='family'){
   report.fps=[]
   for(const lit of [false,true]){
    const pose=await p.evaluate(l=>inspectPost(l),lit)
    assert.equal(pose.lamp,lit)
    const file='shrine-'+(lit?'on':'off')+'.jpg'
    const frame=await p.screenshot({path:join(__dirname,'qa',file),quality:94})
    report.fps.push({...pose,file,sha256:createHash('sha256').update(frame).digest('hex')})
   }
   await evalUI(()=>inspectPost(null))
  }
  console.log(i,a.id)
  for(let t=0;t<3;t++){
   const data=await evalUI(()=>moveToPoint())
   assert(data[0]&&data[2]==='play',JSON.stringify(data))
   if(['fuel','lock','ink','offer','dawn'].includes(a.id))await p.waitForTimeout(400)
   if(a.id==='secret'&&data[0]===data[1]){
    await p.keyboard.press('g');await p.waitForTimeout(400);await p.keyboard.press('g')
   }
   await p.keyboard.press('e')
   if((await evalUI(()=>testState().mode))!=='play')break
   report.changes++
  }
  report.moved++
  if(a.puzzle){
   report.puzzles++
   await click('hint')
   if(a.id==='lock'){
    for(const val of a.puzzle.answer)await click(0)
    await click('submit')
    assert(await p.locator('#wrong').innerText())
    await p.waitForTimeout(400)
   }
   for(const val of a.puzzle.answer)await click(a.puzzle.options.indexOf(val))
   await click('submit')
  }
  assert.equal(await evalUI(()=>testState().mode),'inspect')
  if(['ring1','slit','birthmark','khai','man','knock','pulse','ring4','out4'].includes(a.id)){
   await p.waitForTimeout(a.ring||a.extinguish?3100:1250);await p.waitForTimeout(400)
  }
  await click('ok')
  if(a.tape){assert.equal(await evalUI(()=>testState().mode),'tape');await click('back')}
  if(a.id==='bamboo'){
    await p.reload();await p.click('[data-id=load]');await p.waitForSelector('#hud')
    assert.equal(await evalUI(()=>testState().step.id),'almanac')
  }
 }
 await p.waitForTimeout(400)
 const result=await evalUI(()=>({mode:testState().mode,wins:JSON.parse(localStorage.getItem('ngat2.wins')),steps:testState().s.done.length}))
 report.result=result
 assert.equal(report.moved,72)
 assert.equal(report.fps.length,2)
 assert.equal(new Set(result.wins).size,4)
 assert.equal(result.mode,'end');assert.equal(result.wins.length,4);assert.equal(result.steps,72);assert.equal(errors.length,0)
 report.passed=true
 }finally{await b.close()}
})().catch(e=>{
 report.passed=false
 report.failure=String(e.stack||e)
 console.error(e)
 process.exitCode=1
}).finally(()=>{
 const json=JSON.stringify(report,null,2)
 writeFileSync(join(__dirname,'playtest.json'),json+'\n')
 console.log(json)
})
