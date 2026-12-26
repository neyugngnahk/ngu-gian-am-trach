import {mountSim} from './guards.js'
import {minh} from './minh.js'
import {createStage} from './stage.js'
import {propSVG} from './props.js'
const $=id=>document.getElementById(id), $$=q=>[...document.querySelectorAll(q)]
const [cast,threats,order,rigs,prompts]=await Promise.all(['cast','threats','order','rig','prompts'].map(k=>fetch(k+'.json').then(r=>r.json())))
const names=['','Đặng Nhật Minh','Đặng Văn Khải','Đặng Văn Thọ','Đặng Quốc Hưng','Đặng Thu Thảo','Đặng Công Tước','Đặng Công Hào','Quỷ Trùng','Đặng Công Tín','Thị Lụa','Mận','Ông Đồ Cẩn','Thầy Bảy','Lão Quản Gia','Đặng Công Phúc','Đặng Thị Sen','Mẹ Minh']
const roles=['','Người chơi · 2026','Người chú · 2026','Ông nội · Tư liệu','Người cha · 1996','Con gái Khải · 2026','Gia chủ · 1906','Song sinh · Người','Hào · Dạng quỷ','Người bị xích','Mợ Hai · 1906','Nhân chứng · 1906','Lang y · 1906','Thầy Bày · 1906','Người giữ bếp','Ảnh thờ','Ảnh tư liệu','Tin nhắn thoại']
const data=[...minh,...cast,...threats].map(a=>({...a,who:a.id.slice(0,2)})).sort((a,b)=>a.who-b.who)
const by=Object.fromEntries(data.map(a=>[a.id,a])), people=Object.keys(rigs).concat('15','16','17').sort()
const actions=k=>data.filter(a=>a.who===k),label=ch=>ch==='0'?'Mở đầu':ch==='K'?'Kết thúc':'Chương '+ch
const folder='../.agents/skills/ngu-gian-am-trach-lookdev/', anchors=['01_Exterior_SanGieng','02_FPS_GianGiua_CotTran','03_Char_DangNhatMinh','04_Char_QuyTrung_Hao','05_Char_ThiLua_MoHai'].map(x=>folder+'assets/Lookdev_'+x+'.jpg')
const anchor={'01':2,'08':3,'10':4},solo=k=>'../renders_characters/'+rigs[k].solo
const rooms=['','05_FPS_ChaiTay_Bep','06_FPS_ChaiDong_BuongTheu','07_FPS_GianTa_PhongThuoc','08_FPS_GianHuu_BuongGiam','09_FPS_GianGiua_CotTran','04_FPS_Attic_GacMai','04b_FPS_GacXep','10_Basements_Cutaway']
function room(a){
 const p=a.place.toLowerCase()
 if(/nhà thảo|nhà riêng/.test(p))return ''
 const r=/hiên/.test(p)?5:/huyệt|hầm bếp/.test(p)?8:/gác mái/.test(p)?6:/gác xép/.test(p)?7:/gian tả|thuốc/.test(p)?3:/gian hữu|giam/.test(p)?4:/thêu|chái đông/.test(p)?2:/chái tây|bếp/.test(p)?1:/gian giữa|gian thờ|hương án/.test(p)?5:/sân|hiên|giếng/.test(p)?0:a.ch==='K'?5:+a.ch
 if(r===0)return anchors[0]
 if(r===5&&a.mode!=='Ký ức')return anchors[1]
 return '../renders_v2/'+rooms[r]+'.png'
}
const code=k=>String(k).padStart(2,'0'),esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const fold=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replaceAll('đ','d')
let tab=0,act=by[location.hash.slice(1)]||by['10L'],chapter=Math.max(0,order.findIndex(o=>o.ids.includes(act.id))),track=null
const key='ngat.director.v1', statuses=['Chờ duyệt','Đã duyệt','Cần sửa']
let reviews={}
try{reviews=JSON.parse(localStorage.getItem(key)||'{}')}catch{}
const status=a=>reviews[a.id]?.status||0
function save(update){
 reviews[act.id]={...reviews[act.id],...update}
 try{localStorage.setItem(key,JSON.stringify(reviews))}catch{toast('Không lưu được trên máy. Hãy xuất JSON trước khi đóng.')}
 score()
}
function score(){$('score').textContent=data.filter(a=>status(a)===1).length+'/'+data.length}
let timeout
function toast(msg){$('toast').textContent=msg;$('toast').style.display='block';clearTimeout(timeout);timeout=setTimeout(()=>$('toast').style.display='',2700)}
const faces=['','Face_NhatMinh_v2','Face_VanKhai_v2','Face_VanTho','Face_QuocHung_v2','Face_ThuThao','Face_CongTuoc','B1_CongHao_v2_face','B1_QuyTrung_face','','B1_ThiLua_face','B1_Man_v2_face','Face_DoCan','Face_ThayBay_v2','B2_QuanGia_face']
const photo=k=>k in rigs?'<img alt="" class="'+(anchor[k]?'':'solo')+'" src="'+(faces[+k]?'../renders_characters/'+faces[+k]+'.png':solo(k))+'">':'<span class="portrait">'+propSVG(actions(k)[0],.5)+'</span>'
const take=(a,attr='open')=>'<button class="take '+(a===act?'active':'')+'" data-'+attr+'="'+a.id+'"><span class="mono">'+a.id+'</span><b>'+a.name+'</b><i>'+['','✓','↺'][status(a)]+'</i></button>'
function sidebar(){
 const q=fold($('search').value.trim())
 $('cast').innerHTML=people.map(k=>{
 const entries=actions(k), matches=fold(names[+k]+' '+roles[+k]+' '+k).includes(q)
 const result=q?entries.filter(a=>fold([a.name,a.place,a.id,a.mode].join(' ')).includes(q)):[]
 if(!matches&&!result.length)return ''
 return (!q&&k==='15'?'<div class="divider">QUA TƯ LIỆU</div>':'')+'<button data-person="'+k+'" class="person '+(act.who===k?'active':'')+'">'+photo(k)+'<div><b>'+names[+k]+'</b><small>'+entries.length+' '+(entries.length===1?'cảnh':'động tác')+'</small></div></button>'+result.map(a=>take(a)).join('')
 }).join('')||'<p class="empty">Không có cảnh phù hợp.</p>'
}
$('search').oninput=sidebar
let fps=false,stage,rig,token=0,t=0,playing=false,loop=false,last=0,angle=0,zoom=1,sil=false,objectOnly=false
try{stage=createStage($('model'))}catch(e){console.warn('Không có WebGL 2',e)}
const marks=[0,.3,.65,1],beats=['Lấy đà','Vào thế','Điểm nhấn','Kết nhịp']
function stop(){playing=false;$('play').textContent='▶'}
function play(){
 if(playing){stop();return}
 if(t===1)t=0
 playing=true;last=performance.now();$('play').textContent='Ⅱ'
}
function tick(now){
 if(playing&&tab===0){
  t=Math.min(1,t+(now-last)/1000*parseFloat($('speed').value)/act.duration);last=now;paint()
  if(t===1){
   if(loop)t=0
   else if(track&&order[chapter].ids[track.pos+1]){track.pos++;go(order[chapter].ids[track.pos],0,true)}
   else stop()
  }
 }
 requestAnimationFrame(tick)
}
requestAnimationFrame(tick)
function paint(){
 const a=act,k=a.who,scene=$('scene'),disc=!objectOnly&&!sil&&a.id==='10L',showRig=!!(rig&&!objectOnly)
 scene.className='scene'+(fps?' pov':'')+(sil?' sil':'')+(a.mode==='Ký ức'||(a.mode==='AI'&&['13','14'].includes(k))?' old':'')
 const bg=scene.querySelector('.back'),prop=scene.querySelector('.prop')
 scene.dataset.shot=a.id
 scene.style.setProperty('--progress',t)
 bg.style.transform='scale('+(1.04+t*.07)+') translateX('+(-t*1.6)+'%)'
 const fading=a.motion==='fade'&&!['10H','05G'].includes(a.id)?1-Math.max(0,t-.42)*1.64:1
 $('reflection').className=disc?'reflection disc':'reflection'
 $('reflection').style.opacity=a.id==='10H'?Math.min(1,Math.abs(t-.56)*16):fading
 $('reflection').style.display=objectOnly?'none':''
 $('model').style.display=showRig?'':'none'
 if(showRig)stage.paint(rig,a,t,angle,sil,zoom*(disc?(1.61-.45*t):1),fps)
 prop.className='prop'+(objectOnly?' big':'')
 prop.style.display=disc||(!objectOnly&&a.prop==='none')?'none':''
 prop.innerHTML=propSVG(a,t)
 if(objectOnly)prop.style.transform='scale('+(.88+.13*Math.sin(Math.PI*t))+') rotate('+(-6+10*t)+'deg)'
 else prop.style.transform=''
 const phase=t<.3?0:t<.65?1:t<.88?2:3
 $('caption').textContent=a.beats[phase]
 $('scrub').value=t*1000
 $('time').textContent=(t*a.duration).toFixed(1)+' / '+a.duration.toFixed(1)+' s'
 $$('.frame').forEach((b,j)=>b.classList.toggle('active',j===phase))
}
function stills(){
 const prev=t
 for(let i=0;i<4;i++){
  t=marks[i];paint()
  const scene=$('scene').cloneNode(true)
  scene.removeAttribute('id')
  const reflected=scene.querySelector('#reflection');reflected.removeAttribute('id')
  reflected.classList.add('reflection')
  const c=scene.querySelector('canvas');c.removeAttribute('id')
  if(rig&&!objectOnly){const w=420,h=Math.round(w*c.height/c.width);c.width=w;c.height=h;c.getContext('2d').drawImage($('model'),0,0,w,h)}
  $('frame'+i).replaceChildren(scene)
 }
 t=prev;paint()
}
async function load(auto){
 const turn=++token,k=act.who,scene=$('scene')
 const url=room(act)
 scene.querySelector('.back').style.backgroundImage=url?'url("'+url+'")':'radial-gradient(#655541,#151d22)'
 scene.querySelector('.fallback')?.remove()
 $('fps').hidden=k!=='01'||!stage
 $('fps').classList.toggle('active',fps)
 $('view').textContent=objectOnly?'Xem dáng 3D':'Cận vật'
 $('view').hidden=!(k in rigs)
 ;['zoom','sil'].forEach(x=>$(x).hidden=objectOnly||fps)
 $('sil').classList.toggle('active',sil);$('zoom').classList.toggle('active',zoom>1)
 $('slate').textContent=act.id+'  /  '+(objectOnly?act.mode+' · Cận vật':fps?'Góc nhìn Minh':act.id==='10L'?'Qua gương · 3D':'Dáng diễn 3D') 
 paint()
 if(!objectOnly&&!rig&&stage){
  try{const model=await stage.load(k);if(turn!==token)return;rig=model}catch(e){console.warn(e)}
 }
 if(turn!==token)return
 if(!objectOnly&&!rig){
  $('slate').textContent=act.id+' · Ảnh tĩnh, thiếu WebGL hoặc GLB'
  $('reflection').insertAdjacentHTML('beforeend','<img class="fallback" src="'+(anchors[anchor[k]]||solo(k))+'">')
 }
 stills()
 if(auto&&!playing)play()
}
function jump(id,why,attr='open'){return '<button class="jump" data-'+attr+'="'+id+'"><strong>'+id+' · '+by[id].name+'</strong><small>'+why+'</small></button>'}
function decision(){
 $('decision').innerHTML='<div class="row"><b class="cap">Duyệt cảnh '+act.id+'</b><small>Lưu cục bộ</small></div><div class="verdict">'+statuses.map((s,i)=>'<button class="'+(status(act)===i?'active':'')+'" data-status="'+i+'">'+s+'</button>').join('')+'</div><textarea id="memo" aria-label="Ghi chú" placeholder="Ghi chú về dáng, nhịp, ánh sáng…">'+esc(reviews[act.id]?.memo||'')+'</textarea>'
 $('memo').oninput=e=>save({memo:e.target.value})
}
function board(auto){
 const a=act,k=a.who,entries=track?order[chapter].ids.map(id=>by[id]):actions(k)
 $('head').innerHTML='<div><div class="tags"><strong>'+names[+k]+'</strong> / '+label(a.ch)+' / '+a.place+'</div><h1>'+a.name+' <span>· '+a.mode+'</span></h1></div><button data-tab="3">Lookdev ↗</button>'
 $('frames').innerHTML=marks.map((m,i)=>'<button class="frame" data-frame="'+i+'"><div class="still"><div id="frame'+i+'" style="height:100%"></div><span class="mono">0'+(i+1)+'　'+(a.duration*m).toFixed(2)+'s</span></div><p>'+a.beats[i]+'</p></button>').join('')
 $('duration').textContent=a.duration.toFixed(1)+' s · '+Math.round(a.duration*24)+' hình @ 24 fps'
 $('details').innerHTML=[['Máy quay đích',a.camera],['Âm thanh dự kiến',a.cue],['Ánh sáng & hiệu ứng',a.fx],['Điểm cần duyệt',a.note]].map(([title,s])=>'<div><b class="cap">'+title+'</b><p>'+s+'</p></div>').join('')
 
 $('details').nextElementSibling?.remove()
 $('details').insertAdjacentHTML('afterend','<p class="info">Nguồn '+a.src+' · Nhịp và tư thế là đề xuất. Mô hình minh họa cơ thể, tranh khắc chỉ đạo cụ. Đối chiếu máy quay đích khi dựng cảnh. Kéo ngang để xoay dáng.</p>')
 $('list').previousElementSibling.firstElementChild.textContent=track?'Tuyến '+label(order[chapter].ch):'Hành động'
 $('count').textContent=(entries.indexOf(a)+1)+' / '+entries.length
 $('list').innerHTML=(track?'<button data-open="'+a.id+'">↩ Về danh sách vai</button>':'')+entries.map(s=>take(s,track?'seq':'open')).join('')
 const current=$('list').querySelector('.active')
 if(current)$('list').scrollTop=current.offsetTop-$('list').firstElementChild.offsetTop-$('list').clientHeight*.4
 decision()
 $('branch').innerHTML='<div class="row"><b class="cap">Chuyển trạng thái</b><a href="#" data-tab="1">Sơ đồ ↗</a></div><p>'+a.enter+'</p>'+a.next.map(([id,why])=>jump(id,why)).join('')+(a.next.length?'':'<p>Khép cảnh.</p>')
 load(auto)
}
$('play').onclick=play;$('loop').onclick=()=>{$('loop').classList.toggle('active',loop=!loop)}
$('scrub').oninput=e=>{stop();t=e.target.value/1000;paint()}
$('sil').onclick=()=>{sil=!sil;load(false)}
$('zoom').onclick=()=>{zoom=zoom===1?1.55:zoom===1.55?2.1:1;load(false)}
$('fps').onclick=()=>{fps=!fps;objectOnly=false;sil=false;load(false)}
$('view').onclick=()=>{fps=false;objectOnly=!objectOnly;sil=false;load(false)}
$('full').onclick=()=>document.fullscreenElement?document.exitFullscreen():$('screen').requestFullscreen()
$('reflection').onpointerdown=e=>{
 if(fps)return
 const start=e.clientX,base=angle,el=$('reflection');el.setPointerCapture(e.pointerId)
 el.onpointermove=ev=>{angle=base+(ev.clientX-start)*.014;paint()}
 el.onlostpointercapture=()=>{el.onpointermove=null;stills()}
}
new ResizeObserver(()=>{if(!tab)paint()}).observe($('screen'))
const titles=['Diễn hoạt','Trạng thái','Theo chương','Lookdev']
function continuity(a){
 const sequence=order.find(o=>o.ids.includes(a.id))
 if(!sequence)return ''
 const j=sequence.ids.indexOf(a.id),neighbors=[sequence.ids[j-1],sequence.ids[j+1]]
 return '<div class="box"><b class="cap">Nối cảnh · '+sequence.title+'</b><div class="pool">'+neighbors.map((id,i)=>id?jump(id,(i?'Tiếp sau · ':'Ngay trước · ')+names[+by[id].who],'node'):'').join('')+'</div></div>'
}
function graph(){
 const a=act,k=a.who,ai=['08','10','13','14'].includes(k)
 const edges=data.flatMap(x=>x.next.filter(([dest])=>dest===a.id).map(([,why])=>jump(x.id,why,'node')))
 const right=a.next.map(([id,why])=>jump(id,why,'node'))
 $('head').innerHTML='<div><div class="tags">SƠ ĐỒ CHUYỂN TRẠNG THÁI / '+roles[+k]+'</div><h1>'+names[+k]+'</h1></div><button data-tab="0">▶ Xem cảnh</button>'
 $('other').innerHTML='<p>Chọn một nhánh để mô phỏng sự kiện. Mũi tên đi từ trái sang phải. Chuyển cảnh theo kịch bản và trạng thái AI được ghi riêng.</p><div class="connections"><div><b class="cap">Từ trạng thái · '+edges.length+'</b>'+ (edges.join('')||'<p class="empty">Vào từ kịch bản.</p>')+'</div><div class="box focus"><b class="cap">'+a.id+' / '+a.mode+'</b><h2>'+a.name+'</h2><p>'+a.enter+'</p><p>'+a.cue+'</p><button data-open="'+a.id+'">▶ Duyệt bốn nhịp</button></div><div><b class="cap">Chuyển đến · '+right.length+'</b>'+(right.join('')||'<p class="empty">Khép cảnh theo kịch bản.</p>')+'</div></div><p class="info">'+a.src+' · '+a.note+'</p>'+
 (ai?'<div class="box" id="sim"></div><div class="box"><b class="cap">Bộ điều phối · GP §5</b><h3>Tuần → Nghi ngờ → Truy đuổi → Lục soát → Rút</h3><p>Thấy rõ hơn 1 giây mới đuổi. Mất dấu 3 giây thì tìm hai chỗ gần nhất, không lục cùng chỗ liên tiếp. Nhớ chỗ nấp dùng quá hai lần. Sau 20 giây không thấy thì rút. Sau đuổi có ít nhất 3 phút yên. Khi giải đố cận cảnh chỉ cảnh báo, không bắt.</p><p>'+({'08':'Quỷ Trùng · 2,8 m/s. Đèn 7 m, chạy 10 m, khom 2 m. Gõ móng trước cú lao. Bị bắt chỉ tải lại mốc lưu.','10':'Ngoại lệ Lụa · Thấy đèn trong 5 m. Chỉ đổi chỗ 2 m khi khuất mắt. Nhìn trực tiếp quá 2 giây mới lao, gương không tính.','13':'Thầy Bảy · 2,7 m/s. Tầm nhìn 6 m, nghe chạy 8 m. Tiếng tụng dừng khi lắng nghe.','14':'Quản Gia · 2,4 m/s. Quét đèn 4 m, nghe sành vỡ 5 m. Tai trái điếc.'})[k]+'</p></div>':'')+
 continuity(a)+'<div class="box"><b class="cap">Chọn trạng thái bất kỳ</b><div class="pool">'+actions(k).map(x=>take(x,'node')).join('')+'</div></div>'
 if(ai)mountSim($('sim'),k)
}
const goods=['Trâm gỗ','Gương và mật thư','Toa Ngũ Vị','Gói thuốc dư','Gỗ khắc','Đủ 5 băng','Trang 1','Trang 2','Trang 3']
let inventory=[true,false,true,false,false,true,false,false,false]
function endings(){
 const truth=inventory.slice(0,6).every(Boolean),secret=inventory.slice(6).every(Boolean)
 $('routes').innerHTML=['Mệnh Nối Mệnh','Hỏa Thiêu Âm Trạch','Nghịch Trận','Mượn Xác'].map((title,i)=>{
 const locked=i===2&&!truth||i===3&&!secret
 return '<button data-'+(locked?'open="01ZC"':'chapter="'+(6+i)+'"')+'>'+title+' · '+(locked?(i===2?'Mực không bám':'Khế trống'):'Mở ↗')+'</button>'
 }).join('')
}
function timeline(){
 const o=order[chapter]
 $('head').innerHTML='<div><div class="tags">'+label(o.ch)+' / '+o.ids.length+' cảnh nối tiếp</div><h1>'+o.title+'</h1></div><button class="solid" data-seq="'+o.ids[0]+'">▶ Phát tuyến</button>'
 $('other').innerHTML='<div class="modes">'+order.map((r,i)=>'<button class="pick '+(i===chapter?'active':'')+'" data-chapter="'+i+'">'+(i<6?label(r.ch):r.title)+'</button>').join('')+'</div><div class="box"><b class="cap">'+(o.ch==='K'?'Điều kiện':'Điều người chơi tin')+'</b><p>'+o.belief+'</p><b class="cap">'+(o.ch==='K'?'Hệ quả':'Hé lộ')+'</b><p>'+o.reveal+'</p></div><details '+(chapter>=5?'open':'')+'><summary>Thử điều kiện bốn kết thúc ở hương án</summary><p class="info">Chọn vật trong túi để xem nhánh nào khả dụng. Các thẻ chương phía trên luôn mở để duyệt.</p><div class="check">'+goods.map((s,i)=>'<label><input type="checkbox" data-item="'+i+'" '+(inventory[i]?'checked':'')+'> '+s+'</label>').join('')+'</div><div class="modes" id="routes"></div></details><p class="info">Bản dựng thử có nhánh nhặt vật tùy chọn. Cảnh qua ảnh, thư và băng dùng cận vật. Nhấn phát để tự nối cảnh trong tuyến. Hiệu ứng âm thanh được mô tả bằng chữ.</p><div class="grid">'+o.ids.map((id,i)=>{
 const s=by[id],url=room(s)
 return '<button class="tile" data-seq="'+id+'">'+(url?'<img alt="" src="'+url+'">':'')+'<div><small>'+code(i+1)+' / '+names[+s.who]+' · '+s.mode+'</small><h3>'+s.name+'</h3><p>'+s.beats[2]+'</p><small>'+id+' · '+s.duration+' s</small></div></button>'
 }).join('')+'</div>'
 endings()
}
function promptFor(a,i){
 let base=prompts[a.who]||'Northern Vietnamese folk horror. Period evidence insert only. Do not invent a visible character.'
 if(/^12[A-F]$/.test(a.id))base=base.replace('spectral/spirit form','living physician').replace('pale faintly cool spectral skin (#C2B9AF)','warm living skin').replace(/; subtle eerie spectral detail:.*?Traditional dark/,'. No thread or marks on lips. Traditional dark')
 if(/^10[AB]$/.test(a.id))base=base.replace(/tragic bride ghost.*?Authentic 1906/,'living young woman). Hair bound in a traditional head wrap, healthy unmarked neck, warm skin. Authentic 1906')
 const indirect=['Âm thanh','Vật chứng'].includes(a.mode)||+a.who>=15
 const staging=({'10A':'Only fingers and fabric in the narrow slit. No face or identifiable recipient.', '10B':'Show the memory inside the bronze reflection only.', '11A':'Only the hand and hairpin are visible above rice.', '11G':'Show the light slit and prop alone.', '14I':'Only the adult hand and jar lid are visible. Exclude children.', '04G':'Static silhouette through the floorboards only.', '02B':'1996 voice, no visible actor.', '02C':'Keep the door closed, the speaker invisible.'})[a.id]||''
 const note=staging+' Shot '+a.id+' • '+a.place+' • '+a.mode+'. '+a.camera+' '+a.beats[i]+' '+a.fx+' '+(indirect?'Exclude the live actor, show only the specified evidence or environment. ':'')+(a.mode==='Ký ức'||(a.mode==='AI'&&['13','14'].includes(a.who))?'1906 environment: new dark ironwood, clean ivory limewash, polished brick, warm peanut oil lamps, no modern artifacts. ':'')+'No typography or UI.'
 return base.includes('Negative prompt:')?base.replace('Negative prompt:',note+'\n\nNegative prompt:'):base+' '+note
}
function lookdev(){
 const k=act.who
 $('head').innerHTML='<div><div class="tags">MASTER PROMPT BIBLE / 05 ẢNH MẪU</div><h1>Chuẩn hình ảnh</h1></div><button data-open="'+act.id+'">↩ '+act.id+'</button>'
 $('other').innerHTML='<div class="anchors">'+anchors.map((src,i)=>'<button data-image="'+i+'"><img src="'+src+'" alt=""><span>'+['Sân Giếng','Cột Trấn','Nhật Minh','Quỷ Trùng','Thị Lụa'][i]+'</span></button>').join('')+'</div><div class="box"><b class="cap">'+act.id+' · '+names[+k]+' / '+act.name+'</b><div class="row"><h2>Prompt theo nhịp</h2><select id="keyPose" aria-label="Chọn nhịp">'+beats.map((s,i)=>'<option value="'+i+'">'+(i+1)+' · '+s+'</option>').join('')+'</select></div><textarea id="prompt" readonly aria-label="Prompt tạo hình"></textarea><div class="row"><button id="copy" class="solid">Sao chép prompt</button>'+(k in rigs?'<a href="'+solo(k)+'" target="_blank">PNG hình khối gốc ↗</a>':'<small>Vai tư liệu, không có GLB.</small>')+'</div></div>'+
 '<div class="box"><b class="cap">Quy tắc duyệt</b><p>Chỉ Quỷ Trùng mặc áo huyết dụ #5E1017. Bớt giọt nước sau gáy trái chỉ ở Tín, Hưng, Minh, Thảo trong 14 mẫu. Giữ xương mặt Hào – Tín và Hưng – Minh. Lụa mặc áo tứ thân nâu, yếm sen, quần lĩnh đen. Quỷ không sừng, không cánh. Thảo và Mận luôn an toàn trong hình, không thương tích hay bạo lực.</p><p>Ưu tiên ảnh mẫu cho chất liệu. Dáng diễn xem trên GLB gốc. Trăng bạc #7F95AB đối ánh đèn #E0903E. Khi về 1906, dùng lim mới, vôi ngà sạch, dầu lạc ấm. Màu của bản dựng chỉ để phân biệt thời đoạn.</p><p>Cốt truyện v2 và gameplay quyết định thứ tự. Bản đánh giá GDD dùng để đối chiếu phiên bản cũ. Thầy Bày và Thầy Bảy là cùng vai 13. Sen chỉ ở tư liệu. Tương lai Thảo sau hỏa hoạn, nguyên nhân Thọ mất, việc hiện hình Thảo và số phận Hào sau Nghịch Trận còn để duyệt.</p><div class="refs">'+Object.entries({'CT · Cốt truyện':'cot-truyen-v2.docx','GP · Gameplay':'toi-uu-gameplay.docx','NV · Nhân vật':'thiet-ke-nhan-vat.docx','HS · Concept':'ho-so-concept-nhan-vat.docx','KT · Kiến trúc':'thiet-ke-can-nha.docx','BT · Năm băng':'thoai-5-cuon-bang.docx','Dòng thời gian':'cot-truyen-v2-xem-nhanh.html','Đánh giá cũ':'danh-gia-GDD-Ngu-Gian-Am-Trach.html','Dàn mẫu':'thiet-ke-nhan-vat-3d.html','Không gian':'thiet-ke-ngugian-3d.html'}).map(([name,path])=>'<a href="../'+path+'" target="_blank">'+name+' ↗</a>').join('')+'<a href="'+folder+'references/master-prompt-bible.md" target="_blank">MP · Bible ↗</a><a href="'+folder+'SKILL.md" target="_blank">$ngu-gian-am-trach-lookdev ↗</a></div></div>'
 $('keyPose').onchange=()=>$('prompt').value=promptFor(act,+$('keyPose').value)
 $('keyPose').value=String(t<.3?0:t<.65?1:t<.94?2:3);$('keyPose').onchange()
 $('copy').onclick=async()=>{try{await navigator.clipboard.writeText($('prompt').value);toast('Đã sao chép prompt')}catch{$('prompt').select();toast('Nhấn Ctrl+C để sao chép')}}
}
function go(id,n=0,auto=false){
 stop();token++
 if(id!==act.id||tab!==n){rig=null;if(id!==act.id)t=0;zoom=1;angle=0;sil=false}
 act=by[id];tab=n;fps=!!stage&&act.who==='01'&&(track!==null||id==='01A')
 history.replaceState(null,'','#'+id)
 objectOnly=['Âm thanh','Vật chứng'].includes(act.mode)||+act.who>=15||['11A','11G','14I','10A','07D','07E','05A','03A'].includes(id)
 $('tabs').innerHTML=titles.map((s,i)=>'<button data-tab="'+i+'" class="'+(i===tab?'active':'')+'">'+s+'</button>').join('')
 $('board').hidden=tab!==0;$('other').hidden=tab===0
 sidebar()
 if(!tab)board(auto)
 else if(tab===1)graph()
 else if(tab===2)timeline()
 else lookdev()
 const picked=$('cast').querySelector('.person.active')
 if(picked&&innerWidth<=720)$('cast').scrollLeft=picked.offsetLeft-20
 else if(picked){const side=$('actors');if(picked.offsetTop<side.scrollTop||picked.offsetTop+picked.offsetHeight>side.scrollTop+side.clientHeight)side.scrollTop=picked.offsetTop-side.clientHeight*.5}
 window.scrollTo(0,0)
}
function modal(html){stop();$('dialogBody').innerHTML=html;$('modal').showModal()}
$('close').onclick=()=>$('modal').close()
$('reviews').onclick=()=>{
 modal('<h2>Phiếu duyệt</h2><p>Ghi chú lưu theo trình duyệt và địa chỉ này. Xuất JSON để gửi lại hoặc lưu bản sao.</p><div class="modes" style="margin-top:14px">'+statuses.map((s,i)=>'<button data-filter="'+i+'">'+s+' · '+data.filter(a=>status(a)===i).length+'</button>').join('')+'</div><div id="filtered"></div>')
 filter(0)
}
function filter(i){
 $$('#dialogBody .modes button').forEach((b,j)=>b.className=j===i?'solid':'')
 $('filtered').innerHTML=data.filter(a=>status(a)===i).map(a=>jump(a.id,names[+a.who]+' · '+esc(reviews[a.id]?.memo||a.mode))).join('')||'<p>Chưa có cảnh ở nhóm này.</p>'
}
$('export').onclick=()=>{
 const bundle={project:'Ngũ Gian Âm Trạch',revision:'0edbb60 · storyboard 1',date:new Date().toISOString(),fps:24,marks,order,shots:data.map(a=>({...a,character:names[+a.who],review:statuses[status(a)],memo:reviews[a.id]?.memo||''}))}
 const link=document.createElement('a')
 link.href=URL.createObjectURL(new Blob([JSON.stringify(bundle,null,2)],{type:'application/json'}));link.download='NGAT-duyet-dien-xuat.json';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),3000)
}
document.addEventListener('change',e=>{if(e.target.dataset.item!==undefined){inventory[+e.target.dataset.item]=e.target.checked;endings()}})
document.addEventListener('click',e=>{
 const el=e.target.closest('[data-tab],[data-open],[data-person],[data-node],[data-chapter],[data-seq],[data-status],[data-frame],[data-filter],[data-image]')
 if(!el)return
 e.preventDefault()
 const d=el.dataset
 if(d.filter!==undefined){filter(+d.filter);return}
 if(d.image!==undefined){modal('<img src="'+anchors[+d.image]+'" alt="Ảnh chuẩn">');return}
 if(d.status!==undefined){save({status:+d.status});decision();$('list').querySelector('.active i').textContent=['','✓','↺'][+d.status];return}
 if(d.frame!==undefined){stop();t=marks[d.frame];paint();return}
 $('modal').close();track=null
 if(d.tab!==undefined){
  if(d.tab==='2'){const j=order.findIndex(x=>x.ids.includes(act.id));chapter=j<0?(Number(act.ch)||0):j}
  go(act.id,+d.tab)
 }else if(d.person){
  $('search').value=''
  const first=({'10':'10L','02':'02E','03':'03B','04':'04B','05':'05B','06':'06A','13':'13D'})[d.person]
  go(first||actions(d.person)[0].id,tab===2?0:tab)
 }else if(d.chapter!==undefined){chapter=+d.chapter;go(order[chapter].ids[0],2)}
 else if(d.seq){track={pos:order[chapter].ids.indexOf(d.seq)};t=0;go(d.seq,0,true)}
 else if(d.node)go(d.node,1)
 else if(d.open){$('search').value='';go(d.open)}
})
document.addEventListener('keydown',e=>{
 if(tab||$('modal').open||/TEXTAREA|INPUT|SELECT/.test(e.target.tagName))return
 if(e.code==='Space'&&e.target.tagName!=='BUTTON'){e.preventDefault();play()}
 if(['ArrowRight','ArrowLeft'].includes(e.key)){stop();t=Math.min(1,Math.max(0,t+(e.key==='ArrowRight'?1:-1)/(24*act.duration)));paint()}
})
score();go(act.id)

