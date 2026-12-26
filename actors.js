import * as T from 'three';
import {RoundedBoxGeometry as RB} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {V,add,grp,mat,nid,canvas,lathe,Limb,lerp,clamp,ss,rnd} from './lib.js';
import {humanHead} from './human.js';
const INK='#1b120e';
// ---------- faces: drawn in 2D, projected on a 3D head ----------
function headGeo(r){const g=new T.SphereGeometry(r,40,28);g.scale(1,1.1,.96);const p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,.5+p.getX(i)/(2.1*r),.5+p.getY(i)/(2.3*r));return g}
export function drawFace(t,s,o){const g=t.g,W=t.w,H=t.h;g.fillStyle=o.skin;g.fillRect(0,0,W,H);
  g.fillStyle=o.blush;g.globalAlpha=.5;for(const k of[-1,1]){g.beginPath();g.ellipse(W/2+k*150,H*.60,42,26,0,0,7);g.fill()}g.globalAlpha=1;
  g.lineCap=g.lineJoin='round';const ey=H*.475,ex=74;
  for(const k of[-1,1]){const x=W/2+k*ex,rx=46,ry=54;g.save();g.beginPath();g.ellipse(x,ey,rx,ry,0,0,7);g.fillStyle='#fffaf0';g.fill();g.clip();
    g.fillStyle=INK;g.beginPath();g.arc(x+s.gx*20,ey+6+s.gy*18,lerp(20,12,s.wide),0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+s.gx*20-6,ey+s.gy*18,5,0,7);g.fill();
    const lid=ey-ry-6+(2*ry+12)*s.lid;g.fillStyle=o.lid;g.fillRect(x-70,ey-90,140,lid-ey+90);g.strokeStyle=INK;g.lineWidth=9;g.beginPath();g.moveTo(x-60,lid);g.lineTo(x+60,lid);g.stroke();g.restore();
    g.strokeStyle=INK;g.lineWidth=8;g.beginPath();g.ellipse(x,ey,rx,ry,0,0,7);g.stroke();
    g.strokeStyle=o.brow;g.lineWidth=20;g.beginPath();const by=ey-74-s.brow*26;g.moveTo(x-k*36,by+s.tilt*k*0+(s.sad?-10:6));g.quadraticCurveTo(x,by-12,x+k*40,by+(s.sad?12:-2));g.stroke()}
  const my=H*.735;
  if(o.stache){g.strokeStyle=o.brow;g.lineWidth=12;g.beginPath();g.moveTo(W/2-62,my-24);g.quadraticCurveTo(W/2-26,my-46,W/2,my-34);g.quadraticCurveTo(W/2+26,my-46,W/2+62,my-24);g.stroke()}
  g.strokeStyle=INK;g.lineWidth=9;if(s.mouth>.06){g.beginPath();g.ellipse(W/2,my+12,lerp(34,26,s.mouth),4+30*s.mouth,0,0,7);g.fillStyle='#5a1712';g.fill();g.save();g.clip();g.fillStyle='#d8615a';g.beginPath();g.ellipse(W/2,my+16+28*s.mouth,24,14,0,0,7);g.fill();g.fillStyle='#fffaf0';g.fillRect(W/2-20,my-30*s.mouth,40,12);g.restore();g.stroke()}
  else{g.beginPath();g.moveTo(W/2-34,my+10);g.quadraticCurveTo(W/2+4,my+10+s.smile*18,W/2+36,my+8);g.stroke()}
  t.needsUpdate=true}
