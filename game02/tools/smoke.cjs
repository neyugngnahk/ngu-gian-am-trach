const {chromium}=require('playwright-core')
const {join}=require('path')
;(async()=>{
const browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']})
try{
 const p=await browser.newPage({viewport:{width:1360,height:820}})
 p.setDefaultTimeout(15000)
 const errors=[]
 p.on('pageerror',e=>{errors.push(e.message);console.error(e)})
 p.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
 p.on('console',m=>{if(['error','warning'].includes(m.type()))console.log(m.text().slice(0,190))})
 const shot=async name=>{await p.waitForTimeout(650);await p.screenshot({path:join(__dirname,'../reports/'+name+'.jpg'),quality:92})}
 await p.goto('http://127.0.0.1:8766/game02/')
 await p.waitForSelector('[data-id=start]')
 await shot('menu')
 await p.click('[data-id=start]');await p.waitForSelector('[data-id=enter]')
 await shot('intro');await p.click('[data-id=enter]');await shot('play')
 await p.keyboard.press('m');await shot('map');await p.keyboard.press('m')
 await p.keyboard.press('h')
 await p.waitForFunction(()=>document.querySelector('#action').textContent.startsWith('E'),null,{timeout:40000})
 await p.keyboard.press('e');await shot('letter')
 await p.click('[data-id=ok]');await shot('well')
 if(errors.length)throw Error([...new Set(errors)].join(' / '))
 console.log('PASS')
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
