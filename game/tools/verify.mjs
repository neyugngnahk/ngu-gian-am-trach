import {fresh,current,advance,requirements} from '../progress.js'
import {chapters,endings,actionShots,enemyShots,proposals} from '../story.js'
import {spots} from '../house.js'
import {route,near,transfer,dest,walk} from '../route.js'
import {readFileSync} from 'node:fs'
import {strict as assert} from 'node:assert'
import {minh} from '../../storyboard/minh.js'
const get=name=>JSON.parse(readFileSync(new URL('../../storyboard/'+name+'.json',import.meta.url)))
const all=[...minh,...get('threats'),...get('cast')],ids=all.map(a=>a.id),order=get('order')
const main=order.flatMap(c=>c.ids),shots=new Set([...main,...Object.values(actionShots),...Object.values(enemyShots).flatMap(Object.values),...proposals.map(a=>a.id)])
assert.deepEqual([...shots].sort(),ids.sort())
for(const [i,c] of chapters.entries())assert.deepEqual(c.steps.flatMap(a=>a.shots),order[i].ids)
for(const [i,e] of endings.entries())assert.deepEqual(e.shots,order[i+6].ids)
for(const a of all)for(const [next,label] of a.next)assert(ids.includes(next)&&label)
for(const s of [...chapters.flatMap(c=>c.steps),...endings[2].steps])if(s.puzzle)assert(s.puzzle.answer.every(k=>s.puzzle.options.includes(k)),s.id)
let count=0,changes=0
function go(s){
 const a=current(s),p=s.player
 for(let i=0;i<3;i++){
  const destKey=dest(p,s,a.place),{key,exit,blocked}=destKey
  assert(!blocked,a.id)
  const [x,,z]=spots[key]
  const list=route(p,s,x,z)||route(p,s,x,z,1.74)
  assert(list,'Path '+key+' '+a.id+' '+JSON.stringify(p))
  walk(p,s,list,100);assert(near(p,s,key),a.id)
  if(!exit){count++;return}
  transfer(p,exit);changes++
 }
 throw Error(a.id)
}
let wins=[0,0,0,0]
for(let mask=0;mask<64;mask++){
 const s=fresh();let k=0
 while(!s.choice){
  const a=current(s)
  if(!mask)go(s)
  advance(s,!!(a.optional&&mask&(1<<k++)))
 }
 assert.equal(k,6)
 for(let j=0;j<4;j++){
  const allowed=!requirements(s,j).length
  assert.equal(allowed,j===2?!(mask&13):j===3?!(mask&50):true)
  wins[j]+=+allowed
 }
 if(!mask){
  s.choice=false;s.reverse=true;s.index=0
  while(true){go(s);if(advance(s)==='finish')break}
  assert.equal(s.rings,0)
 }
}
console.log({story:main.length,shots:ids.length,transitions:all.reduce((t,a)=>t+a.next.length,0),stepsWalked:count,floorChanges:changes,optionalSubsets:64,wins})
