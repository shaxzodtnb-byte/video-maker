import * as THREE from './three.module.js';
const W=1080,H=1920,S=window.SHOW,L=Object.fromEntries(S.lines.map(l=>[l.id,l]));
const E=i=>L[i].at,Z=i=>L[i].end,V3=(x,y,z)=>new THREE.Vector3(x,y,z);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k,sm=k=>{k=cl(k);return k*k*(3-2*k)},ramp=(t,a,d)=>sm((t-a)/d);
const back=k=>{k=cl(k);const c=1.9;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)},bump=(t,a,d)=>{const k=(t-a)/d;return k<=0||k>=1?0:Math.sin(Math.PI*k)};
let seed=7;const rnd=()=>{seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296},rr=(a,b)=>a+(b-a)*rnd();
const hash=n=>{const x=Math.sin(n*127.1+3.7)*43758.5453;return x-Math.floor(x)};

const R=new THREE.WebGLRenderer({canvas:document.getElementById('c'),antialias:true,preserveDrawingBuffer:true});
R.setPixelRatio(1);R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.18;
const sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(32,W/H,.1,400);sc.fog=new THREE.Fog(0x27387c,18,75);

// ---------- materials: a soft velvet edge on everything
const uT={value:0};
function M(color,o={}){const m=new THREE.MeshStandardMaterial({color,roughness:o.r??.75,metalness:0,emissive:o.e??0,emissiveIntensity:o.ei??1,transparent:!!o.op,opacity:o.op??1,side:o.side??THREE.FrontSide,map:o.map??null,vertexColors:!!o.vc});
  const rc=new THREE.Color(o.rim??0x8fb4ff),rs=o.rs??.5;
  m.onBeforeCompile=s=>{s.uniforms.uRim={value:rc};s.uniforms.uRs={value:rs};s.fragmentShader='uniform vec3 uRim;uniform float uRs;\n'+s.fragmentShader.replace('#include <opaque_fragment>','float fz=pow(1.-clamp(dot(normalize(normal),normalize(vViewPosition)),0.,1.),2.6);outgoingLight+=uRim*fz*uRs*(.35+.65*clamp(normal.y*.5+.5,0.,1.));\n#include <opaque_fragment>');};
  m.customProgramCacheKey=()=>'rim';return m}
const sph=new THREE.SphereGeometry(1,40,28),sphL=new THREE.SphereGeometry(1,18,12);
function ball(p,mat,x,y,z,a,b=a,c=a,lo){const m=new THREE.Mesh(lo?sphL:sph,mat);m.position.set(x,y,z);m.scale.set(a,b,c);m.castShadow=true;m.receiveShadow=true;p.add(m);return m}
const G=(p,x=0,y=0,z=0)=>{const g=new THREE.Group();g.position.set(x,y,z);p.add(g);return g};
// fluff: short tufts standing on an ellipsoid
const tuftG=new THREE.ConeGeometry(.5,1,5,1);tuftG.translate(0,.36,0);{const n=tuftG.attributes.normal,v=V3();for(let i=0;i<n.count;i++){v.fromBufferAttribute(n,i).multiplyScalar(.22).add(V3(0,1,0)).normalize();n.setXYZ(i,v.x,v.y,v.z)}}
function fluff(p,n,c,[a,b,d],col,len,wid,skip,droop=.85){n=Math.round(n*1.5);const m=new THREE.InstancedMesh(tuftG,M(0xffffff,{r:.95,rs:.2}),n),q=new THREE.Quaternion(),o=new THREE.Matrix4(),up=V3(0,1,0),cc=new THREE.Color(),base=new THREE.Color(col);let k=0,acc=0;const at_=(i,N)=>{const y=1-2*(i+.5)/N,f=i*2.39996,q=Math.sqrt(1-y*y);return V3(q*Math.cos(f),y,q*Math.sin(f))};for(let i=0;i<500;i++)if(!skip||!skip(at_(i,500)))acc++;const tot=Math.floor(n*500/Math.max(1,acc));
  for(let i=0;k<n&&i<tot;i++){const y=1-2*(i+.5)/tot,f=i*2.39996,r=Math.sqrt(Math.max(0,1-y*y)),v=V3(r*Math.cos(f),y,r*Math.sin(f));if(skip&&skip(v))continue;
    const pos=V3(v.x*a,v.y*b,v.z*d),nn=V3(v.x/a,v.y/b,v.z/d).normalize(),dir=nn.clone().add(V3(rr(-.25,.25),-droop+rr(-.2,.2),rr(-.25,.25))).normalize();q.setFromUnitVectors(up,dir);
    const s=rr(.75,1.25);o.compose(pos,q,V3(wid*s*.8,len*s*1.02,wid*s*.8));m.setMatrixAt(k,o);cc.copy(base).offsetHSL(rr(-.012,.012),0,rr(-.05,.05));m.setColorAt(k,cc);k++}
  m.count=k;m.position.set(...c);m.castShadow=true;m.receiveShadow=true;m.frustumCulled=false;p.add(m);return m}

// ---------- eyes that look, blink and change size
function irisTex(c1,c2){const c=document.createElement('canvas');c.width=1024;c.height=512;const g=c.getContext('2d');g.fillStyle='#fffdf6';g.fillRect(0,0,1024,512);const R0=150;let q=g.createRadialGradient(256,276,20,256,256,R0);q.addColorStop(0,c1);q.addColorStop(.75,c2);q.addColorStop(1,'#151126');g.fillStyle=q;g.beginPath();g.arc(256,256,R0,0,7);g.fill();g.fillStyle='#0d0a18';g.beginPath();g.arc(256,256,92,0,7);g.fill();const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t}
const white=new THREE.MeshBasicMaterial({color:0xffffff,fog:false}),hemi=new THREE.SphereGeometry(1,32,16,0,Math.PI*2,0,Math.PI/2);
function eye(p,x,y,z,r,tex,lidM,out=0){const g=G(p,x,y,z);g.rotation.y=out;const b=G(g);const m=new THREE.Mesh(sph,new THREE.MeshStandardMaterial({map:tex,roughness:.16,emissive:0xffffff,emissiveMap:tex,emissiveIntensity:.22}));m.scale.setScalar(r);b.add(m);
  const h=new THREE.Mesh(sphL,white);h.position.set(-r*.3,r*.36,r*.87);h.scale.set(r*.17,r*.17,r*.07);g.add(h);const h2=new THREE.Mesh(sphL,white);h2.position.set(r*.26,-r*.22,r*.94);h2.scale.set(r*.08,r*.08,r*.04);g.add(h2);
  const u=new THREE.Mesh(hemi,lidM),d=new THREE.Mesh(hemi,lidM);u.scale.setScalar(r*1.07);d.scale.setScalar(r*1.06);g.add(u,d);
  return{g,set(lx,ly,close,size=1,low=0){b.rotation.set(-ly,lx,0);u.rotation.x=mix(-.62,1.45,close);d.rotation.x=Math.PI+mix(.75,-.1,Math.max(low,close*.4));g.scale.setScalar(size);h.visible=h2.visible=close<.55}}}
const blink=(t,k)=>{const p=3.1+k*.7,a=(t+k*1.3)%p;return Math.max(0,1-Math.abs(a-.08)/.08)};
const mouthAt=(w,t)=>{const f=cl(t,0,S.total)*30,i=Math.floor(f),m=S.mouth[w];return mix(m[i]||0,m[i+1]||0,f-i)};
const mouthM=new THREE.MeshStandardMaterial({color:0x5a1226,roughness:.6}),tongueM=M(0xff6f86,{rs:.2});
function smile(p,x,y,z,r,w,col,arc=2.2){const m=new THREE.Mesh(new THREE.TorusGeometry(r,w,8,24,arc),M(col,{rs:.1}));m.position.set(x,y,z);m.rotation.z=Math.PI+(Math.PI-arc)/2;p.add(m);return m}

