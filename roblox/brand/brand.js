// channel art: alpha renders of our own characters, composited in 2D
import * as E from './eng.js';import * as S from './set.js';const{T,hero,seven,mat,rb,mesh}=E;
const PI=Math.PI,cvs=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const F=(s,w=900)=>`${w} ${s}px Mont`;
function clear(){S.resetS();for(const o of E.sc.children)if(!o.isLight)o.visible=false;E.sc.fog.near=9000;E.sc.fog.far=9999;E.gl.setClearColor(0,0)}
E.sun.shadow.camera.left=E.sun.shadow.camera.bottom=-16;E.sun.shadow.camera.right=E.sun.shadow.camera.top=16;E.sun.shadow.camera.far=80;E.sun.shadow.camera.updateProjectionMatrix();
// q:{cam:[x,y,z],at:[x,y,z],fov,rim:[c1,c2]}
const rl=new T.DirectionalLight(0xff5fd2,0),rr=new T.DirectionalLight(0x46d6ff,0);E.sc.add(rl,rr);rl.position.set(-9,5,-7);rr.position.set(9,6,-7);
function ren(w,h,q,f){clear();E.gl.setPixelRatio(1);E.gl.setSize(w,h);E.gl.toneMappingExposure=q.exp||1.12;E.cam.aspect=w/h;E.cam.fov=q.fov||28;E.cam.position.set(...q.cam);E.cam.up.set(0,1,0);E.cam.lookAt(...q.at);E.cam.updateProjectionMatrix();
 E.sun.color.set(0xfff4e2);E.sun.intensity=q.sun??1.9;E.sun.position.set(...(q.sp||[-5,12,14]));E.sun.target.position.set(...q.at);E.hemi.color.set(0xdfe8ff);E.hemi.groundColor.set(0x8d74d8);E.hemi.intensity=q.hem??.62;E.pt.intensity=E.pt2.intensity=0;rl.intensity=q.rl??5;rr.intensity=q.rr??5;
 f();E.gl.render(E.sc,E.cam);const c=cvs(w,h),g=c.getContext('2d');g.filter=`saturate(${q.sat||1.32}) contrast(1.06)`;g.drawImage(E.gl.domElement,0,0);return c}
