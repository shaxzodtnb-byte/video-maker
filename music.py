"""Original background music, made from scratch: dull loop until A, tension until B, uplifting until END."""
import sys,numpy as np
A,B,END=[float(x) for x in sys.argv[1:4]] if len(sys.argv)>3 else (15.,45.,90.)
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=44100;N=int(sr*END);rs=np.random.RandomState(4);out=np.zeros((N,2));wet=np.zeros((N,2))
hz=lambda m:440*2**((m-69)/12)
def put(x,t,g=1,pan=0,rv=.2):
    i=int(t*sr)
    if i>=N:return
    x=x[:N-i]*g;s=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1);out[i:i+len(x)]+=s;wet[i:i+len(x)]+=s*rv
def flt(x,f,k='low',o=2):return sosfilt(butter(o,f,k,fs=sr,output='sos'),x)
def pluck(m,d=2.2,br=.5):
    P=sr/hz(m);n=int(d*sr);p=int(P);e=flt(rs.uniform(-1,1,p*3),1500+4500*br)[p:2*p];e-=e.mean();y=np.zeros(n);y[:p]=e
    from scipy.signal import lfilter
    # y[n]=x[n]+g*(.5y[n-p]+.5y[n-p-1]); fractional tune by blending
    fr=P-p;a=np.zeros(p+3);a[0]=1;g=.9965;c=.5-.0;a[p]=-g*.5*(1-fr);a[p+1]=-g*.5;a[p+2]=-g*.5*fr*1
    s=a[p]+a[p+1]+a[p+2]
    y=lfilter([1],a,y);y*=np.minimum(1,np.linspace(1,0,n)*4);return y/np.abs(y).max()
def tone(m,d,h=(1,.4,.15),a=.01,r=.3):
    n=int(d*sr);t=np.arange(n)/sr;x=sum(g*np.sin(2*np.pi*hz(m)*(i+1)*t) for i,g in enumerate(h));return x*np.minimum(1,t/a)*np.minimum(1,(d-t)/r)
def bell(m,d=1.6):
    t=np.arange(int(d*sr))/sr;return (np.sin(2*np.pi*hz(m)*t)+.35*np.sin(2*np.pi*hz(m)*3.01*t)*np.exp(-t*6))*np.exp(-t*3.2)
def pad(ms,d,a=1,r=1,f=900):
    n=int(d*sr);t=np.arange(n)/sr;x=0
    for m in ms:
        for de in(-.07,.06):
            p=(hz(m+de)*t+rs.rand())%1;x=x+(2*p-1)
    return flt(x,f)/len(ms)*np.minimum(1,t/a)*np.minimum(1,(d-t)/r)
def kick(f0=55,d=.28):
    t=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(f0*t+ 5*(1-np.exp(-t*35))/3.5))*np.exp(-t*13)*np.minimum(1,t/.002)
def tick(f=2600):
    n=int(.035*sr);return flt(rs.randn(n),[f*.8,f*1.2],'band')*np.exp(-np.arange(n)/sr*140)
def shk(d=.07):
    n=int(d*sr);t=np.arange(n)/sr;return flt(rs.randn(n),6000,'high')*np.minimum(1,t/.015)*np.exp(-t*45)
# A 0-15 dull loop, 80bpm
b=.75
if A>1:put(pad([45,52,57],A+1,1.5,1.5,500),0,.1)
for i in range(int(round(A/b))):
    t=i*b;put(tick(2600 if i%2 else 2000),t,.35,.3 if i%2 else -.3,.4);put(kick(50),t,.22 if i%2==0 else 0)
    put(tone([57,60,57,55][i%4],.5,(1,.2),.01,.35),t,.12,-.2,.35)
    put(tone([64,64,62,64][i%4],.3,(1,.1),.01,.25),t+b/2,.06,.3,.5)
# B 15-45 heartbeat + tension
t=A+.3
while t<B-.8:
    u=(t-A)/(B-A);put(kick(48),t,.42+.22*u,0,.1);put(kick(43),t+.23,.28+.16*u,0,.1);t+=1.02-.32*u
