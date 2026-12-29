const S=(cam,a={},o={})=>({cam,a,...o});
const W=(k,o)=>['w',k,o],M=(k,o)=>['m',k,o],Cl=(k,o)=>['c',k,o],Lo=(k,o)=>['l',k,o],Hi=(k,o)=>['h',k,o],X=(...v)=>['x',...v];
const O=(set,p={})=>a=>b=>({set,p,...b});
const PI=Math.PI;
// ================= EPISODE 1: school yard
const yard={fence:[0,0,-9],rack:[5,0,-2,-.4],brick:[1.6,0,1.6,.6]};
const y=(cam,a,o={})=>S(cam,a,{p:yard,...o});
const room=(set,p)=>(cam,a,o={})=>S(cam,a,{set,p,...o});
const base=room('basement',{stairdoor:[-9,0,-10.4],chute:[5,0,-2],bell:[2,6,-10.4],cart:[-6,0,2,.5]});
const home=(cam,a,o={})=>S(cam,a,{p:{table:[0,0,1.6],bowl:[-.6,2.7,1.6],spoon:[.9,3,2.2,0,0,0,-.5],knobdoor:[5,0,-3,-.5]},...o});
const ep1=[
 [y(X([0,16,30],[0,5,0],[2,7,15],[0,3.5,0]),{t:[0,4,0,'walk','smile',{to:[0,6]}]},{card:'rule1'}),y(M('t',{d:1.1}),{t:[0,2,0,'walk','normal',{to:[0,5]}]})],
 [y(Cl('t',{side:.7}),{t:[0,2,.2,'up','smile',{q:{ra:-1.9,la:-1.9}}]},{word:'GLOVES!'}),y(W([0,0,0],{d:19}),{c:[-4,0,.3,'hold'],m:[0,1,0,'wave','smile'],g:[4,0,-.3,'idle','smile']})],
 [y(W([0,0,0],{d:17,h:2,ty:5}),{m:[-2.4,2,PI/3,'point'],c:[2.6,2,-PI/3,'point']},{p:{...yard,horseshoe:[0,3.4,2,0,0,0,1.3]},card:'rule2',fx:[['swap','m','c']]})],
 [home(M('t',{d:1.15,side:.1}),{t:[0,-.3,0,'idle','happyclosed',{q:{ra:-1.5}}]}),home(X([9,6,9],[3,3.5,-2],[8,5,5],[4,3.8,-3]),{t:[0,-.3,0,'idle','normal']})],
 [y(Lo('s'),{s:[0,3,0,'idle','7o']},{word:'SEVEN',wc:'#8fd0ff',sw:{s:'s'}}),y(M('t',{d:1.2,side:-.4}),{t:[-1.8,2,.15,'walk','smile',{to:[-1.8,5]}],s:[2,2,-.15,'walk','7a',{to:[2,5]}]})],
 [y(Cl('s',{side:.2}),{s:[0,3,0,'wave','7o']},{word:'NICE WEATHER\nTODAY!',wc:'#8fd0ff'})],
 [y(W([0,0,2],{d:20}),{s:[0,4,0,'walk','7a',{to:[0,6]}],c:[-4,0,.7,'cower','scared'],m:[4,1,-.7,'cower','scared']})],
 [y(Cl('s',{side:-.3,d:1.2}),{s:[0,3,0,'idle','7a']},{word:'? ? ?'}),y(Lo('s',{d:1.2}),{s:[0,3,0,'idle','7a']},{dusk:1,fx:[['aura','s','#8a5cff']]})],
 [y(Lo('r'),{r:[0,-3,0,'walk','mad',{to:[0,3]}]},{sw:{r:'r'},fx:[['dust','r',2]]})],
 [y(Cl('r',{side:.25}),{r:[0,2,0,'point','mad']}),y(M('t',{side:.6,d:1.2}),{t:[-2,1,.8,'idle','scared'],s:[-4,0,.6],r:[2.5,2,-.9,'reach','mad']})],
 [y(W([0,0,1],{d:21,h:5}),{r:[8,3,-PI/2,'run','mad',{to:[1,3]}],t:[-4,3,PI/2,'cower','shock'],s:[-6.5,3,PI/2]},{fx:[['dust','r',4]]})],
 [y(Hi('t',{d:1.1}),{t:[0,2,PI/2,'slide','scared',{to:[-3,2]}],s:[-5,2,PI/2],r:[4,2,-PI/2,'reach','mad']})],
 [y(Lo('r',{side:-.6}),{r:[1,0,PI/2,'fall','shock',{to:[3,-1],bare:'r'}]},{p:{...yard,brick:[1.2,0,.6]},word:'RIIIP!'}),y(Cl('r',{side:.8,d:1.2}),{r:[2.6,-1,PI/2,'reach','shock',{bare:'r'}]})],
 [y(X([11,5,8],[3.6,3.6,-1.6],[9.4,4.6,5.6],[3.6,3.6,-1.6]),{r:[2.4,-1.4,PI/2,'reach','shock',{bare:'r'}]},{word:'CLANG!'})],
 [y(M('r',{side:.9}),{r:[2.4,-1.4,.3,'jolt','shock',{bare:'r'}]},{fx:[['zap',[5,2.1,-2],'r']]})],
 [y(Lo('c'),{c:[5,0,-.5,'walk','smile',{to:[5,-1]}]},{ghost:1,sw:{c:'c'}}),y(M('c',{side:-.5}),{c:[5,0,-.3,'reach','smile',{bare:'r'}]},{ghost:1,word:'COACH VANCE'})],
 [y(Cl('r',{d:1.3}),{r:[0,2,0,'jolt','shock',{bare:'r'}]},{fx:[['aura','r','#c46bff'],['bolt','r',[0,14,0]]]})],
 [y(M('c',{side:.1,d:1.15}),{c:[0,0,0,'flex','shock']},{sw:{c:'r'},fx:[['flash'],['aura','c','#e8364a']]})],
 [y(Hi('r',{d:.95}),{r:[0,3,0,'cry','sad',{bare:'r'}],c:[5,-2,-.6,'flex','smile']},{sw:{r:'c',c:'r'}})],
 [y(Lo('c',{d:1.05}),{c:[0,0,0,'cheer','happyclosed']},{sw:{c:'r'}}),y(M('c',{side:.6}),{c:[0,0,.3,'fight','mad']},{sw:{c:'r'},fx:[['burst',[3,2,2],.25]],word:'SMASH!'})],
 [y(M('c',{side:-.3}),{c:[0,0,0,'hold','mad'],s:[2.4,1,0,'fall','7o',{y:3}]},{sw:{c:'r'}})],
 [y(Cl('s',{d:1.5,side:.4}),{c:[0,0,0,'hold','mad'],s:[2.4,1.1,.2,'fall','7o',{y:3}]})],
 [y(Cl('s',{side:.1}),{s:[0,3,0,'fall','7o',{y:2}]},{word:'NICE WEATHER\nTODAY!',wc:'#8fd0ff'})],
 [base(W([-4,0,-4],{d:24,h:5}),{c:[-9,-7,0,'kick','mad']},{sw:{c:'r'},fx:[['flash']]}),base(M('c',{side:.5}),{c:[-6,-4,.6,'walk','mad',{to:[0,-2]}],s:[-3.6,-3,.6,'fall','7o',{y:3,to:[2.4,-1]}]},{sw:{c:'r'}})],
 [base(Cl('c',{side:.4,d:1.4}),{c:[2,-2,.9,'point','mad'],s:[5,-2,-.4,'fall','7a',{y:3}]},{sw:{c:'r'}})],
 [base(Hi('s',{side:-.3,d:1.1}),{c:[2,-2,1.3,'reach','mad'],s:[5,-2,0,'fall','7o',{y:2.4}]},{word:'3'}),base(Cl('s',{d:1.3}),{c:[2,-2,1.3,'reach','mad'],s:[5,-2,0,'fall','7o',{y:2.4}]},{sw:{c:'r'},word:'2...'}),base(X([14,11,9],[5,2,-2],[10,9,5],[5,1,-2]),{c:[2,-2,1.3,'reach','mad'],s:[5,-2,0,'fall','7o',{y:2.4}],t:[-5,4,1.9,'run','scared',{to:[0,1]}]},{word:'?!'})],
];
// ================= EPISODE 2
const chase=(t)=>({c:[2,-2,1.3,'reach','mad'],s:[5,-2,0,'fall','7o',{y:2.4}],...t});
const street=(cam,a,o={})=>S(cam,a,{p:{},...o});
const ep2=[
 [base(X([12,10,12],[4,3,-2],[9,7,6],[4.5,3,-2]),chase(),{sw:{c:'r'}}),base(Cl('s',{d:1.4}),chase(),{word:'50 FEET!'})],
 [base(M('c',{d:1.2}),chase(),{card:'rule1'})],
 [y(W([0,0,0],{d:17,h:2,ty:5}),{m:[-2.4,2,PI/3,'point'],g:[2.6,2,-PI/3,'point']},{p:{...yard,horseshoe:[0,3.4,2,0,0,0,1.3]},card:'rule2',fx:[['swap','m','g']]})],
 [y(M('t',{side:.5,d:1.25}),{t:[-2,2,.7,'idle','look'],s:[2,3,-.4]}),y(Lo('s'),{s:[0,3,0]},{fx:[['aura','s','#35b8ff']]})],
 [y(Cl('s',{d:1.3}),{s:[0,3,0]},{dusk:1,word:'WHO IS\nINSIDE?'})],
 [base(Cl('s',{d:1.1,side:-.2}),chase(),{word:'NICE WEATHER\nTODAY!',wc:'#8fd0ff'})],
 [base(Hi('s',{d:1.2}),chase())],
 [base(W([0,0,0],{d:22,h:4}),{c:[2,-2,1.3,'reach','mad'],s:[5,-2,0,'fall','7o',{y:2.4}],t:[-9,2,1.9,'slide','mad',{to:[.5,-1.4]}]},{sw:{c:'r'},fx:[['dust','t',3]]})],
 [base(M('c',{side:-.2,d:1.3}),{c:[1,-2,0,'fall','shock'],s:[2,-1,0,'fall','7o',{y:4,toy:2.6,to:[-6,2]}],t:[3,0,-.8,'slide','smile']},{sw:{c:'r'},word:'PLOP!'})],
 [base(Lo('c'),{c:[0,-2,0,'fight','mad']},{sw:{c:'r'}}),base(Cl('c'),{c:[0,-2,0,'point','mad']},{sw:{c:'r'}})],
 [base(M('c',{side:.5}),{c:[1,-7,PI-.5,'up','mad',{bare:'r'}]},{sw:{c:'r'}})],
 [base(X([8,7,2],[2,6,-10],[4,6.5,-1],[2,6,-10]),{c:[.4,-7.6,PI-.3,'up','mad',{bare:'r'}]},{word:'DING!'})],
 [base(M('c',{side:-.9,d:1.25}),{c:[1,-7.4,.4,'jolt','shock',{bare:'r'}]},{fx:[['zap',[2,6,-10],'c'],['bolt',[2,6,-10],[-14,14,-8]]]})],
 [base(M('m',{side:.3}),{m:[1,-7,PI-.2,'up','normal',{bare:'r'}]},{ghost:1})],
 [base(Lo('m'),{m:[0,-2,0,'run','smile']},{ghost:1,sw:{m:'m'},word:'MAYA\nSPRINTER'})],
 [base(M('c',{d:1.2}),{c:[0,-4,0,'jolt','shock'],m:[3.2,-6.5,-.4,'jolt','shock']},{fx:[['swap','c','m']],set:'basement'}),base(W([0,0,0],{d:22}),{c:[-4,-3,.3,'jolt','shock'],m:[5,-3,-.3,'jolt','shock']},{fx:[['swap','c','m']]})],
 [base(M('c',{side:.3,d:1.1}),{c:[0,0,0,'cry','sad']},{sw:{c:'m'}})],
 [base(M('m',{d:1.05,side:.2}),{m:[-3,-3,.3,'fight','mad']},{sw:{m:'r'},fx:[['aura','m','#e8364a']]})],
 [base(Cl('m',{side:.4}),{m:[0,0,0,'flex','happyclosed']},{sw:{m:'r'}})],
 [base(W([0,0,0],{d:23,h:5}),{m:[8,3,-PI/2,'run','mad',{to:[-8,-5]}],s:[-6,2,0,'idle','7o',{y:2.6,to:[-10,-7],t0:.4}]},{sw:{m:'r'},fx:[['dust','m',5]],word:'ZOOM!'})],
 [street(X([3,12,44],[-3,7,0],[1,9,32],[-4,8,0]),{m:[4,26,PI,'run','mad',{to:[-2,6]}],s:[2.6,25,PI,'fall','7o',{y:3,to:[-3.4,5]}]},{p:{},sw:{m:'r'}})],
 [S(X([20,100,34],[0,70,0],[14,84,24],[0,68,0]),{s:[0,8,0,'fall','7o',{y:2}]},{set:'roof',p:{},word:'CRASH?!'}),street(Lo('t'),{t:[0,4,0,'idle','shock',{q:{hx:-.45}}]})],
 [street(M('t',{side:1.1,d:1.2}),{t:[0,22,PI,'kick','mad',{y:.8,to:[0,4],q:{bob:.1}}]},{p:{},fx:[['dust','t',3]]}),street(X([6,4,16],[0,3,4],[7,5,8],[0,3,-6]),{t:[0,14,PI,'idle','mad',{y:.8,to:[0,-10]}]},{p:{}})],
 [S(X([10,7,11],[-2,1,0],[8,8,9],[1,4,0]),{m:[-7,3,PI/2,'run','mad',{toy:4,to:[3,2]}],s:[-8.4,3,PI/2,'fall','7o',{y:2,toy:6,to:[1.6,2]}]},{set:'stairs',p:{},sw:{m:'r'}})],
];
// ================= EPISODE 3: stairwell and roof
const st=room('stairs',{turn:[5,2.6,-1]});
const rf=(p={})=>(cam,a,o={})=>S(cam,a,{set:'roof',p:{turn:[-7,2.8,-6],lever:[7.5,0,-6],toolbox:[5,0,2],...p},...o});
const R=rf();
const ep3=[
 [st(X([9,3,12],[-2,1,0],[9,9,11],[1,5,0]),{m:[-8,3,PI/2,'run','mad',{toy:4,to:[2,2]}],s:[-9.4,3,PI/2,'fall','7o',{y:2,toy:6,to:[.6,2]}]},{sw:{m:'r'}}),st(Cl('m',{d:1.4,side:.6}),{m:[-2,2,.3,'run','mad'],s:[-3.6,2,.3,'fall','7o',{y:2}]},{sw:{m:'r'}})],
 [st(M('m',{d:1.3}),{m:[0,1,0,'fight','mad']},{card:'rule1'})],
 [y(W([0,0,0],{d:17,h:2,ty:5}),{t:[-2.4,2,PI/3,'point'],c:[2.6,2,-PI/3,'point']},{p:{...yard,horseshoe:[0,3.4,2,0,0,0,1.3]},card:'rule2',fx:[['swap','t','c']]})],
 [st(M('m',{side:-.4,d:1.1}),{m:[0,1,-.3,'idle','mad'],s:[-1.8,1.6,0,'fall','7a',{y:2}]},{sw:{m:'r'}})],
 [st(Cl('s',{d:1.3}),{m:[0,1,0,'idle','mad'],s:[-1.9,2,0,'fall','7a',{y:2}]},{word:'NEVER\nTOUCHED'})],
 [st(Cl('s',{d:1.2,side:-.3}),{s:[0,2,0,'idle','7a']},{word:'MONSTER?\nALIEN?',fx:[['aura','s','#8a5cff']]})],
 [st(Cl('s',{d:1.1,side:.3}),{m:[1.9,1,0,'idle','mad'],s:[0,2,0,'fall','7o',{y:2}]},{word:'NICE WEATHER\nTODAY!',wc:'#8fd0ff'})],
 [st(X([11,6,12],[-4,0,1],[8,8,9],[0,4,1]),{t:[-9,3,PI/2,'run','mad',{toy:4,to:[0,2]}]}),st(Lo('t'),{t:[0,2,.2,'run','mad']})],
 [st(X([-3,8,13],[3,3,-1],[0,6,11],[4,2.8,-1]),{m:[-3,.5,PI/2,'run','mad',{to:[1.7,-.3]}],s:[-4.6,.8,PI/2,'fall','7o',{y:2,to:[.8,0]}]},{sw:{m:'r'},word:'BLOCKED!'})],
 [st(Cl('m',{side:-.7,d:1.5}),{m:[2.4,-1,PI/2,'reach','mad',{bare:'r'}]},{sw:{m:'r'}})],
 [st(M('m',{side:-.5,d:1.3}),{m:[2.4,-1,.2,'jolt','shock',{bare:'r'}]},{fx:[['zap',[5,3,-1],'m'],['bolt',[5,3,-1],[-12,12,6]]]})],
 [st(M('j',{side:.3}),{j:[2.4,-1,PI/2,'fight','normal',{bare:'r'}]},{ghost:1,sw:{j:'j'}}),st(Lo('j'),{j:[0,0,0,'kick','smile']},{ghost:1,word:'OFFICER\nJENNY'})],
 [st(Cl('m',{d:1.3}),{m:[1,0,0,'jolt','shock',{bare:'r'}]},{fx:[['aura','m','#c46bff'],['bolt','m',[0,13,-4]]]})],
 [st(Hi('m',{d:1}),{m:[0,1,0,'cry','shock']},{sw:{m:'j'}})],
 [st(Lo('j',{d:1.1}),{j:[1.6,.4,-.2,'idle','mad',{y:.2}],m:[-2.6,2.4,.6,'sit','shock']},{sw:{j:'r',m:'j'},fx:[['aura','j','#e8364a']]}),st(Cl('j'),{j:[2,0,0,'flex','mad']},{sw:{j:'r'}})],
 [st(M('j',{side:.3}),{j:[0,1,0,'cheer','happyclosed']},{sw:{j:'r'}}),st(M('j',{side:-.6}),{j:[0,1,-.3,'fight','mad']},{sw:{j:'r'},word:'HI-YA!'})],
 [st(Lo('j'),{j:[1,0,0,'fight','mad']},{sw:{j:'r'}})],
 [R(W([0,0,0],{d:26,h:9}),{j:[0,3,PI,'fight','mad'],s:[0,0,0,'walk','7a',{to:[0,-6.5]}]},{sw:{j:'r'}}),R(Cl('s',{d:1.5,side:.5}),{s:[0,-5,0,'walk','7a',{to:[0,-7]}]},{word:'THE EDGE!'})],
 [R(M('t',{side:.3}),{t:[-4,4,.5,'fight','mad'],j:[1,-2,0,'fight','mad']},{sw:{j:'r'}})],
 [R(Lo('j'),{j:[0,-2,0,'cheer','happyclosed'],s:[0,-6.5]},{sw:{j:'r'}}),R(Cl('j',{side:-.4}),{j:[0,-2,0,'point','mad'],s:[0,-6.5]},{sw:{j:'r'},p:{toolbox:[2.6,0,0,0,1.5]}})],
 [R(X([12,77,6],[0,73,-5],[9,75,-1],[0,72.5,-6]),{j:[0,-4.2,PI,'kick','mad'],s:[0,-7,0,'cower','7o']},{sw:{j:'r'},word:'KICK!'}),R(Cl('s',{d:1.5,side:-.45}),{j:[2.4,-5,PI+.5,'kick','mad'],s:[0,-7,0,'cower','7o']},{word:'TO BE\nCONTINUED...'})],
];
// ================= EPISODE 4: roof showdown (Rex is in Jenny's body)
const rj={sw:{j:'r'}};
const rx=(cam,a,o={})=>R(cam,a,{...rj,...o});
const kickA={j:[0,-1.6,PI,'kick','mad'],s:[0,-4.6,0,'idle','7o']};
const pin={t:[0,0,0,'lie','scared'],j:[0,1.8,PI,'kneel','mad']};
const held={j:[0,0,0,'up','mad',{bare:'r'}],s:[2.3,.6,-.3,'fall','7o',{y:2.6}]};
const ep4=[
 [rx(W([0,0,-3],{d:19,h:5}),kickA,{fx:[['dust','j',2]]}),rx(Cl('s',{d:1.25,side:-.95}),kickA,{word:'2 SECONDS!'})],
 [rx(M('s',{d:1.2,side:-.4}),kickA,{card:'rule1'})],
 [y(W([0,0,0],{d:17,h:2,ty:5}),{t:[-2.4,2,PI/3,'point'],c:[2.6,2,-PI/3,'point']},{p:{...yard,horseshoe:[0,3.4,2,0,0,0,1.3]},card:'rule2',fx:[['swap','t','c']]})],
 [R(Cl('s',{d:1.2}),{s:[0,0,0,'idle','7a']},{fx:[['aura','s','#35b8ff']]}),R(M('t',{side:.6,d:1.2}),{t:[-2,2,.7,'idle','look'],s:[1.6,1,-.3,'wave','7a']})],
 [R(Lo('s'),{s:[0,0,0,'idle','7o']},{dusk:1,word:'MONSTER?',fx:[['aura','s','#8a5cff']]})],
 [R(Cl('s',{side:.1}),{s:[0,-2,0,'wave','7o']},{word:'NICE WEATHER\nTODAY!',wc:'#8fd0ff'})],
 [rx(Hi('s',{d:1.1}),kickA),rx(Lo('j',{d:1.1}),kickA)],
 [rx(X([13,7,8],[-1,2.5,-1],[10,5,7],[0,2,-2]),{t:[-8,-1,PI/2,'run','mad',{to:[-1.6,-2]}],j:[1,-2,0,'kick','mad'],s:[1,-6,0,'idle','7o']}),rx(M('t',{side:.8}),{t:[-2.6,-2,PI/2,'slide','mad',{y:1,to:[0,-2]}],j:[1.2,-2,0,'jolt','shock']},{word:'TACKLE!'})],
 [rx(W([0,0,0],{d:17,h:6}),{j:[1,-1,0,'fall','shock',{y:2,to:[3,0],toy:0}],t:[-3,0,PI/2,'kneel','shock']},{fx:[['burst',[3,.5,0],.9]],word:'THUD!'})],
 [rx(Hi('t',{d:1.05}),pin),rx(Cl('j',{side:.6,d:1.2}),pin)],
 [rx(Lo('j',{d:.9}),pin)],
 [rx(W([0,0,0],{d:18,h:4}),held),rx(Cl('s',{d:1.5,side:-.3}),held,{word:'GRAB!'})],
 [rx(M('j',{side:.2,d:1.15}),held),rx(Cl('j',{side:-.3}),held)],
 [rx(Cl('j',{side:-.7,d:1.2}),{...held,j:[0,0,.3,'reach','smile',{bare:'r'}]})],
 [R(Cl('s',{d:1.3}),{s:[0,0,0,'idle','7a']},{dusk:1,word:'FOREVER?!',fx:[['aura','s','#ff2d3c']]})],
 [rx(M('s',{side:.7,d:1.1}),held,{word:'1...'}),rx(Cl('j',{side:-1,d:1.1}),held,{word:'2...'})],
 [rx(Cl('t',{d:1.2}),{t:[-2,2,.5,'idle','shock'],j:[1.6,-1,-.2,'up','mad',{bare:'r'}],s:[3.6,-.8,0,'fall','7o',{y:2.6}]})],
 [rx(M('t',{side:.3,d:.9}),{t:[-1.6,1,.2,'up','mad',{bare:'r'}]},{word:'RIP!'})],
 [rx(W([1,0,0],{d:19,h:4}),{t:[-6,1,PI/2,'run','mad',{to:[-.6,.2]}],j:[2,0,0,'up','mad',{bare:'r'}],s:[3.4,.2,0,'fall','7o',{y:2.6}]},{word:'SEVEN!!'}),rx(M('s',{side:-.6}),{t:[0,.4,PI/2,'reach','mad',{bare:'r'}],j:[1.6,-1.6,0,'up','shock',{bare:'r'}],s:[3,.2,-.2,'fall','7o',{y:2}]})],
 [rx(M('s',{side:.5,d:.9}),{t:[.3,.3,PI/2,'reach','mad',{bare:'r'}],s:[2.6,.2,-.4,'fall','7o',{y:1.6}]},{word:'SLAP!',fx:[['zap','t','s'],['aura','s','#35e0ff']]})],
];
// ================= EPISODE 5: Tobi inside Seven, Seven inside Tobi
const swp={t:[-2.4,0,.5,'idle','smile'],s:[2,0,-.5,'idle','7o']};
const sw5=(cam,a,o={})=>R(cam,a,{sw:{t:'s',s:'t',j:'r'},...o});
const ep5=[
 [R(M('t',{side:.5,d:1.1}),{t:[-1.4,0,PI/2,'reach','shock',{bare:'r'}],s:[1.6,0,0,'idle','7o']},{fx:[['aura','s','#35e0ff'],['bolt','s','t']]}),R(W([0,0,0],{d:18,h:4}),{t:[-2,0,.3,'jolt','shock',{bare:'r'}],s:[2,0,-.3,'jolt','7o']},{fx:[['swap','t','s'],['flash']]})],
 [R(M('t',{d:1.2}),{t:[0,0,0,'jolt','shock',{bare:'r'}]},{card:'rule1'})],
 [R(Lo('s'),{s:[0,0,0,'idle','7a']},{word:'? ? ?'})],
 [R(Cl('s',{d:1.6}),{s:[0,0,0,'jolt','7o']},{fx:[['flash'],['aura','s','#35e0ff']]})],
 [R(X([0,1.2,4],[0,6,-9],[0,1.4,3],[0,8,-9],70),{},{hud:1})],
 [R(X([0,2.6,5],[-6,3,-6],[0,2.6,5],[6,3,-6],62),{j:[5,-4,-.6,'idle','shock']},{sw:{j:'r'},hud:1})],
 [R(Cl('s',{d:1.1,side:.2}),{s:[0,0,0,'reach','7o']},{word:'PINCERS?!'}),R(M('s',{side:-.5,d:.9}),{s:[0,0,0,'up','7o']})],
 [R(Cl('s',{d:1.4}),{s:[0,0,0,'jolt','7o']},{word:'I AM SEVEN?!',sw:{s:'t'}})],
 [y(M('s',{side:.3,d:1.2}),{s:[-5,2,PI/2,'walk','7a',{to:[2,2]}]},{ghost:1,sw:{s:'s'}}),R(M('s',{d:1.1}),{s:[0,0,0,'idle','7o']},{sw:{s:'t'},word:'SEVEN DID!'})],
 [sw5(Cl('s',{side:-.2,d:1.3}),{s:[0,0,0,'jolt','7o']},{word:'BZZT!'})],
 [sw5(Cl('s',{side:.1}),{s:[0,0,0,'wave','7o']},{word:'NICE WEATHER\nTODAY!',wc:'#8fd0ff'})],
 [sw5(M('t',{d:1.1}),{t:[-1,0,.2,'idle','smile',{y:-1.5,toy:0}],s:[3,2,-.6,'idle','7o']})],
 [sw5(M('t',{side:.4}),{t:[0,0,0,'idle','smile',{q:{tilt:.14}}],s:[3.4,1,-.7,'idle','7o']},{fx:[['aura','t','#35b8ff']]})],
 [sw5(Cl('t',{d:1.4}),{t:[0,0,0,'up','smile',{bare:'lr',q:{ra:-1.7,la:-1.7}}]}),sw5(Hi('t',{d:1}),{t:[0,0,0,'up','smile',{bare:'lr',q:{ra:-1.9,la:-1.9}}]},{word:'WOW!'})],
 [sw5(Cl('t',{side:.6,d:1.1}),{t:[0,0,0,'idle','happyclosed',{q:{ra:-2.2,ras:-.25}}]})],
 [sw5(M('j',{side:.3}),{j:[5,-4,-.3,'idle','shock',{to:[7,-5.5]}],t:[-4,1,1,'idle','smile']})],
 [sw5(Cl('j',{d:1.2}),{j:[5,-3,-.3,'fight','shock']})],
 [sw5(Cl('t',{side:-.2,d:1.2}),{t:[0,0,.4,'idle','smile']}),sw5(M('t',{side:.7,d:1.2}),{t:[-2,1,1.2,'idle','happyclosed'],j:[4,-2,-1.1,'idle','shock']})],
 [sw5(M('t',{d:1.1}),{t:[0,0,0,'wave','smile'],j:[4,-3,-.7,'idle','shock']})],
 [sw5(X([-2,6,9],[5,2,-5],[1,5,5],[7,2.6,-6]),{j:[1,-1,2.2,'walk','mad',{to:[5,-3.5]}],t:[-5,2,1.8,'idle','smile']})],
 [sw5(Lo('j'),{j:[4,-3,.4,'point','mad']},{p:{turn:[-7,2.8,-6],lever:[7.5,0,-6]}}),sw5(M('j',{side:-.8}),{j:[3,-4.5,2,'run','mad',{to:[6,-5.8]}]},{word:'DARK!'})],
 [sw5(M('j',{side:-.9,d:.9}),{j:[5.9,-6,PI/2,'reach','mad',{bare:'r'}]},{word:'GRAB!',fx:[['zap',[7.5,73.3,-6],'j']]})],
];
// ================= EPISODE 6: finale
const gm=room('gym',{});
const sun=(cam,a,o={})=>R(cam,a,{sw:{t:'s',s:'t'},p:{turn:[-7,2.8,-6]},...o});
const edge={t:[0,-5.5,PI,'idle','smile'],s:[0,0,PI,'walk','7o',{to:[0,-2.5]}]};
const face={t:[-1.6,0,PI/2,'kneel','smile'],s:[1.6,0,-PI/2,'idle','7o']};
const mop=(cam,o={})=>gm(cam,{r:[0,0,0,'reach','sad',{q:{ra:-1.1,la:-1.1,lean:.2}}]},{p:{mop:[.9,3,1.8,0,.35,.25]},...o});
const ep6=[
 [R(X([14,8,6],[6,3,-5],[11,6,2],[7,4,-6]),{j:[5.9,-6,PI/2,'jolt','shock',{bare:'r'}]},{sw:{j:'r'},fx:[['zap',[7.5,73.3,-6],'j'],['bolt',[7.5,73.3,-6],[12,95,-16]]]}),R(Cl('j',{d:1.3}),{j:[5.9,-6,.4,'jolt','shock',{bare:'r'}]},{sw:{j:'r'},fx:[['aura','j','#c46bff'],['flash']]})],
 [R(M('j',{d:1.2}),{j:[2,-3,0,'jolt','shock']},{sw:{j:'r'},card:'rule1'})],
 [R(M('g',{side:-.9,d:1.1}),{g:[5.9,-6,PI/2,'reach','smile',{bare:'r'}]},{ghost:1,sw:{g:'g'},word:'GRANDPA JOE'})],
 [R(W([0,0,0],{d:21,h:5}),{g:[-4,0,.4,'jolt','shock'],j:[4,-3,-.4,'jolt','shock']},{sw:{g:'g',j:'r'},fx:[['swap','j','g']]}),R(Cl('g',{d:1.3}),{g:[-4,0,.3,'jolt','shock']},{sw:{g:'r'},fx:[['aura','g','#e8364a']]})],
 [R(M('g',{side:.4}),{g:[0,0,0,'cry','sad']},{sw:{g:'r'}})],
 [R(Cl('g',{d:1.2,side:-.3}),{g:[0,0,0,'sit','closed']},{sw:{g:'r'},word:'ZZZ...'})],
 [R(M('g',{side:.5,d:1.3}),{g:[-2.6,0,.5,'sit','closed'],j:[2,0,-.2,'idle','smile']},{sw:{g:'r',j:'g'}}),R(Lo('j'),{j:[0,0,0,'kick','happyclosed']},{sw:{j:'g'},word:'HI-YA!'})],
 [R(W([0,0,0],{d:24,h:8}),{t:[-4,2,.4,'point','normal'],j:[0,-1,0,'idle','smile'],g:[4,1,-.4,'idle','closed'],s:[0,4,0,'idle','7a']},{sw:{g:'r',j:'g'},word:'SWAP BACK!'})],
 [R(M('j',{side:-.9,d:1.1}),{j:[5.9,-6,PI/2,'reach','normal',{bare:'r'}],g:[5.9,-3.6,PI/2+.5,'reach','closed',{bare:'r'}]},{word:'LEVER',fx:[['zap','j','g']]}),R(M('c',{side:.4,d:1.1}),{c:[-3.4,-2.6,-.6,'reach','normal',{bare:'r'}]},{word:'TURNSTILE',fx:[['aura','c','#35e0ff']]}),base(M('m',{side:.3}),{m:[1,-7,PI-.2,'up','normal',{bare:'r'}]},{word:'FIRE BELL',fx:[['aura','m','#35e0ff']]}),y(M('r',{side:.6}),{r:[2.4,-1.4,.3,'reach','shock',{bare:'r'}]},{word:'BIKE RACK',fx:[['aura','r','#35e0ff']]})],
 [mop(M('r',{d:1.2,side:.3}),{sw:{r:'r'}}),mop(Cl('r',{side:-.4}),{word:'ONE MONTH!'})],
 [sun(X([0,75,5],[0,71,-1],[0,74.6,3.6],[0,71,-1],58),{s:[0,0,0,'reach','7o'],t:[3,-5,PI,'idle','smile']})],
 [sun(M('s',{d:1.1}),{s:[0,0,0,'up','7o']},{card:'rule2'})],
 [sun(Lo('s'),{s:[0,4,PI,'walk','7o',{to:[0,-2]}]})],
 [sun(W([0,0,-4],{d:20,h:3}),edge,{dusk:1}),sun(M('t',{side:PI-.3,d:1.1}),edge,{dusk:1})],
 [sun(Cl('t',{side:.15,d:1}),{t:[0,0,0,'idle','smile']},{dusk:1,fx:[['tear','t']]})],
 [sun(Cl('t',{side:-.5,d:1.3}),{t:[0,0,0,'reach','happyclosed',{bare:'r'}]},{dusk:1,fx:[['leaf','t']]})],
 [sun(M('s',{side:.5}),{s:[1.2,0,-.9,'reach','7a'],t:[-2.4,0,PI/2,'idle','smile']},{dusk:1})],
 [sun(M('t',{side:.3,d:1.2}),face,{dusk:1})],
 [sun(M('s',{side:-.2,d:1}),{t:[-1.2,0,PI/2,'kneel','smile',{q:{ra:-1.5},bare:'r'}],s:[1.2,0,-PI/2,'idle','7o']},{dusk:1})],
 [sun(M('s',{d:1.1}),{t:[-1.2,0,PI/2,'kneel','happyclosed',{q:{ra:-1.5},bare:'r'}],s:[1.2,0,-PI/2,'jolt','7o']},{fx:[['aura','s','#35e0ff'],['swap','s','t'],['flash']]})],
 [R(Cl('t',{d:1.3}),{t:[0,0,0,'up','shock',{bare:'lr',q:{ra:-1.8,la:-1.8}}],s:[3,0,-.5,'idle','7a']},{fx:[['flash']]}),R(M('t',{side:.4}),{t:[0,0,0,'cheer','happyclosed'],s:[3,0,-.5,'idle','7a']},{word:'I AM BACK!'})],
 [R(Cl('s',{d:1.4}),{s:[0,0,0,'idle','7a']},{word:'BEEP!',wc:'#8fd0ff'})],
 [R(Cl('s',{side:.2}),{s:[0,0,0,'wave','7a']},{word:'NICE WEATHER\nTODAY!',wc:'#8fd0ff'})],
 [R(M('t',{side:.3,d:1}),{t:[-1.2,0,.4,'grab','happyclosed'],s:[.8,.8,-.3,'cheer','7a']})],
 [R(Cl('t',{side:0,d:1.3}),{t:[0,0,0,'idle','smile'],s:[2.2,-1,-.3,'wave','7a']})],
 [R(Cl('t',{side:0,d:1}),{t:[0,0,0,'wave','happyclosed'],s:[1.9,-.6,-.3,'wave','7a']},{word:'THE END 😄'})],
];
export default {1:ep1,2:ep2,3:ep3,4:ep4,5:ep5,6:ep6};
