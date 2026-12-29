// thumbnails: node thumb.js [variants, e.g. A B C] -> out/thumb-A.jpg ... (1920x1080)
const fs=require('fs'),V=process.argv.slice(2);let m=fs.readFileSync('render.js','utf8');
m=m.replace("if(process.env.CLEAN)",`for(const v of ${JSON.stringify(V.length?V:['A','B','C'])})fs.writeFileSync(D+'/out/thumb-'+v+'.jpg',Buffer.from((await p.evaluate(v=>thumb(v),v)).split(',')[1],'base64'));if(process.env.CLEAN)`);
fs.writeFileSync('out_thumb_run.js',m);try{require('child_process').execFileSync('node',['out_thumb_run.js','none'],{stdio:'inherit'})}finally{fs.unlinkSync('out_thumb_run.js')}
