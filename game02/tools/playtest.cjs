// Browser test. Only the isolated test page fast-forwards movement between actual interactions.
const {chromium}=require('playwright-core'),assert=require('node:assert/strict'),{join}=require('path')
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']})
 const errors=[]
 try{
 const p=await b.newPage({viewport:{width:1040,height:680}})
 p.setDefaultTimeout(24000)
 const evalUI=fn=>p.evaluate(fn)
 p.on('pageerror',e=>{errors.push(String(e));console.log(e)})
 p.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
 const snap=async name=>{await p.waitForTimeout(400);await p.screenshot({path:join(__dirname,'../reports/'+name+'.jpg'),quality:88})}
 await p.route('**/game02/game.js',async r=>{
  const res=await r.fetch()
  await r.fulfill({response:res,body:await res.text()+`
  window.testState=()=>({mode,s,step:current(s),auto:!!auto})
  window.moveToPoint=()=>{
   press('KeyH')
   for(let i=0;i<500&&auto&&mode==='play';i++){now+=.08;travel(.08)}
   render(.016);return [context()?.title,current(s).title,mode,s.player,s.chapter]
  }
  `})
 })
 await p.goto('http://127.0.0.1:8766/game02/')
 const click=async key=>p.evaluate(k=>{
  const btn=document.querySelector('#page [data-id="'+k+'"]')
  if(!btn||btn.disabled)throw Error('Missing '+k+' '+document.querySelector('#page').innerText)
  btn.click()
 },key)
 await p.click('[data-id=settings]')
 await p.check('[data-opt=easy]');await click('ok')
 await p.click('[data-id=start]');await p.waitForSelector('[data-id=enter]');await click('enter')
 let moved=0,changes=0,puzzles=0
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
  console.log(i,a.id)
  for(let t=0;t<3;t++){
   const data=await evalUI(()=>moveToPoint())
   assert(data[0]&&data[2]==='play',JSON.stringify(data))
   if(['fuel','lock','ink','offer','dawn'].includes(a.id))await snap('walk-'+a.id)
   if(a.id==='secret'&&data[0]===data[1]){
    await p.keyboard.press('g');await snap('mirror');await p.keyboard.press('g')
   }
   await p.keyboard.press('e')
   if((await evalUI(()=>testState().mode))!=='play')break
   changes++
  }
  moved++
  if(a.puzzle){
   puzzles++
   await click('hint')
   if(a.id==='lock'){
    for(const val of a.puzzle.answer)await click(0)
    await click('submit')
    assert(await p.locator('#wrong').innerText())
    await snap('puzzle')
   }
   for(const val of a.puzzle.answer)await click(a.puzzle.options.indexOf(val))
   await click('submit')
  }
  assert.equal(await evalUI(()=>testState().mode),'inspect')
  if(['ring1','slit','birthmark','khai','man','knock','pulse','ring4','out4'].includes(a.id)){
   await p.waitForTimeout(a.ring||a.extinguish?3100:1250);await snap('scene-'+a.id)
  }
  await click('ok')
  if(a.tape){assert.equal(await evalUI(()=>testState().mode),'tape');await click('back')}
  if(a.id==='bamboo'){
    await p.reload();await p.click('[data-id=load]');await p.waitForSelector('#hud')
    assert.equal(await evalUI(()=>testState().step.id),'almanac')
  }
 }
 await snap('ending')
 const result=await evalUI(()=>({mode:testState().mode,wins:JSON.parse(localStorage.getItem('ngat2.wins')),steps:testState().s.done.length}))
 console.log(JSON.stringify({result,moved,changes,puzzles,errors}))
 assert.equal(result.mode,'end');assert.equal(result.wins.length,4);assert.equal(result.steps,72);assert.equal(errors.length,0)
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