st=(B-A)/6
if B-A>3:
  for i,c in enumerate([[38,45,53],[38,46,53],[38,44,53],[37,45,52],[38,46,55],[39,46,54]]):put(pad(c,st+1,min(1.4,st/2),min(1.4,st/2),420+i*190),max(0,A+i*st-.4),.10+i*.014)
if B-A>12:n=int(9*sr);tt=np.arange(n)/sr;put(flt(rs.randn(n),[500,2400],'band')*(tt/9)**2.5*np.minimum(1,(9-tt)/.25),B-9,.09,0,.4)
for i in range(int(B-A)):put(tick(3000),A+i,.16+.004*i,.4 if i%2 else -.4,.5)
for i in range(int((B-A-2)/3.4)):put(bell(74+(i%3==2)),A+2+i*3.4,.045,.4*(-1)**i,1.2)
# C 45-90 uplifting acoustic 100bpm
b=.6;bar=4*b;ch=[(43,[55,59,62,67]),(38,[54,57,62,66]),(40,[55,59,64,67]),(36,[55,60,64,67])]
mel=[[(0,74),(1,71),(1.5,74),(2.5,76)],[(0,74),(1.5,69),(2.5,71)],[(0,71),(1,74),(2,79),(3,78)],[(0,76),(1.5,74),(2.5,71),(3.5,69)]]
cache={};pk=lambda m,br:cache.setdefault((m,br),pluck(m,2.4,br))
K=max(2,int((END-B-.2)/bar))
for k in range(K):
    t0=B+.2+k*bar;r,c=ch[k%4];full=k>=3;big=k>=10
    if k==K-1:
        r,c=ch[0]
        for q,m in enumerate([43,50,55,59,62,67]):put(pluck(m,4,.6),t0+q*.03,.17,-.2+.08*q,.4)
        put(bell(91,3),t0+.2,.08,0,1);put(tone(43,3,(1,.35),.02,1.5),t0,.12);break
    pat=[0,2,1,3,2,1,3,2]
    for j,q in enumerate(pat):put(pk(c[q],.5),t0+j*b/2+rs.uniform(0,.008),.17*(1.15 if j%4==0 else .85),.35,.25);
    if full:
        for j,(p,g) in enumerate([(0,1),(1.5,.6),(2,.8),(3,.7),(3.5,.6)]):
            for q,m in enumerate(c):put(pk(m+(12 if q==0 else 0),.8),t0+p*b+q*.011,.065*g,-.4,.2)
    put(pk(r,.3),t0,.3,0,.1);put(tone(r,bar*.9,(1,.35,.1),.02,.4),t0,.11)
    if full:
        put(tone(r+(7 if r<43 else -5),b*.9,(1,.3),.02,.2),t0+3*b,.08)
        for j in range(8):put(shk(),t0+j*b/2,.11*(1 if j%2 else .55),.25,.15)
        for j in(0,2,2.5) if big else (0,2):put(kick(58),t0+j*b,.34)
        for j in(1,3):
            cl=flt(rs.randn(int(.13*sr)),[900,3800],'band')*np.exp(-np.arange(int(.13*sr))/sr*32);put(cl,t0+j*b,.12,-.1,.5)
    if k>=5:
        for p,m in mel[k%4]:put(bell(m+12),t0+p*b,.06 if not big else .075,-.25,.8)
    put(pad([x for x in c],bar+.6,.5,.6,1300 if big else 900),t0,.055 if full else .03,0,.5)
# reverb
L=int(1.9*sr);ir=rs.randn(L,2)*np.exp(-np.arange(L)/sr*3.4)[:,None];ir=np.stack([flt(ir[:,i],4500) for i in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
w=np.stack([fftconvolve(wet[:,i],ir[:,i])[:N] for i in(0,1)],1);x=out+w*.8
T=np.arange(N)/sr
x*=np.minimum(1,T/.6)[:,None]*np.clip((END-T)/3.2,0,1)[:,None]
x*=np.interp(T,[0,max(.01,A-.2),A+.4,B-.4,B+.1,END],[1,1,.68,.68,1,1])[:,None];x=np.tanh(x/np.abs(x).max()*1.5);x*=.85/np.abs(x).max()
wavfile.write('music.wav',sr,(x*32767).astype(np.int16))
