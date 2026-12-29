"""python3 swap/snd.py ep... -> swap/out/mixN.wav (run from roblox/long): voice + gentle music + effects"""
import json,sys
s=open('snd.py').read();j=s.index('sec(0,a(');fxi=s.index('# ---- effects');k=s.index('# ---- reverb + mix')
head=s[:j]
import numpy as np,soundfile as sf
from scipy.signal import resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
import re
for n in map(int,sys.argv[1:]):
    T_=json.load(open(f'swap/ep{n}.json'));L=T_['lines'];tot=T_['total']
    g={'__name__':'x'};exec(head,g)
    exec(s[k:s.index("v,sr=sf.read('out/voice.wav')")],g)
    SR=g['SR'];N=int(tot*SR);A=lambda i:L[i]['a']
    mus=g['mus'];mus[:]=0;g['send'][:]=0
    Am,F_,Dm,E7,C_,G_=[g[x] for x in('Am','F_','Dm','E7','C_','G_')];sec=g['sec'];M=g['M']
    q=len(L)//4
    sec(0,A(q),104,[Am,F_,Dm,E7],dict(pizz=.8,pad=.8,bass=.4,mar16=.3))
    sec(A(q),A(2*q),112,[Am,Am,F_,E7],dict(mar16=.6,pad=.8,bass=.5,hat=.35))
    sec(A(2*q),A(3*q),118,[F_,G_,Em] if False else [F_,G_,C_,Am],dict(pizz=.9,pad=.8,bass=.5,hat=.3,beat=.35))
    sec(A(3*q),min(tot,len(mus[0])/SR-1),124,[Am,Am,F_,E7],dict(mar16=.8,pad=1,bass=.6,hat=.4,beat=.4))
    m=(mus+g['verb'](g['send'])*.75)[:,:N];m=np.pad(m,((0,0),(0,max(0,N-m.shape[1]))))
    m=np.stack([g['hp'](c,35) for c in m]);w=int(4*SR);e=np.sqrt(uniform_filter1d((m**2).mean(0),w)+1e-9);m=m*uniform_filter1d(np.clip(.09/np.maximum(e,.012),.4,2.6),int(1.5*SR))*.8
    v,sr=sf.read(f'swap/out/ep{n}.wav');v=resample_poly(v,2,1).astype(np.float32)[:N];v=np.pad(v,(0,N-len(v)));v=g['hp'](v,70);v=v+.25*g['hp'](v,3500)
    # swooshes on cuts and zaps on lightning lines
    rg=np.random.default_rng(n);fx=np.zeros(N,np.float32)
    def put(t,x,a):
        i=int(t*SR);x=x[:max(0,N-i)];fx[i:i+len(x)]+=a*x
    for i,l in enumerate(L):
        if i:
            z=int(.22*SR);x=rg.standard_normal(z);x=uniform_filter1d(x,6)*np.sin(np.linspace(0,np.pi,z))**2;put(l['a']-.1,x.astype(np.float32),.06)
        if re.search(r'lightning|sparks|slapped|swap|flash|slammed|shoved|ripped',l['text'],re.I) and i>2:
            z=int(.7*SR);t=np.arange(z)/SR;x=np.sign(np.sin(2*np.pi*(90+500*np.exp(-t*6))*t+6*np.sin(2*np.pi*57*t)))*np.exp(-t*5)+rg.standard_normal(z)*np.exp(-t*14);put(l['a']+.1,(x*.5).astype(np.float32),.11)
    en=np.sqrt(uniform_filter1d(v**2,int(.12*SR)).clip(0));sp=uniform_filter1d(np.clip(en/.03,0,1),int(.3*SR));sp=np.clip(sp*1.3,0,1);m*=1-.6*sp;fx*=1-.4*sp
    mix=(m+fx+v*1.05)*1.12;lim=np.abs(mix).max(0);w=int(.004*SR);mix*=uniform_filter1d(np.minimum(1,.86/np.maximum(maximum_filter1d(lim,w*2),1e-6)),w)
    f=int(.35*SR);mix[:,-f:]*=np.linspace(1,0,f);sf.write(f'swap/out/mix{n}.wav',mix.T,SR)
    rms=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-9)),1);print(n,round(tot,1),'voice',rms(v),'mus',rms(m),'fx',rms(fx))
