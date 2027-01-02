"""rule/script.txt -> rule/out/voice.wav + rule/tm.json; run from roblox/long. Lines are cached by text."""
import sys,json,os,re,hashlib,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from scipy.signal import resample,butter,sosfilt
SR=24000;EP=sys.argv[1];V='/home/user/rb/voice/';K=Kokoro(V+'kokoro-v1.0.onnx',V+'voices-v1.0.bin');os.makedirs('rule/out/c',exist_ok=True)
#       voice, speed, pitch (>1 = higher), gain
CAST={'T':('am_puck',.98,1,.9),'S':('af_heart',.9,1.24,.8),'L':('af_bella',1.0,1.06,.85),'B':('bm_lewis',1.0,.97,.88),'D':('am_michael',1.05,.94,.86),
 'W':('bm_george',.92,.95,.86),'P':('bf_emma',1.0,1,.86),'M':('am_onyx',1.02,.97,.9),'N':('af_nicole',1.12,1,.95),'X':('af_kore',.95,.86,.8)}
CAST['G']=('am_onyx',1.0,.66,.95);CAST['N']=('af_sarah',1.02,1,.86)
def trim(a):e=np.abs(a);q=np.where(e>.01)[0];return a[max(0,q[0]-300):q[-1]+1400]
def say(sp,t):
    v,s,p,g=CAST[sp];f='rule/out/c/'+hashlib.md5(f'{v}{s}{p}{t}'.encode()).hexdigest()+'.npy'
    if os.path.exists(f):a=np.load(f)
    else:
        a=trim(K.create(t,voice=v,speed=s*(1/p if p!=1 and sp!='S' else 1),lang='en-gb' if v[0]=='b' else 'en-us')[0])
        if p!=1:a=resample(a,int(len(a)/p)).astype(np.float32)
        if sp=='X':a=a+.45*np.concatenate([np.zeros(260,np.float32),a[:-260]]);a=np.tanh(a*1.6)/1.3
        np.save(f,a)
    return a/np.abs(a).max()*g
PAUSE={}  # line id -> extra silence after it
t=.15;L=[];A=[];sec=''
for r in open(f'rule/script{EP}.txt'):
    r=r.rstrip('\n')
    if r.startswith('=='):sec=r[3:];n=0;t+=.5 if L else 0;continue
    m=re.match(r'([A-Z])\| (.*?)(?: \{([\d.]+)\})?$',r)
    if not m:continue
    sp,tx,pa=m.groups();a=say(sp,tx);L.append(dict(id=f'{sec}{n}',sp=sp,text=tx,a=round(t,3),b=round(t+len(a)/SR,3)));n+=1;A.append(a)
    t+=len(a)/SR+.17+float(pa or 0)
t+=1.2;v=np.zeros(int((t+1)*SR),np.float32)
for s,a in zip(L,A):k=int(s['a']*SR);v[k:k+len(a)]+=a
sf.write(f'rule/out/voice{EP}.wav',v,SR)
n=int(t*30)+2;E=[np.sqrt((v[max(0,int((i/30-.03)*SR)):int((i/30+.03)*SR)]**2).mean()) if i/30<t else 0 for i in range(n)];env=''.join(str(min(9,int(x*36))) for x in E)
json.dump(dict(total=round(t,3),env=env,lines=L),open(f'rule/tm{EP}.json','w'),indent=0);print('%d:%04.1f'%(t//60,t%60),len(L),'lines');
s0=None
for l in L:
    s=l['id'].rstrip('0123456789')
    if s!=s0:print(s,round(l['a'],1));s0=s
