// bedroom, monster, little sister (all original models)
import * as E from './eng.js';const {T,mat,rb,mesh,boxes,cv,person,h1}=E;const sc=E.sc,PI=Math.PI;
export const mia=person({kind:'mia',skin:0xffcfa3,shirt:0xff6fae,pants:0xffa3cc,shoe:0xffffff,hair:0x7a3b1c,trim:0xffffff,scale:.72});
{const h=mat(0x7a3b1c,{r:.6}),y=mat(0xffd23c,{r:.4}),hd=mia.P.hd,b=mia.b;for(const[x,Y,z,a,q,c]of[[0,1.5,-.08,1.76,.44,1.62],[0,.95,-.7,1.76,1.2,.34],[-.8,1.05,-.15,.2,.95,1.1],[.8,1.05,-.15,.2,.95,1.1],[-.42,1.42,.68,.62,.3,.3],[.3,1.44,.68,.8,.28,.3]])mesh(rb(a,q,c,.1),h,[x,Y,z],hd);
 for(const s of[-1,1]){mesh(rb(.34,.34,.34,.08),y,[s*1.05,1.25,-.1],hd);const p=mesh(rb(.6,1.15,.6,.2),h,[s*1.36,.72,-.1],hd);p.rotation.z=s*.32}
 for(const[x,Y]of[[-.55,3.5],[.45,3.1],[-.2,2.5],[.6,3.75]])mesh(rb(.26,.26,.06,.02),mat(0xffffff),[x,Y,.57],b)}
// room
export const R=new T.Group();sc.add(R);
const plank=cv(512,512,c=>{for(let i=0;i<8;i++)for(let j=0;j<2;j++){const k=h1(i*7+j);c.fillStyle=`hsl(25,${38+k*8}%,${33+k*7}%)`;c.fillRect(i*64,j*256+(i%2)*128-128,64,256);if(j==1){c.fillRect(i*64,384+(i%2)*128,64,256)}c.fillStyle='rgba(20,8,0,.35)';c.fillRect(i*64,0,3,512);c.fillRect(i*64,((i%2)*128+j*256)%512,64,3)}});plank.wrapS=plank.wrapT=T.RepeatWrapping;plank.repeat.set(3,3);
const wall=cv(512,512,c=>{c.fillStyle='#5b6fc4';c.fillRect(0,0,512,512);c.fillStyle='#6579cf';for(let i=0;i<4;i++)c.fillRect(i*128,0,64,512);c.fillStyle='#8fa1ea';for(let i=0;i<4;i++)for(let j=0;j<4;j++){c.save();c.translate(i*128+96,j*128+((i%2)*64)+30);c.beginPath();for(let k=0;k<10;k++){const a=k/10*6.283-PI/2,r=k%2?5:12;c.lineTo(Math.cos(a)*r,Math.sin(a)*r)}c.fill();c.restore()}});wall.wrapS=wall.wrapT=T.RepeatWrapping;wall.repeat.set(2,1.5);
{const f=mesh(new T.PlaneGeometry(24,26),mat(0xffffff,{map:plank,r:.55}),[0,0,3],R);f.rotation.x=-PI/2;const W=mat(0xffffff,{map:wall,r:.8});mesh(new T.PlaneGeometry(24,18),W,[0,9,-10],R);let a=mesh(new T.PlaneGeometry(26,18),W,[-12,9,3],R);a.rotation.y=PI/2;a=mesh(new T.PlaneGeometry(26,18),W,[12,9,3],R);a.rotation.y=-PI/2;a=mesh(new T.PlaneGeometry(24,18),W,[0,9,16],R);a.rotation.y=PI;a=mesh(new T.PlaneGeometry(24,26),mat(0xe8ecf8,{r:.9}),[0,18,3],R);a.rotation.x=PI/2}
const wd=0xb5733f,wk=0x8f552b;
mesh(boxes([[0,.5,-9.85,24,1,.3,0xf1f3fa,.05],[-11.85,.5,3,.3,1,26,0xf1f3fa,.05],[11.85,.5,3,.3,1,26,0xf1f3fa,.05],
 // bed: x 0..7, z -9.4..2, gap under it 2.5 high
 [.4,1.3,1.7,.7,2.6,.7,wk,.1],[6.6,1.3,1.7,.7,2.6,.7,wk,.1],[.4,1.3,-9,.7,2.6,.7,wk,.1],[6.6,1.3,-9,.7,2.6,.7,wk,.1],[3.5,2.95,-3.7,7,.7,11.4,wd,.12],[3.5,4.6,-9.5,7.4,5,.5,wd,.2],[3.5,3.6,2,7.2,2,.5,wd,.2],[3.5,3.7,-3.8,6.5,.9,10.8,0xf6f7fb,.3],
 // night stand, lamp, clock
 [-2,1.5,-8.6,3,3,2.4,wd,.12],[-2,1.9,-7.35,2.4,1,.15,0xd9955c,.05],[-2,1.9,-7.2,.4,.3,.2,0xffd23c,.08],[-2.6,3.25,-8.8,.9,.4,.9,0xf2c230,.12],[-2.6,3.9,-8.8,.3,1.2,.3,0xf2c230,.05],
 // toy box and toys
 [9.6,1.1,-7.8,3.2,2.2,3,0xe8504a,.15],[9.6,2.3,-7.8,3.5,.4,3.3,0xffd23c,.12],[9.2,3.1,-7.9,1.2,1.2,1.2,0x3fbf6a,.2],[10.4,2.95,-7.4,.9,.9,.9,0x3f9bff,.2],[9.9,3.9,-7.8,.8,.8,.8,0xb06bff,.2],
 // shelf
 [9.6,8,-9.4,4,.35,1.4,wd,.06],[8.3,8.9,-9.4,.5,1.5,1,0xe84545,.06],[8.9,8.8,-9.4,.5,1.3,1,0x3fbf6a,.06],[9.5,9,-9.4,.5,1.7,1,0xffd23c,.06],[10.6,8.8,-9.4,1.1,1.1,1.1,0xff8a3c,.2],
 // rug
 [-3,.06,3.5,9,.12,9,0xff8a5c,.05],[-3,.1,3.5,7.4,.12,7.4,0xffe2b8,.05],[-3,.14,3.5,5.4,.12,5.4,0xff8a5c,.05]]),mat(0xffffff,{vc:1,r:.6}),[0,0,0],R);
