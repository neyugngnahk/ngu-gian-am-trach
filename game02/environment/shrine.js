import * as T from '../three.js'
import {rand} from './patina.js'
const bronze=0x867040,old=0x584c32,patina=0x3d4940,gilt=0xc89751,black=0x271811
const v=(...args)=>new T.Vector3(...args)
export function shrine(add,box,tube,orb,ring){
 const B='Brass_Old',R='Red_Lacquer',G='Gold_Aged'
 function curve(material,points,r,col,channel='fixed',res=12){
  const path=new T.CatmullRomCurve3(points.map(p=>v(...p)))
  add(new T.TubeGeometry(path,res,r,6,false),material,'',col,channel)
 }
 function oval(x,y,z,w,h,d,tilt,col,yaw=0){
  add(new T.SphereGeometry(1,13,10).scale(w,h,d).rotateX(tilt).rotateY(yaw).translate(x,y,z),B,'',col)
 }
 // Crane pairs cast as bronze over tortoise shells, knees, splayed claws, long bills.
 for(const x of [8.45,11.55]){
  const s=x<10?-1:1
  oval(x,.126,2.05,.232,.124,.295,0,old)
  oval(x,.098,2.303,.058,.047,.11,-.16,bronze,s*.26)
  for(const a of [-1,1]){
   oval(x+a*.018+s*.009,.119,2.379,.012,.011,.009,0,black)
   for(const b of [-1,1]){
    const X=x+.174*a,Z=2.05+b*.201
    oval(X,.054,Z,.052,.043,.099,.21*b,bronze,.48*a*b)
    for(let i=-1;i<=1;i++)tube(B,[X+i*.023,.055,Z],[X+a*.052+i*.027,.019,Z+b*.103],.012,.004,gilt)
   }
   const X=x+.067*a
   tube(B,[X,.222,2.05],[X,.671,2.02],.018,.011,bronze)
   tube(B,[X,.671,2.02],[X,.99,2.072],.012,.024,bronze)
   tube(B,[X,.99,2.072],[X,1.216,2.02],.024,.049,old)
   oval(X,.671,2.02,.017,.027,.018,0,gilt)
   for(let j=-1;j<=1;j++)curve(B,[[X,.293,2.05],[X+j*.035,.236,2.104],[X+j*.05,.194,2.202]],.009,bronze,'fixed',5)
  }
  for(let i=0;i<10;i++){
   const a=i*Math.PI*.2
   curve(B,[[x,.248,2.05],[x+Math.cos(a)*.16,.216,2.05+.204*Math.sin(a)],[x+Math.cos(a)*.229,.134,2.05+.294*Math.sin(a)]],.004,bronze,'fixed',5)
  }
  oval(x,1.208,2.05,.133,.172,.276,-.48,old)
  oval(x,1.299,2.144,.103,.169,.115,.11,bronze)
  curve(B,[[x,1.271,2.146],[x,1.446,2.18],[x-s*.011,1.668,2.151],[x,1.828,2.167]],.041,bronze)
  oval(x,1.823,2.187,.049,.062,.077,.22,bronze,s*.83)
  for(const side of [-1,1]){
   oval(x+side*.096,1.235,2.012,.052,.104,.223,-.53,bronze)
   for(let j=0;j<7;j++){
    const z=2.088-j*.037,y=1.263-j*.016
    oval(x+side*(.133-.00094*(j-2)**2),y,z,.016,.026,.127,-.8+j*.071,j%2?old:bronze)
   }
   oval(x+side*.044,1.835,2.203,.011,.011,.011,0,black)
  }
  for(let j=-2;j<=2;j++)tube(B,[x+.036*j,1.162,1.935],[x+.048*j,.938,1.72+.028*Math.abs(j)],.043,.007,patina)
  tube(B,[x+s*.012,1.83,2.22],[x+s*.136,1.774,2.335],.028,.002,gilt)
  tube(B,[x+s*.018,1.82,2.2],[x+s*.126,1.765,2.332],.016,.001,old)
  curve(B,[[x,1.85,2.194],[x-s*.034,1.88,2.139],[x-s*.06,1.843,2.09]],.009,gilt)
 }
 // Hanging gong, boss and raised chased rings.
 for(const sign of [-1,1]){
  const Z=2.7+.45*sign
  box('Bluestone_Moss',8.15,.043,Z,.33,.086,.21)
  tube('Wood_Panel',[8.15,1.21,2.7+.109*sign],[8.15,1.475,2.7+.196*sign],.008,.008,0xb29057)
 }
 box('LimWood_Aged',8.15,.227,2.7,.062,.081,.89)
 for(const r of [.284,.253,.163,.146])add(new T.TorusGeometry(r,r>.28?.017:.005,6,40).rotateY(Math.PI/2).translate(8.176,.95,2.7),B,'',bronze)
 oval(8.181,.95,2.7,.063,.079,.079,0,gilt)
 // Lacquered rails, recessed panels, gilt cloud scrolls and stepped corner brackets.
 for(const [z,w,y] of [[1.129,1.253,1.152],[2.069,.902,.818]]){
  box(R,10,y,z,w*2+.088,.156,.032,0x661e16)
  box('LimWood_Dark',10,y,z+.019,w*2-.076,.098,.01,0x22150f)
  for(const off of [-.064,.06,.127]){
   box(G,10,y+off,z+.023,w*2+(off>.1?.22:.08),.009,.013,gilt)
   if(off>.1)box(R,10,y+off-.019,z+.011,w*2+.162,.032,.037)
  }
  for(const s of [-1,1]){
   const X=10+w*s
   box(R,X,y*.5,z-.037,.094,y,.098)
   box(B,X,.035,z-.037,.101,.063,.105,old)
   for(const dx of [-.031,.031])box(G,X+dx,y*.5,z+.013,.005,y,.005,bronze)
   for(let j=0;j<3;j++){
    const U=X-s*(.094+j*.052),Y=y-.222+j*.052
    box(R,U,Y+.041,z-.036,.101,.158,.059)
    box(G,U,Y,z-.002,.066,.008,.016,gilt)
    box(G,U-s*.031,Y+.03,z-.002,.008,.066,.016,gilt)
    orb(G,U,Y+.032,z,.015,.015,.008)
   }
  }
  const n=z>2?8:11
  for(let i=0;i<n;i++){
   const X=10-w+.05+(2*w-.1)*(i+.5)/n
   for(const s of [-1,1]){
    const p=[[0,0],[.035,.028],[.074,.03],[.09,.006],[.071,-.013],[.058,-.001]]
    curve(G,p.map(([dx,dy])=>[X+s*dx,y+s*dy,z+.034]),.007,gilt)
    tube(G,[X,y,z+.033],[X+.036*s,y-s*.024,z+.031],.009,.003,bronze)
   }
   orb(G,X,y,z+.037,.017,.018,.012)
  }
 }
 for(const x of [9.55,9.85,10.15]){
  box('LimWood_Dark',x,1.347,.5,.166,.051,.096)
  box(G,x,1.363,.5,.144,.006,.082)
 }
 for(let i=0;i<8;i++){
  const X=9.89+rand()*.21
  tube('Wood_Panel',[X,1.286,1.56],[X+(rand()-.5)*.1,1.48+.24*rand(),1.56],.004,.003,0xd4a461)
 }
 for(const y of [1.012,1.298])ring(B,10,y,1.55,.213,.013,Math.PI/2,gilt)
 // Raised wall battens, lower boards and exposed cross beams below the ridge.
 for(const x of [7.86,12.14]){
  for(const z of [1.612,5.876]){
   box('LimWood_Dark',x,.105,z,.078,.19,3.03)
   box('LimWood_Aged',x,2.852,z,.082,.168,3.03)
  }
 }
 for(let i=0;i<14;i++)box('LimWood_Aged',8.03+i*.303,4.358,1.955,.072,.093,4.36,0x78543c,'fixed',0,-.61)
 // Replace the seven wide blockout hoops by paired, irregular cinnabar cords.
 for(let j=0;j<7;j++){
  const y=1.05+.2*j
  for(let k=0;k<2;k++){
   const points=[]
   for(let i=0;i<=56;i++){
    const a=i*Math.PI/28,r=.249+.002*Math.sin(a*14+j)
    points.push([10+Math.sin(a)*r,y+k*.012+.012*Math.sin(a*2+j)+.003*Math.sin(a*14+k*3),3.1+Math.cos(a)*r])
   }
   curve('Red_Silk',points,.008,k?0xb04435:0x711d16,'fixed',72)
  }
 }
 // Preserve 01's crack order and visibility. Each crack also releases resin down the grain.
 for(let i=0;i<6;i++){
  const channel='ring'+(1+i%4),a=i*Math.PI/3+1.84,h=.6+.6*(i%3)
  const point=(b,y,r)=>[10+Math.sin(b)*r,y,3.1+Math.cos(b)*r]
  const band=[]
  for(let j=0;j<14;j++)band.push(point(a+.018*Math.sin(j*.63+i),h+j*.115,.239))
  curve('Red_Silk',band,.022,0xaa3424,channel,25)
  let b=a+.477
  const trail=[]
  for(let j=0;j<24;j++){
   b+=(rand()-.5)*.077
   trail.push(point(b,h-.16+j*.047,.241))
  }
  curve('Blood_Resin',trail,.012,0x130b08,channel,42)
  for(let j=0;j<21;j+=4)orb('Blood_Resin',...trail[j],.012,.017+rand()*.027,.013,0x0e0907,channel)
 }
}
