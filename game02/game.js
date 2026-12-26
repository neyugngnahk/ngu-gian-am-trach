import * as T from './three.js'
import {createHouse,spots,locations,move} from './house.js'
import {access,dest,paths,transfer,near,route,walk} from './route.js'
import {fresh,advance,current,requirements,environment,find} from './progress.js'
import {chapters,endings,tapes,actionShots} from './story.js'
import {hunters,tips} from './hunter.js'
import {handLamp,ready,film,paintFilm,stopFilm,actions,showCast} from './actors.js'
import {start,fx,shelter} from './sound.js'
import {mapSVG,meters,flames} from './hud.js'
import {mirrorPass} from './glass.js'
import {puzzleArt} from './puzzle-art.js'
let drawMirror
const $=q=>document.querySelector(q),clamp=(x,a,b)=>Math.min(b,Math.max(a,x))
const text=(id,value)=>{if($(id).textContent!==value)$(id).textContent=value}
const html=(id,value)=>{if($(id).innerHTML!==value)$(id).innerHTML=value}
const read=(key,d)=>{try{return JSON.parse(localStorage.getItem('ngat2.'+key))??d}catch{return d}}
const write=(key,value)=>{try{localStorage.setItem('ngat2.'+key,JSON.stringify(value))}catch{msg('Trình duyệt không cho lưu cục bộ.')}}
let opt={volume:.68,brightness:1,bob:!matchMedia('(prefers-reduced-motion: reduce)').matches,guide:true,qte:true,easy:false,layout:'WASD',hints:true,...read('settings',{})}
let s,p,renderer,camera,scene,house,enemy,lamp,mode='menu',back=null,session=false
let keys={},stick=[0,0],auto=null,wave=0,now=0,until=0,hiding='',mirroring=false,healing=0,held=null
let wait=0,hintTime=0,stepTime=0,lastTime=0,noise=0,frame=0,subtitle='',checkpoint=null,action=''
const world=$('#world'),page=$('#page'),veil=$('#veil'),hud=$('#hud'),menu=$('#menu')
const touch=matchMedia('(pointer:coarse)').matches
const label=()=>s.reverse?'Nghịch Trận':s.chapter?'Chương 0'+s.chapter:'Mở đầu'
const btn=(title,id,major=false)=>`<button data-id="${id}" class="${major?'primary':''}">${title}</button>`
const foot=(...a)=>'<footer>'+a.join('')+'</footer>'
function msg(message,duration=3){until=now+duration;text('#message',message)}
function playSound(){start(opt.volume)}
function modal(name,tag,title,body,handlers={},cancel=null,wide=false){
 stopFilm();cancelVoice()
 if(document.pointerLockElement)document.exitPointerLock()
 keys={};stick=[0,0];held=null;mode=name;back=cancel;auto=null
 veil.hidden=false;page.className=wide?'wide':''
 page.innerHTML=`${cancel?'<button aria-label="Quay lại" class="close" data-id="close">×</button>':''}<span class="kicker">${tag}</span><h2>${title}</h2>${body}`
 page.scrollTop=0
 page.onclick=e=>{
  const b=e.target.closest('button[data-id]');if(!b||b.disabled)return
  playSound();fx('tap')
  const key=b.dataset.id
  if(key==='close')cancel?.()
  else handlers[key]?.(b)
 }
}
function resume(){
 stopFilm();cancelVoice();mode='play';back=null;veil.hidden=true;hud.hidden=false;menu.hidden=true
 keys={};stick=[0,0];auto=null;lastTime=performance.now()
 updateGoal()
}
function save(){
 if(!session||!s||s.finished||mode==='death')return
 write('save',s)
}
function snapshot(){save();checkpoint=structuredClone(s)}
function menuScreen(){
 session=false;mode='menu';menu.hidden=false;veil.hidden=hud.hidden=true;back=null
 stopFilm();cancelVoice();enemy?.clear();keys={};auto=null
 const saved=read('save',null),wins=read('wins',[])
 $('#main').innerHTML=(saved?btn('Tiếp tục','load'):'')+btn('Bắt đầu','start')+(wins.length?btn('Chọn chương','chapters'):'')+btn('Cách chơi','help')+btn('Tùy chỉnh','settings')+btn('Tư liệu','archive')
 $('#main').onclick=e=>{
  const id=e.target.closest('button')?.dataset.id
  playSound();fx('wood')
  if(id==='start')confirmNew(0)
  if(id==='load')boot(saved)
  if(id==='chapters')selectChapter()
  if(id==='help')help(menuScreen)
  if(id==='settings')settings(menuScreen)
  if(id==='archive')archive()
 }
 volume()
}
function confirmNew(ch){
 if(!read('save',null))return boot(null,ch)
 modal('confirm','Bản lưu trên máy','Bắt đầu lại?','<p>Tiến trình hiện tại sẽ được thay bằng lượt chơi mới. Các kết thúc đã tìm ra vẫn còn trong sổ.</p>'+foot(btn('Bắt đầu','yes',true),btn('Quay lại','no')),{yes:()=>boot(null,ch),no:menuScreen},menuScreen)
}
function selectChapter(){
 modal('chapters','Đã qua đêm rằm','Chọn chương','<div class="stack">'+chapters.map((c,i)=>btn(i+' · '+c.title,i)).join('')+'</div>',Object.fromEntries(chapters.map((c,i)=>[i,()=>confirmNew(i)])),menuScreen)
}
function volume(){
 $('#volume').innerHTML=`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 9h4l5-4v14l-5-4H3zM${opt.volume?'15 8q4 4 0 8M18 5q7 7 0 14':'16 9l6 6m0-6-6 6'}"/></svg> Âm thanh ${opt.volume?'bật':'tắt'}`
}
$('#volume').onclick=()=>{opt.volume=opt.volume?0:.68;playSound();fx('bell');volume();write('settings',opt)}
$('#motes').innerHTML=Array.from({length:45},()=>`<i style="top:${Math.random()*90+10}%;left:${Math.random()*90+10}%;animation-delay:-${Math.random()*15}s;animation-duration:${7+Math.random()*9}s"></i>`).join('')
function gallery(){
 const names=['Đặng Nhật Minh','Đặng Văn Khải','Đặng Văn Thọ','Đặng Quốc Hưng','Đặng Thu Thảo','Đặng Công Tước','Đặng Công Hào','Quỷ Trùng · Hào','Đặng Công Tín','Thị Lụa · Mợ Hai','Mận','Ông Đồ Cẩn','Thầy Bảy','Lão Quản Gia']
 const ref={'01':'03_Char_DangNhatMinh','08':'04_Char_QuyTrung_Hao','10':'05_Char_ThiLua_MoHai'}
 modal('gallery','Tư liệu · Tạo hình 02','Phòng tạo hình',`
  <div class="selectors">
   <select id="cast-id" aria-label="Chọn nhân vật">${[1,8,10,2,3,4,5,6,7,9,11,12,13,14].map(i=>`<option value="${String(i).padStart(2,'0')}">${names[i-1]}</option>`).join('')}</select>
   <select id="cast-clip" aria-label="Chuyển động"><option value="Idle">Đứng chờ</option><option value="Walk">Bước chân</option><option value="Gesture">Cử chỉ</option></select>
   <select id="cast-cam" aria-label="Khung hình"><option value="full">Toàn thân</option><option value="face">Cận mặt</option></select>
  </div>
  <div id="cast-view">
   <figure id="cast-ref"><img alt="Nguyên mẫu"><figcaption>Ảnh gốc</figcaption></figure>
   <figure><div id="cast-model" aria-label="Kéo để xoay nhân vật"></div><figcaption>Bản 02 · Kéo để xoay</figcaption></figure>
  </div>`,{},archive,true)
 page.classList.add('gallery')
 const select=()=>{
  const id=$('#cast-id').value,reference=$('#cast-ref'),place=$('#cast-model')
  const close=$('#cast-cam').value==='face'
  reference.hidden=!ref[id]
  if(ref[id])reference.querySelector('img').src='../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_'+ref[id]+'.jpg'
  reference.classList.toggle('face',close)
  reference.style.setProperty('--face-x',id==='08'?'56%':id==='10'?'51%':'52%')
  showCast(id,close,$('#cast-clip').value,place,id==='08'?-.115:-.22).catch(e=>{console.error(e);place.textContent='Không tải được mô hình.'})
 }
 for(const node of page.querySelectorAll('select'))node.onchange=select
 select()
}
function archive(){
 modal('archive','Hồ sơ · Nhà họ Đặng','Tư liệu','<p>Ảnh mẫu và hồ sơ diễn hoạt có tiết lộ nội dung các chương sau.</p><div class="stack" style="margin-top:22px">'+btn('Phòng tạo hình 3D','gallery')+btn('Năm ảnh mẫu đã duyệt','images')+btn('Phòng duyệt diễn hoạt ↗','board')+btn('Bốn đoạn kết','wins')+'</div>',{
 gallery,
 images:()=>modal('images','Tư liệu · Mỹ thuật','Năm ảnh mẫu','<img alt="Hai góc nhà và ba nhân vật" style="width:100%" src="reports/references.jpg"><p>Sân Giếng, Gian Giữa, Đặng Nhật Minh, Quỷ Trùng và Thị Lụa.</p>',{},archive,true),
 board:()=>window.open('../storyboard/','_blank','noopener'),
 wins:()=>modal('wins','Tư liệu · Nhà họ Đặng','Bốn đoạn kết',endings.map((e,i)=>'<div class="row">'+(read('wins',[]).includes(i)?e.title:'Chưa tìm ra')+'</div>').join(''),{},archive)
 },menuScreen)
}
function help(close){
 const rows=[[opt.layout,'Di chuyển · giữ Shift để chạy'],['Chuột','Kéo để nhìn hoặc bấm vào cảnh để khóa chuột'],['← ↑ ↓ →','Đổi hướng nhìn'],['E','Tương tác, mở cửa hoặc dùng thang'],['H','Tự đi tới dấu vàng, bấm lại để dừng'],['C / F','Đi khom / bật tắt đèn'],['G / X','Soi gương / trốn gần vật che'],['B','Giữ then cửa khi bị đuổi'],['I / V','Cắm hương / dùng ngải khi đứng yên'],['R','Lấy tiếp tế nếu ở gần'],['M / J','Sơ đồ / sổ tay và băng ghi âm'],['Esc','Rời khung cận hoặc tạm dừng']]
 if(touch)rows.splice(0,rows.length,['Cần trái','Kéo để đi, đẩy hết cỡ để chạy'],['Vuốt','Nhìn quanh'],['Xem','Tương tác hoặc chuyển tầng'],['Dẫn đường','Đi tới dấu vàng, chạm lại để dừng'],['Khom · Nấp','Giảm tiếng động hoặc tìm chỗ ẩn'],['Gương','Nhìn phía sau qua gương đồng'],['Chốt','Chặn đuổi ở cửa hiên'],['Nhặt','Lấy tiếp tế gần đó'],['Sổ tay','Xem băng, dùng ngải và hương'])
 modal('help','Hướng dẫn','Qua đêm ở nhà tổ',rows.map(([a,b])=>`<div class="row"><kbd>${a}</kbd><span>${b}</span></div>`).join('')+'<p style="margin-top:15px">Tắt đèn và lùi khi thấy Lụa. Đừng nhìn thẳng quá hai giây. Nến mở đường nhưng cũng mở khóa thứ bị nhốt dưới cột.</p>'+foot(btn('Quay lại','back',true)),{back:close},close)
}
function settings(close){
 const row=(label,id,type,min=0,max=1)=>`<label class="row">${label}<input data-opt="${id}" type="${type}" min="${min}" max="${max}" step=".05" value="${opt[id]}" ${type==='checkbox'&&opt[id]?'checked':''}></label>`
 modal('settings','Trải nghiệm','Tùy chỉnh',row('Âm lượng','volume','range')+row('Độ sáng','brightness','range',.65,1.7)+row('Nhịp máy theo bước chân','bob','checkbox')+row('Chỉ đường trên màn hình','guide','checkbox')+row('Gợi ý khi mắc kẹt','hints','checkbox')+row('Giữ phím khi trốn và chốt cửa','qte','checkbox')+row('Chế độ cốt truyện · không bị bắt','easy','checkbox')+`<label class="row">Phím di chuyển<select data-opt="layout"><option>WASD</option><option ${opt.layout==='ZQSD'?'selected':''}>ZQSD</option></select></label>`+foot(btn('Xong','ok',true)),{ok:close},close)
 page.querySelectorAll('[data-opt]').forEach(o=>o.oninput=()=>{
  opt[o.dataset.opt]=o.type==='checkbox'?o.checked:o.type==='range'?+o.value:o.value
  write('settings',opt);playSound();volume();world.style.filter='brightness('+opt.brightness+')'
 })
}
function pause(){
 save()
 modal('pause',label()+' · Đã lưu trên máy','Tạm dừng','<div class="stack">'+btn('Quay lại','play',true)+btn('Sổ tay','journal')+btn('Cách chơi','help')+btn('Tùy chỉnh','settings')+btn('Lưu và về màn hình chính','menu')+'</div>',{play:resume,journal:()=>journal('bag'),help:()=>help(pause),settings:()=>settings(pause),menu:menuScreen},resume)
}
async function boot(saved,ch=0){
 mode='loading';menu.hidden=veil.hidden=hud.hidden=true;$('#loading').hidden=false
 try{
  if(!house){
   renderer=new T.WebGLRenderer({canvas:world,antialias:true,powerPreference:'high-performance'})
   drawMirror=mirrorPass(renderer)
   scene=new T.Scene();camera=new T.PerspectiveCamera(66,1,.027,90);camera.rotation.order='YXZ';scene.add(camera)
   resize()
   ;[house,lamp]=await Promise.all([createHouse(scene,camera,renderer),handLamp(camera),ready])
   enemy=hunters(scene,house,caught,id=>{msg(tips(id),3);snapshot()})
  }
  s=saved||fresh()
  while(s.chapter<ch)advance(s)
  p=s.player;enemy.clear();hiding='';mirroring=false;healing=0;wait=hintTime=0
  world.style.filter='brightness('+opt.brightness+')'
  session=true;snapshot();resume()
  if(!saved)intro()
  else if(s.choice)choice()
  else msg('Đã trở lại · '+current(s).title)
 }catch(e){
  console.error(e);modal('error','Tải trò chơi','Không thể mở cửa nhà tổ','<p>Hãy dùng Chrome hoặc Edge với WebGL 2 và mở bằng Choi-Ngu-Gian.cmd.</p><p id="error"></p>'+foot(btn('Thử lại','retry')),{retry:()=>location.reload()})
  text('#error',e.message)
 }finally{$('#loading').hidden=true}
}
function intro(){
 const c=chapters[s.chapter]
 const controls=touch?'Kéo cần bên trái để đi, vuốt cảnh để nhìn. Chạm Dẫn đường để tới dấu vàng, rồi chạm Xem.':'Dùng '+opt.layout+' để đi, kéo chuột để nhìn. Bấm H để đi tới dấu vàng, rồi E để xem. M mở sơ đồ.'
 modal('intro',label()+' · 2026',c.title,`<p>${c.intro}</p><p class="soft">${s.chapter===0?controls:s.chapter===1?tips('14'):s.chapter===2?tips('10'):s.chapter===3?tips('13'):s.chapter===4?'Đi chậm khi bước qua xà.':tips('08')}</p>`+foot(btn(s.chapter?'Đi tiếp':'Vào sân','enter',true),btn('Cách chơi','help')),{enter:resume,help:()=>help(intro)},resume)
}
function resize(){
 if(!renderer)return
 camera.aspect=innerWidth/innerHeight;camera.fov=innerWidth<innerHeight?78:66;camera.updateProjectionMatrix()
 renderer.setPixelRatio(Math.min(devicePixelRatio,1.5,1600/innerWidth))
 renderer.setSize(innerWidth,innerHeight,false)
}
addEventListener('resize',resize)
function caught(id,count=s.death+1){
 fx('chase');eventAct('caught')
 s.death=count
 modal('death','Mất dấu','Đèn vụt tắt',`<p>${tips(id)}</p><p>Trở lại mốc lưu gần nhất. Các vòng nến đã dập được giữ nguyên.</p>`+foot(btn('Thử lại','retry',true),btn('Tùy chỉnh','opt')),{retry:()=>{
  s=structuredClone(checkpoint);p=s.player;s.death=count;s.quiet=180;enemy.clear();hiding='';mirroring=false;healing=0;save();resume()
 },opt:()=>settings(()=>caught(id,count))})
}
const voice=window.speechSynthesis
function cancelVoice(){voice?.cancel()}
function tape(id,close){
 const t=tapes[id-1]
 eventAct('tape');fx('tape')
 const vi=voice?.getVoices().find(v=>v.localService&&v.lang.startsWith('vi'))
 modal('tape','Băng 0'+id+' / 05 · Đặng Quốc Hưng, 1996',t.title,'<div class="log"></div>'+foot(btn('Đóng băng','back',true),vi?btn('Đọc bằng giọng máy','voice'):''),
 {back:close,voice:()=>{
   cancelVoice()
   const speech=new SpeechSynthesisUtterance(t.transcript.split('\n').filter(l=>!l.startsWith('[')).join('\n'));speech.voice=vi;speech.lang='vi-VN';speech.rate=.89;speech.volume=opt.volume;voice.speak(speech)
 }},close)
 $('.log').textContent=t.transcript
}
function journal(tab='map'){
 const a=current(s),to=dest(p,s,a.place),tabs={map:'Sơ đồ',bag:'Túi đồ',notes:'Nhật ký',tapes:'Băng'}
 const handlers={...Object.fromEntries(Object.keys(tabs).map(k=>[k,()=>journal(k)])),play:resume,guide:()=>{resume();guide()}}
 let body=''
 if(tab==='map')body=`<div class="reading">${mapSVG(p,s,to.key)}<div><span class="kicker">${p.floor==='ground'?'Mặt đất':p.floor==='cellar'?'Tầng hầm':'Gác'}</span><h2>${a.title}</h2><p>${a.hint}</p><p class="soft"><span style="color:#eeb04f">◆</span> &nbsp; ${locations[to.key]} · ${distance(to.key).toFixed(1)} m<br><span style="color:#b3ebe7">▲</span> &nbsp; Bạn đang ở đây</p>${foot(btn('Đi tới dấu vàng','guide',true))}</div></div>`
 if(tab==='bag'){
  body=`<p>Dầu ${Math.ceil(s.oil)}% &nbsp; · &nbsp; ${s.matches} que diêm &nbsp; · &nbsp; ${s.incense} nén hương &nbsp; · &nbsp; ${s.herbs} lá ngải</p><p>${s.items.join(' &ensp; · &ensp; ')||'Túi còn trống.'}</p>`
  if(s.missed.length&&!s.done.includes('hatch'))body+='<p>Đã bỏ qua</p><div class="stack">'+s.missed.map(id=>{
   handlers[id]=()=>{s.recover=id;save();resume()};return btn('Quay lại · '+find(id).title,id)
  }).join('')+'</div>'
  if(s.recover){body+=foot(btn('Trở lại việc chính','return'));handlers.return=()=>{s.recover=null;resume()}}
  if(p.hasLamp)body+=foot(...[['KeyF','Đèn'],['KeyI','Dùng hương'],['KeyV','Dùng ngải'],['KeyG','Soi gương']].map(([k,t])=>{handlers[k]=()=>{resume();press(k)};return btn(t,k)}))
 }
 if(tab==='notes')body='<div class="log">'+(s.done.slice().reverse().map(id=>{
  const x=find(id);return `<h3>${x.title}</h3><p>${x.revealedBody&&s.done.includes('birthmark')?x.revealedBody:x.body}</p>`
 }).join('')||chapters[s.chapter].intro)+'</div>'
 if(tab==='tapes')body='<div class="stack">'+tapes.map((t,i)=>{
  handlers[i]=()=>tape(i+1,()=>journal(tab));return s.tapes.includes(i+1)?btn('0'+(i+1)+' · '+t.title,i):'<small>Băng 0'+(i+1)+' · Chưa tìm thấy</small>'
 }).join('')+'</div>'
 modal('journal',label(),'Sổ tay của Minh','<div class="tabs">'+Object.entries(tabs).map(([k,v])=>btn(v,k,k===tab)).join('')+'</div>'+body+foot(btn('Đóng sổ','play')),handlers,resume,tab==='map')
}
function inspect(a,solved=false){
 eventAct('inspect');fx(a.tape?'tape':a.ring?'match':a.id==='well'?'well':'page')
 if(a.puzzle&&!solved)return puzzle(a)
 const tag=a.memory?'Nhập hồn · '+a.memory:locations[a.place]
 const body=`<div class="reading"><div><div class="scene"></div><div id="shotline"></div></div><div><p>${a.body}</p>${a.items.length?'<p class="soft">+ '+a.items.join(' · ')+'</p>':''}${a.pointOfNoReturn?'<p class="soft">Đã bỏ qua '+s.missed.length+' vật. Có thể tìm lại trong túi trước khi mở.</p>':''}${foot(btn(a.tape?'Đọc băng':a.id==='choice'?'Chọn nghi thức':a.id==='hatch'?'Mở cửa sập':'Tiếp tục','ok',true),a.optional&&!s.recover?btn('Bỏ qua','skip'):'',a.pointOfNoReturn?btn('Kiểm tra túi','bag'):'')}</div></div>`
 const ok=()=>a.tape?tape(a.tape,()=>finishStep(a)):finishStep(a)
 modal('inspect',tag,a.title,body,{ok,skip:()=>finishStep(a,true),bag:()=>journal('bag')},resume,true)
 if(a.id==='knock'){
  const knock=()=>{fx('wood');$('#knock').textContent='Gõ tiếp'}
  page.querySelector('footer').insertAdjacentHTML('afterbegin','<button id="knock">Gõ vào nắp</button>')
  $('#knock').onclick=knock
 }
 film(a.ring&&a.shots[0]?.startsWith('08')?{...a,shots:['',...a.shots]}:a)
}
function puzzle(a){
 const {question,options,answer,fail,clues}=a.puzzle,attempt=[]
 let delay=0,hint=0
 const handlers={undo:()=>{attempt.pop();draw()},hint:()=>{text('#clue',clues[Math.min(1,hint++)])},submit:()=>{
  if(performance.now()<delay)return
  if(attempt.length===answer.length&&answer.every((v,i)=>v===attempt[i])){
   fx('bell');return inspect(a,true)
  }
  fx('wood');s.attempts++;attempt.length=0;text('#wrong',fail)
  if(a.id==='chest')delay=performance.now()+2000
  if(['pry','drawers'].includes(a.id))s.sanity=Math.max(0,s.sanity-(a.id==='pry'?5:10))
  draw()
 }}
 options.forEach((v,i)=>handlers[i]=()=>{if(attempt.length<answer.length&&performance.now()>=delay){text('#wrong','');attempt.push(v);draw()}})
 const draw=()=>{
  $('#pictogram').innerHTML=puzzleArt(a,attempt)
  $('.answers').innerHTML=answer.map((v,i)=>`<button data-id="undo" aria-label="Lùi một bước" ${attempt.length?'':'disabled'}>${attempt[i]||'·'}</button>`).join('')
  $('[data-id="submit"]').disabled=attempt.length!==answer.length
  $('footer [data-id="undo"]').disabled=!attempt.length
 }
 modal('puzzle',locations[a.place],a.title,`<p>${question}</p><div id="pictogram"></div><div class="answers"></div><div class="choices">${options.map((v,i)=>btn(v,i)).join('')}</div><p id="wrong" role="status"></p><p id="clue"></p>${foot(btn('Thử','submit',true),btn('Lùi một bước','undo'),btn('Manh mối','hint'))}`,handlers,resume)
 draw()
}
function finishStep(a,skip=false){
 if(a!==current(s))return
 const result=advance(s,skip);wait=hintTime=0
 if(result==='finish')return end(2)
 snapshot();resume()
 if(result==='choice')return choice()
 if(result==='chapter')return intro()
 if(a.ring)fx('bell')
 if(!skip&&a.items.length)msg('Đã cất · '+a.items.join(' · '))
 if(a.memory&&!current(s).memory)msg('Trở lại năm 2026')
}
function choice(){
 const handlers={}
 const choices=endings.map((e,i)=>{
  const missing=requirements(s,i)
  handlers[i]=()=>{
   if(missing.length){eventAct('missing');text('#missing','Còn thiếu '+missing.join(', '));return}
   if(i===2){s.choice=false;s.reverse=true;s.index=0;snapshot();resume();return}
   modal('confirm','Nghi thức cuối',e.action+'?',`<p>${i===0?'Bài vị vẫn còn trống. Nếu châm nến bây giờ, tôi sẽ không thể viết tên được nữa.':i===1?'Ngọn lửa sẽ thiêu cả căn nhà.':'Ký tên tôi bên dưới ba trang sổ đã ghép.'}</p>`+foot(btn('Xác nhận','yes',true),btn('Nghĩ lại','no')),{yes:()=>end(i),no:choice},choice)
  }
  return btn(e.action+(missing.length?' · Thiếu '+missing.length:''),i)
 }).join('')
 modal('choice','Cột Trấn · Nghi thức cuối','Bài vị thứ tư','<div class="stack">'+choices+'</div><p id="missing"></p>',handlers)
}
function end(i){
 const e=endings[i]
 s.finished=true
 write('wins',[...new Set([...read('wins',[]),i])]);session=false
 const missing=[...new Set([...requirements(s,2),...requirements(s,3)])]
 modal('end','Đoạn kết · 0'+(i+1)+' / 04',e.title,`<div class="reading"><div><div class="scene"></div><div id="shotline"></div></div><div><p>${e.body}</p><p class="soft">${s.tapes.length} / 5 băng &nbsp; · &nbsp; ${s.pages.length} / 3 trang sổ<br>${missing.length?'Đã bỏ lỡ '+missing.join(', '):'Đã tìm đủ vật chứng cho cả bốn nghi thức.'}</p>${foot(btn('Về màn hình chính','menu',true),btn('Chọn chương','chapters'))}</div></div>`,{menu:menuScreen,chapters:selectChapter},null,true)
 film({...e,shots:i===2?['05G','04I']:e.shots})
}
function distance(key){const [x,,z]=spots[key];return Math.hypot(x-p.x,z-p.z)}
function updateGoal(){
 const a=current(s);if(!a)return
 const t=dest(p,s,a.place)
 html('#goal',`<span class="kicker">${a.memory?'Nhập hồn · '+a.memory:label()+' &nbsp; / &nbsp; '+locations[t.key]}</span><strong>${a.title}</strong><small>${t.exit?'Dùng '+locations[t.key].toLowerCase()+' để chuyển tầng.':a.hint}</small>`)
 html('#candles',flames(s.rings))
}
function guide(){
 if(auto){auto=null;msg('Đã dừng');return}
 const {key,blocked}=dest(p,s,current(s).place),[x,,z]=spots[key]
 const list=!blocked&&(route(p,s,x,z)||route(p,s,x,z,1.74))
 if(!list){msg('Chưa có lối đi. Kiểm tra sơ đồ.');return}
 auto={list,key};hiding='';msg(touch?'Đang đi · Chạm Dẫn đường để dừng':'Đang đi · H để dừng',1.4)
}
function useExit(key){
 transfer(p,key);fx('wood');hiding='';auto=null;mirroring=false;save();updateGoal();msg('Đã chuyển tầng')
}
function context(){
 const a=current(s),t=dest(p,s,a.place)
 if(near(p,s,t.key))return {title:t.exit?locations[t.key]:a.title,run:()=>t.exit?useExit(t.exit):inspect(a)}
 const exit=Object.keys(paths).find(k=>access(k,s)&&near(p,s,p.floor==='ground'?k:paths[k]))
 if(exit)return {title:locations[p.floor==='ground'?exit:paths[exit]],run:()=>useExit(exit)}
}
const supplies={'6':['matches',3,'Diêm'],'8':['oil',50,'Dầu đèn'],'17':['incense',1,'Hương'],'27':['herbs',1,'Lá ngải'],'31':['oil',50,'Dầu đèn'],'44':['incense',1,'Hương']}
function supply(){
 if(!p.hasLamp)return
 const k=Object.keys(supplies).find(k=>!s.supplies.includes(k)&&near(p,s,k))
 if(k)return [k,...supplies[k]]
 if(!s.matches&&['6','14','38'].some(k=>near(p,s,k)))return [null,'matches',1,'Diêm dự phòng']
}
function eventAct(key){action=actionShots[key]||key}
function hold(type,key,success){
 eventAct(type)
 if(!opt.qte||matchMedia('(pointer:coarse)').matches)return success()
 held={key,success,left:s.sanity<20?2.5:1.55};msg(type==='latch'?'Giữ B để ghì then':'Giữ X để nín thở',held.left)
}
function press(k){
 if(mode!=='play')return
 playSound()
 if(k==='Escape')pause()
 if(k==='KeyJ'||k==='KeyM')journal(k==='KeyM'?'map':'bag')
 if(k==='KeyH')guide()
 if(k==='KeyE'){
  const a=context()
  if(a)a.run()
  else msg('Đến gần hơn · '+locations[dest(p,s,current(s).place).key])
 }
 if(k==='KeyF'){
  if(!p.hasLamp||!s.oil)return msg('Cần đèn bão và dầu.')
  if(!p.lit&&!s.matches)return msg('Tìm diêm ở ban thờ.')
  if(!p.lit){s.matches--;fx('match');eventAct('01B')}else eventAct('dim')
  p.lit=!p.lit;hiding=''
 }
 if(k==='KeyC'){p.crouch=!p.crouch;msg(p.crouch?'Đang đi khom':'Đã đứng lên',1)}
 if(k==='KeyG'){
  if(!s.items.includes('Gương đồng'))return msg('Chưa nhặt gương đồng.')
  mirroring=!mirroring;eventAct('10L');msg(mirroring?(touch?'Chạm Gương để hạ':'Nhìn qua gương · G để hạ xuống'):'Hạ gương')
 }
 if(k==='KeyI'){
  if(!s.incense)return msg('Đã hết hương dự trữ.')
  s.incense--;s.safe=10;eventAct('incense');fx('match');msg('Khói hương che dấu chân trong 10 giây.')
 }
 if(k==='KeyV'){
  if(!s.herbs||s.sanity>=100)return msg(!s.herbs?'Đã hết ngải.':'Lý trí đã đầy.')
  healing=4;eventAct('mugwort');auto=null;msg('Đứng yên 4 giây để dùng ngải.',4)
 }
 if(k==='KeyR'){
  const a=supply()
  if(!a)return msg('Không có đồ tiếp tế bên cạnh.')
  const [key,name,n,title]=a,cap={matches:10,incense:3,herbs:3,oil:100}[name]
  if(s[name]>=cap)return msg('Đã đầy.')
  s[name]=Math.min(cap,s[name]+n);if(key)s.supplies.push(key);else eventAct('match')
  msg('+ '+title);fx('page')
 }
 if(k==='KeyX'){
  if(hiding){hiding='';msg('Đã rời chỗ nấp.');return}
  const spot=['10','17','24','33','38'].find(key=>near(p,s,key))
  if(!spot)return msg('Cần tới gần chum, giường, sập, bình phong hoặc hương án.')
  s.hides??={};s.hides[spot]=(s.hides[spot]||0)+1
  if(s.hides[spot]>2)return msg('Họ đã nhớ chỗ nấp này.')
  hiding=spot;auto=null;eventAct('hide');p.lit=false;p.crouch=true
  if(enemy.chasing)hold('holdBreath','KeyX',()=>{enemy.quiet(s);msg('Tiếng chân xa dần.')})
  else msg(touch?'Chạm Nấp để ra':'Đang ẩn · X để ra')
 }
 if(k==='KeyB'){
  if(p.floor!=='ground'||Math.abs(p.z-7.5)>1.4||![1.9,5.8,10,14.2,18.1].some(x=>Math.abs(p.x-x)<1.3))return msg('Đến gần cửa hiên để ghì then.')
  if(!enemy.chasing)return msg('Chưa có ai đuổi theo.')
  hold('latch','KeyB',()=>{enemy.quiet(s);fx('wood');msg('Đã chặn đường đuổi.')})
 }
}
const dir=new T.Vector3()
function marker(){
 const {key}=dest(p,s,current(s).place),[x,y,z]=spots[key],d=distance(key)
 const marker=$('#target')
 marker.hidden=!opt.guide&&!auto||hiding!==''||near(p,s,key)
 if(marker.hidden)return
 dir.set(x,y,z).project(camera)
 const behind=dir.z>1
 const right=(x-p.x)*Math.cos(p.yaw)-(z-p.z)*Math.sin(p.yaw)>0
 const tx=behind?(right?.85:-.85):clamp(dir.x,-.85,.85),ty=behind?0:clamp(dir.y,-.52,.45)
 marker.style.left=(50+tx*50)+'%';marker.style.top=(50-ty*50)+'%'
 text('#target span',(tx<=-.85?'← ':'')+d.toFixed(1)+' m'+(tx>=.85?' →':''))
}
function travel(dt){
 const [u,l,b,r]=opt.layout.split('').map(i=>Number(!!keys['Key'+i]))
 let x=r-l+stick[0],z=u-b-stick[1]
 const manual=Math.hypot(x,z)
 const sprint=!!(keys.ShiftLeft||keys.ShiftRight||touch&&Math.hypot(...stick)>.96)&&!p.crouch&&p.floor==='ground'
 const speed=(p.crouch?.8:sprint?3:1.4)*(mirroring?.65:1)
 const moving=!!(manual||auto)
 if(manual||keys.ArrowLeft||keys.ArrowRight)auto=null
 if(moving)hiding=''
 if(auto){
  const {key,list}=auto,[tx,y,tz]=spots[key]
  const [x,z]=list[Math.min(5,list.length-1)]||[tx,tz]
  const target=-Math.atan2(x-p.x,p.z-z)
  p.yaw+=Math.atan2(Math.sin(target-p.yaw),Math.cos(target-p.yaw))*Math.min(1,dt*8)
  p.pitch*=1-Math.min(1,dt*8)
  walk(p,s,list,speed*dt)
  if(!list.length||distance(key)<1.32&&near(p,s,key)){
   auto=null;p.yaw=-Math.atan2(tx-p.x,p.z-tz)
   p.pitch=clamp(Math.atan2(y-camera.position.y,distance(key)),-.95,.6)
   if(!near(p,s,key))msg('Hãy tiến thêm một bước.')
   else until=0
  }
 }else if(manual){
  const dx=(Math.cos(p.yaw)*x-Math.sin(p.yaw)*z)*speed*dt/Math.max(1,manual)
  const dz=(-Math.cos(p.yaw)*z-Math.sin(p.yaw)*x)*speed*dt/Math.max(1,manual)
  ;[p.x,p.z]=move(p.x,p.z,dx,dz,p.floor,s.rings,s.chapter)
 }
 p.yaw+=((keys.ArrowLeft?1:0)-(keys.ArrowRight?1:0))*dt*1.95
 p.pitch=clamp(p.pitch+((keys.ArrowUp?1:0)-(keys.ArrowDown?1:0))*dt*1.44,-1.35,1.35)
 if(moving){
  eventAct(p.crouch?'hide':sprint?'run':'walk')
  wave+=dt*speed*4.5
  if(now>stepTime){fx('step');stepTime=now+.65/speed}
  if(healing){healing=0;msg('Đã ngừng dùng ngải.')}
  if((s.rings>=3&&distance('42')<2.7||s.chapter===1&&distance('11')<1.9)&&p.floor==='ground'&&!p.crouch)noise=1.1
 }else if(healing>0){
  healing-=dt;if(healing<=0){s.sanity=Math.min(100,s.sanity+40);s.herbs--;healing=0;msg('Đã hồi lý trí.')}
 }
 if(held){
  if(!keys[held.key]||moving){held=null;hiding='';msg('Đã buông tay.')}
  else if((held.left-=dt)<=0){held.success();held=null}
 }
 const lit=p.floor==='ground'&&['6','8','14','38'].some(key=>distance(key)<1.8)
 environment(s,dt,lit);noise=Math.max(0,noise-dt)
 if(s.sanity<40&&now>frame){fx('wind',Math.random()>.5?1:-1);frame=now+10;if(s.sanity<20)eventAct('panic')}
 wait+=dt
 if(opt.hints&&wait>[240,420,600][hintTime]){msg([current(s).hint,'Xem sơ đồ bằng M, chọn Đi tới dấu vàng.',current(s).puzzle?.clues[1]||current(s).hint][hintTime++],6)}
 const warning=enemy.tick(dt,s,p,{running:sprint&&moving,hidden:hiding,mirror:mirroring,easy:opt.easy,noise})
 if(warning&&!moving)eventAct('listen')
 text('#danger',warning|| (mirroring?(touch?'Soi gương':'Soi gương · G để hạ'):hiding?(touch?'Đang nấp':'Đang nấp · X để ra'):p.crouch?'Đi khom':''))
}
function render(dt){
 const base=house.height(p.x,p.z,p.floor),eye=house.eye(p.x,p.z,p.floor)
 const y=base+eye*(p.crouch?.68:1)+(opt.bob?.022*Math.sin(wave*2):0)
 camera.position.set(p.x,y,p.z);camera.rotation.set(p.pitch,p.yaw,0,'YXZ')
 lamp(p,now,wave,s.sanity<20?1:0);house.update(dt,p,s);shelter(p.z<9.9)
 renderer.render(scene,camera)
 if(mirroring)drawMirror(scene,camera)
 if(mode!=='play')return
 marker()
 const ctx=context(),extra=supply(),support=extra?' &nbsp; <kbd>R</kbd> '+extra[3]:''
 const hint=ctx?'<kbd>E</kbd> '+ctx.title:auto?'<kbd>H</kbd> Dừng bước':opt.guide?'<kbd>H</kbd> Đi tới dấu vàng':''
 const prompt=hint+support
 html('#action',touch?prompt.replace('>H<','>Dẫn đường<').replace('>E<','>Xem<').replace('>R<','>Nhặt<'):prompt)
 if(now>until)text('#message','')
 const stats=meters(s);if(stats!==subtitle){subtitle=stats;$('#status').innerHTML=stats}
 $('#glass').style.setProperty('--hurt',s.sanity<40?'17vh':'0')
}
function loop(t){
 requestAnimationFrame(loop)
 const dt=Math.min(.1,Math.max(0,(t-lastTime)/1000));lastTime=t
 if(document.hidden)return
 if(session&&mode==='play'){
  now+=dt;travel(dt);if(mode==='play')render(dt)
 }else if(session&&mode==='puzzle'){
  const w=enemy.tick(dt,s,p,{protectedView:true,hidden:hiding,mirror:mirroring,easy:opt.easy})
  if(w&&$('#wrong')&&!$('#wrong').textContent)text('#wrong',w)
 }else if(mode==='inspect'||mode==='end'||mode==='gallery')paintFilm(t)
}
window.addEventListener('keydown',e=>{
 const k=e.code
 if(e.repeat)return
 if(mode!=='play'){
  if(k==='Escape'){e.preventDefault();back?.()}
  else if(mode==='journal'&&(k==='KeyM'||k==='KeyJ'))resume()
  else if((k==='KeyE'||k==='Enter')&&['intro','inspect','tape','death'].includes(mode)&&!e.target.closest('button')){e.preventDefault();page.querySelector('.primary')?.click()}
  return
 }
 if(e.ctrlKey||e.metaKey||e.altKey)return
 if(k.startsWith('Arrow')||k==='Space')e.preventDefault()
 keys[k]=true;press(k)
})
window.addEventListener('keyup',e=>delete keys[e.code])
window.addEventListener('blur',()=>{keys={};stick=[0,0];save()})
window.addEventListener('pagehide',save)
document.addEventListener('visibilitychange',()=>{if(document.hidden&&session){save();if(mode==='play')pause()}})
let drag
world.onpointerdown=e=>{if(mode==='play'&&!document.pointerLockElement){drag=[e.clientX,e.clientY,0];world.setPointerCapture(e.pointerId)}}
world.onpointermove=e=>{
 if(mode!=='play'||!drag&&!document.pointerLockElement)return
 let dx=e.movementX,dy=e.movementY
 if(drag){dx=e.clientX-drag[0];dy=e.clientY-drag[1];drag=[e.clientX,e.clientY,drag[2]+Math.abs(dx)+Math.abs(dy)]}
 if(!auto){p.yaw-=dx*.004;p.pitch=clamp(p.pitch-dy*.004,-1.35,1.35)}
}
world.onpointerup=e=>{
 if(mode==='play'&&drag?.[2]<5&&e.pointerType==='mouse')world.requestPointerLock?.()?.catch(()=>msg('Kéo chuột để nhìn.'))
 drag=null
}
world.onpointercancel=()=>drag=null
hud.onclick=e=>{const k=e.target.closest('button')?.dataset.key;if(k)press(k)}
const pad=$('#pad')
pad.onpointerdown=e=>{pad.setPointerCapture(e.pointerId);pad.onpointermove(e)}
pad.onpointermove=e=>{
 if(!pad.hasPointerCapture(e.pointerId))return
 const rect=pad.getBoundingClientRect()
 stick=[clamp((e.clientX-rect.left-56)/42,-1,1),clamp((e.clientY-rect.top-56)/42,-1,1)]
 pad.firstChild.style.transform=`translate(${stick[0]*30}px,${stick[1]*30}px)`
}
pad.onlostpointercapture=()=>{stick=[0,0];pad.firstChild.style.transform=''}
menuScreen()
requestAnimationFrame(loop)