// ---------- Pip, a young owl
function mkPip(){const g=G(sc),b=G(g,0,.0,0),teal=M(0x2fa8b8,{r:.95}),cream=M(0xffe9c4,{r:.95}),org=M(0xff9a2e,{r:.5,rs:.25});
  ball(b,teal,0,.72,0,.6,.66,.55);fluff(b,2300,[0,.72,0],[.59,.65,.54],0x35b3c2,.15,.085,v=>(v.z>.6&&v.y>-.8&&v.y<-.02&&Math.abs(v.x)<.5)||(v.y>.42&&v.z>-.1));
  ball(b,cream,0,.5,.14,.42,.42,.44);fluff(b,600,[0,.5,.14],[.42,.42,.44],0xffe6bd,.1,.07,v=>v.z<.3||v.y>.3);
  const hd=G(b,0,1.1,.02);
  ball(hd,teal,0,0,0,.6,.5,.52);fluff(hd,2000,[0,0,0],[.6,.5,.52],0x3bbccb,.14,.08,v=>v.z>.5&&v.y<.5);
  for(const s of[-1,1]){ball(hd,cream,s*.235,.0,.29,.29,.31,.23);for(let i=0;i<5;i++){const c=new THREE.Mesh(tuftG,M(i%2?0x1f8c9f:0x49cbd6,{r:.95}));c.position.set(s*(.36+i*.025),.36-i*.02,0);c.rotation.set(rr(-.2,.2),0,-s*(.35+i*.17));c.scale.set(.12,.36-i*.035,.1);c.castShadow=true;hd.add(c)}}
  const tx=irisTex('#ffd65a','#d97a12'),el=eye(hd,-.225,.02,.4,.215,tx,teal,-.12),er=eye(hd,.225,.02,.4,.215,tx,teal,.12);
  const brow=[-1,1].map(s=>{const m=ball(hd,M(0x17707f),s*.23,.3,.5,.12,.028,.035,1);return m});
  const bk=G(hd,0,-.1,.56),up=new THREE.Mesh(new THREE.ConeGeometry(.1,.24,20),org);up.rotation.x=1.95;up.scale.set(1,1,.75);up.position.set(0,0,.05);bk.add(up);const jaw=G(bk,0,-.045,-.04);ball(jaw,mouthM,0,-.012,.05,.085,.02,.09,1);const lo=ball(jaw,org,0,-.035,.06,.085,.035,.1,1);ball(jaw,tongueM,0,0,.07,.045,.014,.055,1);
  const wing=s=>{const w=G(b,s*.55,.86,.02);ball(w,teal,0,-.24,0,.1,.32,.21);fluff(w,420,[0,-.24,0],[.1,.32,.21],0x2796a8,.12,.08);for(let i=0;i<3;i++)ball(w,M(0x1d8294),0,-.5+i*.02,.1-i*.1,.05,.12,.07,1);return w},wl=wing(-1),wr=wing(1);
  const ft=[-1,1].map(s=>{const f=G(g,s*.24,.06,.16);for(let i=-1;i<2;i++)ball(f,org,i*.085,0,.08-.03*Math.abs(i),.05,.055,.13,1);return f});
  // detective things
  const hat=G(hd,0,.4,.03);const red=M(0xd8443c),dk=M(0x8c2230);const cap=new THREE.Mesh(hemi,red);cap.scale.set(.36,.3,.36);cap.castShadow=true;hat.add(cap);ball(hat,dk,0,.02,.3,.25,.035,.2);ball(hat,dk,0,.02,-.3,.25,.035,.2);const bd=new THREE.Mesh(new THREE.TorusGeometry(.355,.035,10,40),M(0xffd166));bd.rotation.x=Math.PI/2;bd.position.y=.04;hat.add(bd);ball(hat,M(0xffd166),0,.32,0,.06);
  const mag=G(sc);const ring=new THREE.Mesh(new THREE.TorusGeometry(.27,.035,14,48),M(0xffc247,{r:.3}));mag.add(ring);const gl=new THREE.Mesh(new THREE.CircleGeometry(.26,40),new THREE.MeshBasicMaterial({color:0xcfeaff,transparent:true,opacity:.16,depthWrite:false}));mag.add(gl);const hn=new THREE.Mesh(new THREE.CapsuleGeometry(.04,.3,6,12),M(0x7a3b22));hn.position.y=-.47;mag.add(hn);ring.castShadow=true;
  return{g,b,hd,wl,wr,hat,mag,ft,pose(t,o={}){const m=mouthAt('pip',t),br=Math.sin(t*2.6)*.012;b.scale.set(1-br*.6-(o.sq||0)*-.16,1+br+m*.02-(o.sq||0)*.2,1-br*.6+(o.sq||0)*.16);
    {const n=o.nod||0;hd.rotation.set(Math.min(n,.2)-m*.09,o.turn||0,(o.tilt||0)+Math.sin(t*1.7)*.025);hd.position.y=1.1+Math.max(0,n)*.22;hd.position.z=.02+Math.max(0,n)*.2}b.rotation.set(o.lean||0,0,Math.sin(t*1.3)*.015);
    jaw.rotation.x=.05+m*.75+(o.gape||0)*.7;bk.scale.setScalar(1+.12*m);
    const c=o.close??0,bl=Math.max(blink(t,.2),c),e=1+(o.wide||0)*.13;el.set(o.lx||0,o.ly||0,bl,e*(o.bigL||1),o.low||0);er.set(o.lx||0,o.ly||0,bl,e*(o.bigR||1),o.low||0);
    brow.forEach((q,i)=>{q.position.y=.265+(o.brow??0)*.03+(o.wide||0)*.03;q.rotation.z=(i?-1:1)*(o.ang||0)});
    wl.rotation.set(o.wlx||0,0,-(.16+(o.wl||0))-m*.12);wr.rotation.set(o.wrx||0,0,(.16+(o.wr||0))+m*.1);hat.visible=!!o.hat;hat.scale.setScalar(1.16);hat.position.y=.41+(o.hatY||0);hat.rotation.z=o.hatR||0;mag.visible=false}}}

// ---------- Boomer, a very big bear
function mkBoomer(){const g=G(sc),b=G(g),br=M(0x9a5a35,{r:.95,rim:0xffc59a,rs:.35}),lt=M(0xe9b98a,{r:.95,rs:.3}),nose=M(0x2a1420,{r:.25,rs:.3});
  ball(b,br,0,1.35,0,1.2,1.3,1.02);fluff(b,3600,[0,1.35,0],[1.19,1.29,1.01],0xa4623b,.24,.14,v=>v.z>.68&&v.y<.12&&Math.abs(v.x)<.5);ball(b,lt,0,1.15,.34,.82,.92,.78);fluff(b,900,[0,1.15,.34],[.82,.92,.78],0xecbe90,.15,.11,v=>v.z<.35||v.y>.5);
  const hd=G(b,0,2.95,.1);ball(hd,br,0,0,0,.92,.82,.8);fluff(hd,2800,[0,0,0],[.92,.82,.8],0xaa683f,.21,.12,v=>v.z>.6&&v.y<.42);
  for(const s of[-1,1]){ball(hd,br,s*.7,.66,-.05,.28,.28,.16);fluff(hd,260,[s*.7,.66,-.05],[.28,.28,.16],0xa4623b,.12,.09,v=>v.z>.4);ball(hd,M(0xd98a78),s*.7,.64,.07,.17,.17,.08)}
  ball(hd,lt,0,-.24,.62,.48,.36,.36);ball(hd,nose,0,-.04,.94,.17,.12,.1);const pu=G(hd);const chk=[-1,1].map(s=>ball(pu,lt,s*.32,-.28,.66,.24,.22,.24));
  const mo=ball(hd,mouthM,0,-.36,.86,.2,.1,.13),tg=ball(hd,tongueM,0,-.42,.9,.12,.04,.08,1),sl=smile(hd,0,-.25,.965,.14,.02,0x4a2018);
  const tx=irisTex('#8a5a2c','#3b1d10'),el=eye(hd,-.32,.17,.66,.2,tx,br,-.15),er=eye(hd,.32,.17,.66,.2,tx,br,.15),bw=[-1,1].map(s=>ball(hd,M(0x5c3019),s*.34,.37,.78,.15,.04,.045,1));
  const arm=s=>{const a=G(b,s*1.02,1.95,.1);ball(a,br,s*.08,-.5,0,.33,.66,.34);fluff(a,900,[s*.08,-.5,0],[.33,.66,.34],0x9c5d38,.19,.12);const h=G(a,s*.08,-1.1,.02);ball(h,br,0,0,0,.31,.29,.31);fluff(h,300,[0,0,0],[.31,.29,.31],0x8e5030,.12,.1);return{a,h}},al=arm(-1),ar=arm(1);
  const lg=[-1,1].map(s=>{const l=G(g,s*.62,.36,.5);ball(l,br,0,0,0,.42,.4,.5);ball(l,M(0xe0a685),0,.02,.45,.26,.27,.08);return l});
  const cr=G(hd);for(let i=0;i<16;i++){const a=rr(-2.9,-.2),q=ball(cr,M(i%3?0xd9953f:0x6b3a1e),Math.cos(a)*rr(.22,.4),-.28+Math.sin(a)*.17,.9+rr(-.06,.04),rr(.018,.04),.02,.02,1)}
  return{g,b,hd,al,ar,cr,lg,pose(t,o={}){const m=mouthAt('boomer',t),q=Math.sin(t*1.7)*.014;b.scale.set(1-q*.6,1+q-(o.sq||0)*.1,1-q*.6);b.rotation.z=o.roll||0;hd.rotation.set((o.nod||0)-m*.06,o.turn||0,(o.tilt||0)+Math.sin(t*1.1)*.02);
    const op=Math.max(m,o.gape||0);mo.scale.set(.15+op*.06,.02+op*.17,.13);mo.position.y=-.36-op*.05;mo.visible=op>.06;tg.visible=op>.25;tg.position.y=-.4-op*.12;sl.visible=op<=.06;
    const ch=o.chew?Math.sin(t*17)*.5+.5:0;pu.scale.set(1+(o.full||0)*.28+ch*.05,1+(o.full||0)*.12-ch*.05,1+(o.full||0)*.05);chk.forEach(c=>c.visible=(o.full||0)>0);
    const bl=Math.max(blink(t,.9),o.close||0),e=1+(o.wide||0)*.16;el.set(o.lx||0,o.ly||0,bl,e,o.low??.1);er.set(o.lx||0,o.ly||0,bl,e,o.low??.1);bw.forEach((w,i)=>{w.position.y=.42+(o.brow||0)*.05;w.rotation.z=(i?-1:1)*(o.ang||0)});
    al.a.rotation.set(o.alx||0,0,-(.18+(o.al||0))+m*.04);ar.a.rotation.set(o.arx||0,0,(.18+(o.ar||0))-m*.04);cr.visible=!!o.crumbs}}}

