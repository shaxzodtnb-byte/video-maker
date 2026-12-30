// node dumb/render.js ep still t... | ep seg k n   (run from roblox/long)
const pw=(()=>{try{return require('playwright')}catch{return require('playwright-core')}})(),http=require('http'),fs=require('fs'),path=require('path');const D=path.join(__dirname,'..');
const srv=http.createServer((q,r)=>{const f=path.join(D,q.url.split('?')[0]);const m={'.js':'text/javascript','.html':'text/html','.json':'application/json','.ttf':'font/ttf'}[path.extname(f)]||'application/octet-stream';fs.readFile(f,(e,b)=>{if(e){r.statusCode=404;return r.end()}r.setHeader('content-type',m);r.end(b)})}).listen(0);
(async()=>{const b=await pw.chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox']});const p=await b.newPage();p.on('pageerror',e=>{console.log('ERR',e.message,e.stack);process.exit(1)});p.on('console',m=>{if(!/GPU stall|GL Driver/.test(m.text()))console.log(m.text())});p.on('response',r=>{if(r.status()>399)console.log(r.status(),r.url())});
const[,,ep,mode,...a]=process.argv,W=process.env.WIDE?'w':'';await p.goto(`http://localhost:${srv.address().port}/dumb/page.html`);await p.waitForFunction('window.ok',null,{timeout:120000});
const shot=async t=>Buffer.from((await p.evaluate(t=>frame(t),t)).split(',')[1],'base64');
const total=await p.evaluate('total');
if(mode=='still'){fs.mkdirSync(D+`/dumb/out/${W}st${ep}`,{recursive:true});const L=a.length?a.map(Number):(await p.evaluate(()=>mids())).map(x=>x[2]);let i=0;for(const t of L)fs.writeFileSync(D+`/dumb/out/${W}st${ep}/${String(i++).padStart(3,'0')}.jpg`,await shot(t))}
if(mode=='drop'){const dir=D+`/dumb/out/${W}f${ep}`;let n=0;for(const[a0,b0]of await p.evaluate(()=>tagged()))for(let i=Math.max(0,Math.floor(a0*30)-1);i<=Math.ceil(b0*30);i++){const f=`${dir}/${String(i).padStart(5,'0')}.jpg`;if(fs.existsSync(f)){fs.unlinkSync(f);n++}}console.log('dropped',n)}
if(mode=='mids'){const[k,n,re]=a,L=(await p.evaluate(()=>mids())).filter(x=>new RegExp(re).test(x[0])).filter((_,i)=>i%n==k);for(const[id,j,t]of L){const f=D+`/dumb/out/st/${id}_${j}.jpg`;fs.writeFileSync(f,await shot(t))}}
if(mode=='report'){for(const x of await p.evaluate(([k,n])=>report(k,n),[+(a[0]||0),+(a[1]||1)]))console.log(JSON.stringify(x))}
if(mode=='seg'){const[k,n]=a.map(Number),N=Math.floor(total*30),dir=D+`/dumb/out/${W}f${ep}`;fs.mkdirSync(dir,{recursive:true});for(let i=k;i<N;i+=n){const f=`${dir}/${String(i).padStart(5,'0')}.jpg`;if(!fs.existsSync(f)){fs.writeFileSync(f+'~',await shot(i/30));fs.renameSync(f+'~',f)}}}
await b.close();srv.close()})()
