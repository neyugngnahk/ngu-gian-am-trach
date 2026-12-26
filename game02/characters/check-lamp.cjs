const path=require('node:path')
const {chromium}=require(require.resolve('playwright-core',{paths:[__dirname,path.resolve(__dirname,'../../../research')]}))
const target=process.argv[2]||'http://127.0.0.1:8766/'
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']})
 try{
 const page=await browser.newPage({viewport:{width:1280,height:720}})
 page.on('pageerror',console.error)
 const url=new URL('/game02/check-lamp.html',target).href
 await page.route(url,route=>route.fulfill({contentType:'text/html',body:'<!doctype html><style>body{margin:0}</style><title>Lighting test</title>'}))
 await page.goto(url)
 await page.evaluate(async()=>{
 const T=await import('./three.js'),{handLamp}=await import('./actors.js')
 const scene=new T.Scene(),camera=new T.PerspectiveCamera(68,16/9,.01,100)
 const renderer=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true})
 renderer.setClearColor(0x263344);renderer.toneMapping=T.ACESFilmicToneMapping
 document.body.append(renderer.domElement)
 scene.add(new T.HemisphereLight(0xabcdef,0x776655,1.7),camera)
 const update=await handLamp(camera)
 window.lampTest=(width,height,fov,lit)=>{
    camera.aspect=width/height
    camera.fov=fov;camera.updateProjectionMatrix()
    renderer.setSize(width,height)
    update({hasLamp:true,lit},1.5,2,0)
    renderer.render(scene,camera)
    const globe=camera.getObjectByName('NhatMinh_LanternGlobe')
    const box=new T.Box3().setFromObject(globe)
    const c=box.getCenter(new T.Vector3()).project(camera)
    const power=globe.material.emissiveIntensity
    if(lit!==(power>0)||c.x<-.90||c.x>-.34||c.y<-.95||c.y>-.32)throw Error('Invalid lamp state/position '+JSON.stringify({power,c}))
    return [width,height,fov,lit,c.x,c.y,power]
 }
 })
 for(const spec of [[1280,720,68,true],[360,800,74,true],[1280,720,68,false],[1000,680,52,false],[1720,720,80,true]]){
   const [width,height,angle,lit]=spec
   await page.setViewportSize({width,height})
   console.log(await page.evaluate(args=>window.lampTest(...args),spec))
   if(process.env.NG_SCREENSHOT)await page.screenshot({path:path.resolve(__dirname,'lamp-'+width+'-'+lit+'.jpg'),quality:92})
 }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

