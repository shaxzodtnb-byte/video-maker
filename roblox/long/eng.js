import * as T from 'three';
import {RoundedBoxGeometry as RB} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
export {T};
export const VERT=new URLSearchParams(location.search).has('v');export const W=VERT?1080:1920,H=VERT?1920:1080;
// vertical framing per shot: k widens the lens, px/py turn the camera (degrees)
export const VF={k:1.5,px:0,py:0};
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,u)=>a+(b-a)*u,ease=u=>{u=clamp(u);return u*u*(3-2*u)},out=u=>1-Math.pow(1-clamp(u),3),inn=u=>Math.pow(clamp(u),3),back=u=>{u=clamp(u);const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)},seg=(t,a,b)=>clamp((t-a)/(b-a));
export const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
export const h1=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
export const noise=(t,s=0)=>{const i=Math.floor(t),f=t-i;return lerp(h1(i+s*57),h1(i+1+s*57),f*f*(3-2*f))*2-1};
export const gl=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});gl.setSize(W,H);gl.shadowMap.enabled=true;gl.shadowMap.type=T.PCFSoftShadowMap;gl.toneMapping=T.ACESFilmicToneMapping;gl.toneMappingExposure=1.12;
export const sc=new T.Scene(),cam=new T.PerspectiveCamera(45,W/H,.15,1400);
{const p=new T.PMREMGenerator(gl);sc.environment=p.fromScene(new RoomEnvironment(),.04).texture;sc.environmentIntensity=.38}
export const sun=new T.DirectionalLight(0xfff1d8,3);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.0006;sun.shadow.normalBias=.06;sc.add(sun,sun.target);
export const hemi=new T.HemisphereLight(0xcfe6ff,0x8fae7a,1.15);sc.add(hemi);
export const pt=new T.PointLight(0xffffff,0,60,1.6);sc.add(pt);
export const pt2=new T.PointLight(0xffffff,0,60,1.6);sc.add(pt2);
sc.fog=new T.Fog(0xbfe4ff,140,520);
// ---- materials with the "colour deleted" wave
export const U={uR:{value:0},uT:{value:0},uC:{value:new T.Vector3()}};
export function mat(col,o={}){
  const m=new T.MeshStandardMaterial({color:col,roughness:o.r??.55,metalness:o.m??0,map:o.map||null,vertexColors:!!o.vc,emissive:o.e||0,emissiveIntensity:o.ei??1,emissiveMap:o.em||null,transparent:!!o.t,opacity:o.o??1,side:o.s||T.FrontSide});
  if(o.wave){const key=o.wave;m.onBeforeCompile=s=>{s.uniforms.uR=U[key];s.uniforms.uC=U.uC;
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vO;varying vec3 vWp;').replace('#include <begin_vertex>',`#include <begin_vertex>
      vO=position;vec4 wq=vec4(position,1.);
      #ifdef USE_INSTANCING
      wq=instanceMatrix*wq;
      #endif
      vWp=(modelMatrix*wq).xyz;`);
    s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vO;varying vec3 vWp;uniform float uR;uniform vec3 uC;').replace('#include <color_fragment>',`#include <color_fragment>
      float dW=distance(vWp,uC);float kW=uR>0.?smoothstep(uR+.5,uR-.5,dW):0.;
      vec3 gq=abs(fract(vO/4.+.5)-.5)*4.;vec3 fw=fwidth(vO)*1.2+.02;vec3 ln=1.-smoothstep(vec3(0.),fw,gq);
      vec3 nn=abs(normalize(cross(dFdx(vO),dFdy(vO))));float g=max(max(ln.x*(1.-nn.x),ln.y*(1.-nn.y)),ln.z*(1.-nn.z))*smoothstep(260.,60.,length(vViewPosition));
      float lu=dot(diffuseColor.rgb,vec3(.3,.5,.2));diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(.80,.85,.93)*(.52+.48*smoothstep(.0,.55,lu)),vec3(.22,.42,.78),g*.7),kW);`)
      .replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
      totalEmissiveRadiance*=1.-kW;totalEmissiveRadiance+=vec3(.3,.8,1.)*2.5*smoothstep(3.,0.,abs(dW-uR))*step(.01,uR);`)};m.customProgramCacheKey=()=>'w'+key+(o.vc?1:0)}
  return m}
