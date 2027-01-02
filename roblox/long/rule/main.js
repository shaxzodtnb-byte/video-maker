import * as E from '../eng.js';
import {C,P,NAME,rooms,hideAll,DUCKS,seats,screen,panel,eye} from './world.js';
import {valscr,bigduck,crownOn} from './props.js';
const EP=new URLSearchParams(location.search).get('ep')||'1';const SHOTS=(await import(`./shots${EP}.js`)).default;
import {resolve,worst,extra} from './fix.js';import {sunface,string,giant} from './props3.js';
const V=E.VERT,VX={};
const {T,W,H,clamp,lerp,ease,out,seg,h1,noise,proj,bit,burst}=E,PI=Math.PI;
const TM=await(await fetch(`tm${EP}.json`)).json(),LN=TM.lines;
const miss=LN.filter(l=>!SHOTS[l.id]).map(l=>l.id),xtra=Object.keys(SHOTS).filter(k=>!LN.find(l=>l.id==k));if(miss.length||xtra.length)throw Error('missing '+miss+' | extra '+xtra);
const SH=LN.map(l=>SHOTS[l.id]);
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const c=cv.getContext('2d');document.body.append(cv);
const sm=document.createElement('canvas');sm.width=W/6;sm.height=H/6;const s2=sm.getContext('2d');
const F=(px,w=800)=>`${w} ${px}px Mont`;
function txt(s,x,y,px,col='#fff',al='center'){c.font=F(px);c.textAlign=al;c.textBaseline='middle';c.lineJoin='round';c.lineWidth=px*.2;c.strokeStyle='#120c1e';c.strokeText(s,x,y);c.fillStyle=col;c.fillText(s,x,y)}
const box=(x,y,w,h,r,f,st,lw=5)=>{c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=f;c.fill();if(st){c.strokeStyle=st;c.lineWidth=lw;c.stroke()}};
const icon=(s,x,y,px)=>{c.font=`${px}px "Noto Color Emoji"`;c.textAlign='center';c.textBaseline='middle';c.fillText(s,x,y)};
const vg=c.createRadialGradient(W/2,H/2,H*.42,W/2,H/2,H*1.02);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(8,4,24,.4)');
// ---------- living faces: mouth follows the voice, eyes blink
const FT={};const EYES=new Set(['normal','smile','shock','scared','mad','sad','look','7a','7s','7o']);
function faceTex(name,skin,m,bl){const k=name+skin+m+bl;if(FT[k])return FT[k];const src=E.face(name,skin).image,x=document.createElement('canvas');x.width=x.height=320;const g=x.getContext('2d');g.drawImage(src,0,0);const D='#1b1420',s7=name[0]=='7';
 if(m){g.clearRect(94,190,132,130);g.fillStyle='#7a1f2b';g.strokeStyle=D;g.lineWidth=9;g.beginPath();g.ellipse(160,238,m==1?30:40,m==1?16:34,0,0,7);g.fill();g.stroke();if(m==2){g.save();g.clip();g.fillStyle='#fff';g.fillRect(115,200,90,17);g.fillStyle='#e2606e';g.beginPath();g.ellipse(160,272,26,16,0,0,7);g.fill();g.restore()}}
 if(bl){name=='shock'?g.clearRect(20,58,280,140):g.clearRect(30,s7?88:86,260,s7?92:104);g.strokeStyle=D;g.lineWidth=11;g.lineCap='round';for(const q of s7?[96,224]:[92,228]){g.beginPath();g.moveTo(q-26,140);g.quadraticCurveTo(q,156,q+26,140);g.stroke()}}
 const t=new T.CanvasTexture(x);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return FT[k]=t}