export const lampM=mat(0xffe39a,{e:0xffb84a,ei:1});mesh(rb(1.7,1.3,1.7,.2),lampM,[-2.6,5,-8.8],R);
const clk=cv(256,128,c=>{c.fillStyle='#10131c';c.fillRect(0,0,256,128);c.fillStyle='#ff4a3c';c.font='900 84px Mont';c.textAlign='center';c.fillText('3:00',128,94)});mesh(rb(1.5,.85,.6,.1),mat(0x22252c),[-1.2,3.45,-8.1],R);mesh(new T.PlaneGeometry(1.3,.65),new T.MeshBasicMaterial({map:clk,toneMapped:false}),[-1.2,3.45,-7.79],R,false);
// window with moon
{const m=cv(512,640,c=>{const g=c.createLinearGradient(0,0,0,640);g.addColorStop(0,'#101a58');g.addColorStop(1,'#4a63c8');c.fillStyle=g;c.fillRect(0,0,512,640);c.fillStyle='#fff';for(let i=0;i<70;i++)c.fillRect(h1(i)*512,h1(i+99)*520,4,4);c.fillStyle='#fff6cf';c.fillRect(290,90,130,130);c.fillStyle='#ece0a8';c.fillRect(320,120,30,30);c.fillRect(370,170,26,26);c.fillStyle='#16205c';for(let i=0;i<8;i++)c.fillRect(i*66,560-h1(i+5)*130,60,400)});
 mesh(new T.PlaneGeometry(5.4,6.6),new T.MeshBasicMaterial({map:m}),[-7.4,10,-9.95],R,false);mesh(boxes([[-7.4,10,-9.8,.25,6.6,.25,0xf4f4f6],[-7.4,10,-9.8,5.4,.25,.25,0xf4f4f6],[-7.4,13.4,-9.8,6.2,.5,.5,0xf4f4f6,.08],[-7.4,6.6,-9.6,6.4,.5,1,0xf4f4f6,.08],[-10.2,10,-9.8,.5,7,.5,0xf4f4f6,.08],[-4.6,10,-9.8,.5,7,.5,0xf4f4f6,.08]]),mat(0xffffff,{vc:1}),[0,0,0],R)}
