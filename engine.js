import * as T from 'three';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {furU,V,clamp} from './base.js';
export const W=1080,H=1920;
export const r=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});r.setSize(W,H,false);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;r.toneMapping=T.NoToneMapping;
const vs='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fsS=new T.Scene(),quad=new T.Mesh(new T.PlaneGeometry(2,2));quad.frustumCulled=false;fsS.add(quad);const oc=new T.OrthographicCamera(-1,1,1,-1,0,1);
const sm=(u,f,o={})=>new T.ShaderMaterial({uniforms:u,vertexShader:vs,fragmentShader:f,depthTest:false,depthWrite:false,...o});
const pass=(m,t)=>{quad.material=m;r.setRenderTarget(t);r.render(fsS,oc)};
let sc=1,RT,AC,BL,bloom;export function size(s){sc=s;const w=W*s|0,h=H*s|0,o={type:T.HalfFloatType,minFilter:T.LinearFilter,magFilter:T.LinearFilter};RT=new T.WebGLRenderTarget(w,h,o);RT.depthTexture=new T.DepthTexture(w,h,T.UnsignedIntType);mA.uniforms.dp.value=RT.depthTexture;AC=new T.WebGLRenderTarget(w,h,{...o,depthBuffer:false,type:T.FloatType});BL=new T.WebGLRenderTarget(W/2,H/2,o);bloom=new UnrealBloomPass(new T.Vector2(W/2,H/2),.5,.7,0);bloom.renderToScreen=false}
// kabut kena matahari: lajur terang miring yang dihitung pas sepanjang garis pandang sampai benda pertama. sb.w=0 berarti mati (episode 1)
export const mA=sm({c:{value:null},k:{value:1},dp:{value:null},ip:{value:new T.Matrix4()},mw:{value:new T.Matrix4()},cp:{value:V()},sd:{value:V(0,1,0)},sb:{value:new T.Vector4(5,0,38,0)},sc:{value:new T.Color(1,.84,.60)},hp:{value:V()},hd:{value:new T.Vector3(4,3,0)}},`varying vec2 u;uniform sampler2D c,dp;uniform float k;uniform mat4 ip,mw;uniform vec3 cp,sd,sc;uniform vec4 sb;uniform vec3 hp,hd;
 float f1(float a){return .30+.62*cos(a)-.10*cos(3.*a);}float F1(float a){return .30*a+.62*sin(a)-.0333*sin(3.*a);}
 void main(){vec3 a=min(texture2D(c,u).rgb,vec3(9.));if(sb.w>0.){float z=texture2D(dp,u).r;vec4 v=ip*vec4(u*2.-1.,z*2.-1.,1.);vec3 p=(mw*vec4(v.xyz/v.w,1.)).xyz-cp;if(z<.99999)a*=1.-hd.z*smoothstep(hd.x,hd.x*hd.y,distance(p+cp,hp));float L=length(p);p/=L;L=min(L,z<.99999?sb.z:12.);float w=6.28319/sb.x,y_=max(sd.y,.2),s=(sd.x+.35*sd.z)/y_,q0=(cp.x+.35*cp.z-cp.y*s)*w+sb.y,dq=(p.x+.35*p.z-p.y*s)*w*L,m=abs(dq)<.02?f1(q0):(F1(q0+dq)-F1(q0))/dq;
  float g=max(dot(p,sd),0.);a+=sc*sb.w*L*max(m,0.)*(.7+.8*g*g);}gl_FragColor=vec4(a*k,k);}`,{blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,transparent:true});
