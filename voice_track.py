"""Say every beat of a story, sentence by sentence, and give back the sound with the start and end of each sentence."""
import re,numpy as np
from tts import say as _ks,phon
from tts_piper import say as _ps
def say(p,voice,speed):return _ps(p,voice[6:],speed) if voice.startswith('piper:') else _ks(p,voice,speed)
PIPER=lambda v:v.startswith('piper:')
SR=24000
def track(beats,voice,speed,lead=.7,inner=.38):
    out=[];t=lead;T={}
    for b in beats:
        ss=[];st=t
        for k,s in enumerate(re.findall(r'[^.?!]+[.?!]',b['say'])):
            a=say(s.strip() if PIPER(voice) else phon(s.strip()),voice,b.get('speed',speed));a=a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.12
            if k:t+=b.get('inner',inner)
            nz=np.where(np.abs(a)>.012)[0];a=a[max(0,nz[0]-480):nz[-1]+1600];a[:120]*=np.linspace(0,1,120);a[-600:]*=np.linspace(1,0,600)
            out.append((t,a));ss.append((round(t,2),round(t+len(a)/SR,2)));t+=len(a)/SR
        t+=b.get('gap',.6);T[b['id']]=dict(at=st,end=t,s=ss)
    V=np.zeros(int((t+.1)*SR))
    for a0,a in out:i=int(a0*SR);V[i:i+len(a)]+=a[:len(V)-i]
    return V,T,t
