import {spots} from './house.js'
const icon=p=>`<svg viewBox="0 0 24 24" fill="none" stroke="#e3c38a" stroke-width="1.4">${p}</svg>`
const oil=icon('<path d="M12 2Q5 11 5 15a7 7 0 0014 0Q19 11 12 2ZM8 15q0 4 4 4"/>')
const match=icon('<path d="m4 20 12-12m-6 13 9-9"/><ellipse cx="17" cy="6" rx="2" ry="3" transform="rotate(40,17,6)"/>')
const mind=icon('<path d="M2 12Q12-3 22 12Q12 27 2 12Z"/><circle cx="12" cy="12" r="3"/>')
export const meters=s=>`<span title="Lý trí">${mind} ${Math.ceil(s.sanity)}</span>${s.player.hasLamp?`<span title="Dầu">${oil} ${Math.ceil(s.oil)}%</span><span title="Diêm">${match} ${s.matches}</span>`:''}${s.safe>0?'<b>Hương '+Math.ceil(s.safe)+'s</b>':''}`
export const flames=r=>Array.from({length:5},(_,i)=>`<svg viewBox="0 0 18 40" fill="none" stroke="${i<r?'#ffd38a':'#ccc1a0'}"><path d="M5 32V17L9 19L13 17V32M2 33H16M5 36H13M9 18V14"/>${i<r?'<path d="M9 2Q2 14 9 14Q15 13 9 2" fill="#ed9e43"/>':''}</svg>`).join('')
export function mapSVG(p,s,key){
 const [x,,z]=spots[key],f=p.floor,rows=['Bếp','Gian Tả','Gian Giữa','Gian Hữu','Buồng thêu']
 const rooms=[0,3.8,7.8,12.2,16.2,20].map(t=>t*20+10)
 const labels=(x,y,n)=>`<text x="${x}" y="${y}">${n}</text>`
 return `<svg viewBox="0 0 420 420" class="map" role="img" aria-label="Sơ đồ nhà tổ"><g fill="#181e1e" stroke="#ae9562"><rect x="10" y="10" width="400" height="390"/>
 ${f==='ground'?rows.map((r,i)=>{
 const open=s.chapter==5||[1,3,5,4,2][i]<=Math.max(s.chapter,s.rings?s.rings+1:0),cx=(rooms[i+1]+rooms[i])/2
 return `<rect x="${rooms[i]}" y="10" width="${rooms[i+1]-rooms[i]}" height="150" fill="${open?'#493e29':'#242825'}"/><path d="M${cx-10} 160h20" stroke="${open?'#e2b96e':'#a84736'}" stroke-width="5"/><g stroke="none">${labels(cx,80,r)}</g>`
 }).join('')+'<path d="M10 203H410"/><circle cx="74" cy="290" r="18"/><rect x="156" y="247" width="34" height="16"/><rect x="336" y="305" width="58" height="42"/>':f==='attic'?'<path d="M20 55H320M20 116H320M126 55V116M48 55V116M310 55V116M334 40H410V130H334Z"/>':'<path d="M12 12H86V110H12ZM170 26H250V140H170Z"/>'}</g>
 ${f==='ground'?labels(210,188,'Hiên')+labels(74,328,'Giếng')+labels(170,284,'Bàn cúng')+labels(210,386,'Cổng'):labels(210,212,f==='attic'?'Gác mái · Gác xép':'Hầm Bếp · Huyết Huyệt')}
 <path d="M0-9L7 0 0 9-7 0Z" fill="#eeb04f" stroke="#ffdb94" transform="translate(${10+x*20},${10+z*20})"/>
 <path d="M0-10L7 7 0 3-7 7Z" fill="#b3ebe7" stroke="#173334" transform="translate(${10+p.x*20},${10+p.z*20}) rotate(${-p.yaw*180/Math.PI})"/></svg>`
}
