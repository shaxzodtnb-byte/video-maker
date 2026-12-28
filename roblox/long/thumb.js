// thumbnail: node thumb.js -> out/thumb.jpg (1920x1080)
const fs=require('fs');let m=fs.readFileSync('render.js','utf8');
const page=`window.thumb=()=>{const E=window.EE,S=window.SS;E.reset();S.thumb(1.3);E.flush();E.gl.render(E.sc,E.cam);return window.thumb2d()}`;
m=m.replace("if(process.env.CLEAN)","fs.writeFileSync(D+'/out/thumb.jpg',Buffer.from((await p.evaluate('thumb()')).split(',')[1],'base64'));if(process.env.CLEAN)");
fs.writeFileSync('out_thumb_run.js',m);require('child_process').execFileSync('node',['out_thumb_run.js','none'],{stdio:'inherit'});fs.unlinkSync('out_thumb_run.js');
