import numpy as np,soundfile as sf,json
from kokoro_onnx import Kokoro
K=Kokoro('/tmp/eg/voice/kokoro-v1.0.onnx','/tmp/eg/voice/voices-v1.0.bin')
L=["This grandpa has never played an obby.","Jump one. Easy!","Jump two. Too easy!","Jump three...","Oh no.","But grandpa never gives up!","Grandpa... is a legend."]
for i,t in enumerate(L):
    a,sr=K.create(t,voice='am_puck',speed=1.05,lang='en-us');q=np.where(np.abs(a)>.008)[0];a=a[max(0,q[0]-300):q[-1]+1200];sf.write(f'tmp/l{i}.wav',a,sr);print(i,round(len(a)/sr,2))