export const mB=sm({c:{value:null},th:{value:new T.Vector2(1.15,2.6)}},'varying vec2 u;uniform sampler2D c;uniform vec2 th;void main(){vec3 a=texture2D(c,u).rgb;float m=max(a.r,max(a.g,a.b));gl_FragColor=vec4(min(a,vec3(6.))*smoothstep(th.x,th.y,m),1.);}');
export const G={ex:{value:1},c:{value:null},b:{value:null},t:{value:0},sun:{value:new T.Vector3()},flare:{value:0},sat:{value:1.26},bl:{value:.55},nt:{value:0},px:{value:new T.Vector2()}};
const mC=sm(G,`varying vec2 u;uniform sampler2D c,b;uniform float ex,t,flare,sat,bl,nt;uniform vec3 sun;uniform vec2 px;
 float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+t*3.1)*43758.5453);}
 vec3 tm(vec3 x){ // filmic curve on a slightly desaturated mix, keeps highlights soft
  mat3 a=mat3(.856627,.137319,.11189,.0951212,.761242,.0767994,.0482516,.101439,.811302),k=mat3(1.1271,-.14132976,-.14132976,-.11060664,1.157823,-.11060664,-.0164935,-.0164935,1.251936);
  x=a*x;x=clamp(log2(max(x,1e-6)),-12.47393,4.026069);x=(x+12.47393)/16.5;vec3 q=x*x,w=q*q;x=15.5*w*q-40.14*w*x+31.96*w-6.868*q*x+.4298*q+.1191*x-.00232;return k*x;}
 // nt=1: warna dibiarkan bersih (Khronos PBR Neutral, sama kayak kit Ricks). nt=0: kurva film lama, episode 1
 vec3 tn(vec3 c){float x=min(c.r,min(c.g,c.b)),o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));if(p<.76)return c;float d=.24,q=1.-d*d/(p+d-.76);c*=q/p;float g=1.-1./(.15*(p-q)+1.);return mix(c,vec3(q),g);}
 vec3 oe(vec3 c){c=clamp(c,0.,1.);return mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c));}
 void main(){vec2 d=(u-.5);vec3 a=vec3(texture2D(c,u+d*.0007).r,texture2D(c,u).g,texture2D(c,u-d*.0007).b);
  vec3 sh=a*4.-texture2D(c,u+vec2(px.x,0)).rgb-texture2D(c,u-vec2(px.x,0)).rgb-texture2D(c,u+vec2(0,px.y)).rgb-texture2D(c,u-vec2(0,px.y)).rgb;a=max(a+sh*.16,0.);
  a+=texture2D(b,u).rgb*bl;float g=distance((u-sun.xy)*vec2(1.,1.777),vec2(0.));a+=vec3(1.,.82,.55)*flare*(exp(-g*2.6)*.30+exp(-g*9.)*.5);
  a*=ex*(1.-.62*dot(d,d));if(nt>.5)a=oe(tn(a));else{a=tm(a);a=pow(max(a,0.),vec3(1.20));}float l=dot(a,vec3(.2126,.7152,.0722));a=mix(vec3(l),a,sat);a+=(1.-nt)*(1.-l)*l*vec3(.018,.0,-.022)*2.*(l-.35);
  a+=(h(floor(u*vec2(1080.,1920.)))-.5)*.022*(1.-.5*l);gl_FragColor=vec4(clamp(a,0.,1.),1.);}`);
