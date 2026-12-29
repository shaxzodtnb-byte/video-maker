"""music, effects, mix -> out/mix.wav (48 kHz stereo)"""
import json,re,numpy as np,soundfile as sf
from scipy.signal import resample_poly
src=open('../long/snd.py').read();i=src.index('X=lambda');j=src.index('# ---- music: section')
import os
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TM=json.load(open('timing.json'));L={l['id']:l for l in TM['lines']};D=TM['total'];N=int((D+.05)*SR);rs=np.random.RandomState(4)
exec(src[i:j])
J=json.load(open('out/tl.json'));T={(a,b):(c,d) for a,b,c,d in J['tl']};KN=J['kn'];S=lambda a,b=0:T[(a,b)][0]
mus=np.zeros((2,N));fx=np.zeros((2,N));send=np.zeros((2,N))
def put(b,t,a,g=1,pan=0,rv=0):
    k=int(t*SR);a=np.asarray(a)
    if k<0:a=a[-k:];k=0
    a=a[:max(0,N-k)]
    if len(a):
        for c,p in((0,min(1,1-pan)),(1,min(1,1+pan))):
            b[c,k:k+len(a)]+=a*g*p
            if rv:send[c,k:k+len(a)]+=a*g*p*rv
def knock(p=1):x=X(.3);return np.tanh(2.2*(np.sin(2*np.pi*(118*p*x+22*(1-np.exp(-x*60))/6))*np.exp(-x*26)+.5*bp(noise(.3),500,2600)*np.exp(-x*85)))
def whoosh(d=.35,a=500,b=5000):x=X(d);n=noise(d);e=np.sin(np.pi*x/d)**2;return (lp(n,a)*(1-x/d)+bp(n,900,b)*x/d)*e
def boom():x=X(1.6);return np.tanh(1.8*np.sin(2*np.pi*(38*x+70*(1-np.exp(-x*14))/14))*np.exp(-x*2.6))+lp(noise(1.6),300)*np.exp(-x*5)*.6
def sting():x=X(1.3);return lp(sum(saw(f*(1+.01*np.sin(2*np.pi*7*x)),x,k*.2) for k,f in enumerate((311,329,466,493,740))),5200)*np.minimum(1,x*90)*np.exp(-x*2.4)/4
def riser(d):x=X(d);f=180*2**(2.4*x/d);p=np.cumsum(f)/SR;return (np.sin(2*np.pi*p)*.4+bp(noise(d),800,6000)*.5)*(x/d)**2.2
def pop():x=X(.12);return np.sin(2*np.pi*(420*x+500*x*x*4))*np.exp(-x*34)
def ding(n):return bell(n)
def slide(d):x=X(d);return bp(noise(d),300,2200)*np.sin(np.pi*x/d)*(.7+.3*np.sin(2*np.pi*23*x))
def sob(f=300):x=X(.42);v=f*(1+.16*np.sin(np.pi*x/.42)+.03*np.sin(2*np.pi*11*x));p=np.cumsum(v)/SR;return lp(np.sign(np.sin(2*np.pi*p))*.3+np.sin(2*np.pi*p)*.7,1300)*np.sin(np.pi*x/.42)**.7
def creak(d):x=X(d);f=90+60*np.sin(2*np.pi*.9*x)+30*x;p=np.cumsum(f)/SR;return bp(np.maximum(0,np.sin(2*np.pi*p))**24,300,3200)*np.sin(np.pi*x/d)*1.6
heart=lambda:np.concatenate([kick()[:int(.2*SR)]*.8,kick()[:int(.3*SR)]*.55])
def dark(a,b,g=1,root=38):
    x=X(b-a);m=sum(saw(hz(root+q)*(1+.002*k),x,k*.3) for k,q in enumerate((0,7,12,13)))/4;put(mus,a,lp(m,420)*np.minimum(1,x*3)*np.minimum(1,(b-a-x)*6),.5*g,0,.3)
def box_(a,b,seq,step=.21,g=.3):
    t=a;k=0
    while t<b-.1:put(mus,t,bell(seq[k%len(seq)]),g,.3*(-1)**k,.5);k+=1;t+=step
# dark opening with music box
dark(0,S('a2'));box_(.05,S('a1',2),(74,77,81,80),.36,.16)
for q in np.arange(S('a1',1),S('a1',2),.62):put(fx,q,heart(),.6)
# joke beat
for k,n in enumerate((62,65,69,65,62,65,69,72)):
    q=S('a2')+k*.22
    if q<S('a3')-.1:put(mus,q,pizz(n),.5,.2*(-1)**k,.2)
