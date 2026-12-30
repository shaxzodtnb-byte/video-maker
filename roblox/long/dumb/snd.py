"""python3 dumb/snd.py -> dumb/out/mix.wav (run from roblox/long): voices + music by mood + effects"""
import json,re,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
TM=json.load(open('dumb/tm.json'));L={l['id']:l for l in TM['lines']};tot=TM['total'];ids=[l['id'] for l in TM['lines']]
s=open('snd.py').read();head=s[:s.index('sec(0,a(')];k=s.index('# ---- reverb + mix')
head=head.replace("json.load(open('timing.json'))","json.load(open('dumb/tm.json'))");head=re.sub(r"T=\{\(i,j\).*?\n","T={};rs=np.random.RandomState(4)\n",head,count=1)
g={'__name__':'x'};exec(head,g);exec(s[k:s.index("v,sr=sf.read('out/voice.wav')")],g)
SR=g['SR'];N=int(tot*SR);mus,send,sec,M=g['mus'],g['send'],g['sec'],g['M'];ch=g['ch']
Am,F_,C_,G_,Dm,Em,E7=[g[x] for x in('Am','F_','C_','G_','Dm','Em','E7')];dim=ch(44,'d')
a=lambda i:L[i]['a'];b=lambda i:L[i]['b'];end=tot
goofy=dict(tuba=.75,pizz=.9,mar=.45,hat=.4);warm=dict(piano=.85,pad=.6);dark=dict(dark=1.1,stac8=.4)
sec(0,a('open4'),124,[C_,Am,F_,G_],dict(tuba=.8,pizz=1,mar=.5,hat=.5,half=.4))
sec(a('open4'),b('open4')+.2,132,[C_,G_],dict(stac=.8,brass=.6,epic=.5))
sec(a('open5'),a('town0')-.1,70,[Am],dict(dark=1.2))
sec(a('town0'),a('town12'),116,[C_,Am,F_,G_],goofy,M)
sec(a('town12'),a('town17'),100,[C_,dim,F_,G_],dict(tuba=.9,brass=.5,pizz=.8,hat=.3))
sec(a('town17'),a('town20'),116,[C_,Am,F_,G_],goofy)
sec(a('town20'),a('test0')-.2,80,[F_,G_,Em,Am],dict(piano=.85,pad=.7,bells=.4))
sec(a('test0'),a('test7'),120,[C_,Am,F_,G_],goofy,M)
sec(a('test7'),a('test10'),124,[C_,F_,C_,G_],dict(tuba=.8,pizz=.9,half=.5,hat=.5,brass=.4))
sec(a('test10'),a('test13')-.1,96,[Am,dim],dict(stac8=.6,dark=.6))
sec(a('test14'),b('test16')+.1,140,[C_,G_,Am,F_],dict(mar16=.8,bass=.6,hat=.5,four=.4,brass=.4))
sec(a('test18')-.2,a('test21'),72,[Am,dim],dict(dark=1.2))
sec(a('test21'),a('night0')-.3,112,[C_,G_],dict(mar=.8,pad=.5,bass=.4))
sec(a('night0'),a('night4'),84,[Am,F_,dim,E7],dict(dark=.9,stac8=.35,bells=.4))
sec(b('night4')+.1,a('night8')-.1,96,[Am,F_,Dm,E7],dict(stac8=.6,dark=.8,half=.3))
sec(a('night8'),a('night12'),108,[F_,G_,C_,Am],dict(pad=.9,mar=.7,bass=.6,half=.45,brass=.35),M)
sec(a('night12'),a('night15'),76,[Am,F_,Dm,E7],dict(dark=.9,piano=.5))
sec(a('night15'),a('night19'),90,[Am,F_,C_,E7],dict(stac8=.45,pad=.7,bells=.4))
sec(a('night19'),a('night21'),70,[F_,G_,Em,Am],dict(piano=.95,pad=.8),[M[2],M[3],M[0],M[1]])
sec(a('night21'),a('plan0')-.3,104,[C_,Am,F_,G_],dict(tuba=.6,pizz=.7,hat=.3))
sec(a('plan0'),a('plan3'),100,[Am,F_,C_,G_],dict(stac8=.6,pad=.7,half=.5))
sec(a('plan3'),a('plan6')+2,126,[Am,F_,C_,G_],dict(stac=.6,bass8=.6,beat=.6,hat=.5,brass=.35))
sec(a('plan7'),a('plan10'),112,[C_,dim],dict(tuba=.9,pizz=.9))
sec(a('plan10'),a('factory0')-.2,144,[C_,Am,F_,G_],dict(mar16=.8,tuba=.7,beat=.6,hat=.6,brass=.4),M)
sec(a('factory0'),b('factory0')+.1,92,[F_,C_],dict(pad=1,bells=1,mar=.4))
sec(a('factory1'),a('factory6'),92,[Am,dim],dict(tuba=.6,dark=.8,pizz=.5))
sec(a('factory6'),a('factory7'),70,[Am],dict(dark=1.3))
sec(a('factory7'),a('factory12'),78,[F_,G_,Em,Am],dict(piano=.7,pad=.7))
sec(a('factory12'),a('factory16'),110,[Am,F_,Dm,E7],dict(dark=1,brass=.8,epic=.55,stac8=.5))
sec(b('factory17')+.2,a('factory21'),92,[C_,dim],dict(tuba=.7,pizz=.6))
sec(a('factory21'),a('seven0')-.2,100,[Am,F_,C_,G_],dict(stac8=.6,pad=.8,bells=.4,half=.4))
sec(a('seven0'),a('seven3'),96,[Am,dim],dict(dark=1.1,stac8=.7,epic=.3))
sec(b('seven3')+.1,a('seven5')-.4,60,[Am],dict(dark=.9))
sec(a('seven6'),a('seven7'),74,[F_,G_],dict(piano=.95,pad=.9))
sec(a('seven7'),a('seven8'),120,[C_,G_],dict(tuba=.8,pizz=.8,hat=.4))
sec(a('seven9'),a('seven11')-.1,150,[Am,F_,Dm,E7],dict(stac=.85,four=.6,bass8=.7,brass=.6,hat=.5))
sec(a('seven11'),a('seven15'),140,[C_,Am,F_,G_],dict(stac=.6,beat=.8,bass8=.7,brass=.7,mar16=.5,hat=.6),M)
sec(a('seven15'),a('seven17'),112,[C_,dim],dict(tuba=.9,pizz=.9))
sec(a('seven17'),a('end0')-.2,128,[C_,Am,F_,G_],dict(beat=.7,tuba=.7,brass=.5,mar=.6,hat=.5))
sec(a('end0'),a('end2'),72,[F_,G_,C_,Am],dict(piano=.8,pad=.6))
sec(a('end2'),a('end5'),96,[F_,G_,C_,Am],dict(pad=.9,mar=.6,bass=.5,half=.4,bells=.5),M)
sec(a('end5'),a('end9'),116,[C_,Am,F_,G_],dict(tuba=.6,pizz=.8,mar=.6,hat=.4,half=.4),M)
sec(a('end9'),b('end10')+.3,92,[C_,dim],dict(tuba=.7,pizz=.6))
sec(a('end11'),end-.4,128,[C_,Am,F_,G_],dict(mar16=.7,tuba=.6,beat=.6,brass=.4,hat=.5,pad=.6),M)
m=(mus+g['verb'](send)*.75)[:,:N];m=np.pad(m,((0,0),(0,max(0,N-m.shape[1]))));m=np.stack([g['hp'](c,35) for c in m])
act=np.sqrt((m**2).mean(0));w=int(4*SR);e=np.sqrt(uniform_filter1d((m**2).mean(0),w)+1e-9);m=m*uniform_filter1d(np.clip(.09/np.maximum(e,.015),.4,2.4),int(1.5*SR))*.85
# ---------- effects
fx=np.zeros((2,N),np.float32);rg=np.random.default_rng(3);X=lambda d:np.arange(int(d*SR),dtype=np.float32)/SR
def put(t,x,v,pan=0):
    i=max(0,int(t*SR));x=np.asarray(x,np.float32)[:max(0,N-i)];fx[0,i:i+len(x)]+=v*x*min(1,1-pan);fx[1,i:i+len(x)]+=v*x*min(1,1+pan)