// closet on the left wall (z -4..2), two doors
export const closet=new T.Group();R.add(closet);{mesh(boxes([[-11.6,5.2,-1,.4,10.4,7,0x07060c],[-10.6,10.6,-1,2.6,.6,7.6,0xf4efe6,.12],[-10.6,5.2,-4.5,2.6,10.6,.6,0xf4efe6,.12],[-10.6,5.2,2.5,2.6,10.6,.6,0xf4efe6,.12]]),mat(0xffffff,{vc:1,r:.6}),[0,0,0],closet)}
export const cd=[-1,1].map(s=>{const g=new T.Group();g.position.set(-9.4,0,-1+s*3.2);mesh(boxes([[0,5.2,-s*1.6,.35,10.2,3.15,0xfaf6ee,.08],[.15,7.6,-s*1.6,.2,4,2.2,0xe2d9c8,.06],[.15,2.9,-s*1.6,.2,3.8,2.2,0xe2d9c8,.06],[.35,5.2,-s*2.85,.4,.8,.25,0xffd23c,.08]]),mat(0xffffff,{vc:1,r:.6}),[0,0,0],g);R.add(g);return g});
// room door on the right wall (z 6..11), light outside
export const door=new T.Group();door.position.set(11.9,0,11.2);mesh(boxes([[-.1,5.5,-2.6,.4,11,5.2,0xd98a4e,.08],[-.35,8,-2.6,.2,3.6,3.6,0xb96f38,.06],[-.35,3,-2.6,.2,3.8,3.6,0xb96f38,.06],[-.5,5.4,-4.6,.5,.5,.5,0xffd23c,.12]]),mat(0xffffff,{vc:1}),[0,0,0],door);R.add(door);
mesh(boxes([[11.8,5.6,5.7,.7,11.6,.6,0xf4f4f6,.06],[11.8,5.6,11.5,.7,11.6,.6,0xf4f4f6,.06],[11.8,11.5,8.6,.7,.6,6.3,0xf4f4f6,.06]]),mat(0xffffff,{vc:1}),[0,0,0],R);
export const hall=mesh(new T.PlaneGeometry(5.2,11),new T.MeshBasicMaterial({color:0xe9b765,toneMapped:false}),[11.88,5.5,8.6],R,false);hall.rotation.y=-PI/2;
// blankets: big orange one on the bed, pink one with stars (sister's)
const star=cv(256,256,c=>{c.fillStyle='#ff7fb6';c.fillRect(0,0,256,256);c.fillStyle='#fff3b0';for(let i=0;i<4;i++)for(let j=0;j<4;j++){c.save();c.translate(i*64+32,j*64+32);c.beginPath();for(let k=0;k<10;k++){const a=k/10*6.283-PI/2,r=k%2?7:17;c.lineTo(Math.cos(a)*r,Math.sin(a)*r)}c.fill();c.restore()}});
export const blanket=mesh(rb(6.9,1.5,6.6,.5,4),mat(0xff7a1a,{r:.85}),[3.5,4.35,-1.5],sc),pillow=mesh(rb(4,1,2.2,.4,4),mat(0xffffff,{r:.9}),[3.5,4.6,-8],sc);
export const pink=mesh(rb(3.2,.5,2.2,.2,3),mat(0xffffff,{map:star,r:.9}),[0,0,0],sc);
export const cape=new T.Group();sc.add(cape);{const m=mat(0xffffff,{map:star,r:.9});mesh(rb(4.9,4.4,.5,.22,3),m,[0,2.6,-1.75],cape);for(const s of[-1,1]){mesh(rb(.5,4.2,3,.22,3),m,[s*2.35,2.6,-.3],cape)}mesh(rb(4.9,.6,3.2,.25,3),m,[0,4.75,-.4],cape)}
// monster: soft purple block creature with big glowing eyes and very long arms
export const mon=new T.Group();sc.add(mon);const mb=new T.Group();mon.add(mb);const mh=new T.Group();mon.add(mh);const fur=mat(0x6a48c8,{r:.8}),fur2=mat(0x4d2fa3,{r:.85}),bel=mat(0xa58cf0,{r:.8}),horn=mat(0xffc93c,{r:.4});
mesh(rb(4,4.6,2.8,.7,4),fur,[0,2.7,0],mb);mesh(rb(2.6,3,.4,.18),bel,[0,2.4,1.32],mb);for(const s of[-1,1])mesh(rb(1.5,1.1,2.2,.35),fur2,[s*1.05,.5,.35],mb);
for(let i=0;i<26;i++){const a=h1(i)*6.283;mesh(rb(.55,.8,.45,.12),i%2?fur:fur2,[Math.cos(a)*1.95,1.2+h1(i+40)*3.3,Math.sin(a)*1.3-.05],mb)}
mesh(rb(4.2,3,3,.7,4),fur,[0,1.5,0],mh);for(const s of[-1,1]){const h=mesh(rb(.6,1.3,.6,.2),horn,[s*1.3,3.3,0],mh);h.rotation.z=-s*.25;mesh(rb(.5,.9,.9,.2),fur2,[s*2.2,1.6,0],mh)}for(let i=0;i<12;i++)mesh(rb(.6,.6,.5,.12),i%2?fur:fur2,[-1.7+h1(i)*3.4,2.95,-1.2+h1(i+9)*2],mh);
const MF={};function mface(k){return MF[k]??=cv(512,384,c=>{const D='#1a0f33';c.lineCap='round';const el=(x,y,a,b,f)=>{c.fillStyle=f;c.beginPath();c.ellipse(x,y,a,b,0,0,7);c.fill()};
 for(const s of[-1,1]){const x=256+s*108;if(k=='happy'){c.strokeStyle=D;c.lineWidth=22;c.beginPath();c.arc(x,165,48,PI*1.1,PI*1.9);c.stroke();el(x+s*30,232,34,18,'rgba(255,120,190,.75)')}else if(k=='blink'){c.strokeStyle=D;c.lineWidth=20;c.beginPath();c.moveTo(x-50,140);c.lineTo(x+50,140);c.stroke()}
  else{el(x,140,80,80,D);el(x,140,70,70,'#fff7a8');const p=k=='scary'?[18,40]:k=='cry'?[48,50]:[34,38];el(x,k=='cry'?150:140,p[0],p[1],D);el(x+18,k=='cry'?126:122,15,17,'#fff');if(k=='cry'){c.strokeStyle=D;c.lineWidth=18;c.beginPath();c.moveTo(x-s*62,40);c.lineTo(x+s*42,66);c.stroke();el(x-6,222,14,20,'#7fd4ff');}
   if(k=='scary'){c.fillStyle='#4d2fa3';c.beginPath();c.moveTo(x-s*95,95);c.lineTo(x+s*95,40);c.lineTo(x+s*95,20);c.lineTo(x-s*95,20);c.fill()}}}
 if(k=='scary'){c.fillStyle=D;c.beginPath();c.roundRect(96,250,320,96,30);c.fill();c.fillStyle='#fff';for(let i=0;i<7;i++){c.beginPath();c.moveTo(108+i*43,252);c.lineTo(148+i*43,252);c.lineTo(128+i*43,300);c.fill()}for(let i=0;i<6;i++){c.beginPath();c.moveTo(130+i*43,345);c.lineTo(170+i*43,345);c.lineTo(150+i*43,304);c.fill()}}
 else if(k=='cry'){c.strokeStyle=D;c.lineWidth=18;c.beginPath();c.moveTo(196,312);for(let i=1;i<7;i++)c.lineTo(196+i*20,i%2?288:312);c.stroke()}
 else if(k=='happy'){c.fillStyle=D;c.beginPath();c.moveTo(176,250);c.quadraticCurveTo(256,370,336,250);c.closePath();c.fill();c.fillStyle='#fff';c.fillRect(206,251,28,24);c.fillRect(278,251,28,24)}
 else{el(256,300,26,30,D)}})}
