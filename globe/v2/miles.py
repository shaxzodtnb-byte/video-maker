"""same timing as before, new words: every changed line is spoken at the speed that fills its old slot"""
import json,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
SR=24000;K=Kokoro('voice/kokoro-v1.0.onnx','voice/voices-v1.0.bin');T=json.load(open('timing_km.json'));F=T['fall'];v,_=sf.read('tmp/fall.wav');v=v.copy()
N={1:"Jump in, in Spain, and ten seconds later you're doing two hundred and twenty miles an hour.",3:"Now the mantle. Almost eighteen hundred miles of hot rock.",7:"But you're moving at six miles a second. You can't stop!"}
def say(x,s):
    a,_=K.create(x,voice='am_michael',speed=s,lang='en-us');q=np.where(np.abs(a)>.008)[0];return a[max(0,q[0]-300):q[-1]+1200]
for i,x in N.items():
    s=F['s'][i];d=s['b']-s['a'];sp=1.06
    for _ in range(5):
        a=say(x,sp);L=len(a)/SR
        if L<=d+.06 and L>d-.25:break
        sp*=L/d;sp=max(sp,.9)
    print(i,'slot',round(d,2),'new',round(L,2),'speed',round(sp,3));A=int(s['a']*SR);e=int((F['s'][i+1]['a'])*SR)-200;v[A:e]=0;v[A:A+len(a)]=a[:e-A];s['text']=x;s['b']=round(s['a']+min(L,d+.06),3)
sf.write('tmp/fall.wav',v,SR);json.dump(T,open('timing.json','w'),indent=0)
