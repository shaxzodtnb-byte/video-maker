// "Jokes are illegal" : one entry per script line
import {PI,W,M,Cl,Lo,X,at,lerp,cl,es,sin} from './h3.js';
const out={};let n=0;const sh=(...v)=>out['j'+n++]=v;
const yd=at({}),nt=at({mood:'night'}),sc=at({set:'school'});
const GP={gianth:[0,0,0],gtown:[0,0,0]},gi=at({nw:1,p:GP}),gn=at({nw:1,p:GP,mood:'night'});
// whole head with the town on it / face only
const far=(z=46,z2=42)=>X([3,14,z],[0,9.8,0],[-2,13,z2],[0,9.6,0]),near=(z=31,z2=27)=>X([2,9,z],[0,7.3,0],[-1,9,z2],[0,7.2,0]);
const shake=(a=.25,f=31)=>(u,t)=>[a*sin(t*f),a*.7*sin(t*f*1.3),0];
const quake=(a=.25)=>({p:{gianth:shake(a),gtown:shake(a)}});
const NO={sign:[3,0,-1.6,-.15]};
sh(yd(X([.6,5.6,18.5],[.2,4.7,0],[.2,5.4,17],[.3,4.7,0]),{t:[-1.6,1.2,.25,'shrug','sad']},{p:{sign:[2.6,0,-1.6,-.12]},vf:{k:1.5}}));
sh(gi(far(),{},{gi:'sleep',fx:[['zzz',[8,20,6]]],k:1.3,vf:{k:1.5}}),gi(near(34,28),{},{gi:'sleep',k:.9,vf:{k:1.5}}));
sh(yd(X([0,5.4,18.5],[0,4.6,0],[0,5.4,17],[0,4.6,0]),{t:[-2.8,1,.15,'idle','flat'],l:[0,1.6,0,'idle','flat'],w:[2.8,1,-.15,'idle','flat']},{k:1,vf:{k:1.5}}),
 yd(X([-.6,5.2,16.5],[0,4.5,0],[.4,5,15],[0,4.5,0]),{d:[2.3,1.2,-.5,'point','mad'],w:[-2.4,1.2,.4,'cheer','scared']},{k:1.1,vf:{k:1.55}}));
