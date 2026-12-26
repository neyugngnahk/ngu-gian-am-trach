// Wet brick, sky sheen and concentric raindrop disturbance in world metres.
// The floor and the well each remain a single opaque draw, including in the hand mirror.
export function water(material,well,time){
 material.onBeforeCompile=shader=>{
  shader.uniforms.rainTime=time.clock
  shader.uniforms.rainForce=time.force
  shader.vertexShader='varying vec3 rainP;\n'+shader.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n rainP=position;')
  shader.fragmentShader=`
   varying vec3 rainP;
   uniform float rainTime,rainForce;
   float rhash(vec2 c){
    vec3 q=fract(vec3(c.xyx)*vec3(.11369,.13787,.11933));
    q+=dot(q,q.yzx+19.19);
    return fract((q.x+q.y)*q.z);
   }
   float rnoise(vec2 p){
    vec2 c=floor(p),d=fract(p);d=d*d*(3.-2.*d);
    return mix(mix(rhash(c),rhash(c+vec2(1,0)),d.x),mix(rhash(c+vec2(0,1)),rhash(c+1.),d.x),d.y);
   }
  `+shader.fragmentShader
  shader.fragmentShader=shader.fragmentShader.replace('#include <roughnessmap_fragment>',`
   vec2 ground=rainP.xz;
   float wetness=.52*rnoise(ground*1.08)+.25*rnoise(ground*2.73)+.14*rnoise(ground*8.82)+.09*rnoise(ground*28.);
   float pool=${well?'1.':'smoothstep(.616,.703,wetness)'};
   float roughnessFactor=${well?'.19':'mix(roughness*texture2D(normalMap,vNormalMapUv).a,.16,pool)'};
  `).replace('#include <opaque_fragment>',`
   vec3 eyeDir=normalize(cameraPosition-rainP);
   float fresnel=pow(max(1.-abs(eyeDir.y),0.),2.);
   vec2 grid=ground*${well?'3.5':'2.75'};
   float seed=rhash(floor(grid)),time=fract(.86*rainTime+seed*9.);
   float radius=length(fract(grid)-.5+vec2(.16)*sin(vec2(53.,13.)*seed));
   float drop=(radius-.36*time);
   float ripple=rainForce*pow(max(0.,1.-abs(drop)*18.),2.)*(1.-time)*step(seed,.47);
   float sky=smoothstep(.02,.74,eyeDir.y-.2*eyeDir.z+wetness-.31);
   float lamp=exp(-abs(rainP.x-8.2+eyeDir.x*.74)*6.-abs(rainP.z-14.)*.57);
   vec3 reflection=mix(vec3(.042,.057,.073),vec3(.17,.239,.31),sky)*(.26+.79*fresnel);
   reflection+=vec3(.33,.106,.021)*lamp;
   ${well?`
   float bank=1.-smoothstep(.44,.725,distance(ground,vec2(3.2,14.)));
   outgoingLight=(outgoingLight*.22+reflection*(.055+.18*wetness)+ripple*.18)*bank;
   `:`
   float crease=smoothstep(.06,.49,texture2D(normalMap,vNormalMapUv).a);
   float exposure=smoothstep(.012,.104,dot(outgoingLight,vec3(.26,.58,.16)));
   float sparkle=.27+.72*rnoise(ground*vec2(4.5,11.2));
   outgoingLight=mix(outgoingLight,outgoingLight*.59+reflection*(.11+.56*exposure)*sparkle+ripple*.055,pool);
   outgoingLight+=.124*fresnel*(1.-crease)*reflection;
   `}
   #include <opaque_fragment>
  `)
 }
 material.customProgramCacheKey=()=>well?'well-02':'brick-02'
}
