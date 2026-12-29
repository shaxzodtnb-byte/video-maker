"""version without any voice: a different gentle tune for every part + soft effects -> out/mix2.wav"""
s=open('snd.py').read();exec(s[:s.index('# dark opening with music box')])
@memo
def harp(n):
    x=X(1.9);f=hz(n);return sum(np.sin(2*np.pi*f*k*x+k)*np.exp(-x*(1.9+.9*k))/k**1.25 for k in range(1,8) if f*k<11000)*np.minimum(1,x*600)*.8
@memo
def kal(n):x=X(1.2);f=hz(n);return (np.sin(2*np.pi*f*x)*np.exp(-x*4.6)+.28*np.sin(2*np.pi*f*2.99*x)*np.exp(-x*13)+.1*np.sin(2*np.pi*f*5.9*x)*np.exp(-x*24))*np.minimum(1,x*700)
@memo
def flute(n,d):
    x=X(d);v=.004*np.sin(2*np.pi*5*x)*np.minimum(1,x*2);p=np.cumsum(hz(n)*(1+v))/SR
    return (np.sin(2*np.pi*p)+.16*np.sin(4*np.pi*p)+.03*bp(noise(d),1500,5000))*np.minimum(1,x*14)*np.minimum(1,np.maximum(0,(d-x)*9))
def fit(t0,t1,beats):return (t1-t0)/beats        # tempo that ends exactly on the cut
def tune(ins,t0,bt,notes,g,rv=.5,pan=.2,dur=False):
    t=t0
    for k,(n,b) in enumerate(notes):
        if n:put(mus,t,ins(n,b*bt*.98) if dur else ins(n),g,pan*(-1)**k,rv)
        t+=b*bt
def chords(t0,bt,cs,g,cut=1100,ins=None):
    t=t0
    for ns,b in cs:
        for z,n in enumerate(ns):
            if ins:put(mus,t+z*.03,ins(n),g,.3*(z-1),.5)
            else:put(mus,t,pad(n,b*bt+.35,cut),g,.4*(z-1),.4)
        t+=b*bt