export const REST={gx:0,gy:0,wide:0,lid:.36,brow:0,tilt:0,mouth:0,smile:0,sad:0};
function hand(p,m){const g=grp(p);add(g,new T.SphereGeometry(.075,14,10),m).scale.set(1,.8,1.15);for(let i=0;i<4;i++)add(g,new T.CapsuleGeometry(.021,.05,3,8),m,-.048+i*.032,-.012,.085,1.2);add(g,new T.CapsuleGeometry(.022,.045,3,8),m,.07,.01,.02,.9,0,-.6);return g}
// ---------- the scooter ----------
export function scooter(p){const g=grp(p),red=mat('#d9482b'),cream=mat('#f1e3c2'),dark=mat('#2b2725'),grey=mat('#8d8a84');
  const ext=(pts,w,m,b=.035)=>{const s=new T.Shape(pts.map(q=>new T.Vector2(...q))),e=new T.ExtrudeGeometry(s,{depth:w-2*b,bevelEnabled:true,bevelSize:b,bevelThickness:b,bevelSegments:3});e.translate(0,0,-(w-2*b)/2);e.rotateY(-Math.PI/2);return add(g,e,m)};
  ext([[-.86,.62],[-.8,.78],[-.1,.74],[-.02,.6],[.02,.36],[-.32,.33],[-.6,.42]],.36,red);          // rear body
  ext([[-.05,.27],[.5,.27],[.52,.35],[-.05,.35]],.40,dark,.02);                                      // floorboard
  add(g,new RB(.36,.12,.86,4,.055),mat('#3a2a22'),0,.83,-.42);                                       // seat
  const wh=(x,z)=>{const w=grp(p==null?g:g,x,.29,z);add(w,new T.TorusGeometry(.215,.078,12,30),dark,0,0,0,0,Math.PI/2);add(w,new T.CylinderGeometry(.13,.13,.09,20),grey,0,0,0,0,0,Math.PI/2);for(let i=0;i<5;i++)add(w,new RB(.10,.2,.035,1,.01),cream,0,Math.cos(i*1.2566)*.1,Math.sin(i*1.2566)*.1,i*1.2566);return w};
  g.userData.w=[wh(0,-.62)];
  add(g,new T.CylinderGeometry(.05,.05,.42,12),grey,.22,.34,-.62,Math.PI/2-.12);                      // exhaust
  const f=grp(g,0,0,.56);g.userData.fork=f;
  const wf=wh(0,0);g.remove(wf);f.add(wf);wf.position.set(0,.29,.16);g.userData.w.push(wf);
  const shield=new T.Shape();shield.moveTo(-.12,0);shield.quadraticCurveTo(-.3,.3,-.27,.66);shield.quadraticCurveTo(0,.8,.27,.66);shield.quadraticCurveTo(.3,.3,.12,0);shield.closePath();
  const sh=new T.ExtrudeGeometry(shield,{depth:.06,bevelEnabled:true,bevelSize:.03,bevelThickness:.03,bevelSegments:3,curveSegments:10});add(f,sh,red,0,.42,.0,-.22);{const P=shield.getPoints(14).map(q=>V(q.x*1.115,(q.y-.36)*1.075+.36,.030));P.pop();const c=new T.CatmullRomCurve3(P,true);add(f,new T.TubeGeometry(c,90,.0135,8,true),grey,0,.42,0,-.22);add(f,new RB(.022,.30,.02,2,.009),grey,0,.98,.02,-.22);for(const k of[-1,1]){add(f,new T.SphereGeometry(.036,16,12),mat('#fff',{emissive:'#ff8a1c',ei:.55}),k*.205,.985,.045).scale.set(1.25,.8,.75);add(f,new T.TorusGeometry(.040,.007,8,20),grey,k*.205,.985,.045).scale.set(1.25,.8,1)}}
  add(f,new RB(.17,.05,.42,3,.024),red,0,.545,.19,.12);                                                // mudguard
  add(f,new T.CapsuleGeometry(.026,.22,4,12),grey,.105,.40,.13,.25);add(f,new T.CapsuleGeometry(.026,.22,4,12),grey,-.105,.40,.13,.25);
  const plate=canvas(320,120,(c,w,h)=>{c.fillStyle='#f6f1e2';c.fillRect(0,0,w,h);c.lineWidth=10;c.strokeStyle=INK;c.strokeRect(8,8,w-16,h-16);c.fillStyle=INK;c.font='74px Cap';c.textAlign='center';c.textBaseline='middle';c.fillText('A 1883 OJ',w/2,h/2+4,w-40)});
  g.userData.plate=plate;add(f,new T.PlaneGeometry(.36,.135),mat('#fff',{map:plate}),0,.70,.155,-.22);
  const hd=grp(f,0,1.12,-.10);add(hd,new RB(.34,.2,.2,4,.08),red,0,.02,.04);const lamp=g.userData.lamp=mat('#fff3c4',{emissive:'#ffcf6a',ei:.7});add(hd,new T.CylinderGeometry(.085,.085,.05,24),lamp,0,.02,.145,Math.PI/2);add(hd,new T.TorusGeometry(.092,.014,10,32),grey,0,.02,.168);{const q=add(hd,new T.SphereGeometry(.086,24,12,0,Math.PI*2,0,.75),new T.MeshPhysicalMaterial({color:'#fff6dc',roughness:.05,clearcoat:1,transparent:true,opacity:.55,emissive:'#ffdf9a',emissiveIntensity:.5}),0,.02,.112,Math.PI/2);q.scale.y=1}
  add(hd,new T.CylinderGeometry(.024,.024,.84,10),dark,0,.07,-.02,0,0,Math.PI/2);for(const k of[-1,1]){add(hd,new T.CapsuleGeometry(.036,.13,4,10),dark,k*.4,.07,-.02,0,0,Math.PI/2);add(hd,new T.CylinderGeometry(.01,.01,.24,6),dark,k*.27,.19,0,0,0,-k*.35);add(hd,new T.SphereGeometry(.075,16,12),dark,k*.315,.32,0).scale.set(1.1,.8,.35);add(hd,new T.CircleGeometry(.062,24),mat('#8d8a84'),k*.315,.32,-.028,0,Math.PI).scale.set(1.1,.8,1)}
  // phone on the handlebar, facing the rider
  const ph=grp(hd,0,.10,-.12);ph.rotation.x=1.35;ph.scale.setScalar(.9);add(ph,new RB(.15,.25,.022,2,.01),dark);
  add(ph,new T.CylinderGeometry(.018,.018,.012,12),mat('#8d8a84'),.04,.085,.013,Math.PI/2);add(ph,new T.PlaneGeometry(.13,.225),mat('#fff',{emissive:'#bff3ff',ei:.8}),0,0,-.013,0,Math.PI);
  g.userData.hd=hd;return g}
