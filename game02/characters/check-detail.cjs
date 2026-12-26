const path=require('node:path')
const {chromium}=require(require.resolve('playwright-core',{paths:[__dirname,path.resolve(__dirname,'../../../research')]}))
;(async()=>{
const browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']})
try{
 const page=await browser.newPage({viewport:{width:560,height:550}})
 page.on('pageerror',console.error)
 const url='http://127.0.0.1:8766/game02/character-samples.html'
 await page.route(url,route=>route.fulfill({contentType:'text/html',body:'<!doctype html><html lang="vi"><meta charset="utf-8"><link rel="stylesheet" href="game.css"><style>body{margin:0;background:#191f1e}.scene{width:560px;height:550px;background:none}#shotline{position:absolute;bottom:15px;color:#dfcc98;font:16px Text,Arial,sans-serif;left:0;width:100%;text-align:center}</style><div class="scene"></div><div id="shotline"></div>'}))
 await page.goto(url)
 await page.evaluate(async()=>{window.mod=await import('./actors.js');await mod.ready})
 for(const id of ['02E','09D']){
  await page.evaluate(async id=>{await mod.actor(id.slice(0,2));mod.film({id:'test',shots:[id]})},id)
  await page.waitForTimeout(80)
  await page.evaluate(id=>{mod.paintFilm(performance.now()+mod.actions[id].duration*760)},id)
  await page.evaluate(()=>document.fonts.ready);await page.waitForTimeout(100)
  await page.screenshot({path:'game02/reports/check-'+id+'.jpg',quality:94})
 }
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