export const cv=document.createElement('canvas');cv.width=W;cv.height=H;export const g2=cv.getContext('2d');
const hal=(i,b)=>{let f=1,x=0;while(i>0){f/=b;x+=f*(i%b);i=Math.floor(i/b)}return x};
// one finished frame = N renders with a jittered lens, shutter, sun and sky light, averaged in linear light
export function frame(t,N,shot){r.setRenderTarget(AC);r.setClearColor(0,0);r.clear();const{scene,cam,sun,sky}=shot,sh=shot.shutter??.014;
 for(let i=0;i<N;i++){const jx=hal(i+1,2)-.5,jy=hal(i+1,3)-.5,tt=t+(((i*5)%N+.5)/N-.5)*sh;const C=shot.update(tt);furU.off.value=((i*3)%N+.5)/N;furU.t.value=tt;
  const a=i*2.39996,q=Math.sqrt((i+.5)/N);cam.fov=C.fov;cam.position.copy(C.pos);C.up?cam.up.copy(C.up):cam.up.set(C.roll||0,1,0);cam.lookAt(C.look);cam.updateMatrixWorld();
  const F=C.focus??cam.position.distanceTo(C.look),rt=V().setFromMatrixColumn(cam.matrixWorld,0),up=V().setFromMatrixColumn(cam.matrixWorld,1),fw=V().setFromMatrixColumn(cam.matrixWorld,2).negate(),fp=cam.position.clone().addScaledVector(fw,F);
  cam.position.addScaledVector(rt,Math.cos(a)*q*(C.ap||0)).addScaledVector(up,Math.sin(a)*q*(C.ap||0));cam.lookAt(fp);cam.setViewOffset(W,H,jx,jy,W,H);cam.updateProjectionMatrix();cam.updateMatrixWorld();
  if(sun){const s=shot.sunDir,S=shot.sunSoft??.03,b=V(s.z,0,-s.x).normalize(),c=V().crossVectors(s,b);const d=s.clone().addScaledVector(b,Math.cos(a)*q*S).addScaledVector(c,Math.sin(a)*q*S).normalize();sun.target.position.copy(C.sh||C.look);sun.position.copy(sun.target.position).addScaledVector(d,sun.userData.d)}
  if(sky){const z=Math.sqrt(1-(i+.5)/N*.9),R=Math.sqrt(1-z*z),a2=i*2.39996+.7;sky.target.position.copy(C.sh||C.look);sky.position.copy(sky.target.position).add(V(Math.cos(a2)*R,z,Math.sin(a2)*R).multiplyScalar(sky.userData.d))}
  r.setRenderTarget(RT);r.setClearColor(0,1);r.clear();r.render(scene,cam);mA.uniforms.c.value=RT.texture;if(shot.kabut){const q=mA.uniforms;q.ip.value.copy(cam.projectionMatrixInverse);q.mw.value.copy(cam.matrixWorld);q.cp.value.copy(cam.position);q.sd.value.copy(shot.sunDir);q.sb.value.w=shot.kabut;if(shot.redup){q.hp.value.copy(C.hero||C.sh||C.look);q.hd.value.copy(shot.redup)}}else mA.uniforms.sb.value.w=0;mA.uniforms.k.value=1/N;r.autoClear=false;pass(mA,AC);r.autoClear=true}
 mB.uniforms.c.value=AC.texture;pass(mB,BL);bloom.render(r,null,BL,0,false);G.c.value=AC.texture;G.b.value=BL.texture;G.t.value=t%7;G.px.value.set(1/(W*sc),1/(H*sc));cam.clearViewOffset();cam.updateProjectionMatrix();const p=shot.sunDir.clone().multiplyScalar(1e4).add(cam.position),q=p.clone().project(cam),vis=p.sub(cam.position).dot(V().setFromMatrixColumn(cam.matrixWorld,2))<0;G.sun.value.set(q.x*.5+.5,q.y*.5+.5,0);G.flare.value=vis?(shot.flare??.5):0;G.ex.value=shot.ex??1.4;pass(mC,null);g2.drawImage(r.domElement,0,0)}
export function light(scene,c,i,box,map,d=60){const l=new T.DirectionalLight(c,i);l.castShadow=true;l.shadow.mapSize.set(map,map);Object.assign(l.shadow.camera,{left:-box,right:box,top:box,bottom:-box,near:1,far:d*2.2});l.shadow.bias=-.0004;l.shadow.normalBias=.02*box/8;l.shadow.radius=2.2;l.userData.d=d;scene.add(l,l.target);return l}
export function envFrom(top,mid,gnd,sunDir,sunC,k=.6){const s=new T.Scene();s.add(new T.Mesh(new T.SphereGeometry(50,48,32),new T.ShaderMaterial({side:T.BackSide,uniforms:{a:{value:new T.Color(top)},b:{value:new T.Color(mid)},c:{value:new T.Color(gnd)},s:{value:sunDir},q:{value:new T.Color(sunC)}},vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 p;uniform vec3 a,b,c,s,q;void main(){vec3 d=normalize(p);vec3 x=d.y>0.?mix(b,a,pow(d.y,.55)):mix(b*.75,c,smoothstep(0.,.25,-d.y));x+=q*(pow(max(dot(d,s),0.),24.)*.7+pow(max(dot(d,s),0.),400.)*14.);gl_FragColor=vec4(x,1.);}'})));const g=new T.PMREMGenerator(r),e=g.fromScene(s,.02,.1,100).texture;return e}
export const loadTex=(u,srgb=true)=>new Promise(q=>new T.TextureLoader().load(u,t=>{if(srgb)t.colorSpace=T.SRGBColorSpace;q(t)}));
