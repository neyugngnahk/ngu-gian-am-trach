import * as T from './three.js'
// The rear view is rendered from Minh's eye, reversed once on the bronze disc.
export function mirrorPass(renderer){
 const lens=new T.WebGLRenderTarget(384,384,{depthBuffer:true})
 const eye=new T.PerspectiveCamera(72,1,.06,32)
 const screen=new T.Scene(),quad=new T.OrthographicCamera(-1,1,1,-1,0,2)
 const surface=new T.ShaderMaterial({
  uniforms:{rear:{value:lens.texture}},transparent:true,depthTest:false,depthWrite:false,
  vertexShader:`varying vec2 uv0;
    void main(){uv0=uv;gl_Position=vec4(position.xy,0.,1.);}`,
  fragmentShader:`uniform sampler2D rear;
  varying vec2 uv0;
  void main(){
   vec2 p=uv0*2.-1.;float d=length(p);
   float a=atan(p.y,p.x);
   if(d>.99)discard;
   vec3 bronze=vec3(.34,.19,.06)*(.52+.42*sin(2.*a+.8)+.2*cos(166.*d)+.1*cos(64.*a));
   vec3 reflected=texture2D(rear,vec2(.5-.5*p.x,.5+.5*p.y)).rgb*vec3(1.12,1.02,.69)+vec3(.025,.024,.01);
   reflected*=1.-.5*pow(d,5.);
   reflected+=vec3(.055)*(1.-smoothstep(.04,.17,abs(p.y-p.x*.35-.38)));
   gl_FragColor=vec4(d<.91?reflected:bronze,1.);
   #include <colorspace_fragment>
  }`
 })
 screen.add(new T.Mesh(new T.PlaneGeometry(2,2),surface))
 const res=new T.Vector2()
 return (scene,camera)=>{
  eye.position.copy(camera.position)
  eye.rotation.set(-camera.rotation.x*.55,camera.rotation.y+Math.PI,0,'YXZ')
  renderer.setRenderTarget(lens);renderer.render(scene,eye);renderer.setRenderTarget(null)
  const {x:w,y:h}=renderer.getSize(res),size=Math.round(Math.min(w*.39,h*.415))
  const y=matchMedia('(pointer:coarse)').matches?(w>h?.41:.49):.16
  renderer.setViewport(Math.round(w*.95-size),Math.round(y*h),size,size)
  renderer.autoClear=false;renderer.render(screen,quad)
  renderer.autoClear=true;renderer.setViewport(0,0,w,h)
 }
}
