// vertical Shorts only: keep the hero and Seven from passing through each other (constant offset per shot)
import * as E from './eng.js';
const {T,hero,seven}=E;
function obb(m){const g=m.geometry;if(!g.boundingBox)g.computeBoundingBox();const bb=g.boundingBox,e=m.matrixWorld.elements,c=bb.getCenter(new T.Vector3()).applyMatrix4(m.matrixWorld),s=bb.getSize(new T.Vector3()),A=[],h=[];
 for(let i=0;i<3;i++){const v=new T.Vector3(e[i*4],e[i*4+1],e[i*4+2]),l=v.length();A.push(v.divideScalar(l||1));h.push(s.getComponent(i)*l/2)}return{c,A,h,r:Math.hypot(...h)}}
function depth(a,b){const d=b.c.clone().sub(a.c);if(d.length()>a.r+b.r)return 0;let best=1e9;const axes=[...a.A,...b.A];for(const x of a.A)for(const y of b.A){const z=x.clone().cross(y);if(z.lengthSq()>1e-4)axes.push(z.normalize())}
 for(const n of axes){let p=0;for(let i=0;i<3;i++)p+=a.h[i]*Math.abs(a.A[i].dot(n))+b.h[i]*Math.abs(b.A[i].dot(n));const o=p-Math.abs(d.dot(n));if(o<=0)return 0;if(o<best)best=o}return best}
const boxes=g=>{const L=[];g.updateMatrixWorld(true);g.traverseVisible(m=>{if(!m.isMesh)return;const o=obb(m);if(Math.min(...o.h)>.02*g.scale.x)L.push(o)});return L};
const shown=g=>{for(let o=g;o;o=o.parent)if(!o.visible)return false;return true};
function worst(){if(!shown(hero.g)||!shown(seven.g))return 0;const a=boxes(hero.g),b=boxes(seven.g);let d=0;for(const x of a)for(const y of b)d=Math.max(d,depth(x,y));return d}
const C={};
export function unclip(key,run){let f=C[key];if(!f){f={who:seven,v:[0,0,0],left:0};
  for(let n=0;n<60;n++){let w=0,dir;for(let q=0;q<=30;q++){E.reset();run(q/30);const giant=seven.g.scale.x>2*hero.g.scale.x,who=giant?hero:seven;who.g.position.x+=f.v[0];who.g.position.y+=f.v[1];who.g.position.z+=f.v[2];const d=worst();
      if(d>w){w=d;f.who=who;if(giant)dir=[0,1,0];else{let x=seven.g.position.x-hero.g.position.x,z=seven.g.position.z-hero.g.position.z;if(Math.hypot(x,z)<.4){const r=new T.Vector3().setFromMatrixColumn(E.cam.matrixWorld,0);x=r.x;z=r.z}const l=Math.hypot(x,z)||1;dir=[x/l,0,z/l]}}}
    f.left=w;const tol=.15*Math.min(hero.g.scale.x,seven.g.scale.x)/.8;if(w<=tol)break;const st=Math.min(.6*hero.g.scale.x,w*.7+.05);for(let i=0;i<3;i++)f.v[i]+=dir[i]*st}
  C[key]=f}
 E.reset();run(null);const p=f.who.g.position;p.x+=f.v[0];p.y+=f.v[1];p.z+=f.v[2];return f}
