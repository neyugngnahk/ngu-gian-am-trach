import * as T from '../three.js'

// Extra finish carpentry under the north slope. All measurements are in house
// coordinates. Add through the existing static batches, leaving the walk mesh alone.
export function joinery(add){
 function trim(x,y,z,w,h,d,hex,angle=0,beam=false){
  const geom=new T.BoxGeometry(w,h,d).rotateX(angle).translate(x,y,z)
  add(geom,'LimWood_Aged',beam?'Beam_trim':'Trim',hex)
 }
 const pitch=-.596,under=z=>4.35+(z-1.45)*Math.tan(-pitch)-.129
 // Roof bottom is a solid plane. Reveal the oak boarding between purlins.
 for(let j=0;j<16;j++){
  const z=.105+j*.201
  trim(10,under(z),z,4.36,.044,.239,j%5===1?0x80573e:0x6c4731,pitch,true)
 }
 // The fourteen exposed rafters in shrine.js sit below these original boards.
 for(const z of [.16,1.19,2.25])trim(10,2.91+z*.699,z,4.32,.10,.127,0x60442e,pitch,true)
 // A small votive beside the censer, within the front altar's original footprint.
 const votive=(geometry,y,material,colour)=>add(geometry.translate(9.775,y,1.775),material,'Votive',colour)
 votive(new T.CylinderGeometry(.073,.061,.026,16),.969,'Brass_Old',0x926733)
 votive(new T.CylinderGeometry(.022,.037,.178,12),1.067,'Candle_Wax',0xe1b677)
 votive(new T.SphereGeometry(1,10,8).scale(.014,.041,.013),1.193,'Candle_Flame',0xffefbd)
 // Narrow shadow gaps and tenons below the lintel, at the edge of both partitions.
 for(const side of [-1,1]){
  const x=10+side*2.11
  for (const z of [3.085,4.415]){
   trim(x,1.153,z,.07,2.296,.103,0x68432a)
   trim(x-side*.037,1.15,z,.018,2.281,.017,0xa17c4f)
   trim(x,.091,z,.161,.182,.193,0x544032)
  }
  trim(x,2.337,3.75,.121,.088,1.61,0x805c3b,0,true)
 }
 // Hand-worn brass ring pulls on the existing medicine drawers.
 for(let i=0;i<6;i++)for(let j=0;j<6;j++){
  const x=4.92+i*.35,y=.3+j*.34
  const knob=new T.TorusGeometry(.030,.005,6,15).rotateX(-.14).translate(x,y-.021,.916)
  add(knob,'Brass_Old','Drawer_ring',0xe5ad61)
  add(new T.CylinderGeometry(.036,.036,.009,12).rotateX(Math.PI/2).translate(x,y,.890),'Brass_Old','Backplate',0x82613b)
  trim(x,y+.11,.89,.264,.009,.007,0x4c331f,0,true)
  trim(x,y-.11,.89,.264,.009,.007,0xae804b,0,true)
 }
}
