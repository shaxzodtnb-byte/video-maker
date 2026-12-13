"""Vertical kids Short from still frames: 2.5D depth parallax, sparkles, Kokoro narration, music, captions."""
import json,sys,os,subprocess,urllib.request,math
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from scipy.io import wavfile
J=json.load(open(sys.argv[1]));name=J['name'];os.makedirs('out',exist_ok=True);os.makedirs('tmp',exist_ok=True)
import related;related.note(name,related.need(J,name),J.get('title',''))  # every Short links a long video
import voice_track,score
W,H,FPS=1080,1920,30
FD=os.environ.get('VOICE_DIR','voice')
def F(z):return ImageFont.truetype(f'{FD}/Poppins-Bold.ttf',z)
def run(*a):subprocess.run([str(x) for x in a],check=True)
# images
imgs=[]
for i,u in enumerate(J['images']):
    p=f'tmp/src{i}'
    if u.startswith('http'):urllib.request.urlretrieve(u,p)
    else:p=u
    im=cv2.imread(p) if not p.endswith('.webp') else cv2.cvtColor(np.array(Image.open(p).convert('RGB')),cv2.COLOR_RGB2BGR)
    if im is None:im=cv2.cvtColor(np.array(Image.open(p).convert('RGB')),cv2.COLOR_RGB2BGR)
    imgs.append(im)
# depth
from transformers import pipeline
dp=pipeline('depth-estimation',model='depth-anything/Depth-Anything-V2-Small-hf',device=-1)
BW,BH=int(W*1.18),int(H*1.18)
P=[]
for im in imgs:
    h,w=im.shape[:2];s=max(BW/w,BH/h);im2=cv2.resize(im,(int(w*s+.5),int(h*s+.5)),interpolation=cv2.INTER_LANCZOS4)
    y0=(im2.shape[0]-BH)//2;x0=(im2.shape[1]-BW)//2;im2=im2[y0:y0+BH,x0:x0+BW]
    d=np.array(dp(Image.fromarray(cv2.cvtColor(im2,cv2.COLOR_BGR2RGB)))['depth']).astype(np.float32)
    d=cv2.resize(d,(BW,BH));d=(d-d.min())/(d.max()-d.min()+1e-6);d=cv2.GaussianBlur(d,(0,0),9)
    P.append((im2,d))
