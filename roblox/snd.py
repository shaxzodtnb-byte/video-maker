import numpy as np,soundfile as sf
SR=48000;D=17.0;N=int(D*SR);rs=np.random.RandomState(1)
m=np.zeros(N,np.float32);fx=np.zeros(N,np.float32);vo=np.zeros(N,np.float32)
def add(b,t,a):i=int(t*SR);a=a[:N-i];b[i:i+len(a)]+=a
def tone(f,d,dec=8,sq=0):
    x=np.arange(int(d*SR))/SR;w=np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)
    if sq:w=np.sign(np.sin(2*np.pi*f*x))*.45+w*.4
    return (w*np.exp(-x*dec)*np.minimum(1,x*300)).astype(np.float32)
midi=lambda n:440*2**((n-69)/12)
beat=60/128;chords=[(48,60,64,67),(45,57,60,64),(41,53,57,60),(43,55,59,62)]
t=0;k=0
while t<D:
    stop=9.05<=t<10.7
    ch=chords[(k//8)%4]
    if not stop:
        if k%2==0:add(m,t,tone(midi(ch[0]),.4,7)*.55)
        add(m,t,tone(midi(ch[1+[0,1,2,1][k%4]]+12),.2,14,1)*.2)
        x=rs.randn(int(.05*SR)).astype(np.float32);x=np.diff(x,prepend=0)*np.exp(-np.arange(len(x))/SR*90);add(m,t,x*(.09 if k%2 else .05))
        if k%4==0:x=np.arange(int(.18*SR))/SR;add(m,t,(np.sin(2*np.pi*(50*x+60*(1-np.exp(-x*30))/30))*np.exp(-x*18)).astype(np.float32)*.7)
    t+=beat/2;k+=1
def sweep(f0,f1,d,dec=6):
    x=np.arange(int(d*SR))/SR;f=f0+(f1-f0)*x/d;return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*dec)*np.minimum(1,x*400)).astype(np.float32)
for t0 in (3.35,5.25,8.05,11.7,12.75,13.8):
    add(fx,t0,sweep(220,720,.28)*.45)
    if t0!=8.05:add(fx,t0+.75,tone(90,.12,30)*.6);add(fx,t0+.76,tone(midi(84),.18,18)*.18)
add(fx,8.5,sweep(900,160,.55,2)*.3)
x=rs.randn(int(.9*SR)).astype(np.float32);c=np.cumsum(x);c-=np.convolve(c,np.ones(200)/200,'same');add(fx,9.05,(c/np.abs(c).max()*np.exp(-np.arange(len(x))/SR*4)).astype(np.float32)*.8)
add(fx,9.1,sweep(330,110,.35,5)*.7)
for i,n in enumerate((72,76,79,84)):add(fx,10.55+i*.08,tone(midi(n),.4,9)*.22)
for i,n in enumerate((60,64,67,72,67,72,76)):add(fx,14.55+i*.14,tone(midi(n+12),.5 if i<6 else 1.4,5 if i<6 else 2,1)*.3)
for i,at in enumerate((.35,3.2,4.95,7.3,9.45,10.95,15.0)):
    a,sr=sf.read(f'tmp/l{i}.wav');a=np.interp(np.arange(int(len(a)*SR/sr))*sr/SR,np.arange(len(a)),a).astype(np.float32);add(vo,at,a/np.abs(a).max()*.85)
env=np.convolve((np.abs(vo)>.02).astype(np.float32),np.ones(9600)/9600,'same');mix=m*.45*(1-.55*np.clip(env*3,0,1))+fx*.6+vo
mix/=max(1,np.abs(mix).max()/.97);sf.write('tmp/mix.wav',mix,SR)
