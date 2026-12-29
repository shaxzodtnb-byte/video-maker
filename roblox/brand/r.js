// node r.js "expr returning dataURL" out.(png|jpg) ...pairs
const pw=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),D=__dirname;
const srv=http.createServer((q,r)=>{const f=path.join(D,q.url.split('?')[0]);const m={'.js':'text/javascript','.html':'text/html','.json':'application/json'}[path.extname(f)]||'application/octet-stream';fs.readFile(f,(e,b)=>{if(e){r.statusCode=404;return r.end()}r.setHeader('content-type',m);r.end(b)})}).listen(0);
(async()=>{const b=await pw.chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('console',m=>{if(!/GPU stall|GL Driver/.test(m.text()))console.log(m.text())});p.on('pageerror',e=>console.log('ERR',e.stack));
await p.goto(`http://localhost:${srv.address().port}/page.html`);await p.waitForFunction('window.ok',null,{timeout:60000});const a=process.argv.slice(2);fs.mkdirSync(D+'/out',{recursive:true});
for(let i=0;i<a.length;i+=2)fs.writeFileSync(D+'/out/'+a[i+1],Buffer.from((await p.evaluate(a[i])).split(',')[1],'base64'));await b.close();srv.close()})().catch(e=>{console.log(e);process.exit(1)})