print('depth ready',flush=True)
# voice
beats=[{'id':str(i),'say':s['say'],'gap':s.get('gap',.5)} for i,s in enumerate(J['scenes'])]
V,T,total=voice_track.track(beats,J.get('voice','af_heart'),J.get('speed',1.0),lead=J.get('lead',.6))
# enforce min scene length by stretching gaps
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
starts=[0]+[T[str(i)]['at']-.15 for i in range(1,len(beats))]+[total]
print('voice',total,starts,flush=True)
# captions per scene
def cap_png(text,size,y,box=None):
    o=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(o);f=F(size);lines=text.split('\n');hs=[];ws=[]
    for l in lines:b=d.textbbox((0,0),l,font=f,stroke_width=10);ws.append(b[2]-b[0]);hs.append(b[3]-b[1])
    yy=y
    for l,w_,h_ in zip(lines,ws,hs):
        if box:d.rounded_rectangle(((W-w_)//2-30,yy-14,(W+w_)//2+30,yy+h_+18),28,fill=box)
        d.text(((W-w_)//2,yy),l,font=f,fill=(255,255,255),stroke_width=10 if not box else 0,stroke_fill=(20,20,40));yy+=h_+26
    a=np.array(o).astype(np.float32);return a[...,:3][...,::-1],a[...,3:]/255
caps=[]
for i,s in enumerate(J['scenes']):
    c=s.get('cap')
    caps.append(cap_png(c,s.get('cap_size',84),s.get('cap_y',260)) if c else None)
hook=cap_png(J['hook'],88,300,box=(214,40,57,235)) if J.get('hook') else None
rs=np.random.RandomState(3);NS=70;SP=[(rs.uniform(0,W),rs.uniform(0,H),rs.uniform(.5,2.2),rs.uniform(0,6.28),rs.uniform(.3,1.)) for _ in range(NS)]
def sparkles(fr,t,kind):
    if kind=='none':return fr
    ov=np.zeros((H,W),np.float32)
    for x,y,r,ph,sp in SP:
        if kind=='snow':yy=(y+t*60*sp)%H;xx=x+12*math.sin(t*sp+ph);a=.55
        else:yy=(y-t*14*sp)%H;xx=x+8*math.sin(t*.7*sp+ph);a=.5*(.5+.5*math.sin(t*2.2*sp+ph))**2
        cv2.circle(ov,(int(xx),int(yy)),int(2+r*(3 if kind=='snow' else 2)),a,-1,cv2.LINE_AA)
    ov=cv2.GaussianBlur(ov,(0,0),2.2)
    col=np.array((255,255,255) if kind=='snow' else (150,225,255),np.float32)
    return np.clip(fr.astype(np.float32)+ov[...,None]*col*.9,0,255).astype(np.uint8)
gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
MV={'in':(0,0,1.0,1.10),'out':(0,0,1.10,1.0),'left':(1,0,1.04,1.06),'right':(-1,0,1.04,1.06),'up':(0,1,1.03,1.07),'down':(0,-1,1.03,1.07)}
def frame(i,u):
    im,d=P[J['scenes'][i]['img']];mv=MV[J['scenes'][i].get('move','in')];e=u*u*(3-2*u)
    z=mv[2]+(mv[3]-mv[2])*e;par=J['scenes'][i].get('par',40)
    dd=cv2.resize(d,(W,H));ze=1+(z-1)*(.55+.9*dd)
    off=(e-.5)*par*(.35+1.3*dd)
    sx=(gx-W/2)/ze+BW/2-mv[0]*off
    sy=(gy-H/2)/ze+BH/2-mv[1]*off
    return cv2.remap(im,sx,sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
pipe=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','tmp/v.mp4'],stdin=subprocess.PIPE)
N=int(total*FPS);XF=.35
for n in range(N):
    t=n/FPS;i=max(k for k in range(len(beats)) if starts[k]<=t)
    s0,s1=starts[i],starts[i+1];u=(t-s0)/(s1-s0+XF)
    fr=frame(i,u)
    if i>0 and t-s0<XF:
        p0,p1=starts[i-1],starts[i];fp=frame(i-1,(t-p0)/(p1-p0+XF));a=(t-s0)/XF;fr=cv2.addWeighted(fp,1-a,fr,a,0)
    fr=sparkles(fr,t,J['scenes'][i].get('fx',J.get('fx','glow')))
    c=caps[i]
    if c is not None:
        ca=min(1,(t-s0)/.25)*min(1,(s1-t)/.2);fr=(fr*(1-c[1]*ca)+c[0]*c[1]*ca).astype(np.uint8)
    if hook is not None and t<J.get('hook_dur',2.6):
        ha=min(1,t/.2)*min(1,(J.get('hook_dur',2.6)-t)/.3);fr=(fr*(1-hook[1]*ha)+hook[0]*hook[1]*ha).astype(np.uint8)
    if t>total-.5:fr=(fr*max(0,(total-t)/.5)).astype(np.uint8)
    pipe.stdin.write(fr.tobytes())
pipe.stdin.close();pipe.wait();print('video done',flush=True)
plan=[[0,J.get('music','warm')]]+[[starts[k],m] for k,m in J.get('music_at',[])]
M=score.music(plan,total);wavfile.write('tmp/music.wav',score.sr,M.astype(np.float32))
run('ffmpeg','-v','error','-y','-i','tmp/music.wav','-i','tmp/voice.wav','-filter_complex','[1:a]aresample=48000,highpass=f=70,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,aformat=channel_layouts=stereo,asplit[v][k];[0:a]volume=-2dB,aresample=48000[m];[m][k]sidechaincompress=threshold=0.03:ratio=3:attack=80:release=600[d];[v][d]amix=inputs=2:normalize=0:duration=longest,volume=1.8dB,alimiter=limit=0.84:level=false[a]','-map','[a]','-t',total,'tmp/mix.wav')
run('ffmpeg','-v','error','-y','-i','tmp/v.mp4','-i','tmp/mix.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'out/{name}.mp4')
run('ffmpeg','-v','error','-y','-i',f'out/{name}.mp4','-vf','fps=1/2,scale=270:-1,tile=8x3','-frames:v',1,'-q:v',4,f'out/{name}_check.jpg')
print('READY',name,round(total,1),'s')
