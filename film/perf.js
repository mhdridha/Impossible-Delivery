// Acting engine. A performance is a list of intentions (keys); every joint chases its intention on its own spring,
// so weight, drag and overshoot come out of the maths and nothing wobbles by itself.
import * as T from 'three';import {V,lerp,clamp,ss} from '../base.js';import {FACE} from '../open/rig.js';
const HT={open:[.10,.05,.10,.0],relax:[.55,.65,.70,.3],fist:[1.55,1.6,1.6,1.1],point:[.02,1.6,1.6,1.0],grip:[1.15,1.2,1.2,.8],pinch:[.95,.6,.3,.7],cup:[.35,.35,.40,.15]};
const FK=['lid','brow','ang','sad','squeeze','wide','mw','open','curve','jaw','teeth','tongue','skew','gx','gy','uneven'],F0={lid:.35,brow:0,ang:0,sad:0,squeeze:0,wide:0,mw:.06,open:0,curve:0,jaw:0,teeth:1,tongue:0,skew:0,gx:0,gy:0,uneven:0};
const V3=['hip','hL','hR','aL','aR','oL','oR','kL','kR'],S1=['lean','twist','roll','sq','shrug','nod','turn','tilt'],G4=['gL','gR'],F5=['fL','fR'];
export const CH=[...V3.flatMap(k=>[0,1,2].map(i=>k+i)),...S1,...G4.flatMap(k=>[0,1,2,3].map(i=>k+i)),...F5.flatMap(k=>[0,1,2,3,4].map(i=>k+i)),...FK],IX=Object.fromEntries(CH.map((c,i)=>[c,i]));
const spring=c=>{if(/^hip/.test(c))return[17,.62,0];if(/^(lean|twist|roll)$/.test(c))return[13,.55,.015];if(/^(sq)$/.test(c))return[22,.40,0];if(c==='shrug')return[16,.6,.02];if(/^(nod|turn|tilt)$/.test(c))return[15,.58,.045];if(/^h[LR]/.test(c))return[19,.60,.030];if(/^a[LR]|^o[LR]|^k[LR]/.test(c))return[14,.9,.02];if(/^g[LR]/.test(c))return[26,.8,.05];if(/^f[LR]/.test(c))return null;if(/^g[xy]$/.test(c))return[55,1,0];if(/^(lid|wide)$/.test(c))return[42,.9,0];if(/^(open|jaw|mw|curve)$/.test(c))return[40,.72,.01];return[28,.7,.01]};
const SP=CH.map(spring);const ez=u=>u*u*(3-2*u),eo=u=>1-Math.pow(1-u,2.4);
const put=(v,p)=>{const s=(k,a)=>{if(a)for(let i=0;i<a.length;i++)if(a[i]!=null)v[IX[k+i]]=a[i]};s('hip',p.hip);s('hL',p.hands?.[0]);s('hR',p.hands?.[1]);s('aL',p.palm?.[0]);s('aR',p.palm?.[1]);s('oL',p.pole?.[0]);s('oR',p.pole?.[1]);s('kL',p.knee?.[0]);s('kR',p.knee?.[1]);for(const k of S1)if(p[k]!=null)v[IX[k]]=p[k];for(const[i,k]of[[0,'gL'],[1,'gR']]){const g=p.grip?.[i];if(g)s(k,typeof g==='string'?HT[g]:g)}s('fL',p.feet?.[0]);s('fR',p.feet?.[1]);if(p.face){const f={...F0,...FACE[p.face]};for(const k of FK)if(k!=='gx'&&k!=='gy')v[IX[k]]=f[k]??0}if(p.fx)for(const k in p.fx)v[IX[k]]=p.fx[k]};
const H=1/240;
export class Act{
 // c: character, o: {base pose, sh:[x,y], hipY}, keys: [[t, dur, pose, 'out'?], ...]
 constructor(c,t0,t1,base,keys,o={}){this.c=c;this.t0=t0-.02;const n=this.n=Math.ceil((t1-t0+.3)/H),K=CH.length,A=this.A=new Float32Array(n*K),d0=o.sx||.3,cur=new Float32Array(K);
  put(cur,{hip:[0,o.hy,0],hands:[[d0+.08,o.hy+.02,.06],[-d0-.08,o.hy+.02,.06]],palm:[[-.9,.15,-.25],[.9,.15,-.25]],pole:[[.55,-.35,-.75],[-.55,-.35,-.75]],knee:[[.28,.05,1],[-.28,.05,1]],lean:0,twist:0,roll:0,sq:0,shrug:0,nod:0,turn:0,tilt:0,grip:['relax','relax'],feet:[[o.fw||.12,0,0,.24,0],[-(o.fw||.12),0,0,-.24,0]],face:'calm'});put(cur,base);
  const fr=cur.slice(),to=cur.slice(),s0=new Float32Array(K).fill(-9),sd=new Float32Array(K).fill(.1),kind=new Uint8Array(K),x=cur.slice(),v=new Float32Array(K),hist=[];let ki=0;keys=[...keys].sort((a,b)=>a[0]-b[0]);const nx=new Float32Array(K);const look=o.look,Fr=o.force;const gm=new T.Matrix4();
  for(let i=0;i<n;i++){const t=this.t0+i*H;while(ki<keys.length&&keys[ki][0]<=t){const[kt,d,p,e]=keys[ki++];nx.set(to);put(nx,p);for(let c=0;c<K;c++)if(nx[c]!==to[c]){fr[c]=cur[c];to[c]=nx[c];s0[c]=kt;sd[c]=Math.max(.001,d);kind[c]=e==='out'?1:e==='lin'?2:0}}
   for(let c=0;c<K;c++){const u=clamp((t-s0[c])/sd[c]);cur[c]=s0[c]<-8?to[c]:lerp(fr[c],to[c],kind[c]===1?eo(u):kind[c]===2?u:ez(u))}
   // feet: any real step gets an arc, planted feet never slide
   const tg=cur.slice();for(const k of F5){const a=IX[k+0],b=IX[k+2],u=clamp((t-s0[a])/sd[a]),dist=Math.hypot(to[a]-fr[a],to[b]-fr[b]);if(dist>.03&&u>0&&u<1&&!o.noArc)tg[IX[k+1]]+=Math.sin(Math.PI*u)*Math.min(.16,.05+dist*.35)}
   if(look){const L=look(t);if(L&&L.w>0){const r=typeof o.at==="function"?o.at(t):o.at,dx=L.p.x-r[0],dz=L.p.z-r[1],a=Math.atan2(dx,dz)-r[2],yw=clamp(((a+9.42478)%6.28319)-3.14159,-1.25,1.25),dy=L.p.y-(r[3]||0)-(o.eye||1.6),pt=-Math.atan2(dy,Math.hypot(dx,dz));const wt=yw-x[IX.twist]*.9,wn=clamp(pt,-.75,.75)-x[IX.lean]*.4;tg[IX.turn]=lerp(tg[IX.turn],clamp(wt*.85,-1.1,1.1),L.w);tg[IX.nod]=lerp(tg[IX.nod],wn*.85,L.w);tg[IX.gx]=lerp(tg[IX.gx],clamp((wt-x[IX.turn])*1.5,-.9,.9),L.w);tg[IX.gy]=lerp(tg[IX.gy],clamp((wn-x[IX.nod])*1.5,-.8,.8),L.w)}}
   if(Fr)Fr(t,(k,a)=>{tg[IX[k]]+=a});hist.push(tg);
   for(let c=0;c<K;c++){const s=SP[c];if(!s){x[c]=tg[c]}else{const q=hist[Math.max(0,i-Math.round(s[2]/H))][c],w=s[0]*(o.k||1);if(i===0)x[c]=q;v[c]+=(w*w*(q-x[c])-2*s[1]*w*v[c])*H;x[c]+=v[c]*H}A[i*K+c]=x[c]}}
  this.K=K;this.o=o;this.pins=[];this.adds=[]}
 val(t,c){const f=clamp((t-this.t0)/H,0,this.n-1.001),i=Math.floor(f),u=f-i,K=this.K;return lerp(this.A[i*K+c],this.A[(i+1)*K+c],u)}
 get(t,k){return this.val(t,IX[k])}
 // laughter: every "ha" on the recording kicks the ribs once
 pulses(L,k={}){const D={shrug:.75,hip1:-.026,lean:-.055,nod:-.075,open:.30,jaw:.18,...k};this.adds.push([D,t=>{let s=0;for(const[a,g]of L){const u=(t-a+.03)/.055;if(u>0&&u<9)s+=g*u*Math.exp(1-u)}return s}]);return this}
 add(D,f){this.adds.push([D,f]);return this}
 blink(...L){this.bl=(this.bl||[]).concat(L);return this}
 pose(t){const K=this.K,v=new Float32Array(K),tf=Math.round(t*30)/30,f0=IX.lid;for(let c=0;c<K;c++)v[c]=this.val(c>=f0?tf:t,c);for(const[D,f]of this.adds){const a=f(t),b=f(tf);for(const k in D)v[IX[k]]+=D[k]*(IX[k]>=f0?b:a)}if(this.bl)for(const b of this.bl){const u=(tf-b)/.045;if(u>-1&&u<2.4)v[IX.lid]=Math.max(v[IX.lid],u<0?1+u:u<.8?1:1-(u-.8)/1.6)}
  const g=(k,n)=>[...Array(n)].map((_,i)=>v[IX[k+i]]),fx={};for(const k of FK)fx[k]=Math.round(v[IX[k]]*400)/400;fx.open=Math.max(0,fx.open);fx.jaw=clamp(fx.jaw,0,1.25);
  const s={hip:g('hip',3),hands:[g('hL',3),g('hR',3)],palm:[g('aL',3),g('aR',3)],pole:[g('oL',3),g('oR',3)],knee:[g('kL',3),g('kR',3)],grip:[g('gL',4),g('gR',4)],feet:[g('fL',5),g('fR',5)],face:{},fx};for(const k of S1)s[k]=v[IX[k]];return s}
 // root: [x,z,ry,y,rx,rz] or a function of time
 apply(t,root){const r=root||this.o.at,g=this.c.g;g.visible=true;g.position.set(r[0],r[3]||0,r[1]);g.rotation.set(r[4]||0,r[2],r[5]||0,'YXZ');g.updateMatrixWorld(true);const s=this.pose(t);const inv=g.matrixWorld.clone().invert();for(const[i,f]of this.pins){const p=f(t);if(p){const q=p.p.clone().applyMatrix4(inv);const w=p.w??1;s.hands[i]=[lerp(s.hands[i][0],q.x,w),lerp(s.hands[i][1],q.y,w),lerp(s.hands[i][2],q.z,w)]}}this.c.pose(s);return s}
 pin(i,f){this.pins.push([i,f]);return this}}
