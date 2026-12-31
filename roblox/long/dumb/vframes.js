// 9:16 versions of the shots used in the Shorts: lens per shot (VX) and changed blocking
import O from './shots.js';
const LP={acc:['pot']},A=(id,j,a)=>Object.assign(O[id][j].a,a),cam=(id,j,...c)=>{O[id][j].cam=c};
delete O.open0[0].a.y;delete O.open0[0].a.z;
A('open0',1,{w:[-2.6,-8,.2,'cheer','happyclosed'],l:[4.1,-8,-.3,'cheer','happyclosed',LP]});
cam('open3',0,'x',[0,11,13],[0,5.8,-8],[0,11,11],[0,5.8,-8]);O.open3[0].a={p:[-4.8,-4.4,.35,'clap','smile']};
cam('open3',1,'x',[0,11,11],[0,5.8,-8],[0,11,9.6],[0,5.9,-8]);O.open3[1].a={p:[-4.6,-4.4,.35,'clap','happyclosed'],l:[4.6,-4.4,-.35,'clap','happyclosed',LP]};
O.test7[0].a={g:[-3.7,-3.4,.2,'idle','flat',{y:.9}],h:[3.7,-3.4,-.2,'idle','flat',{y:.9}]};cam('test7',0,'x',[1.5,5,13],[0,7.6,-8],[-1.5,5,12],[0,7.6,-8]);
cam('test13',0,'x',[0,6.4,4],[0,8.4,-10],[0,6.6,2.8],[0,8.4,-10]);
cam('test17',0,'x',[0,5.6,10],[0,8,-8],[0,5.6,9],[0,8,-8]);cam('test17',1,'c','t',{side:-.2});O.test17[1].p={};delete O.test17[1].scr;A('test17',1,{t:[0,1,0,'idle','look']});
A('night1',0,{t:[-2,-5,.3,'idle','look',{y:2}]});A('night4',0,{t:[-2,-5,.4,'idle','shock',{y:2}]});
delete O.town3[0].a.z;delete O.night8[0].a.p;delete O.night8[0].a.d;delete O.factory23[0].word;A('night23',0,{b:[-4.7,-2,.5,'nod','closed'],d:[4.7,-2,-.5,'nod','closed'],p:[-2.4,-4.6,.2,'nod','closed'],l:[2.4,-4.6,-.2,'nod','closed']});
cam('town3',1,'w',[-2.4,0,-1],{d:15,h:4,dx:.6});
cam('town10',0,'w',[-3.7,0,0],{d:13,h:3.4,ty:2.2,dx:.4});
O.factory16[0].word='IT READS MINDS';
cam('seven2',0,'m','s',{side:-.25,d:1.1});
// Shorts 4-6
delete O.plan5[1].a.w;delete O.town12[0].a.h;delete O.town14[0].a.g;delete O.seven14[1].a.h;delete O.seven17[0].ducks;delete O.end2[0].a.t;
A('town12',0,{g:[-3.2,-.8,.1,'idle','flat']});A('town15',0,{y:[-3.9,-2.4,.4,'clap','smile',{acc:['cone']}],l:[3.9,-2.4,-.4,'clap','smile',LP]});
O.town16[0].p={toaster:u=>[2.9+.5*Math.sin(u*5),7.4+.4*Math.sin(u*7),.4,-.4+.5*Math.sin(u*4),0,.15*Math.sin(u*6),.85]};O.factory10[1].p={toaster:[3.5,7.2,.4,-.3,0,0,.85]};
cam('town13',0,'x',[-1.6,6.4,5],[-1.9,6.4,-4.6],[-1.8,6.8,2.6],[-1.9,6.9,-4.6]);
A('factory3',0,{g:[-4,-1.6,.1,'idle','flat'],h:[4,-1.6,-.1,'idle','flat']});A('factory12',0,{g:[-3.5,-6,.2,'idle','flat'],h:[3.5,-6,-.2,'idle','flat']});
cam('seven15',1,'x',[-6,5.4,7.6],[.6,4.8,-5],[-5,5.6,6],[.8,4.8,-5]);A('seven15',1,{m:[2.6,-3.0,Math.PI,'push','mad']});A('seven15',2,{m:[3.1,-3.0,Math.PI,'push','mad']});
export const VX={plan3_0:{k:2,px:5},plan5_1:{k:1.75},plan8_0:{k:1.8},plan9_0:{k:1.75,px:8},plan11_0:{k:2},factory0_1:{k:1.95,px:5},factory2_0:{k:1.85},factory3_0:{k:1.85},town12_0:{k:1.65},town13_0:{k:1.15},town13_1:{k:1.8,px:-9},town15_0:{k:1.7},town16_0:{k:1.8,px:7},factory10_1:{k:1.85,px:8},factory12_0:{k:1.75},
 seven11_0:{k:2.3},seven13_0:{k:2.1},seven15_1:{k:1.6},seven15_2:{k:1.8,px:3},seven17_0:{k:1.85,px:8},town20_0:{k:1.75,px:-6},town21_1:{k:2},factory9_0:{k:1.7,px:-5},end2_1:{k:1.8,px:-7},
 open3_0:{k:1.9},open3_1:{k:2},test7_0:{k:1.7,py:-6},test11_0:{py:-5},test14_0:{py:-4},test16_0:{py:-4},test12_0:{k:1.8},test13_0:{k:1.7,py:-4},test17_0:{k:1.7,py:-4},test17_1:{k:1.5},
 night1_0:{k:1.65,px:-3},night4_0:{k:1.65,px:-3},town3_0:{k:1.95},town3_1:{k:1.85},town7_0:{k:1.7,px:6},town8_1:{k:1.75,px:7},town10_0:{k:1.8},town11_0:{k:1.75,px:7},night8_0:{k:1.65},night12_0:{k:1.7,px:5},night17_0:{k:1.6,py:7},night18_0:{k:1.6,py:7},
 night21_0:{k:1.75,px:7},night22_0:{k:1.8,px:-8},night23_0:{k:1.85},factory16_0:{k:2.2,py:12},factory19_1:{k:1.85,px:9},factory23_0:{k:1.6},seven0_0:{k:1.85,px:8},seven2_0:{k:1.85,px:-7},seven5_0:{k:1.6,py:5},seven6_0:{k:1.85,px:-8}};
O.night16.pop();
cam('factory16',0,'x',[0,4,6],[0,6.4,-10],[0,4.1,5.2],[0,6.4,-10]);
cam('factory3',0,'x',[0,5,18],[0,9,-12],[0,4.8,15.8],[0,8.2,-11]);
cam('seven13',0,'x',[0,7.6,4.6],[0,6,-18],[0,8,5.6],[0,6,-18]);
delete O.factory12[0].a.g;delete O.factory12[0].a.h;
cam('town21',0,'x',[4,6,8],[0,7.1,-10],[1,6,7],[0,7.4,-10]);Object.assign(VX,{town21_0:{k:1.6}});
