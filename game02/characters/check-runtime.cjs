// Run against a local development server serving the repo. Requires playwright-core + Chrome.
const path=require('node:path')
const {chromium}=require(require.resolve('playwright-core',{paths:[__dirname,path.resolve(__dirname,'../../../research')]}))
const target=process.argv[2]||'http://127.0.0.1:8766/'
;(async()=>{
  const browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']})
  try{
    const page=await browser.newPage()
    const url=new URL('/game02/check-characters.html',target).href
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
        const channels={Blink:[],Speak:[],Draft:[],Lag:[]}
        for(const mesh of rig.parts){
          for(const [name,slot] of Object.entries(mesh.morphTargetDictionary||{})){
            if(name in channels)channels[name].push(()=>mesh.morphTargetInfluences[slot])
          }
        }
        for(const [key,tracks] of Object.entries(channels)){
          if(tracks.length!==entry.targets[key])throw Error(entry.id+' mismatched '+key)
        }
        if(channels.Blink.length<8||channels.Speak.length<4)throw Error(entry.id+' missing facial targets')
        if(['01','08','10'].includes(entry.id)&&!(channels.Lag.length&&channels.Draft.length))throw Error('Missing cloth or hair '+entry.id)
        const read=()=>Object.values(channels).flat().map(get=>get())
        if(entry.id==='10'){
          rig.act(actions['10H'],.56)
          if(!channels.Blink.every(get=>get()>.98))throw Error('10H missed blink')
          for(const key of ['10L','10G']){
            rig.act(actions[key],.56)
            if(read().some(v=>v!==0))throw Error(key+' moved during stillness')
          }
        }
        let drift=0,minimum=100,maximum=-100,samples=0
        for(const act of steps){
          for(const t of [0,.333,.667,1]){
            rig.act(act,t);rig.root.updateMatrixWorld(true)
            const snapshot=bones.map(b=>b.getWorldPosition(new T.Vector3()))
            const first=read()
            rig.act(act,t);rig.root.updateMatrixWorld(true)
            if(read().some((x,i)=>!Number.isFinite(x)||Math.abs(x)>1.001||Math.abs(first[i]-x)>.00001))
              throw Error(act.id+' unstable deformation')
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

