// thumbnail of the 16:9 long: node dumb/thumb.js -> dumb/out/thumb.jpg
const pw=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const D=path.join(__dirname,'..');
const srv=http.createServer((q,r)=>{const u=q.url.split('?')[0],f=path.join(D,u);const m={'.js':'text/javascript','.html':'text/html','.ttf':'font/ttf'}[path.extname(f)]||'application/octet-stream';fs.readFile(f,(e,b)=>{if(e){r.statusCode=404;return r.end()}r.setHeader('content-type',m);r.end(b)})}).listen(0);
(async()=>{const b=await pw.chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox']});const p=await b.newPage();p.on('pageerror',e=>{console.log('ERR',e.message);process.exit(1)});
await p.goto(`http://localhost:${srv.address().port}/dumb/thumb.html`);await p.waitForFunction('window.ok',null,{timeout:120000});
fs.writeFileSync(D+'/dumb/out/thumb.jpg',Buffer.from((await p.evaluate(()=>thumb())).split(',')[1],'base64'));await b.close();srv.close()})()
