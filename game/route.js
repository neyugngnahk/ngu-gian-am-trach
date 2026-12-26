import {spots,exits,move,canSee} from './house.js'
export const paths={'9':'cellarWest','21':'i','28':'d','36':'a','43':'cellarCenter'}
export const zone=(floor,x)=>floor==='ground'?'ground':floor==='attic'?(x>16.2?'loft':'beam'):(x<5?'kitchen':'tomb')
export function access(key,s){
 return ({'9':s.items.includes('Chìa Hầm Bếp'),'21':s.chapter>=2,'28':s.done.includes('rope'),'36':s.rings>=4||s.chapter===5,'43':s.done.includes('hatch')})[key]
}
export function dest(p,s,place){
 const [x,,z,f]=spots[place],from=zone(p.floor,p.x),to=zone(f,x)
 if(from===to)return {key:place}
 const k=Object.keys(paths).filter(key=>access(key,s)).filter(key=>{
   const [tx,,,floor]=spots[paths[key]]
   return zone(floor,tx)===(from==='ground'?to:from)
 }).sort((a,b)=>Math.abs(spots[a][0]-p.x)-Math.abs(spots[b][0]-p.x))[0]
 if(!k)return {key:place,blocked:true}
 return {key:from==='ground'?k:paths[k],exit:k}
}
export function transfer(p,key){
 const pair=exits[key],next=p.floor==='ground'?Object.keys(pair)[1]:'ground'
 ;[p.x,p.z]=pair[next];p.floor=next;p.pitch=0;p.yaw=next==='ground'?Math.PI:0
}
export function visible(p,s,x,z){
 const d=Math.hypot(p.x-x,p.z-z)
 const t=Math.max(0,1-.34/Math.max(d,.01))
 return canSee(p.x,p.z,p.x+(x-p.x)*t,p.z+(z-p.z)*t,p.floor,s.rings,s.chapter)
}
export function near(p,s,key){
 const [x,,z,f]=spots[key]
 return p.floor===f&&zone(f,x)===zone(p.floor,p.x)&&Math.hypot(p.x-x,p.z-z)<1.78&&visible(p,s,x,z)
}
// A* on the same collision surface as manual walking. Never teleport across a wall.
export function route(p,s,x,z,reach=1.26){
 const heap=[],cost=new Map(),q=.16
 const add=(a,b,g,parent)=>{
   const id=(a+160)*512+b+160
   if(cost.has(id)&&cost.get(id)<=g)return
   const xx=p.x+q*a,zz=p.z+q*b
   if(parent){
     const [mx,mz]=move(parent.x,parent.z,xx-parent.x,zz-parent.z,p.floor,s.rings,s.chapter)
     if(Math.hypot(mx-xx,mz-zz)>.001)return
   }
   const h=Math.hypot(x-xx,z-zz),n={x:xx,z:zz,a,b,h,g,id,parent,f:g+1.14*h}
   cost.set(id,g)
   let i=heap.length
   while(i>0&&n.f<heap[(i-1)>>1].f){heap[i]=heap[(i-1)>>1];i=(i-1)>>1}
   heap[i]=n
 }
 add(0,0,0,null)
 while(heap.length){
   const c=heap[0],v=heap.pop()
   if(heap.length){let i=0;while(i*2+1<heap.length){
    let j=i*2+1;if(heap[j+1]?.f<heap[j].f)j++
    if(v.f<=heap[j].f)break
    heap[i]=heap[j];i=j
   }heap[i]=v}
   if(c.g>cost.get(c.id))continue
   if(c.h<reach&&visible({x:c.x,z:c.z,floor:p.floor},s,x,z)){
     const out=[]
     for(let i=c;i.parent;i=i.parent)out.unshift([i.x,i.z])
     return out
   }
   for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)if(a||b)add(c.a+a,c.b+b,c.g+q*Math.hypot(a,b),c)
 }
 return null
}
export function walk(p,s,list,distance){
 while(distance>.00001&&list?.length){
  const [x,z]=list[0],dx=x-p.x,dz=z-p.z,d=Math.hypot(dx,dz),t=d?Math.min(distance/d,1):1
  const [xx,zz]=move(p.x,p.z,dx*t,dz*t,p.floor,s.rings,s.chapter)
  p.x=xx;p.z=zz;distance-=d*t
  if(t<1)break
  if(Math.hypot(xx-x,zz-z)>.01){list.length=0;break}
  list.shift()
 }
}
