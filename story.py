"""Build a narrated story: the voice sets the time, footage and moving graphics follow it."""
import json,sys,os,subprocess,shutil,urllib.request,re,time
import numpy as np,cv2
from scipy.io import wavfile
W,H,FPS=1920,1080,30;BW,BH=2016,1134

job=json.load(open(sys.argv[1]));W,H=job.get('W',1920),job.get('H',1080);BW,BH=round(W*1.05),round(H*1.05);os.environ['VW']=str(W);os.environ['VH']=str(H);name=os.path.splitext(os.path.basename(sys.argv[1]))[0];[os.makedirs(d,exist_ok=True) for d in('out','tmp','clips')]
def run(*a):
    r=subprocess.run([str(x) for x in a],capture_output=True,text=True)
    if r.returncode:print(r.stderr[-3000:]);raise SystemExit('failed: '+' '.join(map(str,a))[:200])
    return r.stdout
def get(u,alt=None):
    if not u.startswith('http'):return u
    f='clips/'+re.sub(r'[^A-Za-z0-9._-]','_',u.split('?')[0].split('/')[-1])[-90:]
    for k in range(5):
        if os.path.exists(f):return f
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'video-maker/1.0 (https://github.com/shaxzodtnb-byte/video-maker)' if 'wikimedia' in u else 'Mozilla/5.0'}),timeout=180) as r,open(f+'.part','wb') as o:shutil.copyfileobj(r,o)
            os.rename(f+'.part',f);print('clip',f,os.path.getsize(f)//1024,'KB',flush=True)
        except Exception as e:print('again',k,u[:120],type(e).__name__,e,flush=True);time.sleep(6*(k+1))
    if os.path.exists(f):return f
    if alt:print('using the spare for',u[:120]);return get(alt)
    raise SystemExit('could not fetch '+u)
# 1. voice
import voice_track,score,gfx
V,T,total=voice_track.track(job['beats'],job.get('voice','af_heart'),job.get('speed',.92));total=round(total*FPS)/FPS;wavfile.write('tmp/voice.wav',voice_track.SR,V.astype(np.float32));print('voice',round(total,2),'s',flush=True)
if total<job.get('min',90):raise SystemExit('shorter than '+str(job.get('min',90))+' seconds')
json.dump(T,open(f'out/{name}_timing.json','w'))
# times in the story file: a number, or "beat", "beat:end", "beat.2" (third sentence), each with an optional +/- seconds
def at(x):
    if not isinstance(x,str):return x
    m=re.fullmatch(r'([a-z]\w*?)(?:\.(\d))?(:end)?([+-][\d.]+)?',x)
    if not m or m[1] not in T:return x
    b=T[m[1]];return (b['end'] if m[3] else b['s'][int(m[2])][0] if m[2] else b['at'])+float(m[4] or 0)
TK={'a','b','mid','end','tick','pay','name','show','last','at','go','quiet','old_at','draw','move','hits'}
def res(o,k=None):
    if k=='hits':return [[at(a),g] for a,g in o]
    if isinstance(o,dict):return {q:res(v,q) for q,v in o.items()}
    if isinstance(o,list):return [[v[0],at(v[1])] if k in('lines','pills') and isinstance(v,list) else res(v) for v in o]
    return at(o) if k in TK else o
if job.get('subs'):
    # subtitles from the narration: one piece per ~9 words, timed inside its sentence; a beat may carry "txt" (digits, spelling) for what is shown
    for b in job['beats']:
        tb=T[b['id']];tx=b.get('txt',b['say']).strip();ss=re.split(r'(?<=[.?!])\s+',tx);ts=tb['s']
        if len(ss)!=len(ts):ss=[tx];ts=[[tb['at'],tb['end']]]
        for q,(a0,e0) in zip(ss,ts):
            w=q.split();n=max(1,round(len(w)/9));ch=[list(x) for x in np.array_split(w,n)];tot=sum(len(x) for x in ch);t0=a0
            for x in ch:d=(e0-a0)*len(x)/tot;job['graphics'].append(dict(job['subs'],k='sub',a=t0,b=t0+d+.05,text=' '.join(x)));t0+=d
G=[]
for g in job['graphics']:
    if g['k']=='pills':g['rows']=[[a,at(b)] for a,b in g['rows']]
    G.append(res(g))
if os.environ.get('STILLS'):
    from PIL import Image
    ts=[at(x) if not re.fullmatch(r'[\d.]+',x) else float(x) for x in os.environ['STILLS'].split(',')];sh=Image.new('RGB',(3*644,((len(ts)+2)//3)*364));bg=np.zeros((H,W,3),np.uint8);bg[:]=(96,74,58);bg[:,:W//2]=(120,104,92)
    for i,t in enumerate(ts):sh.paste(Image.fromarray(gfx.draw(bg.copy(),t,T,G)[...,::-1]).resize((640,360)),(i%3*644,i//3*364))
    sh.save('stills.png');raise SystemExit(0)
plan=[[at(a),m] for a,m in job['music']];ev=[(at(e[0]),*e[1:]) for e in job['sounds']]
def tracks(TR,total):
    sr=score.sr;N=int(total*sr);out=np.zeros((N,2));st=[at(t[0]) for t in TR]+[total]
    for k,t in enumerate(TR):
        p=f'tmp/tr{k}.wav'
        if not os.path.exists(p):subprocess.run(['curl','-sL','-o',f'tmp/tr{k}.src',t[1]],check=True);subprocess.run(['ffmpeg','-v','error','-y','-i',f'tmp/tr{k}.src','-ac','2','-ar',str(sr),p],check=True)
        _,a=wavfile.read(p);a=a.astype(np.float32);a=a/(np.abs(a).max()+1e-9)
        a0=int(t[2]*sr);s0=max(0,int(st[k]*sr)-int(.75*sr));s1=min(N,int(st[k+1]*sr)+int(.75*sr));L=min(s1-s0,len(a)-a0)
        if L<=0:continue
        seg=a[a0:a0+L].copy();r=np.sqrt((seg**2).mean()+1e-9);seg*=10**(t[3]/20)*.1/r
        f=int(1.5*sr);f=min(f,L//2);env=np.ones(L);env[:f]=np.linspace(0,1,f);env[-f:]=np.linspace(1,0,f)
        if k==0:env[:f]=1
        out[s0:s0+L]+=seg*env[:,None]
    f=int(3*sr);out[-f:]*=np.linspace(1,0,f)[:,None];r=np.sqrt((out**2).mean()+1e-12);out=np.tanh(out/r*.16/.9)*.9;return out
M=tracks(job['tracks'],total) if job.get('tracks') else score.music(plan,total);E=score.effects(ev,total);wavfile.write('tmp/music.wav',score.sr,M.astype(np.float32));wavfile.write('tmp/fx.wav',score.sr,E.astype(np.float32))
run('ffmpeg','-v','error','-y','-i','tmp/music.wav','-i','tmp/voice.wav','-i','tmp/fx.wav','-filter_complex','[1:a]aresample=48000,highpass=f=70,equalizer=f=3500:t=q:w=1:g=1.5,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,aformat=channel_layouts=stereo,asplit[v][k];[0:a]volume=-3.5dB,aresample=48000[m];[m][k]sidechaincompress=threshold=0.03:ratio=3:attack=80:release=700[d];[2:a]volume=-7dB,aformat=channel_layouts=stereo[f];[v][d][f]amix=inputs=3:normalize=0:duration=longest,volume=1.6dB,alimiter=limit=0.84:level=false,aresample=48000[a]','-map','[a]','-t',total,'tmp/mix.wav');print('sound ready',flush=True)
# 2. shots: each beat lists its clips; they share its time by weight
S=[]
for b in job['beats']:
    c=b.get('clips')
    if not c:S[-1]['b']=T[b['id']]['end'];continue
    t0,t1=T[b['id']]['at'],T[b['id']]['end'];t0=0 if not S else t0-.12;t1-=.12;st=[t0]+[at(x['at'])-.1 if 'at' in x else None for x in c[1:]]+[t1];i=0
    while i<len(c):  # shots without a time of their own share the space up to the next one that has it
        j=next(k for k in range(i+1,len(st)) if st[k] is not None);ws=sum(x.get('w',1) for x in c[i:j]);t=st[i]
        for x in c[i:j]:d=(st[j]-st[i])*x.get('w',1)/ws;S.append(dict(x,a=t,b=t+d,id=b['id']));t+=d
        i=j
S[-1]['b']=total
yy,xx=np.mgrid[0:H,0:W];vig=(1-.34*np.clip((((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)/2,0,1)**1.3).astype(np.float32);V8=cv2.merge([(vig*255).astype(np.uint8)]*3)
GR=dict(night=(.55,(1.16,.94,.78),.8),cool=(.8,(1.06,1.,.94),.95),warm=(1.04,(.93,1.,1.06),1.),none=(1.,(1,1,1),1.),mono=(.25,(1.12,1.,.9),.85))
def grade(f,s):
    sat,(b,g,r),gain=GR[s.get('grade','none')];gain*=s.get('dim',1);l=np.array([.114,.587,.299]);A=np.array([[sat*(i==j)+(1-sat)*l[j] for j in range(3)] for i in range(3)])*np.array([[b],[g],[r]])*gain
    return cv2.multiply(cv2.transform(f,A.astype(np.float32)),V8,scale=1/255)
def still(f,s):
    # a photograph: fills the frame, or sits whole on a blurred copy of itself
    im=cv2.imread(f);h,w=im.shape[:2];big=lambda z:cv2.resize(im,(round(w*z),round(h*z)),interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC);z=max(BW/w,BH/h)+1e-4;c=big(z);y=int((c.shape[0]-BH)*s.get('top',.5));x=(c.shape[1]-BW)//2;c=c[y:y+BH,x:x+BW].copy()
    if s.get('whole'):
        c=cv2.convertScaleAbs(cv2.GaussianBlur(c,(0,0),30),alpha=.32);q=min(BW*.8/w,BH*.82/h);p=big(q);y,x=(BH-p.shape[0])//2,(BW-p.shape[1])//2;c[y:y+p.shape[0],x:x+p.shape[1]]=p
    return c
def lights(k,off):
    # the mains fail: a dip, a short return, then dark
    u=k/FPS-off;return 1. if u<0 else .35 if u<.07 else .9 if u<.2 else .25 if u<.27 else .6 if u<.36 else max(.1,.3-u*.2)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','tmp/mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','19','-preset','medium','-maxrate','11M','-bufsize','22M','-pix_fmt','yuv420p','-colorspace','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',f'out/{name}.mp4'],stdin=subprocess.PIPE)
NF=round(total*FPS);n=0;prev=None
for i,s in enumerate(S):
    f=get(s['url'],s.get('alt'));e=NF if i==len(S)-1 else round(s['b']*FPS);N=e-n;pic=f.lower().endswith(('.jpg','.jpeg','.png','.webp'));L=1e6 if pic else float(run('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f).strip());d=N/FPS;st=s.get('start',0);slow=s.get('slow',1.)
    if st+d/slow>L-.1:
        st=max(0,L-.15-d/slow);slow=max(slow,d/(L-.15));print(f"shot {i} {s['id']}: clip {L:.1f}s, start {st:.1f}, slow {slow:.2f}")
    p=None if pic else subprocess.Popen(['ffmpeg','-v','quiet','-ss',str(st),'-i',f,'-an','-vf',f'setpts=(PTS-STARTPTS)*{slow},fps={FPS},scale={BW}:{BH}:force_original_aspect_ratio=increase:flags=lanczos,crop={BW}:{BH},setsar=1','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);last=still(f,s) if pic else None;z0,z1=(1.,1.05) if i%2==0 else (1.05,1.);z0,z1=s.get('zoom',[z0,z1]);ox=s.get('x',0)
    for k in range(N):
        b=b'' if pic else p.stdout.read(BW*BH*3)
        if len(b)==BW*BH*3:last=np.frombuffer(b,np.uint8).reshape(BH,BW,3)
        if last is None:raise SystemExit('no picture from '+f)
        z=(z0+(z1-z0)*k/max(1,N))*W/BW;mx=(BW*z-W)/2;tx=W/2-z*BW/2+np.clip(ox,-1,1)*mx;fr=cv2.warpAffine(last,np.float32([[z,0,tx],[0,z,H/2-z*BH/2]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        if s.get('blur'):fr=cv2.resize(cv2.GaussianBlur(cv2.resize(fr,(480,270),interpolation=cv2.INTER_AREA),(0,0),s['blur']/4),(W,H),interpolation=cv2.INTER_CUBIC)
        fr=grade(fr,s)
        if 'off' in s:fr=cv2.convertScaleAbs(fr,alpha=lights(k,s['off']))
        raw=fr
        if s.get('fade') and prev is not None and k<s['fade']*FPS:fr=cv2.addWeighted(prev,1-(k+1)/(s['fade']*FPS+1),fr,(k+1)/(s['fade']*FPS+1),0)
        t=n/FPS;fr=gfx.draw(fr.copy(),t,T,G);q=min(1,t/.5,(total-t)/1.1)
        if q<1:fr=cv2.convertScaleAbs(fr,alpha=max(0,q))
        enc.stdin.write(fr.tobytes());n+=1
    prev=raw
    if p:p.stdout.close();p.kill();p.wait()
    print(f"{i:2d} {s['a']:6.1f}-{s['b']:6.1f} {s['id']}",flush=True)
enc.stdin.close()
if enc.wait():raise SystemExit('encoder failed')
final=f'out/{name}.mp4';run('ffmpeg','-v','error','-y','-i',final,'-vf','scale=1280:-2','-c:v','libx264','-crf',26,'-preset','medium','-maxrate','900k','-bufsize','1800k','-c:a','aac','-b:a','128k','-movflags','+faststart',f'out/{name}_preview.mp4')
# 3. check sheets: a frame every 2.4 s
run('ffmpeg','-v','error','-y','-i',final,'-vf',f"fps=1/2.4,scale=400:-1,drawtext=fontfile=voice/Poppins-Bold.ttf:text='%{{pts\\:hms}}':fontsize=18:fontcolor=white:borderw=2:x=4:y=4,tile=6x9",'-q:v',4,f'out/{name}_check%d.jpg');print('READY',final,os.path.getsize(final)//1024,'KB',round(total,1),'s')
