import json,re,numpy as np,soundfile as sf,subprocess
from scipy.signal import resample_poly,butter,sosfilt
import score,film
from film import SHOTS,S,TOT,A
sr=48000;N=int(TOT*sr);v,_=sf.read('tmp/voice.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N]
v=sosfilt(butter(2,75,'high',fs=sr,output='sos'),v);v=v+.22*sosfilt(butter(2,[2600,6500],'band',fs=sr,output='sos'),v);v/=np.sqrt((v[np.abs(v)>.02]**2).mean());v*=.13;v=np.tanh(v*1.6)/1.6
m=np.load('tmp/music.npy');m=np.pad(m,((0,max(0,N-len(m))),(0,0)))[:N]
e=sosfilt(butter(1,3,fs=sr,output='sos'),np.abs(v));duck=1/(1+np.clip(e/.03,0,1)*.9);m=m*duck[:,None]*.42
ev=[]
src=open('film.py').read()
SHOTS.sort(key=lambda q:q[0]);first={i for i,s in enumerate(S) if s['first']}
for j,(t,fn,ov) in enumerate(SHOTS):
    n=fn.__qualname__
    if n.startswith('M.'):ev.append((max(0,t-.25),'whoosh',.32))
    elif not n.startswith('P.'):ev.append((max(0,t-.2),'whoosh',.2))
    q=[o.__code__ .co_names[0] if o.__code__.co_names else '' for o in ov]
    if 'big' in q:ev.append((t+.12,'thud',.5))
    if 'low' in q:ev.append((t+.2,'pop',.10))
    if 'tag' in q:ev.append((t+.1,'tick',.35))
f=lambda x:next(i for i,s in enumerate(S) if s['text'].startswith(x))
for x in('A bird','A snake','A hand'):ev.append((A(f(x)),'thud',.5))
for o in(1.85,A(f('And another'))-A(f('He used stone'))+.15,A(f('Six steps'))-A(f('He used stone'))+.2,A(f('Six steps'))-A(f('He used stone'))+.65,A(f('Six steps'))-A(f('He used stone'))+1.1):ev.append((A(f('He used stone'))+o+.25,'thud',.8))
ev+=[(A(f('Then, around 2180'))+.6,'rumble',.7),(A(f('In Egypt, to erase'))+1.2,'scrape',.35),(A(f('After that, silence')),'wind',1.),(A(f('And for nearly')),'wind',.8),(.1,'boom',.35),(A(f('This is the entire')),'boom',.45),(A(f('It is the last hiero'))-.1,'boom',.4),(A(f('And suddenly'))+.2,'ding',.5)]
for i in first-{0}:ev.append((A(i)-1.1,'whoosh',.5))
x=score.effects(ev,TOT)[:N]
o=v[:,None]+m+x[:,None]*.5;o/=max(1,np.abs(o).max()/.95);sf.write('tmp/pre.wav',o.astype(np.float32),sr)
r=subprocess.run(['ffmpeg','-y','-i','tmp/pre.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','-ac','2','tmp/mix.wav'],capture_output=True)
print(len(ev),r.returncode);subprocess.run("ffmpeg -i tmp/mix.wav -af ebur128 -f null - 2>&1 | tail -9 | grep -E 'I:|LRA:'",shell=True)
def T(t):h=int(t//3600);return f'{h:02d}:{int(t%3600//60):02d}:{t%60:06.3f}'.replace('.',',')
O=[]
for s in S:
    w=s['text'].split();n=max(1,round(len(s['text'])/42+.3));c=[w[len(w)*i//n:len(w)*(i+1)//n] for i in range(n)];L=sum(map(lambda q:len(' '.join(q)),c));t=s['a']
    for q in c:
        if q:d=(s['b']-s['a'])*len(' '.join(q))/L;O.append(f"{len(O)+1}\n{T(t)} --> {T(t+d)}\n{' '.join(q)}\n");t+=d
open('out/egypt.srt','w').write('\n'.join(O))
