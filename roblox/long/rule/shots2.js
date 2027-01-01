const PI=Math.PI,S=(cam,a={},o={})=>({cam,a,...o});
const W=(k,o)=>['w',k,o],M=(k,o)=>['m',k,o],Cl=(k,o)=>['c',k,o],Lo=(k,o)=>['l',k,o],X=(...v)=>['x',...v];
const at=b=>(cam,a={},o={})=>S(cam,a,{...b,...o,p:{...(b.p||{}),...(o.p||{})}});
const lerp=(a,b,u)=>a+(b-a)*u,cl=u=>Math.max(0,Math.min(1,u)),es=u=>{u=cl(u);return u*u*(3-2*u)};
const out={};let n=0;const sh=(...v)=>out['s'+n++]=v;
const yard=at({}),shop=at({set:'shop'}),und=at({set:'under'});
const bak=at({set:'shop',p:{stall:[0,0,-3.6]}});
// customer left, machine right
const ma=at({set:'shop',p:{mach:[2.9,0,-.6,-.28]}});
const win=at({set:'shop',p:{shopwin:[0,0,-4]}}),seven=(f='7s',p='idle')=>[0,-5.2,0,p,f,{y:1.95}];
const CONE={acc:['cone']};
const V0=['VALUE','0','#ff5a5a'];
const pay=(k,a,o={})=>ma(M(k,{side:.1,tx:2.35,ty:.3}),{[k]:a},{vf:{k:1.95},...o});
sh(ma(X([.5,4.4,15.5],[.5,4.2,0],[.6,4.4,13.4],[.6,4.4,0]),{t:[-2.3,1.2,.9,'reach','look']},{val:['PAY WITH','A SECRET','#ffd83c'],vf:{k:1.6}}),
 ma(X([2,6,9],[2.8,5.6,-.6],[2.2,6,8],[2.8,5.8,-.6]),{},{val:['TELL ME','SHHH...','#35e0ff'],k:.6,vf:{k:1.45}}));
sh(bak(M('b',{side:.15,d:1.1}),{b:[0,-1.2,0,'offer','smile']},{p:{loaf:[0,4.2,.9,0,0,0,.8],stall:[0,0,-5]},word:'1 SMALL SECRET',vf:{k:1.9,py:5}}));
sh(pay('w',[-2.3,1.2,.7,'reach','scared'],{val:['SMALL SECRET','SOLD','#5dff8a']}),
 yard(Cl('w',{side:.15}),{w:[0,1,0,'cower','scared']},{k:.8,word:'A WIG?!',vf:{k:1.65}}));
sh(bak(M('b',{side:-.2,d:1.1}),{b:[-1.7,-.6,.5,'offer','happyclosed'],w:[2.5,.4,-.6,'cheer','happyclosed']},{p:{stall:[0,0,-5.4],loaf:[-.4,4.2,1.3,.4,0,0,.8]},vf:{k:1.9,px:4}}));
sh(shop(X([.4,4,15],[0,3.6,0],[-.1,3.8,13],[0,3.6,0]),{p:[-3,-.4,.5,'idle','look']},{p:{bike:[1.9,.1,.4,-.25,0,0,1.15]},word:'1 BIG SECRET',vf:{k:1.75}}));
sh(pay('p',[-2.3,1.2,.7,'idle','scared'],{val:['BIG SECRET','SOLD','#5dff8a']}),
 yard(W([0,0,0],{d:15,h:5,ty:3.6}),{l:[-2.1,0,.15,'idle','shock'],y:[2.1,0,-.15,'idle','shock',CONE]},{k:.9,word:'MISS PLUM?!',vf:{k:1.6}}));
