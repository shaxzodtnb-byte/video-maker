// one array per script line; several shots share the line's time (k = weight)
const PI=Math.PI,S=(cam,a={},o={})=>({cam,a,...o});
const W=(k,o)=>['w',k,o],M=(k,o)=>['m',k,o],Cl=(k,o)=>['c',k,o],Lo=(k,o)=>['l',k,o],Hi=(k,o)=>['h',k,o],X=(...v)=>['x',...v];
const at=(base)=>(cam,a={},o={})=>S(cam,a,{...base,...o,p:{...(base.p||{}),...(o.p||{})}});
const out={};const sec=(n,list)=>list.forEach((v,i)=>out[n+i]=Array.isArray(v)?v:[v]);
const lerp=(a,b,u)=>a+(b-a)*u,cl=u=>Math.max(0,Math.min(1,u)),es=u=>{u=cl(u);return u*u*(3-2*u)};
const yard=at({}),shop=at({set:'shop',p:{stall:[0,0,-3.4]}}),shp=at({set:'shop'}),school=at({set:'school'}),stage=at({p:{stage:[0,0,-6],tchair:[0,.9,-6]}});
const hall=at({set:'shop',p:{hall:[0,0,-4.5]}}),night=at({mood:'night'}),tree=at({mood:'night',p:{ptree:[0,0,-2]}}),und=at({set:'under'}),mead=at({set:'meadow'});
const house=at({set:'shop',p:{house:[0,0,-3]}});
const SE=[];for(const x of[9.5,13.5,17.5])for(const z of[-12,-7,-2,3]){SE.push([-x,0,z,.6]);if(!(x==9.5&&z>-4))SE.push([x,0,z,-.6])}SE.push([-21.5,0,-9,.7],[21.5,0,-9,-.7],[-21.5,0,-4,.7],[21.5,0,-4,-.7],[-21.5,0,1,.7],[21.5,0,1,-.7]);
const F0=at({set:'fact',p:{tower:[0,0,-11]},seats:SE,pan:['TOWER','OFF','#8b93a1'],eye:'off'});
const fq={pan:['SECURITY','2 + 2 = ?','#ffd83c'],eye:'on'};
const seatN={seat:[5.6,0,-2.6,-.35]};const nova=(p='chair',f='sad',o={})=>[5.6,-2.6,-.35,p,f,{acc:['helm'],...o}];
const flock=(cx,cz,ry,sp=2.3)=>(u,t)=>[...Array(9)].map((_,i)=>[cx+((i%3)-1)*sp,cz+((i/3|0)-1)*3.3,ry+.12*Math.sin(t*2+i)]);
const line=(x0,x1,z,ry,g=3.3)=>(u,t)=>[...Array(9)].map((_,i)=>[lerp(x0,x1,u)-Math.sin(ry)*i*g,z-Math.cos(ry)*i*g+.25*Math.sin(i*3),ry]);
const cheerers=(p,f,o={})=>({b:[-8.4,1,.2,p,f,o.b],p:[-4.2,0,.1,p,f],y:[0,-.4,0,p,f,{acc:['cone']}],w:[4.2,0,-.1,p,f],z:[8.4,1,-.2,p,f,{acc:['cone']}]});
const LP={acc:['pot']};
// ================= 0:00 cold open
sec('open',[
 [yard(Lo('t',{d:1.0,side:.25}),{t:[0,2,0,'proud','smile'],y:[-5,-2,.3,'cheer','happyclosed',{acc:['cone']}],z:[5,-3,-.3,'cheer','happyclosed',{acc:['cone']}]},{word:'EVERYBODY IS DUMB'}),yard(Cl('t',{side:-.2}),{t:[0,2,0,'shrug','flat'],w:[-3.4,-2,.4,'cheer','happyclosed'],l:[3.4,-2,-.4,'cheer','happyclosed',LP]},{k:.8})],
 [shop(M('b',{d:.9}),{b:[0,1,0,'proud','happyclosed']},{word:'BREAD = HAT'}),shop(Cl('b',{side:.4}),{b:[0,1,0,'hug','closed']},{p:{hat:u=>[.35,4.15+.1*Math.sin(u*40),2.3,.3,.25,0,.72]},k:.8,word:'HAT = LUNCH'})],
 [yard(M('d',{side:.3}),{d:[0,1,0,'cuffed','shock',{acc:['cuffs']}]},{ducks:flock(5.5,-2,-.6)}),yard(Cl('d',{side:-.4}),{d:[0,1,0,'cuffed','sad',{acc:['cuffs']}]},{word:'AGAIN?!',k:.6})],
 [school(X([-1,5,10],[-1,5.4,-8],[-1.6,5,7.5],[-1.6,5.2,-8]),{p:[-7.6,-6,.35,'cheer','happyclosed']}),school(X([1,6,15],[0,4.4,-6],[-1,6,12.5],[0,4.6,-6]),{p:[7.8,-6,-.35,'pointup','smile'],l:[-7.4,-3,PI-1,'cheer','smile',LP],y:[-10.8,-4.4,PI-1,'cheer','smile',{acc:['cone']}]})],
 [stage(M('t',{d:.95,side:.2}),{t:[0,-6,0,'chair','smile',{y:.9,acc:['helm']}]},{scr:['...','FRIDAY TEST']}),stage(X([0,6,9],[0,9.2,-10],[0,6,6],[0,9.8,-10]),{t:[0,-6,0,'chairup','happyclosed',{y:.9,acc:['helm']}]},{scr:['100','FRIDAY TEST','#5dff8a'],fx:[['flash']]})],
 [yard(W([0,0,0],{d:21,h:5,ty:3.4,dx:1}),cheerers('sad','sad'),{mood:'dusk'}),yard(Cl('p',{side:.1}),{p:[0,1,0,'sad','sad']},{mood:'dusk',fx:[['tear','p']],k:.9})]]);
