"""python3 dumb/vsnd.py -> dumb/out/vmix{1,2,3}.wav: voice + effects cut by edlN.json, new continuous music"""
import json
s=open('dumb/snd.py').read();i=s.index("sec(0,a('open4')");j=s.index('m=(mus+g[');k=s.index('# ---------- effects');e=s.index('en=np.sqrt(uniform')
PA,PB=s[:i],s[k:e];exec(PA);exec(PB);FX,VO,A0,B0=fx.copy(),v.copy(),a,b
import numpy as np
rms=lambda x:float(20*np.log10(np.sqrt((x**2).mean())+1e-9));B=lambda x:g['bp'](x.astype(np.float32),300,5000)
def make(n):
    C=json.load(open(f'dumb/out/edl{n}.json'))['cuts'];at={};O=[];t=0
    for x,k_,m in C:at[k_]=t;O.append((x,m/30,t));t+=m/30
    S_=int(t*SR);v=np.zeros(S_,np.float32);fx=np.zeros((2,S_),np.float32);fd=int(.02*SR)
    for x,d,o in O:
        p,q=int(x*SR),int(o*SR);z=min(int(d*SR),S_-q);w=np.ones(z,np.float32);w[:fd]=np.linspace(0,1,fd);w[-fd:]=np.linspace(1,0,fd);v[q:q+z]+=VO[p:p+z]*w;fx[:,q:q+z]+=FX[:,p:p+z]*w
    a=lambda i:at[i];mus[:]=0;send[:]=0
    if n==1:
        sec(0,a('test11'),124,[C_,Am,F_,G_],dict(tuba=.8,pizz=1,mar=.5,hat=.5,half=.4),M)
        sec(a('test11'),a('test14'),96,[Am,dim],dict(stac8=.6,dark=.6))
        sec(a('test14'),a('test18')-.9,140,[C_,G_,Am,F_],dict(mar16=.8,bass=.6,hat=.5,four=.4,brass=.4))
        sec(a('test18'),a('night0'),72,[Am,dim],dict(dark=1.2));sec(a('night0'),t-.1,84,[Am,F_,dim,E7],dict(dark=.9,stac8=.45,bells=.5))
    if n==2:
        sec(0,a('night8'),116,[C_,Am,F_,G_],goofy,M)
        sec(a('night8'),a('night16'),108,[F_,G_,C_,Am],dict(pad=.9,mar=.7,bass=.6,half=.45),M)
        sec(a('night16'),a('night21'),90,[Am,F_,C_,E7],dict(stac8=.5,pad=.7,bells=.5));sec(a('night21'),t-.1,104,[C_,Am,F_,G_],dict(tuba=.7,pizz=.8,hat=.35))
    if n==3:
        sec(0,a('factory19'),110,[Am,F_,Dm,E7],dict(dark=1,brass=.6,stac8=.6));sec(a('factory19'),a('seven0'),92,[C_,dim],dict(tuba=.8,pizz=.8))
        sec(a('seven0'),a('seven3'),96,[Am,dim],dict(dark=1.1,stac8=.7,epic=.3));sec(a('seven4'),a('seven5')-.3,60,[Am],dict(dark=.9))
        sec(a('seven6'),a('seven7'),74,[F_,G_],dict(piano=.95,pad=.9));sec(a('seven7'),a('seven8'),120,[C_,G_],dict(tuba=.8,pizz=.8,hat=.4))
        sec(a('seven9'),t-.1,150,[Am,F_,Dm,E7],dict(stac=.85,four=.6,bass8=.7,brass=.6,hat=.5))
    if n==4:
        sec(0,a('plan3'),100,[Am,F_,C_,G_],dict(stac8=.6,pad=.7,half=.5));sec(a('plan3'),a('plan7'),126,[Am,F_,C_,G_],dict(stac=.6,bass8=.6,beat=.6,hat=.5,brass=.35))
        sec(a('plan7'),a('plan10'),112,[C_,dim],dict(tuba=.9,pizz=.9));sec(a('plan10'),a('factory0'),144,[C_,Am,F_,G_],dict(mar16=.8,tuba=.7,beat=.6,hat=.6,brass=.4),M)
        sec(a('factory0'),a('factory1'),92,[F_,C_],dict(pad=1,bells=1,mar=.4));sec(a('factory1'),t-.1,92,[Am,dim],dict(tuba=.5,dark=1,stac8=.4))
    if n==5:
        sec(0,a('factory10'),112,[C_,dim,F_,G_],dict(tuba=.9,brass=.5,pizz=.8,hat=.3),M);sec(a('factory10'),a('seven11'),92,[Am,F_,Dm,E7],dict(dark=.9,stac8=.6,piano=.4))
        sec(a('seven11'),a('seven15'),140,[C_,Am,F_,G_],dict(stac=.6,beat=.8,bass8=.7,brass=.7,mar16=.5,hat=.6),M);sec(a('seven15'),a('seven17'),112,[C_,dim],dict(tuba=.9,pizz=.9))
        sec(a('seven17'),t-.1,128,[C_,Am,F_,G_],dict(beat=.7,tuba=.7,brass=.5,mar=.6,hat=.5))
    if n==6:
        sec(0,a('night18'),80,[F_,G_,Em,Am],dict(piano=.85,pad=.7,bells=.4));sec(a('night18'),a('factory6'),70,[Am,F_,Dm,E7],dict(piano=.9,pad=.8,dark=.4))
        sec(a('factory6'),a('factory7'),70,[Am],dict(dark=1.3));sec(a('factory7'),a('seven9'),78,[F_,G_,Em,Am],dict(piano=.8,pad=.8))
        sec(a('seven9'),a('end2'),150,[Am,F_,Dm,E7],dict(stac=.85,four=.6,bass8=.7,brass=.6,hat=.5));sec(a('end2'),t-.1,96,[F_,G_,C_,Am],dict(pad=.9,mar=.6,bass=.5,half=.4,bells=.5),M)
    m=(mus+g['verb'](send)*.75)[:,:S_];m=np.stack([g['hp'](c,35) for c in m]);w=int(4*SR);en=np.sqrt(uniform_filter1d((m**2).mean(0),w)+1e-9);m=m*uniform_filter1d(np.clip(.09/np.maximum(en,.015),.4,2.4),int(1.5*SR))*.85
    en=np.sqrt(uniform_filter1d(v**2,int(.12*SR)).clip(0));sp=np.clip(uniform_filter1d(np.clip(en/.03,0,1),int(.3*SR))*1.3,0,1);m*=1-.6*sp;fx*=1-.35*sp
    mg=[];dg=np.ones(S_,np.float32)
    for x,k_,_ in C:
        p,q=int((at[k_]+A0(k_)-x)*SR),int((at[k_]+B0(k_)-x)*SR);q=min(q,S_);d=rms(B(v[p:q]))-rms(B((m+fx).mean(0)[p:q]));dg[max(0,p-3000):q+1500]=min(1,10**((d-8)/20));mg.append((round(max(d,8),1),k_))
    dg=uniform_filter1d(dg,int(.12*SR));m*=dg;fx*=dg
    mix=(m*.95+fx+v*1.05)*1.15;l=np.abs(mix).max(0);w=int(.004*SR);mix*=uniform_filter1d(np.minimum(1,.86/np.maximum(maximum_filter1d(l,w*2),1e-6)),w)
    f=int(.3*SR);mix[:,-f:]*=np.linspace(1,0,f);sf.write(f'dumb/out/vmix{n}.wav',mix.T,SR);print(n,round(t,2),'lowest voice margin dB',sorted(mg)[:4])
import sys
for n in map(int,sys.argv[1:] or '123456'):make(n)