// ---------- Zizi, a firefly in a hurry
const glowT=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d'),q=g.createRadialGradient(128,128,0,128,128,128);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.18,'rgba(255,255,255,.5)');q.addColorStop(.5,'rgba(255,255,255,.12)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,256,256);return new THREE.CanvasTexture(c)})();
const glow=(p,c,s,o=1,d=true)=>{const m=new THREE.Sprite(new THREE.SpriteMaterial({map:glowT,color:c,transparent:true,opacity:o,blending:THREE.AdditiveBlending,depthWrite:false,depthTest:d,fog:false}));m.scale.setScalar(s);p.add(m);return m};
function mkZizi(){const g=G(sc),b=G(g),pk=M(0xb44be0,{r:.5,rim:0xffc0ff}),dk=M(0x5a2a8c,{r:.5});
  const hd=G(b,0,.2,.06);ball(hd,pk,0,0,0,.27,.25,.24);const tx=irisTex('#7dffb0','#1a9a6a'),el=eye(hd,-.115,.02,.16,.125,tx,pk,-.16),er=eye(hd,.115,.02,.16,.125,tx,pk,.16);
  const mo=ball(hd,mouthM,0,-.13,.2,.06,.03,.04,1),sl=smile(hd,0,-.1,.225,.05,.01,0x3a1050);for(const s of[-1,1])ball(hd,M(0xff8fb8),s*.2,-.08,.15,.045,.03,.02,1);
  const an=[-1,1].map(s=>{const a=G(hd,s*.09,.2,0);const c=new THREE.Mesh(new THREE.CapsuleGeometry(.014,.22,4,8),dk);c.position.y=.12;a.add(c);ball(a,M(0xffe36b,{e:0xffc928,ei:1.2}),0,.26,0,.042,.042,.042,1);a.rotation.z=-s*.4;return a});
  ball(b,dk,0,-.06,0,.16,.15,.15);const tm=M(0xfff08a,{e:0xffd42a,ei:1.5,rim:0xffffff}),tail=G(b,0,-.2,-.06);ball(tail,tm,0,-.12,0,.21,.26,.21);for(let i=0;i<2;i++){const r=new THREE.Mesh(new THREE.TorusGeometry(.2-i*.02,.014,8,32),M(0xe8a51c));r.rotation.x=Math.PI/2;r.position.y=-.06-i*.14;tail.add(r)}
  const wm=new THREE.MeshStandardMaterial({color:0xdff4ff,transparent:true,opacity:.5,roughness:.2,emissive:0x8fc8ff,emissiveIntensity:.35,side:THREE.DoubleSide,depthWrite:false}),wg=[-1,1].map(s=>{const w=G(b,s*.08,.04,-.13);const m=new THREE.Mesh(sphL,wm);m.scale.set(.3,.14,.012);m.position.set(s*.3,.1,0);m.rotation.z=s*.4;w.add(m);return w});
  const arms=[-1,1].map(s=>{const a=G(b,s*.14,-.02,.06);const c=new THREE.Mesh(new THREE.CapsuleGeometry(.022,.14,4,8),dk);c.position.y=-.09;a.add(c);ball(a,dk,0,-.18,0,.036,.036,.036,1);return a});
  const gs=glow(tail,0xffb83a,2.2,.4,false),li=new THREE.PointLight(0xffd25a,4,9,1.6);li.position.set(0,-.1,.35);b.add(li);
  return{g,b,hd,tail,pose(t,o={}){const m=mouthAt('zizi',t);hd.rotation.set((o.nod||0)-m*.12,o.turn||0,(o.tilt||0)+Math.sin(t*5)*.05);mo.visible=m>.07;mo.scale.set(.05+m*.03,.015+m*.07,.04);sl.visible=m<=.07;const bl=Math.max(blink(t,.5),o.close||0);el.set(o.lx||0,o.ly||0,bl,1+(o.wide||0)*.15);er.set(o.lx||0,o.ly||0,bl,1+(o.wide||0)*.15);
    wg.forEach((w,i)=>w.rotation.y=(i?-1:1)*(.2+.75*Math.abs(Math.sin(t*48+i*.2))*(o.flap??1)));an.forEach((a,i)=>a.rotation.x=Math.sin(t*9+i)*.16);arms.forEach((a,i)=>a.rotation.z=(i?1:-1)*(.5+(o.arm||0)+m*.5));const p=(o.sun||1)*(1+.08*Math.sin(t*11));gs.scale.setScalar(2.2*Math.sqrt(p));gs.material.opacity=Math.min(.5,.3*p);li.intensity=(o.light??4)*p;b.rotation.z=o.roll||0;b.rotation.x=o.lean||0}}}