nz=lambda d:rg.standard_normal(int(d*SR)).astype(np.float32);bp,hp,lp=g['bp'],g['hp'],g['lp']
def whoosh(d=.24):x=nz(d);return bp(x,400,3800)*np.sin(np.linspace(0,np.pi,len(x)))**2
def ding(n=84,d=1.2):x=X(d);f=440*2**((n-69)/12);return (np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.01*x))*np.exp(-x*4)
def good():return sum(np.pad(ding(n,.9),(int(i*.09*SR),int((.4-i*.09)*SR))) for i,n in enumerate((79,83,86,91)))
def bad():x=X(.8);return np.tanh(2*(np.sin(2*np.pi*150*x)+np.sin(2*np.pi*158*x)))*np.minimum(1,(.8-x)*8)*.6
def wah():return np.concatenate([np.tanh(1.6*np.sin(2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*6*X(d))))/SR))*np.minimum(1,(d-X(d))*12) for f,d in((311,.24),(293,.24),(277,.24),(261,.7))])*.5
def quack(p=1):x=X(.17);f=(520-900*x)*p;ph=np.cumsum(f)/SR;y=np.sign(np.sin(2*np.pi*ph))*.6+np.sin(4*np.pi*ph);return bp(y.astype(np.float32),700,3200)*np.sin(np.pi*np.minimum(1,x/.17))**.6
def knock():x=X(.16);return np.sin(2*np.pi*170*x)*np.exp(-x*38)+.3*bp(nz(.16),300,1800)*np.exp(-x*60)
def boom(d=1.4):x=X(d);return np.sin(2*np.pi*(38*x+60*(1-np.exp(-x*9))/9))*np.exp(-x*3)+.35*lp(nz(d),300)*np.exp(-x*4)
def thud():x=X(.4);return np.sin(2*np.pi*(55*x+60*(1-np.exp(-x*25))/25))*np.exp(-x*9)+.3*lp(nz(.4),900)*np.exp(-x*22)
def creak(d=1.1):x=X(d);f=190+90*np.sin(2*np.pi*1.1*x)+25*np.sin(2*np.pi*9*x);return bp((np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))).astype(np.float32),300,2600)*np.sin(np.pi*x/d)*.5
def cheer(d=2.2):
    x=X(d);y=0
    for i in range(16):
        f=rg.uniform(230,620)*(1+.12*np.sin(2*np.pi*rg.uniform(1,3)*x+i));y=y+np.sin(2*np.pi*np.cumsum(f)/SR+i)*(.5+.5*np.sin(2*np.pi*rg.uniform(2,6)*x+i))
    y=bp((y*.12).astype(np.float32),350,3000)+.35*bp(nz(d),900,4200)*(.6+.4*np.abs(np.sin(2*np.pi*7*x)));return y*np.minimum(1,x*6)*np.minimum(1,(d-x)*1.6)
