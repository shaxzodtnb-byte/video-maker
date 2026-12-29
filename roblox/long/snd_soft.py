"""no voice, gentle music: same sections as snd.py, but every section is re-orchestrated softly -> out/mix-soft.wav"""
s=open('snd.py').read();i=s.index('# hero theme');j=s.index('sec(0,a(');k=s.index('# ---- reverb + mix')
head,rest=s[:j],s[j:k]
exec(head)
_sec=sec;cnt=[0]
SOFT=[dict(bells=.55),dict(mar=.6),dict(pizz=.55),dict(piano=.6)]
def sec(t0,t1,bpm,prog,lay,mel=None):
    q=cnt[0];cnt[0]+=1;n={}
    fast=bpm>125
    n['pad']=max(.75,lay.get('pad',0))
    if 'piano' in lay:n['piano']=max(.8,lay['piano']*.9)
    if 'bells' in lay:n['bells']=lay['bells']*.8
    if 'pizz' in lay:n['pizz']=lay['pizz']*.8
    if 'mar' in lay or 'mar16' in lay:n['mar']=.7
    if fast or 'stac' in lay:n['mar16' if q%2 else 'pizz']=.6
    if 'stac8' in lay or 'dark' in lay:n['bells']=max(.6,n.get('bells',0))
    if len(n)<3:
        for a_,b_ in SOFT[q%4].items():n.setdefault(a_,b_)
    n['bass']=.28
    _sec(t0,t1,min(bpm,92) if fast else bpm,prog,n,mel or ([M[2],M[3],M[0],M[1]] if q%3==0 and prog[0] in(F_,) else None))
exec(rest)
exec(s[k:s.index("v,sr=sf.read('out/voice.wav')")])
# keep effects low: no loud hits
fx=np.stack([np.tanh(lp(c,5200)*.55) for c in fx])*.42
m=np.stack([hp(c,35) for c in mus])*.5
from scipy.ndimage import uniform_filter1d,maximum_filter1d
# slow levelling so quiet and busy parts sit close together; real rests stay quiet
w=int(4*SR);e=np.sqrt(uniform_filter1d((m**2).mean(0),w)+1e-9);g=np.clip(.10/np.maximum(e,.012),.4,2.6);g=uniform_filter1d(g,int(1.5*SR));m*=g
mix=(m+fx)*1.15;lim=np.abs(mix).max(0);w=int(.004*SR);g=np.minimum(1,.86/np.maximum(maximum_filter1d(lim,w*2),1e-6));mix*=uniform_filter1d(g,w)
f=int(.8*SR);mix[:,-f:]*=np.linspace(1,0,f);sf.write('out/mix-soft.wav',mix.T,SR);print('sections',cnt[0],'rms',r(m),r(fx),r(mix))
for a_ in range(0,int(D),20):print(a_,round(r(mix[:,a_*SR:(a_+20)*SR]),1),end=' | ')
