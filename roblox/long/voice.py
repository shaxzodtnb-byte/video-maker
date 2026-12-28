"""script.txt -> out/voice.wav + timing.json. Kokoro, three voices: H hero, S server (robot), N Seven (small, high)."""
import json,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from scipy.signal import resample,butter,sosfilt
SR=24000;V=os.environ.get('VOICE','/home/user/rb/voice/');K=Kokoro(V+'kokoro-v1.0.onnx',V+'voices-v1.0.bin');os.makedirs('out/v',exist_ok=True)
def trim(a):e=np.abs(a);q=np.where(e>.01)[0];return a[max(0,q[0]-300):q[-1]+1400]
def say(sp,t):
    if sp=='H':return trim(K.create(t,voice='am_puck',speed=.98,lang='en-us')[0])
    if sp=='N':
        a=trim(K.create(t,voice='am_fenrir' if 0 else 'af_heart',speed=.86,lang='en-us')[0]);return resample(a,int(len(a)/1.24)).astype(np.float32)
    a=trim(K.create(t,voice='am_onyx',speed=.92,lang='en-us')[0]);a=resample(a,int(len(a)*1.07));n=np.arange(len(a))/SR
    b=.55*a+.6*a*np.sin(2*np.pi*62*n);
    for d,g in((.011,.45),(.023,.3),(.19,.16)):k=int(d*SR);b=np.concatenate([b,np.zeros(max(0,len(a)+k-len(b)))]);b[k:k+len(a)]+=g*a
    b=np.tanh(b*2.2);return sosfilt(butter(2,[130,6500],'band',fs=SR,output='sos'),b).astype(np.float32)
t=.25;L=[];A=[]
for r in open('script.txt').read().strip().split('\n'):
    i,sp,post,tx=r.split('|');f=f'out/v/{i}.wav'
    if sp=='Q':a=np.zeros(10,np.float32);d=0
    else:
        if os.path.exists(f) and os.path.exists(f+'.t') and open(f+'.t').read()==sp+tx:a=sf.read(f)[0].astype(np.float32)
        else:a=say(sp,tx);a=a/np.abs(a).max()*{'H':.9,'S':.72,'N':.8}[sp];sf.write(f,a,SR);open(f+'.t','w').write(sp+tx)
        d=len(a)/SR
    L.append(dict(id=i,sp=sp,text=tx,a=round(t,3),b=round(t+(d or float(post)),3)));A.append(a);t+=d+float(post)+.14
    L[-1]['e']=round(t,3)
v=np.zeros(int((t+1)*SR),np.float32)
for s,a in zip(L,A):k=int(s['a']*SR);v[k:k+len(a)]+=a
sf.write('out/voice.wav',v,SR);json.dump(dict(total=round(t,3),lines=L),open('timing.json','w'),indent=0);print(t)
for s in L:print(s['id'],s['a'],round(s['b']-s['a'],2),end=' | ')
