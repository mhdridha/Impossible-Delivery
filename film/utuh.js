// the whole film on one clock. Scenes from the first cut keep their own old time; peta.json says which old moment belongs to each new one.
import {SUN} from '../open/cast.js';import {dockLook,darkLook} from './rupa.js';
globalThis.BROW=-1;globalThis.NYATA=1;const PT=globalThis.PETA=await(await fetch('../film/peta.json')).json();
const g=(new URLSearchParams(location.search).get('g')||'hook').split(','),GR={hook:'abcdef'.split(''),mata:['x','y'],gelap:['B','m1','m2','Q','C','E','F','G'],kelas:['D'],dok:['n1','n2','n3','n4','n5','n6']};
export const SEG=PT.seg.filter(q=>g.some(k=>GR[k]?.includes(q.n))).map(q=>[q.n,q.a,q.b]);
// word k of a kind, in film time
globalThis.KT=(w,k=1)=>PT.kata.filter(q=>q[2]===w)[k-1][0];
const J=Object.fromEntries(PT.seg.map(q=>[q.n,q])),map=q=>t=>{const x=(t-q.t0)*30,i=Math.max(0,Math.min(q.m.length-2,Math.floor(x)));return q.m[i]+(q.m[i+1]-q.m[i])*(x-i)};
export default async()=>{const O={},put=(n,src,f)=>{const k=O[n]=Object.create(src);k.update=t=>src.update(f?f(t):t);return k};
 if(g.includes('hook')){SUN.set(-.84,.40,.30).normalize();globalThis.RUPA=dockLook;const S=await(await import('./hook.js')).default();for(const n of GR.hook)put(n,S[n],map(J[n]));(await import('./tiga.js')).boss(O)}
 if(g.includes('mata')){const S=await(await import('./tes.js')).default();for(const n of['x','y'])O[n]=S[n]}
 if(g.includes('gelap')){const S={};await(await import('../open/ep.js')).default({dark:async x=>{darkLook(x);Object.assign(S,await(await import('./rest_dark.js')).default(x));Object.assign(S,await(await import('./gelap2.js')).default(x));S.enam=(await import('./enam.js')).default(x,S);S.board=(await import('./tiga.js')).board(x,S,J.Q)}});const BS=(n,m)=>{const f=map(J[n]);put(n,S[m],t=>{S.bersih();return f(t)})};for(const n of['B','C','E','F','G'])BS(n,n);BS('Q','B');{const q=O.Q,f=q.update;q.update=t=>{const r=f(t),k=Math.min(1,Math.max(0,(t-J.Q.a-.15)/.45));q.ex=S.B.ex*(1-.34*k*k*(3-2*k));return r}}S.B.update(J.B.m[30]);{const q=O.Q,f=q.update,m=map(J.Q);q.update=t=>S.board(t,f(t),m(t)-11.70,q)}{const q=O.B,f=q.update;q.portal=1;q.next='n1';q.pupil={on:0};q.update=t=>S.enam(t,f(t),q,J.B)}O.m1=S.m1;O.m2=S.m2}
 if(g.includes('kelas')){SUN.set(-.84,.40,.30).normalize();globalThis.RUPA=dockLook;const S={};await(await import('../open/ep.js')).default({dock:async x=>Object.assign(S,await(await import('./rest_dock.js')).default(x))});put('D',S.D,map(J.D))}
 if(g.includes('dok')){SUN.set(-.84,.40,.30).normalize();globalThis.RUPA=dockLook;Object.assign(O,await(await import('./dok.js')).default())}
 return O};