export const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
const geo={};export const rb=(x,y,z,r=.12,s=2)=>geo[[x,y,z,r,s]]??=new RB(x,y,z,s,Math.min(r,x/2.01,y/2.01,z/2.01));
export const mesh=(g,m,p=[0,0,0],par=sc,sh=true)=>{const o=new T.Mesh(g,m);o.position.set(...p);o.castShadow=sh;o.receiveShadow=sh;par.add(o);return o};
// merged coloured boxes
export function boxes(list){const gs=[];for(const [x,y,z,sx,sy,sz,c,r=.0,ry=0] of list){let g=r?new RB(sx,sy,sz,2,Math.min(r,sx/2.01,sy/2.01,sz/2.01)):new T.BoxGeometry(sx,sy,sz);if(g.index)g=g.toNonIndexed();if(ry)g.rotateY(ry);g.translate(x,y,z);const k=new T.Color(c),n=g.attributes.position.count,a=new Float32Array(n*3);for(let i=0;i<n;i++){a[i*3]=k.r;a[i*3+1]=k.g;a[i*3+2]=k.b}g.setAttribute('color',new T.BufferAttribute(a,3));g.deleteAttribute('uv');gs.push(g)}return mergeGeometries(gs)}
// ---- faces
const FC={};
export function face(name,skinCol){const k=name+skinCol;if(FC[k])return FC[k];
  return FC[k]=cv(320,320,(c)=>{c.lineCap='round';c.lineJoin='round';const D='#1b1420';
    const E=(x,y,rx,ry,f)=>{c.fillStyle=f;c.beginPath();c.ellipse(x,y,rx,ry,0,0,7);c.fill()};
    const S=(p,w,col=D)=>{c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.moveTo(p[0],p[1]);p.length>4?c.quadraticCurveTo(p[2],p[3],p[4],p[5]):c.lineTo(p[2],p[3]);c.stroke()};
    const eye=(big,pup,dy=0,dx=0)=>{for(const x of[92,228]){E(x,140,34*big,42*big,'#fff');c.strokeStyle=D;c.lineWidth=7;c.beginPath();c.ellipse(x,140,34*big,42*big,0,0,7);c.stroke();E(x+dx,142+dy,20*pup,26*pup,D);E(x+dx+7*pup,132+dy,7*pup,8*pup,'#fff')}};
    const cheek=()=>{E(52,205,24,14,'rgba(255,90,90,.35)');E(268,205,24,14,'rgba(255,90,90,.35)')};
    const N=name;
    if(N=='normal'){eye(1,1);S([62,78,92,68,122,80],12);S([198,80,228,68,258,78],12);S([128,232,160,246,192,232],10)}
    if(N=='smile'||N=='smile2'){eye(1,1.1);S([62,74,92,60,122,74],12);S([198,74,228,60,258,74],12);c.fillStyle='#7a1f2b';c.beginPath();c.moveTo(108,218);c.quadraticCurveTo(160,N=='smile'?300:275,212,218);c.closePath();c.fill();c.lineWidth=9;c.strokeStyle=D;c.stroke();c.fillStyle='#fff';c.fillRect(124,220,72,13);cheek()}
    if(N=='shock'){eye(1.28,.55);S([58,62,92,40,122,56],12);S([198,56,228,40,262,62],12);E(160,250,26,34,D);E(160,262,16,16,'#d2495a')}
    if(N=='scared'){eye(1.2,.6);S([56,70,96,44],12);S([224,44,264,70],12);c.strokeStyle=D;c.lineWidth=10;c.beginPath();c.moveTo(110,246);for(let i=0;i<6;i++)c.lineTo(120+i*17,i%2?252:234);c.stroke()}
    if(N=='mad'){eye(1,1);S([56,66,124,96],15);S([196,96,264,66],15);S([122,246,160,226,198,246],11)}
    if(N=='sad'){eye(1.08,1.15,4);S([58,88,116,62],12);S([204,62,262,88],12);S([128,250,160,228,192,250],10);E(268,196,10,16,'#6cc6ff')}
    if(N=='flat'){eye(1,1);c.fillStyle=skinCol;c.fillRect(50,92,84,34);c.fillRect(186,92,84,34);S([58,126,126,126],10);S([194,126,262,126],10);S([126,238,196,238],10)}
    if(N=='look'){eye(1.1,.95,-14);S([62,66,92,52,122,66],12);S([198,66,228,52,258,66],12);S([140,240,160,246,180,240],10)}
    if(N=='down'){eye(1.2,.7,18);S([56,70,96,44],12);S([224,44,264,70],12);E(160,250,20,22,D)}
    if(N=='closed'){S([62,140,92,160,122,140],11);S([198,140,228,160,258,140],11);S([62,92,92,82,122,92],12);S([198,92,228,82,258,92],12);S([134,236,160,244,186,236],9)}
    if(N=='happyclosed'){S([60,150,92,112,124,150],13);S([196,150,228,112,260,150],13);c.fillStyle='#7a1f2b';c.beginPath();c.moveTo(108,206);c.quadraticCurveTo(160,296,212,206);c.closePath();c.fill();c.lineWidth=9;c.strokeStyle=D;c.stroke();cheek()}
    // Seven: simple dot eyes
    if(N[0]=='7'){const sm=N[1]||'a';for(const x of[96,224]){if(sm=='c'){S([x-26,140,x,108,x+26,140],13)}else{E(x,136,22,30,D);E(x+7,125,8,9,'#fff')}}
      if(sm=='o'){c.fillStyle='#7a1f2b';c.beginPath();c.moveTo(104,196);c.quadraticCurveTo(160,300,216,196);c.closePath();c.fill();c.lineWidth=10;c.strokeStyle=D;c.stroke()}
      else if(sm=='s')S([118,214,160,236,202,214],11);else S([104,200,160,260,216,200],12);cheek()}
  })}
// ---- characters
const std=(c,r=.5)=>mat(c,{r});
export function person(o){const g=new T.Group(),b=new T.Group();sc.add(g);g.add(b);const sk=std(o.skin),sh=std(o.shirt),pn=std(o.pants),so=std(o.shoe),hr=std(o.hair||0),wh=std(o.trim||0xffffff);
  const P={};const pv=(x,y,z)=>{const q=new T.Group();q.position.set(x,y,z);b.add(q);return q};
  mesh(rb(2,2.05,1.1,.16),sh,[0,3,0],b);mesh(rb(2.04,.24,1.14,.06),pn,[0,2.08,0],b);
  for(const [k,s]of[['ll',-1],['rl',1]]){const q=P[k]=pv(.52*s,2,0);mesh(rb(.96,1.75,1.02,.12),pn,[0,-.8,0],q);mesh(rb(1.02,.5,1.34,.14),so,[0,-1.76,.12],q);mesh(rb(1.04,.14,1.38,.05),wh,[0,-1.95,.12],q)}
  for(const [k,s]of[['la',-1],['ra',1]]){const q=P[k]=pv(1.5*s,3.75,0);mesh(rb(.94,1.55,.98,.14),sh,[0,-.5,0],q);mesh(rb(.98,.22,1.02,.06),wh,[0,-1.22,0],q);const hm=mesh(o.glove!=null?rb(1.02,.66,1.06,.24):rb(.88,.5,.92,.14),o.glove!=null?std(o.glove):sk,[0,-1.5,0],q);(P.hands??={})[k]={m:hm,g:hm.material,sk};P[k+'h']=new T.Group();P[k+'h'].position.set(0,-1.75,0);q.add(P[k+'h'])}
  const hd=P.hd=pv(0,4.05,0);mesh(rb(1.62,1.5,1.5,.2,3),sk,[0,.78,0],hd);
  const fm=new T.MeshStandardMaterial({transparent:true,roughness:.5,polygonOffset:true,polygonOffsetFactor:-2});const fp=mesh(new T.PlaneGeometry(1.34,1.34),fm,[0,.76,.762],hd,false);fp.receiveShadow=true;
  if(o.kind=='hero'){for(const[x,y,z,sx,sy,sz]of[[0,1.5,-.1,1.74,.42,1.6],[0,1.05,-.68,1.74,1.0,.36],[-.78,1.15,-.1,.2,.7,1.1],[.78,1.15,-.1,.2,.7,1.1],[-.5,1.42,.66,.5,.42,.36],[.02,1.36,.7,.46,.34,.34],[.5,1.45,.66,.5,.44,.36],[-.25,1.8,.1,.7,.4,.8],[.38,1.78,-.2,.6,.34,.8]])mesh(rb(sx,sy,sz,.1),hr,[x,y,z],hd);
    mesh(rb(1.75,.62,.62,.2),sh,[0,4.02,-.55],b);mesh(rb(1.2,.62,.14,.08),std(0xe8650f),[0,2.65,.56],b);for(const x of[-.28,.28])mesh(rb(.09,.62,.09,.03),wh,[x,3.5,.58],b)}
  if(o.kind=='seven'){mesh(rb(1.72,.34,1.6,.12),std(0x2b62d9),[0,1.55,0],hd);mesh(rb(.12,.6,.12,.04),wh,[0,1.95,0],hd);const a=mesh(rb(.36,.36,.36,.12),mat(0xffd23c,{e:0xffb400,ei:.8}),[0,2.3,0],hd);
    mesh(new T.PlaneGeometry(1.3,1.3),new T.MeshStandardMaterial({transparent:true,map:cv(256,256,c=>{c.fillStyle='#fff';c.font='900 230px Mont';c.textAlign='center';c.fillText('7',128,212)}),polygonOffset:true,polygonOffsetFactor:-2}),[0,3.05,.562],b,false)}
  const R={g,b,P,fm,skin:'#'+new T.Color(o.skin).getHexString(),pose(q={}){g.visible=true;g.position.set(q.x||0,q.y||0,q.z||0);g.rotation.set(q.rx||0,q.ry||0,q.rz||0,'YXZ');g.scale.setScalar((q.s||1)*(o.scale||1));b.position.y=q.bob||0;b.rotation.set(q.lean||0,q.tw||0,q.tilt||0);if(o.glove!=null)for(const k in P.hands){const h=P.hands[k],bare=(q.bare||'').includes(k[0]);h.m.material=bare?h.sk:h.g;h.m.scale.setScalar(bare?.82:1)}
    P.la.rotation.set(q.la||0,0,-(q.las??.04));P.ra.rotation.set(q.ra||0,0,(q.ras??.04));P.ll.rotation.set(q.ll||0,0,-(q.lls||0));P.rl.rotation.set(q.rl||0,0,q.rls||0);P.hd.rotation.set(q.hx||0,q.hy||0,q.hz||0);
    const f=face(q.face||(o.kind=='seven'?'7a':'normal'),R.skin);if(fm.map!==f){fm.map=f;fm.needsUpdate=true}return R}};
  return R}
