import * as E from '../eng.js';
import {C,P,NAME,rooms,hideAll} from './world.js';
import SHOTS from './shots.js';
import {resolve,worst} from './fix.js';
const FIX={};
const WIDE=!E.VERT;/* 16:9 cut of the same shots */
const {T,W,H,clamp,lerp,ease,out,seg,h1,noise,proj,bit,burst}=E;
const q=new URLSearchParams(location.search),EP=+(q.get('ep')||1);
const TM=await(await fetch(`ep${EP}.json`)).json(),SH=SHOTS[EP];
if(SH.length!=TM.lines.length)throw Error(`ep${EP}: ${SH.length} shots for ${TM.lines.length} lines`);
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const c=cv.getContext('2d');document.body.append(cv);
const sm=document.createElement('canvas');sm.width=W/6;sm.height=H/6;const s2=sm.getContext('2d');
const F=(px,w=800)=>`${w} ${px}px Mont`;
function txt(s,x,y,px,col='#fff',al='center'){c.font=F(px);c.textAlign=al;c.textBaseline='middle';c.lineJoin='round';c.lineWidth=px*.2;c.strokeStyle='#120c1e';c.strokeText(s,x,y);c.fillStyle=col;c.fillText(s,x,y)}
const box=(x,y,w,h,r,f,st,lw=5)=>{c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=f;c.fill();if(st){c.strokeStyle=st;c.lineWidth=lw;c.stroke()}};
const vg=c.createRadialGradient(W/2,H/2,H*.36,W/2,H/2,H*.66);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(8,4,24,.42)');
// ---------- poses
const POSE={idle:t=>({bob:.05*Math.sin(t*2.6),la:.05*Math.sin(t*1.7),ra:-.05*Math.sin(t*1.7),hy:.1*noise(t*.7,3)}),
 walk:t=>({bob:.12*Math.abs(Math.sin(t*7)),ll:.6*Math.sin(t*7),rl:-.6*Math.sin(t*7),la:-.5*Math.sin(t*7),ra:.5*Math.sin(t*7)}),
 run:t=>({bob:.28*Math.abs(Math.sin(t*11)),lean:.22,ll:1.05*Math.sin(t*11),rl:-1.05*Math.sin(t*11),la:-1.15*Math.sin(t*11),ra:1.15*Math.sin(t*11)}),
 point:t=>({ra:-1.55,bob:.04*Math.sin(t*3)}),reach:(t,u)=>({ra:-1.6*ease(u*2),lean:.14*ease(u*2)}),grab:t=>({la:-1.35,ra:-1.35,lean:.12}),
 hold:t=>({ra:-1.5,la:-.1}),up:t=>({ra:-2.9+.1*Math.sin(t*9),la:-.3}),cheer:t=>({la:-2.8+.3*Math.sin(t*10),ra:-2.8-.3*Math.sin(t*10),bob:.3*Math.abs(Math.sin(t*5))}),
 fight:t=>({la:-1.3+.25*Math.sin(t*9),ra:-1.0-.25*Math.sin(t*9),lls:.2,rls:.2,lean:.1,bob:.06*Math.sin(t*9)}),cower:t=>({la:-2.4,ra:-2.4,las:.3,ras:.3,lean:.3,bob:-.3+.03*Math.sin(t*30)}),
 flex:t=>({la:-.2,ra:-.2,las:1.9,ras:1.9,bob:.08*Math.abs(Math.sin(t*6))}),wave:t=>({ra:-2.7+.4*Math.sin(t*11),ras:.3}),cry:t=>({la:-2.2,ra:-2.2,las:-.35,ras:-.35,bob:-1.1+.06*Math.sin(t*16),ll:-1.5,rl:-1.5,hx:.3}),
 sit:t=>({ll:-1.5,rl:-1.5,bob:-1.4,la:-.7,ra:-.7}),lie:t=>({rx:-1.45,y:.7,la:-2.7+.2*Math.sin(t*5),ra:-2.5}),slide:t=>({rx:-.9,y:.2,ll:-.5,rl:-.3,la:-2.9,ra:-2.7}),
 kick:(t,u)=>({rl:-1.7*out(u*1.6),lean:-.15,la:-.5,ra:.5}),kneel:t=>({bob:-.9,ll:-1.5,rl:.1,ra:-1.3,lean:.1}),fall:t=>({rx:-.5-.1*Math.sin(t*5),la:-2.6+.5*Math.sin(t*17),ra:-2.6-.5*Math.sin(t*16),ll:.5*Math.sin(t*13),rl:-.5*Math.sin(t*13)}),
 jolt:t=>({la:-.3,ra:-.3,las:1.2+.2*Math.sin(t*50),ras:1.2-.2*Math.sin(t*47),bob:.25+.1*Math.sin(t*40),hx:-.35,tilt:.06*Math.sin(t*44)})};
