"""python3 rule/snd.py EP (from roblox/long) -> rule/out/mix{EP}.wav: voices + music by mood + effects"""
import sys;EP=sys.argv[1]
SRC=open("dumb/snd.py").read().replace("dumb/tm.json",f"rule/tm{EP}.json").replace("dumb/out/voice.wav",f"rule/out/voice{EP}.wav")
I_=SRC.index("sec(0,a('open4')");J_=SRC.index('m=(mus+g[');K_=SRC.index('# ---------- effects');E0=SRC.index("E=[('open1'");E1=SRC.index("v,sr=sf.read('rule/out/voice");EE=SRC.index('en=np.sqrt(uniform')
exec(SRC[:I_])
if EP=='1':
    sec(0,a('d9'),118,[C_,Am,F_,G_],goofy|dict(half=.4),M)
    sec(a('d9'),a('d12'),124,[C_,dim,F_,G_],dict(tuba=.9,pizz=.8,stac8=.5,hat=.4))
    sec(a('d12'),a('d13')-.15,96,[Am,dim],dict(stac8=.6,dark=.5))
    sec(b('d13')+.35,a('d16'),80,[Am,dim],dict(dark=1.2,stac8=.5))
    sec(a('d16'),a('d17'),140,[Am,F_],dict(stac=.8,four=.5,epic=.4))
    sec(a('d17'),a('d19')-.1,92,[Am,dim],dict(tuba=.7,pizz=.6))
    sec(a('d19'),a('d21')+1.0,150,[Am,F_,C_,G_],dict(stac=.7,beat=.7,bass8=.6,brass=.5,hat=.5))
    sec(a('d22')-.5,a('d23'),132,[C_,F_,C_,G_],dict(mar16=.7,tuba=.7,beat=.6,brass=.5,hat=.5))
    sec(a('d23'),a('d25')-.3,104,[C_,Am,F_,G_],dict(tuba=.7,pizz=.8,hat=.3))
    sec(a('d27')-.3,a('d28'),120,[C_,Am,F_,G_],goofy|dict(half=.4,brass=.3),M)
    sec(b('d28')+.1,tot-.3,126,[C_,G_],dict(tuba=.9,pizz=.9))
else:
    sec(0,a('s6'),116,[C_,Am,F_,G_],goofy|dict(half=.4),M)
    sec(a('s6'),a('s8'),108,[C_,dim,F_,G_],dict(tuba=.9,brass=.4,pizz=.8,hat=.3))
    sec(a('s8'),a('s10'),116,[C_,Am,F_,G_],goofy)
    sec(a('s12')-.2,a('s14'),92,[Am,F_,Dm,E7],dict(dark=.9,stac8=.6,half=.3))
    sec(a('s14'),a('s18')-.2,128,[Am,F_,Dm,E7],dict(stac=.6,bass8=.5,hat=.4,half=.4))
    sec(a('s18')-.1,a('s22')-.1,70,[F_,G_,Em,Am],dict(piano=.95,pad=.7),[M[2],M[3],M[0],M[1]])
    sec(a('s22'),a('s25')-.2,80,[F_,G_,C_,Am],dict(piano=.9,pad=.9,bells=.5))
    sec(a('s25')-.2,a('s27'),74,[Am,F_],dict(piano=.8,pad=.7))
    sec(a('s27'),b('s29')+.1,128,[C_,Am,F_,G_],dict(mar16=.7,tuba=.6,beat=.6,brass=.4,hat=.5),M)
    sec(b('s29')+.1,tot-.3,132,[C_,G_],dict(mar16=.7,tuba=.8,beat=.6,hat=.5))
