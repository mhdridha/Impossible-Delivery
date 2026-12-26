import * as T from 'three';
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)},V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
export const out=(a,b,x)=>1-Math.pow(1-clamp((x-a)/(b-a)),3);
export function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const h2=(x,y)=>{let n=Math.imul(x,374761393)+Math.imul(y,668265263)|0;n=Math.imul(n^n>>>13,1274126177);return((n^n>>>16)>>>0)/4294967296};
export function noise(x,y){const X=Math.floor(x),Y=Math.floor(y);x-=X;y-=Y;x=x*x*(3-2*x);y=y*y*(3-2*y);return lerp(lerp(h2(X,Y),h2(X+1,Y),x),lerp(h2(X,Y+1),h2(X+1,Y+1),x),y)}
export function fbm(x,y,o=5){let s=0,a=.5;for(let i=0;i<o;i++){s+=a*noise(x,y);x=x*2.03+17;y=y*2.03+9;a*=.5}return s}
// ---- textures ----
export function tex(w,h,draw,srgb=true,rx=1,ry=1){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d',{willReadFrequently:true});draw(g,w,h);const t=new T.CanvasTexture(c);if(srgb)t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);t.anisotropy=8;t.g=g;t.c=c;return t}
export function pix(g,w,h,f){const d=g.getImageData(0,0,w,h),a=d.data;for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=(y*w+x)*4,c=f(x,y,a[i],a[i+1],a[i+2]);a[i]=c[0];a[i+1]=c[1];a[i+2]=c[2];a[i+3]=255}g.putImageData(d,0,0)}
// height canvas -> tangent-space normal map
export function normalOf(t,k=2,rx=1,ry=1){const w=t.c.width,h=t.c.height,s=t.g.getImageData(0,0,w,h).data,H=(x,y)=>{const i=(((y+h)%h)*w+(x+w)%w)*4;return(s[i]+s[i+1]+s[i+2])/765};return tex(w,h,(g)=>pix(g,w,h,(x,y)=>{const dx=(H(x-1,y)-H(x+1,y))*k,dy=(H(x,y+1)-H(x,y-1))*k,l=1/Math.hypot(dx,dy,1);return[(dx*l*.5+.5)*255,(dy*l*.5+.5)*255,(l*.5+.5)*255]}),false,rx,ry)}
export function woodTex(w,h,base,planks,o={}){const R=rng(o.seed||5);return tex(w,h,(g)=>{const P=[...Array(planks)].map(()=>[R()*99,.82+R()*.3,R()]);pix(g,w,h,(x,y)=>{const v=o.vert?x/w:y/h,u=o.vert?y/h:x/w,i=Math.min(planks-1,Math.floor(v*planks)),f=v*planks-i,p=P[i];let n=fbm(u*5+p[0],v*planks*9+p[0]+fbm(u*3+p[0],v*6,3)*3,4),r=Math.sin((v*planks*7+n*5+p[0])*3)*.5+.5;let l=p[1]*(.66+.42*n+.13*r);const kx=(u*2.2+p[2])%1-.5,ky=(f-.5)*.55,kd=Math.hypot(kx*1.6,ky);if(kd<.06)l*=.45+kd*6;const e=Math.min(f,1-f);if(e<.035)l*=.25+e*18;return[base[0]*l,base[1]*l,base[2]*l*(.94+.1*n)]})
  if(o.nails){g.fillStyle='#2b2622';for(let i=0;i<planks;i++)for(const k of[.04,.96])for(const q of[.28,.72]){const a=(i+q)/planks;g.beginPath();g.arc(o.vert?a*w:k*w,o.vert?k*h:a*h,Math.max(2,w*.006),0,7);g.fill()}}if(o.draw)o.draw(g,w,h)})}
