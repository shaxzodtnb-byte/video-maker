import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
SR=24000;K=Kokoro('voice/kokoro-v1.0.onnx','voice/voices-v1.0.bin');D={}
for b in open('s.txt').read().strip().split('#')[1:]:
    n,*L=[x for x in b.strip().split('\n') if x];n=n.strip();t=.1;S=[];A=[]
    for x in L:
        a,_=K.create(x,voice='am_michael',speed=1.06,lang='en-us');q=np.where(np.abs(a)>.008)[0];a=a[max(0,q[0]-300):q[-1]+1200]
        S.append(dict(text=x,a=round(t,3),b=round(t+len(a)/SR,3)));A.append((t,a));t+=len(a)/SR+.2
    tot=t+.25;v=np.zeros(int(tot*SR)+10,np.float32)
    for o,a in A:i=int(o*SR);v[i:i+len(a)]+=a[:len(v)-i]
    sf.write(f'tmp/{n}.wav',v,SR);D[n]=dict(total=tot,s=S);print(n,round(tot,1),[(s['a'],s['b']) for s in S])
json.dump(D,open('timing.json','w'),indent=0)
