// The fixed cast: rider in the teal jacket, red scooter, one white hen on the handlebar.
import * as T from 'three';
import {V,add,grp,std,tex,lerp,clamp,ss,normalOf,weave} from './base.js';
import {scooter,rider,chicken} from './actors.js';
export function host(p){
 const root=grp(p),bike=grp(root),sc=scooter(bike),man=grp(root),R=rider(man);R.visor(0);R.vis.rotation.x=-1.22;
 const bag=grp(bike,0,1.12,-.80);{const m=std({color:'#1f7f95',roughness:.8,normalMap:normalOf(weave([200,200,200],256,.35),1.4,6,6)});add(bag,new T.BoxGeometry(.56,.54,.50),m,0,.08,0);add(bag,new T.BoxGeometry(.58,.05,.52),std({color:'#f1e3c2',roughness:.7}),0,.28,0);add(bag,new T.BoxGeometry(.57,.05,.51),std({color:'#e8a33a',roughness:.7}),0,0,0)}
 const hen=chicken(sc.userData.hd);hen.g.scale.setScalar(.92);
 const mix=(a,b,k)=>a.clone().lerp(b,k);
 return{root,bike,sc,man,R,bag,hen,pose(o){const m=o.m||0,st=o.st||0;sc.userData.fork.rotation.y=st;
  man.position.copy(o.at||V()).multiplyScalar(m);man.position.y+=(o.hop||0);man.rotation.y=(o.yaw||0)*m;
  const bar=k=>{const q=V(k*.4,1.21,.34),C=Math.cos(st),n=Math.sin(st),z=q.z-.56;return V(q.x*C+z*n,q.y,.56-q.x*n+z*C)};
  R.tor.position.set(0,.84+(o.lift||0)+.03*m,-.24);R.tor.rotation.set(lerp(.08,.0,m)+(o.lean||0),o.twist||0,o.roll||0);R.neck.rotation.set(o.nod||0,o.turn||0,o.tilt||0);R.face(o.face||{});
  const ty=o.twist||0,up=(o.lift||0)+.03*m,sh=k=>V(k*.265*Math.cos(ty),1.31+up,-.20-k*.265*Math.sin(ty)),hl=mix(bar(1),o.hL||V(.36,.86,-.10),m),hr=mix(bar(-1),o.hR||V(-.36,.86,-.10),m);
  R.L.aL.set(sh(1),hl,mix(V(.20,-.16,-.06),o.eL||V(.10,-.02,-.12),m));R.L.aR.set(sh(-1),hr,mix(V(-.20,-.16,-.06),o.eR||V(-.10,-.02,-.12),m));R.hL.position.copy(hl);R.hR.position.copy(hr);
  R.hL.rotation.set(lerp(.35,(o.rL||[1.4,0,0])[0],m),lerp(-.5,(o.rL||[0,0,0])[1],m),lerp(0,(o.rL||[0,0,0])[2],m));R.hR.rotation.set(lerp(.35,(o.rR||[1.4,0,0])[0],m),lerp(.5,(o.rR||[0,0,0])[1],m),lerp(0,(o.rR||[0,0,0])[2],m));
  const fs=o.feet||[V(.17,.38,.27),V(-.17,.38,.27)],fL=mix(fs[0],V(.17,.02,-.08),m),fR=mix(fs[1],V(-.17,.02,-.16),m);
  R.L.lL.set(V(.15,.90+up,-.22),fL.clone().add(V(0,.09,-.02)),mix(V(.12,.24,.30),V(.03,0,.05),m));R.L.lR.set(V(-.15,.90+up,-.22),fR.clone().add(V(0,.09,-.02)),mix(V(-.10,.26,.26),V(-.03,0,.05),m));R.fL.position.copy(fL);R.fR.position.copy(fR);R.fL.rotation.set(o.toe||0,.25,0);R.fR.rotation.set(o.toe||0,-.25,0);
  const h=o.hen||{};hen.g.position.set(-.235,.105+(h.y||0),-.02);hen.g.rotation.set(0,h.yaw??-.25,h.roll||0);hen.body.rotation.x=h.nod||0;hen.wg.forEach((q,k)=>q.rotation.z=(k?1:-1)*(h.flap||.06));hen.legs.forEach((q,k)=>q.rotation.x=(h.leg||0)*(k?1:-1))}}}