export function weave(base,n=256,k=.12){return tex(n,n,(g)=>pix(g,n,n,(x,y)=>{const a=(x>>1)%2^(y>>1)%2,l=1-k*a-k*.8*h2(x>>1,y)-.10*noise(x*.05,y*.05);return[base[0]*l,base[1]*l,base[2]*l]}))}
export const std=(o)=>new T.MeshStandardMaterial({roughness:.8,...o});
export function add(p,g,m,x=0,y=0,z=0,rx=0,ry=0,rz=0){const o=new T.Mesh(g,m);o.position.set(x,y,z);o.rotation.set(rx,ry,rz);o.castShadow=o.receiveShadow=true;p.add(o);return o}
export const grp=(p,x=0,y=0,z=0,ry=0)=>{const g=new T.Group();g.position.set(x,y,z);g.rotation.y=ry;p.add(g);return g};
// ---- sculpting: signed distance field -> smooth mesh (surface nets) ----
export const S={ell:(x,y,z,c,r)=>{const a=(x-c[0])/r[0],b=(y-c[1])/r[1],d=(z-c[2])/r[2],k=Math.hypot(a,b,d);return(k-1)*Math.min(r[0],r[1],r[2])},
 cap:(x,y,z,a,b,r,r2=r)=>{const px=x-a[0],py=y-a[1],pz=z-a[2],bx=b[0]-a[0],by=b[1]-a[1],bz=b[2]-a[2],t=clamp((px*bx+py*by+pz*bz)/(bx*bx+by*by+bz*bz));return Math.hypot(px-bx*t,py-by*t,pz-bz*t)-lerp(r,r2,t)},
 u:(a,b,k)=>{const h=clamp(.5+.5*(b-a)/k);return lerp(b,a,h)-k*h*(1-h)},sub:(a,b,k)=>{const h=clamp(.5-.5*(a+b)/k);return lerp(a,-b,h)+k*h*(1-h)}};
export function sculpt(f,lo,hi,n=72,col,len){const sz=[0,1,2].map(i=>hi[i]-lo[i]),st=Math.max(...sz)/n,N=sz.map(s=>Math.ceil(s/st)+2),F=new Float32Array(N[0]*N[1]*N[2]),I=(i,j,k)=>i+N[0]*(j+N[1]*k);
 for(let k=0;k<N[2];k++)for(let j=0;j<N[1];j++)for(let i=0;i<N[0];i++)F[I(i,j,k)]=f(lo[0]+i*st,lo[1]+j*st,lo[2]+k*st);
 const id=new Int32Array(F.length).fill(-1),P=[],X=[];
 for(let k=0;k<N[2]-1;k++)for(let j=0;j<N[1]-1;j++)for(let i=0;i<N[0]-1;i++){let c=0,sx=0,sy=0,sz=0;for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(const[p,q]of[[[0,a,b],[1,a,b]],[[a,0,b],[a,1,b]],[[a,b,0],[a,b,1]]]){const v=F[I(i+p[0],j+p[1],k+p[2])],w=F[I(i+q[0],j+q[1],k+q[2])];if((v<0)!==(w<0)){const t=v/(v-w);sx+=lerp(p[0],q[0],t);sy+=lerp(p[1],q[1],t);sz+=lerp(p[2],q[2],t);c++}}
  if(c){id[I(i,j,k)]=P.length/3;P.push(lo[0]+(i+sx/c)*st,lo[1]+(j+sy/c)*st,lo[2]+(k+sz/c)*st)}}
 const Q=(a,b,c,d,fl)=>fl?X.push(a,b,c,a,c,d):X.push(a,c,b,a,d,c);
 for(let k=1;k<N[2]-1;k++)for(let j=1;j<N[1]-1;j++)for(let i=1;i<N[0]-1;i++){const v=F[I(i,j,k)]<0;if(v!==(F[I(i+1,j,k)]<0))Q(id[I(i,j-1,k-1)],id[I(i,j,k-1)],id[I(i,j,k)],id[I(i,j-1,k)],v);if(v!==(F[I(i,j+1,k)]<0))Q(id[I(i-1,j,k-1)],id[I(i-1,j,k)],id[I(i,j,k)],id[I(i,j,k-1)],v);if(v!==(F[I(i,j,k+1)]<0))Q(id[I(i-1,j-1,k)],id[I(i,j-1,k)],id[I(i,j,k)],id[I(i-1,j,k)],v)}
 const g=new T.BufferGeometry(),nr=new Float32Array(P.length),e=st*.6;for(let i=0;i<P.length;i+=3){const x=P[i],y=P[i+1],z=P[i+2],a=f(x+e,y,z)-f(x-e,y,z),b=f(x,y+e,z)-f(x,y-e,z),c=f(x,y,z+e)-f(x,y,z-e),l=1/(Math.hypot(a,b,c)||1);nr[i]=a*l;nr[i+1]=b*l;nr[i+2]=c*l}
 g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(nr,3));g.setIndex(X);if(col){const C=new Float32Array(P.length),c=new T.Color();for(let i=0;i<P.length;i+=3){col(c,P[i],P[i+1],P[i+2]);C[i]=c.r;C[i+1]=c.g;C[i+2]=c.b}g.setAttribute('color',new T.BufferAttribute(C,3))}const LN=new Float32Array(P.length/3);for(let i=0;i<LN.length;i++)LN[i]=len?len(P[i*3],P[i*3+1],P[i*3+2]):1;g.setAttribute('fl',new T.BufferAttribute(LN,1));return g}