sh(pay('w',[-2.3,1.2,.7,'reach','smile'],{val:V0}),yard(M('w',{side:.1}),{w:[0,1.4,0,'sad','sad'],y:[-3.2,-1.8,.3,'point','smile2',CONE],l:[3.2,-1.8,-.3,'point','smile2']},{word:'WE KNOW.',k:1,vf:{k:1.8}}));
sh(shop(X([-3,5,17],[0,4.4,0],[2,5,15],[0,4.6,0]),{m:[1.6,1.6,0,'pointup','smile']},{p:{safe:[-2.9,0,-1.6,.15]},vf:{k:1.5}}),
 shop(X([-1.2,6.4,14.5],[0,7,1],[-.9,6.4,13],[0,7.1,1]),{m:[0,1,.1,'proud','happyclosed']},{word:'???',wc:'#ffd83c',vf:{k:1.42}}));
sh(yard(M('t',{side:.2}),{t:[0,1,0,'sad','sad']},{k:.7,vf:{k:1.7}}),yard(M('s',{side:-.15}),{s:[1.5,1.5,-.1,'idle','7a'],t:[-1.6,.9,.2,'idle','flat']},{vf:{k:1.75,px:-5}}));
sh(yard(X([.4,4.4,13],[0,3.8,0],[.2,4.3,11],[0,4,0]),{s:[0,2.4,0,'up','7o'],t:[-3,0,.3,'idle','shock'],l:[3,-.6,-.3,'cheer','happyclosed']},{vf:{k:1.7}}));
sh(ma(X([2.1,6,9],[2.8,5.4,-.6],[2.2,6,8.4],[2.8,5.6,-.6]),{},{val:V0,vf:{k:1.45}}));
sh(yard(Cl('t',{side:-.15}),{t:[0,1,0,'idle','flat']},{vf:{k:1.6}}));
// taken
sh(win(X([0,5,20],[0,5.6,-4],[0,4.8,17],[0,5.4,-4]),{s:seven('7s'),m:[-3.6,1.2,.5,'idle','smile']},{mood:'dusk',vf:{k:1.5}}),
 win(X([.5,5,6],[0,4.9,-5],[.3,5,3.6],[0,5,-5]),{s:seven('7w','offer')},{mood:'dusk',k:.8,vf:{k:1.45}}));
sh(win(M('m',{side:-.1,tx:1.5}),{m:[-1.9,2,.35,'point','mad'],t:[3.2,2.6,-.9,'idle','scared']},{mood:'dusk',vf:{k:1.95}}));
const dm=(k,a,o={})=>pay(k,a,{mood:'dusk',...o});
sh(dm('t',[-2.3,1.2,.7,'reach','scared'],{val:['SECRET','COOKIE?','#ffd83c']}));
sh(ma(X([1.7,6,9],[2.8,5.5,-.6],[2,6,8.4],[2.8,5.7,-.6]),{},{val:V0,mood:'dusk',vf:{k:1.45}}));
sh(yard(M('t',{side:-.1}),{t:[0,-.8,0,'tremble','scared']},{mood:'dusk',ducks:(u,t)=>[[-2.3,2.4,PI-.4,.3],[2.3,2.4,PI+.4,.3]],vf:{k:1.75}}));
sh(ma(X([2.8,6,8],[2.8,5.6,-.6],[2.5,6,7.8],[2.8,5.8,-.6]),{},{val:V0,mood:'dusk',vf:{k:1.45}}));
sh(win(X([.8,4.8,5.6],[0,5.1,-5],[.4,4.8,4.2],[0,5.1,-5]),{s:seven('7s')},{mood:'dusk',word:'1 MINUTE LEFT',wc:'#ff5a5a',vf:{k:1.5}}),
 dm('t',[-2.3,1.2,.5,'sad','sad'],{val:['LAST TRY','00:42','#ff5a5a'],k:1}));