// ---------- camera
let LAST={};
const head=(k,h=3.6)=>{const a=LAST[k];return[a.x,a.y+h*a.s,a.z]};
function camera(spec,t,d,u,Y=0){const[kind,k,o={}]=spec,e=ease(u*.9+.05),sh=o.sh||0;
 if(kind=='x'){let[p,q2,p1,q1,f=45]=spec.slice(1);if(Y&&p[1]<40){const up=v=>v&&[v[0],v[1]+Y,v[2]];p=up(p);q2=up(q2);p1=up(p1);q1=up(q1)}return E.cam3(E.V3(p,p1||p,e),E.V3(q2,q1||q2,e),f,0,t,0,48)}
 if(kind=='w'){let[x,y,z]=k||[0,0,0];y+=Y;return E.cam3([x+(o.dx??3)*(1-e)+1,y+(o.h??8),z+(o.d??22)-3*e],[x,y+(o.ty??3),z],o.f??44,sh,t,0,48)}
 const[x,y,z]=head(k,kind=='c'?4.3:kind=='l'?3.6:3.2),s=LAST[k].s,side=o.side??.35;
 const dist={m:12.5,c:6.6,l:9.5,h:11}[kind]*(o.d??1)*Math.max(.8,s)*(1.06-.12*e);
 const py=kind=='l'?LAST[k].y+.8:kind=='h'?y+9:y+(kind=='c'?.3:1.4);
 E.cam3([x+Math.sin(side)*dist,py,z+Math.cos(side)*dist],[x,y+(kind=='l'?1:0)+(o.ty||0),z],o.f??42,sh,t,0,30)}
