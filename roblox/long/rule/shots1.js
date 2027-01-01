const PI=Math.PI,S=(cam,a={},o={})=>({cam,a,...o});
const W=(k,o)=>['w',k,o],M=(k,o)=>['m',k,o],Cl=(k,o)=>['c',k,o],Lo=(k,o)=>['l',k,o],X=(...v)=>['x',...v];
const at=b=>(cam,a={},o={})=>S(cam,a,{...b,...o,p:{...(b.p||{}),...(o.p||{})}});
const lerp=(a,b,u)=>a+(b-a)*u,cl=u=>Math.max(0,Math.min(1,u)),es=u=>{u=cl(u);return u*u*(3-2*u)};
const out={};let n=0;const sh=(...v)=>out['d'+n++]=v;
const yard=at({}),shop=at({set:'shop'}),mead=at({set:'meadow'});
const hall=at({set:'shop',p:{thall:[0,0,-4],pile:[0,10.8,-8]}});
const CONE={acc:['cone']};
const big=(x,z,ry=0,y=0,mv=.25,s=2.4)=>(u,t)=>[[x,z,ry+.05*Math.sin(t*2),mv,y+.12*Math.abs(Math.sin(t*9)),0,s,1]];
// d0 throne
sh(yard(X([0,3.6,14],[0,4.3,0],[0,3.2,11],[0,4.6,0]),{b:[-3.9,-.6,.5,'nod','closed'],w:[3.9,-.6,-.5,'nod','closed']},{p:{tchair:[0,0,-.6,0,0,0,1.5]},ducks:big(0,0,0,2.6),vf:{k:1.75}}),
 yard(X([2.6,6.2,10],[0,5.6,.4],[1.8,6,8],[0,5.8,.4]),{},{p:{tchair:[0,0,-.6,0,0,0,1.5]},ducks:big(0,0,.25,2.6),k:.7,vf:{k:1.5}}));
// d1
sh(yard(M('b',{side:.2,tx:1.5}),{b:[-1.5,.6,.5,'cheer','happyclosed']},{ducks:big(3.2,1,-.5,0,.25,2.2),word:'1 QUACK = YES',vf:{k:1.75}}),
 yard(X([.4,5,17],[.7,6.4,.8],[.3,5,15.4],[.7,6.6,.8]),{m:[-1.6,.4,.5,'idle','shock']},{ducks:big(3.2,1.4,-.6,0,.25,2.2),word:'2 QUACKS = FIRED',wc:'#ff5a5a',k:1.15,vf:{k:1.55}}));
sh(yard(Cl('m',{side:.15}),{m:[0,1,0,'shrug','mad']},{vf:{k:1.55}}));
// d3
const top=x=>[[x-2.6,-1,PI/2,.5,5.2,0,1],[x-.2,-1,PI/2,.5,5.2,0,1],[x+1.9,-1,PI/2,.5,5.2,0,1]];
sh(yard(X([0,4.8,18],[0,4.2,0],[0,4.6,16.5],[0,4.2,0]),{d:[3.5,2,0,'salute','smile']},{p:{limo:u=>[lerp(-9,-2,es(u*1.6)),.05,-1]},ducks:u=>top(lerp(-9,-2,es(u*1.6))),vf:{k:1.75}}),
 shop(M('b',{side:.15,tx:.6,d:1.15}),{b:[-1.6,1.4,.2,'proud','smile']},{p:{pile:[2.4,0,-4.6]},word:'900 A DAY',vf:{k:1.75,py:4}}));
// d4 roof
sh(hall(X([2,4,19],[0,5,-5],[5,15,15],[0,12,-8]),{},{vf:{k:1.55}}));
// d5
sh(yard(M('p',{side:-.1,tx:1.7}),{p:[-1.6,.8,.6,'read','shock']},{p:{book:[-1,3.1,2.4,.6,.6,0,.6]},ducks:big(3.4,.8,-.5,0,.25,2.2),word:'GENIUS!',vf:{k:1.85}}),
 yard(M('s',{side:.15}),{s:[1.5,1.4,-.15,'up','7o'],t:[-1.7,1,.15,'idle','smile']},{vf:{k:1.8,px:-5}}));
