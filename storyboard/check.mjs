// Run with Node 22+ from any directory. No external packages.
import assert from 'node:assert/strict'
import {readFileSync,existsSync} from 'node:fs'
import {minh} from './minh.js'
import {propSVG} from './props.js'
import {detect} from './guards.js'
const file=p=>new URL(p,import.meta.url)
const json=k=>JSON.parse(readFileSync(file(k+'.json'),'utf8'))
const all=[...minh,...json('cast'),...json('threats')]
const ids=new Set(all.map(a=>a.id)),people=new Set(all.map(a=>a.id.slice(0,2)))
assert.equal(ids.size,all.length)
assert.equal(people.size,17)
let edges=0
for(const a of all){
 for(const k of ['id','ch','name','place','mode','camera','duration','motion','prop','cue','fx','enter','src','note'])assert.ok(a[k],a.id+' '+k)
 assert.ok(+a.duration>0)
 assert.equal(a.beats.length,4)
 for(const b of a.beats)assert.ok(b.trim())
 for(const [id,test] of a.next){assert.ok(ids.has(id)&&test.trim(),a.id+' → '+id);edges++}
 for(const t of [0,.3,.65,1]){
  const svg=propSVG(a,t)
  assert.ok(svg.startsWith('<svg')&&!/NaN|undefined|Infinity/.test(svg),a.id)
 }
}
const order=json('order'),cut=order.flatMap(o=>o.ids)
assert.equal(order.filter(o=>o.ch==='K').length,4)
for(const id of cut)assert.ok(ids.has(id),id)
for(const [a,b] of [['04C','02C'],['01VB','04D'],['04E','09D'],['12F','01V'],['01V','12H'],['04H','02D'],['01ZD','01ZE'],['01ZE','01ZF']])assert.ok(cut.indexOf(a)>=0&&cut.indexOf(a)<cut.indexOf(b))
const rigs=json('rig'),prompts=json('prompts')
assert.equal(Object.keys(rigs).length,14)
for(const [id,r] of Object.entries(rigs)){
 assert.ok(prompts[id].includes('Negative prompt:'))
 assert.ok(existsSync(file('../exports/characters/'+r.file)))
 assert.ok(existsSync(file('../renders_characters/'+r.solo)))
}
for(const [k,event,d,s,protectedView,dest] of [
 ['10','eye',1,2,false,'10G'],['10','eye',1,2.1,false,'10I'],['10','eye',1,3,true,'10L'],
 ['10','mirror',1,3,false,'10L'],['14','deaf',1,2,false,'14A'],['14','sound',5,1,false,'14B'],
 ['13','run',8.1,3,false,'13D'],['13','eye',6,1,false,'13E'],['13','eye',6,1.1,false,'13F'],
 ['08','light',7,2,false,'08D'],['08','low',2.1,3,false,'08B'],['08','light',7,2,true,'08I']
]){
 assert.equal(detect(k,event,d,s,protectedView)[0],dest);assert.ok(ids.has(dest))
}
console.log({shots:all.length,beats:all.length*4,edges,sequence:cut.length,roles:people.size})
