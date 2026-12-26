'use strict'
const el=id=>document.getElementById(id)
const base='../.agents/skills/ngu-gian-am-trach-lookdev/assets/'
const scenes=[
 {name:'Sân Giếng',ref:'Lookdev_01_Exterior_SanGieng.jpg',png:'01_Exterior_SanGieng',shot:'exterior',
 focus:'Độ ướt của ngói và sân gạch',
 obs:'Nửa phải mái bắt ánh trăng rõ hơn. Vệt lóe thành sọc trên mái trái của lần thử đầu đã được giảm. Tán cây phía sau vẫn có dạng lớp, gạch còn đều, thân tre và phần mái vỡ chưa có độ phức tạp như mẫu. Vùng trời giữa khung sáng hơn mẫu.',
 frame:'Góc kiểm tra từ cao · FOV dọc 40,22° · Khi chơi, người xem ở tầm mắt.'},
 {name:'Gian Giữa',ref:'Lookdev_02_FPS_GianGiua_CotTran.jpg',png:'09_FPS_GianGiua_CotTran',shot:'shrine',
 focus:'Cột Trấn dưới hai nguồn sáng',
 obs:'Gỗ và vôi có lớp vật liệu riêng. Điểm lóe xanh trên bình phong phải đã dịu đi. Vùng quanh dây chỉ, vách sau và sàn gần độ sáng của ảnh mẫu hơn. Chân cột còn sáng, vân gỗ đều, thiếu rạn đen và sơn đỏ bong. Vệt sáng cam trên trụ còn tròn và gắt ở cự ly gần.',
 frame:'Góc FPS · Mắt cao 1,65 m · FOV dọc 64° · Chương 5, bốn vòng nến.'},
 {name:'Đặng Nhật Minh',short:'Minh',ref:'Lookdev_03_Char_DangNhatMinh.jpg',png:'Solo_01_DangNhatMinh',id:'01',
 focus:'Áo mưa, da và đèn bão',
 obs:'Giữ dáng gầy và lông mày rậm. Tách tóc ướt thành lọn, thêm độ chùng của vải và chuyển sắc trên da. Đèn bão ở tay trái, tay phải dành cho tương tác.'},
 {name:'Quỷ Trùng',ref:'Lookdev_04_Char_QuyTrung_Hao.jpg',png:'Solo_08_QuyTrung_Hao',id:'08',
 focus:'Vỏ lim, vạt áo và khớp vai',
 obs:'Nối vân qua vai và cổ tay, tách rễ khỏi ngực, giữ xích bên trái, nhẫn ngọc và móng út bên phải. Sắc huyết dụ chỉ dùng trên áo mục của dạng quỷ này.'},
 {name:'Thị Lụa',ref:'Lookdev_05_Char_ThiLua_MoHai.jpg',png:'Solo_10_ThiLua_MoHai',id:'10',
 focus:'Tóc, áo tứ thân và gương đồng',
 obs:'Giữ áo tứ thân nâu non, yếm sen và quần lĩnh đen. Điều chỉnh đường ngôi tóc, độ lạnh ở bàn chân và tay trái ôm cán gương. Duyệt lại cả khi gương nghiêng.'}
]
let selected=1,mode=0
const list=scenes.map((s,i)=>{
 const b=document.createElement('button')
 b.innerHTML='<img alt="" src="'+base+s.ref+'"><span><small>0'+(i+1)+' · '+(s.id?'KẾ HOẠCH':'WEBGL')+'</small>'+(s.short||s.name)+'</span>'
 b.onclick=()=>{if (!!s.id!==!!scenes[selected].id)mode=0;selected=i;show()}
 el('scenes').append(b)
 return b
})
function position(){
 const pct=Number(el('split').value)
 el('stage').style.setProperty('--cut',pct+'%')
 el('before').hidden=pct<28
 el('after').hidden=pct>72
 el('split').setAttribute('aria-valuetext',pct+'% '+el('before').textContent)
}
function show(){
 const s=scenes[selected],isChar=!!s.id
 const png=(isChar?'../renders_characters/':'../renders_v2/')+s.png+'.png'
 const target=['Concept',base+s.ref]
 const trial=isChar?['Blender 02','../game02/characters/cine-'+s.id+'-full.jpg']:['WebGL 03','qa/shots/'+s.shot+'.jpg']
 const old=['WebGL 02','../game02/reports/house-02-'+s.shot+'.jpg']
 const options=isChar?[[target,trial],[['Khung PNG',png],trial]]:[[target,trial],[old,trial],[target,old],[['Khung PNG',png],trial]]
 el('title').textContent=s.name
 el('stage').classList.toggle('char',isChar)
 list.forEach((b,i)=>b.setAttribute('aria-pressed',selected===i))
 el('choices').replaceChildren(...options.map((pair,i)=>{
   const btn=document.createElement('button')
   btn.textContent=pair.map(x=>x[0].replace('WebGL ','')).join(' / ')
   btn.setAttribute('aria-pressed',i===mode)
   btn.onclick=()=>{mode=i;show();el('choices').children[i].focus({preventScroll:true})}
   return btn
 }))
 for(const [i,[label,image]] of options[mode].entries()){
   const picture=el(i?'rightPhoto':'leftPhoto'),link=el(i?'fullB':'fullA')
   picture.src=image;picture.alt=s.name+' · '+label
   link.href=image;link.textContent=label+' ↗'
   el(i?'after':'before').textContent=label
 }
 el('tag').textContent=isChar?'Đề xuất cho lượt tiếp theo':'Nhận xét sau ba lượt chỉnh'
 el('focus').textContent=s.focus
 el('obs').textContent=s.obs
 el('frame').textContent=s.frame||'Bản 02 · Xem riêng hình khối từng nhân vật. Ba ảnh Blender chưa phản ánh kết quả trong game thử.'
 el('split').value=50
 position()
}
el('split').oninput=position
el('reset').onclick=()=>{el('split').value=50;position()}
show()