// ================= town
sec('town',[
 [yard(X([26,34,40],[0,2,-10],[10,14,24],[0,3,0]),{t:[0,2,0,'cheer','smile']},{word:'DERPVILLE'}),yard(M('t',{side:.4}),{t:[0,0,0,'walk','smile',{to:[0,4]}],s:[2.6,0,0,'walk','7a',{to:[2.6,4]}]},{tag:['t']})],
 [yard(M('w',{side:.35,d:1.15}),{w:[-3.4,1.2,1.2,'water','happyclosed']},{p:{ptree:[1.2,0,0],can:[-1.7,3.6,2.2,-.35,0,-.35]},fx:[['water',[-.5,3.7,1.8],1.1]],tag:['w']}),yard(X([6,3.6,9],[1.2,3.4,0],[3.4,3.4,6],[1.2,3.2,0]),{w:[-3.6,1,1.2,'water','smile']},{p:{ptree:[1.2,0,0],can:[-1.9,3.6,2,-.35,0,-.35]},word:'PLASTIC'})],
 [yard(Lo('w',{side:.6}),{w:[-3.6,1.2,.5,'cheer','happyclosed']},{p:{ptree:[1.4,0,-1]}})],
 [house(W([0,1,-2],{d:18,h:5}),{y:[0,.6,PI,'climb','normal',{y:.6,toy:3,to:[0,-2],acc:['cone']}],z:[4.6,2.5,-.6-PI/2,'cheer','smile',{acc:['cone']}]},{p:{ladder:[0,0,.1,0,-.12],hdoor:[-5.6,0,.1]}}),house(W([-3,0,-1],{d:15,h:4,dx:1.4}),{l:[0,-1.6,PI,'climb','smile',{y:2.6,...LP}],d:[4.8,2.4,-2,'pointup','smile']},{p:{ladder:[0,0,.1,0,-.12],hdoor:[-5.6,0,.1]},word:'DOOR? NO.'})],
 [yard(X([9,8,18],[0,2,1],[6,6.5,14],[0,2,1]),{d:[-6,-2.4,.9,'hold','smile']},{ducks:(u,t)=>[...Array(9)].map((_,i)=>[lerp(2,14,u)-i*3.3,2+.3*Math.sin(i*3),PI/2]),tag:['d']}),yard(Lo('d',{side:.5}),{d:[0,-1,0,'up','smile']},{ducks:line(3.4,3.4,4,.2)})],
 [yard(M('d',{side:-.5,d:.95}),{d:[-2,0,1.1,'reach','normal',{q:{hx:.4}}]},{ducks:()=>[[2.2,1.2,-1.4,.15]]})],
 [yard(X([-3.6,2.3,4.4],[2,1.7,1],[-2.2,2.1,3.6],[2,1.7,1]),{},{ducks:()=>[[2,1,-1,.2]],dk:1.7,word:'QUACK?',wx:1440}),yard(Cl('d',{side:.2}),{d:[0,0,0,'shrug','shock']})],
 [shop(M('b',{side:-.4,d:1.1}),{b:[-1.5,.8,.7,'offer','smile'],t:[2.8,1.8,-1.1,'idle','flat']},{p:{loaf:[-.4,4.1,1.95,.7]},tag:['b']})],
 [shop(Cl('b',{side:.15}),{b:[0,.8,0,'offer','sad']},{p:{loaf:[0,3.9,2.6,0,0,0,.8]}}),shop(M('b',{side:.5}),{b:[-1.6,.8,.8,'offer','sad'],t:[2.8,1.8,-1.1,'idle','flat']},{p:{loaf:[-.4,4.1,2.1,.8]}})],
 [shop(Cl('t',{side:-.2}),{t:[1,1.6,-.2,'no','closed'],b:[-3.4,.4,.6,'sad','sad']})],
 [house(W([-5.6,0,0],{d:13,h:3.4,ty:2.2,dx:1}),{p:[-1.8,2.2,-1.4,'sneak','look']},{p:{hdoor:[-5.6,0,.1],book:[-4.9,.1,2.2,.3,0,0,.55]}}),yard(Cl('t',{side:.2}),{t:[0,1,0,'read','look']},{p:{book:[0,3.3,2.65,0,.7,0,.62]},word:'DONT SCOR HI'})],
 [yard(M('t',{side:.3}),{t:[-1.6,1,.7,'reach','smile'],p:[2.2,1.4,-.9,'sad','sad']},{word:"DON'T SCORE HIGH ✓",wc:'#ff5a5a'})],
 [hall(X([-.4,8,18],[0,5.8,-4],[-.4,8,13.5],[0,5.8,-4]),{m:[1.6,1.4,0,'proud','smile'],g:[-4.4,.6,0,'idle','flat'],h:[4.4,.6,0,'idle','flat']})],
 [hall(X([-1,7,6],[-1.9,7,-4.6],[-1.6,7,2.6],[-1.9,7,-4.6]),{},{word:''}),hall(M('m',{side:-.75,d:1.15}),{m:[1.4,-1.2,PI,'push','mad']},{k:1.2})],
 [hall(M('m',{side:.02}),{m:[2.2,.4,.1,'pointup','mad'],g:[-5,.2,.4,'salute','flat']})],
 [yard(W([0,0,0],{d:19,h:6}),{m:[0,-1,0,'proud','smile'],y:[-6,2.6,PI-.5,'clap','smile',{acc:['cone']}],l:[6,2.6,PI+.5,'clap','smile',LP]},{fx:[['confetti',[0,0,0],20]],tag:['m']})],
 [yard(M('m',{side:.3,d:1.1}),{m:[-1,0,.2,'up','happyclosed']},{p:{toaster:u=>[4.4+1.0*Math.sin(u*5),6.2+.5*Math.sin(u*7),1,-.4+.5*Math.sin(u*4),0,.15*Math.sin(u*6)]},word:'BY MYSELF!',wc:'#ffc928'})],
 [yard(M('s',{side:-.3}),{t:[-1.7,1,.2,'hug','happyclosed'],s:[1.3,1.3,-.2,'cheer','7o']},{tag:['s']}),yard(Cl('s',{side:.25}),{s:[0,1,0,'idle','7a']},{word:"CAN'T LIE"})],
 [yard(M('s',{side:.2,d:1.15}),{s:[1.6,1.6,-.1,'up','7o'],t:[-1.6,.6,.3,'idle','shock'],l:[-5,-2,.6,'idle','smile2',LP],y:[5,-2,-.6,'idle','smile2',{acc:['cone']}]})],
 yard(Cl('t',{side:-.15}),{t:[0,1,0,'think','flat'],s:[-3.2,-.6,.3,'idle','7s']}),
 [yard(M('n',{side:.3}),{n:[1.2,1,-.15,'idle','smile'],t:[-1.6,1.3,.2,'idle','smile',{s:.86}]},{mood:'dusk',tag:['n']})],
 [stage(X([4,6,8],[0,9.2,-10],[1,6,7],[0,9.6,-10]),{n:[0,-6,0,'chairup','smile',{y:.9,acc:['helm']}]},{scr:['100','NOVA','#5dff8a'],mood:'dusk'}),yard(X([4,5,17],[0,3,0],[8,5,18],[6,3,0]),{t:[-7,3,1,'up','sad',{s:.86}]},{p:{van:u=>[lerp(-1,16,es(u)),0,-1]},mood:'dusk',k:1.3})],
 [yard(Cl('t'),{t:[0,1,0,'read','smile']},{post:1,k:1.2}),yard(Cl('t'),{t:[0,1,0,'read','smile']},{post:2})],
 [yard(Cl('t',{side:.35}),{t:[0,1,0,'think','look']},{p:{},word:'🐟 ?'})]]);