dark(S('a3'),S('a5'),1.1,37);put(fx,S('a3')+.15,lp(noise(1.1),700)*np.sin(np.pi*X(1.1)/1.1),1.1,0,.3)
for q in np.arange(S('a4'),S('a5'),.42):put(fx,q,heart(),.8)
put(fx,S('a5')-1.0,riser(1.0),.5)
# chase
t0,t1=S('a5'),S('b2');b=.2;k=0;t=t0+.1
while t<t1-.05:
    put(mus,t,stac((50,53,56,59)[k%4]+(12 if k%8==7 else 0)),.62,.3*(-1)**k,.15)
    if k%4==0:put(mus,t,kick(),.75);put(mus,t,bass(38 if (k//8)%2==0 else 39,.7),.6)
    if k%4==2:put(mus,t,snare(),.35)
    t+=b/1.0;k+=1
put(fx,S('a5'),boom(),.9,0,.3);put(fx,S('a5'),sting(),.55,0,.4);put(fx,S('a5',1),pop(),.4)
put(fx,S('a6'),whoosh(.3),.9);put(fx,S('a6')+.25,knock(.7),.7);put(fx,S('a6',1),slide(T[('a6',1)][1]),1.0,0,.1)
put(fx,S('a7',1)+.10,boom(),1.0,.2,.3);put(fx,S('a7',1)+.10,knock(.55),1.2,.3,.3)
# frozen, then sad piano
put(fx,S('b2'),bell(86),.12,0,.6)
for i,(o,ns) in enumerate(((0,(57,64,69)),(1.0,(53,60,69)),(2.0,(48,64,67)),(3.0,(55,62,67)),(4.0,(57,64,72)),(5.0,(53,60,69)))):
    q=S('b2',1)+.15+o
    if q<S('b5')-.3:
        for z,n in enumerate(ns):put(mus,q+z*.18,piano(n,1.3),.42,.2*(z-1),.4)
for q,f in((S('b2',1)+.5,300),(S('b2',1)+.95,270),(S('b4')+.1,280)):put(fx,q,sob(f),.28,0,.3)
# warm
seq=(72,76,79,84,83,79,76,79,77,81,84,81,79,76,74,71);box_(S('b5'),S('b7'),seq,.2,.24)
for i,q in enumerate(np.arange(S('b5'),S('b7')-.4,.8)):
    for n in ((48,55,64),(53,57,65),(55,59,67),(48,55,64))[i%4]:put(mus,q,pad(n,.95,1500),.3,0,.3)
put(fx,S('b5',1),whoosh(.3,400,7000),.6);put(fx,S('b5',1)+.18,bell(88),.25,0,.5);put(fx,S('b5',1)+.26,bell(93),.2,0,.5);put(fx,S('b3')+.25,pop(),.4);put(fx,S('a2')+.85,pop(),.4)
# closet
dark(S('b7'),D-.02,1.2,36);put(fx,S('b7'),boom(),.5,0,.3);put(fx,S('b8')+.8,creak(.75),.9,-.2,.4);put(fx,S('b8')+1.1,riser(D-S('b8')-1.15),.6);put(fx,S('b8')+1.32,sting(),.5,0,.4)
for a,m in KN:
    g={0:1.15,1:.7,2:1.35}[m];put(fx,a,knock({0:1,1:1.25,2:.8}[m]),g,0,.45 if m!=1 else .15);
    if m==2:put(fx,a,boom()[:int(.5*SR)]*np.linspace(1,0,int(.5*SR)),.5)
for (i_,j_),(a,d) in T.items():
    if a>.1 and (i_,j_) not in(('a5',0),('a7',1),('b2',0),('b3',0),('a6',0)):put(fx,a-.1,whoosh(.22),.22)
ir=np.random.RandomState(1).randn(2,int(1.5*SR))*np.exp(-np.arange(int(1.5*SR))/SR*4.2);ir=np.array([lp(c,5200) for c in ir]);rv=np.array([fftconvolve(send[c],ir[c])[:N] for c in(0,1)])*.02
v,r0=sf.read('out/voice.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=v-.55*lp(v,130)+.22*hp(v,3200)
e=lp(np.abs(v),7);duck=1-.62*np.clip(e/.06,0,1);duckf=1-.35*np.clip(e/.06,0,1)
m=1.05*v+.40*(mus*duck)+.62*(fx*duckf)+rv*duck
rms=np.sqrt(np.mean(m**2));m=np.tanh(m*(.155/rms)*1.05)*.93
f=int(.04*SR);m[:,-f:]*=np.linspace(1,0,f);sf.write('out/mix.wav',m.T,SR);print(m.shape[1]/SR,np.abs(m).max())