export const hero=person({kind:'hero',skin:0xf2b98a,shirt:0xff7a1a,pants:0x2c4a86,shoe:0xf4f4f6,hair:0x4a2a1a}),seven=person({kind:'seven',skin:0xbfe3ff,shirt:0x3f86ff,pants:0x234a9e,shoe:0xffd23c,scale:.8});
export const chair=new T.Group();{const m=boxes([[0,1.5,0,2.2,.3,2.2,0xb5703a,.08],[0,2.9,-.95,2.2,2.6,.3,0xc98044,.08],[-.9,.7,-.9,.3,1.5,.3,0x8f5428,.05],[.9,.7,-.9,.3,1.5,.3,0x8f5428,.05],[-.9,.7,.9,.3,1.5,.3,0x8f5428,.05],[.9,.7,.9,.3,1.5,.3,0x8f5428,.05]]);mesh(m,mat(0xffffff,{vc:1}),[0,0,0],chair);sc.add(chair)}
export const hammer=new T.Group();{mesh(rb(.36,3.6,.36,.1),mat(0x7a4a22),[0,0,0],hammer);const g=mat(0xffc928,{r:.22,m:.75,e:0xff9d00,ei:.25});mesh(rb(2.3,1.15,1.15,.18),g,[0,1.9,0],hammer);mesh(rb(.3,1.4,1.4,.12),g,[-1.05,1.9,0],hammer);mesh(rb(.3,1.4,1.4,.12),g,[1.05,1.9,0],hammer);sc.add(hammer)}
export const tbox=new T.Group();{mesh(boxes([[0,1,0,5,2,2.6,0xe23b3b,.15],[0,2.2,0,5.1,.6,2.7,0xb92727,.12],[0,3,0,2.4,.3,.4,0x333842,.08],[-1.1,2.7,0,.3,.7,.4,0x333842,.05],[1.1,2.7,0,.3,.7,.4,0x333842,.05],[0,1.8,1.35,.8,.6,.2,0xf2f2f2,.05]]),mat(0xffffff,{vc:1}),[0,0,0],tbox);sc.add(tbox)}
export const flower=new T.Group();{mesh(rb(.5,9,.5,.15),mat(0x43a83c),[0,4.5,0],flower);mesh(rb(2.6,.3,1,.1),mat(0x52bd49),[1.3,3,0],flower);for(let i=0;i<6;i++){const a=i/6*6.283;const p=mesh(rb(2,2,.6,.3),mat(0xff5fa2),[Math.cos(a)*1.7,9.4+Math.sin(a)*1.7,0],flower);p.rotation.z=a}mesh(rb(1.8,1.8,.9,.3),mat(0xffd23c),[0,9.4,.15],flower);sc.add(flower)}
// cursor
export const cursor=new T.Group();{const s=new T.Shape([[0,0],[0,-17],[4,-13.2],[6.6,-19.4],[9.6,-18.1],[7,-12],[12.4,-12]].map(p=>new T.Vector2(...p)));const g=new T.ExtrudeGeometry(s,{depth:1.6,bevelEnabled:true,bevelSize:.18,bevelThickness:.2});const b=new T.ExtrudeGeometry(s,{depth:1.1,bevelEnabled:true,bevelSize:1,bevelThickness:.3});mesh(g,mat(0xffffff,{e:0xffffff,ei:.35}),[0,0,0],cursor);mesh(b,mat(0x15161c),[0,0,-.1],cursor);sc.add(cursor)}
// selection box
export const selbox=new T.Group();{const m=new T.MeshBasicMaterial({color:0x29b6ff,toneMapped:false});for(let a=0;a<3;a++)for(const i of[-.5,.5])for(const j of[-.5,.5]){const o=new T.Mesh(new T.BoxGeometry(1,1,1),m);o.userData={a,i,j};selbox.add(o)}for(const x of[-.5,.5])for(const y of[-.5,.5])for(const z of[-.5,.5]){const o=new T.Mesh(new T.SphereGeometry(1,12,8),m);o.userData={c:[x,y,z]};selbox.add(o)}selbox.m=m;sc.add(selbox)}
export function select(x,y,z,sx,sy,sz,w=.15,col=0x29b6ff){selbox.visible=true;selbox.position.set(x,y,z);selbox.m.color.set(col);for(const o of selbox.children){const d=o.userData;if(d.c){o.position.set(d.c[0]*sx,d.c[1]*sy,d.c[2]*sz);o.scale.setScalar(w*1.9)}else{const L=[sx,sy,sz];const p=[0,0,0],s=[w,w,w];s[d.a]=L[d.a];const o2=[0,1,2].filter(k=>k!=d.a);p[o2[0]]=d.i*L[o2[0]];p[o2[1]]=d.j*L[o2[1]];o.position.set(...p);o.scale.set(...s)}}}
// door of light
export const door=new T.Group();{const m=new T.MeshBasicMaterial({color:0xfff6d0,toneMapped:false});door.glow=new T.Mesh(new T.PlaneGeometry(5,8),m);door.add(door.glow);const f=mat(0xffc93c,{e:0xffa000,ei:.7,r:.3});mesh(rb(.7,9,1,.15),f,[-2.8,0,0],door);mesh(rb(.7,9,1,.15),f,[2.8,0,0],door);mesh(rb(6.3,.7,1,.15),f,[0,4.5,0],door);mesh(rb(6.3,.7,1,.15),f,[0,-4.4,0],door);
  const tx=cv(512,128,c=>{c.fillStyle='#e0342b';c.font='900 112px Mont';c.textAlign='center';c.fillText('LEAVE',256,104)});const p=new T.Mesh(new T.PlaneGeometry(4.6,1.15),new T.MeshBasicMaterial({map:tx,transparent:true,toneMapped:false,side:T.DoubleSide}));p.position.set(0,.4,.12);door.add(p);
  door.halo=new T.Sprite(new T.SpriteMaterial({map:cv(256,256,c=>{const g=c.createRadialGradient(128,128,0,128,128,128);g.addColorStop(0,'rgba(255,240,180,.95)');g.addColorStop(.35,'rgba(255,210,110,.35)');g.addColorStop(1,'rgba(255,190,80,0)');c.fillStyle=g;c.fillRect(0,0,256,256)}),transparent:true,blending:T.AdditiveBlending,depthWrite:false,fog:false}));door.halo.scale.set(34,34,1);door.halo.position.z=-1.5;door.add(door.halo);sc.add(door)}
