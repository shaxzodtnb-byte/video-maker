// cast, props and sets for "In this town everybody is dumb except me"
import * as E from '../eng.js';
const {T,boxes,mat,mesh,rb,sc,person,cv}=E;
const M=mat(0xffffff,{vc:1,r:.65});
export const set=(list,o={})=>{const g=new T.Group();if(list.length)mesh(boxes(list),o.m||M,[0,0,0],g);g.userData.list=list;g.visible=false;sc.add(g);return g};
export const plane=(g,w,h,p,ry,cw,ch,f,o={})=>{const tx=cv(cw,ch,f);const m=mesh(new T.PlaneGeometry(w,h),o.glow?new T.MeshBasicMaterial({map:tx,toneMapped:false,transparent:!!o.t,side:o.ds?T.DoubleSide:T.FrontSide}):mat(0xffffff,{map:tx,t:o.t,s:o.ds?T.DoubleSide:undefined}),p,g,false);m.rotation.y=ry||0;return m};
export const label=(bg,fg,s,px)=>(c,w,h)=>{c.fillStyle=bg;c.fillRect(0,0,w,h);c.fillStyle=fg;c.font=`900 ${px}px Mont`;c.textAlign='center';c.textBaseline='middle';const L=s.split('\n');c.font='900 100px Mont';const q=Math.max(...L.map(l=>c.measureText(l).width))/100;px=Math.min(px,w*.9/q);c.font=`900 ${px}px Mont`;L.forEach((l,i)=>c.fillText(l,w/2,h/2+(i-(L.length-1)/2)*px*1.08+px*.05))};
// ---------- cast
const G=(skin,shirt,pants,hair,o={})=>person({skin,shirt,pants,shoe:o.shoe??0x2b2b33,hair,kind:o.kind,scale:o.scale,trim:o.trim??shirt});
const add=(R,list,par='hd',name)=>{const h=par=='hd'?R.P.hd:par=='b'?R.b:R.P[par];const g=new T.Group();for(const[x,y,z,sx,sy,sz,c,r=.1,o]of list)mesh(rb(sx,sy,sz,r),mat(c,{r:.55,...o}),[x,y,z],g);h.add(g);if(name){(R.acc??={})[name]=g;g.visible=false}return g};
const cap=c=>[[0,1.56,-.04,1.74,.34,1.64,c],[0,1.1,-.72,1.72,.95,.24,c]];
const bread=[[0,1.95,0,2.3,.95,1.7,0xd9903f,.35],[-.6,2.44,0,.2,.1,1.3,0xf3cf8e,.04],[0,2.46,0,.2,.1,1.3,0xf3cf8e,.04],[.6,2.44,0,.2,.1,1.3,0xf3cf8e,.04]];
const helm=[[0,1.7,-.05,1.95,.7,1.85,0xffc928,.2,{m:.6,r:.25,e:0xff9d00,ei:.2}],[0,1.1,-.86,1.95,1.0,.24,0xffc928,.08,{m:.6,r:.25}],[0,2.35,0,.3,.7,.3,0x8b93a1],[0,2.8,0,.55,.35,.55,0x35e0ff,.12,{e:0x35e0ff,ei:.9}]];
export const C={};
C.t=G(0xf2b98a,0xff7a1a,0x2c4a86,0x4a2a1a,{kind:'hero',shoe:0xf4f4f6,trim:0xffffff});C.t.skinc=0xf2b98a;
C.s=E.seven;
C.l=G(0xf6c9a4,0xff6fa8,0x7a4fd0,0xc0392b,{scale:.96,shoe:0xffffff,trim:0xffffff});add(C.l,[...cap(0xc8502c),[-.95,.75,-.25,.34,1.5,.6,0xc8502c],[.95,.75,-.25,.34,1.5,.6,0xc8502c],[0,1.44,.62,1.66,.3,.34,0xc8502c]]);add(C.l,[[0,3.1,.57,.9,.7,.06,0xffd23c]],'b');
add(C.l,[[0,1.85,0,2.0,.95,1.9,0x9aa3b2,.12,{m:.5,r:.35}],[0,1.42,0,2.2,.16,2.1,0xc3cad6,.05,{m:.5,r:.35}],[1.55,1.8,0,1.3,.22,.34,0x33384a]],'hd','pot');
C.b=G(0xe9ae84,0xf6f4ef,0x8a97a8,0x5a3a22,{scale:1.1,trim:0xf6f4ef});add(C.b,[[0,.42,.8,1.2,.3,.18,0x5a3a22],[-.78,1.05,-.1,.2,.7,1.1,0x5a3a22],[.78,1.05,-.1,.2,.7,1.1,0x5a3a22],[0,1.0,-.72,1.7,.8,.2,0x5a3a22]]);add(C.b,[[0,2.55,.57,1.6,1.5,.08,0xe8503a],[0,2.7,.64,.8,.5,.06,0xffffff]],'b');add(C.b,bread,'hd','bread');add(C.b,cap(0x5a3a22),'hd','hair');
C.d=G(0xc98a5e,0x2447a8,0x16203c,0x20140e,{scale:1.12});add(C.d,[...cap(0x20140e),[0,1.85,0,1.85,.4,1.75,0x1c2f70],[0,1.7,.86,1.5,.12,.5,0x10193c],[0,1.95,.92,.36,.32,.06,0xffd23c],[0,.44,.79,.9,.2,.12,0x20140e]]);add(C.d,[[0,2.3,0,2.1,.34,1.18,0x101018],[-.5,3.4,.57,.36,.4,.06,0xffd23c]],'b');
add(C.d,[[0,1.95,.5,1.7,.16,.16,0xcfd6e2,.05,{m:.6,r:.3}],[-1.1,1.95,.5,.6,.6,.18,0xcfd6e2,.1,{m:.6,r:.3}],[1.1,1.95,.5,.6,.6,.18,0xcfd6e2,.1,{m:.6,r:.3}]],'b','cuffs');
C.w=G(0xf3c7a8,0x4c9a4a,0x4a5f8a,0xf4f4f6,{scale:.97});add(C.w,[[0,.26,.78,1.3,.62,.2,0xf4f4f6],[0,-.12,.72,.8,.4,.2,0xf4f4f6],[-.8,1.0,-.1,.22,.8,1.2,0xf4f4f6],[.8,1.0,-.1,.22,.8,1.2,0xf4f4f6],[0,1.0,-.75,1.6,.9,.2,0xf4f4f6],[0,1.62,0,2.7,.16,2.5,0xe2b85a],[0,1.95,0,1.7,.6,1.6,0xe2b85a],[0,1.78,0,1.76,.16,1.66,0xb5452f]]);add(C.w,[[-.55,3.2,.57,.26,1.7,.08,0x4a5f8a],[.55,3.2,.57,.26,1.7,.08,0x4a5f8a],[0,2.6,.57,1.4,.8,.08,0x4a5f8a]],'b');
C.p=G(0xeab58d,0x7a3fb0,0x3a2a5c,0x2a2330,{scale:1.05});add(C.p,[...cap(0x2a2330),[0,2.05,-.35,.9,.8,.9,0x2a2330],[0,1.45,.64,1.66,.24,.3,0x2a2330],[-.41,.79,.86,.74,.08,.05,0xffd23c,.02],[.41,.79,.86,.74,.08,.05,0xffd23c,.02],[-.41,1.22,.86,.74,.06,.05,0xffd23c,.02],[.41,1.22,.86,.74,.06,.05,0xffd23c,.02],[0,1.0,.86,.2,.08,.05,0xffd23c,.02]]);
C.m=G(0xf0b48a,0xf2b632,0x5a2a7a,0x8a8f98,{scale:1.2,trim:0xffffff,shoe:0x1b1b1f});add(C.m,[[0,1.6,0,2.5,.18,2.4,0x3a1a52],[0,2.35,0,1.6,1.4,1.5,0x3a1a52],[0,1.86,0,1.68,.26,1.58,0xffc928],[-.34,.46,.8,.62,.2,.14,0x5b4636],[.34,.46,.8,.62,.2,.14,0x5b4636],[0,1.0,-.74,1.68,.9,.2,0x5b4636]]);add(C.m,[[0,2.95,.57,.5,1.9,.08,0xffffff],[0,3.75,.62,.9,.36,.12,0xd22f3a],[0,2.05,0,2.12,.2,1.2,0x3a1a52]],'b');
C.n=G(0xf2b98a,0x18a89a,0x2c4a86,0x4a2a1a,{scale:1.04,shoe:0xf4f4f6,trim:0xffffff});add(C.n,[...cap(0x4a2a1a),[0,.45,-.86,1.5,2.1,.34,0x4a2a1a],[-.86,.8,-.2,.22,1.3,.8,0x4a2a1a],[.86,.8,-.2,.22,1.3,.8,0x4a2a1a],[-.2,1.45,.62,1.3,.3,.32,0x4a2a1a]]);add(C.n,[[.45,3.4,.57,.5,.3,.06,0xff9a2e],[.12,3.4,.57,.18,.36,.06,0xff9a2e]],'b');
const guard=()=>{const R=G(0xd9a07c,0x3a3f4d,0x23262f,0x15161c,{scale:1.16,trim:0xffffff});add(R,[...cap(0x15161c),[0,.92,.82,1.5,.36,.12,0x0c0d12]]);add(R,[[0,3.2,.57,.26,1.4,.06,0xffc928]],'b');return R};
C.g=guard();C.h=guard();
// two extra neighbours
C.y=G(0x8f5a3c,0x36b3e0,0xe8c34a,0x15110f,{scale:1.02});add(C.y,cap(0x15110f));add(C.y,[[0,2.2,0,1.1,1.5,1.1,0xff8a3c,.2],[0,1.62,0,1.7,.2,1.6,0xffffff]],'hd','cone');
C.z=G(0xf6cfae,0x8fd05a,0x6b4a8a,0xf2d06b,{scale:.99});add(C.z,[...cap(0xf2d06b),[-.95,.6,-.2,.3,1.2,.6,0xf2d06b],[.95,.6,-.2,.3,1.2,.6,0xf2d06b]]);add(C.z,[[-.4,2.3,0,.2,.9,.2,0xe8364a],[0,1.95,0,1.8,.3,1.7,0xe8364a]],'hd','cone');
for(const k in C){if(k!='s')add(C[k],helm,'hd','helm');if(k!='b'&&k!='s')add(C[k],bread,'hd','bread')}
export const HAIRHIDE={};
export const NAME={t:['TOBI','#ff7a1a'],s:['SEVEN','#3f86ff'],l:['LILY','#ff5f9e'],b:['MR. CRUMB','#c9752a'],d:['OFFICER DAN','#2447a8'],w:['OLD WALT','#3f8a3d'],p:['MISS PLUM','#7a3fb0'],m:['MAYOR GOLDWIN','#b8860b'],n:['NOVA','#12877b']};
for(const k in C)C[k].g.visible=false;
// ---------- props
export const P={};export const prop=(k,list,o)=>P[k]=set(list,o);
prop('ptree',[[0,.35,0,3,.7,3,0xb5653a,.1],[0,.75,0,2.6,.2,2.6,0x5a3a22],[0,3,0,.9,5,.9,0x9a6a42,.1],[0,6.2,0,4.4,2.4,4.4,0x2fd07a,.4],[0,8.1,0,3.2,1.8,3.2,0x4fe39a,.4],[0,9.5,0,1.7,1.4,1.7,0x86f5bd,.3],[1.2,4.1,0,1.8,.3,.3,0x9a6a42]]);
plane(P.ptree,1.9,1,[0,3.1,.52],0,256,136,label('#ffffff','#e8364a','100%\nPLASTIC',52));
prop('can',[[0,0,0,1,1,.8,0x3f86ff,.1],[.8,.1,0,.9,.2,.2,0x3f86ff],[1.25,.3,0,.3,.4,.4,0x9fc4ff],[-.7,.1,0,.2,.8,.2,0x9fc4ff],[-.45,.6,0,.6,.16,.2,0x9fc4ff]]);
// bakery stall
prop('stall',[[0,1.6,0,8,3.2,1.8,0xc98044,.08],[0,3.3,0,8.4,.3,2.2,0xf0d0a0,.05],[-3.9,5,-.4,.3,7,.3,0x8f5428],[3.9,5,-.4,.3,7,.3,0x8f5428],...[...Array(8)].map((_,i)=>[-3.7+i*1.06,8.6,.4,1.06,.4,3,i%2?0xffffff:0xe8503a]),[-2.8,3.8,.1,1.5,.7,.9,0xd9903f,.25],[-1,3.8,.1,1.5,.7,.9,0xe0a050,.25],[1,3.8,.1,1.5,.7,.9,0xd9903f,.25],[2.8,3.8,.1,1.5,.7,.9,0xe0a050,.25]]);
plane(P.stall,5.4,1.3,[0,1.7,.92],0,512,124,label('#fff3dc','#b5452f','BAKERY',96));
prop('loaf',[[0,0,0,2.1,.9,1.3,0xd9903f,.35],[-.5,.44,0,.2,.1,1.0,0xf3cf8e,.04],[0,.46,0,.2,.1,1.0,0xf3cf8e,.04],[.5,.44,0,.2,.1,1.0,0xf3cf8e,.04]]);
prop('hat',[[0,0,0,2.4,.16,2.2,0x3a5fa8],[0,.45,0,1.5,.8,1.4,0x3a5fa8,.1],[0,.2,0,1.56,.2,1.46,0xffd23c]]);
prop('bigbread',[[0,0,0,5.6,2.6,3,0xd9903f,.8],[-1.4,1.3,0,.5,.2,2.4,0xf3cf8e,.08],[0,1.34,0,.5,.2,2.4,0xf3cf8e,.08],[1.4,1.3,0,.5,.2,2.4,0xf3cf8e,.08]]);
// little house with an open window (z=0 is the facade)
prop('house',[[-5.2,4.5,-3,3.6,9,6,0xffc857],[5.2,4.5,-3,3.6,9,6,0xffc857],[0,1.4,-3,6.8,2.8,6,0xffc857],[0,8.3,-3,6.8,1.4,6,0xffc857],[0,9.5,-3,15,1.2,8,0xb5502f],[0,10.6,-3,11,1.2,6,0xc9603a],[0,2.9,.25,7.4,.3,1,0xffffff],[-3.4,5.2,.12,.35,4.8,.4,0xffffff],[3.4,5.2,.12,.35,4.8,.4,0xffffff],[0,7.6,.12,7,.35,.4,0xffffff],[0,5,-5.8,6.8,5,.3,0x5a3f6a]]);
prop('hdoor',[[0,3,0,3.2,6,.3,0x3f86c0],[0,3,.1,2.6,5.2,.2,0x5aa0da],[1.1,2.9,.3,.35,.35,.35,0xffd23c]]);plane(P.hdoor,2,.9,[0,4.4,.22],0,256,116,label('#fff','#22252c','DOOR',84));
prop('ladder',[[-.9,1.6,0,.22,3.6,.22,0xb57d4f],[.9,1.6,0,.22,3.6,.22,0xb57d4f],...[.4,1.2,2,2.8].map(y=>[0,y,0,1.8,.18,.2,0xd9a066])]);
// town hall door
prop('hall',[[-8,6,-1,9,12,2,0xf4efe6],[8,6,-1,9,12,2,0xf4efe6],[0,11,-1,8,3,2,0xf4efe6],[-4.2,4.6,.3,.9,9.6,1,0xffc928,.08],[4.2,4.6,.3,.9,9.6,1,0xffc928,.08],[0,9.5,.3,9.4,.9,1,0xffc928,.08],[0,4.6,-.6,7.4,9.2,.5,0x5a2a7a],[-1.85,4.6,-.3,3.3,8.4,.2,0x7a3fa0,.05],[1.85,4.6,-.3,3.3,8.4,.2,0x7a3fa0,.05],[-.5,4.2,0,.25,2,.3,0xffc928,.05],[.5,4.2,0,.25,2,.3,0xffc928,.05]]);
plane(P.hall,3,1.2,[-1.9,7,-.15],0,256,102,label('#ffffff','#e8364a','PULL',90));plane(P.hall,8,1.7,[0,11.2,.03],0,640,136,label('#f4efe6','#5a2a7a','TOWN HALL',104));
prop('toaster',[[0,0,0,2.4,1.6,1.4,0xdfe4ee,.25],[-.5,.85,0,.5,.6,1,0xe0a050,.08],[.5,.85,0,.5,.6,1,0xe0a050,.08],[1.3,.1,0,.3,.4,.5,0x22252c],[-2,.3,0,1.8,.14,1.1,0xffffff,.05],[2,.3,0,1.8,.14,1.1,0xffffff,.05],[0,-1,0,1,.4,.8,0x8b93a1,.08]]);
// test stage: chair + score screen
prop('stage',[[0,.4,-1,15,.8,9,0x7a3fa0,.1],[0,.84,-1,14.4,.1,8.4,0xe9d8ff],[0,11.9,-4.6,12,6.4,.6,0x22252c,.15],[-5.4,4.8,-4.8,.7,9,.7,0x55606e],[5.4,4.8,-4.8,.7,9,.7,0x55606e]]);
prop('tchair',[[0,1.5,0,2.4,.4,2.2,0xffc928,.1],[0,3.4,-1.1,2.4,4,.35,0xffc928,.1],[0,.7,0,1,1.4,1,0x8b93a1],[-1.35,2.3,0,.35,.3,2,0xffc928,.08],[1.35,2.3,0,.35,.3,2,0xffc928,.08]]);
prop('helmet',helm.map(b=>[b[0],b[1]-1.4,...b.slice(2,8)]));
export const scr={c:document.createElement('canvas')};scr.c.width=1100;scr.c.height=560;scr.t=new T.CanvasTexture(scr.c);scr.t.colorSpace=T.SRGBColorSpace;scr.m=new T.MeshBasicMaterial({map:scr.t,toneMapped:false});
mesh(new T.PlaneGeometry(11,5.6),scr.m,[0,11.9,-4.28],P.stage,false);
let last='';export function screen(big,small,col='#35e0ff',bg='#10142c'){const k=big+small+col+bg;if(k==last)return;last=k;const c=scr.c.getContext('2d');c.fillStyle=bg;c.fillRect(0,0,1100,560);c.strokeStyle=col;c.lineWidth=14;c.strokeRect(20,20,1060,520);c.textAlign='center';c.textBaseline='middle';c.fillStyle='#fff';c.font='800 74px Mont';c.fillText(small,550,105);c.fillStyle=col;let px=330;c.font=`900 ${px}px Mont`;px=Math.min(px,px*960/c.measureText(big).width);c.font=`900 ${px}px Mont`;c.fillText(big,550,335);scr.t.needsUpdate=true}
// school
prop('desk',[[0,2.1,0,2.8,.3,1.8,0xd9a066,.06],[-1.2,1,0,.25,2,1.5,0x8b93a1],[1.2,1,0,.25,2,1.5,0x8b93a1]]);
prop('book',[[-.62,0,0,1.2,.14,1.6,0xffffff],[.62,0,0,1.2,.14,1.6,0xffffff],[0,-.08,0,2.6,.1,1.76,0x3f86ff]]);
prop('pcase',[[0,0,0,2.4,1.8,1,0x8b5a34,.15],[0,1.1,0,.9,.3,.3,0x5a3a22]]);
// golden van, front = +x
{const Y=0xffc928,D=0x22252c,L=[[0,2.9,0,9,3.6,4.4,Y,.35],[-.8,5.2,0,7,1.6,4.1,Y,.35],[5,2,0,2.2,1.9,4.2,Y,.3],[4.2,4.1,0,.9,1.7,3.7,0x9fd6ff,.1],[1.6,5.1,2.06,1.8,1,.1,0x9fd6ff],[1.6,5.1,-2.06,1.8,1,.1,0x9fd6ff],[6.1,1.9,1.4,.2,.6,.8,0xfff6c8,.05],[6.1,1.9,-1.4,.2,.6,.8,0xfff6c8,.05],[0,1.2,0,11.4,.5,4.5,0x7a5a10]];for(const x of[-2.8,3.6])for(const z of[-2.1,2.1])L.push([x,.95,z,1.9,1.9,.7,D,.4],[x,.95,z*1.17,.8,.8,.1,0xcfd6e2,.1]);prop('van',L,{m:mat(0xffffff,{vc:1,r:.35,m:.25})})}
plane(P.van,5.6,1.5,[-1.2,3.2,2.23],0,640,170,label('#ffc928','#5a2a7a','GENIUS ACADEMY',72));plane(P.van,5.6,1.5,[-1.2,3.2,-2.23],Math.PI,640,170,label('#ffc928','#5a2a7a','GENIUS ACADEMY',72));
// underground library
prop('chess',[[0,2.1,0,3,.25,3,0x8f5428,.05],[0,1,0,.6,2,.6,0x6b3d1c],...[...Array(16)].map((_,i)=>[(i%4-1.5)*.62,2.26,((i/4|0)-1.5)*.62,.6,.06,.6,(i+(i/4|0))%2?0xf4e3c0:0x3a2a22]),[-.9,2.6,-.3,.25,.7,.25,0xffffff,.08],[.3,2.6,.9,.25,.8,.25,0x1b1b1f,.08],[.9,2.55,-.9,.25,.6,.25,0xffffff,.08],[-.3,2.6,.3,.25,.7,.25,0x1b1b1f,.08]]);
prop('rocket',[[0,1,0,4.4,.4,2.4,0x55606e],[-1.7,.5,0,.4,1,2,0x3a414e],[1.7,.5,0,.4,1,2,0x3a414e],[0,2.3,0,4,2,2,0xdfe4ee,.4],[2.5,2.3,0,1.2,1.4,1.4,0xe8503a,.3],[-2.4,2.3,0,1,2.4,2.4,0x55606e,.2],[-3,2.3,0,.3,1.8,1.8,0xff9a2e,.1,],[.2,3.5,0,1,.4,.6,0x35b8ff,.1]]);
prop('books',[[0,.25,0,1.9,.5,1.4,0xe8364a,.05],[.1,.7,0,1.7,.4,1.3,0x3f86ff,.05],[-.05,1.1,.05,1.8,.4,1.3,0x3fbf6a,.05],[.1,1.5,0,1.6,.4,1.2,0xffc93c,.05]]);
prop('spanner',[[0,0,0,.25,1.8,.2,0xcfd6e2,.05],[-.28,1.05,0,.25,.6,.2,0xcfd6e2,.05],[.28,1.05,0,.25,.6,.2,0xcfd6e2,.05]]);
// cardboard academy (facade at z=0) and what is behind it
{const L=[[0,6,0,26,12,.35,0xfffaf0],[0,13,0,12,3,.35,0xfffaf0],[0,14.8,0,13,.6,.6,0xe8503a],[-9.5,12.2,0,8,.6,.6,0xe8503a],[9.5,12.2,0,8,.6,.6,0xe8503a],[0,3,.25,3.6,6,.2,0x8b5a34]];for(const x of[-10.5,-6.5,6.5,10.5])for(const y of[3.4,8.4])L.push([x,y,.24,2.6,3,.14,0x8fd0ff],[x,y-1.8,.34,3,.3,.3,0xffffff]);for(const x of[-11,-9.4,-7.8,-6.2,6.2,7.8,9.4,11])L.push([x,.6,1,.3,1.2,.3,0x3fa845],[x,1.4,1,.8,.6,.8,[0xff5fa2,0xffd23c,0xb06bff][Math.abs(Math.round(x))%3],.2]);for(const x of[-9,-3,3,9])L.push([x,4,-2.2,.4,8.6,.4,0xb57d4f],[x,1.2,-1.4,.4,.4,2.6,0xb57d4f]);prop('facade',L)}
plane(P.facade,10,1.8,[0,10.6,.2],0,768,138,label('#fffaf0','#b8860b','GENIUS ACADEMY',84));plane(P.facade,26,11.8,[0,6,-.19],Math.PI,1024,466,(c,w,h)=>{c.fillStyle='#c79a63';c.fillRect(0,0,w,h);c.strokeStyle='#a97c48';c.lineWidth=5;for(let i=0;i<w;i+=26){c.beginPath();c.moveTo(i,0);c.lineTo(i,h);c.stroke()}c.fillStyle='#6b4a26';c.font='900 90px Mont';c.textAlign='center';c.fillText('THIS SIDE BACK',w/2,h/2)});
{const L=[[0,9,0,44,18,12,0x5b616d],[0,18.4,0,45,1,13,0x3a3f4a],[0,3.6,6.2,5.4,7.6,.5,0x2b2f38],[0,3.4,6.5,4.6,6.8,.3,0x8b93a1]];for(const x of[-15,15])L.push([x,23,0,3.4,10,3.4,0x7a4236],[x,28.4,0,4,.9,4,0x55302a]);for(let x=-20;x<=20;x+=5)L.push([x,9,6.1,.4,18,.3,0x4b515c]);prop('factory',L)}
// factory inside: tower with the golden eye, seats, exit door
prop('tower',[[0,.6,0,7,1.2,6,0x3a414e,.1],[0,5.4,-.6,4.6,9,3.6,0x55606e,.1],[0,6.2,1.25,4.2,2.7,.3,0x15161c,.08],[0,13.2,-.4,7.6,6.6,2.4,0xffc928,.6],[-3.2,5,-.6,.8,8,.8,0xffc928,.1],[3.2,5,-.6,.8,8,.8,0xffc928,.1]],{m:mat(0xffffff,{vc:1,r:.35,m:.3})});
export const eye=new T.Group();{const w=mat(0xffffff,{r:.3}),i=eye.iris=mat(0x35e0ff,{e:0x35e0ff,ei:.7}),b=mat(0x0c0d12);const s=(r,m,z,sx=1)=>{const o=mesh(new T.SphereGeometry(r,28,20),m,[0,0,z],eye);o.scale.set(sx,1,.5);return o};s(2.5,w,0,1.15);s(1.45,i,.8);s(.75,b,1.35);eye.position.set(0,13.2,.7);P.tower.add(eye)}
export const scr2={c:document.createElement('canvas')};scr2.c.width=800;scr2.c.height=500;scr2.t=new T.CanvasTexture(scr2.c);scr2.t.colorSpace=T.SRGBColorSpace;mesh(new T.PlaneGeometry(3.9,2.44),new T.MeshBasicMaterial({map:scr2.t,toneMapped:false}),[0,6.2,1.42],P.tower,false);
let last2='';export function panel(top,big,col='#35e0ff'){const k=top+big+col;if(k==last2)return;last2=k;const c=scr2.c.getContext('2d');c.fillStyle='#0c1026';c.fillRect(0,0,800,500);c.strokeStyle=col;c.lineWidth=14;c.strokeRect(14,14,772,472);c.textAlign='center';c.textBaseline='middle';c.fillStyle='#fff';let q=60;c.font=`800 ${q}px Mont`;c.fillText(top,400,95);c.fillStyle=col;let px=230;c.font=`900 ${px}px Mont`;px=Math.min(px,px*680/Math.max(1,c.measureText(big).width));c.font=`900 ${px}px Mont`;c.fillText(big,400,295);scr2.t.needsUpdate=true}
prop('exit',[[-3.6,4.4,0,.8,9.2,1,0xffc928,.08],[3.6,4.4,0,.8,9.2,1,0xffc928,.08],[0,9.2,0,8,.8,1,0xffc928,.08],[0,4.4,-.1,6.4,8.8,.4,0x8b93a1],[-.4,4.2,.3,.25,2,.3,0x22252c,.05],[0,4.4,.12,.1,8.8,.06,0x55606e]]);plane(P.exit,3.4,1.5,[0,6.9,.14],0,256,112,label('#ffffff','#e8364a','PULL',100));plane(P.exit,3.4,1.0,[0,10.4,.1],0,256,76,label('#2fa36b','#ffffff','EXIT',66));
prop('seat',[[0,1.5,0,2.4,.4,2.2,0x3a414e,.06],[0,3.2,-1.1,2.4,3.6,.35,0x3a414e,.06],[0,.7,0,1,1.4,1,0x22252c]]);
prop('bench',[[0,2.1,0,9,.3,2,0x55606e,.05],[-4,1,0,.4,2,1.6,0x3a414e],[4,1,0,.4,2,1.6,0x3a414e]]);
prop('hole',[[0,.05,0,5.4,.1,5.4,0x8b93a1],[0,.1,0,4.6,.08,4.6,0x050508]]);
prop('realtree',[[0,.4,0,2.6,.5,2.6,0x5a3a22,.2],[0,1.6,0,.35,2.2,.35,0x8a5a34],[0,2.9,0,1.5,1.2,1.5,0x3fa845,.3],[0,3.8,0,.9,.8,.9,0x74dd66,.2]]);
prop('flybakery',[[0,3,0,10,6,6,0xffc857,.2],[0,6.6,0,11,1.2,7,0xe8503a,.2],[0,2.6,3.1,4,3,.2,0x8fd0ff,.05],[-4,-1,0,1.4,2,1.4,0x8b93a1,.2],[4,-1,0,1.4,2,1.4,0x8b93a1,.2],[-7,3,0,5,.4,3,0xffffff,.1],[7,3,0,5,.4,3,0xffffff,.1]]);plane(P.flybakery,6,1.3,[0,5.1,3.12],0,512,110,label('#fff3dc','#b5452f','BAKERY',92));
prop('maze',(()=>{const L=[[0,.1,0,14,.2,10,0xbfe08a]];const w=(x,z,a,b)=>L.push([x,.9,z,a,1.6,b,0x2f8a45]);w(0,-5,14,.6);w(0,5,14,.6);w(-7,0,.6,10);w(7,-1.6,.6,6.8);w(-3.5,-1.5,.6,6.6);w(0,1.6,.6,6.6);w(3.5,-1.5,.6,6.6);return L})());
export const fx_grate=null;
// ---------- ducks
export const DUCKS=[...Array(9)].map((_,i)=>{const g=new T.Group(),w=0xffffff,k=1+.12*(i%3);mesh(boxes([[0,.62,0,.9,.7,1.4,w,.2],[0,.8,-.8,.6,.35,.4,w,.1],[0,1.35,.55,.62,.8,.62,w,.18],[0,1.25,1.0,.4,.18,.42,0xff9a2e,.05],[-.52,.68,-.05,.14,.42,.9,0xe6ebf2,.05],[.52,.68,-.05,.14,.42,.9,0xe6ebf2,.05],[-.22,1.5,.86,.1,.14,.06,0x111118],[.22,1.5,.86,.1,.14,.06,0x111118]]),M,[0,0,0],g);g.f=[-.24,.24].map(x=>mesh(rb(.26,.22,.5,.05),mat(0xff9a2e),[x,.14,.08],g));g.k=k;g.visible=false;sc.add(g);return g});
// ---------- seated people with helmets (background crowd in the factory)
const cols=[0xe8503a,0x3f86ff,0x3fbf6a,0xb06bff,0xff8a3c,0x36cfc9,0xff6fae],sk=[0xf2b98a,0xc98a5e,0x8f5a3c,0xf6cfae];
export const SEATS=[0,1,2,3,4,5,6].map(i=>{const L=[[0,1.5,-.1,2.4,.4,2.2,0x3a414e,.06],[0,3.2,-1.2,2.4,3.6,.35,0x3a414e,.06],[0,.7,0,1,1.4,1,0x22252c]],s=sk[i%4],c=cols[i];L.push([0,2.9,-.4,1.9,2,1.05,c,.14],[-.5,1.98,.45,.9,.8,1.9,0x2c3a5c,.1],[.5,1.98,.45,.9,.8,1.9,0x2c3a5c,.1],[-.5,1.1,1.2,.8,1.6,.8,0x2c3a5c,.1],[.5,1.1,1.2,.8,1.6,.8,0x2c3a5c,.1],[-1.35,2.7,-.1,.7,1.7,.8,c,.12],[1.35,2.7,-.1,.7,1.7,.8,c,.12],[0,4.7,-.4,1.6,1.5,1.5,s,.2],[-.38,4.75,.37,.34,.07,.04,0x1b1420],[.38,4.75,.37,.34,.07,.04,0x1b1420],[0,4.35,.37,.4,.07,.04,0x1b1420],[0,5.42,-.42,1.68,.3,1.6,[0x4a2a1a,0x20140e,0xf2d06b,0xc8502c][i%4],.1]);const g=boxes(L);const m=new T.InstancedMesh(g,M,12);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;m.visible=false;sc.add(m);return m});
const HL=new T.InstancedMesh(boxes([[0,5.4,-.4,1.95,.74,1.85,0xffc928,.2],[0,5.95,-.4,.3,.5,.3,0x8b93a1],[0,6.3,-.4,.5,.3,.5,0x35e0ff,.1]]),M,60);HL.castShadow=true;HL.frustumCulled=false;HL.visible=false;sc.add(HL);
const O=new T.Object3D();export function seats(list,lift=0){HL.count=list.length;HL.visible=list.length>0;list.forEach((p,n)=>{const k=lift*(1+.35*E.h1(n));O.position.set(p[0]+k*.12*(E.h1(n+5)-.5),(p[1]||0)+k,p[2]);O.rotation.set(k*.06*(E.h1(n+7)-.5),(p[3]||0),k*.08*(E.h1(n+3)-.5));O.updateMatrix();HL.setMatrixAt(n,O.matrix)});HL.instanceMatrix.needsUpdate=true;SEATS.forEach((m,i)=>{const l=list.filter((_,j)=>j%7==i);l.forEach((p,n)=>{O.position.set(p[0],p[1]||0,p[2]);O.rotation.set(0,p[3]||0,0);O.scale.setScalar(1);O.updateMatrix();m.setMatrixAt(n,O.matrix)});m.count=l.length;m.visible=l.length>0;m.instanceMatrix.needsUpdate=true})}
// ---------- rooms
const wall=(L,w,h,z,c1,c2,rot)=>{for(let j=0;j<h;j+=1.5)for(let i=-w/2;i<w/2;i+=3){const x=i+((j/1.5)%2)*1.5+1.5;const b=[x,j+.75,z,2.9,1.4,.6,(Math.abs(Math.round(x*7+j*3))%3)?c1:c2];if(rot){b[0]=z;b[2]=x;b[3]=.6;b[5]=2.9}L.push(b)}};
export const rooms={};
{const L=[[0,-.5,0,40,1,34,0xb98a5a]];for(let x=-19;x<20;x+=2)L.push([x,.02,0,.08,.04,34,0x9a6f42]);L.push([0,8,-11,40,17,.6,0xffe6b0],[0,1,-10.6,40,2,.3,0xd9a066],[-19,8,0,.6,17,34,0xffdfa0],[19,8,0,.6,17,34,0xffdfa0],[0,7.4,-10.6,15,7,.3,0x8b5a34,.05]);rooms.school=set(L);plane(rooms.school,14.2,6.3,[0,7.4,-10.42],0,1024,454,(c,w,h)=>{c.fillStyle='#1f5a44';c.fillRect(0,0,w,h);c.fillStyle='#fff';c.font='800 170px Mont';c.textAlign='center';c.fillText('2 + 2 = 🐟',w/2,h/2+30);c.font='800 54px Mont';c.fillStyle='#ffd83c';c.fillText('today: 3 comes after 9',w/2,h-55)})}
{const L=[[0,-.5,0,46,1,40,0x7a5233]];for(let x=-22;x<23;x+=2.2)L.push([x,.02,0,.08,.04,40,0x5f3d24]);wall(L,46,20,-15,0x5a4a5e,0x66546a);wall(L,34,20,-22,0x524358,0x5a4a5e,1);wall(L,34,20,22,0x524358,0x5a4a5e,1);
 const bc=[0xe8503a,0x3f86ff,0x3fbf6a,0xffc93c,0xb06bff,0xf4efe6,0x36cfc9,0xff8a3c];for(const X of[-15,-5,5,15]){L.push([X,6,-13.6,8.6,12,.3,0x6b3d1c]);for(const x of[-4.3,4.3])L.push([X+x,6,-12.8,.4,12.4,2,0x8b5a34]);for(let s=0;s<5;s++){L.push([X,.3+s*2.9,-12.8,8.6,.3,2,0x8b5a34]);if(s<4){let x=-3.9,i=0;while(x<3.7){const w=.36+.34*E.h1(X*3+s*17+i),h=1.5+.9*E.h1(X+s*7+i*3);if(E.h1(X+s+i*5)>.1)L.push([X+x+w/2,.45+s*2.9+h/2,-12.6,w*.92,h,1.3,bc[Math.floor(E.h1(X*7+s*3+i)*8)]]);x+=w;i++}}}}
 for(const x of[-10,0,10])L.push([x,15.5,-6,.12,6,.12,0x22252c],[x,12.2,-6,2.6,.5,2.6,0x22252c,.1],[x,11.8,-6,1.4,.5,1.4,0xffe9a8,.2]);L.push([0,.06,2,18,.08,12,0xa8323e],[0,.1,2,16.4,.06,10.4,0xc9505a]);rooms.under=set(L)}
{const L=[[0,-.5,0,60,1,46,0x4b515c]];for(let x=-28;x<30;x+=4)L.push([x,.02,0,.1,.04,46,0x3a3f4a]);for(let z=-20;z<22;z+=4)L.push([0,.02,z,60,.04,.1,0x3a3f4a]);
 // back wall with four windows
 L.push([0,2.2,-18,60,5.4,.8,0x5b616d],[0,17,-18,60,7,.8,0x5b616d]);for(const x of[-28,-14,0,14,28])L.push([x,9,-18,x%28==0&&x?6:5,9,.8,0x5b616d]);for(const x of[-21,-7,7,21]){L.push([x,4.9,-17.4,9.6,.4,1,0xdfe4ee],[x,13.4,-17.4,9.6,.4,1,0xdfe4ee])}
 L.push([-30,10,0,.8,21,46,0x555b67],[30,10,0,.8,21,46,0x555b67]);for(const x of[-24,24])L.push([x,10,-16.6,.8,20,.8,0xffc928]);for(let x=-24;x<=24;x+=12)L.push([x,19.5,0,.6,.6,40,0x3a3f4a]);rooms.fact=set(L);
 const sk=mesh(new T.PlaneGeometry(60,20),new T.MeshBasicMaterial({color:0x9fdcff,toneMapped:false}),[0,9,-24],rooms.fact,false)}
// meadow with hills for the academy
{const L=[[0,-1,0,240,2,240,0x74cf5a],[0,.03,40,9,.1,80,0xe2cfa0]];for(const[x,z,s,c]of[[-70,-70,40,0x5cb84a],[-20,-90,50,0x66c351],[45,-80,46,0x58b047],[90,-60,36,0x66c351]])L.push([x,s*.18,z,s*1.5,s*.4,s,c,4]);for(let i=0;i<22;i++){const s=i%2?1:-1,x=s*(24+E.h1(i)*34),z=-26+E.h1(i+50)*56;const k=.8+E.h1(i+9)*.5;L.push([x,2*k,z,1*k,4*k,1*k,0x8a5a34,.1],[x,5.2*k,z,4.6*k,3*k,4.6*k,0x3fa845,.4],[x,7.4*k,z,3.4*k,2.4*k,3.4*k,0x55c455,.4])}rooms.meadow=set(L)}
export function hideAll(){for(const k in C)C[k].g.visible=false;for(const k in P)P[k].visible=false;for(const k in rooms)rooms[k].visible=false;for(const d of DUCKS)d.visible=false;for(const m of SEATS)m.visible=false;HL.visible=false}
