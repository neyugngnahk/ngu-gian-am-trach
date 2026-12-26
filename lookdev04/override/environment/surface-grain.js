import * as T from '../three.js'

// The reference is a source of high-frequency surface detail only. Never sample
// through the camera or place a billboard. In the absence of the sheet, the
// high-pass term is neutral and the rest of the PBR material is still valid.
export function sampleSheet(){
 const input={value:null}
 if(typeof document!=='undefined'){
  const file=new URL('../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_02_FPS_GianGiua_CotTran.jpg',import.meta.url)
  new T.TextureLoader().load(file.href,t=>{
   t.colorSpace=T.SRGBColorSpace
   input.value=t
  })
 }
 return input
}

const relief=`
uniform sampler2D grainSheet;
float sampleRelief(vec2 local, vec4 patchPx) {
 // Mirror clean swatches at their borders. Suppress the colour and illumination
 // of the reference with a local log contrast ratio between two mip levels.
 vec2 fold=1.-abs(fract(.5*local)*2.-1.);
 vec2 uv=(patchPx.xy+patchPx.zw*fold)/vec2(1344.,756.);
 uv.y=1.-uv.y;
 vec2 span=fwidth(local)*patchPx.zw;
 float lod=clamp(log2(max(1.,max(span.x,span.y))),0.,3.6);
 vec3 raw=textureLod(grainSheet,uv,lod).rgb;
 vec3 soft=textureLod(grainSheet,uv,3.6).rgb;
 vec3 gray=vec3(.30,.54,.16);
 return clamp((dot(raw,gray)+.006)/(dot(soft,gray)+.006),.38,1.83);
}
`

// Coordinates in metres or cylindrical UVs. The five measured swatches contain
// bare plaster, oak, paper or floor grain with no ornaments or hard silhouettes.
const accents={
 lime:`
  if(houseP.z<.5 && abs(houseP.x-10.)<2.2){
   vec2 p=vec2(houseP.x-8.20,3.15-houseP.y);
   p+=.11*(texture2D(map,vMapUv*1.17).rg-.46);
   float grain=sampleRelief(p*vec2(.48,.80),vec4(422.,161.,212.,127.));
   float flakes=sampleRelief(p*vec2(1.47,.58),vec4(775.,173.,66.,144.));
   float corner=smoothstep(1.38,2.23,abs(houseP.x-10.));
   float shadow=smoothstep(.21,1.88,houseP.y);
   diffuseColor.rgb*=mix(grain,flakes,.28+.45*corner)*(1.055-.41*corner)*(.41+.59*shadow);
  }else if(houseP.z>9.){
   vec2 wall=vec2(houseP.x+houseP.z,-houseP.y);
   vec2 debris=texture2D(map,wall*.79).rg;
   float rough=sampleRelief(wall*vec2(1.03,1.64)+.07*debris,vec4(422.,161.,212.,127.));
   float eroded=smoothstep(.20,.42,debris.r+.26*texture2D(map,wall*3.42).r);
   diffuseColor.rgb*=clamp(1.82*rough-.66,.27,2.36)*(.53+1.03*eroded)*vec3(.93,1.,1.1);
  }`,
 seal:`
   vec2 p=vec2(vMapUv.x*4.3,(2.9-houseP.y)*1.58);
   p.x+=.08*texture2D(map,vMapUv*2.).r;
   float fissure=sampleRelief(p,vec4(668.,473.,72.,127.));
   float pores=sampleRelief(p*vec2(2.31,1.72)+.38,vec4(672.,32.,55.,121.));
   diffuseColor.rgb*=clamp(fissure*1.49+pores*.89-1.30,.115,2.48);
   diffuseColor.rgb*=mix(vec3(.70,.86,.99),vec3(1.07,.97,.95),smoothstep(.21,1.21,houseP.y));`,
 wood:`
  if(houseP.x>7.70 && houseP.x<12.30 && houseP.z<6.6 && houseP.y>-.1 && houseP.y<4.60){
   bool boards=abs(houseP.y)<.025;
   vec2 pos=boards?vec2(houseP.x,-houseP.z):vec2(vMapUv.x,-vMapUv.y);
   float pores=boards?sampleRelief(pos*vec2(1.04,2.12),vec4(395.,619.,172.,70.)):
                       sampleRelief(pos*vec2(6.61,1.74),vec4(1033.,101.,58.,376.));
   float wear=texture2D(map,vMapUv*vec2(2.89,1.41)).r;
   diffuseColor.rgb*=clamp(.87*pores+.38*wear+.047,.54,1.96);
   if(boards){
    float dark=1.-smoothstep(.37,.62,length(houseP.xz-vec2(10.,3.1)));
    diffuseColor.rgb*=vec3(1.12,1.05,.97)*(1.-dark*.49);
   }else if(houseP.z<2.17 && abs(houseP.x-10.)<1.45){
    diffuseColor.rgb*=.51+.49*smoothstep(.17,1.31,houseP.y);
   }
  }`,
 stone:`
  if(houseP.x>12.82 && houseP.x<13.87 && houseP.z>2.6 && houseP.z<5.35 && houseP.y>.1){
   vec2 p=vec2(houseP.z,1.98-houseP.y);
   float paper=sampleRelief(p*vec2(1.65,.66),vec4(1220.,306.,95.,214.));
   float rim=smoothstep(.24,.73,abs(houseP.z-3.99));
   diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.132,.085,.050),.35)*paper*(1.15-.20*rim);
  }else if(houseP.z>9.35 && houseP.y>1.74 && houseP.y<1.95 && (houseP.x<.3 || houseP.x>19.7 || houseP.z>19.3)){
   float chips=sampleRelief(houseP.xz*vec2(2.41,2.02),vec4(422.,161.,212.,127.));
   diffuseColor.rgb*=clamp(3.6*chips-2.19,.21,2.55)*vec3(.98,1.,1.24);
  }`
}

const brick=`
 // Uneven fired bricks. Two scales of weathering break up the repeating course.
 vec2 p=rainP.xz;
 vec2 id=floor(p/.30);
 vec2 jitter=texture2D(map,p*vec2(.17,.19)).rg;
 float firing=fract(52.982*fract(dot(id,vec2(.06711056,.00583715))));
 float salt=texture2D(map,p*.63+jitter*.031).r;
 float kiln=texture2D(map,p*.136).r;
 float chips=smoothstep(.03,.19,salt)*smoothstep(.05,.39,kiln);
 float grout=1.-smoothstep(.02,.17,texture2D(map,vMapUv).r);
 vec3 clayTint=mix(vec3(.81,.95,.97),vec3(1.26,1.07,.90),firing);
 diffuseColor.rgb*=clayTint*(.71+.26*chips+.44*jitter.r+.24*salt);
 diffuseColor.rgb+=vec3(.025,.020,.014)*grout*(.31+.72*kiln);
`

export function finishGrain(m,tag,samples){
 if(tag!=='wet')m.userData.grainSheet=samples
 const prior=m.onBeforeCompile
 m.onBeforeCompile=shader=>{
  prior.call(m,shader)
  if(tag!=='wet'){
   shader.uniforms.grainSheet=samples
   shader.fragmentShader=relief+shader.fragmentShader
  }
  shader.fragmentShader=shader.fragmentShader.replace('#include <normal_fragment_begin>',
   (tag==='wet'?brick:accents[tag])+'\n#include <normal_fragment_begin>')
 }
 m.customProgramCacheKey=()=> 'surface-04-'+tag
}
