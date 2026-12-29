"""script.txt -> out/voice.wav + timing.json (Kokoro): H boy narrator, M little sister, X monster."""
import json,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from scipy.signal import resample
SR=24000;V='/home/user/rb/voice/';K=Kokoro(V+'kokoro-v1.0.onnx',V+'voices-v1.0.bin');os.makedirs('out/v',exist_ok=True)
def trim(a):e=np.abs(a);q=np.where(e>.01)[0];return a[max(0,q[0]-300):q[-1]+1300]
def say(sp,t):
    if sp=='H':return trim(K.create(t,voice='am_puck',speed=1.08,lang='en-us')[0])
    if sp=='M':a=trim(K.create(t,voice='af_heart',speed=.9,lang='en-us')[0]);return resample(a,int(len(a)/1.22)).astype(np.float32)
    a=trim(K.create(t,voice='am_onyx',speed=1.0,lang='en-us')[0]);return resample(a,int(len(a)*1.22)).astype(np.float32)
t=.3;L=[];A=[]
for r in open('script.txt').read().strip().split('\n'):
    i,sp,post,tx=r.split('|')
    a=np.zeros(10,np.float32) if sp=='Q' else say(sp,tx);d=0 if sp=='Q' else len(a)/SR
    if d:a=a/np.abs(a).max()*.88
    L.append(dict(id=i,sp=sp,text=tx,a=round(t,3),b=round(t+(d or float(post)),3)));A.append(a);t+=d+float(post)+.1
v=np.zeros(int((t+1)*SR),np.float32)
for s,a in zip(L,A):k=int(s['a']*SR);v[k:k+len(a)]+=a
sf.write('out/voice.wav',v,SR);json.dump(dict(total=round(t,3),lines=L),open('timing.json','w'),indent=0);print(t,[(s['id'],s['a']) for s in L])