// ---------- effects
const bolt=(t,a,b,n=26,col='#c46bff')=>{let p=a;const fr=Math.floor(t*18);for(let i=1;i<=n;i++){const k=i/n,j=i<n?1:0;const np=a.map((v,x)=>lerp(v,b[x],k)+j*(h1(fr*7+i*3+x*11)-.5)*1.5);for(let s=0;s<4;s++){const r=s/4;bit(lerp(p[0],np[0],r),lerp(p[1],np[1],r),lerp(p[2],np[2],r),.22,s%2?col:'#ffffff',i,s)}p=np}};
const aura=(t,[x,y,z],col='#c46bff',n=40,R=2.2)=>{for(let i=0;i<n;i++){const a=t*4+i*2.4,p=(t*1.3+h1(i))%1;bit(x+Math.cos(a)*R*(.6+.4*h1(i+4)),y-2+p*5,z+Math.sin(a)*R*(.6+.4*h1(i+4)),.2*(1-p)+.06,i%3?col:'#ffffff',a,a)}};
const orb=(t,a,b,u,col,up)=>{for(let i=0;i<34;i++){const k=ease(clamp(u*1.35-i*.011));bit(lerp(a[0],b[0],k),lerp(a[1],b[1],k)+Math.sin(k*Math.PI)*up,lerp(a[2],b[2],k),.55*(1-i/40),i<6?'#ffffff':col,t*6+i,i)}};
let flashA=0,ICON=null;
function effects(list,t,d,u,tl){for(const f of list||[]){const[n,a,b,o]=f;
 if(n=='bolt')bolt(t,typeof a=='string'?head(a,3):a,typeof b=='string'?head(b,3):b);
 if(n=='aura')aura(t,head(a,2.6),b);
 if(n=='zap'){bolt(t,typeof a=='string'?head(a,3):a,typeof b=='string'?head(b,3):b);aura(t,typeof b=='string'?head(b,2.6):b);if(tl<.25)flashA=.7*(1-tl/.25)}
 if(n=='swap'){orb(t,head(a,3),head(b,3),seg(u,.05,.95),'#c46bff',3.5);orb(t,head(b,3),head(a,3),seg(u,.05,.95),'#35e0ff',-1)}
 if(n=='flash'&&tl<.5)flashA=1-tl/.5;
 if(n=='dust')for(let i=0;i<30;i++){const p=(t*1.6+h1(i))%1;const h=head(a,0);bit(h[0]+(h1(i+1)-.5)*2+p*(b||3),.2+p*1.5*h1(i+2),h[2]+(h1(i+3)-.5)*2,.5*(1-p),'#e9e2d0',i,p*3)}
 if(n=='tear'){const h=head(a,2.9);for(const sx of[-.45,.45]){const p=(t*.7+(sx>0?.5:0))%1;bit(h[0]+sx,h[1]-p*1.1,h[2]+.9,.16,'#6fd0ff',0,0)}}
 if(n=='leaf'){const h=head(a,2.4);const p=clamp(u*1.4);bit(h[0]+1.6-p+Math.sin(t*3)*.2,h[1]+2.4-p*2.4,h[2]+1,.5,'#ff9a2e',t*2,t*1.3)}
 if(n=='burst')burst(tl-(b||0),...a,['#ffd23c','#ffffff','#b57d4f'],60,8,6,.25,5,14,1)}}
// ---------- overlays
const icon=(s,x,y,px)=>{c.font=`${px}px "Noto Color Emoji"`;c.textAlign='center';c.textBaseline='middle';c.fillText(s,x,y)};
function card(kind,tl){const u=1-Math.pow(1-clamp(tl/.25),3);c.save();c.translate(W/2,WIDE?130:430);c.scale(u*(WIDE?.52:1),u*(WIDE?.52:1));
 if(kind=='rule1'){box(-480,-150,960,300,44,'rgba(20,16,44,.92)','#c46bff',9);icon('🖐️',-320,-20,150);txt('+',-180,-20,110);icon('🔩',-40,-20,150);txt('=',110,-20,110);icon('🔀',290,-20,160);txt('BARE HAND ON METAL = SWAP',0,104,52,'#ffd83c')}
 if(kind=='rule2'){box(-480,-150,960,300,44,'rgba(20,16,44,.92)','#35e0ff',9);icon('🖐️',-320,-20,150);icon('🔩',-130,-20,150);icon('🖐️',60,-20,150);txt('=',200,-20,100);icon('↩️',340,-20,140);txt('BOTH TOUCH IT AGAIN = BACK',0,104,50,'#ffd83c')}
 c.restore()}
