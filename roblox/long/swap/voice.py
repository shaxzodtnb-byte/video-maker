"""roblox/swap/script.txt -> long/swap/out/epN.{wav,json}; run from roblox/long"""
import json,os,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from scipy.signal import resample
SR=24000;V=os.environ.get('VOICE','/home/user/rb/voice/');K=Kokoro(V+'kokoro-v1.0.onnx',V+'voices-v1.0.bin');os.makedirs('swap/out',exist_ok=True)
def trim(a):e=np.abs(a);q=np.where(e>.01)[0];return a[max(0,q[0]-300):q[-1]+1400]
def say(sp,t):
    if sp=='T':return trim(K.create(t,voice='am_puck',speed=1.04,lang='en-us')[0])
    if sp=='S':a=trim(K.create(t,voice='af_heart',speed=.9,lang='en-us')[0]);return resample(a,int(len(a)/1.24)).astype(np.float32)
    a=trim(K.create(t,voice='am_fenrir',speed=1.08,lang='en-us')[0]);return resample(a,int(len(a)*1.05)).astype(np.float32)
txt=open('../swap/script.txt').read()
for sec in re.split(r'^### ',txt,flags=re.M)[1:]:
    m=re.match(r'EPISODE (\d)',sec)
    if not m:continue
    n=int(m.group(1));t=.15;L=[];A=[]
    for i,r in enumerate([l for l in sec.split('\n') if re.match(r'[TSR]\| ',l)]):
        sp,tx=r.split('|')[0],r.split('|')[1].strip()
        a=say(sp,tx);a=a/np.abs(a).max()*{'T':.9,'S':.8,'R':.82}[sp]
        L.append(dict(id=i,sp=sp,text=tx,a=round(t,3),b=round(t+len(a)/SR,3)));A.append(a);t+=len(a)/SR+.16;L[-1]['e']=round(t,3)
    t+=.6;v=np.zeros(int((t+1)*SR),np.float32)
    for s,a in zip(L,A):k=int(s['a']*SR);v[k:k+len(a)]+=a
    sf.write(f'swap/out/ep{n}.wav',v,SR);json.dump(dict(total=round(t,3),lines=L),open(f'swap/ep{n}.json','w'),indent=0);print(n,round(t,1),len(L))