// ---- particles
const NB=1600;export const bits=new T.InstancedMesh(new RB(1,1,1,1,.12),mat(0xffffff,{r:.45}),NB);bits.castShadow=true;bits.receiveShadow=true;bits.frustumCulled=false;sc.add(bits);bits.setColorAt(0,new T.Color());let nb=0;const O=new T.Object3D(),C=new T.Color();
export function bit(x,y,z,s,c,rx=0,ry=0,sy=s,sz=s){if(nb>=NB)return;O.position.set(x,y,z);O.rotation.set(rx,ry,0);O.scale.set(s,sy,sz);O.updateMatrix();bits.setMatrixAt(nb,O.matrix);bits.setColorAt(nb,C.set(c));nb++}
export function burst(t,x,y,z,cols,n,sp,up,size,seed=1,grav=16,life=1.4){if(t<0||t>life)return;const r=rng(seed);for(let i=0;i<n;i++){const a=r()*6.283,v=sp*(.3+.7*r()),u=up*(.3+.7*r()),k=r(),q=r();const s=size*(.5+.7*q)*(1-Math.pow(t/life,3));bit(x+Math.cos(a)*v*t,y+u*t-grav*t*t/2,z+Math.sin(a)*v*t,s,cols[i%cols.length],t*k*9,t*q*9)}}
export const crew=new T.InstancedMesh(boxes([[0,3,0,2,2.05,1.1,0x6d7480,.14],[-.52,1,0,.96,2,1.02,0x50565f,.12],[.52,1,0,.96,2,1.02,0x50565f,.12],[-2.1,3.55,0,2.2,.94,.96,0x6d7480,.14],[2.1,3.55,0,2.2,.94,.96,0x6d7480,.14],[0,4.82,0,1.62,1.5,1.5,0xa3abb8,.2],[0,3.1,.56,1.2,.3,.08,0xff3b3b,.02]]),mat(0xffffff,{vc:1,r:.4}),420);crew.castShadow=crew.receiveShadow=true;crew.frustumCulled=false;sc.add(crew);
export function crowd(list){list.forEach((q,i)=>{O.position.set(q[0],q[1],q[2]);O.rotation.set(q[4]||0,q[3]||0,q[5]||0);O.scale.setScalar(1);O.updateMatrix();crew.setMatrixAt(i,O.matrix)});crew.count=Math.min(420,list.length);crew.visible=list.length>0;crew.instanceMatrix.needsUpdate=true}
// ---- sky, clouds, lava
export const SK={top:{value:new T.Color(0x2f8bff)},bot:{value:new T.Color(0xc9ecff)},low:{value:new T.Color(0x9fd4ff)},g:{value:0},st:{value:0},cr:{value:0},tm:{value:0}};
export const sky=new T.Mesh(new T.SphereGeometry(900,40,24),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:SK,vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 d;uniform vec3 top,bot,low;uniform float g,st,cr,tm;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
void main(){vec3 n=normalize(d);float y=n.y;vec3 c=y>0.?mix(bot,top,pow(clamp(y*1.5,0.,1.),.7)):mix(bot,low,clamp(-y*3.,0.,1.));
float az=atan(n.z,n.x),el=asin(clamp(y,-1.,1.));vec2 q=vec2(az,el)*12.;vec2 a=abs(fract(q)-.5);float l=smoothstep(.485,.497,max(a.x,a.y));c=mix(c,vec3(.55,.72,.95),l*g);
vec2 s=vec2(az,el)*70.;vec2 i=floor(s);float r=h(i);float sd=length(fract(s)-.5);c+=st*step(.985,r)*smoothstep(.16*r,.0,sd);
vec2 w=vec2(az*9.,el*14.);vec2 wi=floor(w);float b=h(wi+floor(tm*3.)*7.);c=mix(c,vec3(.02,0.,.03),cr*step(.86,b));c+=cr*vec3(1.,.1,.05)*step(.965,h(wi+floor(tm*5.)*3.+9.));
gl_FragColor=vec4(c,1.);
#include <colorspace_fragment>
}`}));sky.frustumCulled=false;sky.renderOrder=-10;sc.add(sky);
const r0=rng(5);const cl=[];for(let i=0;i<26;i++){const a=r0()*6.28,d=130+r0()*260,x=Math.cos(a)*d,z=Math.sin(a)*d,y=95+r0()*70;for(let j=0;j<5;j++)cl.push([x+(r0()-.5)*44,y+(r0()-.5)*7,z+(r0()-.5)*22,16+r0()*20,7+r0()*7,14+r0()*12,0xffffff,1.6])}
export const clouds=mesh(boxes(cl),mat(0xffffff,{vc:1,r:1,e:0xffffff,ei:.28}),[0,0,0],sc,false);
export const LV={tm:{value:0},hot:{value:1},fogC:{value:new T.Color(0x5a0c0c)},far:{value:420}};
export const lava=new T.Mesh(new T.PlaneGeometry(1400,1400),new T.ShaderMaterial({uniforms:LV,vertexShader:'varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}',fragmentShader:`varying vec3 w;uniform float tm,far;uniform vec3 fogC;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n(p);p=p*2.03+7.;a*=.5;}return s;}
void main(){vec2 p=floor(w.xz*1.0)/1.0*.055;p=mix(p,w.xz*.055,.6);float q=fb(p+vec2(tm*.12,tm*.05));float v=fb(p*1.6+q*2.2+vec2(-tm*.1,tm*.16));vec3 c=mix(vec3(.28,.015,.0),vec3(1.,.16,.01),smoothstep(.25,.5,v));c=mix(c,vec3(1.,.62,.06),smoothstep(.48,.66,v));c=mix(c,vec3(1.,.95,.55),smoothstep(.66,.8,v));
float d=distance(w,cameraPosition);c=mix(c,fogC,smoothstep(far*.35,far,d));gl_FragColor=vec4(c,1.);
#include <colorspace_fragment>
}`}));lava.rotation.x=-Math.PI/2;sc.add(lava);
// ---- city
const pal=[0xff8a5c,0xffc857,0x5cc8ff,0x8fd694,0xc79bff,0xff7fa8,0xf4efe6,0x6fd6c9,0xffa94d];
const win=cv(256,256,(c)=>{c.fillStyle='#fff';c.fillRect(0,0,256,256);for(let i=0;i<2;i++)for(let j=0;j<2;j++){const x=i*128+22,y=j*128+20;c.fillStyle='#d8dde6';c.fillRect(x-6,y-6,96,96);const g=c.createLinearGradient(x,y,x+84,y+84);g.addColorStop(0,'#4a86c4');g.addColorStop(.5,'#8cc6f2');g.addColorStop(1,'#3a6ea8');c.fillStyle=g;c.fillRect(x,y,84,84);c.fillStyle='rgba(255,255,255,.5)';c.beginPath();c.moveTo(x+12,y+84);c.lineTo(x+48,y);c.lineTo(x+62,y);c.lineTo(x+26,y+84);c.fill();c.fillStyle='#f3f5f8';c.fillRect(x+39,y,6,84)}});win.wrapS=win.wrapT=T.RepeatWrapping;
export const world=new T.Group();sc.add(world);export const B=[];
function building(x,z,w,d,h,col,sd){const g=new T.Group();g.position.set(x,0,z);const ge=new T.BoxGeometry(w,h,d);const p=ge.attributes.uv,n=ge.attributes.normal;for(let i=0;i<p.count;i++){const a=Math.abs(n.getX(i))>.5?d:w;if(Math.abs(n.getY(i))>.5)p.setXY(i,.02,.02);else p.setXY(i,p.getX(i)*Math.round(a/8),p.getY(i)*Math.round(h/8))}ge.translate(0,h/2,0);
  mesh(ge,mat(col,{map:win,wave:'uR',r:.5}),[0,0,0],g);const r=rng(sd),c=new T.Color(col),dk='#'+c.clone().multiplyScalar(.72).getHexString();const L=[[0,h+.5,0,w+1,1,d+1,dk,.2],[0,.6,0,w+.6,1.2,d+.6,0x5b616d,.1]];
  const sx=x<0?1:-1;L.push([sx*(w/2+.9),4.6,0,2,.5,d*.8,[0xe84545,0x2fa36b,0x3f7fe0,0xf0a020][sd%4],.12],[sx*(w/2+.1),2.3,0,.4,4,3,0x39404d,.08],[sx*(w/2+.12),2.5,d*.28,.3,2.8,d*.26,0xa9dcff,.05],[sx*(w/2+.12),2.5,-d*.28,.3,2.8,d*.26,0xa9dcff,.05]);
  if(r()>.4)L.push([w*.2*(r()-.5),h+2.6,d*.2,3.5,3.4,3.5,0x9a6a42,.3],[0,h+4.6,d*.2,3,.8,3,0x7a4f2e,.2]);L.push([-w*.22,h+1.9,-d*.24,3,2,2.6,0xc9ced8,.15]);if(r()>.6)L.push([w*.3,h+6,-d*.3,.4,11,.4,0x8b93a1,.05],[w*.3,h+11.7,-d*.3,.9,.9,.9,0xff3b3b,.2]);
  mesh(boxes(L),mat(0xffffff,{vc:1,wave:'uR'}),[0,0,0],g);world.add(g);const b={g,x,z,w,d,h,col};B.push(b);return b}
{const r=rng(11);let k=0;for(const s of[-1,1])for(let z=-112;z<=112;z+=23){if(Math.abs(z)<9)continue;if(z>8&&z<38)continue;const w=17+r()*4;building(s*(12+w/2),z,w,18,Math.round((18+r()*34)/8)*8,pal[k%9],k);k++}
 for(const s of[-1,1])for(const X of[50,76])for(let z=-108;z<=108;z+=27){building(s*X,z,19,20,Math.round((22+r()*48)/8)*8,pal[(k*4+2)%9],k);k++}}
const grass=cv(128,128,c=>{c.fillStyle='#74cf5a';c.fillRect(0,0,128,128);c.fillStyle='#69c351';c.fillRect(0,0,64,64);c.fillRect(64,64,64,64);for(const[x,y]of[[32,32],[96,96],[96,32],[32,96]]){c.fillStyle='rgba(0,60,0,.16)';c.beginPath();c.arc(x+3,y+4,17,0,7);c.fill();c.fillStyle='rgba(255,255,255,.2)';c.beginPath();c.arc(x,y,17,0,7);c.fill()}});grass.wrapS=grass.wrapT=T.RepeatWrapping;grass.repeat.set(56,64);
export const ground=mesh(new T.PlaneGeometry(224,256),mat(0xffffff,{map:grass,wave:'uR',r:.7}),[0,0,0],world);ground.rotation.x=-Math.PI/2;ground.castShadow=false;
export const slab=mesh(boxes([[0,-3.2,0,224,6,256,0x8a5a34],[0,-9,0,210,6,240,0x74492a],[0,-15,0,180,8,205,0x5f3b22],[0,-24,0,120,12,140,0x4b2f1c]]),mat(0xffffff,{vc:1,wave:'uR',r:.9}),[0,0,0],world);
{const L=[[0,.06,0,14,.12,256,0x474c58],[0,.05,0,224,.12,14,0x474c58]];for(const s of[-1,1]){for(const q of[-1,1]){L.push([s*9.5,.22,q*67.5,5,.44,121,0xd9d4c9],[s*67.5,.22,q*9.5,121,.44,5,0xd9d4c9])}}for(let z=-122;z<125;z+=8)if(Math.abs(z)>12)L.push([0,.14,z,.6,.06,4,0xfff3b0]);for(let x=-106;x<110;x+=8)if(Math.abs(x)>12)L.push([x,.13,0,4,.06,.6,0xfff3b0]);for(const s of[-1,1])for(let i=-3;i<4;i++)L.push([i*1.9,.15,s*9.4,1,.06,3.2,0xffffff],[s*9.4,.15,i*1.9,3.2,.06,1,0xffffff]);
 mesh(boxes(L),mat(0xffffff,{vc:1,wave:'uR',r:.85}),[0,0,0],world)}
export const pad=new T.Group();{mesh(boxes([[0,.3,0,9,.5,9,0xe9edf5,.12],[0,.6,0,7.6,.3,7.6,0x36a6ff,.08]]),mat(0xffffff,{vc:1}),[0,0,0],pad);const s=new T.Shape();for(let i=0;i<10;i++){const a=i/10*6.283+Math.PI/2,r=i%2?1.25:2.9;s[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}const m=mesh(new T.ExtrudeGeometry(s,{depth:.15,bevelEnabled:false}),mat(0xffffff,{e:0xffffff,ei:.3}),[0,.72,0],pad);m.rotation.x=-Math.PI/2;world.add(pad)}
const TR=[],r3=rng(8),LP=[];for(const s of[-1,1])for(let z=-116;z<118;z+=11.5){if(Math.abs(z)<13)continue;(Math.round(z/11.5)%2?TR:LP).push([s*9.8,z])}
const tb=[],lb=[],car=[];const tree=(x,z,k=1)=>tb.push([x,2*k,z,1*k,4*k,1*k,0x8a5a34,.1],[x,5.2*k,z,4.6*k,3*k,4.6*k,0x3fa845,.4],[x,7.4*k,z,3.4*k,2.4*k,3.4*k,0x55c455,.4],[x,9*k,z,1.9*k,1.6*k,1.9*k,0x74dd66,.3]);
TR.forEach(([x,z])=>tree(x,z,.8+r3()*.35));for(let i=0;i<46;i++){const s=i%2?1:-1;tree(s*(94+r3()*14),-118+r3()*236,.9+r3()*.5)}
LP.forEach(([x,z])=>lb.push([x,4.5,z,.4,9,.4,0x39404d,.05],[x-Math.sign(x)*1.2,9,z,2.8,.35,.5,0x39404d,.05],[x-Math.sign(x)*2.3,8.7,z,1.1,.35,.8,0xfff2b0,.08]));
const cc=[0xe84545,0xf2c230,0x3f7fe0,0xf4f4f6,0x33b58a];[[-4,-34],[4,-60],[-4,58],[4,84],[4,-96]].forEach(([x,z],i)=>{const c=cc[i];lb.push([x,1.25,z,3.6,1.2,7.4,c,.3],[x,2.35,z-.3,3.2,1.3,3.9,0x9fd6ff,.3],[x,3,z-.3,3.1,.25,3.4,c,.1]);for(const a of[-1.6,1.6])for(const b of[-2.3,2.3])lb.push([x+a,.7,z+b,.7,1.4,1.4,0x22252c,.3]);lb.push([x-1.1,1.4,z+3.7,.8,.4,.2,0xfff6c8,.05],[x+1.1,1.4,z+3.7,.8,.4,.2,0xfff6c8,.05])});
export const trees=mesh(boxes(tb),mat(0xffffff,{vc:1,wave:'uT',r:.6}),[0,0,0],world),lamps=mesh(boxes(lb),mat(0xffffff,{vc:1,wave:'uR'}),[0,0,0],world);
// landmarks: school (-x) and park (+x)
export const school=new T.Group();{const L=[[0,7,0,22,14,20,0xe8a04c,.2],[0,14.5,0,23.4,1.2,21.4,0xb5502f,.2],[8,11.5,0,8,23,9,0xf0b264,.2],[8,24,0,9.4,1.4,10.4,0xb5502f,.2],[8,29,0,.4,9,.4,0xc9ced8,.05],[8,31.6,2,.2,3,4.4,0x3f7fe0,.05],[12.2,2.8,0,.5,5.6,5,0x7a3a22,.1],[12.4,18.5,0,.4,5,5,0xfffdf4,.4],[12.7,19.2,0,.2,1.9,.35,0x22252c],[12.7,18.5,.7,.2,.35,1.6,0x22252c]];for(const z of[-7,7])for(const y of[4,10])L.push([11.1,y,z,.3,3.4,4,0x9fd6ff,.1]);mesh(boxes(L),mat(0xffffff,{vc:1,wave:'uR'}),[0,0,0],school);const s=mesh(new T.PlaneGeometry(9,2.2),mat(0xffffff,{map:cv(512,128,c=>{c.fillStyle='#b5502f';c.fillRect(0,0,512,128);c.fillStyle='#fff';c.font='900 92px Mont';c.textAlign='center';c.fillText('SCHOOL',256,98)}),wave:'uR'}),[12.35,8.2,0],school,false);s.rotation.y=Math.PI/2;school.position.set(-25,0,24);world.add(school)}
export const park=new T.Group();{const L=[[0,.3,0,24,.5,24,0x8fe06a,.1],[0,1,6,6,1.2,6,0x49b8ff,.3],[0,.7,6,7.4,1,7.4,0xd9d4c9,.3],[0,2.4,6,1,3,1,0xe9edf5,.2],[-6,4.6,-4,.6,9,.6,0xe84545,.1],[-6,4.6,4,.6,9,.6,0xe84545,.1],[-6,9,0,.6,.6,9,0xe84545,.1],[-6,5.4,-1.6,.15,7,.15,0x555],[-6,5.4,.4,.15,7,.15,0x555],[-6,2,-.6,1.2,.3,2.4,0xf2c230,.08],[5,3.6,-5,4,.5,4,0xf2c230,.1],[3.3,1.8,-5,.4,3.6,.4,0x3f7fe0],[6.7,1.8,-5,.4,3.6,.4,0x3f7fe0],[5,2,-1,2.4,.4,6,0xff7fa8,.1]];mesh(boxes(L),mat(0xffffff,{vc:1,wave:'uR'}),[0,0,0],park);const t=[];for(const[x,z]of[[-9,9],[9,9],[9,-9],[-9,-9]]){t.push([x,2,z,1,4,1,0x8a5a34,.1],[x,5.4,z,4.6,3.4,4.6,0x3fa845,.4],[x,7.8,z,3.2,2.4,3.2,0x55c455,.4])}mesh(boxes(t),mat(0xffffff,{vc:1,wave:'uT'}),[0,0,0],park);park.position.set(26,0,24);world.add(park)}
// ---- loose platforms (white, falling) and climb platforms
const pg=rb(6,2,6,.25);export const plats=[...Array(26)].map((_,i)=>mesh(pg,mat(0xffffff,{r:.5}),[0,0,0]));
export function plat(i,x,y,z,c,o={}){const p=plats[i];p.visible=true;p.position.set(x,y,z);p.rotation.set(o.rx||0,o.ry||0,o.rz||0);p.scale.set(o.sx??o.s??1,o.sy??o.s??1,o.sz??o.s??1);p.material.color.set(c)}
export const nine=new T.Group();{const c=[0xff5c5c,0xffc93c,0x3fbf6a,0x3f9bff,0xf4f4f6,0xb06bff,0xff8a3c,0x36cfc9,0xff6fae];for(let i=0;i<9;i++){const m=mesh(rb(2.3,2.3,2.3,.22,3),mat(c[i]),[(i%3-1)*2.34,-1.15,((i/3|0)-1)*2.34],nine)}sc.add(nine)}
// ---- bedroom
export const room=new T.Group();export const scr={c:document.createElement('canvas')};scr.c.width=1024;scr.c.height=600;scr.t=new T.CanvasTexture(scr.c);scr.t.colorSpace=T.SRGBColorSpace;scr.t.anisotropy=8;
{const L=[[0,-.25,0,26,.5,22,0x9c6b45],[0,9,-11,26,18,.6,0x4f6aa8],[-13,9,0,.6,18,22,0x46609c],[0,.5,-10.6,26,1,.3,0xe9edf5],[-12.6,.5,0,.3,1,22,0xe9edf5],
 [0,3.9,-8.2,11,.5,4.6,0xd9a066,.1],[-4.9,1.9,-8.2,.6,3.8,4,0xb97f48,.08],[4.2,1.9,-8.2,2.2,3.8,4,0xb97f48,.08],[4.2,2.8,-6.1,1.8,1,.2,0xe9edf5,.05],[4.2,1.4,-6.1,1.8,1,.2,0xe9edf5,.05],
 [0,4.35,-9,3,.3,1.6,0x22252c,.08],[0,5.2,-9.4,.8,1.6,.4,0x22252c,.08],[0,7.4,-9.2,7.4,4.6,.5,0x22252c,.15],[0,4.3,-6.9,4.4,.25,1.3,0x33384a,.08],[3,4.3,-6.9,.7,.3,1,0xe84545,.12],
 [-4.4,5,-8.8,.4,1.6,.4,0xf2c230,.08],[-4.4,6.4,-8.8,1.8,1.3,1.8,0xffe39a,.2],
 [9,1.2,-5.5,7,1.8,11,0x7a5233,.15],[9,2.5,-5.5,6.6,1.2,10.6,0xf4f4f6,.35],[9,2.75,-3.6,6.9,1.3,7,0xff7a1a,.35],[9,3.5,-9.4,4.6,1,2.2,0xffffff,.4],[9,3.6,-10.6,7.4,5,.5,0x7a5233,.15],
 [1,.1,1.6,9,.15,7,0x7ec8ff,.05],[1,.14,1.6,7.4,.15,5.4,0xffffff,.05],[1,.18,1.6,5.8,.15,3.8,0x7ec8ff,.05],
 [-9.6,6.4,-10.5,5,.4,1.6,0xd9a066,.08],[-11,7.4,-10.4,.7,1.8,1.1,0xe84545,.08],[-10.1,7.3,-10.4,.7,1.6,1.1,0x3fbf6a,.08],[-9.3,7.5,-10.4,.7,2,1.1,0xf2c230,.08],[-8.1,7.2,-10.4,1.2,1.2,1.2,0xb06bff,.2]];
 mesh(boxes(L),mat(0xffffff,{vc:1,r:.6}),[0,0,0],room);
 const wt=cv(512,512,c=>{const g=c.createLinearGradient(0,0,0,512);g.addColorStop(0,'#0b1440');g.addColorStop(1,'#2b3f86');c.fillStyle=g;c.fillRect(0,0,512,512);c.fillStyle='#fff';for(let i=0;i<50;i++)c.fillRect(h1(i)*512,h1(i+90)*380,4,4);c.fillStyle='#fff6cf';c.fillRect(330,70,90,90);c.fillStyle='#0d1230';for(let i=0;i<9;i++)c.fillRect(i*60,512-60-h1(i+7)*120,54,300);c.fillStyle='#ffd76a';for(let i=0;i<24;i++)c.fillRect((i*61)%512,440+((i*37)%60),9,11)});
 const w=mesh(new T.PlaneGeometry(6,6),new T.MeshBasicMaterial({map:wt}),[9,11,-10.65],room,false);mesh(boxes([[0,0,0,.25,6,.2,0xf4f4f6],[0,0,0,6,.25,.2,0xf4f4f6],[0,3.1,0,6.6,.4,.4,0xf4f4f6],[0,-3.1,0,6.8,.5,.9,0xf4f4f6],[3.1,0,0,.4,6.4,.4,0xf4f4f6],[-3.1,0,0,.4,6.4,.4,0xf4f4f6]]),mat(0xffffff,{vc:1}),[9,11,-10.55],room);
 const po=mesh(new T.PlaneGeometry(4,5),mat(0xffffff,{map:cv(256,320,c=>{c.fillStyle='#ff7a1a';c.fillRect(0,0,256,320);c.fillStyle='#ffd23c';c.beginPath();c.arc(128,130,80,0,7);c.fill();c.fillStyle='#1b1420';c.fillRect(70,240,116,14);c.fillRect(90,266,76,14);c.fillStyle='#fff';c.font='900 100px Mont';c.textAlign='center';c.fillText('GG',128,166)})}),[-12.65,10.5,-5],room,false);po.rotation.y=Math.PI/2;
 scr.m=new T.Mesh(new T.PlaneGeometry(6.8,4),new T.MeshBasicMaterial({map:scr.t,toneMapped:false}));scr.m.position.set(0,7.4,-8.93);room.add(scr.m);sc.add(room)}
export const glass=new T.Group();{mesh(rb(.95,1.5,.95,.12),new T.MeshStandardMaterial({color:0xdff3ff,transparent:true,opacity:.35,roughness:.08}),[0,.75,0],glass);mesh(rb(.78,1,.78,.1),mat(0x4fb6ff,{r:.1,e:0x1c70c0,ei:.35}),[0,.6,0],glass);room.add(glass)}
// front door wall (used at the end): wall at z=11 looking from inside; door hinge
export const fd=new T.Group();{mesh(boxes([[-8.2,9,0,9.6,18,.6,0x4f6aa8],[8.2,9,0,9.6,18,.6,0x4f6aa8],[0,14.5,0,7,7,.6,0x4f6aa8],[-3.5,5.5,0,.6,11,1,0xf4f4f6,.05],[3.5,5.5,0,.6,11,1,0xf4f4f6,.05],[0,11,0,7.6,.6,1,0xf4f4f6,.05]]),mat(0xffffff,{vc:1}),[0,0,0],fd);fd.leaf=new T.Group();fd.leaf.position.set(-3.2,0,0);mesh(boxes([[3.2,5.4,0,6.3,10.7,.45,0xc0703a,.08],[3.2,7.8,.2,4.4,4,.2,0xa85e2e,.08],[3.2,2.8,.2,4.4,3.6,.2,0xa85e2e,.08],[3.2,7.8,-.2,4.4,4,.2,0xa85e2e,.08],[3.2,2.8,-.2,4.4,3.6,.2,0xa85e2e,.08],[5.7,5.2,.4,.5,.5,.6,0xffd23c,.15],[5.7,5.2,-.4,.5,.5,.6,0xffd23c,.15]]),mat(0xffffff,{vc:1}),[0,0,0],fd.leaf);fd.add(fd.leaf);sc.add(fd)}
export const tag=new T.Sprite(new T.SpriteMaterial({map:cv(512,128,c=>{c.fillStyle='rgba(15,20,40,.75)';c.beginPath();c.roundRect(6,14,500,100,30);c.fill();c.fillStyle='#fff';c.font='900 68px Mont';c.textAlign='center';c.fillText('NPC #7',256,88)}),transparent:true,depthTest:false}));tag.scale.set(4,1,1);sc.add(tag);
// ---- frame reset + camera
const ALL=[hero.g,seven.g,chair,hammer,tbox,flower,cursor,selbox,door,crew,lava,nine,room,fd,tag,...plats];
export function reset(){nb=0;for(const o of ALL)o.visible=false;crew.count=0;world.visible=true;clouds.visible=true;clouds.position.set(0,0,0);pad.visible=true;pad.position.set(0,0,0);pad.scale.setScalar(1);for(const o of[ground,slab,trees,lamps,school,park])o.visible=true;school.position.set(-25,0,24);park.position.set(26,0,24);school.scale.setScalar(1);park.scale.setScalar(1);school.rotation.set(0,0,0);park.rotation.set(0,0,0);
  for(const b of B){b.g.visible=true;b.g.position.set(b.x,0,b.z);b.g.rotation.set(0,0,0);b.g.scale.setScalar(1)}
  U.uR.value=0;U.uT.value=0;U.uC.value.set(0,0,0);day();cam.up.set(0,1,0);cam.near=.15;pt.intensity=0;pt2.intensity=0;chair.scale.setScalar(1);chair.rotation.set(0,0,0);hammer.scale.setScalar(1);hammer.rotation.set(0,0,0);tbox.scale.setScalar(1);tbox.rotation.set(0,0,0);cursor.scale.setScalar(1);cursor.rotation.set(0,0,0);flower.scale.setScalar(1);door.scale.setScalar(1);door.rotation.set(0,0,0);nine.position.set(0,0,0);nine.rotation.set(0,0,0);nine.scale.setScalar(1);nine.children.forEach((m,i)=>{m.position.set((i%3-1)*2.34,-1.15,((i/3|0)-1)*2.34);m.rotation.set(0,0,0);m.visible=true});fd.leaf.rotation.y=0;fd.position.set(0,0,0);fd.rotation.set(0,0,0);glass.visible=true;glass.position.set(-2.6,4.15,-6.9);tag.material.opacity=1}
const col=(u,c)=>u.value.set(c);
export function skyc(t,b,l,g=0,st=0,cr=0){col(SK.top,t);col(SK.bot,b);col(SK.low,l);SK.g.value=g;SK.st.value=st;SK.cr.value=cr}
export function light(sc_,si,h1c,h2c,hi,dir=[.55,1,.45]){sun.color.set(sc_);sun.intensity=si;hemi.color.set(h1c);hemi.groundColor.set(h2c);hemi.intensity=hi;sun.D=dir}
export function fog(c,a,b){sc.fog.color.set(c);sc.fog.near=a;sc.fog.far=b}
export function day(){skyc(0x2583ff,0xbfe8ff,0x8fcfff);light(0xfff0d2,3.1,0xcfe6ff,0x8fae7a,1.1);fog(0xbfe4ff,150,560);clouds.material.color.set(0xffffff);clouds.material.emissiveIntensity=.28;sc.environmentIntensity=.38}
export function white(k=1){skyc(0xf2f6fc,0xffffff,0xe6edf6,1*k);light(0xffffff,2.5,0xe8f1ff,0xa9bcd8,.72);fog(0xf4f8fd,120,480);clouds.visible=false;U.uR.value=900;U.uT.value=900}
export function red(cr=.5){skyc(0x2a0410,0xc2261c,0x5a0c0c,0,0,cr);light(0xffa27a,2.6,0xff8a70,0xff5a1c,1.35,[.5,1,.7]);fog(0x7a1410,90,430);clouds.material.color.set(0x7a1f24);clouds.material.emissiveIntensity=.04;sc.environmentIntensity=.28;LV.fogC.value.set(0x7a1410)}
export function dusk(){skyc(0x3b2a8c,0xff9d6b,0xc56a86);light(0xffc08a,2.9,0xc9b0ff,0xb07a6a,1.0,[.9,.55,.3]);fog(0xe79a86,140,520);clouds.material.color.set(0xffc2a8)}
export function night(mon=1){world.visible=false;clouds.visible=false;room.visible=true;skyc(0x05070f,0x0a1024,0x05070f);light(0xa9bfff,.75,0x7088c8,0x403048,.62,[.7,1,.65]);fog(0x000000,200,900);sc.environmentIntensity=.12;pt.position.set(0,7.4,-6.4);pt.color.set(0x9fd0ff);pt.intensity=70*mon;pt2.position.set(-4.4,7.6,-7.6);pt2.color.set(0xffc97a);pt2.intensity=38}
export function lavaAt(y){lava.visible=true;lava.position.y=y}
export function cam3(p,q,f=45,sh=0,T_=0,roll=0,ext=48){cam.fov=VERT||VF.lk?2*Math.atan(Math.tan(f*Math.PI/360)*(VERT?VF.k:VF.lk))*180/Math.PI:f;const s=sh;cam.position.set(p[0]+noise(T_*1.1,1)*.05+noise(T_*22,4)*s,p[1]+noise(T_*1.3,2)*.05+noise(T_*24,5)*s,p[2]+noise(T_*1.2,3)*.05);cam.lookAt(q[0]+noise(T_*20,6)*s*.5,q[1]+noise(T_*21,7)*s*.5,q[2]);if(VERT){cam.rotateY(-VF.px*Math.PI/180);cam.rotateX(VF.py*Math.PI/180)}if(roll)cam.rotateZ(roll);cam.updateProjectionMatrix();cam.updateMatrixWorld();
  sun.target.position.set(...q);const D=sun.D||[.55,1,.45],L=Math.hypot(...D);sun.position.set(q[0]+D[0]/L*200,q[1]+D[1]/L*200,q[2]+D[2]/L*200);const c=sun.shadow.camera;if(c.right!==ext){c.left=-ext;c.right=ext;c.top=ext;c.bottom=-ext;c.near=20;c.far=420;c.updateProjectionMatrix()}sky.position.copy(cam.position)}
export const V3=(a,b,u)=>a.map((x,i)=>lerp(x,b[i],u));
export function proj(x,y,z){const v=new T.Vector3(x,y,z).project(cam);return[(v.x+1)*W/2,(1-v.y)*H/2,v.z<1]}
export function flush(){bits.count=nb;bits.visible=nb>0;bits.instanceMatrix.needsUpdate=true;bits.instanceColor.needsUpdate=true}