// ================= the Friday Test
sec('test',[
 [yard(M('t',{side:.2}),{t:[0,-1,0,'walk','smile',{to:[0,4]}],s:[2.7,-1,0,'walk','7a',{to:[2.7,4]}]},{fx:[['confetti',[0,0,1],12]],word:'12 TODAY!'})],
 [yard(W([0,0,0],{d:19,h:5}),{t:[0,-3,0,'walk','look',{to:[0,3]}],w:[-6,0,1.1,'no','scared'],z:[6,0,-1.1,'no','scared',{acc:['cone']}],d:[-6.4,-5,.8,'cower','scared']})],
 shop(M('b',{side:-.3,d:1.05}),{b:[-1.4,.8,.8,'offer','scared'],t:[2.9,2,-1.2,'idle','flat']},{p:{loaf:[0,4.1,2,.8]}}),
 yard(M('p',{side:.4}),{p:[-1.4,1,.6,'talk','scared'],t:[2.2,1.8,-1,'idle','look']}),
 [yard(Cl('l',{side:.15}),{l:[0,1,0,'hug','scared',LP]}),yard(M('l',{side:.5}),{l:[-1.4,1,.8,'reach','scared',LP],t:[2.2,1.6,-1.1,'idle','flat']},{k:.8})],
 [school(M('l',{side:-.95,d:1.1}),{l:[-2.2,-1.4,0,'idle','happyclosed',LP],t:[2.2,-1.4,0,'idle','look']},{p:{desk:[-2.2,0,.6]},tag:['l']})],
 yard(Cl('t',{side:.3}),{t:[0,1,.2,'shrug','closed']}),
 [stage(X([7,5,13],[0,7.6,-8],[-5,5,12],[0,7.6,-8]),{g:[-6,-4.5,.2,'idle','flat',{y:.9}],h:[6,-4.5,-.2,'idle','flat',{y:.9}]},{scr:['?','FRIDAY TEST'],p:{helmet:[0,3.0,-5.8]}})],
 [stage(X([0,5,10],[0,8.8,-10],[0,5.4,8],[0,9,-10]),{b:[0,-6,0,'chair','happyclosed',{y:.9,acc:['helm']}]},{scr:['3','MR. CRUMB','#ff6b6b']}),yard(W([0,0,0],{d:21,h:5,dx:1}),{...cheerers('cheer','happyclosed'),b:undefined,d:[-8.4,1,.2,'cheer','happyclosed']},{fx:[['confetti',[0,0,2]]],word:'3! WOW!'})],
 [stage(X([0,5,10],[0,8.8,-10],[0,5.4,8],[0,9,-10]),{l:[0,-6,0,'chairup','happyclosed',{y:.9,acc:['helm']}]},{scr:['2','LILY','#ff6b6b'],k:.6}),yard(W([0,0,0],{d:22,h:6,ty:5.4}),{l:[0,.4,0,'cheer','happyclosed',{y:5.9,...LP}],b:[-1.3,0,0,'cheer','happyclosed'],d:[1.4,0,0,'cheer','happyclosed'],w:[-5,1,.3,'clap','happyclosed'],z:[5,1,-.3,'clap','happyclosed',{acc:['cone']}]},{fx:[['confetti',[0,0,2]]],word:'CHAMPION!',soft:[]})],
 [stage(M('t',{side:.6,d:1.1}),{t:[3.4,-2.6,PI+.7,'walk','smile',{y:.9,to:[1.4,-4.2]}]},{scr:['?','TOBI']}),stage(Cl('t',{side:.1}),{t:[0,-6,0,'chair','smile',{y:.9,acc:['helm']}]},{scr:['?','TOBI']})],
 stage(X([0,6,9],[0,8.4,-10],[0,6.2,7],[0,8.4,-10]),{t:[0,-6,0,'chair','smile',{y:.9,acc:['helm']}]},{scr:['2 + 2','QUESTION 1']}),
 [yard(M('l',{side:.1,d:.95}),{l:[0,1,0,'no','scared',LP],p:[-3.4,-1,.1,'tremble','scared'],y:[3.4,-1,-.1,'tremble','scared',{acc:['cone']}]},{word:'NO. NO. NO.',wc:'#ff5a5a'})],
 stage(Cl('t',{d:.9,side:-.15}),{t:[0,-6,0,'chair','smile',{y:.9,acc:['helm']}]},{scr:['4','ANSWER']}),
 stage(X([0,6,8],[0,9.4,-10],[0,6.4,6],[0,9.6,-10]),{t:[0,-6,0,'chairup','happyclosed',{y:.9,acc:['helm']}]},{scr:['✓','CORRECT','#5dff8a']}),
 [stage(M('t',{side:.35,d:1.0}),{t:[0,-6,0,'chairtalk','smile',{y:.9,acc:['helm']}]},{scr:['81','9 x 9','#5dff8a']}),stage(M('t',{side:-.35,d:.95}),{t:[0,-6,0,'chairtalk','smile',{y:.9,acc:['helm']}]},{scr:['PARIS','FRANCE','#5dff8a']}),yard(M('b',{side:0,d:1.1}),{b:[0,1,0,'cower','scared'],w:[-3.6,0,.1,'cower','scared'],z:[3.4,0,-.1,'cower','scared',{acc:['cone']}]})],
 stage(X([0,4,11],[0,8.6,-10],[0,5.4,7],[0,9.6,-10]),{t:[0,-6,0,'chairup','happyclosed',{y:.9,acc:['helm']}]},{scr:['100','YOUR SCORE','#5dff8a'],fx:[['flash']]}),
 [stage(M('t',{side:.15}),{t:[0,-3.6,0,'cheer','happyclosed',{y:.9}]},{scr:['100','YOUR SCORE','#5dff8a'],k:.8}),stage(Cl('t',{side:-.1,d:1.1}),{t:[0,-3.6,0,'idle','look',{y:.9}]},{scr:['100','YOUR SCORE','#5dff8a']})],
 [yard(W([0,0,0],{d:20.5,h:4.6,ty:3.4,dx:1}),{...cheerers('sad','sad'),b:[-8.4,1,.2,'sad','sad',{acc:['hair']}]},{mood:'dusk',p:{loaf:[-8.0,3.0,2.6,.1]}}),yard(Cl('b',{side:.3}),{b:[0,1,0,'sad','sad',{acc:['hair']}]},{mood:'dusk',p:{loaf:[0,2.9,2.3]}}),yard(Cl('p',{side:-.15}),{p:[0,1,0,'cry','sad']},{mood:'dusk',fx:[['tear','p']]})],
 yard(Lo('m',{side:.25}),{m:[0,1,0,'clap','happyclosed'],g:[-4,-1,.1,'idle','flat'],h:[4,-1,-.1,'idle','flat']},{mood:'dusk'}),
 [yard(M('m',{side:-.3,d:1.05}),{m:[-1.6,0,.6,'talk','smile'],t:[2.4,1,-.9,'idle','smile']},{mood:'dusk'}),yard(X([5,5,16],[0,3,0],[2,4,14],[0,3,0]),{m:[6,3,-.9,'point','smile']},{p:{van:[-1,0,-1]},mood:'dusk'})],
 [yard(M('t',{side:.2}),{t:[0,1,0,'cheer','happyclosed'],s:[2.8,.6,-.3,'cheer','7o']},{mood:'dusk',word:'NOVA!!!'})]]);