// white die-cut edge
function edge(a,r,col='#fff'){const m=cvs(a.width,a.height),h=m.getContext('2d');h.drawImage(a,0,0);h.globalCompositeOperation='source-in';h.fillStyle=col;h.fillRect(0,0,a.width,a.height);const o=cvs(a.width,a.height),g=o.getContext('2d');for(const R of[r,r*.55])for(let i=0;i<72;i++){const q=i/72*2*PI;g.drawImage(m,Math.cos(q)*R,Math.sin(q)*R)}g.drawImage(a,0,0);return o}
function rays(g,w,h,x,y,c0,c1,c2,ray,n=16){const R=Math.hypot(w,h),k=g.createRadialGradient(x,y,0,x,y,R*.62);k.addColorStop(0,c0);k.addColorStop(.5,c1);k.addColorStop(1,c2);g.fillStyle=k;g.fillRect(0,0,w,h);g.save();g.translate(x,y);g.fillStyle=ray;for(let i=0;i<n;i++){const a=(i+.25)/n*2*PI;g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(a)*R,Math.sin(a)*R);g.lineTo(Math.cos(a+PI/n)*R,Math.sin(a+PI/n)*R);g.fill()}g.restore()}
const put=(g,im,x,y,w,h,sh=.45,b=40,dy=18)=>{g.save();g.shadowColor=`rgba(12,4,40,${sh})`;g.shadowBlur=b;g.shadowOffsetY=dy;g.drawImage(im,x,y,w,h);g.restore()};
const hp=o=>{hero.pose({x:0,y:0,z:0,...o})},sp=o=>{seven.pose({...o})};
const stick=(c,x,y,px,r,e)=>{const S=Math.ceil(px*1.5),a=cvs(S,S),g=a.getContext('2d');g.font=`${px*.8}px "Noto Color Emoji"`;g.textAlign='center';g.textBaseline='middle';g.fillText(e,S/2,S/2+px*.05);const o=edge(a,px*.055);c.save();c.translate(x,y);c.rotate(r);c.shadowColor='rgba(10,4,20,.5)';c.shadowBlur=px*.07;c.shadowOffsetY=px*.045;c.drawImage(o,-S/2,-S/2);c.restore()};
const AV={
 // hero close-up, Seven climbing over his head
 A(g,N,ed){rays(g,N,N,N/2,N*.45,'#a566ff','#6a2df0','#2d0f8f','rgba(255,255,255,.08)');
  const c=ren(2*N,2*N,{cam:[1.0,6.0,13],at:[0.1,5.72,0],fov:21},()=>{hp({face:'smile',ry:.1,la:-.2,ra:-.2,hz:.04});sp({x:.2,y:2.16,z:-1.5,s:1.15,ry:.06,hz:-.13,hx:.12,face:'7o',la:-2.2,ra:-2.2,ras:.12,las:.12})});
  put(g,ed?edge(c,2*N*.011):c,0,0,N,N)},
 // Seven, huge and simple
 B(g,N,ed){rays(g,N,N,N/2,N*.5,'#ffe45e','#ffb21a','#ff7a00','rgba(255,255,255,.16)');
  const c=ren(2*N,2*N,{cam:[1.6,5.0,11],at:[.2,4.12,0],fov:19,rl:3,rr:3},()=>{sp({y:0,s:1,ry:.05,hz:-.08,face:'7o',la:-.3,ra:-2.75,ras:.3,las:.2})});put(g,ed?edge(c,2*N*.011):c,0,0,N,N)},
 // monster hugging the hero
 C(g,N,ed){rays(g,N,N,N/2,N*.4,'#4fd8ff','#1673ea','#0a2f9c','rgba(255,255,255,.09)');
  const c=ren(2*N,2*N,{cam:[.6,5.6,17],at:[0,5.05,0],fov:20.5},()=>{S.monster({x:0,y:-.15,z:-2.6,s:1,face:'happy'});hp({y:-1.5,x:.0,z:1.2,s:1.05,face:'shock',ry:.08})});put(g,ed?edge(c,2*N*.011):c,0,0,N,N)}
};
const ST={A:[['⚡',.17,.55,.17,-.15],['💜',.84,.66,.16,.15]],B:[['🎮',.2,.37,.22,-.18],['💜',.8,.72,.18,.15]],C:[['👻',.14,.42,.18,-.15],['⚡',.87,.62,.18,.15]]};
window.shot=(k,ed=1,N=1024,st=0)=>{const c=cvs(N,N);AV[k](c.getContext('2d'),N,ed);if(st)for(const[e,x,y,p,r]of ST[k])stick(c.getContext('2d'),x*N,y*N,p*N,r,e);return c.toDataURL('image/png')};

// 3D-looking title: stacked extrusion + outline
function title(g,t,x,y,px,o={}){g.save();g.translate(x,y);g.rotate(o.r||0);g.font=F(px);g.textAlign='center';g.textBaseline='alphabetic';g.lineJoin='round';const d=px*.085;g.shadowColor='rgba(10,2,40,.55)';g.shadowBlur=px*.25;g.shadowOffsetY=px*.1;g.strokeStyle='#160a3c';g.lineWidth=px*.23;g.strokeText(t,0,d*.6);g.shadowColor='transparent';
 for(let i=Math.round(d);i>0;i--){g.fillStyle=o.side||'#c04a00';g.fillText(t,0,i)}const k=g.createLinearGradient(0,-px*.75,0,0);k.addColorStop(0,o.c0||'#fff27a');k.addColorStop(.5,o.c1||'#ffd02e');k.addColorStop(1,o.c2||'#ff9d1c');g.fillStyle=k;g.fillText(t,0,0);
 g.save();g.globalCompositeOperation='source-atop';g.restore();g.restore()}
