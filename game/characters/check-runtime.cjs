// Run against a local development server serving the repo. Requires playwright-core + Chrome.
const path=require('node:path')
const {chromium}=require(require.resolve('playwright-core',{paths:[__dirname,path.resolve(__dirname,'../../../research')]}))
const target=process.argv[2]||'http://127.0.0.1:8765/'
;(async()=>{
  const browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']})
  try{
    const page=await browser.newPage()
    const url=new URL('/game/check-characters.html',target).href
    await page.route(url,route=>route.fulfill({contentType:'text/html',body:'<!doctype html><title>Character validation</title>'}))
    await page.goto(url)
    const result=await page.evaluate(async()=>{
      const {actor,actions,ready}=await import('./actors.js')
      const T=await import('./three.js')
      await ready
      const data=await fetch('characters/audit.json').then(r=>r.json())
      const rows=[]
      if(data.length!==14)throw Error('Expected fourteen actors')
      for(const entry of data){
        const rig=await actor(entry.id,'audit')
        const bones=Object.values(rig.b)
        if(bones.length!==15)throw Error(entry.file+' missing bone')
        if(rig.parts.length!==entry.meshes)throw Error(entry.file+' missing mesh')
        const steps=Object.values(actions).filter(a=>a.id.slice(0,2)===entry.id)
        let drift=0,minimum=100,maximum=-100,samples=0
        for(const act of steps){
          for(const t of [0,.333,.667,1]){
            rig.act(act,t);rig.root.updateMatrixWorld(true)
            const snapshot=bones.map(b=>b.getWorldPosition(new T.Vector3()))
            rig.act(act,t);rig.root.updateMatrixWorld(true)
            for(const [i,bone] of bones.entries()){
              const p=bone.getWorldPosition(new T.Vector3())
              if(!Number.isFinite(p.x+p.y+p.z))throw Error('Invalid transform at '+act.id)
              if(p.y<-.001)throw Error('Bone below floor at '+act.id+' '+bone.name)
              drift=Math.max(drift,snapshot[i].distanceTo(p))
              minimum=Math.min(minimum,p.y)
              maximum=Math.max(maximum,p.y)
            }
            samples++
          }
        }
        rows.push({id:entry.id,samples,drift_mm:+(drift*1000).toFixed(2),minY:+minimum.toFixed(3),maxY:+maximum.toFixed(3)})
      }
      return rows
    })
    console.table(result)
    if(result.some(r=>r.drift_mm>.1))throw Error('Identical input must produce identical poses')
    console.log('Deterministic samples',result.reduce((sum,r)=>sum+r.samples,0))
  } finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