// ================= night
const win=(o)=>({...o,y:2.0});
const hn=at({set:'shop',mood:'night',p:{house:[0,0,-3]}});
const open=u=>[0,0,-2,0,0,-1.05*es(u*1.5)];
sec('night',[
 [hn(W([0,1,-2],{d:17,h:4}),{t:[0,-5,.1,'idle','look',win()]},{k:.8}),hn(M('t',{side:.1,d:.9}),{t:[0,-5,.1,'idle','shock',win()]},{word:'KNOCK KNOCK'})],
 [hn(M('l',{side:.35,d:1.05}),{l:[2.4,.6,.2,'idle','normal'],t:[-.6,-5,.3,'idle','look',win()]}),hn(Cl('l',{side:.1}),{l:[2.4,.6,.1,'idle','flat']},{word:'NO POT?!'})],
 [hn(Cl('l',{side:-.2}),{l:[2.4,.6,0,'talk','normal']}),night(W([0,0,0],{d:17,h:5}),{g:[-2,0,PI/2,'walk','flat',{to:[2,0],lin:1}],h:[-6,0,PI/2,'walk','flat',{to:[-2,0],lin:1}]},{word:'9 MINUTES'})],
 hn(M('t',{side:.2,d:.85}),{t:[0,-5,.1,'idle','shock',win()]}),
 [hn(M('l',{side:.3}),{l:[2.4,.6,-.1,'talk','normal'],t:[-.6,-5,.4,'idle','shock',win()]},{k:.6}),hn(Cl('l',{side:.05,d:.95}),{l:[2.4,.6,0,'idle','normal']},{word:'NOBODY IS DUMB'})],
 [night(W([0,0,0],{d:18,h:5}),{l:[-3,0,PI/2,'sneak','look',{to:[3,0]}],t:[-6.4,0,PI/2,'sneak','scared',{to:[-.6,0]}],s:[-9.2,0,PI/2,'sneak','7s',{to:[-3.6,0]}]}),tree(M('w',{side:-.2,d:1.15}),{w:[3.4,.6,-.3,'idle','normal'],l:[-4,1.4,.8,'idle','normal'],t:[-6.6,2.2,.9,'idle','look']})],
 [tree(Cl('w',{side:.2}),{w:[3.6,1,0,'hold','normal']},{p:{can:[4.6,3.5,2.6,.6,0,0,.8]}}),tree(X([5,3.4,9],[0,3.4,-1],[3.6,3,7],[0,3.2,-1.4]),{},{fx:[['water',[1.6,2.1,.4],-.8,'#e0a83a']],word:'OIL',wx:1440})],
 [tree(X([5,9,17],[0,3.4,-1],[3,9.6,14],[0,2.6,-1]),{w:[5.4,.4,-.6,'pull','mad'],l:[-7.4,1.6,1.1,'idle','normal'],t:[-4.4,3.4,1.9,'idle','shock']},{p:{hole:[0,0,-2],ptree:u=>{const a=1.15*es(u*1.6);return[1.6+.6*a,.05,-3.4,0,-a,0]}},soft:['ptree']})],
 [und(X([0,16,22],[0,4,-8],[0,8,17],[0,5,-6]),{p:[-9,-4,.4,'read','normal'],d:[9,-3,-.4,'think','normal'],b:[0,-6,.2,'reach','normal'],y:[-4,3,PI,'read','normal'],z:[5,3,PI-.4,'read','normal'],w:[-14,0,.9,'read','normal']},{p:{chess:[9,0,-.4],rocket:[2.6,0,-3.4],books:[-11.6,0,-3.6]},word:'THE REAL TOWN'})],
 [und(M('p',{side:.25,d:1.05}),{p:[0,-4,0,'read','normal']},{p:{book:[0,3.4,-2.2,0,.6,0,.8],books:[-2.6,0,-3.2],desk:[3,0,-3.4]}}),und(M('d',{side:.5,d:1.1}),{d:[0,-4,0,'think','smile']},{p:{chess:[0,0,-1.1]},word:'CHECKMATE',k:1.2})],
 [und(M('b',{side:-.4,d:1.15}),{b:[-2.4,-3.4,.8,'reach','normal']},{p:{rocket:[2.6,0,-2.4],spanner:[-.6,4,-1.9,0,0,-.6]},fx:[['spark',[1,2.6,-1.2],3]]})],
 und(Cl('b',{side:.1}),{b:[-1.4,-3,.1,'offer','smile']},{p:{loaf:[-1.4,3.8,-.9,0,0,0,.9]}}),
 und(M('t',{side:.2}),{t:[0,0,0,'shrug','shock'],s:[2.8,-.4,-.3,'idle','7s']}),
 [und(M('p',{side:-.2}),{p:[0,-3,0,'talk','sad']}),yard(X([6,6,18],[0,3,0],[9,6,19],[5,3,0]),{w:[-8,2.6,.9,'sad','sad'],z:[-11,3,.9,'sad','sad',{acc:['cone']}]},{p:{van:u=>[lerp(-2,13,es(u)),0,-1]},mood:'dusk',word:'43 PEOPLE'})],
 [und(Cl('p',{side:.1}),{p:[0,-3,0,'sad','sad']},{fx:[['tear','p']]})],
 und(M('t',{side:-.2,d:.95}),{t:[0,0,0,'reach','shock']},{p:{pcase:[0,-9,0]}}),
 [und(Cl('l',{side:.15}),{l:[0,-1,0,'idle','sad']}),yard(M('n',{side:.2}),{n:[0,1,0,'pointup','smile']},{mood:'dusk',word:'NOVA?!'})],
 [und(M('l',{side:-.3,d:1.2}),{l:[0,-2,0,'talk','normal']},{code:[['🥖','BREAD HAT','GUARD IS NEAR'],['🪟','WINDOW','DOORS = ALARM']]})],
 [und(M('l',{side:.1,d:1.2}),{l:[0,-2,0,'talk','sad']},{code:[['🥖','BREAD HAT','GUARD IS NEAR'],['🪟','WINDOW','DOORS = ALARM'],['🐟','FISH','THIS IS A LIE']]})],
 [und(Cl('t'),{t:[0,0,0,'read','sad']},{post:2})],
 [und(Cl('t',{side:.1,d:.95}),{t:[0,0,0,'sad','sad']},{fx:[['tear','t']]}),F0(M('n',{side:-.2,d:1.1}),{n:nova('chair','sad')},{p:seatN,word:'HELP',wc:'#ff5a5a'})],
 und(M('t',{side:.3}),{t:[-1.6,0,.6,'shrug','sad'],l:[2.2,-.4,-.7,'idle','normal']}),
 [und(M('l',{side:-.35}),{l:[1.8,-.4,-.6,'talk','flat'],t:[-2,.2,.7,'idle','sad']}),und(Cl('t',{side:-.1}),{t:[0,0,0,'idle','shock']},{word:'OOPS'})],
 [und(W([0,0,-2],{d:18,h:5}),{t:[0,1,0,'sad','flat'],b:[-5.4,-2,.5,'nod','closed'],p:[-2.8,-4,.2,'nod','closed'],l:[2.8,-4,-.2,'nod','closed'],d:[5.6,-2,-.5,'nod','closed']})]]);
