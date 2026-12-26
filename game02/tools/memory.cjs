const {chromium}=require('playwright-core'),{join}=require('path')
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']})
 try{
  const p=await b.newPage({viewport:{width:1200,height:660}})
  p.on('pageerror',console.error)
  await p.goto('http://127.0.0.1:8766/game02/')
  await p.waitForSelector('[data-id="start"]')
  await p.evaluate(async()=>{
   const {film,ready,paintFilm}=await import('./actors.js')
   await ready
   document.body.innerHTML='<div style="display:flex;flex-wrap:wrap" id="sheet"></div><div class="scene" style="width:400px;height:330px;position:fixed;top:1200px"></div><div id="shotline"></div>'
   for(const [step,id] of [['slit','11D'],['knock','07D'],['pulse','12C'],['ring1','01T'],['khai','02E'],['birthmark','09D']]){
    film({id:step,shots:[id],ring:step==='ring1'?1:0})
    let c
    for(let n=0;n<200&&!c;n++){await new Promise(r=>setTimeout(r,40));c=document.querySelector('.scene canvas')}
    if(!c)throw Error(id)
    paintFilm(performance.now()+({ring1:3300,khai:3900,birthmark:3200}[step]||1780))
    const img=document.createElement('img');img.src=c.toDataURL()
    document.querySelector('#sheet').appendChild(img)
   }
  })
  await p.waitForTimeout(300)
  await p.screenshot({path:join(__dirname,'../reports/close-ups.jpg'),quality:94})
 }finally{await b.close()}
})()