sh(yard(M('t',{side:.25,tx:1.8}),{t:[-1.9,.6,.9,'idle','look',{q:{hx:.2}}]},{ducks:big(3.1,1,-.8,0,.2,2),vf:{k:1.6}}));
sh(yard(Cl('s',{side:.2}),{s:[0,1,.1,'idle','7a']},{word:'BREAD',k:1,vf:{k:1.7}}),yard(X([.8,3.4,14],[0,4.3,1],[.4,3.3,11.5],[0,4.3,1]),{},{ducks:(u,t)=>[[0,1,.1,.2,.1*Math.abs(Math.sin(t*12)),0,1.9,1],[-3,-1.6,.2,.6],[3,-1.6,-.2,.6]],word:'BREAD BREAD BREAD',vf:{k:1.5}}));
sh(yard(W([0,0,0],{d:16,h:5,ty:3.6}),{t:[0,2.4,0,'sad','flat'],b:[-3.2,-1.6,.3,'cheer','happyclosed'],l:[3.1,-1.6,-.3,'cheer','happyclosed']},{vf:{k:1.65}}));
// d9
sh(hall(X([0,5,21],[0,6.6,-4],[0,4.4,17],[0,6.2,-4]),{},{ducks:big(0,2.4,0,0,.5,2.6),vf:{k:1.5}}),
 hall(X([-1.6,3.6,18],[0,7,2.4],[-1,3.4,16.5],[0,7.1,2.4]),{},{ducks:big(0,2.4,-.1,0,.7,2.3),word:'QUACK QUACK QUACK',vf:{k:1.5}}));
sh(yard(M('m',{side:-.2}),{m:[0,1,.1,'cheer','happyclosed']},{fx:[['confetti',[0,0,0],12]],vf:{k:1.65}}));
sh(shop(M('b',{side:.15,tx:1.6}),{b:[-1.7,1,.6,'offer','smile']},{p:{hat:(u,t)=>[3.1,6.9+.15*Math.sin(t*6),1.4,-.3,0,0,1.2]},ducks:big(3.1,1,-.5,0,.2,2.2),vf:{k:1.85}}));
sh(yard(M('t',{side:.25}),{t:[-1.5,1,.7,'idle','look'],s:[1.7,1.2,-.5,'think','7a']},{vf:{k:1.75,px:6}}));
sh(yard(Cl('s',{side:-.12,d:.95}),{s:[0,1,0,'idle','7w']},{word:'RUN',wc:'#ff5a5a',fx:[['flash']],vf:{k:1.55}}));
sh(hall(Cl('t',{side:.25}),{t:[3.2,4,-.5,'idle','shock']},{vf:{k:1.6}}));
// d15 crack
const wob=(u,t)=>[0,10.8+.06*Math.sin(t*50),-8,0,0,.05*Math.sin(t*21)];
sh(hall(X([0,8,15],[0,11.4,-5],[0,7.6,12.6],[0,11.8,-6]),{},{p:{pile:wob},fx:[['drip',[0,10.2,.7],12]],word:'CRACK',wc:'#ff5a5a',vf:{k:1.45}}));
sh(hall(Lo('t',{side:.15}),{t:[0,4,0,'cheer','shock']},{p:{pile:wob},vf:{k:1.6}}));
// d17
sh(yard(W([0,0,0],{d:16,h:4.6,ty:3.6}),{m:[0,.8,0,'idle','flat'],b:[-3.5,-1,.15,'idle','flat'],l:[3.5,-1,-.15,'idle','flat']},{word:'...',vf:{k:1.8}}),yard(M('t',{side:-.2}),{t:[0,1,0,'cry','scared']},{k:.7,vf:{k:1.6}}));
sh(yard(X([1,4.4,15],[0,3.9,1],[.4,4,11.5],[0,3.8,1]),{},{ducks:(u,t)=>[[0,1.6,0,.3,0,0,2.2,1],[-3.2,-1,.15,.5],[3.2,-1,-.15,.5]],vf:{k:1.5}}));
// d19 grab + run
const loafT=(x,z)=>[x,7.3,z,PI/2,0,0,1];
sh(shop(M('t',{side:.15}),{t:[0,1,0,'cheer','mad']},{p:{loaf:(u,t)=>[0,7.3+.15*Math.sin(t*9),1.1]},word:'BREAD!',k:.9,vf:{k:1.75,py:5}}),
 yard((R=>['x',[3,5.4,15],[0,3.6,-3],[2.2,5.4,27],[0,3.6,9]])(),{t:[0,-5,0,'run','mad',{to:[0,9],lin:1,q:{la:-2.9,ra:-2.9}}]},{p:{loaf:u=>[0,7.0,lerp(-5,9,u)+1.3]},ducks:u=>[[0,lerp(-13.5,-1,u),0,1,0,0,1.9,1]],k:1.1,vf:{k:1.5}}));
