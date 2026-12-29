// sets and cast for the body-swap story
import * as E from '../eng.js';
const {T,boxes,mat,mesh,rb,sc,person,cv}=E;
const M=mat(0xffffff,{vc:1,r:.7});
const set=list=>{const g=new T.Group();mesh(boxes(list),M,[0,0,0],g);g.userData.list=list;g.visible=false;sc.add(g);return g};
const G=(skin,shirt,pants,hair,glove,o={})=>person({skin,shirt,pants,shoe:o.shoe??0x2b2b33,hair,glove,kind:o.kind,scale:o.scale,trim:o.trim});
const add=(R,list,par='hd')=>{const h=par=='hd'?R.P.hd:R.b;for(const[x,y,z,sx,sy,sz,c]of list)mesh(rb(sx,sy,sz,.1),mat(c,{r:.55}),[x,y,z],h)};
const hairCap=(c)=>[[0,1.56,-.04,1.74,.34,1.64,c],[0,1.1,-.72,1.72,.95,.24,c]];
export const C={};
C.t=G(0xf2b98a,0xff7a1a,0x2c4a86,0x4a2a1a,0xffd23c,{kind:'hero',shoe:0xf4f4f6});
C.s=E.seven;
C.r=G(0xf0b48a,0xd22f3a,0x23252e,0x1b1b1f,0x6b4126,{scale:1.08});add(C.r,[...hairCap(0x1b1b1f),[0,1.82,.3,.5,.5,.9,0x1b1b1f],[-.3,1.75,.2,.3,.4,.5,0x1b1b1f]]);add(C.r,[[0,3.0,.57,.3,2,.06,0xf4f4f6],[0,3.95,0,2.1,.2,1.16,0xf4f4f6]],'b');
C.c=G(0xc98a5e,0x8d96a6,0x2a3448,0x222222,0x333a48,{scale:1.38});add(C.c,[[0,1.56,0,1.66,.16,1.54,0x5a4636],[0,.3,.74,1.1,.4,.12,0x5a4636]]);add(C.c,[[-1.05,3.55,0,.5,.8,1.2,0x8d96a6],[1.05,3.55,0,.5,.8,1.2,0x8d96a6],[0,3.3,.58,.5,.5,.06,0xffd23c]],'b');
C.m=G(0xe8ac80,0x16b3a6,0x1d2b52,0x6b2f1a,0xe85fa0,{scale:.98,shoe:0xf4f4f6});add(C.m,[...hairCap(0x6b2f1a),[0,.7,-.95,.6,1.4,.4,0x6b2f1a],[0,1.45,.62,1.66,.14,.36,0xff5fa2]]);add(C.m,[[0,3.6,.58,1.2,.2,.06,0xf4f4f6]],'b');
C.j=G(0xd99a6c,0x2447a8,0x16203c,0x20140e,0x22242c,{scale:1.1});add(C.j,[...hairCap(0x20140e),[0,1.82,0,1.8,.36,1.7,0x1c2f70],[0,1.68,.82,1.5,.12,.5,0x1c2f70],[0,1.9,.88,.34,.3,.06,0xffd23c]]);add(C.j,[[0,2.3,0,2.1,.34,1.18,0x101018],[-.5,3.4,.57,.36,.4,.06,0xffd23c]],'b');
C.g=G(0xf3c7a8,0x3f9b57,0x6b5a48,0xf4f4f6,0x8a8f98,{scale:.94});add(C.g,[[-.8,1.0,-.1,.24,.9,1.2,0xf4f4f6],[.8,1.0,-.1,.24,.9,1.2,0xf4f4f6],[0,1.0,-.75,1.6,.9,.2,0xf4f4f6],[0,.34,.78,.8,.22,.12,0xf4f4f6]]);add(C.g,[[0,2.9,.58,1.3,1.7,.08,0x3f5e8c]],'b');
export const NAME={t:['TOBI','#ff7a1a'],s:['SEVEN','#3f86ff'],r:['REX','#e8364a'],c:['COACH','#6b7385'],m:['MAYA','#16b3a6'],j:['JENNY','#2447a8'],g:['GRANDPA','#3f9b57']};
for(const k in C)C[k].g.visible=false;
// ---------- props (placed per shot)
const P={};export {P};
const prop=(k,list)=>P[k]=set(list);
prop('rack',[[0,2.1,0,5,.35,.35,0x9a5b3a],[-2.4,1.1,0,.35,2.2,.35,0x8a4e30],[2.4,1.1,0,.35,2.2,.35,0x8a4e30],[0,.9,0,5,.2,.2,0x7a4228],[-1,1.5,0,.18,1.2,.18,0x7a4228],[1,1.5,0,.18,1.2,.18,0x7a4228]]);
prop('brick',[[0,.25,0,1,.5,.6,0xb5452f]]);
{const L=[];for(let x=-16;x<=16;x+=2.4){L.push([x,1.4,0,.5,2.8,.4,0x9a6a42])}L.push([0,2.2,0,33,.3,.25,0xb57d4f],[0,1,0,33,.3,.25,0xb57d4f]);prop('fence',L)}
prop('cart',[[0,1.5,0,3.4,1.5,2.4,0x9a6a42],[0,2.3,0,3.2,.5,2.2,0xf6f4ef],[-.6,2.6,.2,1.4,.5,1.2,0xffffff],[.7,2.6,-.3,1.2,.4,1,0xe9f0ff],[-1.3,.45,1.2,.9,.9,.3,0x333842],[1.3,.45,1.2,.9,.9,.3,0x333842],[-1.3,.45,-1.2,.9,.9,.3,0x333842],[1.3,.45,-1.2,.9,.9,.3,0x333842]]);
prop('bell',[[0,0,0,1.8,1.8,.5,0x7a1d1d],[0,0,.45,1.3,1.3,.6,0xf2b632],[0,0,.85,.5,.5,.3,0xffd86b]]);
prop('turn',[[0,0,0,.6,5.6,.6,0x55606e],[1.9,.1,0,3.4,.42,.42,0xd9783a],[-1.9,.1,0,3.4,.42,.42,0xd9783a],[0,.1,1.9,.42,.42,3.4,0xd9783a],[0,.1,-1.9,.42,.42,3.4,0xd9783a]]);
prop('lever',[[0,.4,0,2,.8,1.6,0x3a414e],[0,1.9,0,.4,2.6,.4,0xc9ced8],[0,3.3,0,.9,.7,.7,0xdfe4ee]]);
prop('toolbox',[[0,.6,0,2.4,1.2,1.3,0xd33a3a],[0,1.45,0,1.4,.2,.25,0x333842]]);
prop('spoon',[[0,0,0,.18,1.5,.14,0xb57d4f],[0,.95,0,.6,.55,.2,0xb57d4f]]);
prop('bowl',[[0,0,0,1.5,.6,1.5,0x7ec8ff],[0,.34,0,1.25,.1,1.25,0xfff2cf]]);
prop('table',[[0,2.2,0,5,.35,2.6,0xc98044],[-2.2,1.1,1,.4,2.2,.4,0x8f5428],[2.2,1.1,1,.4,2.2,.4,0x8f5428],[-2.2,1.1,-1,.4,2.2,.4,0x8f5428],[2.2,1.1,-1,.4,2.2,.4,0x8f5428]]);
prop('knobdoor',[[0,4,0,4.6,8,.5,0x8b5a34],[0,4,.3,3.6,6.8,.2,0xa86f42],[1.5,3.8,.55,.6,.6,.6,0xbfeaff],[-2.6,4.2,0,.6,8.4,.9,0xf4f4f6],[2.6,4.2,0,.6,8.4,.9,0xf4f4f6],[0,8.4,0,5.8,.6,.9,0xf4f4f6]]);
prop('board',[[0,1,0,1.1,.2,3.6,0xd9a066],[0,.55,1.2,1.3,.5,.5,0xe8364a],[0,.55,-1.2,1.3,.5,.5,0xe8364a]]);
prop('horseshoe',[[-.55,0,0,.4,1.4,.4,0xaab2c2],[.55,0,0,.4,1.4,.4,0xaab2c2],[0,.75,0,1.5,.4,.4,0xaab2c2]]);
// ---------- rooms
const brickwall=(L,w,h,z,c1,c2,rot)=>{for(let j=0;j<h;j+=1.5)for(let i=-w/2;i<w/2;i+=3){const x=i+((j/1.5)%2)*1.5+1.5;const b=[x,j+.75,z,2.9,1.4,.6,(Math.abs(Math.round(x*7+j*3))%3)?c1:c2];if(rot){b[0]=z;b[2]=x;b[3]=.6;b[5]=2.9}L.push(b)}};
export let basement,stairs,roof,gym;
{const L=[[0,-.5,0,34,1,30,0x6d7078]];brickwall(L,34,18,-11,0x8a4a3c,0x9a5646);brickwall(L,28,18,-17,0x7c4236,0x8a4a3c,1);brickwall(L,28,18,17,0x7c4236,0x8a4a3c,1);L.push([0,14.5,-10.4,34,.7,.7,0xc9783a],[-9,7,-10.3,.7,15,.7,0xc9783a],[12,3,-8,5,6,5,0x4d5563],[12,6.6,-8,1,1.4,1,0x39404d]);basement=set(L)}
prop('chute',[[0,.05,0,5.4,.12,5.4,0x9aa3b2],[0,.12,0,4.4,.1,4.4,0x050508],[-2.6,.3,0,.3,.6,5.4,0x6d7480],[2.6,.3,0,.3,.6,5.4,0x6d7480]]);
prop('stairdoor',[[0,4.5,0,7,9,.6,0x23150c],[-1.8,4.4,.4,3.2,8.4,.3,0x8b5a34],[1.8,4.4,.4,3.2,8.4,.3,0x8b5a34],[-.5,4,.65,.35,.9,.2,0xbfeaff],[.5,4,.65,.35,.9,.2,0xbfeaff]]);
// stone stairwell: steps spiral round a column, landing at y=0 for the action
{const L=[[0,-.5,0,20,1,14,0x8b8f99]];brickwall(L,30,30,-9,0x7b808c,0x8b909b);brickwall(L,22,30,-13,0x6f7480,0x7b808c,1);brickwall(L,22,30,13,0x6f7480,0x7b808c,1);
 for(let i=0;i<16;i++)L.push([-8+i*.9,-7+i*.45,3.5-i*.02,1.2,.5,4,0xaeb3bf]);for(const x of[-7,7]){L.push([x,7,-8.4,.5,1.6,.5,0x5a3a22],[x,8.1,-8.4,.7,.8,.7,0xffc04a])}L.push([5.2,4.5,-8.5,4.6,9,.4,0x9fdcff]);stairs=set(L)}
