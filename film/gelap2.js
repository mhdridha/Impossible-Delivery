// two more boxes go down: the five thousand dollar one, then a bank vault (a whale swims past at the wrong moment)
import * as T from 'three';import {V,add,grp,std,lerp,clamp,ss} from '../base.js';import {cam,ch,TAU,stream,holeAt} from './water.js';import {bigBox,vault,disc,whale} from './barang.js';import {props,people} from './rupa.js';
const FEET=()=>[[.16,.0,.10,.25,.3],[-.15,.02,-.05,-.25,.4]];
export default async x=>{const{s,shot,key,sky,rim,c,ang,dl,fx,shock,sk,rnd}=x,S={},K=globalThis.KT,P=Object.fromEntries(PETA.seg.map(q=>[q.n,q]));
 const b2=bigBox(s),v=vault(s),d=disc(s),w=whale(s);props([b2.g,v,d]);props([w],{k:[.8,.0035,.25,0],rmin:.6});for(const o of[b2.g,v,d,w])o.visible=false;
 const fl=new T.PointLight('#ffe9c4',0,9,1.3);s.add(fl);
 const deep=(k=1)=>{sk.a.value.setRGB(.014,.085,.12);sk.b.value.setRGB(.006,.030,.050);sk.c.value.setRGB(.001,.004,.010);key.intensity=2.3*k;s.environmentIntensity=.95};
 const seg=(n,f)=>S[n]={scene:s,cam:shot.cam,sun:key,sky,sunDir:shot.sunDir,flare:0,ex:1.45,shutter:.014,sunSoft:.03,update(t){c.reset();c.lamp.visible=true;ang.visible=false;fx.children.forEach(q=>q.visible=false);dl.forEach(l=>l.intensity=l.userData.i);S[n].ex=1.45;b2.g.visible=v.visible=d.visible=w.visible=false;fl.intensity=0;c.tb.g.visible=false;deep();x.hidup(17.2+t-P.m1.a);return{ap:.011,sh:V(0,1.3,0),...f(t)}}};
 const AP={hip:[0,.84,0],feet:FEET(),knee:[[.25,.1,1],[-.2,.1,1]]},RP={hip:[0,.96,0],feet:FEET()},GR={grip:['grip','grip'],palm:[[-1,0,.2],[1,0,.2]]};
 const ring=(p,u)=>{if(u>0&&u<.6){shock.visible=true;shock.position.copy(p);shock.rotation.set(.1,.15,0);shock.children.forEach((m,i)=>{const q=Math.max(0,u-.05*i),k=.3+3.6*(1-Math.exp(-5.5*q));m.scale.set(k,k,.8);m.material.uniforms.k.value=1.2*(1-ss(.16,.55,u))})}};
 const boom=(p,u,n=110,k=1)=>c.cloud(i=>{if(u<0||u>1.5)return null;const a=rnd[i]*TAU,z=Math.acos(2*rnd[i+60]-1),r=(.25+1.5*rnd[i+120])*k*(1-Math.exp(-7*u)),q=(.014+.055*rnd[i+200]**2)*Math.min(1,u*30)*(1-ss(.9,1.5,u));return q<.001?null:[p.x+Math.sin(z)*Math.cos(a)*r,p.y+Math.cos(z)*r+(.35+.7*rnd[i+33])*u,p.z+Math.sin(z)*Math.sin(a)*r*.7,q]},n);
 const abang=(t,x0,y0,z0,ry,p={})=>{c.at(c.A,x0,y0+.03*Math.sin(t*2.1),z0,ry,{...AP,...GR,face:'bored',fx:{gx:.6,lid:.5},hands:[[.30,1.16,.38],[-.30,1.16,.38]],turn:.25,...p});c.wear(c.A,c.bx,[0,1.14,.46],[-.08,.0,-.05+.04*Math.sin(t*1.7)]);c.leak(c.bx,60,1.5);c.at(c.hf,x0,y0+2.36+.03*Math.sin(t*2.1),z0,.35,null);c.hf.pose({wide:p.hw??.1,lid:p.hl??.6,turn:.35,flap:.15})};
 // ---- "BANG!" the dear one ----
 {const T0=P.m1.a,BG=K('bang',2)-T0,k=ch([[-.2,.10],[BG-.12,.20],[BG,1]],58,.55),C=cam([[-.2,-.30,1.25,4.3,.05,1.75,0,53,-.06],[BG-.10,-.12,1.45,3.15,.10,1.72,.1,49,-.02],[BG+.10,.02,1.55,3.05,.10,1.72,.1,51,.05],[1.6,.16,1.62,2.75,.10,1.74,.1,49,.03]],13);
 seg('m1',tg=>{const t=tg-T0,u=t-BG,q=C(t),y=.95*Math.exp(-t*1.3)-.10*t,hit=u>0;q.pos.y+=y*.55;q.look.y+=y*.8;
  c.at(c.R,.34,.42+y,hit?-.30*(1-Math.exp(-6*u)):0,-.12,hit?{...RP,face:u<.42?'shock':'huh',fx:u<.42?{}:{lid:.0,brow:.9,sad:.8,gy:.3},lean:-.26*Math.exp(-u*3),hands:[[.42,1.34,.50],[-.42,1.34,.50]],grip:['open','open'],palm:[[-1,0,.4],[1,0,.4]],shrug:1,feet:[[.24,.24*Math.exp(-u*2),.32,.3,-.4],[-.22,.16*Math.exp(-u*2),.28,-.2,-.3]]}:{...RP,...GR,face:'smirk',fx:{lid:.4,brow:.6,gx:-.2},hands:[[.44,1.26,.40],[-.44,1.26,.40]],lean:-.06,tilt:.06*Math.sin(t*5)});
  c.wear(c.R,b2.g,[0,1.22-(hit?.02:0),.52],[-.10-(hit?.35*(1-Math.exp(-5*u)):0),.06,.04+(hit?.9*(1-Math.exp(-3*u)):0)]);b2.g.scale.setScalar(1.42);b2.set(clamp(k(t),0,1.06));b2.g.visible=true;
  abang(t,-.86,.46+y,-.35,.42,hit&&u<.5?{fx:{gx:.7,lid:.30},face:'smirk',hw:1,hl:0}:{});b2.g.updateWorldMatrix(true,false);const p=V().setFromMatrixPosition(b2.g.matrixWorld);ring(p,u);boom(p,u);if(u>0&&u<.5){const e=Math.exp(-u*9);q.pos.add(V(.055*e*Math.sin(u*95),.06*e*Math.sin(u*120+1),0));q.roll+=.045*e*Math.sin(u*85);S.m1.ex=1.45*(1+.9*Math.exp(-u*26))}
  return{...q,focus:q.pos.distanceTo(V(.2,1.7+y,.3)),sh:V(0,1.3+y,0)}})}
 // ---- "BANG!" the vault. The whale is the wiper: whole on one side, flat on the other ----
 {const T0=P.m2.a,BG=K('bang',3)-T0,W0=BG-.34,W1=BG+.34,C=cam([[-.2,.50,.95,5.6,.0,1.9,0,54,.07],[BG-.1,.22,1.15,4.9,.0,1.75,0,53,.02],[BG+.5,.0,1.35,4.2,.05,1.72,0,51,-.05],[2.2,-.14,1.5,3.75,.05,1.70,0,50,-.03]],10);
 seg('m2',tg=>{const t=tg-T0,u=t-BG,q=C(t),y=1.5*Math.exp(-t*1.5)-.25*t+.2,flat=u>-.02;q.pos.y+=y*.35;q.look.y+=y*.6;
  if(!flat){v.visible=true;v.position.set(.12,.98+y,0);v.rotation.set(.04*Math.sin(t*3),-.22,.05*Math.sin(t*2.3));c.at(c.R,.12,1.62+y,-.05,-.10,{...RP,face:'grin',fx:{lid:.3,brow:.8},hands:[[.42,1.62,.05],[-.30,1.02,.12]],grip:['fist','fist'],feet:[[.2,0,.08,.3],[-.2,0,-.05,-.3]],lean:-.08})}
  else{d.visible=true;const e=1-Math.exp(-4*u);d.position.set(.12,1.20+y+.05*Math.sin(t*3),.35);d.rotation.set(1.18+.10*Math.sin(t*2.2),.0,.25*e+.10*Math.sin(t*1.8));d.scale.setScalar(.92);c.at(c.R,.16,1.05+y+.12*Math.exp(-u*3),-.55,-.10,{...RP,face:u<.75?'shock':'huh',fx:u<.75?{}:{lid:0,brow:.9,sad:.9,gy:.4},hands:[[.50,1.42,.35],[-.50,1.42,.35]],grip:['open','open'],palm:[[0,0,1],[0,0,1]],shrug:1,feet:[[.24,.18,.20,.3,-.3],[-.24,.12,.16,-.2,-.3]]})}
  abang(t,-1.02,.50+y,.10,.45,flat&&u<.7?{face:'smirk',fx:{gx:.7,lid:.3},hw:1,hl:0}:{});
  w.visible=t>W0-.25&&t<W1+.35;const m=(t-W0)/(W1-W0);w.position.set(lerp(3.4,-3.6,m)+0,1.35+y+.10*Math.sin(t*4),2.15);w.rotation.set(0,-Math.PI/2,.05+.10*Math.sin(t*9),'YXZ');w.scale.setScalar(.92);
  const p=V(.12,1.2+y,.3);ring(p,u-.10);boom(p,u-.02,120,1.5);fl.position.set(q.pos.x-1.2,q.pos.y+1.6,4.4);fl.intensity=5;if(u>0&&u<.7){const e=Math.exp(-u*6);q.pos.add(V(.08*e*Math.sin(u*80),.09*e*Math.sin(u*100+1),0));q.roll+=.06*e*Math.sin(u*70);S.m2.ex=1.45*(1+.5*Math.exp(-u*14))}
  return{...q,focus:q.pos.distanceTo(V(.1,1.5+y,.2)),sh:V(0,1.3+y,0)}})}
 S.bersih=()=>{b2.g.visible=v.visible=d.visible=w.visible=false;fl.intensity=0};   // the older scenes share this sea and must not see these
 return S};
