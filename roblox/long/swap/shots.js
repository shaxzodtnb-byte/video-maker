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
 [base(M('c',{d:1.2}),{c:[0,-4,0,'jolt','shock']},{fx:[['swap','c','m']],set:'basement'}),base(W([0,0,0],{d:22}),{c:[-4,-3,.3,'jolt','shock'],m:[5,-3,-.3,'jolt','shock']},{fx:[['swap','c','m']]})],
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
 [st(X([-3,8,13],[3,3,-1],[0,6,11],[4,2.8,-1]),{m:[-3,.5,PI/2,'run','mad',{to:[2.4,-.6]}],s:[-4.6,.8,PI/2,'fall','7o',{y:2,to:[.8,0]}]},{sw:{m:'r'},word:'BLOCKED!'})],
 [st(Cl('m',{side:-.7,d:1.5}),{m:[2.4,-1,PI/2,'reach','mad',{bare:'r'}]},{sw:{m:'r'}})],
 [st(M('m',{side:-.5,d:1.3}),{m:[2.4,-1,.2,'jolt','shock',{bare:'r'}]},{fx:[['zap',[5,3,-1],'m'],['bolt',[5,3,-1],[-12,12,6]]]})],
 [st(M('j',{side:.3}),{j:[2.4,-1,PI/2,'fight','normal',{bare:'r'}]},{ghost:1,sw:{j:'j'}}),st(Lo('j'),{j:[0,0,0,'kick','smile']},{ghost:1,word:'OFFICER\nJENNY'})],
 [st(Cl('m',{d:1.3}),{m:[1,0,0,'jolt','shock',{bare:'r'}]},{fx:[['aura','m','#c46bff'],['bolt','m',[0,13,-4]]]})],
 [st(Hi('m',{d:1}),{m:[0,1,0,'cry','shock']},{sw:{m:'j'}})],
 [st(Lo('j',{d:1.1}),{j:[5,-2,-.2,'idle','mad',{y:.2}],m:[-2,2,.6,'sit','shock']},{sw:{j:'r',m:'j'},fx:[['aura','j','#e8364a']]}),st(Cl('j'),{j:[2,0,0,'flex','mad']},{sw:{j:'r'}})],
 [st(M('j',{side:.3}),{j:[0,1,0,'cheer','happyclosed']},{sw:{j:'r'}}),st(M('j',{side:-.6}),{j:[0,1,-.3,'fight','mad']},{sw:{j:'r'},word:'HI-YA!'})],
 [st(Lo('j'),{j:[1,0,0,'fight','mad']},{sw:{j:'r'}})],
 [R(W([0,0,0],{d:26,h:9}),{j:[0,3,PI,'fight','mad'],s:[0,0,0,'walk','7a',{to:[0,-6.5]}]},{sw:{j:'r'}}),R(Cl('s',{d:1.5,side:.5}),{s:[0,-5,0,'walk','7a',{to:[0,-7]}]},{word:'THE EDGE!'})],
 [R(M('t',{side:.3}),{t:[-4,4,.5,'fight','mad'],j:[1,-2,0,'fight','mad']},{sw:{j:'r'}})],
 [R(Lo('j'),{j:[0,-2,0,'cheer','happyclosed'],s:[0,-6.5]},{sw:{j:'r'}}),R(Cl('j',{side:-.4}),{j:[0,-2,0,'point','mad'],s:[0,-6.5]},{sw:{j:'r'},p:{toolbox:[2.6,0,0,0,1.5]}})],
 [R(X([12,77,6],[0,73,-5],[9,75,-1],[0,72.5,-6]),{j:[0,-4.2,PI,'kick','mad'],s:[0,-7,0,'cower','7o']},{sw:{j:'r'},word:'KICK!'}),R(Cl('s',{d:1.5,side:.3}),{j:[2.4,-5,PI+.5,'kick','mad'],s:[0,-7,0,'cower','7o']},{word:'TO BE\nCONTINUED...'})],
];
export default {1:ep1,2:ep2,3:ep3};
