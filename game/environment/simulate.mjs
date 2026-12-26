import assert from 'node:assert/strict'
import {fresh,current,advance} from '../progress.js'
import {spots} from '../house.js'
import {walk,dest,near,transfer,route} from '../route.js'
function play(speed){
 const state=fresh(),p=state.player
 let transfers=0
 for(let i=0;i<90;i++){
  const a=current(state)
  for(let j=0;j<4;j++){
   const d=dest(p,state,a.place)
   const [x,,z]=spots[d.key],l=route(p,state,x,z)
   assert(l&&!d.blocked,'No route '+a.id+' '+d.key+' '+JSON.stringify(p))
   let last
   for(let k=0;k<8000&&l.length;k++){
    last=[[p.x,p.z],l.slice(0,3)]
    walk(p,state,l,speed)
   }
   assert(near(p,state,d.key),'failed '+a.id+' '+d.key+' '+JSON.stringify([speed,p,last]))
   if(d.exit){transfer(p,d.exit);transfers++}else break
  }
  const out=advance(state)
  if(out==='choice'){state.index=0;state.reverse=true;state.choice=false}
  else if(out==='finish'){console.log({speed,steps:i+1,transfers});return}
 }
 assert.fail('incomplete route')
}
for(const speed of [.04,.016,.073,.123,.011,.31])play(speed)
