const {chromium}=require('playwright-core')
const path=require('node:path')
const assert=require('node:assert/strict')
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']})
 try{
  const page=await browser.newPage({viewport:{width:1440,height:1000}})
  const errors=[]
  page.on('pageerror',e=>errors.push(String(e)))
  page.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,300))})
  await page.goto(process.argv[2]||'http://127.0.0.1:8766/game02/')
  const click=id=>page.locator('[data-id="'+id+'"]').click()
  await click('archive');await click('gallery')
  const shot=async(id,cam)=>{
   await page.selectOption('#cast-id',id)
   await page.selectOption('#cast-cam',cam)
   await page.waitForSelector('#cast-model canvas',{timeout:30000})
   await page.waitForTimeout(570)
   await page.locator('#cast-view').screenshot({path:path.resolve(__dirname,'../reports/cast-'+id+'-'+cam+'.jpg'),quality:94})
   console.log(id,cam,errors)
  }
  for(const id of ['01','08','10'])for(const cam of ['full','face'])await shot(id,cam)
  for(const clip of ['Gesture','Walk']){await page.selectOption('#cast-clip',clip);await page.waitForSelector('#cast-model canvas');await page.waitForTimeout(330)}
  await page.setViewportSize({width:375,height:780})
  await page.selectOption('#cast-id','01');await page.selectOption('#cast-cam','full');await page.waitForSelector('#cast-model canvas');await page.waitForTimeout(400)
  await page.locator('#page').screenshot({path:path.resolve(__dirname,'../reports/cast-mobile.jpg')})
  assert(await page.evaluate(()=>document.querySelector('#page').scrollWidth<=document.querySelector('#page').clientWidth))
  await page.keyboard.press('Escape')
  await page.waitForSelector('[data-id="gallery"]')
  assert.deepEqual([...new Set(errors)],[])
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

