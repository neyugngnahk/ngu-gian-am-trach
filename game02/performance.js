// Secondary motion uses the same time domain as the pose. Scrubbing does not add drift.
const pi=Math.PI,sin=Math.sin,cos=Math.cos
const ramp=x=>(x=Math.min(1,Math.max(x,0)),x*x*(3-2*x))
export function performanceFor(id,parts){
 const keys=parts.flatMap(o=>Object.entries(o.morphTargetDictionary||{}).map(([name,i])=>[name,o.morphTargetInfluences,i]))
 const seed=Number(id)*.63
 return (a,t,b)=>{
  const still=['10G','10L'].includes(a.id),walk=['walk','run','limp'].includes(a.motion)
  const phase=2*pi*t,frequency=(a.motion==='run'?3:2)*phase,beat=sin(pi*t)**2
  const pivot=sin(phase-.55)*beat
  if(b&&!still){
   if(walk&&id!=='10'){
    const stride=a.motion==='run'?1.22:1
    b.pelvis.position.x+=.027*cos(frequency)*stride
    b.waist.rotation.z-=.041*cos(frequency)*stride
    b.neck_base.rotation.z+=.024*cos(frequency-.42)
    b.neck_base.rotation.x-=.021*cos(2*frequency-.54)
    for(const [side,sign] of [['l_',1],['r_',-1]]){
     const swing=.38*Math.max(0,-sign*cos(frequency))**2*stride
     b[side+'hip'].rotation.x-=swing*.56
     b[side+'knee'].rotation.x+=swing
     b[side+'ankle'].rotation.x-=swing*.44
     if(!['03','05','11','10'].includes(id))b[side+'elbow'].rotation.x-=.051*(1+sign*sin(frequency-.8))
    }
   }else if(id==='08'&&a.id==='08D'){
    // Two short nail strikes following the shoulder.
    const hit=[.39,.63].reduce((s,c)=>s+Math.exp(-((t-c)**2)/.0009),0)
    b.r_wrist.rotation.x+=.28*hit-.12*beat
    b.neck_base.rotation.y+=.11*pivot
   }else if(['listen','look','turn','raise','offer','reach','pull','hold','weep','cough','mirror'].includes(a.motion)){
    b.neck_base.rotation.y+=.083*sin(phase+.52)*beat
    b.waist.rotation.z+=.019*pivot
    if(!['03','05','11'].includes(id))b.r_wrist.rotation.x+=.059*pivot
   }
  }
  const duration=Math.max(1,a.duration||3),blip=(t-cursor(id,a))*duration
  const blink=id==='08'||(id==='10'&&a.id!=='10H')?0:ramp((blip+.08)/.071)*(1-ramp((blip-.012)/.107))
  const voice=/weep|cough|lunge|speak|listen|run|tap|bow/.test(a.motion)||a.id==='08D'
  const values={
   Blink:blink,Speak:voice?beat*(.51+.27*sin(phase*4-.3)+.14*sin(phase*7)):.075*beat,
   Lag:.27*sin(phase+seed-.83)+.15*sin(2*phase+seed-.43)+(walk?.35*sin(frequency-.94):.28*pivot),
   Draft:.31*sin(phase+seed)+.11*sin(2*phase+seed-.6)+(walk?.48*cos(frequency-.74):.16*pivot)
  }
  for(const [name,array,i] of keys)array[i]=still?0:(values[name]||0)
 }
}
function cursor(id,a){return a.id==='10H'?.56:.21+((+id*17)%37)/72}