function hud(t){c.save();if(WIDE){c.translate(W/2-540*.5625,0);c.scale(.5625,.5625)}c.strokeStyle='#35e0ff';c.lineWidth=8;for(const[x,y,a,b]of[[60,270,1,1],[1020,270,-1,1],[60,1650,1,-1],[1020,1650,-1,-1]]){c.beginPath();c.moveTo(x+90*a,y);c.lineTo(x,y);c.lineTo(x,y+90*b);c.stroke()}
 c.beginPath();c.arc(W/2,H/2-120,60,0,7);c.moveTo(W/2-100,H/2-120);c.lineTo(W/2-30,H/2-120);c.moveTo(W/2+30,H/2-120);c.lineTo(W/2+100,H/2-120);c.stroke();txt('🔋 98%',870,192,50,'#35e0ff');
 c.fillStyle='#35e0ff';for(let i=0;i<24;i++){const h=12+60*Math.abs(Math.sin(t*9+i*.7)*Math.sin(t*3+i));c.fillRect(310+i*19,1600-h/2,11,h)}c.restore()}
function words(s,tl,col='#ffd83c',y=WIDE?190:430,px=WIDE?108:150){const k=lerp(.55,1,out(tl*5));c.save();c.translate(W/2,y);c.scale(k,k);c.rotate(-.04);const L=s.split('\n');c.font=F(px);const f=Math.min(1,(WIDE?1500:940)/Math.max(...L.map(l=>c.measureText(l).width)));L.forEach((l,i)=>txt(l,0,i*px*f*1.05,px*f,col));c.restore()}
function tags(list,busy){const used=[];for(const k in list){const a=LAST[k];if(!a||!C[k].g.visible)continue;const v=proj(a.x,a.y+6.5*a.s,a.z);if(!v[2]||v[0]<0||v[0]>W)continue;const[n,col]=NAME[list[k]];const x=clamp(v[0],150,W-150);let y_=WIDE?Math.min(v[1]-60,H-330):clamp(v[1],330,H-700);if(WIDE&&y_<56)continue;/* no room above the head: drop it, never cover the face */c.font=F(60);const w=c.measureText(n).width+64;if(WIDE){if(busy&&y_<420)continue;/* never under a big title */for(const[ux,uy,uw]of used)if(Math.abs(x-ux)<(w+uw)/2+10&&Math.abs(y_-uy)<120)y_=uy-130;if(y_<56)continue;used.push([x,y_,w])}const y=y_;box(x-w/2,y-48,w,96,26,col,'#fff',7);txt(n,x,y+3,60);c.beginPath();c.moveTo(x-22,y+50);c.lineTo(x,y+80);c.lineTo(x+22,y+50);c.closePath();c.fillStyle=col;c.fill()}}
const CAP=[];for(const l of TM.lines){const ws=l.text.split(' ');const Ps=[];let p=[];for(const w of ws){p.push(w);const s=p.join(' ');if(/[.?!,:]$/.test(w)&&(p.length>1||/[.?!]$/.test(w))||p.length>=3||s.length>16){Ps.push(s);p=[]}}if(p.length){if(p.length==1&&Ps.length&&!/[.?!,]$/.test(Ps.at(-1)))Ps[Ps.length-1]+=' '+p[0];else Ps.push(p.join(' '))}
 const wt=Ps.map(s=>s.replace(/[^a-z0-9 ]/gi,'').length+(/[.?!]$/.test(s)?5:/,$/.test(s)?2.5:0)+1.5);wt[wt.length-1]-=3.5;const Tt=wt.reduce((a,b)=>a+b,0);let t=l.a;Ps.forEach((s,i)=>{const d=(l.b-l.a)*wt[i]/Tt;CAP.push([t,i==Ps.length-1?l.b+.14:t+d,s,l.sp]);t+=d})}
