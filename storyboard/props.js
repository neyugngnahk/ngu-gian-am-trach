// Tranh khắc cận vật. Tất cả chuyển động suy từ thời điểm tua, kể cả khói và ánh lửa.
const gold='#e4c490', light='#fff0cb', bronze='#a5875b', dark='#171a1a', oak='#473326'
const patina='#64867e', silver='#b9cace', ember='#e8944e', silk='#bd5343', blank='none'
const round=n=>Math.round(n*100)/100
const many=(n,draw)=>Array.from({length:n},(_,i)=>draw(i)).join('')
const group=(tr,body,a=1)=>`<g transform="${tr}" opacity="${round(a)}">${body}</g>`
const rot=(angle,x,y,body,a)=>group(`rotate(${round(angle)} ${x} ${y})`,body,a)
const move=(x,y,body,a)=>group(`translate(${round(x)} ${round(y)})`,body,a)
const pen=(f,s,w)=>`fill="${f}" stroke="${s}" stroke-width="${w}"`
const path=(d,f=blank,s=gold,w=1.25)=>`<path d="${d}" ${pen(f,s,w)}/>`
const ink=(d,s=bronze,w=.78)=>path(d,blank,s,w)
const oval=(x,y,rx,ry,f=blank,s=gold,w=1.25)=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" ${pen(f,s,w)}/>`
const dot=(x,y,r,f=gold,s=blank,w=1)=>oval(x,y,r,r,f,s,w)
const box=(x,y,width,height,r=1,f=dark,s=gold,w=1.25)=>`<rect x="${x}" y="${y}" width="${width}" height="${height}" rx="${r}" ${pen(f,s,w)}/>`
const hatch=(x,y,count,h=4,dx=2.5,col=bronze)=>many(count,i=>ink(`M${x+i*dx} ${y}l${-h*.53} ${h}`,col,.65))
const flash=(x,y,k=1)=>group(`translate(${x} ${y}) scale(${round(k)})`,path('M0 -8L1 -1 5 0 1 1 0 8 -1 1 -5 0 -1 -1Z',light,blank))
const plum=(x,y,r=1)=>group(`translate(${x} ${y}) scale(${r})`,
  many(5,i=>rot(72*i,0,0,path('M0 0C-9 -5 -5 -14 0 -11C5 -14 9 -5 0 0Z',oak,gold,1)+ink('M0 -2V-8',light)))+dot(0,0,2,ember))
const clamp=n=>Math.min(1,Math.max(0,n))
const ease=t=>t*t*(3-2*t)
function fire(x,y,k,wind){
  return group(`translate(${x} ${y}) scale(${round(k)})`,
    move(0,0,oval(0,-9,16,18,ember,blank),.09)+move(0,0,oval(0,-8,9,13,ember,blank),.14)+
    path(`M0 0Q-8 -1 -4 -10Q${1+wind} -18 ${wind} -22C${8+wind} -11 8 -2 0 0Z`,ember,gold,.95)+
    path('M0 0Q-4 -2 0 -11Q5 -3 0 0Z',light,blank))
}
function house(){
  return path('M28 59V42H72V59Z',dark)+ink('M31 57H69M35 43V57M44 43V57M56 43V57M65 43V57')+
    path('M24 42L35 32H65L76 42Z',oak)+many(13,i=>ink(`M${35+2.5*i} 33l${(i-6)*1.1} 8`))+
    ink('M33 30Q34 32 38 32H62Q66 32 67 30M24 44H76M25 59H75',light,1)+
    box(47,47,6,11,0,oak,bronze,.7)+ink('M28 62H40M52 62H72')
}
function person(x,y,k,col){
  return group(`translate(${x} ${y}) scale(${k})`,dot(0,0,3,dark,col)+
    path('M-5 14L-4 6Q0 2 4 6L5 14Z',dark,col)+ink('M-2 14V20M2 14V20M-4 7L-7 12M4 7L7 12',col,1.1))
}
function wheel(x,y,r){
  return dot(x,y,9,oak,gold,1.1)+dot(x,y,6,dark,bronze,.75)+
    rot(r,x,y,many(6,i=>rot(i*60,x,y,ink(`M${x} ${y-6}v2`,light,1.8))))+dot(x,y,1.35,bronze)
}
function key(angle,h){
  return rot(angle,50,28,
    path(`M48 36h4V${h-10}h7v4h-3v3h3v4h-11Z`,oak)+
    dot(50,32,7,dark,gold,2)+dot(50,32,4,dark,bronze,.8)+box(46,40,8,3,1,oak)+
    ink(`M49.5 44V${h-2}M54 ${h-8}h3`,light))
}
function shackle(x,y,a){
  const d='M-4 -5a4 4 0 0 1 8 0V5a4 4 0 0 1 -8 0Z'
  return move(x,y,rot(a,0,0,ink(d,dark,5.5)+ink(d,bronze,3.4)+ink('M-5 2V-5Q-5 -10 0 -10M5 -2V5Q5 9 1 10',light,1)))
}
function dish(){
  return box(36,73,28,5,2,oak)+path('M18 46Q23 75 50 75Q77 75 82 46Z',oak)+
    ink('M21 54Q50 69 79 54M23 58Q50 72 77 58',gold)+hatch(34,65,14,4)+
    oval(50,46,32,9,dark)+oval(50,47,28,5,'#53372a',bronze,.9)+
    ink('M28 47Q37 44 46 45M60 50L68 49',light)
}
function smoke(x,y,w){
  return move(x,y,ink(`M0 0q-5 -4 ${w} -8t-1 -9q-4 -4 4 -7`,silver,1)+
    ink(`M2 -1q-2 -2 ${w} -6t3 -7`,bronze,.75),.8)
}