// ---------- the rider ----------
export function rider(p){const g=grp(p),skin=mat('#d79a66'),jk='#1f7f95',J=mat(jk),dk=mat('#2d3350'),glove=mat('#2b2725');
  const jt=canvas(1024,512,(c,w,h)=>{c.fillStyle=jk;c.fillRect(0,0,w,h);c.fillStyle='#f4e6c3';c.fillRect(0,h*.40,w,h*.17);c.fillStyle='#e8a33a';c.fillRect(0,h*.57,w,h*.035);c.strokeStyle=INK;c.lineWidth=7;c.beginPath();c.moveTo(w/2,h*.1);c.lineTo(w/2,h);c.stroke();
    c.fillStyle=INK;c.font='58px Cap';c.textBaseline='middle';c.textAlign='center';c.fillText('OJ',w/2-58,h*.49);c.fillText('OL',w/2+58,h*.49);c.font='120px Cap';c.fillStyle='#f4e6c3'});
  const tor=grp(g,0,.84,-.24);
  add(tor,lathe([[.0,-.02],[.27,0],[.30,.12],[.285,.34],[.24,.5],[.12,.6],[0,.62]]),mat('#fff',{map:jt})).scale.z=.82;
  add(tor,new T.TorusGeometry(.125,.05,10,24),J,0,.59,0,Math.PI/2);
  const neck=grp(tor,0,.6,0);add(neck,new T.CylinderGeometry(.085,.1,.16,14),skin,0,.03,0);
  const head=grp(neck,0,.36,.02);const hh=humanHead(head,{skin:'#b9794a',brow:'#1d1310',stache:'#1d1310',hair:null});
  // open-face helmet: cap + sides, with a clean rim
  const R=.365,hc='#f1e3c2',ht=canvas(1024,512,(c,w,h)=>{c.fillStyle=hc;c.fillRect(0,0,w,h);c.fillStyle='#1f7f95';c.fillRect(w*.21,0,w*.08,h*.36);c.fillStyle='#d9482b';c.fillRect(w*.19,0,w*.013,h*.36);c.fillRect(w*.297,0,w*.013,h*.36)});
  const H=mat('#fff',{map:ht,side:T.DoubleSide});H.clearcoat=1;H.roughness=.35;H.clearcoatRoughness=.06;const _z=0;const h1=1.08,h2=2.18,a=1.02;
  const uvfix=(geo,p0,pl,t0,tl)=>{const u=geo.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,(p0+u.getX(i)*pl)/(2*Math.PI),1-(t0+(1-u.getY(i))*tl)/Math.PI);return geo};
  const hel=grp(head,0,.03,-.015);hel.scale.set(1,1.06,1.03);
  add(hel,uvfix(new T.SphereGeometry(R,48,14,0,Math.PI*2,0,h1),0,Math.PI*2,0,h1),H);
  add(hel,uvfix(new T.SphereGeometry(R,40,14,Math.PI/2+a,Math.PI*2-2*a,h1,h2-h1),Math.PI/2+a,Math.PI*2-2*a,h1,h2-h1),H);
  const sp=(ph,th,r=R)=>V(-r*Math.cos(ph)*Math.sin(th),r*Math.cos(th),r*Math.sin(ph)*Math.sin(th)),rim=[];
  for(let i=0;i<=8;i++)rim.push(sp(Math.PI/2+a,lerp(h2,h1,i/8)));for(let i=1;i<12;i++)rim.push(sp(Math.PI/2+a-2*a*i/12,h1));for(let i=0;i<=8;i++)rim.push(sp(Math.PI/2-a,lerp(h1,h2,i/8)));
  add(hel,new T.TubeGeometry(new T.CatmullRomCurve3(rim,false,'catmullrom',.3),60,.019,8),glove);
  const vt=canvas(512,256,()=>{});const ve=canvas(512,256,(c,w,h)=>{c.fillStyle='#000';c.fillRect(0,0,w,h);c.fillStyle='#ff6a1a';c.beginPath();c.moveTo(150,h);c.lineTo(225,92);c.lineTo(262,92);c.lineTo(350,h);c.fill();c.fillStyle='#ffa53a';c.beginPath();c.ellipse(243,84,64,36,0,0,7);c.ellipse(205,58,40,28,0,0,7);c.ellipse(288,56,44,30,0,0,7);c.fill()});const vism=mat('#fff',{map:vt,side:T.DoubleSide,emissive:'#fff',ei:0,emap:ve});const vis=grp(hel);const vg=new T.SphereGeometry(R*1.075,36,14,Math.PI/2-1.12,2.24,1.0,.86);add(vis,vg,vism);for(const k of[-1,1])add(hel,new T.CylinderGeometry(.045,.045,.03,18),mat('#d9482b'),k*R*1.03,.02,.03,0,0,Math.PI/2);
  add(head,new T.TorusGeometry(.2,.014,6,24,Math.PI),glove,0,-.17,.03,0,0,Math.PI).scale.set(1.25,.95,1);
  const L={aL:new Limb(g,J,.1,.082),aR:new Limb(g,J,.1,.082),lL:new Limb(g,dk,.125,.095),lR:new Limb(g,dk,.125,.095)},hL=hand(g,glove),hR=hand(g,glove);
  const foot=()=>{const f=grp(g);add(f,new T.SphereGeometry(.07,22,16),skin,0,.058,.035).scale.set(.80,.60,1.72);add(f,new T.SphereGeometry(.052,18,12),skin,0,.095,-.045).scale.set(.95,1.15,1.05);for(let i=0;i<5;i++)add(f,new T.SphereGeometry(i?.0165:.024,12,10),skin,-.044+i*.0225,.036,.158-i*.0095).scale.set(1,.85,1.35);add(f,new RB(.16,.035,.32,2,.015),mat('#e8a33a'),0,0,.05);for(const k of[-1,1])add(f,new T.TubeGeometry(new T.QuadraticBezierCurve3(V(-.018,.052,.142),V(k*.045,.115,.085),V(k*.068,.02,.0)),12,.0095,8),mat('#2b2725'));return f};
  return{g,tor,neck,head,hh,vis,vt,vm:vism,L,hL,hR,fL:foot(),fR:foot(),face:s=>hh.pose(s),
    visor(gl){const c=vt.g,w=512,h=256;const q=c.createLinearGradient(0,0,0,h);q.addColorStop(0,'#1a2430');q.addColorStop(1,'#34475a');c.fillStyle=q;c.fillRect(0,0,w,h);
      if(gl>0){c.globalAlpha=gl;c.fillStyle='#ff8a2a';c.beginPath();c.moveTo(150,h);c.lineTo(225,92);c.lineTo(262,92);c.lineTo(350,h);c.fill();c.fillStyle='#ffd36a';c.beginPath();c.ellipse(243,84,64,36,0,0,7);c.ellipse(205,58,40,28,0,0,7);c.ellipse(288,56,44,30,0,0,7);c.fill();c.globalAlpha=1}
      c.fillStyle='rgba(255,255,255,.8)';c.beginPath();c.moveTo(372,24);c.lineTo(410,24);c.lineTo(360,150);c.lineTo(338,150);c.fill();vt.needsUpdate=true}}}