const KEY=/^(metal|swap|gloves|touch|bare|seven|rex|lightning|robot|soul|trapped|clocktower|never|nobody|bully|back|glove|fire|bell|lever|fist|kick|falling|lunged|ripped|slapped|shatter|nice|weather|three|two|one|both|same|coach|maya|jenny|grandpa)$/i;
function cap(t){const k=CAP.find(x=>t>=x[0]&&t<x[1]);if(!k)return;const px=WIDE?72:90,ws=k[2].split(' ');c.font=F(px);const sp=c.measureText(' ').width*1.05,w=ws.map(x=>c.measureText(x).width);const wd=r=>r.reduce((a,i)=>a+w[i]+sp,-sp);let R=[ws.map((_,i)=>i)];if(wd(R[0])>(WIDE?1500:900)){let best=1e9,B;for(let n=1;n<ws.length;n++){const l=R[0].slice(0,n),r=R[0].slice(n),z=Math.max(wd(l),wd(r));if(z<best){best=z;B=[l,r]}}if(B)R=B}
 const s=lerp(.8,1,out((t-k[0])/.11));c.save();c.translate(W/2,(WIDE?970:1390)-(R.length-1)*(WIDE?40:56));c.scale(s,s);const base=k[3]=='R'?'#ff8a8a':k[3]=='S'?'#8fd0ff':'#fff';R.forEach((r,j)=>{let x=-wd(r)/2;for(const i of r){txt(ws[i],x,j*(WIDE?80:112),px,KEY.test(ws[i].replace(/[^a-z]/gi,''))?'#ffd83c':base,'left');x+=w[i]+sp}});c.restore()}
// ---------- frame
const starts=TM.lines.map((l,i)=>i?l.a:0);
window.frame=t=>{let i=0;while(i+1<starts.length&&starts[i+1]<=t)i++;const e=i+1<starts.length?starts[i+1]:TM.total,list=SH[i];
 // several shots per line share its time
 const n=list.length,d=(e-starts[i])/n,j=Math.min(n-1,Math.floor((t-starts[i])/d)),s=list[j],tl=t-starts[i]-j*d,u=clamp(tl/d);
 E.reset();E.LV.tm.value=t;E.SK.tm.value=t;hideAll();Object.assign(E.VF,{k:1.5,px:0,py:0,lk:WIDE?1.12:0});flashA=0;
 const set=s.set||'yard';
 if(rooms[set]){const r=rooms[set];r.visible=true;if(set!='roof'){E.world.visible=false;E.clouds.visible=false;E.skyc(0x14101c,0x2a2230,0x14101c);E.light(0xffe2bd,set=='gym'?2.6:2.1,0xcfd8ff,0x6a5a50,set=='basement'?.85:1.0,[.45,1,.8]);E.fog(0x1a1420,60,200);E.sc.environmentIntensity=.25;E.pt.position.set(-6,8,2);E.pt.color.set(0xffb060);E.pt.intensity=45}else{r.position.y=70;r.updateMatrixWorld()}}
 else{E.school.position.set(-19,0,-14);E.school.rotation.y=.5;E.park.visible=false;E.pad.visible=false}
 if(s.dusk)E.dusk();
 const Y=set=='roof'?70:0;
 for(const k in s.p||{}){const v=s.p[k],g=P[k];g.visible=true;g.position.set(v[0],v[1]+Y,v[2]);g.rotation.set(v[4]||0,v[3]||0,v[5]||0);g.scale.setScalar(v[6]||1)}
 const keys=Object.keys(s.a||{}),t0=starts[i]+j*d,prio=s.cam[0]!='x'&&s.cam[0]!='w'&&keys.includes(s.cam[1])?[s.cam[1],...keys.filter(k=>k!=s.cam[1])]:keys;
 const poses=(u,t,off)=>{LAST={};for(const k in s.a||{}){const[x,z,ry=0,pose='idle',face,o={}]=s.a[k];const R=C[k];const base=POSE[pose](t+(k.charCodeAt(0)%7),u);const to=o.to,m=to?ease(seg(u,o.t0??0,o.t1??1)):0,X=(to?lerp(x,to[0],m):x)+off[k][0],Z=(to?lerp(z,to[1],m):z)+off[k][1],y=Y+(o.y||0)+(o.toy!=null?(o.toy-(o.y||0))*m:0)+(base.y||0);
  const q={...base,x:X,y,z:Z,ry,face:k=='s'?(face||'7a'):(face||'normal'),bare:o.bare,s:o.s,...(o.q||{})};if(k=='s'){q.bob=(q.bob||0)*.6}
  R.pose(q);if(!face&&k!='s'&&o.soul=='r')R.pose({...q,face:'mad'});LAST[k]={x:X,y,z:Z,s:(o.s||1)*R.g.scale.x/(o.s||1)}}};
 const key=i+':'+j;if(!FIX[key])FIX[key]=resolve(prio,(v,off)=>poses(v,t0+v*d,off),Array.from({length:31},(_,n)=>n/30),set);
 if(window.verify&&FIX[key].fine===undefined)FIX[key].fine=worst(prio,(v,off)=>poses(v,t0+v*d,off),FIX[key].off,Array.from({length:31},(_,n)=>n/30),set);
 poses(u,t,FIX[key].off);
 camera(s.cam,t,d,u,Y);effects(s.fx,t,d,u,tl);
 E.flush();E.gl.render(E.sc,E.cam);
 c.globalCompositeOperation='source-over';c.globalAlpha=1;c.drawImage(E.gl.domElement,0,0);
 s2.globalCompositeOperation='copy';s2.filter='brightness(.72) contrast(2.1) blur(5px)';s2.drawImage(E.gl.domElement,0,0,W/6,H/6);s2.filter='none';c.globalCompositeOperation='screen';c.globalAlpha=.3;c.drawImage(sm,0,0,W,H);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.fillStyle=vg;c.fillRect(0,0,W,H);
 if(s.ghost){c.fillStyle='rgba(120,160,255,.28)';c.globalCompositeOperation='color';c.fillRect(0,0,W,H);c.globalCompositeOperation='source-over';txt('5 MINUTES AGO',W/2,WIDE?90:260,WIDE?52:64,'#cfe0ff')}
 if(s.hud)hud(t);
 if(s.sw)tags(s.sw,s.word||s.card);
 if(s.card)card(s.card,tl);if(s.word)words(s.word,tl,s.wc);
 if(flashA>0){c.fillStyle=`rgba(235,220,255,${flashA})`;c.fillRect(0,0,W,H)}
 if(!WIDE){box(46,150,230,78,22,'rgba(16,12,36,.82)','#c46bff',5);txt('PART '+EP,161,192,48,'#ffd83c')}else{box(36,36,200,66,20,'rgba(16,12,36,.82)','#c46bff',4);txt('PART '+EP,136,72,40,'#ffd83c')}
 cap(t);return cv.toDataURL('image/jpeg',.93)};
