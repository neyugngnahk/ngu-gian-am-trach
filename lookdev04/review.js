'use strict'
const $=id=>document.getElementById(id)
const dlg=document.querySelector('dialog'),slider=dlg.querySelector('input')
const titles={exterior:'Sân Giếng',shrine:'Gian Giữa'}
const observations={
 exterior:'Mái có chỗ vỡ lộ nan, sân có nước đọng và lối đất ngoài cổng. Hàng gạch và rìa vũng nước vẫn đều hơn mẫu.',
 shrine:'Vân lim nứt, bảy vòng dây và ánh nến cạnh bát hương đã rõ hơn. Dáng hạc, khung cửa và độ sâu của vách còn khác mẫu.'
}
const labels=['Concept gốc','Bản 03','Bản 04']
function tag(name,txt,cls){
 const el=document.createElement(name)
 if(txt!==undefined)el.textContent=txt
 if(cls)el.className=cls
 return el
}
function picture(src,desc,open,badge){
 const b=tag('button',undefined,'pic')
 b.setAttribute('aria-label',desc)
 const img=tag('img')
 img.src=src;img.alt=desc;b.append(img)
 if(badge)b.append(tag('span',badge))
 b.onclick=open
 return b
}
function move(){
 $('stage').style.setProperty('--cut',slider.value+'%')
 slider.setAttribute('aria-valuetext',slider.value+'% ảnh bên trái')
}
slider.oninput=move
$('close').onclick=()=>dlg.close()
dlg.onclick=e=>{
 const r=dlg.getBoundingClientRect()
 if(e.target===dlg&&(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom))dlg.close()
}
function openImage(title,file,refs,ref=0){
 dlg.classList.toggle('single',!refs)
 $('name').textContent=title
 $('base').src=$('fileLink').href=file
 $('base').alt=title
 $('fileLink').textContent=refs?'Bản 04 ↗':'Mở ảnh đầy đủ ↗'
 function switchRef(i){
  $('front').src=$('refLink').href=refs[i]
  $('front').alt=labels[i];$('refLink').textContent=labels[i]+' ↗'
  $('concept').setAttribute('aria-pressed',i===0)
  $('old').setAttribute('aria-pressed',i===1)
  slider.value=50;move()
 }
 if(refs){
  $('concept').onclick=()=>switchRef(0)
  $('old').onclick=()=>switchRef(1)
  switchRef(ref)
 }
 dlg.showModal()
 if(refs)slider.focus({preventScroll:true})
}
function gallery(slot,src,desc){
 const figure=tag('figure')
 figure.append(picture(src,desc,()=>openImage(desc,src)),tag('figcaption',desc))
 $(slot).append(figure)
}
const fmt=new Intl.NumberFormat('vi-VN',{minimumFractionDigits:2,maximumFractionDigits:2})
for(const [i,key] of ['exterior','shrine'].entries()){
 const title=titles[key],data=evidence.views[key]
 const row=tag('div',undefined,'rowTitle'),grid=tag('div',undefined,'grid')
 const compare=tag('button','Kéo so sánh ↔')
 compare.setAttribute('aria-label','Kéo so sánh '+title)
 const paths=data.paths.map(s=>'../'+s)
 function show(j){openImage(title,paths[2],paths,j===1?1:0)}
 compare.onclick=()=>show(0)
 row.append(tag('span','0'+(i+1),'num'),tag('h3',title),compare)
 paths.forEach((src,j)=>grid.append(picture(src,title+' • '+labels[j],()=>show(j),labels[j])))
 $('pairs').append(row,grid,tag('p',observations[key],'note'))
 const table=tag('table'),head=tag('tr')
 table.append(tag('caption',title))
 for(const h of ['Vùng','Mẫu','03','04','Lệch'])head.append(tag('th',h))
 table.append(head)
 for(const [key,values] of Object.entries(data.rows)){
  const r=tag('tr'),diff=values[2]-values[0]
  r.append(tag('td',key))
  values.forEach(v=>r.append(tag('td',fmt.format(v))))
  r.append(tag('td',(diff>0?'+':'')+fmt.format(diff)))
  table.append(r)
 }
 $('tables').append(table)
}
const {frames,regions,steps,puzzles,wins,sources,errors}=evidence
for(const [n,label] of [[frames,'góc WebGL'],[regions,'vùng đo'],[steps,'bước ở chế độ dễ'],[puzzles,'câu đố'],[wins,'kết thúc'],[errors,'lỗi ghi nhận']]){
 const item=tag('span',label);item.prepend(tag('strong',n));$('stats').append(item)
}
for(const [name,desc] of Object.entries({yard:'Sân nhìn từ cổng',well:'Thành giếng đá ong',roof:'Mái ngói và nan tre',detail:'Vân lim và dây trấn',altar:'Hương án và hạc đồng',lateral:'Dịch góc nhìn ngang 60 cm'}))
 gallery('angles','qa/shots/'+name+'.jpg',desc)
for(const [name,desc] of Object.entries({'in-game':'Vào sân','shrine-off':'Gian Giữa · Tắt đèn','shrine-on':'Gian Giữa · Bật đèn'}))
 gallery('hud','qa/'+name+'.jpg',desc)
$('log').textContent='Đã xác minh '+sources+' tệp trùng khớp giữa lượt chơi và bộ ảnh đối chiếu. Đã thử tải lại bản lưu. Chưa đánh giá truy đuổi ở độ khó thường hay tốc độ trên GPU của người chơi.'
