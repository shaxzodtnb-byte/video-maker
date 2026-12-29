"""voice + gentle music + effects for the 3 Shorts -> vert/out/mixN.wav (run from roblox/long)"""
import json,sys
s=open('snd.py').read();j=s.index('sec(0,a(');fxi=s.index('# ---- effects');k=s.index('# ---- reverb + mix')
exec(s[:j]);exec(s[fxi:k]);exec(s[k:s.index("v,sr=sf.read('out/voice.wav')")])
from scipy.ndimage import uniform_filter1d,maximum_filter1d
FX=np.tanh(fx*.6)
v,sr=sf.read('out/voice.wav');V=resample_poly(v,2,1).astype(np.float32);V=np.pad(V,(0,max(0,N-len(V))))[:N]
nv,_=sf.read('vert/out/n3.wav');nv=resample_poly(nv,2,1).astype(np.float32);q=int(a('n3')*SR);V[q-int(.05*SR):int(a('n4')*SR)-2400]=0;V[q:q+len(nv)]=nv
V=hp(V,70);V=V+.25*hp(V,3500);TH=[M[2],M[3],M[0],M[1]]
def music(n,T):
    A=lambda i,o=0:T(L[i]['a']+o)
    if n==1:
        sec(0,A('g1'),84,[Am,F_],dict(pad=1,bells=.7,bass=.4))
        sec(A('g1',1.8),A('g6'),92,[F_,G_,Em,Am],dict(pad=1,bells=.8,mar=.5,bass=.4),TH)
        sec(A('g7'),sh_('g9',2,.42,T),118,[Am,Am,F_,E7],dict(pizz=.9,mar16=.6,pad=.7,bass=.5,hat=.3))
        sec(A('g10'),A('g10',3.3),84,[F_,C_],dict(piano=.9,pad=.8))
    if n==2:
        sec(0,A('l4'),112,[Am,Am,ch(44,'d'),E7],dict(pizz=.8,mar16=.5,pad=.7,bass=.5))
        sec(T(L['l4']['b']),A('l8'),100,[Am,E7],dict(tuba=.6,pizz=.9,hat=.35,pad=.4))
        sec(A('l8'),A('l10'),112,[Am,F_,Dm,E7],dict(mar16=.8,pad=.9,bass=.5,hat=.4))
        sec(sh_('l10',1,.25,T),A('z1'),116,prog,dict(mar=.8,pad=.8,bass=.5,beat=.45,hat=.4),M)
    if n==3:
        sec(0,A('c3',3.6),88,[Am,F_,Dm,E7],dict(piano=.8,pad=.9,mar16=.35,bass=.4))
        sec(A('n3'),A('n4',-.1),108,[C_,G_],dict(pizz=.9,bells=.7,pad=.5))
        sec(A('f9'),A('f13'),80,[F_,G_,C_,Am],dict(piano=1,pad=.9),TH)
        sec(A('f14'),sh_('f16',2,.5,T),120,[Am,F_,C_,G_],dict(mar16=.8,pad=1.1,bass=.6,stac=.35,half=.4))
        sec(A('h1',.6),T(359.8),84,[F_,C_],dict(bells=.8,pad=.7))
        sec(A('h9'),T(383.99),116,prog,dict(mar=.8,pizz=.7,pad=.7,bass=.5,beat=.4),M)
    if n==4:
        sec(0,A('z4'),96,[F_,G_,Em,Am],dict(bells=.9,pad=.8,pizz=.5),TH)
        sec(A('z4'),A('z10'),92,[C_,Am,F_,G_],dict(piano=1,pad=.9,bells=.5,bass=.4),M)
        sec(A('z10'),T(262.14),120,[Am,Am,F_,E7],dict(mar16=.7,pizz=.8,pad=.8,bass=.5,hat=.4))
    if n==5:
        sec(0,A('w7'),100,[Am,F_,Dm,E7],dict(pizz=.9,pad=.7,bass=.5,mar16=.4))
        sec(A('w7'),A('w13'),120,[Am,Am,F_,E7],dict(mar16=.8,pad=.9,bass=.6,hat=.4,beat=.4))
        sec(A('w13'),T(159.65),80,[F_,G_,C_,Am],dict(piano=1,pad=.9),TH)
    if n==6:
        sec(0,A('a5'),104,[Am,F_,Dm,E7],dict(pizz=.9,pad=.8,bass=.5,mar16=.35))
        sec(A('a5'),A('a10'),120,[Am,Am,F_,E7],dict(mar16=.8,pad=1,bass=.6,hat=.4,beat=.4))
        sec(A('a10'),T(300.04),100,[F_,G_,C_,Am],dict(bells=.9,pad=.8,mar=.5),M)