window.report=()=>{window.verify=1;const R=[];for(let i=0;i<SH.length;i++){const e=i+1<SH.length?starts[i+1]:TM.total,n=SH[i].length,d=(e-starts[i])/n;for(let j=0;j<n;j++){frame(starts[i]+(j+.5)*d);const f=FIX[i+':'+j];const moved=Object.entries(f.off).filter(([k,v])=>v[0]||v[1]).map(([k,v])=>k+':'+Math.hypot(...v).toFixed(1));if(f.fine)R.push([i,j,moved.join(' '),f.fine?f.fine.mover+'/'+f.fine.other+' '+f.fine.d.toFixed(2):''])}}return R};
window.mids=()=>{const R=[];for(let i=0;i<SH.length;i++){const e=i+1<SH.length?starts[i+1]:TM.total,n=SH[i].length,d=(e-starts[i])/n;for(let j=0;j<n;j++)R.push([i,j,starts[i]+(j+.5)*d])}return R};
window.total=TM.total;window.tagged=()=>{const R=[];for(let i=0;i<SH.length;i++){const e=i+1<SH.length?starts[i+1]:TM.total,n=SH[i].length,d=(e-starts[i])/n;SH[i].forEach((s,j)=>{if(s.sw)R.push([starts[i]+j*d,starts[i]+(j+1)*d])})}return R};window.ok=1;
