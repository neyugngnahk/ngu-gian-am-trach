const path=require('node:path'),fs=require('node:fs'),{createHash}=require('node:crypto')
const origin='http://127.0.0.1:8774/game02/'
const out=path.join(__dirname,'shots')
const digest=b=>createHash('sha256').update(b).digest('hex')
function playwright(){
 for(const mod of ['playwright-core','../../../research/node_modules/playwright-core',path.join(process.env.LOCALAPPDATA||'','npm-cache/_npx/381cec31605a419a/node_modules/playwright-core')]){
  try{return require(mod).chromium}catch{}
 }
 throw Error('Set NODE_PATH to a directory containing playwright-core')
}
const chromium=playwright()
const samples=[
 ['exterior',-5.16,7.866,25.078,0,0,0,40.22,0],
 ['shrine',9.18,1.65,6.03,9.79,1.39,3,64,5],
 ['yard',9.58,1.47,17.68,9.58,1.53,12,66,0],
 ['well',5.7,1.47,16,3.2,.8,14,63,0],
 ['detail',10.86,1.65,4.44,10.12,1.54,3.2,60,5],
 ['lateral',9.78,1.65,6.03,10.39,1.39,3,64,5]
]

;(async()=>{
 const check=process.argv.includes('--check')
 if(!check)await fetch(origin+'house.js').then(r=>{if(!r.ok)throw Error(r.status);return r.text()})
 const b=await chromium.launch({headless:true,channel:'chrome',args:['--enable-unsafe-swiftshader']})
 try{
 const p=await b.newPage({viewport:{width:1344,height:756},deviceScaleFactor:1})
 if(check){
  console.log(await p.evaluate(()=>!!document.createElement('canvas').getContext('webgl2'))?'WebGL2 OK':(()=>{throw Error('WebGL2 unavailable')})())
  return
 }
 const errors=[],loads=[],urls=[]
 p.on('pageerror',e=>errors.push(e.message))
 p.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
 p.on('requestfailed',r=>errors.push(r.url()))
 p.on('response',r=>{
  const url=r.url()
  if(!r.ok())errors.push(r.status()+' '+url)
  if(!url.startsWith(origin))return
  const rel=decodeURIComponent(new URL(url).pathname.slice('/game02/'.length))
  if(!/\.(png|jpe?g|webp|avif|ktx2)$/i.test(rel))return
  const file=path.join(__dirname,'../override',rel)
  if(!fs.existsSync(file))return
  urls.push(url)
  loads.push(r.body().then(buf=>{
   if(!buf.length||!buf.equals(fs.readFileSync(file)))throw Error(url)
   const old=path.join(__dirname,'../../game02',rel)
   return {url,status:r.status(),bytes:buf.length,sha256:digest(buf),changed:!fs.existsSync(old)||!buf.equals(fs.readFileSync(old))}
  }).catch(e=>{errors.push(e.message)}))
 })
 await p.route('**/favicon.ico',r=>r.fulfill({status:204}))
 await p.goto(origin+'house.js')
 await p.evaluate(async dir=>{
   document.body.innerHTML='';document.body.style.margin='0'
   const T=await import('/'+dir+'/three.js'),h=await import('/'+dir+'/house.js')
   const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true})
   r.setSize(1344,756);document.body.appendChild(r.domElement)
   const cam=new T.PerspectiveCamera(66,16/9,.027,90),s=new T.Scene(),house=await h.createHouse(s,cam,r)
   const lantern=new T.PointLight(0xffad54,4.4,6.6,1.58)
   s.add(lantern)
   const drawn=new Set()
   window.ready=()=>{
    const seen=new Set()
    s.traverse(o=>{for(const m of [o.material].flat())for(const t of [m?.map,m?.normalMap])if(t?.image?.src?.includes('/textures/'))seen.add(t.image.src)})
    return seen.size>=4
   }
   const render=r.renderBufferDirect.bind(r)
   r.renderBufferDirect=(c,sc,g,m,...rest)=>{
    for(const t of Object.values(m))if(t?.isTexture&&t.image?.src)drawn.add(t.image.src)
    return render(c,sc,g,m,...rest)
   }
   window.shot=([name,x,y,z,tx,ty,tz,fov,chapter])=>{
    cam.position.set(x,y,z)
    cam.fov=fov;cam.updateProjectionMatrix()
    if(name==='exterior')cam.rotation.set(-.25018,-.735225,0,'YXZ')
    else cam.lookAt(tx,ty,tz)
    lantern.intensity=z>10?0:4.4
    lantern.position.set(-.28,-.48,-.2).applyQuaternion(cam.quaternion).add(cam.position)
    for(let i=0;i<(chapter===6?180:21);i++)house.update(.05,{x,z,floor:'ground'},{chapter,rings:chapter===5?4:0,done:chapter===6?['powder']:[]})
    drawn.clear();r.render(s,cam)
    return [r.info.render.calls,r.info.render.triangles,[...drawn]]
   }

 },'game02')
 await p.waitForFunction(()=>window.ready(),null,{timeout:15000})
 const frames={},images={}
 for(const sample of samples.filter(s=>['shrine','detail','exterior'].includes(s[0]))){
  const [name]=sample
  const [calls,triangles,maps]=await p.evaluate(a=>window.shot(a),sample)
  if(!triangles)throw Error('Empty '+name)
  frames[name]={sample,calls,triangles,maps:maps.filter(url=>urls.includes(url))}
  if(name!=='well')images[name]=await p.screenshot({type:'jpeg',quality:97})
 }
 const textures=await Promise.all(loads)
 if(errors.length)throw Error(errors.join('\n'))
 const changed=textures.filter(t=>t.changed)
 if(!changed.length)throw Error('No new override texture verified')
 for(const name in images){
  const frame=frames[name]
  frame.sha256=digest(images[name])
  frame.verified=frame.maps.filter(url=>changed.some(t=>t.url===url))
  console.log(name,frame.calls,frame.triangles,frame.verified)
  if(!frame.verified.length)throw Error('No verified texture on a drawn material: '+name)
 }
 fs.mkdirSync(out,{recursive:true})
 for(const name in images)fs.writeFileSync(path.join(out,name+'.jpg'),images[name])
 fs.writeFileSync(path.join(out,'loads.json'),JSON.stringify({origin,date:new Date(),textures,frames},null,2))
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