const ban=(x,y,z,s=1.1)=>({banana:(u,t)=>[x+.05*sin(t*7),y+.1*sin(t*5),z,.3,0,.2,s]});
sh(yd(X([0,5.2,17],[0,4.7,0],[.2,5,16.2],[0,4.7,0]),{d:[2.6,.8,-.4,'proud','mad'],b:[-2.9,1.2,.5,'hold','scared',{acc:['none']}]},{p:ban(-.55,4.25,2.45),vf:{k:1.5}}));
sh(yd(M('b',{side:.1}),{b:[0,1,0,'hold','scared',{acc:['none']}]},{p:ban(1.5,4.2,2.95),vf:{k:1.7}}));
sh(yd(X([.5,5.2,17],[0,4.9,0],[0,5,15],[0,4.9,0]),{b:[0,-2.2,0,'sad','sad',{acc:['none']}]},{p:{bars:[0,0,0]},mood:'dusk',word:'5 YEARS',vf:{k:1.5}}));
sh(sc(X([0,6.4,17],[0,4.9,-3],[0,6.2,15.5],[0,5,-3]),{p:[4.7,-4,-.3,'idle','flat'],t:[-2.6,2.4,PI-.3,'chair','flat']},{p:{boreb:[0,0,0]},vf:{k:1.5}}));
sh(sc(M('p',{side:0}),{p:[0,-4,0,'proud','flat']},{p:{borbig:[0,0,0]},vf:{k:1.75}}));
sh(sc(Cl('l',{side:0,orb:.04,d:1.3}),{l:[0,1,0,'idle','flat']},{p:{borbig:[0,0,0]},vf:{k:1.55}}));
sh(yd(M('s',{side:.15}),{s:[0,1,0,'think','7c']},{k:1,word:'1 JOKE',vf:{k:1.65}}),yd(X([0,5,17],[0,4.5,0],[0,5,15],[0,4.5,0]),{s:[0,1.6,0,'tremble','7w'],d:[-2.9,-.6,.4,'proud','mad'],p:[2.9,-.6,-.4,'no','mad']},{k:1,vf:{k:1.55}}));
sh(yd(X([0,5.2,15.5],[0,4.5,0],[.2,5,14],[0,4.5,0]),{s:[1.8,1.4,-.35,'tremble','7w'],t:[-1.9,1.2,.5,'idle','look']},{vf:{k:1.5}}));
// night
sh(gn(far(44,40),{},{gi:'sleep',...quake(.28),k:1,vf:{k:1.5}}),nt(X([0,5,17.5],[0,4.5,0],[.3,5,15.5],[0,4.5,0],45,.22),{t:[-1.7,1.2,.1,'tremble','scared'],l:[1.7,1.2,-.1,'cower','scared']},{k:.9,vf:{k:1.5}}));
sh(nt(X([1,4.4,20],[0,4,0],[.5,4.4,18],[0,4,0],45,.14),{},{p:{statue:(u,t)=>[.12*sin(t*33),0,0],sthead:u=>{const q=cl((u-.3)/.45);return[2.9*q,6.95-6.1*q*q,1.6*q+.2,-.9*q,0,-1.9*q]}},vf:{k:1.5}}));
sh(nt(M('m',{side:.12}),{m:[0,1,0,'cheer','mad']},{vf:{k:1.85}}));
sh(nt(X([0,5.6,19],[0,4.4,0],[0,5.6,17],[0,4.4,0]),{d:[-3.2,-.6,.1,'shrug','scared'],b:[3.2,-.6,-.1,'no','scared',{acc:['none']}],t:[0,1.5,0,'no','scared']},{vf:{k:1.55}}));
sh(nt(X([-1,5,16],[.4,2.1,0],[0,4.4,13],[.4,1.9,0]),{s:[-.9,1,.7,'listen','7a'],t:[2.9,-1,-.4,'idle','look']},{vf:{k:1.5}}));
sh(nt(Cl('s',{side:-.15,d:1.05}),{s:[0,1,0,'sad','7w']},{k:1,vf:{k:1.55}}),gn(near(33,28),{},{gi:'cry',fx:[['gtear']],k:1.1,vf:{k:1.5}}));
sh(gn(far(40,46),{},{gi:'cry',fx:[['gtear']],k:1.2,word:'100 YEARS',wy:1570,vf:{k:1.5}}),nt(X([0,7,20],[0,4.3,0],[0,7,18.5],[0,4.3,0]),{t:[-1.6,1.6,.1,'idle','sad'],l:[1.6,1.6,-.1,'idle','sad'],m:[-4,-2,.1,'idle','sad'],w:[4.5,-1.2,-.1,'idle','sad']},{k:1,vf:{k:1.55}}));
sh(nt(X([1,4.6,15],[.3,1.9,0],[.4,4.4,13],[.3,1.8,0]),{s:[-.6,.8,.9,'knock','7s']},{vf:{k:1.5}}));
sh(nt(X([1,4.4,13],[.3,2.3,0],[.6,4.2,11.5],[.3,2.3,0]),{s:[-.6,.8,.75,'knock','7o']},{word:'KNOCK KNOCK!',wc:'#8fd0ff',vf:{k:1.55}}));
sh(nt(X([-1,6.5,22],[0,4.4,0],[1,6.5,21],[0,4.4,0]),{m:[0,-1.4,0,'cower','shock'],t:[-1.9,1.5,0,'cower','shock'],l:[1.9,1.5,0,'cower','shock'],d:[-4.4,-1,.1,'cower','shock'],p:[4.4,-1,-.1,'cower','shock']},{vf:{k:1.55}}));
sh(gn(near(34,29),{},{gi:'open',vf:{k:1.5}}));
sh(nt(M('m',{side:.1}),{m:[0,1,0,'cower','scared']},{vf:{k:1.8}}));
sh(nt(M('s',{side:0,d:.95}),{s:[0,1,0,'cheer','7o']},{word:'BOO!',wc:'#8fd0ff',vf:{k:1.75}}));
sh(gn(near(30,26),{},{gi:'open',fx:[['gtear']],vf:{k:1.5}}));
sh(nt(M('s',{side:.1,d:1}),{s:[0,1,0,'talk','7c']},{vf:{k:1.65}}));
sh(nt(X([0,5.6,20],[0,4.4,0],[0,5.6,16.5],[0,4.4,0]),{t:[-1.6,1.5,0,'idle','scared'],s:[1.5,1.5,0,'idle','7w'],m:[0,-1.4,0,'idle','scared'],d:[-3.9,-.9,0,'idle','scared'],p:[3.9,-.9,0,'idle','scared']},{word:'...',vf:{k:1.55}}));
sh(gn(near(36,30),{},{gi:u=>u<.34?'open':'laugh',k:1.2,vf:{k:1.5}}),gn(far(46,43),{},{gi:'laugh',...quake(.35),k:.9,vf:{k:1.5}}));
const BN=(o)=>({t:[-1.9,1.6,.1,'bounce','happyclosed'],s:[1.8,1.6,-.1,'bounce','7o'],m:[0,-1.5,0,'bounce','shock'],l:[-3.8,-.9,.1,'bounce','happyclosed'],d:[3.8,-.9,-.1,'bounce','smile']});
sh(nt(X([0,5.4,22],[0,5,0],[0,5.4,20.5],[0,5,0]),BN(),{k:1.1,word:'BOING!',vf:{k:1.6}}),
 gi(far(46,42),{},{gi:'laugh',p:{gianth:(u,t)=>[0,.35*sin(t*8),0],gtown:(u,t)=>[0,.35*sin(t*8)+.25*Math.abs(sin(t*8)),0]},k:1,vf:{k:1.5}}),gi(near(30,27),{},{gi:'sleep',k:.8,vf:{k:1.5}}));