sh_=lambda i,j,f,T:T(sh(i,j,f))
def make(n):
    C=json.load(open(f'vert/edl{n}.json'))['cuts'];O=[];t=0
    for x,y,d in C:O.append((x,y,t,d));t+=d
    def T(z):
        for x,y,o,d in O:
            if x-.02<=z<=y+.13:return o+min(d,max(0,z-x))
        raise SystemExit(f'time {z} outside short {n}')
    S_=int(t*SR);v=np.zeros(S_,np.float32);fx=np.zeros((2,S_),np.float32);fd=int(.02*SR)
    for x,y,o,d in O:
        i,p,z=int(x*SR),int(o*SR),int(d*SR);z=min(z,S_-p);w=np.ones(z,np.float32);w[:fd]=np.linspace(0,1,fd);w[-fd:]=np.linspace(1,0,fd);v[p:p+z]+=V[i:i+z]*w;fx[:,p:p+z]+=FX[:,i:i+z]*w
    mus[:]=0;send[:]=0;music(n,T);m=(mus+verb(send)*.75)[:,:S_]
    m=np.stack([hp(c,35) for c in m]);w=int(4*SR);e=np.sqrt(uniform_filter1d((m**2).mean(0),w)+1e-9);g=np.clip(.10/np.maximum(e,.012),.4,2.6);m=m*uniform_filter1d(g,int(1.5*SR))*.8
    en=np.sqrt(uniform_filter1d(v**2,int(.12*SR)).clip(0));sp=uniform_filter1d(np.clip(en/.03,0,1),int(.3*SR));sp=np.clip(sp*1.3,0,1);m*=1-.6*sp;fx*=.75*(1-.5*sp)
    B=lambda b:bp(b,300,5000);U=[(l['id'],T(l['a']),T(l['b'])) for l in L.values() if any(x-.02<=l['a'] and l['b']<=y+.13 for x,y,_ in C)]
    dg=np.ones(S_,np.float32);bv,bo=B(v),B((m+fx).mean(0))
    for i,p,z in U:p,z=int(p*SR),int(z*SR);dg[max(0,p-3000):z+1500]=min(1,10**((r(bv[p:z])-r(bo[p:z])-11)/20))
    dg=uniform_filter1d(dg,int(.12*SR));m*=dg;fx*=dg
    mix=(m+fx+v*1.05)*1.12;l=np.abs(mix).max(0);w=int(.004*SR);mix*=uniform_filter1d(np.minimum(1,.86/np.maximum(maximum_filter1d(l,w*2),1e-6)),w)
    f=int(.35*SR);mix[:,-f:]*=np.linspace(1,0,f);sf.write(f'vert/out/mix{n}.wav',mix.T,SR)
    bo=B((m+fx).mean(0));print(n,round(t,2),'voice',round(r(v),1),'mus',round(r(m),1),'fx',round(r(fx),1),'lowest margin',min((round(r(bv[int(p*SR):int(z*SR)])-r(bo[int(p*SR):int(z*SR)]),1),i) for i,p,z in U),len(U),'lines')
for n in map(int,sys.argv[1:] or '123'):make(n)
