// Tranh cận vật. Mỗi lớp chỉ đọc thao tác đã thực hiện, không đọc đáp án.
const gold='#ddbc81',brass='#997346',ink='#171614',ash='#837765',ivory='#fff2c9',fire='#ffad53',red='#d76543'
const wood='url(#puzOak)',hot='url(#puzWarm)',metal='url(#puzBronze)',none='none'
const many=(n,fn)=>Array.from({length:n},(_,i)=>fn(i)).join('')
const group=(x,y,art,r=0,k=1)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${k})">${art}</g>`
const paint=(f,s,w)=>`fill="${f}" stroke="${s}" stroke-width="${w}"`
const p=(d,f=none,s=gold,w=1.1)=>`<path d="${d}" ${paint(f,s,w)}/>`
const b=(x,y,w,h,r=1,f=ink,s=brass)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" ${paint(f,s,1)}/>`
const o=(x,y,rx,ry=rx,f=none,s=gold,w=1)=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" ${paint(f,s,w)}/>`
const glow=(x,y,r)=>o(x,y,r,r,hot,none)
const label=(x,y,t,c=ivory,k=13)=>`<text x="${x}" y="${y}" text-anchor="middle" font-family="Georgia,serif" font-size="${k}" font-weight="600" fill="${c}" stroke="none">${t}</text>`
const bloom=(x,y,r=1,c=brass)=>group(x,y,many(8,i=>group(0,0,o(0,-6,2,6,none,c,.8),i*45))+o(0,0,3,3,c,none),0,r)
const spark=(x,y)=>group(x,y,p('M0-7 1-1 6 0 1 1 0 7 -1 1 -6 0 -1-1Z',ivory,none))
const feather=(x,y,d=1)=>group(x,y,many(13,i=>p(`M0 0q${(5+i*1.5)*d} ${-14+i} ${(15+i)*d} ${-20+i*2}`,none,brass,.7)))
const plate=(x,y,rad,k)=>group(x,y,
  o(0,0,rad,rad,metal,gold)+o(0,0,rad-3,rad-3,ink,brass)+
  group(0,0,many(32,i=>group(0,0,p(`M0 ${4-rad}v${i%4?2.6:6}`,none,i%4?brass:gold,.95),i*11.25))+
  o(0,0,rad-10,rad-10,wood,brass)+p(`M-3 ${11-rad}h6l-3 5Z`,fire,none),k))
const flame=(x,y,k=1)=>group(x,y,glow(0,-6,21)+p('M0 0Q-7-2 1-16Q8-2 0 0',fire,ivory,.75)+o(0,-3,1.4,3,ivory,none),0,k)
const candle=(x,y,h,on)=>group(x,y,p('M-13 0h26l-6-4H-7Z',metal)+b(-5,-h,10,h-4,1,on?'#a95736':'#513329',gold)+p(`M-4 ${-h}q2 12 4 4t4 1M0 ${-h}v-4`,none,gold,.85)+(on?flame(0,-h-3):''))
const icons=[
  'M0-10C-1-5-8-1-6 5S7 11 6 2Q5-1 0-10Z M-3 3Q-2 7 1 6',
  'M-7 7Q-9-6 9-8Q8 10-7 7ZM-9 9 5-4M-1 1V-3M-4 4H2',
  'M0 9C-12 5-4 0-6-5L-2-2Q1-5-1-11Q7-6 4-1L7-3Q10 6 0 9ZM0 8Q-4 5 1 1L2 7',
  'M-11 6-4-5 0 1 4-8 11 6ZM-7 9H7M0 1 3 6'
]
const grain=many(24,i=>p(`M0 ${i*5}q36 ${Math.sin(i)*5} 104 0t94 0 92 0 104 0 68 0`,none,'#d0a066',.45))
const frame=`<defs>
 <radialGradient id="puzWarm"><stop stop-color="#ffb44e" stop-opacity=".52"/><stop offset="1" stop-color="#d97836" stop-opacity="0"/></radialGradient>
 <linearGradient id="puzOak" x2="0" y2="1"><stop stop-color="#40291a"/><stop offset=".56" stop-color="#211917"/><stop offset="1" stop-color="#100f10"/></linearGradient>
 <linearGradient id="puzBronze"><stop stop-color="#57402b"/><stop offset=".38" stop-color="#a17d45"/><stop offset=".73" stop-color="#635236"/><stop offset="1" stop-color="#493327"/></linearGradient>
 </defs>${b(1,1,448,114,4,wood,'#634831')}<g opacity=".17">${grain}</g>${b(5,5,440,106,2,none,'#624930')}${many(4,i=>group(i%2?435:15,i<2?15:101,p('M-5 15V-5H15M-1 4V-1H4',none,gold,.7)+o(3,3,1.4,1.4,gold,none),[0,90,-90,180][i]))}`

