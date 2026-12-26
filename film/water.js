// Shared tools for the underwater half: bodies that hang in water, boxes that hands really hold, bubbles that stay where they were let go.
import * as T from 'three';import {V,lerp,clamp,ss} from '../base.js';import {Act,track,chase,IX} from './perf.js';import {bits,HOLES} from '../open/props.js';
export const OFF=11.70,TAU=6.28319;
export const cam=(K,wv=12)=>{const f=track(K,wv,1);return t=>{const c=f(t);return{pos:V(c[0],c[1],c[2]),look:V(c[3],c[4],c[5]),fov:c[6],roll:c[7]}}};
export const ch=(K,w=14,z=.55,kick)=>chase(K,w,z,{end:K[K.length-1][0]+7,kick});
// rows [t,x,y,z,ry,rx,rz] -> root [x,z,ry,y,rx,rz], breathing with the water
export const swim=(K,ph=0,a=1,w=8,z=.8)=>{const f=track(K.map(k=>[k[0],k[1],k[2],k[3],k[4]||0,k[5]||0,k[6]||0]),w,z);return t=>{const q=f(t);return[q[0]+.022*a*Math.sin(t*1.7+ph),q[2]+.018*a*Math.sin(t*1.3+ph*2),q[3]+.03*a*Math.sin(t*1.1+ph),q[1]+.040*a*Math.sin(t*2.2+ph),q[4]+.030*a*Math.sin(t*1.9+ph),q[5]+.040*a*Math.sin(t*1.5+ph*1.3)]}};
export const rootM=r=>new T.Matrix4().compose(V(r[0],r[3]||0,r[1]),new T.Quaternion().setFromEuler(new T.Euler(r[4]||0,r[2],r[5]||0,'YXZ')),V(1,1,1));
export const paddle=(a,ph=0,k=1,f=1.05)=>a.add({fL2:.11*k,fL4:.38*k,fL1:.03*k},t=>Math.sin(TAU*f*t+ph)).add({fR2:.11*k,fR4:.38*k,fR1:.03*k},t=>Math.sin(TAU*f*t+ph+Math.PI));
export const breathe=(a,ph=0,k=1)=>a.add({shrug:.12*k,hip1:-.006*k},t=>Math.sin(TAU*t/2.7+ph)).add({hip0:.012*k,roll:.014*k,tilt:-.016*k},t=>Math.sin(TAU*t/3.9+ph*1.7));
const q0=new T.Quaternion(),s0=V();
// carry a thing: T6(t) = [x,y,z,rx,ry,rz] in body space; H = grip points in the thing's own space
export const carry=(act,T6,H=[],w=[])=>{const mat=t=>{const q=T6(t),l=act.get(t,'lean'),tw=act.get(t,'twist');return new T.Matrix4().compose(V(q[0]+act.get(t,'hip0')+Math.sin(tw)*q[2]*.6,q[1]+act.get(t,'hip1')-act.o.hy,q[2]+act.get(t,'hip2')+Math.sin(l)*.42),new T.Quaternion().setFromEuler(new T.Euler(q[3]+l*.45,q[4]+tw*.6,q[5]+act.get(t,'roll')*.5)),V(1,1,1))},world=t=>mat(t).premultiply(rootM(act.o.at(t)));
 H.forEach((p,i)=>{if(p)act.pin(i,t=>{const k=w[i]?w[i](t):1,u=typeof p==='function'?p(t):p;return k>0?{p:V(...u).applyMatrix4(world(t)),w:k}:null})});
 return{mat,world,put(o,t){o.visible=true;world(t).decompose(o.position,q0,s0);o.quaternion.copy(q0)}}};
export const T6=(K,w=13,z=.62)=>track(K,w,z);
export const place=(o,m)=>{o.visible=true;m.decompose(o.position,q0,s0);o.quaternion.copy(q0)};
export const blendM=(a,b,k)=>{const p=V(),q=new T.Quaternion(),s=V(),p2=V(),q2=new T.Quaternion(),s2=V();a.decompose(p,q,s);b.decompose(p2,q2,s2);return new T.Matrix4().compose(p.lerp(p2,k),q.slerp(q2,k),V(1,1,1))};
// bubbles: each one is released at a point in the past and rises from there
export const stream=(B,rnd,t,o)=>{const n=o.n||60,L=o.life||1.3,up=o.up||.9;B.set(i=>{if(i>=n)return null;const r=rnd[i],P=L*(.7+.6*rnd[i+100]),ag=((t+r*P*7)%P+P)%P,te=t-ag;if(o.on&&!o.on(te))return null;const p=o.at(i,te);if(!p)return null;const sz=(o.sz||.030)*(.25+rnd[i+200]*rnd[i+200])*Math.min(1,ag*9)*(ag>P-.10?Math.max(0,(P-ag)/.10):1);const y=up*(ag*.45+.42*ag*ag),wv=.035*Math.min(1,ag*2);return[p.x+wv*Math.sin(ag*8+i)+(o.dx||0)*ag*(rnd[i+30]-.5),p.y+y,p.z+wv*Math.cos(ag*7+i*2)+(o.dz||.12)*ag,sz*(1+.25*ag)]})};
export const holeAt=(world,k=[0,1,2,3,4,5])=>(i,te)=>{const H=HOLES[k[i%k.length]];return V(H[0],H[1],.07).applyMatrix4(world(te))};
// hen: standing on a helmet, or swimming a path; both blended
export const domeTop=c=>V(0,.862,.02).applyMatrix4(c.neck.matrixWorld);
export const plankton=(B,rnd,t,v=.9)=>B.set(i=>[(rnd[i]-.5)*8,((rnd[i+150]*7+v*t*(.7+.6*rnd[i+60]))%7+7)%7-1.6,1.4-rnd[i+300]*6,.006+.018*rnd[i+20]*rnd[i+20]]);
export {T,V,lerp,clamp,ss,Act,track,chase,IX,bits,HOLES};
export const go=(a,t)=>a.apply(t,a.o.at(t));