// Lấy mẫu bốn mốc diễn theo các hình của bảng duyệt.
export function propSVG(act={},t=0){
  t=clamp(Number(t)||0)
  const phase=(a,b)=>ease(clamp((t-a)/(b-a)))
  const at=(a,b,c,d)=>round(a+(b-a)*phase(0,.3)+(c-b)*phase(.3,.65)+(d-c)*phase(.65,1))
  const wave=round(Math.sin(t*2*Math.PI)), flick=round(Math.sin(t*17)+Math.sin(t*33)*.5)
  const glint=at(.2,.55,1,.15), id=act.id||''
  let art=''
  switch(act.prop){
    case 'letter': {
      const top=at(34,21,13,26)
      art=rot(at(-8,-3,4,1),50,50,
        path('M17 41L50 19 83 41V73H17Z',oak)+ink('M21 43L50 24 79 43')+
        move(0,top,box(26,0,48,61-top,1,'#514132')+hatch(31,2,17,3)+
          ink('M31 8H64M31 12H57M31 16H61M32 20H45M47 20H64M31 24H54',gold)+
          (id==='03C'?path('M46 -1L50 8 47 14 54 18 48 24 53 31',blank,dark,2.5):''))+
        path('M17 41L50 60 83 41V73H17Z',oak)+path('M17 73L50 53 83 73Z',dark)+
        hatch(27,68,20,3)+dot(50,57,5.7,'#903e32',gold)+plum(50,57,.33))
      break
    }
    case 'photo':
    case 'drawing': {
      const drawing=act.prop==='drawing'
      const child=['05B','02E'].includes(id)
      if(id==='01A'&&t>.79){
        art=rot(at(-10,-4,5,3),50,50,box(19,22,62,56,1,'#493929')+hatch(27,32,18,4)+ink('M26 65H73M33 70H68')+
          '<text x="50" y="55" text-anchor="middle" font-size="16" font-family="serif" fill="#ffe4af">1996</text>')
        break
      }
      art=rot(at(-10,-4,5,3),50,50,box(20,20,60,60,.5,'#3f372d')+box(23,23,54,48,.4,dark,bronze,.8)+
        (child?group('translate(-25 -28) scale(1.5)',dot(50,48,8,oak,gold)+
          path('M39 52Q36 35 50 36Q62 37 60 53L57 51 54 42Q48 46 43 44L42 51Z',dark)+
          dot(47,48,.6)+dot(53,48,.6)+ink('M48 51Q50 52 52 51',light)+
          path('M39 65Q39 56 50 56Q61 56 61 65Z','#985c30')+plum(57,41,.25)):
        house()+(drawing?move(0,0,person(42,45,1.22,gold)+person(58,45,1.22,ember),at(.12,.44,.94,1)):
        person(id==='03A'?30:50,45,1.15,silver)))+hatch(26,74,14,3)+
        ink('M66 78L78 65M68 79L78 69',bronze,.65)+flash(72,26,glint))
      break
    }
    case 'keys': {
      if(['01G','01TB','01P'].includes(id)){
        const n=id==='01G'?4:id==='01P'?3:2
        art=path('M15 45V38Q15 22 32 22H35Q50 22 50 38V45H43V38Q43 29 34 29Q22 29 22 38V45Z',oak)+
          box(13,42,74,26,4,oak)+hatch(18,45,28,4)+hatch(18,61,28,4)+
          many(n,i=>move(50+(i-(n-1)/2)*13,55,box(-6,-15,12,30,2,dark)+
            ink('M-4 -12h8M-4 12h8')+move(0,round(Math.sin(9*t+i)*4),
              path('M-3 0L0 -4 3 0 0 4Z',blank,light,.95))))+
          ink('M14 55H21M79 55H86',light,2)
      }else art=rot(at(-6,8,-12,1),50,20,
        key(31+wave*7,75)+key(-30-wave*6,72)+key(at(-2,8,-7,4),84)+
        dot(50,22,11,blank,gold,2.3)+ink('M42 19Q44 13 50 13',light)+flash(59,17,glint))
      break
    }
    case 'cassette': {
      art=rot(-5,50,50,box(12,25,76,50,4)+box(15,28,70,44,2,oak,bronze)+box(19,32,62,30,2,dark)+
        hatch(24,34,22,3)+box(39,43,22,10,1,'#33271e',bronze,.8)+
        box(42,45,round(11-6*t),6,0,bronze,blank)+box(round(57-6*t),45,round(2+6*t),6,0,bronze,blank)+
        wheel(30,48,-290*t)+wheel(70,48,-290*t)+
        path('M26 74L31 64H69L74 74Z',dark)+dot(36,69,1.9,blank,gold)+dot(64,69,1.9,blank,gold)+
        hatch(42,67,8,4)+many(4,i=>dot(i%2?84:16,i<2?29:71,.8,light)))
      break
    }
    case 'hammer':{
      art=path('M22 71L76 67 80 75 28 79Z',oak)+ink('M28 73L68 70M39 76L75 73')+
        move(0,at(0,0,6,6),box(58,56,3,14-at(0,0,6,6),.5,oak)+box(55,54,9,2,1,bronze,light))+
        rot(at(-7,-18,14,-8),24,62,path('M17 57L56 34 60 42 22 65Q15 66 17 57Z',oak)+
          ink('M20 59L50 41M25 60L48 46')+path('M41 18Q55 12 63 25L70 36 75 41 60 51 56 44 56 39 51 30 38 25 28 27Z',dark)+
          ink('M30 25L42 21 51 22M57 44L70 36M54 25L61 34',light)+hatch(49,18,4,4))+
        flash(60,60,at(0,0,1,0))
      break
    }
    case 'bell':{
      const material=id.startsWith('05')?silver:gold
      art=rot(at(-5,18,-16,3),50,23,dot(50,20,7,blank,material,2)+
        path('M21 68Q30 61 30 47Q31 27 50 26Q69 27 70 47Q70 61 79 68Z',oak,material)+
        ink('M32 42Q50 36 68 42M27 60Q50 53 73 60M26 63Q50 56 74 63',material)+
        hatch(40,31,9,5,2.5,material)+plum(50,48,.65)+oval(50,68,29,6,dark,material)+
        rot(-wave*14,50,61,ink('M50 63V75',material,2)+dot(50,76,5,oak,material))+
        ink('M21 43Q17 49 20 55M16 41Q11 48 15 57M78 43Q82 49 79 55M83 41Q88 48 84 57',material))
      break
    }
    case 'cane':
      art=move(0,at(0,-7,1,-2),rot(at(-8,3,-2,0),50,70,
        path('M47 30H54L52 83H48Z',oak)+ink('M50 34V79M52 38L51 54')+box(46,78,8,6,1,bronze)+
        path('M46 31Q45 23 36 28L34 34Q21 28 32 20Q46 14 61 19L72 16 67 24 55 31Z',oak)+
        ink('M30 27Q31 21 45 21L64 22M42 24H56',light)+box(45,30,11,5,1,bronze)+hatch(48,31,4,3,2,light)))+
        ink('M32 85L68 85M39 88H58')+flash(50,84,at(0,0,.8,.05))
      break
    case 'ring':
      art=rot(at(-28,-12,8,-7),50,50,oval(50,55,26,29,oak,gold,1.6)+oval(50,56,19,22,dark)+
        ink('M28 42Q20 69 44 80M72 46Q79 69 57 81',light)+hatch(41,78,8,4)+
        path('M25 40Q27 22 50 21Q73 22 75 40L62 46H38Z',oak)+
        oval(50,31,19,14,dark,gold,2)+oval(50,30,16,11,patina,light)+
        ink('M38 28Q43 21 55 23M42 29L49 25',light)+
        flash(at(37,44,55,60),25,glint))
      break
    case 'bowl':
      art=move(at(-5,0,4,0),0,dish()+smoke(44,34,wave*3)+smoke(57,36,-wave*4)+
        ink('M39 47Q50 43 61 47Q49 50 37 47','#dfa361',.9))
      break
    case 'mirror':
      art=rot(at(-14,1,12,7),50,50,
        path('M47 55L45 84Q50 91 55 84L53 55Z',oak)+ink('M49 62V83',light)+
        box(44,63,12,4,1,bronze)+dot(50,36,27,oak,gold,1.5)+
        many(32,i=>rot(i*11.25,50,36,ink('M49 11L50 13',gold)))+
        dot(50,36,22,'#334744',light)+dot(50,36,19,blank,patina)+
        (id==='09C'?ink('M46 15L53 32 50 41 59 56M53 32L70 28',silver):'')+
        move(wave*5,0,path('M39 40L53 22 56 23 41 43Z',silver,blank)+ink('M41 49L59 26M48 44L57 32',light),.75)+
        flash(65,20,glint))
      break
    case 'chain':
      art=rot(at(-29,-20,-32,-24),50,50,many(6,i=>{
        const y=round(50+Math.sin(Math.PI*i/5)*at(6,15,1,8))
        return shackle(18+i*12.8,y,(i%2===0?77:103)+(2.5-i)*at(4,10,0,5))
      }))
      break
    case 'wood':
      art=rot(-13,50,50,path('M14 32L22 28 29 30 72 29 85 36 81 44 85 52 79 56 82 71 26 69 23 64 13 65 18 53Z',oak)+
        ink('M19 34L62 33 80 36M20 37L36 36M21 57Q32 54 46 59L78 60M23 61L51 64H72M57 37L70 39M68 51L81 47')+
        hatch(32,65,17,3)+many(5,i=>ink(`M${28+i*8} 41l-3 12`,i<=4*t?light:bronze,1.5))+
        ink('M24 52L61 41',gold,1.5)+flash(at(25,34,49,62),47,glint))
      break
    case 'jar':
      art=path('M32 28L33 34C10 43 25 72 31 81Q53 87 69 81C75 72 90 43 67 34L68 28Z',oak)+
        oval(50,28,19,5,dark)+ink('M30 38Q50 46 70 38M25 44Q50 51 75 44M30 73Q50 80 70 73')+
        path('M28 53Q50 58 72 53L69 66Q50 71 31 66Z',dark,bronze,.85)+
        ink('M31 58L37 65 44 59 50 66 56 59 63 65 69 58',gold)+hatch(37,77,12,4)+
        move(0,id==='14I'?at(-12,-8,-4,0):at(-1,-4,-9,-3),
          oval(50,24,21,5,oak)+box(44,17,12,5,2,oak)+ink('M34 24L41 22M54 26L66 24',light))
      break
    case 'pin':
      art=rot(at(-5,5,1,-6),50,50,
        path('M21 78L60 28 69 36 27 78Z',oak)+ink('M27 75L61 36',light)+
        path('M50 43L52 37 64 47 58 50Z',bronze)+
        path('M61 39Q49 22 41 29Q52 29 55 41M60 42Q68 53 80 49Q78 41 63 39',patina)+
        plum(65,30,1.34)+flash(60,24,glint))
      break
    case 'rice':
      art=dish()+many(34,i=>{
        const x=26+i*19%48,y=44-i*7%13+Math.abs(x-50)*.27
        return rot(i*37,x,y,oval(x,y,3,1.28,light,bronze,.65))
      })+many(7,i=>{
        const v=clamp(t*1.5-i*.085),x=38+i*4.3,y=14+25*v
        return rot(i*22+t*120,x,y,oval(x,y,2.8,1.25,gold),1-v)
      })
      break
    case 'medicine': {
      const leaf=path('M0 0Q-15 -20 0 -44Q15 -20 0 0Z','#364c38')+
        ink('M0 0V-39M0 -12L-6 -19M0 -21L6 -28M0 -25L-5 -31M0 -9L6 -17',gold)
      art=rot(at(-12,6,10,0),50,64,move(50,64,many(5,i=>rot(i*33-66,0,0,leaf))))+
        path('M24 56L76 56Q74 73 62 76V82H38V76Q26 73 24 56Z',oak)+
        ink('M28 60H72M32 69Q51 74 68 69M39 77H61',gold)+hatch(35,62,14,6)
      break
    }
    case 'scale':{
      const a=at(-9,13,-4,0), d=round(25*Math.sin(a*Math.PI/180))
      art=box(30,80,40,5,1,oak)+path('M47 73V24H53V73L63 80H37Z',oak)+dot(50,21,5,oak,gold)+
        rot(a,50,32,box(19,29,62,6,2,oak)+hatch(31,30,17,4)+dot(50,32,3,bronze,light))+
        many(2,i=>move(50*i,(i?1:-1)*d,
          ink('M12 58L25 32 38 58M25 32V58',gold,1)+
          path('M10 58Q25 81 40 58Z',oak)+ink('M15 61H35',light)))
      break
    }
    case 'incense':
      art=path('M24 54Q27 80 39 76L38 82H44L46 77H56L58 82H63L62 76Q76 74 76 54Z',oak)+
        hatch(36,70,13,4)+oval(50,54,27,5,dark)+plum(50,66,.56)+
        many(3,i=>rot((i-1)*9,50,53,ink('M50 53V30',gold,2)+ink('M50 53V45',silk,2.3)+
          dot(50,30,1.6,ember)+smoke(50,29,round((i+1)*wave))))
      break
    case 'tablet':
      art=move(0,at(4,0,-3,1),box(26,77,48,6,1,oak)+box(30,72,40,5,1,oak)+
        path('M33 72V25Q37 16 43 18L50 12 57 18Q63 16 67 25V72Z',oak)+
        box(38,26,24,42,1,dark)+plum(50,21,.43)+ink('M41 29H59V65H41ZM35 32V67M65 32V67')+
        hatch(31,78,17,4)+flash(59,30,glint))
      break
    case 'candle':{
      if(['01ZE','08K','01ZA','01WB','10M'].includes(id)){
        const lit=id==='01ZE'?5-Math.ceil(t*5):id==='08K'||id==='10M'?5:Math.floor(t*5)
        art=oval(50,71,39,10,oak)+many(5,i=>{
          const x=20+i*15,y=67+Math.abs(i-2)*2
          return box(x-4,y-29,8,30,1,'#993e23')+ink('M'+x+' '+(y-29)+'v-4',light,1.4)+
             (i<lit?fire(x,y-32,.68,flick+i*.2):id==='01ZE'?smoke(x,y-33,flick):'')
        })
        break
      }
      const k=at(.72,1,.8,.91)
      art=oval(50,80,22,4,oak)+box(43,70,14,9,1,oak)+oval(50,70,16,4,oak)+
        box(41,33,18,37,3,'#88412d')+hatch(45,58,6,10)+
        path('M41 33Q47 28 59 33V45Q56 48 55 41L52 38V49Q49 54 47 49L46 39Q41 47 41 33Z','#c97e4f')+
        ink('M50 34L49 28',light,1.8)+fire(49,29,k,flick*2)
      if(k<.4)art+=smoke(49,29,flick)
      break
    }
    case 'door':{
      const gap=id==='01K'?0:at(0,2,5,1)
      art=box(24,18,52,64,1,dark)+box(47,19,6,61,1,oak,blank)+
        many(2,i=>move((i?1:-1)*gap,0,box(24+i*26,18,26,63,1,oak)+
          many(3,n=>ink(`M${30+i*26+n*7} 19V80`))+
          box(25+i*26,25,24,4,1,dark,bronze)+box(25+i*26,69,24,4,1,dark,bronze)+
          dot(43+i*14,41,3,blank,gold)))+
        move(at(-10,-6,0,-1),0,box(32,50,36,7,1,oak)+hatch(35,51,13,5))+
        box(37,48,4,11,1,bronze)+box(59,48,4,11,1,bronze)
      break
    }
    case 'thread':
      art=rot(-32,47,52,box(25,20,40,6,2,oak)+box(25,73,40,6,2,oak)+
        box(30,26,30,47,2,'#722f29')+many(16,i=>ink(`M31 ${27+i*2.75}l28 ${i%3-1}`,i%4?silk:gold,1.3))+
        ink('M30 36L59 54M30 54L59 44M31 62L59 56','#ed9372',1.2))+
        ink(`M55 55C66 73 90 ${at(32,42,58,27)} 85 46S61 68 74 80`,silk,2)
      break
    case 'well':{
      const r=at(2,5,14,25)
      art=path('M16 41L22 70Q50 86 78 70L84 41Z',oak)+
        ink('M18 55Q50 74 82 55M31 52V61M50 55V64M69 52V61M39 64V75M61 64V75',gold)+
        oval(50,41,34,16,oak)+oval(50,41,27,11,'#23383a')+
        ink('M21 33L27 36M37 26L40 31M55 25L54 30M72 29L68 33M78 48L82 46M27 47L21 50M50 52V57')+
        oval(50,42,r,r*.35,blank,silver,.85)+oval(50,42,r*.5,r*.2,blank,patina,.8)+
        ink('M30 39L42 38M55 46H68',silver,1)
      break
    }
    case 'lantern':{
      const paper=/^(11|14)/.test(id)
      const k=id==='01I'?at(1,.72,.08,0):id==='01B'?at(0,.04,.55,1):.85
      art=rot(at(-8,4,-5,6),50,19,
        path('M30 46Q30 13 50 13Q70 13 70 46',blank,gold,1.6)+
        box(36,26,28,6,2,oak)+box(32,32,36,5,2,oak)+box(33,71,34,5,2,oak)+box(36,77,28,5,2,oak)+
        (paper?path('M35 37C16 39 16 69 35 71H65C84 69 84 39 65 37Z','#7f4725')+
          ink('M39 37Q22 56 39 71M61 37Q78 56 61 71M50 38V70',gold)+
          many(5,i=>ink(`M26 ${42+i*6}q24 6 48 0`)):
          path('M37 37Q42 43 33 56Q29 66 39 71H61Q71 66 67 56Q58 43 63 37Z','#413121')+
          ink('M36 61Q35 54 40 50M36 75Q23 77 25 63L31 40Q31 35 35 34M64 75Q77 77 75 63L69 40Q69 35 65 34',light,1.6))+
        fire(50,65,k,flick)+hatch(40,78,9,3))
      break
    }
    default:
      art=many(23,i=>{
        const h=round(2+Math.sin(i*Math.PI/22)*Math.abs(Math.cos(i*.74+t*4))*at(14,24,8,16))
        return ink(`M${round(12.5+i*3.4)} ${50-h}v${2*h}`,i%3?gold:light,1.6)
      })
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100%" height="100%" aria-hidden="true" stroke-linecap="round" stroke-linejoin="round" style="filter:drop-shadow(0 2px 2px #04060399)">${art}</svg>`
}