// ================= plan
const vt=(x,f='smile',pose='idle')=>({t:[x-.8,-1,PI/2-.9,pose,f,{y:3.6,acc:['bread']}]});
sec('plan',[
 und(M('d',{side:.2}),{d:[-1.6,-1,.6,'talk','scared'],t:[2,0,-.8,'idle','sad']}),
 [und(Lo('t',{side:.2,d:1.05}),{t:[0,0,0,'proud','mad']},{word:'I GET IN'})],
 und(M('b',{side:-.3,d:1.05}),{b:[-1.5,-1,.7,'offer','smile'],t:[2.4,0,-1,'idle','smile']},{p:{loaf:[0,4.1,.4,.7]}}),
 [yard(X([12,4,14],[2,3,-1],[9,3.4,13],[0,3,-1]),{t:[7.6,3.4,-1.2,'idle','normal',{acc:['bread']}]},{p:{van:u=>[lerp(-26,-2,es(u*1.2)),0,-1]},word:'NOON'})],
 [yard(Cl('t',{side:.1,d:1.05}),{t:[0,1,0,'proud','smile',{acc:['bread']}]}),yard(X([3.4,8.4,4],[0,6.2,.6],[1.8,7.6,2.4],[0,6.3,.8]),{t:[0,1,0,'idle','smile',{acc:['bread']}]},{fx:[['water',[.6,5.6,1.8],.2,'#e0a050']]})],
 [yard(X([-14,5,11],[-1,3.4,-1],[-10,4.6,12],[1,3.4,-1]),vt(0),{p:{van:[0,.12,-1]},fx:[['crumbs',[-6,0,.4],-6]],soft:['van']}),yard(W([0,0,0],{d:18,h:5}),{l:[-4,0,PI/2-.6,'pointup','normal'],b:[-.6,-.6,.3,'nod','normal'],p:[2.6,0,-.2,'nod','normal'],w:[5.6,0,-.3,'nod','normal']},{fx:[['crumbs',[14,0,4],0]]})],
 [yard(X([4,2.6,9],[-3,1,2],[2,2,7],[-4,.8,2]),{},{fx:[['crumbs',[5,0,2],0]],word:'PERFECT PLAN'}),yard(X([6,1.6,7],[1,1,2],[5,1.4,6],[1,1,2]),{},{fx:[['crumbs',[5,0,2],0]],ducks:u=>[[lerp(5,1.2,es(u*1.4)),.6,-PI/2]],dk:1.3,k:.8})],
 yard(Cl('d',{side:.2}),{d:[0,1,0,'cower','shock']}),
 [yard(X([7,3,10],[0,1,2],[5,2.4,8],[-1,1,2]),{},{ducks:(u,t)=>[...Array(9)].map((_,i)=>[5.5-(i/2|0)*3.6-(i%2)*1.5,1+(i%2)*2.4,-PI/2+.15*Math.sin(t*4+i),1]),dk:1.25,word:'NOM NOM NOM'})],
 yard(M('l',{side:-.3}),{l:[-1.6,1,.7,'talk','mad'],d:[2.2,.6,-.7,'think','scared']}),
 yard(Lo('d',{side:.2}),{d:[0,1,0,'pointup','happyclosed']},{ducks:flock(6,1,.2,2.2)}),
 [mead(X([16,7,20],[2,1.6,4],[12,6,18],[-2,2,4]),{d:[-9,2.6,PI/2,'run','smile',{to:[-3,2.6],lin:1}],l:[-12.4,2,PI/2,'run','normal',{to:[-6.4,2],lin:1}],b:[-15.4,3,PI/2,'run','normal',{to:[-9.4,3],lin:1}],p:[-18.6,2,PI/2,'run','normal',{to:[-12.6,2],lin:1}],w:[-21.6,3,PI/2,'run','smile',{to:[-15.6,3],lin:1}]},{ducks:u=>[...Array(9)].map((_,i)=>[lerp(1,8,u)+(i%5)*3.3,1.6+(i/5|0)*2.4,PI/2]),word:'FOLLOW THE DUCKS!'})]]);
