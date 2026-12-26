// Mô phỏng một lần phát hiện trên đường trống. Tách khỏi nhịp cắt của clip.
const presets={
 '08':[['light','Đèn',7],['run','Chạy',10],['low','Đi khom',2]],
 '10':[['eye','Nhìn thẳng'],['mirror','Nhìn qua gương'],['light','Đèn khi quay đi',5]],
 '13':[['eye','Trong tầm nhìn',6],['run','Chạy',8]],
 '14':[['light','Trong vệt đèn',4],['sound','Sành vỡ bên phải',5],['deaf','Sành vỡ bên trái']]
}
export function detect(k,event,distance,seconds,protectedView){
 const [patrol,sense,chase]=({'08':['08B','08C','08D'],'10':['10E','10F','10H'],'13':['13D','13E','13F'],'14':['14A','14C','14D']})[k]
 const spec=presets[k].find(([key])=>key===event)
 if(event==='deaf')return [patrol,'Lão không nghe bên trái. Thử riêng âm thanh, không chiếu đèn.']
 if(event==='mirror')return ['10L','Gương không cộng vào thời gian nhìn thẳng. Tắt đèn và lùi.']
 if(distance>spec[2])return [patrol,'Ngoài tầm của tín hiệu đã chọn.']
 if(k==='10'&&event==='eye'){
  if(seconds<=2)return ['10G','Đúng ngưỡng 2 giây Lụa vẫn đứng yên.']
  if(protectedView)return ['10L','Đã quá 2 giây nhưng cận cảnh đang chặn bắt.']
  return ['10I','Nhìn trực tiếp quá 2 giây kích hoạt cú lao.']
 }
 if(protectedView)return [k==='08'?'08I':k==='10'?'10L':event==='sound'?'14B':sense,'Ở màn giải đố cận cảnh, đối thủ chỉ được đến gần và báo động.']
 if(event==='sound'||event==='run'||event==='low')return [k==='14'?'14B':sense,'Nghe thấy tiếng. Cần nhìn rõ hơn 1 giây mới truy đuổi.']
 if(seconds<=1)return [sense,'Đã nhận tín hiệu nhưng chưa thấy rõ quá 1 giây.']
 return [chase,k==='08'?'Phải gõ móng báo đòn rồi mới lao.':k==='10'?'Khi khuất mắt và có chỗ trống, đổi vị trí 2 m.':'Đã nhìn rõ hơn 1 giây. Bắt đầu đuổi.']
}
export function mountSim(el,k){
 el.innerHTML='<div class="row"><b class="cap">Thử phát hiện · Đường trống</b><label><input type="checkbox"> Đang giải đố cận cảnh</label></div>'+
 '<div class="check"><select aria-label="Tín hiệu">'+presets[k].map(([value,name,m])=>'<option value="'+value+'">'+name+(m?' · '+m+' m':'')+'</option>').join('')+'</select>'+
 '<label>Khoảng cách <input type="number" min="0" max="30" value="3" step=".1"> m</label><label>Thấy rõ <input type="number" min="0" max="30" value="'+(k==='10'?2:1)+'" step=".1"> giây</label></div><div class="answer"></div>'
 const [guard,dist,time]=el.querySelectorAll('input'),signal=el.querySelector('select')
 function draw(){
  const event=signal.value
  dist.disabled=!presets[k].find(x=>x[0]===event)[2]
  time.disabled=['sound','run','low','deaf','mirror'].includes(event)
  const out=el.querySelector('.answer')
  if(!dist.checkValidity()||!time.checkValidity()||(!dist.disabled&&!dist.value)||(!time.disabled&&!time.value)){out.textContent='Nhập giá trị từ 0 đến 30 theo bước 0,1.';return}
  const [id,message]=detect(k,event,+dist.value,+time.value,guard.checked)
  out.innerHTML='<button data-node="'+id+'">→ '+id+' · Xem trạng thái</button> '+message
 }
 el.oninput=draw;draw()
}