// ---------- Granny Moss, who looks like a rock
function mkGranny(){const g=G(sc),b=G(g),sk=M(0x9cc46c,{r:.7,rim:0xe8ffb0,rs:.35}),st=M(0x7d8794,{r:.95}),ms=M(0x5aa548,{r:1});
  const sh=G(b,0,.22,0);const d=new THREE.Mesh(new THREE.SphereGeometry(1,48,24,0,Math.PI*2,0,Math.PI*.55),st);d.scale.set(1.15,.98,1.05);d.castShadow=d.receiveShadow=true;sh.add(d);
  const hexs=[[0,1,0],...[0,1,2,3,4,5].map(i=>[Math.cos(i*1.047+.5)*.72,.69,Math.sin(i*1.047+.5)*.72])];hexs.forEach(([x,y,z],i)=>{const h=ball(sh,M([0x8e97a3,0x727c8a,0x99a1ab][i%3],{r:.95}),x*1.02,y*.87,z*.93,.36,.1,.36);h.quaternion.setFromUnitVectors(V3(0,1,0),V3(x/1.15,y/.98,z/1.05).normalize())});
  fluff(sh,1500,[0,0,0],[1.16,1.0,1.06],0x63b04c,.12,.085,v=>v.y<.52+.2*Math.sin(v.x*7)+.15*Math.cos(v.z*6),-.2);
  [[.2,1.02,.3,0xff6b6b],[-.42,.9,.12,0xffa94d],[.05,1.04,-.2,0xff6b6b]].forEach(([x,y,z,c],i)=>{const k=G(sh,x,y-.03,z);const s=new THREE.Mesh(new THREE.CylinderGeometry(.035,.05,.2,10),M(0xfff1d6));s.position.y=.08;k.add(s);const q=new THREE.Mesh(hemi,M(c,{r:.5}));q.scale.set(.13,.12,.13);q.position.y=.16;q.castShadow=true;k.add(q);for(let j=0;j<4;j++)ball(k,M(0xffffff),Math.cos(j*1.6)*.075,.235,Math.sin(j*1.6)*.075,.02,.012,.02,1);k.rotation.z=-x*.5;k.scale.setScalar(1-.2*i)});
  const nk=G(b,0,.42,.75),nm=new THREE.Mesh(new THREE.CapsuleGeometry(.2,.8,8,20),sk);nm.position.set(0,.02,.0);nm.rotation.x=.75;nk.add(nm);const hd=G(nk,0,.48,.5);ball(hd,sk,0,0,0,.42,.38,.4);ball(hd,sk,0,-.1,.2,.33,.24,.28);
  const tx=irisTex('#7ec8ff','#2463a8'),el=eye(hd,-.18,.1,.28,.125,tx,sk,-.1),er=eye(hd,.18,.1,.28,.125,tx,sk,.1);const gd=M(0xffd166,{r:.25});for(const s of[-1,1]){const r=new THREE.Mesh(new THREE.TorusGeometry(.17,.018,10,36),gd);r.position.set(s*.19,.1,.5);r.rotation.y=s*.08;hd.add(r);ball(hd,M(0xffa07a),s*.31,-.09,.27,.07,.05,.04,1)}const bg=ball(hd,gd,0,.12,.5,.04,.016,.016,1);
  const bun=ball(hd,M(0xf3f3fa,{r:1}),0,.42,-.08,.19,.17,.19);fluff(hd,260,[0,.42,-.08],[.19,.17,.19],0xf6f6ff,.07,.05,null,0);fluff(hd,380,[0,.08,-.05],[.42,.36,.4],0xf0f0fa,.1,.06,v=>v.y<.62,.3);
  const mo=ball(hd,mouthM,0,-.17,.43,.1,.05,.06,1),sl=smile(hd,0,-.07,.455,.13,.015,0x4d7030,1.7);
  const fe=[[-.75,.6],[.75,.6],[-.7,-.6],[.7,-.6]].map(([x,z])=>{const f=ball(b,sk,x,.16,z,.25,.2,.32);f.userData=[x,z];return f});for(let i=0;i<16;i++){const a=rr(0,6.28),y=rr(.12,.5),q=Math.sqrt(1-y*y);ball(sh,M([0x687280,0x98a1ad][i%2],{r:1}),Math.cos(a)*q*1.1,y*.94,Math.sin(a)*q*1.0,rr(.06,.15),rr(.05,.1),rr(.06,.15),1)}
  return{g,b,hd,nk,pose(t,o={}){const m=mouthAt('granny',t),x=o.out??1;hd.rotation.set((o.nod||0)-m*.07-.1,o.turn||0,(o.tilt||0)+Math.sin(t*1.2)*.04);nk.scale.setScalar(Math.max(.01,x));nk.position.set(0,.42-(1-x)*.15,.75-(1-x)*.7);nk.visible=x>.02;fe.forEach(f=>{f.visible=x>.02;const q=.45+.55*cl(x);f.position.x=f.userData[0]*q;f.position.z=f.userData[1]*q});b.rotation.z=o.roll||0;b.position.y=(o.up??x)*.1;mo.visible=m>.07;mo.scale.set(.15-m*.02,.012+m*.075,.055);mo.position.y=-.18-m*.02;sl.visible=m<=.07;const bl=Math.max(blink(t,1.4),o.close||0);el.set(o.lx||0,o.ly||0,bl,1,.15);er.set(o.lx||0,o.ly||0,bl,1,.15)}}}

// ---------- the moon: lit by a sun direction, so every phase is real
const moonTex=(()=>{const c=document.createElement('canvas');c.width=1024;c.height=512;const g=c.getContext('2d');g.fillStyle='#fff3cf';g.fillRect(0,0,1024,512);for(let i=0;i<26;i++){const x=rr(0,1024),y=rr(90,430),r=rr(30,90);for(const dx of[-1024,0,1024]){const q=g.createRadialGradient(x+dx,y,0,x+dx,y,r);q.addColorStop(0,'rgba(214,180,120,.42)');q.addColorStop(.7,'rgba(214,180,120,.3)');q.addColorStop(1,'rgba(214,180,120,0)');g.fillStyle=q;g.beginPath();g.arc(x+dx,y,r,0,7);g.fill()}}for(let i=0;i<60;i++){const x=rr(0,1024),y=rr(70,450),r=rr(5,22);for(const dx of[-1024,0,1024]){g.fillStyle='rgba(199,160,98,.45)';g.beginPath();g.arc(x+dx,y,r,0,7);g.fill();g.strokeStyle='rgba(255,252,236,.75)';g.lineWidth=2.5;g.beginPath();g.arc(x+dx+1.5,y+1.5,r,.1,2.4);g.stroke()}}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=THREE.RepeatWrapping;t.anisotropy=4;return t})();
function mkMoon(r){const u={map:{value:moonTex},sun:{value:V3(1,0,0)},dark:{value:new THREE.Color(0x2c3f80)},k:{value:1},soft:{value:.07}};const m=new THREE.Mesh(new THREE.SphereGeometry(r,72,48),new THREE.ShaderMaterial({uniforms:u,vertexShader:'varying vec3 n;varying vec2 w;void main(){n=normalize(mat3(modelMatrix)*normal);w=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform sampler2D map;uniform vec3 sun,dark;uniform float k,soft;varying vec3 n;varying vec2 w;void main(){float l=smoothstep(-soft,soft*2.2,dot(normalize(n),sun))*k;vec3 c=texture2D(map,w).rgb;gl_FragColor=vec4(mix(c*dark,c*vec3(1.12,1.05,.9),l),1.);\n#include <colorspace_fragment>\n}'}));sc.add(m);return{m,u}}
const moon=mkMoon(1),halo=glow(sc,0xbfd4ff,10,.5),toy=mkMoon(.5);toy.m.castShadow=true;
// e: how far the moon is from the sun, as seen by the camera. 0 new, 90 half, 180 full, 315 a late slice
function setMoon(pos,r,e,hz=1){moon.m.visible=halo.visible=true;moon.m.position.copy(pos);moon.m.scale.setScalar(r);const f=pos.clone().sub(cam.position).normalize(),ri=f.clone().cross(V3(0,1,0)).normalize(),a=e*Math.PI/180;moon.u.sun.value.copy(f.clone().multiplyScalar(Math.cos(a)).addScaledVector(ri,Math.sin(a)).addScaledVector(V3(0,1,0),.12)).normalize();const lit=(1-Math.cos(a))/2;halo.position.copy(pos).addScaledVector(f,r*.6);halo.scale.setScalar(r*(5.2+lit*3));halo.material.opacity=(.14+.4*lit)*hz;return lit}

