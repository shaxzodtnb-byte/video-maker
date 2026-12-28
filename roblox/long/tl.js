// dump shot times to out/tl.json (used by snd.py and flow overlay)
const fs=require('fs');const TM=JSON.parse(fs.readFileSync(__dirname+'/timing.json'));
let s=fs.readFileSync(__dirname+'/shots.js','utf8');
// every A('id', ...) has either one fn or [weight, fn] items: evaluate with a stub A and a Proxy scope
const S={};const any=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>0:k===Symbol.iterator?function*(){}:any,apply:()=>any,construct:()=>any,set:()=>true});
const body=s.split('\n').filter(l=>/^A\('|^ \[/.test(l)).join('\n');
new Function('A','ctx','with(ctx){'+body+'}')((id,...f)=>{S[id]=f.map(x=>typeof x=='function'?1:x[0])},new Proxy({},{has:(t,k)=>k!='A',get:(t,k)=>k===Symbol.unscopables?undefined:any}));
const T=[];TM.lines.forEach((l,i)=>{const a=i?l.a:0,e=i+1<TM.lines.length?TM.lines[i+1].a:TM.total,f=S[l.id],w=f.reduce((x,y)=>x+y,0);let t=a;f.forEach((k,j)=>{const d=(e-a)*k/w;T.push([l.id,j,+t.toFixed(3),+d.toFixed(3)]);t+=d})});
fs.writeFileSync(__dirname+'/out/tl.json',JSON.stringify(T));console.log(T.length,JSON.stringify(T.filter(x=>/j4|g9|h9|h11/.test(x[0]))));