A1,A2,A3,A5,B2,B5,B7,B8=[S(k) for k in('a1','a2','a3','a5','b2','b5','b7','b8')]
# 1 sleepy music box, waltz in D minor
b=fit(0,A2,12);tune(bell,.02,b,[(74,1),(77,.5),(81,.5),(79,1),(77,1),(76,.5),(77,.5),(74,1),(69,1),(70,.5),(74,.5),(77,1),(76,1),(73,1)],.30);chords(0,b,[((50,57,65),3),((50,58,65),3),((46,53,62),3),((45,52,61),3)],.22,900)
# 2 tiptoe pizzicato
b=fit(A2,A3,8);tune(pizz,A2,b,[(65,.5),(69,.5),(72,.5),(69,.5),(70,.5),(67,.5),(64,1),(65,.5),(69,.5),(72,.5),(77,.5),(76,.5),(72,.5),(69,1)],.55,.3);tune(pizz,A2,b,[(41,1),(48,1),(43,1),(48,1)]*2,.55,.2,0)
# 3 curious harp, held breath
b=fit(A3,A5,8);tune(harp,A3,b,[(62,.5),(65,.5),(69,.5),(74,.5),(73,1),(69,1),(61,.5),(64,.5),(69,.5),(73,.5),(76,2)],.34);chords(A3,b,[((50,57,62),4),((49,57,64),4)],.24,800)
# 4 light running marimba and flute (no drums)
n=int(round((B2-A5)/.155/8))*8;b=(B2-A5)/n;P=[(57,64,69,72),(53,60,69,72),(55,62,67,71),(52,59,68,71)]
for i in range(n):
    c=P[(i//8)%4];put(mus,A5+i*b,mar(c[(0,2,1,3,2,1,3,2)[i%8]]+12),.36 if i%4==0 else .25,.3*(-1)**i,.2)
    if i%4==0:put(mus,A5+i*b,harp(c[0]-12),.34,0,.2)
tune(flute,A5,b*4,([(81,1),(84,.5),(83,.5),(81,1),(77,1),(79,1),(83,.5),(81,.5),(80,1),(76,1)]*2)[:int(n/4*1.25)],.12,.6,.1,True) if n>=32 else None
# 5 tender piano
b=fit(B2,B5,12);tune(lambda k:piano(k,b*1.6),B2+.02,b,[(0,1),(72,.5),(76,.5),(74,1),(72,1),(69,1),(65,.5),(69,.5),(72,1),(71,1),(67,1),(64,.5),(67,.5),(72,2)],.42)
chords(B2,b,[((57,64,69),4),((53,60,65),4),((48,55,64),4)],.22,1000);tune(harp,B2,b,[(45,2),(52,2),(41,2),(48,2),(36,2),(43,2)],.3,.4,0)
# 6 warm kalimba lullaby in C
n=int(round((B7-B5)/.3/4))*4;b=(B7-B5)/n;M=[84,79,76,79,81,79,76,72,77,81,84,81,83,79,74,79]
for i in range(n):
    put(mus,B5+i*b,kal(M[i%16]),.40,.25*(-1)**i,.45)
    if i%4==0:chords(B5+i*b,b,[(((48,55,64),(53,60,69),(53,57,65),(55,62,67))[(i//4)%4],4)],.26,1300)
    if i%4==2:put(mus,B5+i*b,bell(M[(i+3)%16]+12),.08,-.3,.7)
# 7 the first music box again, slower and lonely, then one last chime
b=fit(B7,B8,6);tune(bell,B7,b,[(74,1),(77,.5),(81,.5),(79,1),(77,1),(73,2)],.28,.8);chords(B7,b,[((50,57,65),3),((49,55,64),3)],.24,700)
chords(B8,1,[((50,56,62),D-B8-.3)],.22,600);
for z,q in enumerate((86,85,80,74)):put(mus,B8+1.3+z*.07,bell(q),.2,.3*(-1)**z,.9)
# soft effects
for a,m in KN:put(fx,a,knock({0:1,1:1.25,2:.85}[m]),{0:.75,1:.45,2:.85}[m],0,.35)
put(fx,A5,lp(boom(),500),.4,0,.3);put(fx,S('a7',1)+.1,knock(.55),.8,.3,.3);put(fx,S('a7',1)+.1,lp(boom(),420),.45,.2,.3);put(fx,S('a6',1),slide(T[('a6',1)][1]),.35,0,.1);put(fx,B8+.8,creak(.75),.4,-.2,.4)
for q in(S('a2')+.85,S('a5',1),S('b3')+.25,S('b6')+1.5):put(fx,q,pop(),.25)
put(fx,S('b5',1)+.18,bell(88),.2,0,.5);put(fx,S('b5',1)+.26,bell(93),.16,0,.5)
for (i_,j_),(a,d) in T.items():
    if a>.1:put(fx,a-.1,whoosh(.22),.10)
ir=np.random.RandomState(1).randn(2,int(1.9*SR))*np.exp(-np.arange(int(1.9*SR))/SR*3.3);ir=np.array([lp(c,4800) for c in ir]);rv=np.array([fftconvolve(send[c],ir[c])[:N] for c in(0,1)])*.016
m=hp(.5*mus[0],32),hp(.5*mus[1],32);m=np.array(m)+rv+.5*fx
# even out the parts so no tune is much louder than another
ed=[0,A2,A3,A5,B2,B5,B7,D];g=np.ones(N)
for a,z in zip(ed,ed[1:]):
    i,j=int(a*SR),int(z*SR);r=np.sqrt(np.mean(m[:,i:j]**2));g[i:j]=.12/r;print(round(a,2),round(20*np.log10(r),1))
k=int(.06*SR);g=np.convolve(np.pad(g,k,mode='edge'),np.ones(2*k+1)/(2*k+1),'valid')[:N];m=np.tanh(m*g*1.05)*.93
f=int(.25*SR);m[:,-f:]*=np.linspace(1,0,f);sf.write('out/mix2.wav',m.T,SR);print(m.shape[1]/SR,np.abs(m).max())