def engine(d=2.4):x=X(d);f=62+34*np.minimum(1,x);return lp(np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR)+nz(d)*.4).astype(np.float32),420)*np.sin(np.pi*x/d)
def blip(f=880):x=X(.09);return np.sin(2*np.pi*f*x)*np.minimum(1,(.09-x)*60)
def water(d=1.6):x=X(d);return bp(nz(d),900,5200)*(.5+.5*np.abs(np.sin(2*np.pi*5*x)))*np.sin(np.pi*x/d)
def wind(d=2.4):x=X(d);return bp(nz(d),200,900)*(np.sin(np.pi*x/d)**2)
def pop():x=X(.12);return np.sin(2*np.pi*(300*x+900*x*x/.12))*np.exp(-x*22)
def siren(d=2.6):x=X(d);return np.sign(np.sin(2*np.pi*np.cumsum(520+180*np.sign(np.sin(2*np.pi*1.4*x)))/SR))*.4*np.minimum(1,(d-x)*4)
for i in ids[1:]:put(a(i)-.17,whoosh(),.10,rg.uniform(-.4,.4))
def quacks(i,n,off=0,v=.22):
    for j in range(n):put(a(i)+off+j*.23+rg.uniform(0,.09),quack(rg.uniform(.85,1.2)),v,rg.uniform(-.6,.6))