// 2560x1440; text and logos must stay in 1546x423 at the centre, desktop shows the 2560x423 strip
window.banner=(name,tag,guide=0)=>{const W=2560,H=1440,c=cvs(W,H),g=c.getContext('2d');rays(g,W,H,W/2,H/2,'#a566ff','#5b27dd','#1f0a66','rgba(255,255,255,.055)',22);
 // floating blocks, outside the text
 const cols=[0xff5c5c,0xffc93c,0x3fbf6a,0x3f9bff,0xff8a3c,0x36cfc9,0xff6fae,0xb06bff];const R=E.rng(7);
 const bl=ren(W,H,{cam:[0,0,40],at:[0,0,0],fov:40,rl:4,rr:4},()=>{const P=[[-19,8.5],[19.4,8.5],[-9.6,9.4],[9.6,9.4],[0,9],[-7,-10.3],[.2,-8.3],[6.8,-11.5]];let n=0,k=0;while(n<20&&k<900){k++;const x=(R()-.5)*52,y=(R()-.5)*29,s=.7+R()*1.5;if(Math.abs(y)<5.4&&Math.abs(x)<22.8)continue;if(y<4.5&&Math.abs(x)>8)continue;if(P.some(p=>Math.hypot(p[0]-x,p[1]-y)<3.2))continue;P.push([x,y]);tmp(n++,x,y,-R()*3,s,cols[n%8],R()*6,R()*6)}});
 put(g,bl,0,0,W,H,.4,30,16);
 // one scene at 100 px per unit, faces inside the 423 px strip
 const ch=edge(ren(W,H,{cam:[0,5.2,60],at:[0,4.7,0],fov:2*Math.atan(7.2/60)*180/PI,sp:[-14,22,40]},()=>{
  let n=0;const isl=(x,y,w,z=0)=>{tmp(n++,x,y-.45,z,1,0x5fd35a,0,0,[w,.9,4]);tmp(n++,x,y-1.35,z,1,0x9a5f36,0,0,[w-.35,1.1,3.7]);tmp(n++,x-.15*w,y-2.2,z,1,0x7d4a28,0,0,[w*.55,.9,3])};
isl(-6.3,.05,4.2);isl(-10.6,1.3,3.2);isl(6.45,1.15,3.6);isl(10.6,.6,4.2);
  hp({x:-6.3,y:.05,s:.97,face:'smile',ry:.22,la:-.25,las:.2,ra:-.35,ras:.22,hz:.05,ll:-.2,rl:.2});
  sp({x:6.4,y:1.15,s:1.08,ry:-.22,face:'7o',ra:-2.75,ras:.4,la:-.3,las:.25,hz:.07});
  S.mia.pose({x:-10.6,y:1.3,s:1,ry:.3,face:'smile2',la:-2.7,las:.4,ra:-.3,ras:.25,hz:-.06});
  S.monster({x:10.55,y:.6,z:-.4,s:.66,ry:-.3,face:'happy',la:[-3.0,1.9,1.4],ra:[2.6,2.0,1.4],lb:[-.5,0,.2],rb:[.5,0,0]})}),8);
 put(g,ch,0,0,W,H,.45,36,14);
 for(const[e,x,y,p,r]of[['👻',880,553,96,-.16],['🎮',1690,872,104,.14],['💜',872,884,88,-.14],['⚡',1662,556,84,.16],
  ['💀',330,300,230,-.16],['🔥',2250,300,230,.14],['🎵',800,250,180,-.1],['😱',1760,250,200,.12],['🚀',1430,300,190,.1],['⭐',930,1230,180,-.12],['👾',1290,1130,220,.08],['🎁',1620,1290,180,.14]])stick(g,x,y,p,r,e);
 let px=window.PX||230;g.font=F(px);px=Math.min(px,px*(window.TW||850)/g.measureText(name).width);
 title(g,name,W/2-2,H/2+(tag?px*.36-40:px*.36),px);
 if(tag){g.font=F(54,800);const w=g.measureText(tag).width+96;g.save();g.shadowColor='rgba(10,2,40,.5)';g.shadowBlur=22;g.shadowOffsetY=8;g.fillStyle='#fff';g.beginPath();g.roundRect(W/2-w/2,H/2+102,w,84,42);g.fill();g.restore();g.fillStyle='#1B1734';g.textAlign='center';g.textBaseline='middle';g.fillText(tag,W/2,H/2+147)}
 if(guide){g.lineWidth=4;g.strokeStyle='#0f0';g.strokeRect((W-1546)/2,(H-423)/2,1546,423);g.strokeStyle='#f00';g.strokeRect(0,(H-423)/2,W,423)}
 return c.toDataURL(guide?'image/jpeg':'image/png',.93)};
const TB=[...Array(40)].map(()=>{const m=mesh(rb(1,1,1,.14,3),mat(0xffffff,{r:.45}),[0,0,0]);return m});
function tmp(i,x,y,z,s,col,a,b,q){const o=TB[i];o.visible=true;o.position.set(x,y,z);q?o.scale.set(...q):o.scale.setScalar(s);o.rotation.set(a,b,0);o.material.color.set(col)}
window.ren=ren;window.ok=1;