// tower roof: deck with low parapet high above the town, gears and clock face
{const L=[[0,-.6,0,22,1.2,18,0xa9794f]];for(let x=-10;x<=10;x+=2.5)L.push([x,-.02+.03,0,.12,.06,18,0x8a5f3c]);for(let x=-11;x<=11;x+=2.75){L.push([x,.7,-9,1.7,1.4,1,0xc9ccd4],[x,.7,9.6,1.7,.2,.6,0xc9ccd4])}for(let z=-9;z<=9;z+=2.75)L.push([-11,.7,z,1,1.4,1.7,0xc9ccd4],[11,.7,z,1,1.4,1.7,0xc9ccd4]);
 L.push([0,-31,0,19,60,15,0x9a6a55],[0,-9,7.7,8,8,.3,0xf6f1de],[0,-7.4,7.9,.4,3.4,.2,0x222228],[1.2,-9,7.9,2.6,.4,.2,0x222228],[-9,2,-7,1.6,4,1.6,0x6d7480],[9,2,-7,1.6,4,1.6,0x6d7480],[0,8.6,-8,22,1.2,3,0x8a3a2e],[-10,4,-8,.8,8,.8,0x7a5233],[10,4,-8,.8,8,.8,0x7a5233]);roof=set(L)}
E.sc.add(roof);
// gym: wooden floor, wall bars
{const L=[[0,-.5,0,34,1,28,0xd9a066],[0,9,-11,34,18,.6,0x8fb8e8]];for(let x=-14;x<=14;x+=4)L.push([x,5,-10.5,.3,10,.3,0xb57d4f]);for(let y=1;y<10;y+=1.2)L.push([0,y,-10.4,30,.2,.2,0xc98f5c]);gym=set(L)}
export const rooms={basement,stairs,roof,gym};
export function hideAll(){for(const k in C)C[k].g.visible=false;for(const k in P)P[k].visible=false;for(const k in rooms)rooms[k].visible=false}
prop('mop',[[0,0,0,.25,5,.25,0xb57d4f],[0,-2.6,0,1.5,.55,.8,0x7ec8ff],[0,-2.95,0,1.7,.2,.9,0xf4f4f6]]);