sh(yard(['x',[3.4,7,10],[0,2,-4],[2.8,7,20],[0,2,6]],{},{ducks:u=>[[0,lerp(-3,8,u),0,1,0,0,1.8,1],...[...Array(8)].map((_,i)=>[(i%2?1.9:-1.9)*(1+.15*(i>>1)),lerp(-6.5,4.5,u)-(i>>1)*3.1,0,1,0,0,1.1])],vf:{k:1.55}}),
 yard(['x',[3.6,8.4,15],[0,2.8,-5],[3,8.4,26],[0,2.8,6]],{d:[-1.9,-5,0,'run','smile',{to:[-1.9,6],lin:1}],l:[1.9,-7.4,0,'run','smile',{to:[1.9,3.6],lin:1}],b:[-2.1,-11.4,0,'run','smile',{to:[-2.1,-.4],lin:1}],m:[2.1,-14.2,0,'run','shock',{to:[2.1,-3.2],lin:1}],w:[-2.1,-18.4,0,'run','smile',{to:[-2.1,-7.4],lin:1}]},{ducks:u=>[...Array(4)].map((_,i)=>[(i%2?1.9:-1.9),lerp(1.5,12.5,u)-(i>>1)*3,0,1,0,0,1.2]),k:1.3,vf:{k:1.6}}));
// d21 collapse
const fall=u=>es((u-.28)*3.4);
sh(hall(X([2,6,24],[0,7.5,-5],[0,5.4,20],[0,5,-4]),{},{p:{thall:(u,t)=>[0,0,-4,0,0,u<.28?.008*Math.sin(t*50):0,1,lerp(1,.1,fall(u))],pile:(u,t)=>[0,lerp(10.8,.6,fall(u)),-7,0,0,.05*Math.sin(t*24)*(u<.5?1:0),lerp(1,.8,fall(u))]},fx:[['dust',[0,.5,-2],9,{t:1.15}],['loaves',[0,7,-5],110,{t:1.15}]],vf:{k:1.5}}),
 shop(X([3,5,17],[0,2.4,0],[1,4.4,14],[0,2.4,0]),{},{p:{rubble:[0,0,-4],pile:[0,.4,-8,0,0,0,.9]},fx:[['rain',[0,0,1],46],['dust',[0,.3,-1],4]],k:.55,vf:{k:1.5}}));
// d22
sh(yard(W([0,0,0],{d:17,h:4.6,ty:3.9}),{t:[-3.6,1.4,.5,'proud','happyclosed'],l:[3.6,1.4,-.5,'clap','happyclosed']},{p:{crate:[0,0,-.2]},ducks:big(0,-.1,0,2,.4,2.3),fx:[['confetti',[0,0,-9],18]],word:'HERO!',vf:{k:1.7}}));
sh(yard(M('s',{side:.15,tx:2}),{s:[-1.7,1,.7,'idle','7a']},{ducks:big(3.1,1.2,-.7,0,.25,2),vf:{k:1.85}}));
sh(yard(Cl('s',{side:-.15}),{s:[0,1,0,'no','7s']},{vf:{k:1.6}}));
sh(yard(X([.5,4.2,15],[0,4.4,1],[.2,4,11.5],[0,4.3,1]),{},{p:{bun:[0,.55,5,0,0,0,.75]},ducks:(u,t)=>[[0,.6,0,.2,.15*Math.abs(Math.sin(t*9)),0,2.1,1]],word:'BUN',wc:'#ffc98a',fx:[['flash']],vf:{k:1.5}}));
sh(yard(Cl('t',{side:.12,d:.95}),{t:[0,1,0,'idle','flat']},{word:'BUN?!',vf:{k:1.6}}));
sh(yard(X([-.4,3.8,17],[0,4.6,0],[-.2,3.6,15.2],[0,4.8,0]),{t:[-4,1,.4,'salute','smile'],s:[3.9,1,-.4,'salute','7o']},{p:{tchair:[0,0,-.8,0,0,0,1.5]},ducks:big(0,-.2,0,2.6),vf:{k:1.75}}),
 yard(M('t',{side:-.1,tx:1.6}),{t:[-1.1,1,0,'shrug','smile'],m:[4.7,-1.4,-.4,'idle','mad']},{k:.9,vf:{k:1.9}}));
sh(yard(Cl('m',{side:-.12}),{m:[0,1,0,'point','mad']},{k:1,vf:{k:1.6}}),
 yard(X([.9,4.2,14.5],[0,4.6,1],[.5,4,11],[0,4.4,1]),{},{ducks:(u,t)=>[[0,1,0,.2,.35*Math.abs(Math.sin(u*PI*2)),0,2.1,1]],word:'QUACK QUACK.',wc:'#ff5a5a',k:1.15,vf:{k:1.5}}));
export default out;
