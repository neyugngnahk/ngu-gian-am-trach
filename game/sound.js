// Non-musical foley. A damped, filtered noise burst for wood, air and footsteps.
let ctx,bus,buffer,rain
export function start(volume){
 if(!window.AudioContext)return
 if(!ctx){
  ctx=new AudioContext();bus=ctx.createGain();bus.connect(ctx.destination)
  buffer=ctx.createBuffer(1,ctx.sampleRate*3,ctx.sampleRate)
  const waves=buffer.getChannelData(0)
  for(let i=0;i<waves.length;i++)waves[i]=Math.random()*2-1
  rain=ctx.createGain();rain.gain.value=.06
  const src=ctx.createBufferSource(),f=ctx.createBiquadFilter()
  f.type='lowpass';f.frequency.value=1400;src.buffer=buffer;src.loop=true
  src.connect(f).connect(rain).connect(bus);src.start()
 }
 if(ctx.state==='suspended')ctx.resume().catch(()=>{})
 bus.gain.value=volume
}
export function shelter(inside){if(ctx)rain.gain.setTargetAtTime(inside?.017:.068,ctx.currentTime,.35)}
export function fx(type='tap',pan=0){
 if(!ctx)return
 const [hz,dur,level,q]=({wood:[380,.29,.5,7],tap:[1050,.11,.26,6],chase:[124,.56,.72,4],step:[220,.27,.23,1],match:[4500,.54,.12,1],well:[126,.9,.8,3],bell:[1640,1.4,.62,90],page:[2150,.32,.09,1],wind:[610,2,.13,2],tape:[3800,2.7,.04,1]})[type]
 const src=ctx.createBufferSource(),f=ctx.createBiquadFilter(),gain=ctx.createGain(),stereo=ctx.createStereoPanner(),t=ctx.currentTime
 src.buffer=buffer;src.loop=true;f.type='bandpass';f.Q.value=q;f.frequency.value=hz*(.95+Math.random()*.1)
 gain.gain.setValueAtTime(.001,t);gain.gain.linearRampToValueAtTime(level,t+Math.min(dur*.07,.05));gain.gain.exponentialRampToValueAtTime(.0001,t+dur)
 stereo.pan.value=Math.min(1,Math.max(-1,pan))
 src.connect(f).connect(gain).connect(stereo).connect(bus)
 src.start(t,Math.random());src.stop(t+dur+.01)
}