// ---- shell fur: a few shells per sub-frame, offset every sub-frame, so the average reads as dense hair ----
export const furU={off:{value:0},t:{value:0},wind:{value:new T.Vector3()}};
export function fur(p,geo,o){const n=o.n||9,ig=new T.InstancedBufferGeometry();ig.index=geo.index;for(const k in geo.attributes)ig.setAttribute(k,geo.attributes[k]);const a=new Float32Array(n);for(let i=0;i<n;i++)a[i]=i/n;ig.setAttribute('sh',new T.InstancedBufferAttribute(a,1));ig.instanceCount=n;
 const m=new T.MeshLambertMaterial({vertexColors:true,color:o.color||'#fff'});m.onBeforeCompile=s=>{Object.assign(s.uniforms,{uOff:furU.off,uT:furU.t,uW:furU.wind,uL:{value:o.len},uD:{value:o.den},uC:{value:new T.Vector3(...(o.comb||[0,-.5,-.6]))},uN:{value:1/n}});
  s.vertexShader='attribute float sh;attribute float fl;uniform float uOff,uL,uN,uT;uniform vec3 uC,uW;varying float vH;varying vec3 vP;\n'+s.vertexShader.replace('#include <begin_vertex>',`vH=sh+uOff*uN;vP=position;float fk=uL*fl;vec3 cb=uC-objectNormal*dot(uC,objectNormal);vec3 transformed=position+(objectNormal*(vH-.18*vH*vH)+cb*vH*vH*.85+uW*vH*vH*(.6+.4*sin(uT*9.+position.x*14.+position.y*9.)))*fk;`);
  s.fragmentShader=`uniform float uD;varying float vH;varying vec3 vP;
  float hh(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
  float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}
  `+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
   vec3 q=vP*uD;q+=vec3(sin(q.y*.83+q.z*.41)+.6*sin(q.z*1.7),sin(q.z*.77+q.x*.45)+.6*sin(q.x*1.6),sin(q.x*.71+q.y*.39)+.6*sin(q.y*1.8))*.62;q=mat3(.80,.36,-.48,-.48,.86,-.15,.36,.35,.86)*q;vec3 c=floor(q);float r=hh(c+3.7),cl=n3(vP*uD*.10);float L=(.42+.58*r)*(.62+.6*cl);vec3 d=fract(q)-.5-(vec3(hh(c+1.),hh(c+2.),hh(c+5.))-.5)*.85;
   if(vH>.02&&(vH>L||length(d)>.62*(1.-vH/L*.8)))discard;
   diffuseColor.rgb*=(.42+1.05*pow(vH,.7))*(.70+.60*hh(c+9.1));diffuseColor.rgb+=vec3(.16,.115,.06)*smoothstep(.5,1.,vH)*r;`)};
 const x=new T.Mesh(ig,m);x.frustumCulled=false;x.receiveShadow=true;p.add(x);const core=new T.Mesh(geo,new T.MeshLambertMaterial({color:'#2a1a10'}));core.castShadow=true;core.receiveShadow=true;p.add(core);return x}