E=[('open1',.9,pop(),.35),('open2',.8,thud(),.4),('open3',1.3,wah(),.13),('open4',2.0,good(),.16),('open5',.1,boom(),.5),('town1',1.0,water(),.10),('town3',1.4,creak(),.12),('town6',.05,quack(),.35),('town13',.9,thud(),.35),('town13',1.4,thud(),.35),
 ('town15',.6,cheer(1.8),.10),('town16',.2,wind(1.8),.25),('town21',.8,good(),.12),('town21',4.0,engine(),.22),('town22',.0,whoosh(.4),.3),('town23',.5,ding(74,.8),.12),('test0',2.4,good(),.10),
 ('test8',.2,blip(300),.2),('test8',1.3,cheer(),.17),('test9',1.2,cheer(2.6),.18),('test11',0,ding(76),.14),('test14',-.2,good(),.18),('test15',1.6,good(),.12),('test15',3.6,good(),.12),('test16',1.3,good(),.2),('test17',.2,wind(3),.22),('test18',0,boom(),.45),('test20',1.4,engine(),.2),
 ('night5',.4,wind(2.4),.12),('night6',1.5,water(1.1),.06),('night7',1.0,creak(1.5),.2),('night7',2.3,thud(),.35),('night9',4.0,pop(),.3),('night10',1.2,bp(nz(.5),2000,9000)*np.exp(-X(.5)*7),.16),('night14',1.4,boom(),.35),('night17',.1,pop(),.25),('night18',.1,pop(),.25),('night18',1.5,boom(),.4),('night22',2.6,wah(),.15),
 ('plan3',.2,engine(2.6),.3),('plan5',.2,engine(2.4),.2),('plan5',.6,pop(),.25),('plan5',1.5,pop(),.25),('plan7',.6,wah(),.12),('factory1',.2,wind(3.2),.45),('factory1',1.4,creak(1.4),.16),('factory2',.2,thud(),.4),('factory3',1.6,boom(),.35),('factory6',.1,boom(),.5),
 ('factory13',.2,boom(1.8),.45),('factory16',0,ding(72),.14),('factory17',0,ding(76),.12),('seven2',0,ding(64),.08),('seven8',0,bad(),.3),('seven8',2.6,boom(2),.6),('seven9',.2,boom(1.8),.5),('seven9',2.6,siren(1.8),.05),('seven9',3.4,good(),.16),
 ('seven11',1.0,thud(),.45),('seven12',.1,cheer(1.4),.15),('seven14',2.4,thud(),.55),('seven15',1.6,thud(),.45),('seven15',2.6,thud(),.45),('seven15',3.1,thud(),.4),('seven16',1.2,ding(88),.14),('seven17',.2,siren(1.6),.05),('end2',2.6,cheer(1.6),.08),('end3',2.6,engine(2.2),.14),('end4',.2,water(),.09),('end6',1.4,pop(),.3),('end8',1.6,cheer(2.4),.15),('end10',1.4,wah(),.14),('end13',3.6,cheer(3),.16)]
for i,o,x,v in E:put(a(i)+o,x,v)
for o in(1.0,1.22,1.44):put(a('night0')+o,knock(),.6)
quacks('town4',5,.6,.12);quacks('plan6',2,2.2,.25);quacks('plan8',7,.1);quacks('plan10',3,.4,.15);quacks('plan11',9,.6,.14);quacks('seven14',7,.4,.24);quacks('seven17',4,1.4,.12)
i0,t0='seven7',b('seven7')-2.0
for j in range(4):put(t0+j*.45,blip(700+90*j),.22)
sp_=np.convolve(np.ones(1),1)
v,sr=sf.read('dumb/out/voice.wav');v=resample_poly(v,2,1).astype(np.float32)[:N];v=np.pad(v,(0,N-len(v)));v=hp(v,70);v=v+.22*hp(v,3500)
# even loudness between speakers
for l in TM['lines']:
    i,j=int(l['a']*SR),int(l['b']*SR);r=np.sqrt((v[i:j]**2).mean())+1e-6;v[i:j]*=np.clip(.125/r,.5,2)
en=np.sqrt(uniform_filter1d(v**2,int(.12*SR)).clip(0));sp=np.clip(uniform_filter1d(np.clip(en/.03,0,1),int(.3*SR))*1.3,0,1);m*=1-.6*sp;fx*=1-.35*sp
mix=(m*.95+fx+v*1.05)*1.15;lim=np.abs(mix).max(0);w=int(.004*SR);mix*=uniform_filter1d(np.minimum(1,.86/np.maximum(maximum_filter1d(lim,w*2),1e-6)),w)
f=int(.6*SR);mix[:,-f:]*=np.linspace(1,0,f);sf.write('dumb/out/mix.wav',mix.T,SR)
rms=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-9)),1);print(round(tot,1),'voice',rms(v),'mus',rms(m),'fx',rms(fx),'peak',float(np.abs(mix).max()))