// ================= factory
const fac=(k=0)=>u=>[0,0,-8,0,k*.09*Math.sin(u*22),k*.035*Math.sin(u*17)];
const G2={g:[-6,-4,.7,'idle','flat'],h:[-9.4,-5,.7,'idle','flat']};
sec('factory',[
 [mead(X([0,4,30],[0,7,-8],[0,5,20],[0,7,-8]),{},{p:{facade:fac()},word:'WOW...'}),mead(M('t',{side:.3}),{t:[0,4,PI-.6,'idle','smile',{acc:['bread']}]},{p:{facade:fac(),van:[-13,0,3,.2]},k:.8})],
 mead(X([10,5,22],[0,6,-8],[7,5,18],[0,6,-8]),{t:[4,5,PI,'cower','shock',{acc:['bread']}]},{p:{facade:fac(1)},word:'WOBBLE'}),
 [mead(X([-22,8,-27],[-2,6,-8],[-17,7,-24],[0,6,-8]),{},{p:{facade:fac(.4)},word:'CARDBOARD!'})],
 mead(X([0,5,18],[0,9,-12],[0,4,8],[0,5,-6]),{g:[-5,-1,0,'idle','flat'],h:[5,-1,0,'idle','flat']},{p:{factory:[0,0,-12]},mood:'dusk'}),
 [mead(M('g',{side:-.2,d:1.1}),{g:[-1.6,0,.5,'hold','flat'],t:[3,1.6,-.7,'shrug','sad',{acc:['bread']}]},{p:{factory:[0,0,-12],pcase:[-.4,2.6,1.9,.6,0,0,.7]},mood:'dusk'}),mead(M('s',{side:.2}),{s:[0,1,0,'idle','7s'],h:[-3.4,.4,.8,'point','flat']},{p:{factory:[0,0,-12]},mood:'dusk',word:'A TOASTER?'})],
 mead(Cl('s',{side:-.1}),{s:[0,1,0,'idle','7a']},{p:{factory:[0,0,-12]},mood:'dusk'}),
 [F0(X([0,15,26],[0,4,-6],[0,9,20],[0,5,-8])),F0(X([-3,5,7],[-13,4,-5],[-1,5,9],[12,4,-5]),{},{k:.9})],
 [F0(M('n',{side:-.15,d:1.0}),{n:nova('chair','shock')},{p:seatN,word:'NOVA!',wc:'#7ff0df'})],
 F0(Cl('n',{side:.1}),{n:nova('chair','sad')},{p:seatN}),
 F0(M('t',{side:-.2}),{t:[0,0,.6,'sad','sad',{acc:['bread']}],s:[-3,-.6,.6,'idle','7s']}),
 [F0(M('n',{side:.3,d:1.05}),{n:nova('chairtalk','mad')},{p:seatN}),yard(M('m',{side:.2}),{m:[0,1,0,'proud','happyclosed']},{p:{toaster:[4.6,5.6,.6,-.3]},word:'"BY MYSELF"',wc:'#ff5a5a',mute:1})],
 F0(Cl('n',{side:-.25}),{n:nova('chair','flat')},{p:seatN}),
 [F0(Lo('m',{side:.2}),{m:[0,-2,0,'cheer','happyclosed'],g:[-4.4,-3.4,.2,'idle','flat'],h:[4.4,-3.4,-.2,'idle','flat']})],
 F0(X([3,2,13],[0,8,-11],[1,2.4,9],[0,10,-11]),{},{pan:['MIND TOWER','READY','#ffd83c'],eye:'on'}),
 [F0(M('n',{side:.15,d:1.1}),{n:nova('chairtalk','scared')},{p:seatN,eye:'on'}),yard(X([0,9,24],[0,4,0],[0,7,19],[0,4,0]),cheerers('cower','scared'),{mood:'red',word:'NO MORE PRETENDING',wc:'#ff5a5a'})],
 F0(Cl('t',{side:.2}),{t:[0,0,.2,'tremble','scared',{acc:['bread']}]},{eye:'on'}),
 F0(X([0,4,6],[0,6.4,-10],[0,5,1],[0,6.2,-10]),{},{pan:['SECURITY QUESTION','...','#ffd83c'],eye:'on'}),
 F0(X([0,5.6,0],[0,6.2,-10],[0,5.8,-3],[0,6.2,-10]),{},{pan:['QUESTION','2 + 2 = ?','#ffd83c'],eye:'on'}),
 [F0(M('m',{side:-.7}),{m:[0,-3,PI-.5,'idle','normal']},{...fq,k:1}),F0(Cl('m',{side:.05,d:1.0}),{m:[0,-3,0,'think','scared']},fq)],
 [F0(Cl('m',{side:-.15}),{m:[0,-3,0,'talk','scared']},fq),F0(M('m',{side:.4}),{m:[-2,-3,.7,'point','mad'],t:[3.2,-1,-.9,'idle','flat',{acc:['bread']}]},fq)],
 F0(X([6,5,12],[0,4,-3],[3,4.6,11],[0,4,-3]),{t:[-3.4,-1,.2,'idle','closed',{acc:['bread']}],s:[-.4,-.6,0,'idle','7s'],n:nova('chair','closed')},{...fq,p:seatN}),
 [F0(Cl('t',{side:.15,d:.95}),{t:[0,0,0,'think','look',{acc:['bread']}]},{...fq,k:.8}),shop(Cl('b',{side:.2}),{b:[0,1,0,'proud','smile']},{word:'FAKE',k:.6}),yard(Cl('l',{side:-.2}),{l:[0,1,0,'idle','happyclosed',LP]},{word:'FAKE',k:.6}),hall(M('m',{side:-.7,d:1.1}),{m:[1.4,-1.2,PI,'push','mad']},{word:'...REAL?!',wx:1380,wc:'#ff5a5a',k:1.2})],
 [F0(Lo('m',{side:0,d:.9}),{m:[0,-3,0,'shrug','scared']},{...fq,word:'NEVER PRETENDING'})],
 [F0(Cl('m',{side:.2,d:1.0}),{m:[0,-3,0,'think','look']},{...fq,word:'2 + 2 = ???',wx:470})]]);