sh(yd(X([0,6,19.5],[0,4.5,0],[0,6,18],[0,4.5,0]),{d:[-2.8,1.4,.2,'hold','happyclosed'],b:[2.9,1.4,-.2,'cheer','happyclosed',{acc:['none']}],p:[0,-1.5,0,'cheer','happyclosed']},{p:ban(-1.05,4.2,3.15),fx:[['confetti',[0,0,-5],18]],k:1,vf:{k:1.55}}),
 gi(far(46,42),{},{gi:'laugh',fx:[['confetti',[0,18,8],34]],k:1,vf:{k:1.5}}));
const rm=at({mood:'night',p:{bwall:[0,0,0],bed:[0,0,0],blank:[0,0,0]},glow:[3,14,10,90,0xa9c0ff]}),TB=(f,p='idle',q)=>({t:[0,0,0,p,f,{y:2,q}]});
sh(rm(X([0,8.2,20],[0,7.2,0],[0,8,17],[0,7.2,0]),TB('closed'),{word:'3:00 AM',vf:{k:1.5}}));
const rs=(a)=>({p:{bed:(u,t)=>[a*sin(t*33),a*.5*sin(t*41),0],blank:(u,t)=>[a*sin(t*33),a*.5*sin(t*41),0]}});
sh(rm(X([0,8,15],[0,7.2,0],[0,8,13],[0,7.2,0]),TB('shock'),{...rs(.12),word:'KNOCK KNOCK',wc:'#b6f59a',vf:{k:1.5}}));
sh(rm(X([0,7.8,12],[0,7.1,0],[0,7.8,10],[0,7.2,0]),TB('mad'),{vf:{k:1.5}}));
sh(gn(near(32,27),{},{gi:'glad',vf:{k:1.5}}));
sh(rm(X([0,7.8,11],[0,7.1,0],[0,7.8,9],[0,7.2,0]),TB('flat'),{vf:{k:1.5}}));
sh(gn(near(30,26),{},{gi:u=>u<.45?'glad':'laugh',k:1.1,vf:{k:1.5}}),rm(X([0,8,15],[0,7.2,0],[0,8,12.5],[0,7.3,0]),TB('flat'),{...rs(.16),k:.9,vf:{k:1.5}}));
export default out;