const mfm=new T.MeshStandardMaterial({transparent:true,roughness:.6,emissive:0xffffff,emissiveIntensity:.25,polygonOffset:true,polygonOffsetFactor:-2});mesh(new T.PlaneGeometry(4,3),mfm,[0,1.45,1.53],mh,false);
// arms: boxes stretched between points
const seg=[...Array(4)].map(()=>mesh(rb(1,1,1,.12),fur2,[0,0,0])),hands=[0,1].map(()=>{const g=new T.Group();sc.add(g);mesh(rb(1.3,.8,1.2,.25),fur,[0,0,.2],g);for(const x of[-.45,0,.45])mesh(rb(.32,.42,1,.12),fur,[x,0,1.1],g),mesh(rb(.22,.26,.4,.08),horn,[x,-.02,1.7],g);return g});
const v1=new T.Vector3();function limb(m,a,b,w){m.visible=true;m.position.set((a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2);v1.set(...b);m.up.set(0,1,.01);m.lookAt(v1);m.scale.set(w,w,Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2])+w*.5)}
export function arm(i,a,b,bend=[0,1.2,0],w=.62,look){const m=[(a[0]+b[0])/2+bend[0],(a[1]+b[1])/2+bend[1],(a[2]+b[2])/2+bend[2]];limb(seg[i*2],a,m,w);limb(seg[i*2+1],m,b,w*.92);const h=hands[i];h.visible=true;h.position.set(...b);const l=look||[2*b[0]-m[0],2*b[1]-m[1],2*b[2]-m[2]];h.lookAt(...l)}
export function monster(q={}){const{x=0,y=0,z=0,ry=0,s=1,face='calm',head=false,hy=0,hx=0,hz=0,bob=0}=q;mon.visible=true;mon.position.set(x,y,z);mon.rotation.set(0,ry,0);mon.scale.setScalar(s);mb.visible=!head;mh.position.set(0,head?0:4.9+bob,head?0:.15);mh.rotation.set(hx,hy,hz);const f=mface(face);if(mfm.map!==f){mfm.map=f;mfm.emissiveMap=f;mfm.needsUpdate=true}mfm.emissiveIntensity=q.glow??.22;
 const W=(a,b,c)=>{const C=Math.cos(ry),S=Math.sin(ry);return[x+s*(a*C+c*S),y+s*b,z+s*(-a*S+c*C)]};q.W=W;if(q.la)arm(0,W(-1.9,4.1,.2),W(...q.la),q.lb||[0,-.4,0],.75*s,q.ll&&W(...q.ll));if(q.ra)arm(1,W(1.9,4.1,.2),W(...q.ra),q.rb||[0,-.4,0],.75*s,q.rl&&W(...q.rl))}
export function resetS(){E.reset();E.world.visible=false;E.clouds.visible=false;E.sky.visible=false;for(const o of[mia.g,mon,pink,cape,...seg,...hands])o.visible=false;blanket.visible=pillow.visible=true;blanket.position.set(3.5,4.35,-1.5);blanket.scale.set(1,1,1);blanket.rotation.set(0,0,0);cd[0].rotation.y=0;cd[1].rotation.y=0;door.rotation.y=0;hall.visible=false;lampM.emissiveIntensity=.05;pink.rotation.set(0,0,0);pink.scale.setScalar(1);cape.scale.setScalar(1)}