function drawing(id,choices,opts){
  const n=choices.length,last=choices[n-1], has=s=>choices.includes(s)
  const disks=(pair=false)=>many(pair?2:id==='chest'?3:4,i=>{
    const x=225+(i-(pair?.5:id==='chest'?1:1.5))*(pair?122:98)
    const v=choices[i],a=(v?opts.indexOf(v)*360/opts.length:0)
    return (v?glow(x,64,52):'')+plate(x,66,37,a)+
      (id==='lock'?group(x,18,p(icons[i],none,v?ivory:gold,1.4)):
       pair?label(x,22,['Ngày','Tháng'][i],gold):
       group(x,17,many([3,5,2][i],j=>p(`M${(j-([3,5,2][i]-1)/2)*6+2} -5l-4 10`,none,gold,1.35))))+
      label(x,72,v||'·',v?ivory:brass,v&&v.length>2?15:19)+(v?spark(x+24,42):'')
  })
  switch(id){
    case 'lock':return disks()
    case 'chest':return b(46,26,358,80,8,wood)+b(50,30,350,72,6,none)+disks()
    case 'box':return b(58,11,334,94,6,wood)+[94,356].map(x=>many(9,i=>bloom(x+(i%3-1)*18,35+Math.floor(i/3)*22,.77))).join('')+disks(true)
    case 'pry':{
      let count=choices.filter(x=>x==='Bẩy đinh').length
      return o(211,66,142,37,metal,gold)+o(211,60,142,36,wood,gold)+o(211,59,131,30,none,brass)+
        many(5,i=>p(`M${117+i*44} 34v50`,none,brass,.65))+
        many(5,i=>group(211+112*Math.sin(i*1.256),59-25*Math.cos(i*1.256),o(0,0,5,3,ink,brass)+
          (i<count?p('M0-21v12m-5-12h10',none,ivory,2)+glow(0,-15,11):o(0,0,5,4,'#917f62',ivory)+p('M-2 0h4',none,ink))))+
        group(285,80,p('M0 0q16 7 30-8l92-41 3 7-93 42Q13 12 0 5Z','#514a3f',ivory)+(has('Quấn thừng')?many(12,i=>p(`M${73+i*3} ${-35-i*1.32}l7 14`,none,i%2?brass:gold,2.8)):''))
    }
    case 'sneak':return group(225,54,p('M-60 43Q-57 28-21 20L-24-13Q-22-39 0-40T24-13L21 20Q57 28 60 43Z',ink)+
      p('M-21 18Q-4 32 21 18M-20 12Q0 24 20 12M-23-9Q-1-20 23-9L23-22Q1-30-23-22Z',metal)+
      [-1,1].map((d,i)=>group(29*d,0,o(0,0,4,9,wood,gold)+p(`M${d*24} 10q${d*26}-14 0-28m${d*12} 35q${d*34}-23 0-42`,none,has(opts[1-i])?fire:brass,1.4)+(has(opts[1-i])?glow(d*36,0,45):'')+label(d*99,4,opts[1-i],has(opts[1-i])?ivory:gold))).join(''))
    case 'rice':return many(5,i=>group(69+i*78,61,
      p('M-32 0Q-25 25-10 26H10Q25 25 32 0Z',wood)+o(0,0,32,9,ink,gold)+
      p('M-11 27v4h22v-4M-23 16Q0 23 23 16',none,brass)+bloom(0,15,.53)+
      (choices[i]?glow(0,-7,40)+many(27,j=>group(19*Math.sin(j*9),-3+(j%6)*1.3,o(0,0,2.7,1.25,ivory,none),j*42))+label(0,-25,choices[i]):'')))
    case 'weave':return b(107,9,236,98,3,wood)+many(25,i=>p(`M${117+i*9} 13v90`,none,brass,i%4?.6:1.6))+
      many(4,i=>group(0,25+i*22,label(78,4,i+1,gold)+p('M108 0H342',none,ash,.7)+
      many(3,j=>o(153+j*72,0,5,5,ink,j===[0,1,2,1][i]?red:brass,1.6))))+
      (n?p('M117 12'+choices.map((v,i)=>`L${153+72*opts.indexOf(v)} ${25+i*22}`).join(''),none,red,3)+
      group(153+72*opts.indexOf(last),25+(n-1)*22,p('M-24 0Q0-10 24 0Q0 10-24 0Z',metal,ivory)+b(-8,-2,16,4,1,red,none)):'')
    case 'ink':return many(3,i=>group(96+i*129,50,(has(opts[i])?glow(0,0,60):'')+[
      b(-38,-17,76,39,8,'#252626',gold)+o(0,-4,37,17,'#373736',gold)+o(0,-4,28,11,ink,ash)+p('M-23-6Q-18-12-5-11',none,ivory),
      p('M-27-9Q-40 25 0 24T27-9L49-19 32 5M-24-8C-63-27-47 9-29 5M-24-8Q0-35 24-8',wood)+o(0,-10,27,6,metal)+o(0,-25,6,4,metal),
      b(-42,-17,84,21,2,wood)+b(-48,4,96,8,1,metal)+b(-42,12,7,12)+b(35,12,7,12)+bloom(0,-7,.8)
    ][i]+(has(opts[i])?group(0,-9,b(-20,-12,40,24,1,'#dcc094',ivory)+many(4,j=>p(`M-14 ${-7+j*4}h${22+j%2*8}`,none,ink,.8)),-9):'')+label(0,43,['Nghiên đá','Siêu thuốc','Sập gụ'][i],gold)))
    case 'drawers':return b(28,10,200,96,2,wood)+many(36,i=>{
      const mark=[1,11,15,19,23,26,34].indexOf(i)
      const open=has(opts[mark])
      return group(33+i%6*32,13+Math.floor(i/6)*15,b(0,0,30,13,1,open?metal:wood)+o(15,6,2.4,2.4,ink,gold)+(mark===2?b(4,0,5,13,0,red,brass):mark>=0&&mark!==5?p('M6 10h4m10 1h4',none,ivory,.85):''))
    })+b(242,10,178,96,3,ink)+many(5,i=>label(331,27+i*17,(i+1)+'  ·  '+(choices[i]||'—'),choices[i]?ivory:brass))
    case 'weigh':{
      const r=n?(Number(last)-3)*2:0
      return group(225,43,p('M0-27v76M-20 53h40L0 41Z',metal)+o(0,-25,7,7,wood,gold)+
        group(0,0,b(-127,-2,254,4,1,metal,gold)+o(0,0,5,5,metal,gold)+many(29,i=>p(`M${-98+i*7} 2v${i%4?3:6}`,none,gold,.7)),r)+
        [-1,1].map(d=>group(112*d,d*r*1.95,p('M-37 30 0 0 37 30M0 0v30M-37 30Q0 49 37 30Z',wood,gold)+
          (d===1?many(Number(last)||0,i=>b(-11,25-i*4,22,4,1,metal,gold)):p('M-21 29Q-4 4 21 29Z',metal,brass)))).join('')+
        many(5,i=>label([-70,-40,-20,40,70][i],-14,choices[i]||'·',choices[i]?ivory:brass,15)))
    }
    case 'ring3':return group(226,61,
      p('M-36-8Q-36 29 0 29T36-8M-27 33h54M-31 28h62',wood)+o(0,-8,36,8,ink,gold)+bloom(0,11,.7)+
      (has('Đốt bột')?flame(0,-7,1.3)+p('M-9-13Q-26-23-9-32T-8-47M7-19q17-8 4-16',none,ash):'')+
      [-1,1].map(d=>group(d*91,0,o(0,0,16,16,has('Xin keo')&&d===1?gold:metal)+b(-4,-4,8,8)+o(0,0,12,12,none,ink,.8))+
        candle(150*d,34,54,has('Thắp nến'))).join(''))
    case 'birthmark':return group(225,53,
      o(0,0,47,47,metal,gold)+o(0,0,42,42,'#3a4847',gold)+p('M-27 30Q-25 21-12 20L-13 13Q-34-19-10-29T18 3L13 13 12 20Q25 21 27 30Q0 53-27 30Z',wood)+p('M-18 6Q-2 14 18 6M-21 24Q0 35 21 24',none,brass)+
      (last==='Gáy trái'?p('M-7 11q-5 9 0 9t0-9',red,none):'')+p('M-34-11l24-18M-36 1l37-33M19 21l18-21',none,'#b2b5a4',.8)+
      [-1,1].map(d=>group(127*d,0,bloom(0,0,1.7)+o(0,0,27,27,none,brass)+p('M-34 0H-66M34 0H66',none,brass))).join('')+(last?glow(0,8,41)+label(0,52,last):''))
    case 'wax':return many(5,i=>group(69+78*i,94,
      o(0,0,32,7,'#3a2d24',brass)+o(3,0,22,4,none,ash)+
      (choices[i]?candle(0,0,[25,42,59][opts.indexOf(choices[i])],true):
       p(`M0 -6V${-[59,42,25,42,59][i]}m-6 0h12`,none,brass,.8))))
    case 'screens':return many(3,i=>group(108+i*117,61,
      p('M-28 28v14M28 28v14',none,gold,3)+
      group(0,0,b(-43,-38,86,76,2,wood,gold)+b(-39,-34,78,68,1,none,brass)+
      (choices[i]?glow(0,5,52):'')+
      [p('M-20 31Q-7 24-10 5T5-27M-7-8L17 4',none,gold,2.3)+feather(-6,-6,-1)+feather(15,4,.68)+feather(4,-13,.62),
       p('M0 30Q-6 16 0-6M-3 20Q-22 5-25 14T-3 20M-3 25Q24 4 28 8T-3 25')+bloom(0,-9,1.76,gold),
       many(4,j=>group(-13+j*6,17-j*14,b(-3,-13,6,13,2,metal,gold),19))+p('M-3-7Q10-27 27-19Q12-17-3-7M-10 7Q-32 5-27-18Z',metal)
      ][i],choices[i]?(opts.indexOf(choices[i])-1)*8:0,.87)+label(0,-43,['Tùng','Cúc','Trúc'][i],gold,11)))
    case 'name':return group(225,56,
      candle(-169,36,52,true)+candle(169,36,52,true)+
      b(-123,-25,246,50,4,wood,gold)+b(-118,-20,236,40,3,none,brass)+
      p('M-102 28h204l8 6H-110ZM-53-28Q-18-29 0-41Q18-29 53-28Z',metal,brass)+
      bloom(-97,0,.9)+bloom(97,0,.9)+label(0,6,last||'·   ·   ·',last?'#ee8963':gold,17))
    default:return ''
  }
}

export function puzzleArt(a,attempt=[]){
  if(!a?.puzzle) return ''
  const options=a.puzzle.options
  const content=drawing(a.id,attempt.filter(v=>options.includes(v)),options)
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 450 116" width="100%" aria-hidden="true" style="display:block" stroke-linejoin="round" stroke-linecap="round">${frame}${content}</svg>`
}


