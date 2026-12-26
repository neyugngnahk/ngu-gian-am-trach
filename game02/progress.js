import {chapters,endings,required} from './story.js'
export const steps=chapters.flatMap(c=>c.steps).concat(endings[2].steps)
export const find=id=>steps.find(s=>s.id===id)
export const current=s=>s.recover?find(s.recover):s.reverse?endings[2].steps[s.index]:chapters[s.chapter].steps[s.index]
export function fresh(){
 return {version:1,chapter:0,index:0,done:[],items:[],tapes:[],pages:[],missed:[],rings:0,reverse:false,choice:false,
  player:{x:9.58,z:17.68,yaw:.16,pitch:-.045,floor:'ground',crouch:false,hasLamp:false,lit:false},
  oil:0,matches:0,incense:1,herbs:1,sanity:100,dark:0,safe:0,quiet:0,supplies:[],seconds:0,attempts:0,death:0}
}
export function requirements(s,i){
 if(i===2)return [...required.filter(item=>!s.items.includes(item)),...[1,2,3,4,5].filter(t=>!s.tapes.includes(t)).map(t=>'Băng '+t)]
 if(i===3)return [1,2,3].filter(t=>!s.pages.includes(t)).map(t=>'Trang sổ '+t)
 return []
}
export function advance(s,skip=false){
 const a=current(s)
 if(skip&&!a.optional)throw Error(a.id)
 if(skip)s.missed.push(a.id)
 else{
  s.missed=s.missed.filter(id=>id!==a.id)
  s.done.push(a.id)
  s.items.push(...a.items)
  if(a.tape)s.tapes.push(a.tape)
  if(a.page)s.pages.push(a.page)
  if(a.id==='lantern'){s.player.hasLamp=true;s.matches=5}
  if(a.id==='fuel'){s.player.lit=true;s.oil=60;s.matches--}
  if(a.ring)s.rings=a.ring
  if(a.extinguish)s.rings=a.extinguish-1
 }
 if(s.recover){s.recover=null;return}
 if(a.id==='choice'){s.choice=true;return 'choice'}
 if(a.id==='dawn')return 'finish'
 if(!s.reverse&&s.index+1===chapters[s.chapter].steps.length){s.chapter++;s.index=0;return 'chapter'}
 s.index++
}
export function environment(s,dt,lit){
 s.seconds+=dt;s.safe=Math.max(0,s.safe-dt);s.quiet=Math.max(0,s.quiet-dt)
 if(s.player.lit){s.oil=Math.max(0,s.oil-dt/6);if(!s.oil)s.player.lit=false}
 if(s.player.lit||lit){
  s.dark=0
  if(s.sanity<70)s.sanity=Math.min(70,s.sanity+dt)
 }else if((s.dark+=dt)>20)s.sanity=Math.max(0,s.sanity-dt)
}