// ---------- villagers ----------
export function villager(p,o){const g=grp(p),sk=mat(o.skin);g.scale.setScalar(o.s||1);
  const cloth=canvas(256,256,(c,w,h)=>{c.fillStyle=o.sarong;c.fillRect(0,0,w,h);c.strokeStyle=o.sar2;c.lineWidth=9;for(let i=0;i<9;i++){c.beginPath();c.moveTo(i*32,0);c.lineTo(i*32,h);c.stroke()}c.lineWidth=5;for(let i=0;i<7;i++){c.beginPath();c.moveTo(0,i*40);c.lineTo(w,i*40);c.stroke()}});cloth.wrapS=cloth.wrapT=T.RepeatWrapping;cloth.repeat.set(3,1);
  add(g,lathe([[.0,.08],[.22,.08],[.25,.3],[.25,.62],[.24,.8],[0,.82]]),mat('#fff',{map:cloth}));
  add(g,lathe([[0,.76],[.24,.78],[.27,.95],[.25,1.18],[.13,1.33],[0,1.35]]),o.shirt?mat(o.shirt):sk);
  for(const k of[-1,1])add(g,new T.CapsuleGeometry(.06,.12,4,10),sk,k*.1,.05,.06,Math.PI/2);
  const head=grp(g,0,1.62,0),ft=canvas(512,560,()=>{}),id=nid();add(head,headGeo(.25),mat('#fff',{map:ft,id}));add(head,new T.SphereGeometry(.05,14,10),mat(o.skin,{id}),0,-.03,.245);
  for(const k of[-1,1])add(head,new T.SphereGeometry(.05,12,10),sk,k*.25,-.02,0).scale.set(.5,1,.8);
  if(o.hat){const t=canvas(512,128,(c,w,h)=>{c.fillStyle='#d9b36a';c.fillRect(0,0,w,h);c.strokeStyle='#a87e3c';c.lineWidth=5;for(let i=0;i<4;i++){c.beginPath();c.moveTo(0,20+i*32);c.lineTo(w,20+i*32);c.stroke()}});add(head,new T.ConeGeometry(.52,.3,36),mat('#fff',{map:t}),0,.27,0)}
  else add(head,new T.SphereGeometry(.265,24,12,0,7,0,1.25),mat('#1d1514'),0,.03,-.02).scale.set(1,1.08,1);
  const m=o.shirt?mat(o.shirt):sk,A=[new Limb(g,m,.07,.052),new Limb(g,m,.07,.052)],hs=[hand(g,sk),hand(g,sk)];
  return{g,head,A,hs,face:s=>drawFace(ft,{...REST,...s},{skin:o.skin,lid:o.lid,blush:'#c9774a',brow:o.brow||'#1d1310',stache:o.stache})}}
