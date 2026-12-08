"""Build one video from a job file: stock clips + narration + music + text."""
import json,sys,os,subprocess,shutil,urllib.request
import numpy as np
from scipy.io import wavfile
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS=1920,1080,30
job=json.load(open(sys.argv[1]));name=os.path.splitext(os.path.basename(sys.argv[1]))[0]
out=f'out';tmp='tmp';[os.makedirs(d,exist_ok=True) for d in(out,tmp,'clips')]
FONT=os.environ.get('FONT','voice/Poppins-Bold.ttf')
def run(*a):
    r=subprocess.run([str(x) for x in a],capture_output=True,text=True)
    if r.returncode:print(r.stderr[-3000:]);raise SystemExit('failed: '+' '.join(map(str,a))[:200])
    return r.stdout
def get(u):
    if not u.startswith('http'):return u
    f='clips/'+u.split('?')[0].split('/')[-1]
    if not os.path.exists(f):
        q=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(q,timeout=180) as r,open(f+'.part','wb') as o:shutil.copyfileobj(r,o)
        os.rename(f+'.part',f);print('clip',f,os.path.getsize(f)//1024,'KB',flush=True)
    return f
# 1. picture: every scene at the same size and frame rate, cut to whole frames
t=0.;segs=[];total=sum(s['dur'] for s in job['scenes'])
for i,s in enumerate(job['scenes']):
    f=get(s['url']);n=round((t+s['dur'])*FPS)-round(t*FPS);o=f'{tmp}/{i:02d}.mp4'
    L=float(run('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f).strip());need=s['dur'];st=s.get('start',0)
    if st+need>L:
        print(f'scene {i}: clip is {L:.1f}s, start moved');st=max(0,L-need-.1)
    slow=max(1.,need/max(.1,L-.1))
    run('ffmpeg','-v','error','-y','-ss',st,'-i',f,'-an','-vf',f'setpts=(PTS-STARTPTS)*{slow},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,tpad=stop_mode=clone:stop_duration=2,format=yuv420p','-frames:v',n,'-c:v','libx264','-crf',16,'-preset','veryfast',o)
    segs.append(o);s['at']=t;t+=s['dur']
open(f'{tmp}/l.txt','w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in segs))
run('ffmpeg','-v','error','-y','-f','concat','-i',f'{tmp}/l.txt','-c','copy',f'{tmp}/pic.mp4');print('picture',round(total,2),'s',flush=True)
# 2. voice: each line is said once, then split at its longest pauses and placed at the given times
from tts import say,phon
sr=24000;V=np.zeros(int(total*sr));end=0.
for i,l in enumerate(job['lines']):
    a=say(phon(l['text']),job.get('voice','af_heart'),job.get('speed',.9));a=a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.12
    at=l['at'] if isinstance(l['at'],list) else [l['at']]
    w=240;q=np.array([np.abs(a[j:j+w]).max() for j in range(0,len(a),w)])<.02;g=[];s0=None
    for j,x in enumerate(q):
        if x and s0 is None:s0=j
        if not x and s0 is not None:
            if s0>5:g.append((j-s0,(s0+j)//2))
            s0=None
    ks=[0]+[c*w for c in sorted(m for _,m in sorted(g,reverse=True)[:len(at)-1])]+[len(a)]
    for k,t0 in enumerate(at):
        p=a[ks[k]:ks[k+1]].copy();nz=np.where(np.abs(p)>.012)[0];p=p[max(0,nz[0]-480):nz[-1]+1200];p[:120]*=np.linspace(0,1,120);p[-480:]*=np.linspace(1,0,480)
        if t0<end+.05:print(f'line {i}.{k} pushed from {t0} to {end+.15:.2f}');t0=end+.15
        o=int(t0*sr);p=p[:len(V)-o];V[o:o+len(p)]+=p;end=t0+len(p)/sr;print(f'{t0:6.2f}-{end:6.2f} voice {i}.{k}',flush=True)
wavfile.write(f'{tmp}/voice.wav',sr,V.astype(np.float32))
m=job.get('music',[15,45]);run(sys.executable,'music.py',m[0],m[1],total)
run('ffmpeg','-v','error','-y','-i','music.wav','-i',f'{tmp}/voice.wav','-filter_complex','[1:a]aresample=48000,highpass=f=70,equalizer=f=3500:t=q:w=1:g=1.5,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,aformat=channel_layouts=stereo,asplit[v][k];[0:a]aresample=48000,volume=-6dB[m];[m][k]sidechaincompress=threshold=0.02:ratio=6:attack=60:release=600[d];[v][d]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14.5:TP=-1.5:LRA=11,aresample=48000[a]','-map','[a]','-t',total,f'{tmp}/mix.wav')
# 3. text
inp=[];fl=[];last='0:v'
for i,x in enumerate(job.get('texts',[])):
    z=x.get('size',72);f=ImageFont.truetype(FONT,z);im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im);bb=d.multiline_textbbox((0,0),x['text'],font=f,spacing=z*.15);tw,th=bb[2]-bb[0],bb[3]-bb[1]
    X=(W-tw)/2 if x.get('align')=='center' else 110;Y=x['y'] if 'y' in x else H-100-th
    sh=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(sh).multiline_text((X-bb[0],Y-bb[1]),x['text'],font=f,fill=(0,0,0,255),spacing=z*.15,stroke_width=8,stroke_fill=(0,0,0,255),align=x.get('align','left'));sh=sh.filter(ImageFilter.GaussianBlur(11))
    im=Image.alpha_composite(im,sh);ImageDraw.Draw(im).multiline_text((X-bb[0],Y-bb[1]),x['text'],font=f,fill=x.get('color','#ffffff'),spacing=z*.15,stroke_width=2,stroke_fill=(0,0,0,170),align=x.get('align','left'));im.save(f'{tmp}/t{i}.png')
    D=min(x['dur'],total-x['at']);inp+=['-loop','1','-framerate',FPS,'-t',D,'-i',f'{tmp}/t{i}.png'];fo='' if x['at']+D>=total-.01 else f',fade=out:st={D-.35}:d=0.35:alpha=1'
    fl.append(f"[{i+1}:v]format=rgba,fade=in:st=0:d=0.35:alpha=1{fo},setpts=PTS+{x['at']}/TB[t{i}];[{last}][t{i}]overlay=eof_action=pass[o{i}]");last=f'o{i}'
fl.append(f"[{last}]fade=in:st=0:d=0.4,fade=out:st={total-.8}:d=0.8,format=yuv420p[vv]");n=len(inp)//8
final=f'{out}/{name}.mp4'
run('ffmpeg','-v','error','-y','-i',f'{tmp}/pic.mp4',*inp,'-i',f'{tmp}/mix.wav','-filter_complex',';'.join(fl),'-map','[vv]','-map',f'{n+1}:a','-t',total,'-c:v','libx264','-crf',20,'-preset','medium','-maxrate','9M','-bufsize','18M','-c:a','aac','-b:a','192k','-movflags','+faststart',final)
run('ffmpeg','-v','error','-y','-i',final,'-vf','scale=1280:-2','-c:v','libx264','-crf',26,'-preset','medium','-maxrate','800k','-bufsize','1600k','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{out}/{name}_preview.mp4')
# 4. check sheet: three frames of every scene
c=[]
for i,s in enumerate(job['scenes']):
    for u in(.12,.5,.9):
        p=f'{tmp}/c{i}_{u}.jpg';run('ffmpeg','-v','error','-y','-ss',round(s['at']+s['dur']*u,2),'-i',final,'-frames:v',1,'-vf','scale=426:240',p);c.append((i,s,p))
S=Image.new('RGB',(6*430,((len(c)+5)//6)*262),'#111');d=ImageDraw.Draw(S);f=ImageFont.truetype(FONT,15)
for k,(i,s,p) in enumerate(c):
    x,y=k%6*430,k//6*262;S.paste(Image.open(p),(x,y+20));d.text((x+4,y),f"{i}  {s['at']:.1f}s  {s.get('note','')}",font=f,fill='#fff')
S.save(f'{out}/{name}_check.jpg',quality=85);print('READY',final,os.path.getsize(final)//1024,'KB')