// ================= seven
const F1=(cam,a,o={})=>F0(cam,a,{...fq,...o});
const red={pan:['YOUR SCORE','0','#ff4a4a'],eye:'red',mood:'red'};
const Fr=(cam,a,o={})=>F0(cam,a,{...red,...o});
const bw=at({set:'fact',mood:'red',seats:[]});
const exit=at({set:'fact',p:{exit:[0,0,-6]}});
sec('seven',[
 F1(M('m',{side:.3}),{m:[-2.2,-3,.6,'point','smile'],s:[2.4,-1.4,-.5,'idle','7s']}),
 [F1(Cl('t',{side:-.15}),{t:[0,0,0,'tremble','shock',{acc:['bread']}]}),F1(M('s',{side:-.5}),{s:[0,-1,-.4,'idle','7w']},{})],
 F1(Hi('s',{side:.4,d:1.15}),{s:[1.2,-1,-.5,'idle','7w'],m:[-1.8,-1.6,.8,'bow','mad']}),
 F1(Cl('s',{side:.55}),{s:[0,-1,.4,'tremble','7w']}),
 [F1(Cl('s',{side:-.55,d:1.0}),{s:[0,-1,-.4,'tremble','7w']}),F1(Cl('n',{side:-.1}),{n:nova('chair','sad')},{p:seatN,fx:[['tear','n']]}),F1(M('s',{side:.5,d:.9}),{s:[0,-1,.35,'tremble','7w',{q:{la:-.9,ra:-.9}}]})],
 F1(Cl('s',{side:.5,d:.85}),{s:[0,-1,.45,'idle','7a']},{word:'FISH',fx:[['flash']]}),
 [F1(M('s',{side:.6}),{s:[1.4,-1,-.3,'idle','7a'],t:[-1.8,-.6,.5,'idle','sad',{acc:['bread']}]}),F1(Cl('t',{side:.1}),{t:[0,0,.2,'nod','smile',{acc:['bread']}]},{fx:[['tear','t']]})],
 [F1(M('m',{side:-.2}),{m:[0,-3,0,'pointup','happyclosed']},{k:.7}),F0(X([2,5.4,1],[0,6.2,-10],[1,5.8,-3],[0,6.2,-10]),{},{pan:u=>['ANSWER','FISH'.slice(0,1+Math.floor(u*4.5)),'#ffd83c'],eye:'on'})],
 [F0(X([0,5.8,-1],[0,6.2,-10],[0,6,-4],[0,6.2,-10]),{},{pan:['WRONG','0','#ff4a4a'],eye:'red'}),Fr(X([0,4,11],[0,8.6,-11],[0,4,9],[0,8.8,-11]),{},{fx:[['spark',[0,13,-8],7]],k:.8})],
 [Fr(X([1,4,12],[0,9,-11],[-1,4,10],[0,10,-11],45,.25),{},{fx:[['spark',[0,12,-8.4],8],['steam',[0,8,-9],0,'#c9ced8']],k:1.1}),Fr(M('n',{side:-.15,d:1.2}),{n:[5.6,.6,-.3,'cheer','happyclosed']},{p:seatN,lift:u=>1.2+9*u,fx:[['flash']],word:'FREE!',wc:'#5dff8a'})],
 Fr(M('m',{side:-.3}),{m:[0,-2,0,'point','mad'],g:[-4,-3,.2,'run','mad'],h:[4,-3,-.2,'run','mad']},{lift:12}),
 bw(X([0,5,2],[0,8,-18],[0,6,-3],[0,8.6,-18]),{l:[-7,-19.4,0,'cheer','mad',{y:1,toy:4.6}],p:[7,-19.4,0,'cheer','mad',{y:1,toy:4.4}]},{word:'!!!'}),
 bw(X([-7,7,-3],[-7,8,-18],[-7,7.4,-7],[-7,8.2,-18]),{b:[-7,-18.6,0,'offer','smile',{y:4.7}]},{p:{bigbread:[-7,8.2,-14.6,0,0,0,.62]},soft:['bigbread'],mute:0}),
 bw(X([0,7,0],[0,7,-18],[0,8,4],[0,6,-18]),{l:[-7,-17.6,0,'climb','smile',{y:4.8}],p:[7,-17.6,0,'climb','smile',{y:4.6}],w:[-21,-17.6,.2,'climb','smile',{y:4.8}],d:[21,-17.6,-.2,'climb','smile',{y:4.4}]},{word:'WINDOWS!'}),
 [bw(X([0,3,10],[0,2,-4],[0,2.4,8],[0,2,0]),{},{ducks:u=>[...Array(9)].map((_,i)=>[((i%5)-2)*2.7+((i/5|0)?1.35:0),lerp(-9,1.0,u)-(i/5|0)*4.2,0,1.3]),dk:1.6,word:'QUACK!'}),bw(M('g',{side:.15,d:1.15}),{g:[-1.8,0,.2,'cower','shock'],h:[2.4,0,-.2,'cower','shock']},{p:{bigbread:u=>[.3,Math.max(8,18-26*u*u),.2,.2,0,.1]},fx:[['burst',[0,7,1],.45,['#e0a050','#f3cf8e']]],soft:['bigbread']})],
 [exit(X([7,4,12],[-2,3.4,-1],[8,5,9],[1,4,-3]),{m:[-9,3,1.9,'run','scared',{to:[1.4,-2.4]}]},{k:.7}),exit(X([7,5,8],[.4,4.4,-5],[5,5,6],[.4,4.4,-5]),{m:[.8,-3.0,PI,'push','mad']}),exit(X([-6,6.4,6],[.4,5.4,-6],[-4.6,6.6,4.4],[.4,5.6,-6]),{m:[2.4,-3.0,PI,'push','mad']},{k:.8})],
 [exit(M('t',{side:.3}),{t:[-2,2,1.9,'point','flat',{acc:['bread']}],s:[-4.8,2.4,1.4,'idle','7a']},{p:{exit:[4,0,-6]},k:.8}),exit(X([0,6.8,4],[0,6.9,-6],[0,6.9,-.6],[0,6.9,-6]),{},{word:''})],
 [exit(M('d',{side:-.2}),{d:[-1.4,0,.4,'cheer','happyclosed'],m:[2.4,-.4,-.2,'cuffed','sad',{acc:[]}]},{ducks:flock(-7.5,.5,.1,2.2)})]]);
