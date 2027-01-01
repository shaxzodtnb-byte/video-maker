// keeps actors out of each other and out of props: oriented-box test per mesh, then a constant push per shot
import * as E from '../eng.js';
import {C,P,rooms} from './world.js';
const {T}=E;
export const TOL=.22;
function obb(m,bb){const e=m.elements,c=bb.getCenter(new T.Vector3()).applyMatrix4(m),s=bb.getSize(new T.Vector3()),A=[],h=[];
 for(let i=0;i<3;i++){const v=new T.Vector3(e[i*4],e[i*4+1],e[i*4+2]),l=v.length();A.push(v.divideScalar(l||1));h.push(s.getComponent(i)*l/2)}
 return{c,A,h,r:Math.hypot(...h)}}
function depth(a,b){const d=b.c.clone().sub(a.c);if(d.length()>a.r+b.r)return 0;let best=1e9;
 const axes=[...a.A,...b.A];for(const x of a.A)for(const y of b.A){const z=x.clone().cross(y);if(z.lengthSq()>1e-4)axes.push(z.normalize())}
 for(const n of axes){let p=0;for(let i=0;i<3;i++)p+=a.h[i]*Math.abs(a.A[i].dot(n))+b.h[i]*Math.abs(b.A[i].dot(n));const o=p-Math.abs(d.dot(n));if(o<=0)return 0;if(o<best)best=o}
 return best}
function actorBoxes(k){const g=C[k].g,L=[];g.updateMatrixWorld(true);g.traverseVisible(m=>{if(!m.isMesh)return;const geo=m.geometry;if(!geo.boundingBox)geo.computeBoundingBox();const o=obb(m.matrixWorld,geo.boundingBox);if(Math.min(...o.h)>.02)L.push(o)});return L}
function propBoxes(set){const L=[];const add=(g,solidOnly)=>{g.updateMatrixWorld(true);for(const[x,y,z,sx,sy,sz]of g.userData.list||[]){const bb=new T.Box3(new T.Vector3(x-sx/2,y-sy/2,z-sz/2),new T.Vector3(x+sx/2,y+sy/2,z+sz/2));L.push(obb(g.matrixWorld,bb))}};
 for(const k in P)if(P[k].visible&&!SOFT.has(k)&&!extra.soft.includes(k))add(P[k]);if(rooms[set])add(rooms[set]);return L}
export const SOFT=new Set(['limo','pile','thall','mach','shopwin','bike','ptable','ceil','lid','rubble','night','lamp2','can','helmet','loaf','hat','bigbread','house','hdoor','ladder','hall','toaster','stage','tchair','book','pcase','spanner','books','hole','exit','seat','flybakery','maze','facade','factory','ptree0']);export const extra={soft:[]};
// pose(off) must pose every actor of the shot with the given offsets; returns the worst penetration found
export function worst(keys,pose,off,samples,set){const floor=0;let W=null;
 for(const u of samples){pose(u,off);const B={};for(const k of keys)B[k]=actorBoxes(k);const S=propBoxes(set);
  for(let i=0;i<keys.length;i++){const k=keys[i];
   for(let j=0;j<i;j++){let d=0,at;for(const a of B[keys[j]])for(const b of B[k]){const x=depth(a,b);if(x>d){d=x;at=[a,b]}}if(d>TOL&&(!W||d>W.d))W={d,mover:k,other:keys[j],at}}
   const feet=Math.max(C[k].g.position.y,floor);let d=0,at;for(const a of S){const top=a.c.y+Math.abs(a.A[0].y)*a.h[0]+Math.abs(a.A[1].y)*a.h[1]+Math.abs(a.A[2].y)*a.h[2];if(top<feet+.75)continue;for(const b of B[k]){const x=depth(a,b);if(x>d){d=x;at=[a,b]}}}
   if(d>TOL+.08&&(!W||d>W.d))W={d,mover:k,other:'prop',at}}}
 return W}
export function resolve(keys,pose,samples,set){const off={};for(const k of keys)off[k]=[0,0];let W;
 for(let n=0;n<60;n++){W=worst(keys,pose,off,samples,set);if(!W)break;const[a,b]=W.at;let dx,dz;
  if(W.other=='prop'){const g=C[W.mover].g.position;// shortest horizontal way out of the box face
   let best=-1,v;for(let i=0;i<3;i++){const A=a.A[i];if(Math.abs(A.y)>.7)continue;const q=b.c.clone().sub(a.c).dot(A)/a.h[i];if(Math.abs(q)>best){best=Math.abs(q);v=A.clone().multiplyScalar(Math.sign(q)||1)}}dx=v?v.x:0;dz=v?v.z:1}
  else{const p=C[W.mover].g.position,o=C[W.other].g.position;dx=p.x-o.x;dz=p.z-o.z;if(Math.hypot(dx,dz)<.4){dx=W.mover=='s'?1:-1;dz=.35}}
  const l=Math.hypot(dx,dz)||1,st=Math.min(.6,W.d*.7+.08);off[W.mover][0]+=dx/l*st;off[W.mover][1]+=dz/l*st}
 return{off,left:W}}