// ---------- the hill at night
const sky=new THREE.Mesh(new THREE.SphereGeometry(180,32,24),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{uT,uL:{value:1},uR:{value:0},uS:{value:0}},vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform float uT,uL,uR,uS;varying vec3 d;float h(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}
 void main(){float y=mix(clamp(d.y,0.,1.),.85,uS);vec3 c=mix(vec3(.30,.30,.66),vec3(.075,.10,.36),smoothstep(0.,.45,y));c=mix(c,vec3(.03,.045,.20),smoothstep(.4,1.,y));c+=vec3(.36,.16,.30)*exp(-y*9.);
 float cr=cos(uR),sr=sin(uR);vec3 q=vec3(d.x,cr*d.y-sr*d.z,sr*d.y+cr*d.z);vec3 g=q*46.,i=floor(g),f=fract(g)-.5;float r=h(i);if(r>.955){vec3 o=(vec3(h(i+1.),h(i+2.),h(i+3.))-.5)*.5;float s=length(f-o);float tw=.65+.35*sin(uT*(1.5+3.*h(i+5.))+r*900.);c+=vec3(1.,.95,.82)*smoothstep(.10+.10*h(i+7.),.0,s)*tw*(.5+h(i+9.))*max(uS,smoothstep(.02,.2,d.y));}
 gl_FragColor=vec4(c*uL*vec3(.40,.46,.62),1.);
 #include <colorspace_fragment>
 }`}));sc.add(sky);
const hy=(x,z)=>.22*Math.sin(x*.32+1)*Math.cos(z*.27)*sm((Math.hypot(x,z)-4)/6)-.0035*Math.max(0,Math.hypot(x,z)-9)**2;
{const gg=new THREE.PlaneGeometry(110,110,110,110);gg.rotateX(-Math.PI/2);const p=gg.attributes.position,c=[];const a=new THREE.Color(0x3f8f6a),b=new THREE.Color(0x2c6e74),q=new THREE.Color();for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);p.setY(i,hy(x,z));q.copy(a).lerp(b,cl(.5+.5*Math.sin(x*.9)*Math.cos(z*.7)+rr(-.15,.15)));c.push(q.r,q.g,q.b)}gg.setAttribute('color',new THREE.Float32BufferAttribute(c,3));gg.computeVertexNormals();const m=new THREE.Mesh(gg,M(0xffffff,{vc:1,r:1,rs:.0}));m.receiveShadow=true;sc.add(m);
 const bl=new THREE.ConeGeometry(.035,.34,3,1);bl.translate(0,.15,0);const N=9000,g=new THREE.InstancedMesh(bl,M(0xffffff,{r:1,rs:.12,rim:0xa8ffd0}),N),o=new THREE.Object3D();for(let i=0;i<N;i++){const r=2.0+Math.pow(rnd(),.8)*19,f=rr(0,6.283),x=Math.cos(f)*r,z=Math.sin(f)*r;o.position.set(x,hy(x,z),z);o.rotation.set(rr(-.35,.35),rr(0,3),rr(-.35,.35));const s=rr(.5,1.25)*(r<5?.55:1);o.scale.set(s*1.3,s,s*1.3);o.updateMatrix();g.setMatrixAt(i,o.matrix);q.setHSL(rr(.36,.46),.48,rr(.28,.44));g.setColorAt(i,q)}g.receiveShadow=true;g.frustumCulled=false;sc.add(g);
 // trees, round and pointed, in rings
 const tk=M(0x5a3b4f),fols=[0x2f7d78,0x3a6f9a,0x3b8f74,0x4b5fa6].map(c=>M(c,{r:1,rs:.4}));for(let i=0;i<40;i++){const f=i/40*6.283+rr(-.07,.07),r=rr(13,27),x=Math.cos(f)*r,z=Math.sin(f)*r,t=G(sc,x,hy(x,z),z),h=rr(1.6,2.6);const s=new THREE.Mesh(new THREE.CylinderGeometry(.16,.26,h,8),tk);s.position.y=h/2;t.add(s);const m=fols[i%4];if(i%3){for(let k=0;k<3;k++){const c=new THREE.Mesh(new THREE.ConeGeometry(1.45-k*.34,1.7,14),m);c.position.y=h+k*.95;t.add(c)}}else{ball(t,m,0,h+.8,0,1.35,1.25,1.35,1);ball(t,m,.75,h+.3,.2,.85,.8,.85,1);ball(t,m,-.8,h+.4,-.1,.8,.78,.8,1)}t.scale.setScalar(rr(.85,1.4))}
 for(let i=0;i<26;i++){const f=rr(0,6.283),r=rr(3.6,10),x=Math.cos(f)*r,z=Math.sin(f)*r,k=G(sc,x,hy(x,z),z),c=[0xff7b7b,0x7be0ff,0xffc46b,0xd59bff][i%4],s=rr(.5,1.25);const a=new THREE.Mesh(new THREE.CylinderGeometry(.05,.075,.3,10),M(0xfff3df,{e:0xffe2c0,ei:.12}));a.position.y=.15;k.add(a);const q=new THREE.Mesh(hemi,M(c,{e:c,ei:.45}));q.scale.set(.2,.17,.2);q.position.y=.27;k.add(q);k.scale.setScalar(s)}}
const flies=[...Array(26)].map((_,i)=>{const s=glow(sc,i%4?0xffe27a:0x9dffd8,.2,.8);s.userData=[rr(-8,8),rr(.5,4.2),rr(-9,5),rr(0,6),rr(.3,.8)];return s});

// ---------- things to hold
const cookieM=M(0xdb9a4a,{r:.9}),chipM=M(0x4a2413,{r:.5});
function cookie(bite){const g=G(sc);const sh=new THREE.Shape();if(bite){sh.absarc(0,0,.3,1.25,6.0,false);for(let k=0;k<4;k++){const a=6.0-.02+k*0;sh.absarc(.2-.0+k*.0,.16,.0001,0,0)}sh.lineTo(.17,.02);sh.lineTo(.09,.11);sh.lineTo(.1,.2)}else sh.absarc(0,0,.3,0,6.283);const m=new THREE.Mesh(new THREE.ExtrudeGeometry(sh,{depth:.05,bevelEnabled:true,bevelSize:.025,bevelThickness:.025,bevelSegments:4,curveSegments:30}),cookieM);m.castShadow=true;g.add(m);[[-.12,.1],[-.17,-.08],[.0,-.18],[.13,-.1],[-.02,.0],[-.06,.2]].forEach(([x,y])=>ball(g,chipM,x,y,.08,.038,.034,.022,1));return g}
const ck=cookie(true),plate=G(sc);{const p=new THREE.Mesh(new THREE.CylinderGeometry(.5,.34,.07,40),M(0xf4f7ff,{r:.3}));p.castShadow=true;plate.add(p);const r=new THREE.Mesh(new THREE.TorusGeometry(.47,.025,10,48),M(0x5aa9ff));r.rotation.x=Math.PI/2;r.position.y=.04;plate.add(r);for(let i=0;i<9;i++)ball(plate,cookieM,rr(-.25,.25),.05,rr(-.22,.22),rr(.015,.035),.015,.02,1)}
const sunGlow=glow(sc,0xff9a2a,9,0,false);
const conf=[...Array(90)].map((_,i)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(.1,.16),new THREE.MeshBasicMaterial({color:[0xffd166,0xff6b8b,0x6be0ff,0x9dffb0,0xd59bff][i%5],side:THREE.DoubleSide}));m.userData=[rr(-2.6,2.6),rr(0,2.5),rr(-1.6,1.2),rr(0,6),rr(.7,1.4)];sc.add(m);return m});

// ---------- light
const hl=new THREE.HemisphereLight(0xa9c0ff,0x3a5a66,1.35);sc.add(hl);const key=new THREE.DirectionalLight(0xfff0d8,2.5);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0006;key.shadow.normalBias=.03;key.shadow.radius=4;sc.add(key,key.target);const rim=new THREE.DirectionalLight(0x8fb0ff,2.3);sc.add(rim,rim.target);
function light(tg,span,k=1){const f=tg.clone().sub(cam.position).setY(0).normalize(),r=f.clone().cross(V3(0,1,0));key.position.copy(tg).addScaledVector(f,-6).addScaledVector(r,-5).add(V3(0,9,0));key.target.position.copy(tg);const c=key.shadow.camera;if(c.right!==span){c.left=c.bottom=-span;c.right=c.top=span;c.near=1;c.far=30;c.updateProjectionMatrix()}rim.position.copy(tg).addScaledVector(f,7).addScaledVector(r,4).add(V3(0,5,0));rim.target.position.copy(tg);key.intensity=2.5*k;rim.intensity=2.3*(.35+.65*k);hl.intensity=1.35*(.25+.75*k)}

const pip=mkPip(),bo=mkBoomer(),zi=mkZizi(),gr=mkGranny();
let OFF=150;function look(p,q,fov=32,shake=0,t=0){p=q.clone().addScaledVector(p.clone().sub(q),1.13);cam.setViewOffset(W,H,0,OFF,W,H);cam.fov=fov;cam.position.copy(p).add(V3(Math.sin(t*.9)*.015+Math.sin(t*47)*shake,Math.cos(t*.7)*.012+Math.cos(t*53)*shake,0));cam.up.set(0,1,0);cam.lookAt(q);cam.updateProjectionMatrix();cam.updateMatrixWorld()}
const at=(o,x,y,z,ry=0)=>{o.g.visible=true;o.g.position.set(x,y,z);o.g.rotation.set(0,ry,0);o.g.scale.setScalar(1)};
const lerpV=(a,b,k)=>a.clone().lerp(b,k);
const wordT=(id,n)=>L[id].words[n][1];
// the magnifying glass in front of one eye
function magOn(k,t){const p=V3();pip.hd.updateWorldMatrix(true,false);p.set(.24,.0-(1-k)*.9,.83);pip.hd.localToWorld(p);pip.mag.visible=k>.01;pip.mag.position.copy(p);pip.mag.quaternion.copy(cam.quaternion);pip.mag.rotateZ(.35+Math.sin(t*2)*.04);pip.mag.scale.setScalar(1.12)}

// ---------- the film, shot by shot
const X=[];const shot=(a,f)=>X.push([a,f]);
shot(0,t=>{ // somebody ate the moon
  const k=back((t+.25)/.5);at(pip,0,0,0,.05);pip.pose(t,{wide:1.1,brow:1.2,gape:.25,wl:1.5+Math.sin(t*22)*.22,wr:1.5+Math.cos(t*22)*.22,sq:.25*(1-k),lx:0,ly:.05});
  look(V3(0,1.0,4.6-t*.28),V3(0,1.42,0),34,t<.5?.006:0,t);setMoon(V3(1.35,6.0,-14),1.6,308);light(V3(0,.9,0),3)});
shot(E('look')-.12,t=>{const a=E('look'),full=ramp(t,a+.05,.4)*(1-ramp(t,wordT('look',7)-.1,.45));
  at(pip,-.25,0,0,Math.PI-.5);pip.pose(t,{ly:.35,nod:-.35,wr:1.95+Math.sin(t*9)*.07,wrx:-.5,wide:.5,turn:-.1});look(V3(0,1.05,5.2),V3(.1,2.15,0),36,0,t);
  setMoon(V3(.35,6.6,-13),2.4*(1+.12*bump(t,wordT('look',7)-.1,.5)+.06*full),mix(308,180,full));light(V3(0,.9,0),3)});
shot(E('case')-.3,t=>{const a=E('case'),h=t<a-.05?3*(1-cl((t-a+.3)/.25)):0,mg=back((t-Z('case')+.35)/.4)*(t>Z('case')-.35);
  at(pip,0,0,0,0);pip.pose(t,{hat:1,hatY:h,hatR:-.12,sq:.5*bump(t,a-.06,.25),ang:-.35,brow:-.4,low:.35,wl:.35,wr:.6*mg,wrx:-1.5*mg,bigR:1+.42*mg,tilt:.1*mg,lx:.12*Math.sin(t*2.4)});
  look(V3(0,1.25,mix(4.6,3.5,ramp(t,a,1.6))),V3(0,1.12,0),34,0,t);magOn(mg,t);setMoon(V3(-2.0,5.0,-14),.95,308);light(V3(0,.9,0),3)});
const boomerSet=()=>at(bo,.75,0,-.7,-.28);
shot(E('open')-.15,t=>{boomerSet();bo.pose(t,{nod:.42,ly:-.35,lx:-.2,wide:.3*ramp(t,Z('open')-.2,.2),brow:.4});at(pip,-.85,0,1.1,2.35);pip.pose(t,{hat:1,hatR:-.12,nod:-.45,ly:.35,ang:-.3,wr:1.8+Math.sin(t*14)*.16,wrx:-.6,lean:-.08});
  look(V3(-.3,1.2,9.6-.4*(t-E('open'))),V3(.1,2.05,0),34,.018*Math.max(0,1-(t-E('open')+.15)/.35),t);setMoon(V3(-2.5,7.6,-14),1.2,308);light(V3(0,1.6,0),4.5)});
shot(E('pies')-.12,t=>{boomerSet();const h=wordT('pies',6);bo.pose(t,{ly:-.12,lx:t>h-.25?.35:-.1,tilt:.1*ramp(t,h-.2,.3),brow:t>h-.2?.8:.2,ar:.15,arx:-.75*bump(t,E('pies'),1.2),alx:-.5*ramp(t,wordT('pies',4),.4)*(1-ramp(t,h-.2,.3))});look(V3(.15,2.4,5.3-.12*(t-E('pies'))),V3(.62,2.82,-.5),34,0,t);light(V3(.7,2.2,-.5),3.5)});
shot(E('hat')-.16,t=>{at(pip,0,0,0,.12);pip.pose(t,{hat:1,hatR:-.12,hatY:.1*bump(t,E('hat'),.3),wide:.9,brow:1,nod:-.2,ly:.25,wl:.5,wr:.5});look(V3(0,1.35,3.7),V3(0,1.2,0),34,0,t);setMoon(V3(-2.0,5.0,-14),.95,308);light(V3(0,.9,0),3)});
shot(E('looked')-.14,t=>{boomerSet();const e=ramp(t,Z('looked')+.1,.25);bo.pose(t,{ly:-.2,lx:-.25+.5*e,brow:.7,ang:.25,close:0,arx:-1.0,alx:-1.0,ar:-.25,al:-.25,nod:.12,low:.25});look(V3(.15,2.4,5.1),V3(.62,2.82,-.5),33,0,t);light(V3(.7,2.2,-.5),3.5)});
shot(E('guilty')-.3,t=>{at(pip,0,0,0,-.1);pip.pose(t,{hat:1,hatR:-.12,low:.5,ang:-.3,lx:.3,turn:.18,wr:.6,wrx:-1.5,bigR:1.42,tilt:-.06});look(V3(0,1.25,3.6),V3(0,1.12,0),34,0,t);magOn(1,t);light(V3(0,.9,0),3)});
shot(E('notme')-.55,t=>{const a=E('notme'),nap=ramp(t,wordT('notme',14)-.15,.45),q=1-ramp(t,a-.5,.75),j=1-nap;const x=-3.2*q+Math.sin(t*6.3)*.2*j,y=1.75+Math.sin(t*8.1)*.12*j-1.02*nap,z=1+.3*Math.sin(t*4)*j;
  at(zi,x,y,z,.25*Math.sin(t*5)*j);zi.g.scale.setScalar(1.75);zi.pose(t,{wide:1*j,close:nap,flap:j,arm:.9*Math.abs(Math.sin(t*10))*j,roll:-.6*q+.12*Math.sin(t*7)*j+.9*nap,sun:1-.6*nap,light:2.2});
  look(V3(0,1.6,5.4),V3(0,1.62,0),34,0,t);setMoon(V3(1.9,5.7,-14),1.0,308);light(V3(0,1.3,.6),3,.85)});
const rockSet=(t,o)=>{at(gr,0,0,0,.25);gr.g.scale.setScalar(1.15);gr.pose(t,o)};
shot(E('who')-.2,t=>{const s=ramp(t,E('nobody')-.75,.3)*(t<E('nobody')+.1);rockSet(t,{out:0,up:0,roll:Math.sin(t*38)*.035*s});at(pip,0,1.42,0,-.1);pip.pose(t,{hat:1,hatR:-.12,tilt:.22,lx:t>Z('who')+.35?0:.35*Math.sin(t*2),ly:t>Z('who')+.35?-.45:.2,wide:t>Z('who')+.35?1:0,low:.2,wr:.9,wrx:-1.1,wl:.1});look(V3(.1,1.7,7.2),V3(0,1.72,0),34,.006*s,t);setMoon(V3(-2.3,7.0,-14),1.15,308);light(V3(0,1.4,0),3.6)});
shot(E('nobody')-.1,t=>{const k=back((t-E('nobody')+.1)/.7);rockSet(t,{out:k,lx:-.1,ly:.3,nod:-.2*ramp(t,E('nobody')+.8,.4)});at(pip,-.1,1.42,-.1,.0);pip.pose(t,{hat:1,hatR:-.12,wide:1.2,ly:-.32,nod:.5,lx:.1,wl:.4,wr:.4});look(V3(.55,1.35,7.2),V3(.1,1.65,0),34,0,t);setMoon(V3(2.3,6.2,-14),1.0,308);light(V3(0,1.2,0),3.4)});
shot(E('rock')-.1,t=>{const a=E('rock'),h=Math.abs(Math.sin((t-a)*7))*.5;at(pip,0,h,0,0);pip.pose(t,{hat:1,hatR:-.12+.1*Math.sin(t*19),hatY:.28*Math.abs(Math.sin((t-a)*7+.5)),wide:1.4,brow:1.4,gape:.3,wl:1.6+Math.sin(t*30)*.4,wr:1.6+Math.cos(t*30)*.4,sq:.4*(1-h*2)});look(V3(0,1.3,5.4),V3(0,1.4,0),34,.008,t);light(V3(0,1,0),3)});
shot(E('dear')-.16,t=>{rockSet(t,{ly:.05,lx:-.05,tilt:.12,close:.0+.9*bump(t,Z('dear')+.1,.5)});look(V3(.6,1.35,4.4),V3(.28,1.0,.8),34,0,t);setMoon(V3(-2.2,6.0,-14),1.0,308);light(V3(0,1.1,.5),3)});
shot(E('ball')-.25,t=>{ // space: a dark ball, then sunlight
  const a=wordT('ball',14)-.1,k=ramp(t,a,1.0);sky.material.uniforms.uS.value=1;flies.forEach(f=>f.visible=false);look(V3(0,40,8.2),V3(0,39.9,0),34,0,t);moon.m.visible=true;moon.m.position.set(0,40.15,0);const p=1+.04*Math.sin(t);moon.m.scale.setScalar(1.35*p);moon.m.rotation.y=t*.12;moon.u.sun.value.set(.93,.22,.28).normalize();moon.u.k.value=k;halo.visible=true;halo.position.set(0,40.15,-1.5);halo.scale.setScalar(6+3*k);halo.material.opacity=.16+.2*k;
  sunGlow.position.set(mix(4.4,2.15,k),41.9,-1);sunGlow.scale.setScalar(mix(2,6.5,k));sunGlow.material.opacity=k;light(V3(0,40,0),3)});
const trio=(t,o={})=>{at(gr,-1.05,0,.35,.35);gr.g.scale.setScalar(.8);gr.pose(t,{lx:.2,...o.g});at(bo,.95,0,-1.1,-.2);bo.pose(t,{...o.b})};
const toyAt=(p,sun,k=1)=>{toy.m.visible=true;toy.m.position.copy(p);toy.u.sun.value.copy(sun).normalize();toy.u.k.value=k;toy.u.dark.value.set(0x6b7bb8)};
shot(E('roles')-.2,t=>{const z=wordT('roles',5),up=back((t-wordT('roles',5)+.1)/.6)*(t>z-.1);trio(t,{b:{arx:-2.55*up,alx:-2.55*up,ar:-.42*up,al:-.42*up,wide:.4,ly:.2*up}});const b=V3(.95,mix(1.2,4.2,up),mix(.4,-.1,up));toyAt(b,V3(-.3,.5,1));at(zi,-.95+Math.sin(t*5)*.1,2.9+Math.sin(t*6)*.1,.5,.3);zi.g.scale.setScalar(1.25);zi.pose(t,{wide:t<z?1:.2,light:2,arm:t<z?.8:0});OFF=330;look(V3(0,2.0,11),V3(0,2.5,0),34,0,t);light(V3(0,1.8,0),4.6)});
shot(E('sun')-.16,t=>{const k=back((t-E('sun'))/.5)*(t>E('sun'));at(zi,0,1.75+.1*Math.sin(t*7),.6,.2*Math.sin(t*4));zi.g.scale.setScalar(1.6+.2*k);zi.pose(t,{wide:.8,sun:1+.7*k,light:1.6,arm:1.4+.2*Math.sin(t*12),roll:.12*Math.sin(t*9)});sunGlow.position.set(0,1.55,-.6);sunGlow.scale.setScalar(4+2.5*k+.3*Math.sin(t*13));sunGlow.material.opacity=.42*k;look(V3(0,1.6,5.3),V3(0,1.68,0),34,0,t);light(V3(0,1.4,.4),3,.8)});
shot(E('me')-.16,t=>{const e=t>E('earth')+.1;at(pip,0,0,0,e?-.25:0);pip.pose(t,{hat:1,hatR:-.12,wide:e?.7:.3,tilt:e?0:.2,ang:e?0:.3,brow:.6,wl:e?1.3*ramp(t,wordT('earth',3),.4):.3,wr:e?1.3*ramp(t,wordT('earth',3),.4):1.0*ramp(t,E('me'),.2),wrx:e?0:-1.2,lx:e?-.3:0,sq:.35*bump(t,wordT('earth',3),.3)});at(gr,-1.5,0,-1.6,.5);gr.g.scale.setScalar(.8);gr.pose(t,{lx:.3});look(V3(.0,1.45,5.6),V3(-.15,1.25,0),34,0,t);setMoon(V3(1.9,5.4,-14),.95,308);light(V3(0,.9,0),3.4)});
// the moon game: Pip in the middle, the sun on the right, Boomer walks the ball around
const SUN=V3(6.2,2.5,0);
const orbit=(t,e,walk,r=3.3)=>{const a=e*Math.PI/180,p=V3(Math.cos(a)*r,0,-Math.sin(a)*r);at(bo,p.x*1.22,walk?Math.abs(Math.sin(t*8))*.1:0,p.z*1.22,Math.atan2(-p.x,-p.z));bo.g.scale.setScalar(.72);bo.pose(t,{arx:-2.5,alx:-2.5,ar:-.42,al:-.42,ly:-.1,roll:walk?Math.sin(t*8)*.06:0,nod:.1});const b=p.clone().setY(3.15+(walk?Math.abs(Math.sin(t*8))*.07:0));toy.m.scale.setScalar(1.35);toyAt(b,V3(1,.06,0));toy.u.dark.value.set(0x2b3566);return b};
const keyE=[[E('around')-.2,-270],[wordT('around',7)-.1,-270],[E('slice')-.5,52],[Z('slice')+.15,52],[E('half')-.2,92],[Z('half')+.15,92],[E('whole')-.15,172],[999,172]];
const elong=t=>{for(let i=1;i<keyE.length;i++)if(t<keyE[i][0]){const[a,b]=keyE[i-1],[c,d]=keyE[i];return[mix(b,d,sm((t-a)/(c-a))),b!==d]}return[172,false]};
shot(E('around')-.2,t=>{const[e,w]=elong(t);orbit(t,e,w,2.15);toy.m.scale.setScalar(1.1);at(pip,0,0,0,Math.PI/2+e*Math.PI/180);pip.pose(t,{hat:1,hatR:-.12,ly:.3,nod:-.2,wide:.5});at(zi,3.9,3.2+.08*Math.sin(t*7),0,-1.0);zi.g.scale.setScalar(1.5);zi.pose(t,{sun:1.6,light:9,wide:.6,arm:1.2});sunGlow.position.set(3.9,3.1,-.4);sunGlow.scale.setScalar(5);sunGlow.material.opacity=.45;
  at(gr,-1.5,0,3.0,.35);gr.g.scale.setScalar(.72);gr.pose(t,{lx:.2});OFF=230;look(V3(1.0,9.6,18.2),V3(.95,1.2,0),34,0,t);light(V3(0,1,0),6.5,.5)});
shot(E('slice')-.55,t=>{const[e,w]=elong(t),a=e*Math.PI/180,b=orbit(t,e,w),d=V3(Math.cos(a),0,-Math.sin(a));at(pip,0,0,0,Math.atan2(d.x,d.z));const s=Math.max(bump(t,E('slice')-.05,.5),bump(t,E('half')-.05,.5),bump(t,E('whole')-.05,.5));pip.g.position.y=s*.25;pip.pose(t,{hat:1,hatR:-.12,nod:-.35,ly:.4,wr:1.4*s+.3,wl:1.4*s+.3});
  zi.g.visible=false;at(zi,5.6,2.6,0,-1.57);zi.g.scale.setScalar(1.2);zi.pose(t,{sun:2,light:12});look(d.clone().multiplyScalar(-3.5).setY(2.15),b.clone().setY(2.65),36,0,t);light(V3(0,1.4,0).addScaledVector(d,1.5),5,.42);halo.visible=true;halo.position.copy(b).addScaledVector(d,.7);halo.scale.setScalar(4.2);halo.material.opacity=.18+.35*(1-Math.cos(a))/2});
shot(E('there')-.35,t=>{const a=E('there'),h=Math.abs(Math.sin((t-a)*6.2))*.34;at(pip,0,h,0,.1*Math.sin(t*6));pip.pose(t,{hat:1,hatR:-.12,hatY:.12*h,wide:1,brow:1,low:.15,wl:1.7+.3*Math.sin(t*20),wr:1.7+.3*Math.cos(t*20),sq:.35*(1-h*3)});look(V3(0,1.3,4.9),V3(0,1.35,0),34,0,t);setMoon(V3(1.9,5.7,-14),1.0,308);light(V3(0,1,0),3)});
shot(E('pie')-.2,t=>{const n=t>E('no')-.1;at(bo,.85,0,-.8,n?-.4:-.12);bo.pose(t,{ly:n?-.3:.25,lx:n?-.35:0,ang:.35,brow:.5,tilt:n?.12:-.1,low:.1,alx:-1.9,al:.35,nod:n?.15:0,turn:-.2});{const p=V3();bo.g.updateWorldMatrix(true,true);bo.al.h.getWorldPosition(p);toyAt(p.add(V3(-.05,.62,.1)),V3(-.3,.6,1))}toy.m.scale.setScalar(.95);at(gr,-1.0,0,1.1,.45);gr.g.scale.setScalar(.92);gr.pose(t,{ly:.3,lx:.25,turn:.2+(n?.28*Math.sin((t-E('no'))*9)*(t<Z('no')):0)});OFF=400;look(V3(0,1.9,8.9),V3(.05,2.0,0),34,0,t);light(V3(0,1.6,0),4.4)});
// night after night: late slice, dark, new slice, half, full
shot(E('wait')-.25,t=>{const a=wordT('wait',4)-.2,b=E('back')-.5,k=cl((t-a)/(b-a)),e=mix(308,540,k*k*(3-2*k)*.6+k*.4),n=k*8;
  at(gr,-1.75,0,.2,Math.PI-.15);gr.g.scale.setScalar(.8);gr.pose(t,{nod:-.35,ly:.3});at(pip,-.35,0,.55,Math.PI);pip.pose(t,{hat:1,hatR:.12,nod:-.4,wl:.1,wr:.1});at(bo,1.55,0,-.2,Math.PI+.12);bo.g.scale.setScalar(.8);bo.pose(t,{nod:-.25,roll:.03*Math.sin(t*1.5)});at(zi,-.1+Math.sin(t*1.3)*.2,2.35+.1*Math.sin(t*3),.4,Math.PI);zi.pose(t,{light:1.6});
  look(V3(0,1.5,9.8),V3(0,3.2,0),36,0,t);const lit=setMoon(V3(-.3,8.8,-15),2.8,e);sky.material.uniforms.uR.value=k*1.6;sky.material.uniforms.uL.value=1+.75*Math.pow(.5-.5*Math.cos(n*6.283),3)*(k<1);light(V3(0,1.5,0),5,.5+.35*lit)});
const party=(t,a)=>conf.forEach((m,i)=>{const[x,y,z,r,v]=m.userData,s=t-a;m.visible=s>0&&s<4;const u=1-Math.exp(-s*3);m.position.set(x*(.3+.7*u)+.12*Math.sin(s*3+r),.8+y*.5+2.6*u-v*s*.95,z+.6);m.rotation.set(s*4*v+r,s*3+r,r)});
shot(E('back')-.22,t=>{const a=E('back'),c=wordT('back',4),h=t<c?Math.abs(Math.sin((t-a)*6.5))*.4:0;at(pip,-.75,h,1.1,.15);pip.pose(t,{hat:1,hatR:-.12,hatY:.2*h,wide:.9,brow:1,wl:t<c?1.8:.3,wr:t<c?1.8:1.3-1.1*ramp(t,c+.3,.15),wrx:t<c?0:-.8});at(bo,.95,0,-.8,-.15);const lk=t>E('like')-.25;bo.pose(t,{al:t<c+.8?1.9+.2*Math.sin(t*12):0,ar:t<c+.8?1.9+.2*Math.cos(t*12):0,ly:lk?.4:0,lx:lk?-.25:0,turn:lk?-.2:0,nod:lk?-.2:0,wide:lk?.6:0});at(zi,-1.25+.25*Math.sin(t*4),2.75+.2*Math.cos(t*5),.4,.3);zi.g.scale.setScalar(1.15);zi.pose(t,{light:2,wide:.5,arm:1.2});
  OFF=400;look(V3(0,1.7,9.6),V3(0,2.3,0),35,0,t);setMoon(V3(-1.6,6.3,-14),1.8,180);party(t,a-.1);light(V3(0,1.6,0),4.6)});
shot(E('cookie')-.25,t=>{const a=E('cookie'),d=t>wordT('cookie',1)-.15;at(pip,0,0,-.2,0);pip.pose(t,{hat:1,hatR:-.12,wide:d?1:1.2,ly:d?-.5:0,nod:d?.32:0,brow:1,ang:.35,wl:d?.9:.2,wr:d?.9:.2,wlx:-.4,wrx:-.4});plate.visible=true;plate.position.set(0,.5,.95);plate.scale.setScalar(.9);plate.rotation.set(.36,0,0);OFF=250;look(V3(0,1.75,4.9),V3(0,1.08,0),34,0,t);setMoon(V3(2.0,4.4,-14),1.2,180);light(V3(0,.9,.2),3)});
const thief=(t,o)=>{at(bo,0,0,-.6,0);bo.pose(t,{crumbs:1,full:1,...o});ck.visible=true;{const p=V3();bo.g.updateWorldMatrix(true,true);bo.ar.h.getWorldPosition(p);ck.position.copy(p).add(V3(-.08,.3,.36))};ck.rotation.set(.1,-.2,.5+.05*Math.sin(t*5));ck.scale.setScalar(1.35)};
shot(E('what')-.62,t=>{const s=t<E('what')-.1;thief(t,{chew:s,wide:s?0:1,lx:s?.1:.55*Math.sign(Math.sin((t-E('what'))*3.2)),ly:.05,brow:s?0:1.1,arx:-1.35,ar:-.1,ang:.2});OFF=220;look(V3(.2,2.4,6.7),V3(.28,2.5,-.4),34,0,t);setMoon(V3(-2.2,6.6,-14),1.3,180);light(V3(.2,2,-.2),3.6)});
shot(E('giggle')-.35,t=>{at(zi,-.1+.06*Math.sin(t*9),1.75+.08*Math.abs(Math.sin(t*14)),.6,.15);zi.g.scale.setScalar(1.8);zi.pose(t,{close:.75*ramp(t,E('giggle'),.1),roll:.14*Math.sin(t*14),arm:-.2,light:2});ck.visible=true;ck.position.set(.62,1.38,.95);ck.rotation.set(0,-.2,.4+.08*Math.sin(t*14));ck.scale.setScalar(.8);look(V3(0,1.6,5.3),V3(0,1.62,0),34,0,t);setMoon(V3(2.4,6.4,-14),1.4,180);light(V3(0,1.4,.5),3)});
shot(E('ask')-.2,t=>{const a=E('ask'),mg=back((t-a+.15)/.4)*(t>a-.15),w=Z('ask')+.15;at(pip,0,0,0,0);pip.pose(t,{hat:1,hatR:-.12,low:.35*(t<w),ang:-.3,wr:.6,wrx:-1.5,bigR:1+.42*mg+.1*bump(t,w,.4),wl:t>wordT('ask',4)-.2?1.15:.2,wlx:t>wordT('ask',4)-.2?-1.2:0,tilt:.08,close:0});look(V3(0,1.25,mix(4.3,3.5,ramp(t,a-.2,2.6))),V3(0,1.13,0),34,0,t);magOn(mg,t);setMoon(V3(-2.0,4.9,-14),1.1,180);light(V3(0,.9,0),3)});
X.sort((a,b)=>a[0]-b[0]);

// ---------- words on screen
const cap=document.getElementById('cap'),COL={pip:'#6ff0ff',boomer:'#ffb57a',zizi:'#ffe95c',granny:'#b9f28a'},PH=[];
S.lines.forEach(l=>{let c=[];const w=l.words,out=()=>{if(c.length)PH.push({who:l.who,w:c,a:c[0][1]-.06});c=[]};w.forEach((x,i)=>{c.push(x);const n=w[i+1],len=c.map(y=>y[0]).join(' ').length;if(!n||n[2]!==x[2]&&(len>5)||c.length>=4||/[,]$/.test(x[0])||(n&&len+n[0].length>15))out()});out()});
PH.forEach((p,i)=>{const l=S.lines.find(q=>p.a+.06>=q.at-.001&&p.a+.06<=q.end);p.b=Math.min(l.end+.3,PH[i+1]?PH[i+1].a:99)});
PH[0].a=-1;let capKey='';
function captions(t){const p=PH.find(q=>t>=q.a&&t<q.b);const n=p?p.w.filter(w=>w[1]<=t+.04).length:0,k=p?p.a+'/'+n:'';if(k!==capKey){capKey=k;cap.innerHTML=p?p.w.map((w,i)=>`<span style="color:${i===n-1?COL[p.who]:'#fff'}">${w[0]}</span>`).join(' '):''}if(p){const s=.86+.14*back((t-p.a)/.16);cap.style.transform=`scale(${s.toFixed(4)})`}}

const all=[pip.g,bo.g,zi.g,gr.g,pip.mag,plate,ck,moon.m,halo,toy.m];
function renderAt(t){OFF=150;t=cl(t,0,S.total-.001);uT.value=t;all.forEach(o=>o.visible=false);conf.forEach(c=>c.visible=false);sunGlow.material.opacity=0;moon.u.k.value=1;moon.m.rotation.set(0,-1.2,0);toy.m.scale.setScalar(1);sky.material.uniforms.uL.value=1;sky.material.uniforms.uR.value=0;sky.material.uniforms.uS.value=0;
  flies.forEach((s,i)=>{s.visible=true;const[x,y,z,p,v]=s.userData;s.position.set(x+Math.sin(t*v+p)*.8,y+Math.sin(t*v*1.7+p*2)*.35,z+Math.cos(t*v*.8+p)*.8);s.material.opacity=.25+.6*Math.max(0,Math.sin(t*1.6*v*2+p*3))});
  let f=X[0][1];for(const[a,g]of X)if(t>=a)f=g;f(t);sky.position.copy(cam.position);R.render(sc,cam);captions(t)}
window.renderAt=renderAt;window.addEventListener('hf-seek',e=>renderAt(e.detail.time));renderAt(0);window.READY=1;