// party
const chairs={chairp:[-5,0,1.2,PI/2-.2],chairq:[5,0,1.2,-PI/2+.2],chairr:[-4.9,0,-2,PI/2+.2],chairs:[4.9,0,-2,-PI/2-.2]};
const party=at({p:{ptable:[0,0,0],banner:[0,9.2,-4],bal1:[-4.2,9.6,-2.4],bal2:[4.3,9.9,-2.4],bal3:[-3.2,12.3,-3],...chairs}});
const PT={acc:['cone']};
sh(party(X([0,6.2,19],[0,5.6,-1],[0,5.8,16.5],[0,5.6,-1]),{t:[1.3,-2.9,0,'cheer','happyclosed',{s:.9}]},{vf:{k:1.55}}));
sh(party(X([2,8,13],[0,2.6,0],[4,12,18],[0,2.6,-.6]),{t:[1.3,-2.9,0,'sad','sad',{s:.9}]},{mood:'dusk',vf:{k:1.55}}));
// build
sh(at({set:'under'})(X([.4,4.8,13],[0,3.6,-3],[.2,4.4,9.5],[0,3.9,-3]),{t:[-2.1,-2.6,.9,'reach','normal',{s:.9}],s:[1.5,-3.2,-.1,'idle','7c']},{p:{box7:[5,0,-6.4]},fx:[['spark',[.6,3.4,-2],1.6]],k:.9,vf:{k:1.55}}),
 at({set:'under'})(Cl('s',{side:-.1}),{s:[0,-3,0,'idle','7o']},{fx:[['flash']],word:'HELLO, TOBI!',wc:'#8fd0ff',vf:{k:1.65}}));
sh(ma(X([2.3,5.6,10.4],[2.8,5.3,-.6],[2.4,5.8,8.6],[2.9,5.7,-.6]),{},{val:u=>u<.38?['VALUE','...','#ffd83c']:['VALUE','PRICELESS','#5dff8a'],mood:'dusk',fx:[['confetti',[2,0,-6],18]],vf:{k:1.5}}));
sh(yard(M('s',{side:.1}),{t:[-1.7,1.2,.6,'idle','sad'],s:[1.5,1.2,-.6,'idle','7a']},{mood:'dusk',vf:{k:1.75,px:-5}}),
 yard(Cl('t',{side:.3}),{t:[0,1,.35,'idle','look']},{mood:'dusk',k:.8,vf:{k:1.6}}));
sh(yard(Cl('s',{side:-.3}),{s:[0,1,-.25,'idle','7a']},{mood:'dusk',vf:{k:1.55}}));
sh(yard(M('d',{side:.15}),{d:[0,1,0,'sad','sad']},{mood:'dusk',vf:{k:1.65}}));
sh(yard(Cl('l',{side:-.15}),{l:[0,1,0,'nod','sad']},{mood:'dusk',vf:{k:1.65}}));
// everybody
sh(yard(M('w',{side:0,tx:2}),{w:[-2,1,.8,'talk','scared'],p:[2.1,1,-.8,'idle','happyclosed']},{word:'I SNORE!',mute:1,k:.55,vf:{k:1.75}}),
 yard(M('b',{side:0,tx:2}),{b:[-2,1,.8,'idle','happyclosed'],d:[2.1,1,-.8,'talk','smile']},{word:'ME TOO!',mute:1,k:.55,vf:{k:1.75}}),
 ma(X([1,5.4,12.5],[2.6,5,-.6],[1.5,5.6,10],[2.8,5.3,-.6]),{},{val:u=>['VALUE',u<.3?'90':u<.5?'12':u<.7?'1':'0','#ff5a5a'],fx:[['steam',[2.9,8.9,-1.6]]],k:.9,vf:{k:1.5}}),
 bak(M('b',{side:.1,d:1.15}),{b:[0,-1.2,0,'cheer','happyclosed']},{p:{stall:[0,0,-5]},fx:[['rain',[0,0,-12],40]],word:'FREE BREAD!',wc:'#5dff8a',k:1,vf:{k:1.9,py:4}}));
sh(yard(M('m',{side:-.1,d:1.05}),{m:[0,1,0,'think','look']},{vf:{k:1.65}}));
sh(yard(X([.9,6.4,14.5],[0,7,1],[.5,6.4,13],[0,7.1,1]),{m:[0,1,0,'shrug','scared']},{word:'TWO?!',k:1.3,vf:{k:1.42}}),
 yard(W([0,0,0],{d:15,h:5,ty:3.7}),{s:[2,1,-.1,'cheer','7o'],t:[-2,1,.15,'cheer','happyclosed']},{fx:[['confetti',[0,0,-8],18]],word:'HA HA HA!',vf:{k:1.6}}));
export default out;