// ================= end
const v3=at({set:'shop',p:{house:[0,0,-3]}});
sec('end',[
 yard(M('m',{side:.2,d:.95}),{m:[0,1,0,'sad','sad']},{mood:'dusk'}),
 yard(M('p',{side:-.25,d:1.05}),{p:[-1.8,.6,.7,'reach','smile'],m:[2.2,.8,-.7,'idle','sad']},{mood:'dusk'}),
 [v3(W([0,1,-2],{d:17,h:4.4}),{n:[0,.4,PI,'climb','smile',{y:.8,toy:3,to:[0,-2]}],t:[4.6,1.6,-1.6,'cheer','happyclosed']},{p:{ladder:[0,0,.1,0,-.12]},mood:'dusk'}),yard(M('n',{side:.15,d:1.0}),{n:[1.1,1,-.35,'hug','happyclosed'],t:[-1.3,1.4,.5,'hug','happyclosed']},{mood:'dusk'})],
 [yard(X([10,4,22],[0,14,-10],[4,4,20],[0,15,-10]),{},{p:{flybakery:u=>[lerp(-9,7,u),13+Math.sin(u*6),-8,0,0,.06*Math.sin(u*8)]},fx:[['steam',[-3,9,-8],0,'#ffb25a']],word:'FLYING BAKERY'}),yard(M('w',{side:.2}),{w:[-2.4,1,.7,'proud','happyclosed']},{p:{realtree:[1.6,0,1.4]},word:'REAL TREE'})],
 yard(M('w',{side:.45,d:1.0}),{w:[-2.6,1,1.2,'water','closed']},{p:{realtree:[2,0,1.6],can:[-1,3.6,1.9,-.35,0,-.35]},fx:[['water',[.2,3.7,1.7],1]]}),
 yard(W([0,0,0],{d:18,h:5}),{b:[-6,0,.2,'think','smile'],p:[-3,-1,.1,'read','smile'],n:[0,.4,0,'proud','smile'],y:[3,-1,-.1,'think','smile'],z:[6,0,-.2,'read','smile']}),
 [yard(M('l',{side:.55,d:1.1}),{l:[-2.9,.4,PI/2-.3,'point','smile'],t:[2.9,.4,-PI/2+.3,'cower','shock']},{p:{chess:[0,0,.4]},word:'CHECKMATE!'}),yard(X([0,13,13],[0,0,0],[0,11,10],[0,0,0]),{t:[-5.2,-3.2,.3,'think','sad']},{p:{maze:[0,0,0]},ducks:(u,t)=>[...Array(9)].map((_,i)=>[9.4+(i%3)*3.2,-1+(i/3|0)*2.2+1.6,-PI/2,.6]),soft:['maze'],word:'DUCKS: 1  TOBI: 0'})],
 yard(Cl('t',{side:-.15}),{t:[0,1,0,'shrug','smile']}),
 [yard(W([0,0,0],{d:18,h:5,ty:3.4}),{t:[0,3,0,'shrug','smile'],b:[-6.4,0,.2,'cheer','happyclosed'],p:[-3.3,-1,.1,'cheer','happyclosed'],n:[3.3,-1,-.1,'cheer','happyclosed'],d:[6.6,0,-.2,'cheer','happyclosed']},{word:'EVERYBODY IS SMART'}),yard(Cl('t',{side:.1,d:.95}),{t:[0,1,0,'idle','happyclosed']},{word:'...EXCEPT ME',k:.7})],
 school(X([1,5.4,13],[0,4.6,-7],[-.6,5.4,10.5],[0,4.8,-7]),{p:[-7.8,-6,.5,'pointup','smile'],m:[8,-4.6,-.7,'sad','scared']}),
 [school(Cl('m',{side:.1}),{m:[8,-4.6,0,'think','scared']},{k:1.2}),school(X([1,6,14.5],[0,4.4,-6],[-.6,6,12.5],[0,4.5,-6]),{m:[7.8,-3.4,-.2,'shrug','smile'],l:[-7.4,-3.2,.5,'idle','smile2',LP],n:[-10.6,-4.6,.6,'idle','smile2'],p:[11.8,-5,-.5,'no','closed']},{k:.9,mute:1})],
 school(X([1,5,12],[0,4.4,-7],[-.5,5,9.5],[0,4.6,-7]),{s:[7.4,-3.6,-.3,'up','7o'],t:[-7.4,-3.6,.6,'idle','shock']}),
 school(Cl('t',{side:.15}),{t:[-8,-2,.3,'reach','mad']}),
 [yard(M('t',{side:0,d:1.05}),{t:[-1.5,1,.1,'point','smile',{q:{ra:-1.2}}],s:[1.5,1.2,-.1,'cheer','7o']},{word:'4 ❌'}),yard(W([0,0,0],{d:17,h:5}),{t:[-1.4,2.4,0,'cheer','happyclosed'],s:[1.4,2.6,0,'cheer','7o'],l:[-4.6,1,.2,'cheer','happyclosed',LP],b:[5.2,1,-.2,'cheer','happyclosed'],n:[-8,-.4,.3,'cheer','happyclosed'],d:[8.8,-.4,-.3,'cheer','happyclosed']},{fx:[['fish',[0,0,-9]]],word:'🐟🐟🐟'})]]);
for(const k in out)for(const s of out[k])for(const a in s.a)if(!s.a[a])delete s.a[a];
export default out;
