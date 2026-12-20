"""Vertical kids Short from animated clips (Wan i2v): slowed, smoothed, upscaled to 1080x1920, Kokoro narration, original music, captions."""
import json,sys,os,subprocess,urllib.request,math
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from scipy.io import wavfile
J=json.load(open(sys.argv[1]));name=J['name'];os.makedirs('out',exist_ok=True);os.makedirs('tmp',exist_ok=True)
import voice_track,score
W,H,FPS=1080,1920,30
FD=os.environ.get('VOICE_DIR','voice')
def F(z):return ImageFont.truetype(f'{FD}/Poppins-Bold.ttf',z)
def run(*a):
    r=subprocess.run([str(x) for x in a],capture_output=True,text=True)
    if r.returncode:print(r.stderr[-2000:]);raise SystemExit('failed')
    return r.stdout+r.stderr
src=[]
for i,u in enumerate(J['clips']):
    p=f'tmp/c{i}.mp4'
    if u.startswith('http'):urllib.request.urlretrieve(u,p)
    else:p=u
    src.append(p)
def dur(p):return float(run('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p).strip())
beats=[{'id':str(i),'say':s['say'],'gap':s.get('gap',.5)} for i,s in enumerate(J['scenes'])]
V,T,total=voice_track.track(beats,J.get('voice','af_heart'),J.get('speed',1.0),lead=J.get('lead',.6))
mins=J.get('min_scene',4.0)
for _ in range(2):
    ch=False
    for i,b in enumerate(beats):
        st=0 if i==0 else T[str(i)]['at'];en=T[str(i+1)]['at'] if i+1<len(beats) else total
        if en-st<mins:b['gap']=b['gap']+mins-(en-st)+.05;ch=True
    if ch:V,T,total=voice_track.track(beats,J.get('voice','af_heart'),J.get('speed',1.0),lead=J.get('lead',.6))
total=round((total+J.get('tail',1.2))*FPS)/FPS
assert 20<total<59.5,f'length {total}'
wavfile.write('tmp/voice.wav',voice_track.SR,V.astype(np.float32))
XF=J.get('xf',.35);SLOW=J.get('slow',1.25)
starts=[0]+[T[str(i)]['at']-.15 for i in range(1,len(beats))]+[total]
print('voice',total,[round(x,2) for x in starts],flush=True)
# prepare each scene's footage: 1.25x slower, motion-interpolated to 30 fps, upscaled; slowed more or held if still short
for i,s in enumerate(J['scenes']):
    need=starts[i+1]-starts[i]+XF+.2;p=src[s['clip']];L=dur(p)*SLOW;extra=max(1.,min(1.5,need/L));
    ss=s.get('start',0);rev=',reverse' if s.get('reverse') else ''
    run('ffmpeg','-v','error','-y','-ss',ss,'-i',p,'-an','-vf',f"setpts={SLOW*extra}*PTS{rev},minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},unsharp=5:5:0.6,tpad=stop_mode=clone:stop_duration=8",'-t',need,'-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',f'tmp/s{i}.mp4')
    print('scene',i,'need',round(need,2),'clip',round(L,2),'slow',round(extra,2),flush=True)
def cap_png(text,size,y,box=None):
    o=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(o);f=F(size);lines=text.split('\n');hs=[];ws=[]
    for l in lines:b=d.textbbox((0,0),l,font=f,stroke_width=10);ws.append(b[2]-b[0]);hs.append(b[3]-b[1])
    yy=y
    for l,w_,h_ in zip(lines,ws,hs):
        if box:d.rounded_rectangle(((W-w_)//2-30,yy-14,(W+w_)//2+30,yy+h_+18),28,fill=box)
        d.text(((W-w_)//2,yy),l,font=f,fill=(255,255,255),stroke_width=10 if not box else 0,stroke_fill=(20,20,40));yy+=h_+26
    a=np.array(o).astype(np.float32);return a[...,:3][...,::-1],a[...,3:]/255
caps=[cap_png(s['cap'],s.get('cap_size',84),s.get('cap_y',260)) if s.get('cap') else None for s in J['scenes']]
hook=cap_png(J['hook'],88,300,box=tuple(J.get('hook_col',[214,40,57,235]))) if J.get('hook') else None
rs=np.random.RandomState(J.get('seed',3));SP=[(rs.uniform(0,W),rs.uniform(0,H),rs.uniform(.5,2.2),rs.uniform(0,6.28),rs.uniform(.3,1.)) for _ in range(60)]
def snow(fr,t):
    ov=np.zeros((H,W),np.float32)
    for x,y,r,ph,sp in SP:cv2.circle(ov,(int(x+12*math.sin(t*sp+ph)),int((y+t*55*sp)%H)),int(2+r*2.5),.5,-1,cv2.LINE_AA)
    ov=cv2.GaussianBlur(ov,(0,0),2.2);return np.clip(fr.astype(np.float32)+ov[...,None]*230,0,255).astype(np.uint8)
caps_v=[cv2.VideoCapture(f'tmp/s{i}.mp4') for i in range(len(beats))]
def rd(i,last={}):
    ok,f=caps_v[i].read()
    if ok:last[i]=f
    return last.get(i)
pipe=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','tmp/v.mp4'],stdin=subprocess.PIPE)
N=int(total*FPS);cur=0
for n in range(N):
    t=n/FPS;i=max(k for k in range(len(beats)) if starts[k]<=t);s0,s1=starts[i],starts[i+1]
    fr=rd(i)
    if i>0 and t-s0<XF:fp=rd(i-1);a=(t-s0)/XF;fr=cv2.addWeighted(fp,1-a,fr,a,0)
    if J['scenes'][i].get('snow',J.get('snow',False)):fr=snow(fr,t)
    c=caps[i]
    if c is not None:ca=min(1,(t-s0)/.25)*min(1,(s1-t)/.2);fr=(fr*(1-c[1]*ca)+c[0]*c[1]*ca).astype(np.uint8)
    hd=J.get('hook_dur',2.6)
    if hook is not None and t<hd:ha=min(1,t/.2)*min(1,(hd-t)/.3);fr=(fr*(1-hook[1]*ha)+hook[0]*hook[1]*ha).astype(np.uint8)
    if t>total-.5:fr=(fr*max(0,(total-t)/.5)).astype(np.uint8)
    pipe.stdin.write(fr.tobytes())
pipe.stdin.close();pipe.wait();print('video done',flush=True)
plan=[[0,J.get('music','warm')]]+[[starts[k],m] for k,m in J.get('music_at',[])]
M=score.music(plan,total);wavfile.write('tmp/music.wav',score.sr,M.astype(np.float32))
run('ffmpeg','-v','error','-y','-i','tmp/music.wav','-i','tmp/voice.wav','-filter_complex','[1:a]aresample=48000,highpass=f=70,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,aformat=channel_layouts=stereo,asplit[v][k];[0:a]volume=-2dB,aresample=48000[m];[m][k]sidechaincompress=threshold=0.03:ratio=3:attack=80:release=600[d];[v][d]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000,apad[a]','-map','[a]','-t',total,'tmp/mix.wav')
run('ffmpeg','-v','error','-y','-i','tmp/v.mp4','-i','tmp/mix.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'out/{name}.mp4')
run('ffmpeg','-v','error','-y','-i',f'out/{name}.mp4','-vf','fps=1/2,scale=270:-1,tile=8x3','-frames:v',1,'-q:v',4,f'out/{name}_check.jpg')
m=run('ffmpeg','-hide_banner','-i',f'out/{name}.mp4','-af','ebur128','-f','null','-');print('LOUDNESS',[l for l in m.splitlines() if 'I:' in l][-1:])
print('READY',name,round(total,1),'s')