// ---------- chicken ----------
export function chicken(p){const g=grp(p),w=mat('#f3e6d0'),r=mat('#cf3a26'),y=mat('#e8a33a'),b=mat('#7c3b1e'),k=mat(INK);
  const body=grp(g,0,.2,0);add(body,new T.SphereGeometry(.15,22,16),w).scale.set(.88,.86,1.2);for(let i=0;i<5;i++){const k=i-2;add(body,new T.SphereGeometry(.085,12,10),b,k*.030,.115-Math.abs(k)*.012,-.175,-.62,0,-k*.34).scale.set(.20,1.05-Math.abs(k)*.08,.42)}
  const wg=[-1,1].map(s=>{const q=grp(body,s*.125,.03,.02);add(q,new T.SphereGeometry(.1,14,10),b,0,-.03,-.03).scale.set(.28,.7,1.1);return q});
  const head=grp(body,0,.17,.12);add(head,new T.SphereGeometry(.082,18,14),w).scale.y=1.15;add(head,new T.ConeGeometry(.034,.09,10),y,0,-.005,.1,Math.PI/2);for(let i=0;i<3;i++)add(head,new T.SphereGeometry(.032,10,8),r,0,.095-.008*Math.abs(i-1),.045-i*.045);add(head,new T.SphereGeometry(.026,10,8),r,0,-.065,.075).scale.y=1.5;
  for(const s of[-1,1])add(head,new T.SphereGeometry(.017,10,8),k,s*.064,.022,.045);const legs=[-1,1].map(s=>{const l=grp(g,s*.055,.1,0);add(l,new T.CylinderGeometry(.011,.011,.12,6),y,0,-.04,0);add(l,new T.BoxGeometry(.05,.012,.09),y,0,-.095,.02);return l});
  return{g,body,head,wg,legs}}
