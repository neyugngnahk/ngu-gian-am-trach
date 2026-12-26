import {actions,actor} from './actors.js'
import {detect} from '../storyboard/guards.js'
import {route,visible,walk} from './route.js'
import {spots} from './house.js'
import {fx} from './sound.js'
const traits={
 '14':[2.4,'Guốc mộc','Tắt đèn, đi khom về bên tai trái.',[1.8,2.22],[2,5.8],'ABCDFG'],
 '10':[3,'Tiếng thoi','Quay đi hoặc soi gương. Đừng nhìn quá hai giây.',[17.04,2.98],[18.1,7.96],'EFFIJK'],
 '13':[2.7,'Tiếng mõ','Ngừng chạy khi tiếng tụng dứt.',[6.49,2.51],[5.63,6.46],'DEEFGI'],
 '08':[2.8,'Xích sắt','Chạy khi nghe gõ móng. Dùng hương để tránh.',[10,8.6],[14.15,4.9],'BCCEGH']
}
export const tips=id=>traits[id]?.[2]||''
export function hunters(scene,house,onCatch,onDanger){
 let active=[],serial=0,clock=0,grace=4,lastName='',warning=''
 const states=new Set()
 function clear(){serial++;for(const a of active)scene.remove(a.rig.root);active=[];lastName='';grace=3}
 async function spawn(id,ver,porch){
  const rig=await actor(id,'ai')
  if(ver!==serial)return
  const [x,z]=porch?[17.8,8.7]:traits[id][3]
  scene.add(rig.root);rig.root.visible=false
  active.push({id,x,z,porch,rig,floor:'ground',phase:0,time:0,eye:0,lost:0,cd:0,patrol:0,sound:0,path:[],heading:0,seen:false,last:[],count:0})
 }
 function quiet(s){s.quiet=180;clear()}
 function tick(dt,s,p,opts){
  const {running,hidden,mirror,protectedView,easy,noise}=opts
  clock+=dt;grace=Math.max(0,grace-dt);warning=''
  const name=s.quiet>0||s.done.includes('powder')?'':s.rings>=4||s.chapter===5?'08':s.chapter===4?'porch':s.chapter===3?'13':s.chapter===2?'10':s.chapter===1?'14':''
  if(name!==lastName){
   clear();lastName=name
   if(name&&name!=='porch')spawn(name,serial,false)
   if(name&&name!=='10'&&s.rings>=2&&!s.reverse)spawn('10',serial,true)
  }
  for(const a of active){
   const {id,rig}=a,[speed,call,,one,two,codes]=traits[id],boss=id==='08',ghost=id==='10'
   const change=phase=>{if(a.phase!==phase){a.phase=phase;a.time=0;a.path=[];a.cd=0}}
   a.time+=dt;a.cd-=dt;a.sound-=dt
   const dx=p.x-a.x,dz=p.z-a.z,d=Math.hypot(dx,dz),front=(dx*Math.sin(p.yaw)+dz*Math.cos(p.yaw))/Math.max(.001,d)
   const open=p.floor==='ground'&&visible(a,s,p.x,p.z)&&p.z<11&&(!a.porch||p.z>7.55)&&(!ghost||s.rings>=2||p.z<7.5)
   const close=open&&d<7
   const sight=open&&!hidden&&s.safe<=0&&!grace&&(!ghost||!mirror)
   const looked=ghost&&sight&&front>.76&&d<5.6
   const audible=running||s.sanity<=0||noise
   const range=boss?7:ghost?5:id==='13'?6:4
   const seen=sight&&d<range&&(p.lit||id==='13'&&!p.crouch||d<(p.crouch?.75:1.65)||audible&&!ghost&&id!=='14')
   const ear=id==='14'?(dx*Math.cos(a.heading)-dz*Math.sin(a.heading)>0?'deaf':'sound'):p.crouch&&boss?'low':'run'
   const heard=!ghost&&sight&&(id==='14'?noise:audible||p.crouch&&boss)&&detect(id,ear,d,0,false)[0]!==id+codes[0]
   if(s.safe>0||p.floor!=='ground'&&a.phase<3)change(0)
   if(looked&&!protectedView)a.eye+=dt;else a.eye=0
   const see=seen||looked
   a.clearSight=see&&!protectedView?(a.clearSight||0)+dt:0
   if(a.phase===0&&(see||heard))change(1)
   if(a.phase===1){
    if(!see&&!heard&&a.time>1.3)change(0)
    else if(see){
     const event=ghost&&looked?'eye':id==='13'?'eye':'light'
     const [result]=detect(id,event,d,(looked?a.eye:a.clearSight)-1e-7,protectedView)
     if(!protectedView&&['08D','10I','10H','13F','14D'].includes(result)){
      onDanger(id);change(boss?2:3);a.lost=0;s.sanity=Math.max(0,s.sanity-10)
      if(!boss)fx('chase')
      a.lunge=result==='10I';a.attackStart=clock;a.attackSpan=Math.max(.16,Math.min(.76,(d-.83)/speed));a.taps=0
     }
    }
   }
   if(a.phase===2&&a.time>.98)change(3)
   if(a.phase===3){
    if(looked&&!protectedView&&a.eye>2.000001&&!a.lunge){a.lunge=true;a.attackStart=clock;a.attackSpan=Math.max(.16,Math.min(.76,(d-.83)/speed));fx('chase')}
    if(!sight||!see&&d>range)a.lost+=dt;else a.lost=0
    if(a.lost>=3||s.safe>0||mirror&&ghost){change(4);a.checks=0;a.site=null;a.lost=0}
    else if(d<.83&&sight&&!protectedView&&(!ghost||!looked||a.lunge)){
     if(!easy){if(boss){states.add('08J');rig.act(actions['08J'],.63,true)}onCatch(id);return ''}
     quiet(s);return 'Đã tránh khỏi '+call.toLowerCase()
    }
   }
   if(a.phase===4){
    if(see)change(1)
    else if(a.time>=20)change(5)
    else if(a.site&&Math.hypot(a.x-spots[a.site][0],a.z-spots[a.site][2])<1.54){
     a.last=[a.site];a.checks++;a.site=null;a.cd=1.2;a.path=[]
    }
   }
   if(a.phase===5&&a.time>1.7){quiet(s);break}
   const speedNow=a.phase===3?speed:a.phase===4?.95:.56
   const still=ghost&&(looked&&!a.lunge||mirror)
   if(!protectedView&&!still&&[0,3,4].includes(a.phase)&&!grace){
    if(a.cd<=0&&(a.phase!==4||a.checks<2)){
     let [tx,tz]=a.patrol?one:two
     if(a.porch)[tx,tz]=[a.patrol?17.6:3.4,8.6]
     if(ghost&&s.rings<2)tz=Math.min(6.4,tz)
     if(a.phase===3){tx=p.x;tz=p.z}
     if(a.phase===4){
      const best=a.site||['10','17','24','33','38'].filter(k=>!a.last.includes(k)&&({'10':1,'17':2,'24':3,'33':4,'38':5})[k]<=s.chapter).sort((u,v)=>Math.hypot(spots[u][0]-a.x,spots[u][2]-a.z)-Math.hypot(spots[v][0]-a.x,spots[v][2]-a.z))[0]||'11'
      tx=spots[best][0];tz=spots[best][2];a.site=best
     }
     a.path=route(a,s,tx,tz,a.phase===3?.42:a.phase===4?1.48:.46)||[]
     if(!a.path.length)a.patrol=1-a.patrol
     a.cd=a.phase===3?.38:a.phase===4?5:2.5
    }
    if(!ghost||a.lunge)walk(a,s,a.path,speedNow*dt)
    else if(a.path.length&&clock>(a.jump||0)){walk(a,s,a.path,Math.min(2,Math.max(0,d-.62)));a.jump=clock+1.52}
   }
   if(a.phase!==3)a.lunge=false
   if(a.phase===0&&a.path.length)a.heading=Math.atan2(a.path[0][0]-a.x,a.path[0][1]-a.z)
   else if(a.phase>0)a.heading=Math.atan2(dx,dz)
   rig.root.position.set(a.x,house.height(a.x,a.z,'ground'),a.z);rig.root.rotation.y=a.heading
   rig.root.visible=p.floor==='ground'&&d<14&&s.safe<=0
   let code=id+codes[a.phase]
   if(ghost)code=mirror?'10L':looked&&!a.lunge?'10G':a.phase===3&&!a.lunge?'10H':code
   if(boss&&a.phase===2)code='08D'
   if(boss&&protectedView&&close)code='08I'
   if(boss&&a.phase===0&&Math.abs(a.z-7.5)<.55)code='08F'
   if(id==='14'&&noise&&ear==='deaf'&&a.phase===0)code='14E'
   if(id==='14'&&a.phase===1&&!heard)code='14C'
   states.add(code)
   const actionTime=code==='08D'?Math.min(1,a.time/.98):code==='10I'?Math.min(1,(clock-a.attackStart)/a.attackSpan):
    ghost&&still?0:(clock*(a.phase===3?1.36:.67))%1
   if(rig.root.visible)rig.act(actions[code],actionTime,true)
   const side=(a.x-p.x)*Math.cos(p.yaw)-(a.z-p.z)*Math.sin(p.yaw)
   if(code==='08D'){
    if(a.taps<2&&actionTime>=[.39,.63][a.taps]){fx('wood',side/5);a.taps++}
   }else if((close||a.phase>=2)&&a.sound<=0){fx(a.phase===3?'chase':id==='13'?'bell':'wood',side/5);a.sound=a.phase>=2?.56:2.5}
   if(close&&a.phase>0&&a.phase<5)warning=(side<-.6?'← ':side>.6?'→ ':'')+call+' · '+(protectedView?'Sát bên':ghost&&looked&&!a.lunge?'Quay đi':a.phase===3?'Đang đuổi':a.phase===4?'Đang lục tìm':a.phase===2?'Gõ móng':'Đang nghe')
  }
  return warning
 }
 return {tick,clear,quiet,states,get chasing(){return active.some(a=>a.phase===3||a.phase===2)}}
}
