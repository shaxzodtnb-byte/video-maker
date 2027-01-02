// props for "the sun is a balloon" (ep 3) and "jokes are illegal" (ep 4)
import * as E from '../eng.js';
import {prop,plane,label,P,C} from './world.js';
import {SOFT} from './fix.js';
const {T,boxes,mat,mesh,rb,sc,cv}=E;
// ---------- the sun: origin = centre, radius 2.6
const sunFace=(st,m)=>{const c=document.createElement('canvas');c.width=c.height=400;const g=c.getContext('2d'),D='#5a2500';g.lineCap='round';g.strokeStyle=D;g.fillStyle=D;
 for(const x of[120,280]){if(st=='happy'){g.lineWidth=16;g.beginPath();g.moveTo(x-34,172);g.quadraticCurveTo(x,120,x+34,172);g.stroke()}else{g.beginPath();g.ellipse(x,155,24,34,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.ellipse(x+8,142,9,11,0,0,7);g.fill();g.fillStyle=D}}
 g.fillStyle='rgba(255,80,40,.45)';for(const x of[66,334]){g.beginPath();g.ellipse(x,225,32,20,0,0,7);g.fill()}
 g.lineWidth=15;if(st=='sad'){g.beginPath();g.moveTo(155,290);g.quadraticCurveTo(200,245,245,290);g.stroke();g.beginPath();g.moveTo(85,100);g.lineTo(140,82);g.moveTo(315,100);g.lineTo(260,82);g.stroke()}else if(st=='happy'){g.fillStyle='#8a1f10';g.beginPath();g.moveTo(135,225);g.quadraticCurveTo(200,345,265,225);g.closePath();g.fill();g.stroke()}else{g.beginPath();g.moveTo(140,235);g.quadraticCurveTo(200,290,260,235);g.stroke()}
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
const SF={smile:sunFace('smile'),sad:sunFace('sad'),happy:sunFace('happy')};
prop('sunb',[]);
{const g=P.sunb,body=new T.MeshStandardMaterial({color:0xffc21a,emissive:0xff9a00,emissiveIntensity:.55,roughness:.28});const s=mesh(new T.SphereGeometry(2.6,40,30),body,[0,0,0],g,false);s.scale.y=1.06;
 mesh(new T.ConeGeometry(.5,.7,16),body,[0,-2.95,0],g,false);
 for(let i=0;i<12;i++){const a=i/12*6.283,r=mesh(rb(.5,1.15,.3,.14),new T.MeshStandardMaterial({color:0xff9d1a,emissive:0xff7a00,emissiveIntensity:.6}),[Math.cos(a)*3.45,Math.sin(a)*3.5,-.3],g,false);r.rotation.z=a-Math.PI/2}
 const f=new T.Mesh(new T.PlaneGeometry(3.5,3.5),new T.MeshBasicMaterial({map:SF.smile,transparent:true,toneMapped:false}));f.position.set(0,0,2.72);g.add(f);g.fc=f;
 const gl=cv(256,256,c=>{const q=c.createRadialGradient(128,128,30,128,128,128);q.addColorStop(0,'rgba(255,214,90,.75)');q.addColorStop(1,'rgba(255,190,60,0)');c.fillStyle=q;c.fillRect(0,0,256,256)});
 const h=new T.Sprite(new T.SpriteMaterial({map:gl,transparent:true,depthWrite:false,toneMapped:false}));h.scale.set(13,13,1);h.position.z=-1.2;g.add(h);
 // small glow for Seven's antenna
 prop('glowb',[]);const k=new T.Sprite(new T.SpriteMaterial({map:gl,transparent:true,depthWrite:false,toneMapped:false}));k.scale.set(6,6,1);P.glowb.add(k)}
export const sunface=k=>{if(P.sunb.fc.material.map!==SF[k]){P.sunb.fc.material.map=SF[k]}};
const str=mesh(new T.CylinderGeometry(.07,.07,1,8),mat(0xfff4dc,{r:.6}),[0,0,0],sc,false);str.visible=false;
const A_=new T.Vector3(),B_=new T.Vector3(),U_=new T.Vector3(0,1,0);
// string from the sun's knot to an actor's right hand (or to an explicit end point)
export function string(k){str.visible=!!k;if(!k)return;const s=P.sunb,sz=s.scale.x;A_.set(s.position.x,s.position.y-3.2*sz,s.position.z);if(typeof k=='string'){C[k].g.updateMatrixWorld(true);C[k].P.rah.getWorldPosition(B_)}else B_.set(...k);str.position.copy(A_).add(B_).multiplyScalar(.5);const d=A_.clone().sub(B_);str.scale.set(1,d.length(),1);str.quaternion.setFromUnitVectors(U_,d.normalize())}
// platform of the sun holder, top y=9
prop('perch',[[0,8.6,0,11,.8,6,0xf4efe6,.12],[0,8.85,0,11.3,.34,6.3,0xffc928,.1],[0,4.1,0,3,8.2,3,0xe3dccd,.1],[0,.4,0,5.2,.8,5.2,0xcfc6b4,.1],[0,7.6,0,5,1.1,4,0xcfc6b4,.1]]);
P.perch.lb=plane(P.perch,5.4,.72,[0,8.48,3.06],0,720,96,label('#f4efe6','#b5452f','SUN HOLDER',82));
// golden mayor: body and head are separate so that the head can fall
const GO=()=>mat(0xffffff,{vc:1,r:.28,m:.55}),Y=0xffc93a,Y2=0xe0a51e;
prop('statue',[[0,.9,0,4.4,1.8,3.4,0xcfc6b4,.1],[0,1.9,0,3.6,.3,2.8,0xe8e1d2,.1],[-.55,3,0,1,2,1.1,Y2,.1],[.55,3,0,1,2,1.1,Y2,.1],[0,5,0,2.2,2.1,1.2,Y,.14],[-1.6,5.2,0,.9,2,1,Y,.14],[1.6,6.8,0,.9,2.2,1,Y,.14]],{m:GO()});
plane(P.statue,3.6,1.1,[0,.95,1.72],0,480,146,label('#cfc6b4','#5a2a7a','OUR HERO',92));
prop('sthead',[[0,0,0,1.8,1.6,1.6,Y,.2],[0,.85,0,2.7,.2,2.5,Y2],[0,1.6,0,1.7,1.4,1.6,Y2,.05],[-.36,-.28,.84,.62,.2,.14,Y2],[.36,-.28,.84,.62,.2,.14,Y2],[-.38,.2,.82,.2,.3,.06,0x7a4a00],[.38,.2,.82,.2,.3,.06,0x7a4a00]],{m:GO()});
prop('sandw',[[0,-.42,0,2.1,.34,1.5,0xe0a050,.15],[0,-.18,0,2.3,.14,1.7,0x5fcf52,.05],[0,-.02,0,2.1,.18,1.6,0xff6b5a,.05],[0,.13,0,2.2,.12,1.65,0xffd23c,.03],[0,.36,0,2.1,.36,1.5,0xe0a050,.16]]);
prop('oldsand',[[0,-.42,0,2.1,.34,1.5,0x9aa06a,.15],[0,-.18,0,2.3,.14,1.7,0x4f7a3f,.05],[0,-.02,0,2.1,.18,1.6,0x8a5a4a,.05],[0,.13,0,2.2,.12,1.65,0xa8b04a,.03],[0,.36,0,2.1,.36,1.5,0x8f9a66,.16],[-.5,.58,.2,.5,.12,.4,0x6f9a5a,.05],[.55,.58,-.2,.4,.12,.5,0x6f9a5a,.05]]);
// ice cream truck, front +x
{const L=[[-.8,3.4,0,8.4,4.6,4.4,0xfff4f8,.35],[4.4,2.4,0,2.6,2.8,4.2,0xff9cc6,.3],[4.3,4.3,0,1.8,1.4,3.9,0x9fd6ff,.15],[-.8,1.3,0,11.4,.6,4.5,0xff6fa8,.1],[-.8,6,2.9,6.4,.25,1.8,0xff6fa8,.05],[-1,4.5,2.22,5,1.7,.1,0x5a3040],[-1,3.55,2.5,5.4,.25,.7,0xffffff,.05],[-1,7,0,1.5,1.6,1.5,0xe0a050,.3],[-1,8.3,0,2.3,1.5,2.3,0xff9cc6,.6],[-1,9.4,0,1.6,1.1,1.6,0xfff4f8,.5],[-1,10.1,0,.6,.6,.6,0xe8364a,.28]];for(const x of[-3.6,3.6])for(const z of[-2.1,2.1])L.push([x,.95,z,1.9,1.9,.7,0x22252c,.4],[x,.95,z*1.17,.8,.8,.1,0xcfd6e2,.1]);prop('ictruck',L)}
plane(P.ictruck,6,1.1,[-1,2.55,2.24],0,720,132,label('#fff4f8','#e8364a','FREE ICE CREAM',90));
prop('icecream',[[0,-.55,0,.55,1,.55,0xe0a050,.12],[0,.2,0,.95,.75,.95,0xff9cc6,.36],[0,.75,0,.7,.55,.7,0xfff4f8,.26]]);
// beds seen from above: everything stands upright, the sleeper stands between pillow and blanket
prop('bed',[[0,4.4,-1.6,6.4,9.6,.6,0x8b5a34,.2],[0,4.4,-1.2,5.8,9,.5,0xf4efe6,.25],[0,7.1,-.95,4.2,2.6,.6,0xffffff,.28]]);
prop('blank',[[0,2.1,1.15,6,5,.5,0x3f86ff,.25],[0,4.45,1.2,6.1,.7,.6,0xffffff,.2]]);prop('bed2',P.bed.userData.list);prop('blank2',P.blank.userData.list.map((b,i)=>i?b:[...b.slice(0,6),0xff8a3c,.25]));
prop('bwall',[[0,6,-3.4,44,40,.6,0x4a4470],[-8.5,10.5,-3,.3,.3,.3,0xffffff]]);
// ---------- the giant: a head under the ground, the town on top of it
const gc=document.createElement('canvas');gc.width=1000;gc.height=800;const gt=new T.CanvasTexture(gc);gt.colorSpace=T.SRGBColorSpace;gt.anisotropy=8;
const GR=0x6fc46a,GD=0x4fa54e;
prop('gianth',[[0,7,-8,26,18,18,GR,3.4],[0,16.4,-8,27.5,2.4,20,0x8a5a34,1],[0,17.6,-8,28,1.1,20.6,0x74cf5a,.5],[-13.6,7,-8,2.6,5,4,GD,1],[13.6,7,-8,2.6,5,4,GD,1],[0,7.7,1.4,3.2,2.8,2.2,GD,1],[0,-1.2,10,170,1.6,110,0x74cf5a]]);
{const L=[],col=[0xffc857,0xff8a5c,0x9fd6ff,0xff9cc6,0xb79cff,0xfff4dc],rf=[0xb5502f,0x3a5fa8,0x7a3fa0];[[-10.5,-4,2.6,3.2],[-7,-5.5,2.4,4.6],[-3.6,-3.6,2.5,2.8],[7,-5,2.6,4.2],[10.4,-3.8,2.6,3],[3.8,-3.8,2.3,2.6],[-9,-11,3,6],[-4,-11.5,3,7.6],[4.5,-11.5,3.2,6.6],[9.5,-11,3,7.8]].forEach(([x,z,w,h],i)=>{L.push([x,18+h/2,z,w,h,w,col[i%6],.15],[x,18.2+h,z,w+.5,.5,w+.5,rf[i%3],.1],[x,18.8,z+w/2+.03,.6,1.2,.08,0x6b3d1c]);for(let y=20.4;y<18+h-.5;y+=1.3)for(const q of[-.55,.55])L.push([x+q,y,z+w/2+.03,.55,.65,.08,0xfff6c0])});
 L.push([0,20,-5.4,3.4,4,2.6,0xf4efe6,.1],[0,22.2,-5.4,3.9,.5,3.1,0xffc928,.1],[0,19,-4.05,1,2,.1,0x7a3fa0]);for(const[x,z]of[[-12.3,-2],[-5.4,-1.6],[5.6,-1.5],[12.4,-2],[1.9,-2]])L.push([x,18.8,z,.3,1.4,.3,0x8a5a34],[x,20,z,1.3,1.3,1.3,0x3fa845,.3]);prop('gtown',L)}
mesh(new T.PlaneGeometry(21,16.8),new T.MeshBasicMaterial({map:gt,transparent:true,toneMapped:false}),[0,7.1,1.06],P.gianth,false);
// state: sleep, cry, open, laugh; m = mouth 0..2
let gk='';export function giant(st,m=0,bl=0){const k=st+m+bl;if(k==gk)return;gk=k;const g=gc.getContext('2d'),D='#173a1c';g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,1000,800);g.translate(0,-70);g.lineCap='round';g.strokeStyle=D;
 const Q=(a,w)=>{g.lineWidth=w;g.beginPath();g.moveTo(a[0],a[1]);g.quadraticCurveTo(...a.slice(2));g.stroke()};
 for(const s of[-1,1]){const x=500+s*255;if(st=='laugh')Q([x-85,330,x,210,x+85,330],30);else if((st=='open'||st=='glad')&&!bl){g.fillStyle='#fff';g.beginPath();g.ellipse(x,290,92,104,0,0,7);g.fill();g.lineWidth=16;g.stroke();g.fillStyle=D;g.beginPath();g.ellipse(x,302,50,60,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.ellipse(x+18,278,18,22,0,0,7);g.fill()}else Q([x-85,290,x,360,x+85,290],28);
  if(st=='cry'||st=='open'){Q([x-s*-70,130+0,x,150,x-s*80,110],26);g.fillStyle='rgba(120,205,255,.95)';g.beginPath();g.roundRect(x-26,385,52,300,26);g.fill()}else Q([x-70,150,x,110,x+70,150],26)}
 if(st=='laugh'||m){const w=st=='laugh'?190:110,h=(st=='laugh'?90:50)+m*45;g.fillStyle='#6a1626';g.beginPath();if(st=='laugh'){g.moveTo(500-w,530);g.quadraticCurveTo(500,530+h*2.4,500+w,530);g.closePath()}else g.ellipse(500,648,w,h*.72,0,0,7);g.fill();g.lineWidth=22;g.stroke();if(st=='laugh'){g.fillStyle='#fff';g.fillRect(500-w+45,541,2*w-90,34)}}
 else if(st=='sleep'||st=='glad')Q([430,610,500,640,570,610],24);else Q([390,670,500,570,610,670],26);
 gt.needsUpdate=true}
giant('sleep');
prop('icecream2',P.icecream.userData.list);
prop('banana',[[-.55,.18,0,.7,.34,.34,0xffd83c,.12],[0,0,0,.8,.36,.36,0xffd83c,.12],[.55,.18,0,.7,.34,.34,0xffd83c,.12],[.95,.42,0,.25,.3,.2,0x6b4a1a,.05]]);
{const L=[[0,8.6,0,12,.7,.8,0x3a414e],[0,.35,0,12,.7,.8,0x3a414e]];for(let x=-5.6;x<=5.7;x+=1.6)L.push([x,4.4,0,.38,8.4,.38,0x8b93a1,.12]);L.push([0,5,-6,18,16,.6,0x6a6478]);prop('bars',L)}
prop('boreb',[[0,7.4,-10.3,14.9,6.9,.2,0x8b5a34]]);plane(P.boreb,14.2,6.3,[0,7.4,-10.15],0,1024,454,(c,w,h)=>{c.fillStyle='#1f5a44';c.fillRect(0,0,w,h);c.fillStyle='#fff';c.textAlign='center';c.font='900 120px Mont';c.fillText('HOW TO BE',w/2,180);c.fillStyle='#ffd83c';c.fillText('BORING',w/2,330)});
prop('borbig',[[0,9.2,-10.3,14.9,10.5,.2,0x8b5a34]]);plane(P.borbig,14.2,9.9,[0,9.2,-10.15],0,1024,714,(c,w,h)=>{c.fillStyle='#1f5a44';c.fillRect(0,0,w,h);c.fillStyle='#fff';c.textAlign='center';c.font='900 92px Mont';c.fillText('HOW TO BE',w/2,170);c.fillStyle='#ffd83c';c.fillText('BORING',w/2,285)});
prop('sign',[[0,2.6,0,.4,5.2,.4,0x8a5a34],[0,6.4,.1,6.4,4,.35,0xffffff,.15]]);plane(P.sign,6,3.7,[0,6.4,.3],0,720,444,(c,w,h)=>{c.fillStyle='#e8364a';c.fillRect(0,0,w,h);c.fillStyle='#fff';c.fillRect(18,18,w-36,h-36);c.fillStyle='#e8364a';c.textAlign='center';c.font='900 150px Mont';c.fillText('NO',w/2,190);c.fillText('JOKES',w/2,350)});
for(const k of['sunb','glowb','sandw','oldsand','icecream','icecream2','bed','bed2','blank','blank2','bwall','banana','gianth','gtown','sthead','boreb','borbig','sign'])SOFT.add(k);