const worryTex=skin=>{const k='7w'+skin;if(FT[k])return FT[k];const x=document.createElement('canvas');x.width=x.height=320;const g=x.getContext('2d'),D='#1b1420';g.lineCap='round';for(const q of[96,224]){g.fillStyle=D;g.beginPath();g.ellipse(q,142,23,31,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.ellipse(q+7,130,9,10,0,0,7);g.fill()}g.strokeStyle=D;g.lineWidth=11;g.beginPath();g.moveTo(62,92);g.lineTo(118,70);g.moveTo(202,70);g.lineTo(258,92);g.stroke();g.lineWidth=10;g.beginPath();g.moveTo(112,238);for(let i=1;i<7;i++)g.lineTo(112+i*16,i%2?224:244);g.stroke();const t=new T.CanvasTexture(x);t.colorSpace=T.SRGBColorSpace;return FT[k]=t};
const envAt=t=>+(TM.env[Math.round(t*30)]||0);
// ---------- poses
const S=Math.sin,A=Math.abs;
const POSE={idle:t=>({bob:.05*S(t*2.6),la:.05*S(t*1.7),ra:-.05*S(t*1.7),hy:.1*noise(t*.7,3)}),
 talk:t=>({bob:.05*A(S(t*4)),la:-.35+.25*S(t*3.1),ra:-.6+.4*S(t*3.7+1),hy:.12*S(t*1.9),hz:.05*S(t*2.7)}),
 walk:t=>({bob:.12*A(S(t*7)),ll:.6*S(t*7),rl:-.6*S(t*7),la:-.5*S(t*7),ra:.5*S(t*7)}),
 run:t=>({bob:.28*A(S(t*11)),lean:.22,ll:1.05*S(t*11),rl:-1.05*S(t*11),la:-1.15*S(t*11),ra:1.15*S(t*11)}),
 sneak:t=>({bob:-.25+.1*A(S(t*4)),lean:.25,ll:.6*S(t*4),rl:-.6*S(t*4),la:-1.1,ra:-1.1,hy:.4*S(t*2)}),
 point:t=>({ra:-1.55,bob:.04*S(t*3)}),pointup:t=>({ra:-2.8,la:-.2,hx:-.2,bob:.04*S(t*3)}),reach:(t,u)=>({ra:-1.6*ease(u*2),lean:.14*ease(u*2)}),offer:t=>({la:-1.3,ra:-1.3,bob:.08*S(t*6),lean:.08}),
 hold:t=>({ra:-1.5,la:-.1}),up:t=>({ra:-2.9+.1*S(t*9),la:-.3}),cheer:t=>({la:-2.8+.3*S(t*10),ra:-2.8-.3*S(t*10),bob:.3*A(S(t*5))}),
 clap:t=>({la:-1.4,ra:-1.4,las:-.15-.3*A(S(t*9)),ras:-.15-.3*A(S(t*9)),bob:.1*A(S(t*9))}),
 proud:t=>({la:-.15,ra:-.15,las:.75,ras:.75,bob:.05*S(t*3),hx:-.12}),shrug:t=>({la:-.7,ra:-.7,las:.8,ras:.8,hz:.14,bob:.04*S(t*3)}),
 no:t=>({hy:.55*S(t*11),la:-.5,ra:-.5,las:.2,ras:.2}),nod:t=>({hx:.2*S(t*9)}),
 cower:t=>({la:-2.4,ra:-2.4,las:.3,ras:.3,lean:.2,bob:-.1+.03*S(t*30)}),sad:t=>({hx:.35,la:.05,ra:-.05,bob:.03*S(t*2)}),cry:t=>({hx:.35,la:-2.3,ra:-2.3,las:-.35,ras:-.35,bob:.05*A(S(t*13))}),
 think:t=>({ra:-2.25,ras:-.3,la:-.7,las:-.5,hz:.12,hy:.15*S(t*1.3)}),cuffed:t=>({la:-.55,ra:-.55,las:-.32,ras:-.32,bob:.05*S(t*3)}),
 chair:t=>({ll:-1.5,rl:-1.5,bob:.1,la:-.75,ra:-.75,hy:.1*noise(t*.8,2)}),chairtalk:t=>({ll:-1.5,rl:-1.5,bob:.1,la:-.75,ra:-1.3+.35*S(t*4),hy:.12*S(t*2)}),chairup:t=>({ll:-1.5,rl:-1.5,bob:.1,la:-2.8+.2*S(t*9),ra:-2.8-.2*S(t*9)}),
 climb:t=>({la:-2.5+.4*S(t*7),ra:-2.5-.4*S(t*7),ll:-.6+.5*S(t*7),rl:-.6-.5*S(t*7),lean:.15}),push:t=>({la:-1.55,ra:-1.55,lean:.22+.12*S(t*9),ll:.35,rl:-.35,bob:.05*S(t*9)}),pull:t=>({la:-1.5,ra:-1.5,lean:-.25,ll:-.3,rl:.2}),
 water:t=>({ra:-1.2+.08*S(t*4),la:-.1,lean:.08}),grab:t=>({la:-1.4,ra:-1.4,lean:.12}),hug:t=>({la:-1.45,ra:-1.45,las:-.25,ras:-.25,lean:.06}),
 tremble:t=>({bob:.03*S(t*37),la:-.5,ra:-.5,las:.1,ras:.1,hx:.1,tilt:.02*S(t*31)}),float:t=>({bob:.2*S(t*3),la:-1.2+.2*S(t*4),ra:-1.2-.2*S(t*4),ll:.2,rl:-.2}),salute:t=>({ra:-2.4,ras:-.35,bob:.03*S(t*3)}),
 hold1:t=>({ra:-2.95+.05*S(t*2.3),ras:-.1,la:.06*S(t*2),hy:.1*noise(t*.7,3),bob:.05*S(t*2.6)}),hold2:t=>({ra:-2.95+.04*S(t*7),ras:-.1,la:-.25,las:.95,tilt:.16,bob:.03*S(t*23)}),hang:t=>({ra:-2.9,ras:.15,la:-.2,ll:.35*S(t*5),rl:-.35*S(t*5),tilt:.08*S(t*3),hx:-.25}),bounce:t=>({bob:2.1*A(S(t*5.2)),la:-2.5+.3*S(t*10),ra:-2.5-.3*S(t*10)}),sit:t=>({ll:-1.5,rl:-1.5,la:-.5,ra:-.5,bob:.02*S(t*2)}),listen:t=>({lean:.95,la:-1.15,ra:-2.5,ras:-.45,hx:-.55,hz:.42,hy:-.25,ll:-.5,rl:-.5,bob:.1+.03*S(t*2)}),knock:t=>({lean:.95,la:-.9,ra:-1.5-.5*A(S(t*9)),hx:-.75,ll:-.5,rl:-.5,bob:.1}),read:t=>({la:-1.15,ra:-1.15,las:-.12,ras:-.12,hx:.28}),bow:t=>({lean:.5,hx:.2,la:.3,ra:-1.2,ras:-.5})};
// ---------- camera
let LAST={};
const head=(k,h=3.6)=>{const a=LAST[k];if(!a)throw Error('no actor '+k);return[a.x,a.y+h*a.s,a.z]};
function camera(spec,t,d,u){const[kind,k,o={}]=spec,e=ease(u*.9+.05),sh=o.sh||0;
 if(kind=='x'){const[p,q2,p1,q1,f=45]=spec.slice(1);return E.cam3(E.V3(p,p1||p,e),E.V3(q2,q1||q2,e),f,spec[6]||0,t,0,48)}
 if(kind=='w'){const[x,y,z]=k||[0,0,0];return E.cam3([x+(o.dx??2.4)*(1-2*e),y+(o.h??8),z+(o.d??22)-3*e],[x,y+(o.ty??3),z],o.f??44,sh,t,0,48)}
 const[x,y,z]=head(k,kind=='c'?4.6:kind=='l'?3.6:3.4),s=LAST[k].s,side=(o.side??.35)+(o.orb??.1)*(e-.5);
 const dist={m:12.5,c:7.2,l:9.5,h:11}[kind]*(o.d??1)*Math.max(.8,s)*(1.08-.16*e);
 const py=kind=='l'?LAST[k].y+.9:kind=='h'?y+8:y+(kind=='c'?.3:1.3);
 E.cam3([x+S(side)*dist,py,z+Math.cos(side)*dist],[x+(o.tx||0),y+(kind=='l'?1:0)+(o.ty||0),z],o.f??42,sh,t,0,34)}
// ---------- effects
let flashA=0;
function effects(list,t,d,u,tl){for(const f of list||[]){const[n,a,b,o]=f;
 if(n=='flash'&&tl<.4)flashA=.8*(1-tl/.4);
 if(n=='tear'){const h=head(a,4.75);for(const sx of[-.36,.36]){const p=(t*.8+(sx>0?.5:0))%1;bit(h[0]+sx,h[1]-p*1.3,h[2]+.95*(LAST[a].s),.17,'#6fd0ff')}}
 if(n=='confetti')for(let i=0;i<90;i++){const p=(t*.35+h1(i))%1;bit(a[0]+(h1(i+1)-.5)*(b||18),a[1]+11-p*12,a[2]+(h1(i+2)-.5)*9,.26,['#ffd23c','#ff6fa8','#35e0ff','#8fe06a','#b06bff'][i%5],t*3+i,t*2+i)}
 if(n=='water')for(let i=0;i<16;i++){const p=(t*1.6+i/16)%1;bit(a[0]+p*1.3*(b||1),a[1]-p*p*2.6,a[2]+(h1(i)-.5)*.3,.16,o||'#6fd0ff',t*4,i)}
 if(n=='burst')burst(tl-(b||0),...a,o||['#ffd23c','#ffffff','#ff8a3c'],70,9,8,.3,5,14,1.4);
 if(n=='steam')for(let i=0;i<18;i++){const p=(t*.7+h1(i))%1;bit(a[0]+(h1(i+3)-.5)*1.6,a[1]+p*4,a[2]+(h1(i+5)-.5)*1.6,.5*(1-p)+.1,o||'#ffffff',t+i,i)}
 if(n=='crumbs')for(let i=0;i<14;i++){const x=a[0]-i*1.9+((b||0)*tl)%1.9;bit(x,.2,a[2]+.35*S(i*2.1),.34,'#e0a050',i,i*2)}
 if(n=='fish')for(let i=0;i<60;i++){const p=(t*.3+h1(i))%1,x=a[0]+(h1(i+1)-.5)*24,y=16-p*17,z=a[2]+(h1(i+2)-.5)*12;bit(x,y,z,.95,i%2?'#ff9a2e':'#35b8ff',0,t*2+i,.5,.26);bit(x-.6*Math.cos(t*2+i),y,z+.6*S(t*2+i),.4,'#ffffff',0,t*2+i,.6,.2)}
 if(n=='drip')for(let i=0;i<34;i++){const p=(t*.9+h1(i))%1;bit(a[0]+(h1(i+1)-.5)*(b||12),a[1]-p*p*9,a[2]+h1(i+2)*.8,.16+.3*h1(i+3),i%3?'#f4efe6':'#d9903f',t*5+i,i)}
 if(n=='loaves')for(let i=0;i<(b||90);i++){const q=tl-(o?.t||0);if(q<0)continue;const v=7+h1(i)*13,an=h1(i+7)*6.283,rd=(2+h1(i+3)*11)*Math.min(1,q*.9),y0=a[1]+h1(i+5)*3,y=Math.max(.45,y0+v*q-15*q*q),g=y<=.45?0:1;const x=a[0]+Math.cos(an)*rd,z=a[2]+S(an)*rd*.8+1;bit(x,y,z,1.9,i%2?'#d9903f':'#e8b060',g*t*6+i,i+g*t*3,.85,1.15)}
 if(n=='dust')for(let i=0;i<170;i++){const q=tl-(o?.t||0);if(q<0||q>2.6)continue;const an=h1(i)*6.283,rd=(3+h1(i+1)*10)*(1-Math.exp(-q*2.2));bit(a[0]+Math.cos(an)*rd,a[1]+h1(i+2)*(b||5)*Math.min(1,q*1.5),a[2]+S(an)*rd*.7+2,(.35+h1(i+4)*.75)*Math.max(0,1-q/2.6),i%2?'#efe6d6':'#d8ccb8',i+t,i)}
 if(n=='rain')for(let i=0;i<(b||40);i++){const p=(t*.45+h1(i))%1,x=a[0]+(h1(i+1)-.5)*17,z=a[2]+(h1(i+2)-.5)*9;bit(x,15-p*16,z,1.5,i%2?'#d9903f':'#e8b060',t*3+i,t*2+i,.7,.95)}
 if(n=='gtear')for(let i=0;i<26;i++){const p=(t*.55+h1(i))%1,s=i%2?1:-1;bit(s*5.4+(h1(i+1)-.5)*1.4,5-p*8,2.2+p*2+h1(i+3),.7,'#7fd0ff',0,0,1)}
 if(n=='zzz')for(let i=0;i<3;i++){const p=(t*.3+i/3)%1;bit(a[0]+p*4,a[1]+p*5,a[2],.5+p*.8,'#ffffff',0,0,.25,.25)}
 if(n=='spark')for(let i=0;i<40;i++){const p=(t*1.4+h1(i))%1,an=i*2.4;bit(a[0]+Math.cos(an)*p*(b||4),a[1]+S(an)*p*(b||4)-p*p*2,a[2]+.6,.24*(1-p)+.05,i%2?'#ffd23c':'#ff5a3c',an,t*5)}}}
// ---------- overlays
const pop=(tl,x,y,r=0)=>{const k=lerp(.55,1,out(tl*5));c.translate(x,y);c.scale(k,k);c.rotate(r)};
const wrapV=s=>{const w=s.split(' ');if(!V||s.length<12||w.length<2||s.includes('\n'))return s;let b=s,m=99;for(let i=1;i<w.length;i++){const q=[w.slice(0,i).join(' '),w.slice(i).join(' ')],n=Math.max(q[0].length,q[1].length);if(n<m){m=n;b=q.join('\n')}}return b};
function words(s,tl,col='#ffd83c',px=112,wx=W/2,wy){if(V){wx=W/2;s=wrapV(s)}c.save();pop(tl,wx,wy||(V?300:150),-.03);const L=s.split('\n');c.font=F(px);const f=Math.min(V?1.25:1,(V?930:1500)/Math.max(...L.map(l=>c.measureText(l).width)));L.forEach((l,i)=>txt(l,0,i*px*f*1.05,px*f,col));c.restore()}
function postcard(tl,u,big){c.fillStyle='rgba(12,8,30,.55)';c.fillRect(0,0,W,H);c.save();pop(tl,W/2,V?690:H/2-60,-.05+.03*u);const z=1+.06*u;c.scale(z,z);if(V){const e=big?ease(u*1.6):0,q=lerp(.84,1.55,e);c.scale(q,q);c.translate(-280*e,0)}else if(big){const q=1+1.5*ease(u*1.3);c.translate(-430*(q-1)/1,-250*(q-1)/1*.9);c.scale(q,q)}
 c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=40;c.shadowOffsetY=14;box(-560,-340,1120,680,26,'#fffaf0');c.shadowColor='transparent';
 box(-520,-300,520,600,14,'#8fd8ff');c.fillStyle='#74cf5a';c.fillRect(-520,120,520,180);c.fillStyle='#fff';c.fillRect(-450,-60,380,230);c.fillStyle='#e8503a';c.beginPath();c.moveTo(-480,-60);c.lineTo(-260,-190);c.lineTo(-40,-60);c.fill();c.fillStyle='#5aa9e6';for(const x of[-420,-320,-160])c.fillRect(x,-20,60,70);c.fillStyle='#8b5a34';c.fillRect(-285,70,60,100);c.font=F(34,900);c.textAlign='center';c.textBaseline='middle';c.fillStyle='#b8860b';c.fillText('GENIUS ACADEMY',-260,232);
 c.fillStyle='#22305c';c.font=F(58);c.textAlign='left';c.fillText('Dear Tobi,',50,-210);c.fillText('School is',50,-90);c.fillText('GREAT!',50,-15);c.fillText('Love, Nova',50,115);c.strokeStyle='#cbbf9f';c.lineWidth=4;for(const y of[-165,-45,30,160]){c.beginPath();c.moveTo(50,y);c.lineTo(500,y);c.stroke()}icon('🐟',430,235,104);c.restore()}
function codeV(items,tl){items.forEach(([e,a,b],i)=>{const q=clamp((tl-i*.12)/.25);if(!q)return;c.save();c.translate(W/2,300+i*190);c.scale(out(q),out(q));box(-430,-84,860,168,34,'rgba(20,16,44,.93)','#ffd83c',8);icon(e,-335,4,112);txt(a,60,-32,54,'#fff');txt(b,60,36,48,'#ffd83c');c.restore()})}
function code(items,tl){if(V)return codeV(items,tl);const n=items.length,w=520,g=30,x0=W/2-(n*w+(n-1)*g)/2;items.forEach(([e,a,b],i)=>{const q=clamp((tl-i*.12)/.25);if(!q)return;c.save();c.translate(x0+i*(w+g)+w/2,190);c.scale(out(q),out(q));box(-w/2,-140,w,280,34,'rgba(20,16,44,.93)','#ffd83c',8);icon(e,0,-52,118);txt(a,0,50,44,'#fff');txt(b,0,102,38,'#ffd83c');c.restore()})}
function tags(list){const used=[];for(const k of list){const a=LAST[k];if(!a||!C[k].g.visible)continue;const v=proj(a.x,a.y+(k=='m'?8.1:7.1)*a.s,a.z);if(!v[2]||v[0]<0||v[0]>W)continue;const[n,col]=NAME[k];c.font=F(54);const w=c.measureText(n).width+60,x=clamp(v[0],w/2+20,W-w/2-20);const y=v[1]-20;if(y<(V?230:56)||y>H-(V?760:330))continue;if(used.some(q=>A(q[0]-x)<(q[2]+w)/2&&A(q[1]-y)<110))continue;used.push([x,y,w]);box(x-w/2,y-42,w,84,24,col,'#fff',6);txt(n,x,y+3,54);c.beginPath();c.moveTo(x-18,y+44);c.lineTo(x,y+68);c.lineTo(x+18,y+44);c.closePath();c.fillStyle=col;c.fill()}}
const CAP=[];for(const l of LN){const ws=l.text.split(' ');const Ps=[];let p=[];for(const w of ws){p.push(w);const s=p.join(' ');if(w!='Mr.'&&/[.?!,:]$/.test(w)&&(p.length>1||/[.?!]$/.test(w))||(w!='Mr.'&&(p.length>=(V?3:4)||s.length>(V?13:19)))){Ps.push(s);p=[]}}if(p.length){if(p.length==1&&Ps.length&&!/[.?!,]$/.test(Ps.at(-1)))Ps[Ps.length-1]+=' '+p[0];else Ps.push(p.join(' '))}
 const wt=Ps.map(s=>s.replace(/[^a-z0-9 ]/gi,'').length+(/[.?!]$/.test(s)?5:/,$/.test(s)?2.5:0)+1.5);wt[wt.length-1]-=3.5;const Tt=wt.reduce((a,b)=>a+b,0);let t=l.a;Ps.forEach((s,i)=>{const d=(l.b-l.a)*wt[i]/Tt;CAP.push([t,i==Ps.length-1?l.b+.16:t+d,s,l.sp]);t+=d})}
const KEY=/^(ducks?|rules|one|two|fired|bread|roof|geniuses|run|bun|nobody|everybody|loaf|never|nine|thousand|mayor|secrets?|small|big|nothing|richest|poorest|scrap|priceless|ours|friend|party|free|window|wig|seven|sun|string|night|forever|statue|sandwich|sneezing|clapping|ice|cream|best|history|sun|slipped|friend|go|dark|light|family|robot|joke|jokes|illegal|giant|falls|bananas|boring|taxes|knock|crying|boo|hello|laughing|legal|problem|three|five)$/i;
const CC={S:'#8fd0ff',L:'#ff9cc6',B:'#ffc98a',D:'#9db8ff',W:'#a6e89a',P:'#d6a8ff',M:'#ffe066',N:'#7ff0df',X:'#6ff0ff',G:'#b6f59a'};
function capt(t){const k=CAP.find(x=>t>=x[0]&&t<x[1]);if(!k)return;const px=V?88:74,ws=k[2].split(' ');c.font=F(px);const sp=c.measureText(' ').width*1.05,w=ws.map(x=>c.measureText(x).width),tw=w.reduce((a,b)=>a+b+sp,-sp),s=lerp(.84,1,out((t-k[0])/.11))*Math.min(1,(V?850:1600)/tw);c.save();c.translate(W/2,V?1360:975);c.scale(s,s);let x=-tw/2;ws.forEach((q,i)=>{txt(q,x,0,px,k[3]=='T'&&KEY.test(q.replace(/[^a-z]/gi,''))?'#ffd83c':CC[k[3]]||'#fff','left');x+=w[i]+sp});c.restore()}
// ---------- light moods
function mood(m){if(m=='dusk')return E.dusk();
 if(m=='night'){E.skyc(0x070d33,0x2b3f86,0x1a2550,0,1);E.light(0xa9c0ff,1.5,0x7f96e0,0x3a4470,.95,[-.5,1,.55]);E.fog(0x1b2654,70,330);E.clouds.material.color.set(0x3a4a86);E.clouds.material.emissiveIntensity=.03;E.sc.environmentIntensity=.2}
 if(m=='red'){E.light(0xff8a70,2.2,0xff9a8a,0x6a2a2a,.9,[.4,1,.7]);E.pt.color.set(0xff3b2e);E.pt.intensity=120}}
const TOP={t:6.1,s:6.6,l:6.9,b:7.0,d:6.3,w:6.5,p:6.7,m:7.4,n:5.9,g:5.9,h:5.9,y:7.2,z:6.9},ROOM={},FIX={},starts=LN.map((l,i)=>i?l.a-.07:0);
const parts=SH.map(l=>{const w=l.map(s=>s.k||1),T_=w.reduce((a,b)=>a+b);let q=0;return w.map(x=>{const r=[q/T_,x/T_];q+=x;return r})});
const at=(i,j)=>{const e=i+1<SH.length?starts[i+1]:TM.total,D=e-starts[i],[a,b]=parts[i][j];return[starts[i]+a*D,b*D]};
window.frame=t=>{let i=0;while(i+1<starts.length&&starts[i+1]<=t)i++;let j=SH[i].length-1;while(j&&at(i,j)[0]>t)j--;const s=SH[i][j],[t0,d]=at(i,j),tl=t-t0,u=clamp(tl/d);
 E.reset();E.LV.tm.value=t;E.SK.tm.value=t;hideAll();Object.assign(E.VF,{k:1.5,px:0,py:0,lk:1.12},s.vf);flashA=0;E.world.position.set(0,0,0);E.world.rotation.y=0;E.park.visible=false;E.pad.visible=false;
 const set=s.set||'yard';
 if(rooms[set]){rooms[set].visible=true;E.world.visible=false;if(set!='meadow'){E.clouds.visible=false;E.skyc(0x14101c,0x2a2230,0x14101c);E.fog(0x1a1420,70,240);E.sc.environmentIntensity=.28;
   if(set=='school')E.light(0xfff0d2,2.6,0xfff4e0,0xa08a6a,1.05,[.5,1,.8]);
   if(set=='under'){E.light(0xffd9a0,2.0,0xffe2c0,0x6a4a5a,.9,[.35,1,.7]);E.pt.position.set(0,10,3);E.pt.color.set(0xffc070);E.pt.intensity=130}
   if(set=='fact'){E.light(0xe8f0ff,2.2,0xcfdcff,0x5a6070,.95,[.45,1,.8]);E.pt.position.set(0,9,5);E.pt.color.set(0x35e0ff);E.pt.intensity=60}}}
 else if(set=='shop'){E.world.rotation.y=-PI/2;E.world.position.z=-1;E.trees.visible=false;E.lamps.visible=false}
 if(s.nw)E.world.visible=false;if(s.mood)mood(s.mood);
 E.world.updateMatrixWorld(true);
 extra.soft=s.soft||[];
 const pv=(v,u)=>typeof v=='function'?v(u,t,tl):v;
 for(const k in s.p||{}){const v=pv(s.p[k],u),g=P[k];if(!g)throw Error('prop '+k);g.visible=true;g.position.set(v[0],v[1],v[2]);g.rotation.set(v[4]||0,v[3]||0,v[5]||0);g.scale.setScalar(v[6]||1);if(v[7]!=null)g.scale.y*=v[7]}
 P.perch.lb.visible=!!s.lb;if(s.sf)sunface(pv(s.sf,u));if(s.gi){const st=pv(s.gi,u),e=envAt(t),me=LN[i].sp=='G'&&t<LN[i].b+.05;giant(st,me||st=='laugh'?(e>5?2:e>1?1:0):0,(t%3.1)<.12?1:0)}
 if(s.glow){const g=pv(s.glow,u);E.pt.position.set(g[0],g[1],g[2]);E.pt.color.set(g[4]||0xffc24a);E.pt.intensity=g[3]}
 if(s.val)valscr(...pv(s.val,u));
 if(s.scr)screen(...pv(s.scr,u));if(s.pan)panel(...pv(s.pan,u));
 {const m=s.eye||'on',q=eye.iris;const col=m=='red'?0xff2d2d:m=='off'?0x55606e:0x35e0ff;q.color.set(col);q.emissive.set(col);q.emissiveIntensity=m=='off'?0:.8+.3*S(t*8);eye.rotation.set(.12*S(t*1.1)+.1,.45*S(t*.8),0)}
 seats(s.seats||[],s.lift?pv(s.lift,u):0);
 (s.ducks?s.ducks(u,t,tl):[]).forEach(([x,z,ry=0,mv=1,y=0,rz=0,sz=1,cr=0],n)=>{const g=DUCKS[n],w=mv*S(t*13+n*2);g.visible=true;g.position.set(x,y+A(w)*.14,z);g.rotation.set(0,ry,w*.13+rz);g.scale.setScalar(g.k*(s.dk||1.25)*sz);if(n==0)crownOn(cr);g.f[0].position.z=.08+.2*w;g.f[1].position.z=.08-.2*w});
 const keys=Object.keys(s.a||{}),prio='mclh'.includes(s.cam[0])&&keys.includes(s.cam[1])?[s.cam[1],...keys.filter(k=>k!=s.cam[1])]:keys;
 const poses=(u,t,off)=>{LAST={};for(const k in s.a||{}){const[x,z,ry=0,pose='idle',face,o={}]=s.a[k];const R=C[k];if(!R)throw Error('actor '+k);if(!POSE[pose])throw Error('pose '+pose);const base=POSE[pose](t+(k.charCodeAt(0)%7),u);const to=o.to,m=to||o.toy!=null?((o.lin?clamp:ease)(seg(u,o.t0??0,o.t1??1))):0,X=(to?lerp(x,to[0],m):x)+off[k][0],Z=(to?lerp(z,to[1],m):z)+off[k][1],y=(o.y||0)+(o.toy!=null?(o.toy-(o.y||0))*m:0);
  const q={...base,x:X,y,z:Z,ry,face:k=='s'?(face||'7a'):(face||'normal'),s:o.s,...(o.q||{})};R.pose(q);if(R.acc)for(const n in R.acc)R.acc[n].visible=(o.acc||(k=='b'?['bread']:[])).includes(n)||(n=='hair'&&!(o.acc||['bread']).some(z=>z=='bread'||z=='helm'));LAST[k]={x:X,y,z:Z,s:R.g.scale.x,face:q.face,skin:R.skin}}};
 const key=i+':'+j;if(!FIX[key])FIX[key]=resolve(prio,(v,off)=>poses(v,t0+v*d,off),Array.from({length:16},(_,n)=>n/15),set);
 poses(u,t,FIX[key].off);string(s.str?pv(s.str,u):null);
 const sp=LN[i].sp.toLowerCase(),talking=t<LN[i].b+.05,ev=envAt(t);
 for(const k in LAST){const a=LAST[k];if(a.face=='7w'){C[k].fm.map=worryTex(a.skin);C[k].fm.needsUpdate=true;continue}const speak=k==sp&&talking&&!(sp=='t'&&s.vo)&&!s.mute;const bt=(t+k.charCodeAt(0)*.37)%(2.7+(k.charCodeAt(0)%3)*.5);const bl=bt<.11&&EYES.has(a.face);const m=speak?(ev>5?2:ev>1?1:0):0;if(m||bl){C[k].fm.map=faceTex(a.face,a.skin,m,bl?1:0);C[k].fm.needsUpdate=true}}
 const need=V?0:s.code?365:s.word?245+(s.word.split('\n').length-1)*110:s.tag?150:0;E.cam.clearViewOffset();
 if(need&&ROOM[key]===undefined){let lo=1e9;for(const v of[0,.25,.5,.75,1]){poses(v,t0+v*d,FIX[key].off);camera(s.cam,t0+v*d,d,v);for(const k in LAST){const a=LAST[k],h=proj(a.x,a.y+(TOP[k]||6.3)*a.s,a.z);if(h[2]&&h[0]>250&&h[0]<W-250)lo=Math.min(lo,h[1])}}ROOM[key]=Math.max(0,Math.min(330,need-lo));poses(u,t,FIX[key].off)}
 camera(s.cam,t,d,u);{const r=need?ROOM[key]:0;if(r){const z=1+Math.max(0,r-150)/900;E.cam.fov=2*Math.atan(Math.tan(E.cam.fov*PI/360)*z)*180/PI;E.cam.updateProjectionMatrix();E.cam.setViewOffset(W,H,0,-Math.min(r,170),W,H)}}effects(s.fx,t,d,u,tl);
 E.flush();E.gl.render(E.sc,E.cam);
 c.globalCompositeOperation='source-over';c.globalAlpha=1;c.drawImage(E.gl.domElement,0,0);
 s2.globalCompositeOperation='copy';s2.filter='brightness(.72) contrast(2.1) blur(5px)';s2.drawImage(E.gl.domElement,0,0,W/6,H/6);s2.filter='none';c.globalCompositeOperation='screen';c.globalAlpha=.26;c.drawImage(sm,0,0,W,H);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.fillStyle=vg;c.fillRect(0,0,W,H);
 if(s.tag)tags(s.tag);if(s.post)postcard(tl,u,s.post==2);if(s.code)code(s.code,tl);if(s.word)words(s.word,tl,s.wc,undefined,s.wx,s.wy);
 if(flashA>0){c.fillStyle=`rgba(255,250,235,${flashA})`;c.fillRect(0,0,W,H)}
 capt(t);if(window.CTA&&t>=CTA[0]){const q=out((t-CTA[0])*4);c.save();c.translate(W/2,1490);c.scale(q,q);box(-370,-46,740,92,46,'#e8283a','#fff',6);txt('FULL STORY ON CHANNEL',0,3,46);c.restore()}if(!V&&t>TM.total-.5){c.fillStyle=`rgba(0,0,0,${clamp((t-TM.total+.5)/.45)})`;c.fillRect(0,0,W,H)}return cv.toDataURL('image/jpeg',.93)};
window.gaps=()=>Object.entries(ROOM).filter(([,v])=>v>200);window.mids=()=>{const R=[];SH.forEach((l,i)=>l.forEach((_,j)=>{const[a,d]=at(i,j);R.push([LN[i].id,j,a+.6*d,d])}));return R};
window.report=(K=0,N=1)=>{const R=[];for(const[id,j,m,d]of mids().filter((_,q)=>q%N==K)){frame(m);const i=LN.findIndex(l=>l.id==id),f=FIX[i+':'+j];if(f.left)R.push([id,j,f.left.mover+'/'+f.left.other+' '+f.left.d.toFixed(2)]);const mv=Object.entries(f.off).filter(([,v])=>Math.hypot(...v)>1.2).map(([k,v])=>k+v.map(x=>x.toFixed(1)));if(mv.length)R.push([id,j,'moved '+mv])}return R};
window.total=TM.total;window.ok=1;
