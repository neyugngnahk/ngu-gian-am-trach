import * as T from './three.js'
// Positions measured from NguGianAmTrach_FullHouse.glb in metres (+Z towards courtyard).
export const spots = {}, locations = {}
function place(floor,rows){
 for(const [code,name,x,y,z] of rows){spots[code]=[x,y,z,floor];locations[code]=name}
}
place('ground',[
 [1,'Cổng xích',10,1.25,19.28],[2,'Giếng đá ong',3.2,.88,14],[3,'Bể nước mưa',1.8,1.43,11.2],
 [4,'Chuồng trâu',17.8,.56,15.4],[5,'Thùng dưới gốc bưởi',13,.63,13.5],[6,'Bàn cúng của Khải',8.2,1.3,12.15],[7,'Rặng tre',18.4,1.25,11.6],
 ['west','Khóa Thiên Can',1.9,1.32,7.64],['center','Cửa Trung Đường',10,1.38,7.65],
 [8,'Bếp củi',.86,1.05,1.2],[9,'Nắp hầm bếp',.8,.18,3.8],[10,'Chum gạo',2.95,1.31,1.07],[11,'Kệ chum nhỏ',1.9,1.38,.6],
 [12,'Rương mây',.63,.8,6.1],[13,'Xà treo thừng',3.23,1.48,4.53],[14,'Ban Táo Quân',3.15,1.42,6.45],[15,'Vòng nến thứ nhất',2.05,.4,3.1],
 [16,'Khung cửi',18.11,1.25,4.68],[17,'Giường cưới',18.85,.89,2.1],[18,'Gương đồng',17.05,1.28,.8],[19,'Hộp trang điểm',16.85,.81,2.25],
 [20,'Tranh tố nữ',18.1,1.77,.55],[21,'Thang lên gác xép',19.3,1.42,6.05],[22,'Vòng nến thứ hai',17.35,.4,6.15],
 [23,'Tủ thuốc Bắc',5.8,1.24,.98],[24,'Sập gụ',5.8,.8,4.32],[25,'Bàn sắc thuốc',4.55,1.21,5.75],[26,'Án thư',6.95,1.03,5.85],
 [27,'Tủ chè',7.15,1.49,2.12],[28,'Thang dây',4.2,1.42,1],[29,'Vòng nến thứ ba',5.8,.4,6.55],
 [30,'Chõng xích',14.8,.83,1.26],[31,'Ống tre',15.65,.78,2.55],[32,'Mảnh gỗ khắc',14.35,.29,1.95],[33,'Bình phong',13.58,1.22,3.92],
 [34,'Chân nến đồng',14.85,1.22,5.45],[35,'Gương vỡ',12.85,1.16,6.1],[36,'Thang lên gác mái',13.7,1.43,1.06],[37,'Vòng nến thứ tư',14.2,.4,6.55],
 [38,'Hương án',10,1.42,1.92],[39,'Bài vị vô danh',9.4,1.84,1.34],[40,'Bát hương và gia phả',10.6,1.35,1.45],[41,'Hộc kín',9.22,.73,2.08],
 [42,'Cột Trấn',10,1.77,3.39],[43,'Nắp Huyết Huyệt',10,.2,4.7],[44,'Chiêng đồng',8.31,1.23,2.7],[45,'Trường kỷ',10.9,.86,6.17]
])
place('attic',[
 ['a','Thang xuống Gian Hữu',13.6,3.99,1.65],['b','Chuông gió',10,3.99,5.35],['c','Khe ván',5.8,3.91,3.63],['d','Cuộn thang dây',4.2,3.9,1.28],
 ['e','Trang sổ trên xà',1.2,3.9,1.07],['f','Chìa Trung Đường',7.8,3.94,2.58],['g','Chìa con bướm',18.1,3.97,2.15],
 ['h','Hòm hồi môn',18.2,4.38,4.51],['i','Thang xuống Chái Đông',18.63,4.03,5.52]
])
place('cellar',[
 ['cellarWest','Bậc lên Chái Tây',1.27,-1.74,3.02],['cellarCenter','Thang lên Gian Giữa',9.7,-1.54,3.96],
 ['thread','Bát chỉ chu sa',2.8,-1.89,.65],['page1','Hốc sau giá tre',.55,-2.03,1.16],
 ['coffin','Quan tài lim',10,-1.85,5.11],['page3','Hốc vách gỗ',11.95,-1.65,2.2]
])
export const exits={
 '9':{ground:[1.61,3.8],cellar:[1.85,3.1]},
 '43':{ground:[9.16,4.7],cellar:[8.95,4.2]},
 '21':{ground:[18.48,6.12],attic:[17.9,5.23]},
 '36':{ground:[13.7,1.89],attic:[13.6,1.95]},
 '28':{ground:[4.3,1.83],attic:[4.2,2.15]}
}
const start=[9.58,-.18,17.68]
const inside=(x,z,[x1,z1,x2,z2],r=0)=>x>x1-r&&x<x2+r&&z>z1-r&&z<z2+r
const fronts=[[1.9,.58,1],[5.8,.94,3],[10,1.03,5],[14.2,.94,4],[18.1,.58,2]]
const sides=[[3.8,3],[7.8,5],[12.2,5],[16.2,4]]
const groundWalls=[[7.99,2.14,8.26,3.19],[9.74,2.84,10.26,3.36],[13.05,2.62,13.24,3.63],[13.27,3.41,13.62,4.45],[13.12,4.28,13.37,5.25],[13.8,12.8,14.2,13.2],[18.46,10.24,19.98,13.89]]
const props=[
 [.42,10.78,2.18,12.23],[2.28,13.08,4.12,14.92],[7.53,11.8,8.87,12.6],[12.61,13.2,13.38,13.8],[17.1,15.18,18.5,15.62],
 [.32,.75,1.38,1.63],[1.34,.12,2.46,.7],[2.52,.52,3.38,1.39],[.2,5.53,1,6.66],[2.67,6.2,3.64,6.7],
 [17.5,2.92,18.82,4.97],[17.98,.2,19.72,2.3],[16.51,.44,17.58,1.05],[16.58,2.02,17.13,2.46],[18.98,5.99,19.73,6.1],
 [4.68,.21,6.91,.9],[4.74,2.97,6.88,4.53],[4.08,5.39,5.03,6.1],[6.41,5.52,7.47,6.21],[6.95,1.23,7.62,2.87],
 [14.43,.29,15.77,2.21],[12.65,5.89,13.06,6.31],[13.32,.99,14.05,1.09],
 [8.58,.2,11.42,1.11],[8.96,1.25,11.04,2.04],[8.27,1.96,8.61,2.28],[11.39,1.96,11.68,2.28],[10.29,5.6,10.91,6.69],[11.09,5.26,11.81,7.04]
]
for(const x of [3.8,7.8,12.2,16.2]){
 for(const z of [9.5,7.5,2.15,5.35]) groundWalls.push([x-.15,z-.15,x+.15,z+.15])
}
for(const x of [16.4,19.2]) for(const z of [14.8,17.2])groundWalls.push([x-.08,z-.08,x+.08,z+.08])
const paths=[[.45,1.95,15.89,2.35],[.45,5.15,15.89,5.55],[4.62,2.06,6.94,5.38],[1.04,1.67,1.36,2.3],[4,1.67,4.39,2.3],[13,1.76,14.15,2.33]]
const piers=[3.8,7.8,12.2]
for(const x of piers){
 paths.push([x-.87,2.06,x+.87,2.82],[x-.87,4.68,x+.87,5.44])
}
for(const x of [1.8,3.8,7.8,12.2,15.2])paths.push([x-.22,2.05,x+.22,5.46])
const basementWalls=[[9.72,2.81,10.28,3.39],[9.53,3.91,10.47,4.04]]
const basementProps=[[.13,.24,.76,1.97],[.32,1.78,1.36,4.17],[2.9,2.56,3.5,3.15],[2.53,.4,3.07,.91],[9.54,3.75,10.46,5.97]]
function free(x,z,floor,rings=0,chapter=0,sight=false){
 const r=sight?0:.17999
 if(floor==='cellar'){
  if(!(inside(x,z,[.06,.07,3.77,4.95],-r)||inside(x,z,[7.99,.65,12.01,6.34],-r)))return false
  return !basementWalls.some(b=>inside(x,z,b,r))&&(sight||!basementProps.some(b=>inside(x,z,b,r)))
 }
 if(floor==='attic'){
  if(x>16.2)return inside(x,z,[16.23,1.67,19.91,5.74],-r)&&
    (sight||!inside(x,z,[17.61,4.05,18.79,4.77],r)&&!inside(x,z,[18.63,5.28,20,6.9],r))
  if(piers.some(X=>Math.abs(x-X)<.21+r*.47)&&Math.abs(z-3.75)>1.37)return false
  if(sight)return x<16.15
  return paths.some(b=>inside(x,z,b))
 }
 if(!inside(x,z,[.06,.08,19.95,19.23],-r))return false
 const unlocked=chapter>=5?5:Math.min(4,Math.max(chapter,rings>0?rings+1:0))
 if(Math.abs(z-7.5)<.085+r&&!fronts.some(([cx,w,c])=>c<=unlocked&&Math.abs(x-cx)<w-r))return false
 if(z<7.54)for(const [cx,c] of sides)if(Math.abs(x-cx)<.074+r&&(c>unlocked||Math.abs(z-3.75)>.53-r))return false
 return !groundWalls.some(b=>inside(x,z,b,r))&&(sight||!props.some(b=>inside(x,z,b,r)))
}
export function canSee(x,z,tx,tz,floor,rings,chapter){
 const n=Math.ceil(Math.hypot(x-tx,z-tz)/.07)
 for(let i=1;i<n-1;i++)if(!free(x+(tx-x)*i/n,z+(tz-z)*i/n,floor,rings,chapter,true))return false
 return true
}
export function move(x,z,dx,dz,floor,rings,chapter){
 const n=Math.max(1,Math.ceil(Math.max(Math.abs(dx),Math.abs(dz))/.161))
 for(let i=0;i<n;i++){
  const u=x+dx/n,v=z+dz/n
  // Test both arms of a diagonal before sliding. A path cannot cut a corner
  // that a small real-time avatar tick would hit during interpolation.
  const allowX=dx!==0&&free(u,z,floor,rings,chapter)
  const allowZ=dz!==0&&free(x,v,floor,rings,chapter)
  if(allowX&&allowZ&&free(u,v,floor,rings,chapter)){x=u;z=v}
  else if(allowX)x=u
  else if(allowZ)z=v
 }
 return [x,z]
}
function height(x,z,floor){
 if(floor==='attic')return x>16.2?3.65:3.76
 if(floor==='cellar')return -2.79
 return -.18*T.MathUtils.smoothstep(z,9.63,10.03)+.25*(1-T.MathUtils.smoothstep(Math.abs(z-7.5),0,.45))
}
function eye(x,z,floor){
 if(floor==='cellar')return 1.6
 if(floor==='attic'){
  const beam=piers.reduce((d,X)=>Math.min(d,Math.abs(x-X)),2)
  return Math.min(1.26,.63+.49*(z-1.85),.84+.4*(5.55-z),.73+.55*T.MathUtils.smoothstep(beam,.14,.61),.86+Math.abs(z-2.5),1.04+Math.abs(z-5))
 }
 return 1.65
}

