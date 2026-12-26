// Run with NODE_PATH pointing at playwright-core's parent directory.
// Only the browser response is instrumented. The game files stay unchanged.
const { chromium } = require('playwright-core')
const assert = require('node:assert/strict')
const url = process.env.GAME02_URL || 'http://127.0.0.1:8766/game02/'

async function run() {
  const browser = await chromium.launch({channel:'chrome', headless:true, args:['--enable-unsafe-swiftshader']})
  try {
    const page = await browser.newPage({viewport:{width:1040,height:680}})
    const errors = []
    page.on('pageerror', e=>errors.push(String(e)))
    page.on('console', m=>{ if (m.type()==='error') errors.push(m.text()) })
    await page.route('**/hunter.js', async route=>{
      const response = await route.fetch()
      const body = (await response.text()).replace('return {tick,clear,quiet,states,',
        'return {get watching(){return active},tick,clear,quiet,states,')
      await route.fulfill({response, body})
    })
    await page.route('**/game.js', async route=>{
      const response = await route.fetch()
      const body = (await response.text()).replace('if(document.hidden)return','if(window.testing || document.hidden)return')+`
        window.testing=true
        window.probe = async function(){
          const {actor} = await import('./actors.js')
          const rigs = await Promise.all(['08','10','13'].map(id=>actor(id,'ai')))
          let code='', poseT=0
          for(const rig of rigs){
            const act=rig.act
            rig.act=(a,t,...rest)=>{code=a.id; poseT=t; return act(a,t,...rest)}
          }
          const round=n=>Math.round(n*10000)/10000
          async function prepare(step, pos) {
            const state=fresh()
            for(let i=0;current(state)?.id!==step;i++){
              if(i>72)throw Error('No such checkpoint '+step)
              if(advance(state)==='choice')Object.assign(state,{choice:false,reverse:true,index:0})
            }
            Object.assign(state.player,pos)
            await boot(state)
            if(mode!=='play')throw Error(mode)
            enemy=hunters(scene,house,caught,()=>snapshot())
            code='';poseT=0
            now=noise=0
            enemy.tick(0,s,p,{easy:opt.easy})
            await Promise.resolve()
            if(!enemy.watching.length)throw Error('Missing actor at '+step)
          }
          function tick(n=1,dt=.1){
            for(let i=0;i<n&&mode==='play';i++){now+=dt;travel(dt)}
          }
          function read(){
            const a=enemy.watching[0]
            return {code,mode,t:round(now),x:round(a?.x),z:round(a?.z),phase:a?.phase,eye:round(a?.eye),pose:round(poseT)}
          }
          const click = id=>page.querySelector('[data-id="'+id+'"]').click()
          return {prepare,tick,read,click,press,render,get s(){return s},get p(){return p},get a(){return enemy.watching[0]},
            get opt(){return opt},get mirror(){return mirroring},get states(){return [...enemy.states]},
            checkDistance:k=>Math.hypot(enemy.watching[0].x-spots[k][0],enemy.watching[0].z-spots[k][2]),
            protect:n=>{for(let i=0;i<n;i++)enemy.tick(.1,s,p,{easy:opt.easy,protectedView:true})}}
        }`
      await route.fulfill({response,body})
    })
    await page.goto(url)
    const report = await page.evaluate(async ()=>{
      const test = window.test = await probe()
      const {prepare,tick,read,click,press,checkDistance,protect} = test
      const stats={easy:test.opt.easy}
      const lua={x:17.04,z:6.5,yaw:Math.PI,lit:true}
      await prepare('mirror',lua)
      tick(42)
      const away=read()
      test.p.yaw=0
      tick(20)
      const still=read()
      tick()
      const lunge=read()
      tick(40)
      stats.lua={away,still,lunge,catch:read()}
      stats.reach=[]
      for(const [turn,dt] of [[true,.1],[true,.02],[false,.02]]){
        await prepare('mirror',{...lua,yaw:turn?Math.PI:0})
        tick(turn?42:30)
        test.p.yaw=0
        while(read().mode==='play' && read().eye<2 && read().t<10)tick(1,dt)
        const start=read(), distance=Math.hypot(test.p.x-test.a.x,test.p.z-test.a.z)
        const shoulder=test.a.rig.b.r_sh.quaternion,rest=shoulder.clone()
        tick(1,dt)
        const first=read()
        tick(Math.round(2/dt),dt)
        stats.reach.push({dt,distance,start,first,last:read(),degrees:rest.angleTo(shoulder)*180/Math.PI})
      }
      await prepare('tape4',{x:17.7,z:8.8,yaw:Math.PI,lit:true})
      stats.porch={start:read()}
      tick(100)
      stats.porch.catch=read()
      const boss={x:10,z:10.4,crouch:true,lit:false}
      await prepare('out3',boss)
      tick(56)
      const heard=read()
      press('KeyF');tick()
      const first=read()
      tick(9)
      const one=read()
      tick()
      const knock=read()
      tick(10)
      const chase=read()
      tick()
      stats.detection={heard,first,one,knock,chase,next:read()}
      await prepare('out3',{x:10,z:9.1})
      press('KeyF');press('KeyF');tick(100)
      stats.retry={caught:read(),deaths:test.s.death}
      click('opt');click('ok');click('retry')
      const {death,matches,oil,rings,quiet}=test.s
      stats.retry.after={mode:read().mode,death,matches,oil,rings,quiet,x:test.p.x,z:test.p.z}
      await prepare('out3',{x:10,z:9.1})
      tick(41)
      protect(200)
      stats.protected=read()
      await prepare('out3',{x:10,z:9.1})
      tick(41)
      const before=test.s.incense
      press('KeyI');tick(100)
      stats.incense={before,after:test.s.incense,safe:test.s.safe,...read()}
      await prepare('out3',{x:10,z:10.4,lit:true})
      tick(51)
      Object.assign(test.p,{x:10,z:15,lit:false})
      tick(29)
      const losing=read()
      tick()
      const search=read(),visits=[]
      for(let i=0;i<205&&read().phase===4;i++){
        const a=test.a, checks=a.checks
        tick()
        if(a.checks>checks)visits.push({site:a.last[0],distance:checkDistance(a.last[0]),time:read().t})
      }
      const retreat=read()
      tick(20)
      stats.search={losing,search,visits,retreat,quiet:test.s.quiet}
      stats.taps=[]
      for (let delay=0;delay<15;delay++){
        await prepare('out3',boss)
        tick(35+delay)
        press('KeyF')
        const samples=[],cue=[]
        for(let k=0;k<150;k++){
          tick(1,.02)
          if(read().code==='08D'){
            samples.push(read().pose)
            if(test.a.taps>cue.length)cue.push(read().pose)
          }
          if(read().code==='08E')break
        }
        stats.taps.push({delay,first:samples[0],last:samples.at(-1),cue,peaks:[.39,.63].filter(n=>samples.some(t=>Math.abs(t-n)<.025)).length})
      }
      await prepare('secret',lua)
      press('KeyG');tick(65);test.render(.016)
      stats.mirror={enabled:test.mirror,...read()}
      return stats
    })
    console.log(JSON.stringify({report,errors},null,2))
    if(process.env.THREAT_SCREEN)console.log('IMAGE '+(await page.screenshot({type:'jpeg',quality:85})).toString('base64'))
    assert.deepEqual(errors,[])
    assert.equal(report.easy,false)
    assert.deepEqual(Object.values(report.lua).map(x=>x.code),['10H','10G','10I','10I'])
    assert.equal(report.lua.catch.mode,'death')
    assert.equal(report.lua.lunge.pose,0)
    assert.equal(report.lua.still.eye,2)
    assert.equal(report.lua.away.z,report.lua.still.z)
    assert.equal(report.lua.away.z,4.98)
    for(const {start,first,last,degrees} of report.reach){
      assert.equal(start.eye,2)
      assert.equal(start.code,'10G')
      assert.equal(first.code,'10I')
      assert.equal(first.pose,0)
      assert.equal(last.mode,'death')
      assert.ok(last.pose>=.74 && degrees>60)
    }
    assert.equal(report.porch.catch.mode,'death')
    assert.equal(report.mirror.enabled,true)
    assert.equal(report.mirror.eye,0)
    assert.equal(report.mirror.code,'10L')
    assert.equal(report.mirror.mode,'play')
    assert.deepEqual(Object.values(report.detection).map(x=>x.code),['08C','08C','08C','08D','08E','08E'])
    assert.equal(report.retry.caught.mode,'death')
    assert.equal(report.retry.after.death,1)
    assert.equal(report.retry.after.matches,3)
    assert.equal(report.retry.after.rings,3)
    assert.equal(report.retry.after.quiet,180)
    assert.equal(report.protected.code,'08I')
    assert.equal(report.protected.mode,'play')
    assert.equal(report.incense.before-report.incense.after,1)
    assert.equal(report.incense.mode,'play')
    const {losing,search,visits,retreat}=report.search
    assert.deepEqual([losing.code,search.code,retreat.code],['08E','08G','08H'])
    assert.ok(Math.abs(retreat.t-search.t-20)<.01)
    assert.equal(new Set(visits.map(v=>v.site)).size,2)
    assert.ok(visits.every(v=>v.distance<1.54))
    assert.ok(report.taps.every(s=>s.first===0&&s.peaks===2&&s.cue.length===2&&
      Math.abs(s.cue[0]-.39)<.021&&Math.abs(s.cue[1]-.63)<.021))
  } finally {
    await browser.close()
  }
}
run().catch(error=>{console.error(error);process.exitCode=1})