exec(SRC[J_:K_]);exec(SRC[K_:E0])
if EP=='1':
    E=[('d0',1.0,quack(.8),.4),('d1',.9,quack(),.45),('d1',2.5,quack(1.05),.4),('d1',2.8,quack(.95),.4),('d2',.05,thud(),.3),('d3',.1,engine(1.8),.14),('d4',1.0,thud(),.25),('d5',1.6,good(),.1),('d8',1.0,cheer(1.5),.1),
     ('d10',.3,cheer(1.0),.12),('d11',.7,pop(),.3),('d13',.0,boom(),.4),('d14',.3,ding(64),.08),('d15',-.2,creak(.9),.3),('d15',.7,thud(),.5),('d15',1.1,creak(.6),.25),('d16',.1,thud(),.4),('d17',.9,wah(),.08),
     ('d19',.1,pop(),.3),('d19',.9,whoosh(.5),.2),('d21',.8,creak(.6),.2),('d21',1.1,boom(2.2),.75),('d21',1.3,thud(),.6),('d21',1.6,thud(),.5),('d21',2.0,thud(),.4),('d21',2.5,thud(),.3),('d22',.1,cheer(2),.13),
     ('d23',.8,quack(.9),.25),('d25',.15,pop(),.3),('d25',.8,quack(.8),.4),('d26',.5,wah(),.16),('d28',.95,quack(),.5),('d28',1.25,quack(.95),.5),('d28',1.5,thud(),.35)]
    quacks('d9',12,.5,.14);quacks('d7',4,.35,.1);quacks('d20',9,.1,.17);quacks('d18',3,.1,.12)
else:
    E=[('s0',1.1,ding(88),.14),('s2',.6,pop(),.35),('s3',.05,good(),.16),('s5',.9,good(),.1),('s6',1.0,bad(),.1),('s7',2.2,ding(74),.1),('s9',.2,pop(),.25),('s9',1.5,cheer(.9),.1),('s10',0,bad(),.3),('s12',1.4,thud(),.4),('s13',2.2,boom(),.3),
     ('s14',.2,pop(),.25),('s15',0,bad(),.3),('s16',.7,quack(),.3),('s16',1.0,quack(1.1),.3),('s17',0,bad(),.35),('s20',.1,wind(1.6),.16),('s21',.9,ding(84),.14),('s21',1.2,ding(91),.1),('s22',-.05,good(),.3),('s22',.9,cheer(.9),.06),
     ('s27',.3,pop(),.25),('s27',1.1,pop(),.25),('s27',2.6,bad(),.1),('s27',3.3,boom(),.4),('s27',4.4,cheer(1.5),.14),('s29',.1,thud(),.3),('s29',1.85,cheer(1.3),.2)]
    for q in range(3):E.append(('s18',.4+q*.5,blip(880),.14))
for i,o,x,v in E:put(a(i)+o,x,v)
exec(SRC[E1:EE])
en=np.sqrt(uniform_filter1d(v**2,int(.12*SR)).clip(0));sp=np.clip(uniform_filter1d(np.clip(en/.03,0,1),int(.3*SR))*1.3,0,1);m*=1-.6*sp;fx*=1-.35*sp
rms=lambda x:float(20*np.log10(np.sqrt((x**2).mean())+1e-9));B=lambda x:bp(x.astype(np.float32),300,5000)
dg=np.ones(N,np.float32);mg=[]
for l in TM['lines']:
    p,q=int(l['a']*SR),min(N,int(l['b']*SR));d=rms(B(v[p:q]))-rms(B((m+fx).mean(0)[p:q]));dg[max(0,p-3000):q+1500]=min(1,10**((d-9)/20));mg.append((round(d,1),l['id']))
dg=uniform_filter1d(dg,int(.12*SR));m*=dg;fx*=dg
mix=(m*.95+fx+v*1.05)*1.15;l=np.abs(mix).max(0);w=int(.004*SR);mix*=uniform_filter1d(np.minimum(1,.86/np.maximum(maximum_filter1d(l,w*2),1e-6)),w)
f=int(.3*SR);mix[:,-f:]*=np.linspace(1,0,f);sf.write(f'rule/out/mix{EP}.wav',mix.T,SR);print(EP,round(tot,2),'raw margins (ducked to >=9)',sorted(mg)[:5],'peak',float(np.abs(mix).max()))