import {batches} from './environment/patina.js'
import {dress} from './environment/scenery.js'
import {atmosphere} from './environment/air.js'
export async function createHouse(scene,camera,renderer){
 const model=await new T.GLTFLoader().loadAsync(new URL('../exports/NguGianAmTrach_FullHouse.glb',import.meta.url).href)
 const {add,finish,exterior}=batches(scene)
 model.scene.updateMatrixWorld(true)
 const temp=new T.Matrix4(),p=new T.Vector3(),q=new T.Quaternion(),s=new T.Vector3(1,1,1)
 model.scene.traverse(o=>{
  if(!o.isMesh||o.name.startsWith('Prop11_SmallJar')||o.name.startsWith('Pomelo_Leaf')||/^Truss_[123]_TruTron/.test(o.name))return
  let channel='fixed'
  const key=o.material.name.replace(/^Mat_/,''),n=o.name
  // Superseded by geometry with the same footprint and interaction channels.
  if(/^(RoofRib_S_|Well_Stone_|Prop42_(Crack|RedThread)|Prop44_(Crane|Turtle)|Prop38_(BanThoGold|HuongAnGold))/.test(n))return
  const gate=n.match(/^BucBan_(GianTa|GianHuu|GianGiua)_(Leaf|PanoTop|PanoBot)_[12]$/)
  const flame=n.match(/MamNen([1-5])_Flame_/)
  let m=o.matrixWorld
  for(const [prefix,id] of [['Well_Bucket','well'],['Well_Rope','well'],['Prop10_NapChum','pry'],['Prop10_NewNail','pry'],['Prop18_GuongDong','mirror'],['Prop32_ManhGoKhac','carving'],['HamBep_CuonChiDo','red'],['HamBep_TrangSo1','page1'],['GacMai_f_ChiaTrungDuong','key'],['GacXep_g_ChiaBuom','butterfly'],['HuyetHuyet_TrangSo3','page3'],['HuyetHuyet_BaiViTrong4','tablet']]){
   if(n.startsWith(prefix))channel='pick-'+id
  }
  if(gate){
   channel='front'+({GianTa:3,GianGiua:5,GianHuu:4})[gate[1]]
   // Central panels were ajar for the model preview. Shut them until Trung Đường is unlocked.
   if(gate[1]==='GianGiua'){
    p.copy(o.position);p.z+=.38
    m=temp.compose(p,q,s)
   }
  }else if(/^Truss_[123]_Ruong2/.test(n)){
   // A few centimetres of extra clearance for ducking under the secondary brace.
   m=temp.copy(o.matrixWorld);m.elements[13]+=.28
  }else if(n.startsWith('GacMai_f_')){
   m=temp.copy(o.matrixWorld);m.elements[14]+=.43;m.elements[13]+=.023
  }else if(flame)channel='ring'+flame[1]
  else if(n.startsWith('Prop36_'))channel='ladder'
  else if(n.startsWith('Prop28_'))channel='rope'
  else if(n.startsWith('Prop_DenBao'))channel='lamp'
  else if(n.startsWith('Gate_Chain'))channel='chain'
  else if(n.startsWith('GacMai_e_TrangSo2'))return
  let surface=key
  if(n.startsWith('Roof_Slope_South')||n==='Shed_Roof_Collapsed')surface='LimWood_Dark'
  if(n==='Prop42_COT_TRAN')surface='SealTimber'
  if(n==='Prop42_CotTran_Plinth')surface='SealStone'
  add(o.geometry.clone().applyMatrix4(m),surface,n,null,channel)
 })
 dress(add)
 const channels=finish(),picks=Object.keys(channels).filter(k=>k.startsWith('pick-')),weather=atmosphere(scene,camera,renderer,props.concat(groundWalls))
 let last=''
 function update(dt,player,state){
  const {rings=0,chapter=0}=state
  const unlocked=chapter>=5?5:Math.min(4,Math.max(chapter,rings>0?rings+1:0))
  const done=state.done||[]
  const mask=[rings,unlocked,chapter,done.length,player.hasLamp].join('/')
  for(const key of picks)channels[key].visible=!done.includes(key.slice(5))
  for(let i=1;i<=5;i++){
   channels['front'+i].visible=i>unlocked
   channels['ring'+i].visible=i<=rings
  }
  channels.ladder.visible=rings>=4||chapter>=5
  channels.rope.visible=done.includes('rope')
  channels.chain.visible=chapter>0&&!done.includes('powder')
  channels.lamp.visible=chapter===0&&!player.hasLamp
  exterior.rain.clock.value+=dt
  exterior.rain.force.value=weather(dt,player,state,last!==mask)
  // Tile faces are above the solid backing. Do not submit them from below the veranda.
  exterior.roof.visible=player.z>9.72||camera.position.y>3.24
  last=mask
 }
 update(0,{x:start[0],z:start[2],floor:'ground'},{chapter:0,rings:0})
 return {start:start.slice(),move,canSee,height,eye,update,spots,locations,exits}
}
