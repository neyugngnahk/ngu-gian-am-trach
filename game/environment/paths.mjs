import {spots,exits,move,canSee} from '../house.js'
import {route,walk,zone,near} from '../route.js'
import assert from 'node:assert/strict'
const starts={ground:[[9.58,17.68,0]],beam:[],loft:[],kitchen:[],tomb:[]}
const stages={9:2,21:2,28:4,36:4,43:5}
for(const [key,locations] of Object.entries(exits))for(const [floor,[x,z]]of Object.entries(locations)){
 starts[zone(floor,x)].push([x,z,stages[key]])
}
let count=0,fail=0
function visit(p,s,target,key){
 const path=route(p,s,...target)
 if(!path){console.warn('no path',key,p,target,s);fail++;return}
 // Mirror paths using raw movement to prove all routes are reversible.
 const origin=[p.x,p.z],go=[origin,...path].reverse().slice(1)
 walk(p,s,path,100)
 if(!near(p,s,key)){console.warn('not close',key,p,target,s);fail++}
 for(const [x,z] of go){
  const [u,v]=move(p.x,p.z,x-p.x,z-p.z,p.floor,s.rings,s.chapter)
  if(Math.hypot(x-u,z-v)>.0001){console.error('reverse failed',key,p,[x,z],[u,v],origin);fail++;return}
  p.x=u;p.z=v
 }
 count++
}
for(const [key,[x,y,z,floor]] of Object.entries(spots)){
 const area=zone(floor,x),stage=({kitchen:2,loft:2,beam:4,tomb:5})[area]??(key==='west'?0:key==='center'?5:z>=9?0:x<3.8?1:x<7.8?3:x<12.2?5:x<16.2?4:2)
 for(const [a,b,min] of starts[area]){
  const chapter=Math.max(stage,min),rings=area==='beam'?4:Math.max(chapter-1,0)
  visit({x:a,z:b,floor},{chapter,rings},[x,z],key)
 }
}
for(const [x,chapter] of [[1.9,1],[5.8,3],[10,5],[14.2,4],[18.1,2]]){
 const [u,z]=move(x,8.5,0,-1.55,'ground',Math.max(0,chapter-2),chapter-1)
 assert(z>7.5)
 assert(!canSee(x,8.5,x,6.5,'ground',Math.max(0,chapter-2),chapter-1))
 assert(move(x,8.5,0,-1.55,'ground',chapter-1,chapter)[1]<7.5)
}
console.log({spots:Object.keys(spots).length,walks:count,blocked:fail})
assert(!fail)
