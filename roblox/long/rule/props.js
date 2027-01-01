// props for the two "one rule" Shorts
import * as E from '../eng.js';
import {prop,plane,label,P,DUCKS,C} from './world.js';
const {T,boxes,mat,mesh,sc}=E,M=mat(0xffffff,{vc:1,r:.6});
// town hall as a whole building, front face z=0
prop('thall',[[0,5,-4,12,10,8,0xf4efe6,.1],[0,10.4,-4,13.2,.8,9.2,0xffc928,.1],[0,.25,1.2,13,.5,3.4,0xd9d4c9,.05],[0,8.2,.6,12.8,.9,1.4,0xffc928,.08],...[-5.4,-2.9,2.9,5.4].map(x=>[x,4.1,.8,.9,7.4,.9,0xffffff,.1]),[0,3.4,.1,4,6,.3,0x7a3fa0,.08],[0,3.4,.28,.14,5.6,.06,0x4a2a6a],[-.45,3.2,.35,.22,1.2,.2,0xffc928,.05],[.45,3.2,.35,.22,1.2,.2,0xffc928,.05],...[-4.2,4.2].map(x=>[x,4.4,.06,1.4,3,.2,0x8fd0ff,.05])]);
plane(P.thall,8,.84,[0,8.2,1.32],0,800,84,label('#ffc928','#5a2a7a','TOWN HALL',80));P.stall.children[1].visible=false;
{const L=[];let k=0;for(let y=0;y<6;y++)for(let z=0;z<4-(y>>1);z++)for(let x=0;x<5-Math.floor(y*.75);x++){const n=5-Math.floor(y*.75),m=4-(y>>1);L.push([(x-(n-1)/2)*2.2+(y%2?.25:0),.5+y*.92,(z-(m-1)/2)*1.6,2.1,.95,1.4,[0xd9903f,0xe8b060,0xc77f30][k++%3],.35])}prop('pile',L)}
prop('rubble',[[-3.5,.6,-3,5,1.2,4,0xf4efe6,.1,.3],[3.4,.5,-2.4,4.6,1,3.6,0xf4efe6,.1,-.4],[0,.9,-4.5,6,1.8,3,0xffc928,.1,.1],[-5,.5,.4,3.8,.9,.9,0xffffff,.1,.7],[4.6,.5,1,3.8,.9,.9,0xffffff,.1,-.5],[1,.3,1.2,3.4,.4,2,0x7a3fa0,.05,.5]]);
// duck limousine: front +x
{const Y=0xffffff,D=0x22252c,L=[[0,2.2,0,11,2.2,4.4,Y,.35],[-.6,4,0,7.4,1.6,4.1,Y,.3],[3.3,4,0,.5,1.3,3.7,0x9fd6ff,.1],[-.6,4.9,0,7.6,.3,4.3,0xffc928,.1],[5.6,1.9,1.4,.2,.6,.8,0xfff6c8,.05],[5.6,1.9,-1.4,.2,.6,.8,0xfff6c8,.05],[0,1.1,0,11.4,.4,4.5,0xffc928]];for(const x of[-3.4,3.6])for(const z of[-2.1,2.1])L.push([x,.95,z,1.9,1.9,.7,D,.4],[x,.95,z*1.17,.8,.8,.1,0xffc928,.1]);for(const x of[-2.8,-.6,1.6])L.push([x,4.05,2.06,1.7,1,.1,0x9fd6ff,.05]);prop('limo',L)}
plane(P.limo,6.4,1.1,[0,2.4,2.23],0,640,110,label('#ffffff','#e8503a','DUCKS ONLY',86));
// secret machine, its screen is drawn by valscr
prop('mach',[[0,1.7,0,4.6,3.4,2.6,0x7a3fa0,.2],[0,.25,0,5.2,.5,3.2,0x3a2a5c,.1],[0,3.5,0,5,.35,3,0xffc928,.1],[0,5.9,-.2,5.4,4.3,1.4,0x3a2a5c,.3],[0,8.3,-.2,1.2,.6,1,0xffc928,.2],[0,8.9,-.2,.7,.7,.7,0xff5a5a,.3],[-1.2,2.2,1.4,1.3,1.3,.3,0x22252c,.2],[-1.2,2.2,1.56,.9,.16,.1,0x8b93a1],[-1.2,2.6,1.56,.9,.16,.1,0x8b93a1],[-1.2,1.8,1.56,.9,.16,.1,0x8b93a1],[1.1,2.2,1.38,1.6,.35,.25,0xffc928,.05]]);
const sv=document.createElement('canvas');sv.width=900;sv.height=640;const svt=new T.CanvasTexture(sv);svt.colorSpace=T.SRGBColorSpace;mesh(new T.PlaneGeometry(4.7,3.34),new T.MeshBasicMaterial({map:svt,toneMapped:false}),[0,5.9,.53],P.mach,false);
let lv='';export function valscr(top,big,col='#35e0ff'){const k=top+big+col;if(k==lv)return;lv=k;const c=sv.getContext('2d');c.fillStyle='#0c1026';c.fillRect(0,0,900,640);c.strokeStyle=col;c.lineWidth=20;c.strokeRect(20,20,860,600);c.textAlign='center';c.textBaseline='middle';c.fillStyle='#fff';c.font='800 84px Mont';c.fillText(top,450,135);c.fillStyle=col;let px=330;c.font=`900 ${px}px Mont`;px=Math.min(px,px*780/Math.max(1,c.measureText(big).width));c.font=`900 ${px}px Mont`;c.fillText(big,450,380);svt.needsUpdate=true}
valscr('SECRET?','...');
// shop window that holds Seven
prop('shopwin',[[-5,5,-1.5,2.4,10,5,0xff8a5c,.1],[5,5,-1.5,2.4,10,5,0xff8a5c,.1],[0,10.2,-1.5,12.6,2.6,5.4,0xff8a5c,.1],[0,.9,-1.5,7.8,1.8,5,0xc9603a,.05],[0,1.85,-1.5,7.6,.2,4.6,0xffd9a0],[0,5.4,-3.8,7.8,7.4,.3,0x3a2a5c],[-3.7,5.4,.95,.3,7.4,.3,0xffffff,.05],[3.7,5.4,.95,.3,7.4,.3,0xffffff,.05],[0,1.9,.95,7.6,.3,.5,0xffffff,.05],[0,8.9,.95,7.6,.3,.3,0xffffff,.05],...[...Array(7)].map((_,i)=>[-5.4+i*1.8,11.9,1.6,1.8,.35,3.2,i%2?0xffffff:0xe8503a])]);
plane(P.shopwin,8,1.5,[0,10.2,1.24],0,640,120,label('#ff8a5c','#ffffff','SECRET SHOP',100));
{const g=new T.PlaneGeometry(7.1,6.8),m=new T.MeshStandardMaterial({color:0xcfeeff,transparent:true,opacity:.14,roughness:.05});mesh(g,m,[0,5.4,1],P.shopwin,false)}
prop('tagp',[[0,0,0,3.9,1.5,.14,0xffffff,.1],[0,-1,0,.2,1,.14,0x8a5a34]]);plane(P.tagp,3.7,1.3,[0,0,.09],0,440,156,label('#ffffff','#e8364a','PRICE:\n1 REAL SECRET',66));
// bike
{const L=[];L.push([0,2.5,0,2.8,.28,.28,0xe8364a],[-.9,1.95,0,.28,1.5,.28,0xe8364a],[1.4,2.4,0,.28,2.4,.28,0xe8364a],[-.4,1.35,0,2.6,.26,.26,0xe8364a],[-.95,2.85,0,1.1,.28,.6,0x22252c,.1],[1.4,3.6,0,.28,.28,1.9,0x8b93a1],[1.9,3.0,0,.9,.7,1,0xffc928,.1]);prop('bike',L);for(const x of[-1.75,1.75]){mesh(new T.TorusGeometry(1.1,.2,12,28),mat(0x22252c),[x,1.3,0],P.bike);mesh(new T.CylinderGeometry(.22,.22,.4,12),mat(0xc9ced8),[x,1.3,0],P.bike).rotation.x=Math.PI/2;for(let i=0;i<4;i++){const q=mesh(new T.BoxGeometry(.07,2.1,.07),mat(0xc9ced8),[x,1.3,0],P.bike);q.rotation.z=i*Math.PI/4}}}
// vault with TOP SECRET
prop('safe',[[0,2,0,4.2,4,3,0x55606e,.15],[0,2,1.55,3.4,3.2,.2,0x8b93a1,.1],[.6,2,1.8,1.1,1.1,.3,0xffc928,.3],[-1,2,1.75,.3,1.6,.2,0x3a414e]]);plane(P.safe,3,.6,[0,3.2,1.67],0,400,80,label('#22252c','#ff5a5a','TOP SECRET',62));
// birthday table
prop('ptable',[[0,2.1,0,7,.3,3,0xffffff,.05],[0,1.9,1.5,7,.7,.1,0xff6fa8],[-3,1,0,.35,2,2.4,0xd9a066],[3,1,0,.35,2,2.4,0xd9a066],[-1.1,2.75,0,2,1,2,0xff9cc6,.2],[-1.1,3.35,0,2.1,.25,2.1,0xffffff,.1],...[-1.6,-1.1,-.6].map(x=>[x,3.8,0,.14,.7,.14,0x3f86ff]),...[-1.6,-1.1,-.6].map(x=>[x,4.25,0,.16,.24,.16,0xffd23c]),...[-2.7,2.7].flatMap(x=>[[x,2.3,.5,1,.1,1,0xffffff],[x,2.3,-.7,1,.1,1,0xffffff]])]);
prop('chairp',[[0,1.3,0,1.9,.3,1.9,0x3f86ff,.08],[0,2.7,-.85,1.9,2.6,.28,0x3f86ff,.08],...[[-.75,-.75],[.75,-.75],[-.75,.75],[.75,.75]].map(([x,z])=>[x,.6,z,.24,1.3,.24,0x2b5fb8])]);for(const k of['chairq','chairr','chairs'])prop(k,P.chairp.userData.list);
{const B=(n,c)=>prop(n,[[0,0,0,1.5,1.8,1.5,c,.7],[0,-2.2,0,.07,2.8,.07,0xffffff]]);B('bal1',0xff5a5a);B('bal2',0xffd23c);B('bal3',0x3f86ff)}
prop('banner',[[0,0,0,8,1.7,.15,0xffd23c,.1],[-4,-2.6,0,.3,7,.3,0xffffff],[4,-2.6,0,.3,7,.3,0xffffff]]);plane(P.banner,7.6,1.4,[0,0,.1],0,640,118,label('#ffd23c','#e8364a','TOBI IS 10!',92));
prop('crate',[[0,1,0,3.2,2,3.2,0xc98044,.1],[0,1,1.62,2.6,.3,.1,0x8f5428]]);prop('box7',[[0,1.2,0,3.4,2.4,2.6,0x8b93a1,.15],[0,2.5,0,3.6,.3,2.8,0xffd23c,.1]]);
prop('sbread',[[0,0,0,1.15,.75,1.1,0xd9903f,.35],[0,.3,0,1.0,.25,.95,0xe8b060,.1]]);
// bun
prop('bun',[[0,0,0,2.4,1,2.4,0xd9903f,.48],[0,.5,0,2.1,.7,2.1,0xe8a850,.34],...[[-.5,.2],[.3,.5],[.5,-.3],[-.1,-.5],[0,0]].map(([x,z])=>[x,.87,z,.22,.08,.14,0xfff3d0])]);
// crown for the big duck
const crown=new T.Group();mesh(boxes([[0,0,0,.72,.18,.72,0xffc928,.03],...[[-.28,-.28],[.28,-.28],[-.28,.28],[.28,.28],[0,.3],[0,-.3]].map(([x,z])=>[x,.2,z,.14,.34,.14,0xffc928,.03]),[0,.05,.38,.14,.14,.06,0xff3b5c]]),mat(0xffffff,{vc:1,r:.3,m:.4,e:0x5a3a00,ei:.5}),[0,1.8,.55],crown);crown.scale.set(.8,.75,.8);DUCKS[0].add(crown);crown.visible=false;
export const crownOn=v=>{crown.visible=!!v};export const bigduck=0;