// ---- helpers for things that are not people ----
export const track=(K,w=10,z=1,D=14)=>{const n=K[0].length-1,h=H,t0=K[0][0]-.4,N=Math.ceil((K[K.length-1][0]+1-t0)/h),A=[...Array(n)].map(()=>new Float32Array(N));for(let j=0;j<n;j++){const X=K.map(k=>k[0]),Y=K.map(k=>k[j+1]),m=X.length,M=X.map((_,i)=>i===0||i===m-1?0:(()=>{const a=(Y[i]-Y[i-1])/(X[i]-X[i-1]),b=(Y[i+1]-Y[i])/(X[i+1]-X[i]);return a*b<=0?0:2*a*b/(a+b)})());let x=Y[0],v=0;const f=t=>{if(t<=X[0])return Y[0];if(t>=X[m-1])return Y[m-1];let i=0;while(t>X[i+1])i++;const e=X[i+1]-X[i],u=(t-X[i])/e,a=u*u,b=a*u;return(2*b-3*a+1)*Y[i]+(b-2*a+u)*e*M[i]+(-2*b+3*a)*Y[i+1]+(b-a)*e*M[i+1]};for(let i=0;i<N;i++){A[j][i]=x;const q=f(t0+i*h+2*z/w);v+=(w*w*(q-x)-2*z*w*v)*h;x+=v*h}}return t=>{const f=clamp((t-t0)/h,0,N-1.001),i=Math.floor(f);return A.map(a=>lerp(a[i],a[i+1],f-i))}};
// a value chasing scheduled targets: [[time, target], ...]
export const chase=(K,w,z,o={})=>{const t0=K[0][0],N=Math.ceil(((o.end||14)-t0)/H),A=new Float32Array(N);let x=o.x0??K[0][1],v=o.v0||0,k=0,ki=0;for(let i=0;i<N;i++){const t=t0+i*H;while(k+1<K.length&&K[k+1][0]<=t)k++;if(o.kick)while(ki<o.kick.length&&o.kick[ki][0]<=t)v+=o.kick[ki++][1];A[i]=x;v+=(w*w*(K[k][1]-x)-2*z*w*v)*H;x+=v*H}return t=>{const f=clamp((t-t0)/H,0,N-1.001),i=Math.floor(f);return lerp(A[i],A[i+1],f-i)}};
