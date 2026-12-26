import * as T from 'three';
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t;
export const ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};
export const out=(a,b,x)=>1-Math.pow(1-clamp((x-a)/(b-a)),3);
export const back=(a,b,x)=>{x=clamp((x-a)/(b-a));const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
export const V=(x,y,z)=>new T.Vector3(x,y,z);
export const rnd=(s=>()=>{s=(s*16807)%2147483647;return s/2147483647})(4242);
export const nid=()=>0;
const LOOK={'#d9482b':{roughness:.28,clearcoat:1,clearcoatRoughness:.08,color:'#a3190a'},'#f1e3c2':{roughness:.4,clearcoat:.6},'#2b2725':{roughness:.62,color:'#1c1a19'},'#8d8a84':{metalness:1,roughness:.24,color:'#c9ccd0'},'#3a2a22':{roughness:.48,clearcoat:.25},'#1f7f95':{roughness:.86,cloth:1},'#2d3350':{roughness:.92,cloth:1},'#d79a66':{roughness:.52}};
import {weave,normalOf} from './base.js';let wv;
export function mat(color,o={}){const k=LOOK[color]||{},m=new T.MeshPhysicalMaterial({color:k.color||color,roughness:k.roughness??.6,metalness:k.metalness||0,clearcoat:k.clearcoat||0,clearcoatRoughness:k.clearcoatRoughness||.15,map:o.map||null,side:o.side??T.FrontSide,emissive:o.emissive??'#000',emissiveIntensity:o.ei??1});if(k.cloth||o.cloth){wv??=(()=>{const t=normalOf(weave([200,200,200],256,.35),1.6,9,5);return t})();m.normalMap=wv;m.normalScale=new T.Vector2(.5,.5)}return m}
export function add(p,geo,m,x=0,y=0,z=0,rx=0,ry=0,rz=0){const o=new T.Mesh(geo,m);o.position.set(x,y,z);o.rotation.set(rx,ry,rz);o.castShadow=o.receiveShadow=true;p.add(o);return o}
export const grp=(p,x=0,y=0,z=0)=>{const g=new T.Group();g.position.set(x,y,z);p.add(g);return g};
export function canvas(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');draw(g,w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;t.g=g;t.w=w;t.h=h;return t}
export const lathe=(pts,seg=28)=>{const g=new T.LatheGeometry(new T.CatmullRomCurve3(pts.map(p=>V(p[0],p[1],0))).getPoints(pts.length*4).map(p=>new T.Vector2(Math.max(p.x,.0001),p.y)),seg);g.rotateY(Math.PI);return g};
// rubber-hose limb: a tube rebuilt every frame between two points
export class Limb{
  constructor(p,m,r0,r1,n=12,k=12){this.n=n;this.k=k;this.r0=r0;this.r1=r1;const g=this.g=new T.BufferGeometry();
    g.setAttribute('position',new T.BufferAttribute(new Float32Array((n+1)*(k+1)*3),3));g.setAttribute('uv',new T.BufferAttribute(new Float32Array((n+1)*(k+1)*2),2));const ix=[];
    for(let i=0;i<n;i++)for(let j=0;j<k;j++){const a=i*(k+1)+j,b=a+k+1;ix.push(a,a+1,b,b,a+1,b+1)}{const U=g.attributes.uv;for(let i=0;i<=n;i++)for(let j=0;j<=k;j++)U.setXY(i*(k+1)+j,j/k*.5,i/n*.8)}g.setIndex(ix);this.o=add(p,g,m);this.o.frustumCulled=false;
    this.cap=add(p,new T.SphereGeometry(r0,14,10),m);this.cap2=add(p,new T.SphereGeometry(r1,14,10),m);this.cap2.visible=false}
  set(a,b,bend){const c=a.clone().add(b).multiplyScalar(.5).add(bend),P=this.g.attributes.position,q=new T.Vector3(),t=new T.Vector3(),u=new T.Vector3(),w=new T.Vector3();let up=V(0.01,.02,1);
    for(let i=0;i<=this.n;i++){const s=i/this.n;q.set(0,0,0).addScaledVector(a,(1-s)*(1-s)).addScaledVector(c,2*s*(1-s)).addScaledVector(b,s*s);
      t.set(0,0,0).addScaledVector(a,-2*(1-s)).addScaledVector(c,2-4*s).addScaledVector(b,2*s).normalize();u.crossVectors(up,t).normalize();w.crossVectors(t,u);up.copy(w);const r=lerp(this.r0,this.r1,s);
      for(let j=0;j<=this.k;j++){const f=j/this.k*Math.PI*2,C=Math.cos(f)*r,S=Math.sin(f)*r;P.setXYZ(i*(this.k+1)+j,q.x+u.x*C+w.x*S,q.y+u.y*C+w.y*S,q.z+u.z*C+w.z*S)}}
    P.needsUpdate=true;this.g.computeVertexNormals();this.cap.position.copy(a);this.cap2.position.copy(b);this.dir=t.clone()}}
