"""Music + sound effects + mix. Needs out/voice.wav, timing.json, out/tl.json (node tl.js). Writes out/mix.wav (48 kHz stereo)."""
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=48000;TM=json.load(open('timing.json'));L={l['id']:l for l in TM['lines']};D=TM['total'];N=int((D+.1)*SR)
T={(i,j):(a,d) for i,j,a,d in json.load(open('out/tl.json'))};rs=np.random.RandomState(4)
def sh(i,j=0,off=0,frac=0):a,d=T[(i,j)];return a+d*frac+off
mus=np.zeros((2,N),np.float32);send=np.zeros((2,N),np.float32);fx=np.zeros((2,N),np.float32);fxs=np.zeros((2,N),np.float32)
def put(b,t,a,g=1,pan=0):
    i=int(t*SR)
    if i<0:a=a[-i:];i=0
    a=a[:max(0,N-i)]
    if len(a):b[0,i:i+len(a)]+=a*g*min(1,1-pan);b[1,i:i+len(a)]+=a*g*min(1,1+pan)
X=lambda d:np.arange(int(d*SR),dtype=np.float32)/SR
hz=lambda n:440*2**((n-69)/12)
lp=lambda a,f,o=2:sosfilt(butter(o,min(f,SR*.45),'low',fs=SR,output='sos'),a).astype(np.float32)
hp=lambda a,f,o=2:sosfilt(butter(o,f,'high',fs=SR,output='sos'),a).astype(np.float32)
bp=lambda a,f,g:sosfilt(butter(2,[f,g],'band',fs=SR,output='sos'),a).astype(np.float32)
noise=lambda d:rs.randn(int(d*SR)).astype(np.float32)
C={}
def memo(f):
    def g(*a):
        if (f.__name__,a) not in C:C[(f.__name__,a)]=f(*a)
        return C[(f.__name__,a)]
    return g
def env(x,a,d,r):return np.minimum(1,x/a)*np.minimum(1,np.maximum(0,(d-x)/r))
# ---- instruments
@memo
def kick(): x=X(.35);return np.tanh(1.6*np.sin(2*np.pi*(46*x+95*(1-np.exp(-x*32))/32))*np.exp(-x*9))
@memo
def snare(): x=X(.26);return bp(noise(.26),900,9000)*np.exp(-x*17)*.9+np.sin(2*np.pi*190*x)*np.exp(-x*26)*.5
@memo
def clap(): x=X(.25);n=bp(noise(.25),900,5000);return n*(np.exp(-x*22)+.7*np.exp(-((x-.012)%.011)*300)*(x<.035))
@memo
def hat(): x=X(.07);return hp(noise(.07),7500)*np.exp(-x*70)
@memo
def tom(n): x=X(.5);return np.sin(2*np.pi*(hz(n)*x+30*(1-np.exp(-x*20))/20))*np.exp(-x*7)
def saw(f,x,p=0):q=(f*x+p)%1;return 2*q-1
@memo
def bass(n,d): x=X(d);f=hz(n);return lp(.5*saw(f,x)+.7*np.sin(2*np.pi*f*x),520)*env(x,.006,d,.05)*np.exp(-x*1.4)
@memo
def mar(n): x=X(.6);f=hz(n);return (np.sin(2*np.pi*f*x)*np.exp(-x*8)+.35*np.sin(2*np.pi*f*3.93*x)*np.exp(-x*26)+.12*np.sin(2*np.pi*f*9.2*x)*np.exp(-x*50))*np.minimum(1,x*900)
@memo
def pizz(n): x=X(.4);f=hz(n);return lp(saw(f,x)*np.exp(-x*13),2200)*np.minimum(1,x*500)
@memo
def bell(n): x=X(1.8);f=hz(n);return (np.sin(2*np.pi*f*x)*np.exp(-x*2.6)+.4*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*5)+.18*np.sin(2*np.pi*f*5.4*x)*np.exp(-x*10))*np.minimum(1,x*700)
@memo
def piano(n,d):
    x=X(d+.5);f=hz(n);y=0
    for k in range(1,9):
        fk=f*k*np.sqrt(1+.0004*k*k)
        if fk<12000:y=y+np.sin(2*np.pi*fk*x+k)*np.exp(-x*(1.1+.55*k))/k**1.35
    return (y*np.minimum(1,x*350)*np.minimum(1,np.maximum(0,(d+.5-x)/.4))).astype(np.float32)
@memo
def pad(n,d,b):
    x=X(d);f=hz(n);y=sum(saw(f*(1+k*.0032),x,k*.37%1) for k in(-2,-1,0,1,2))/5
    return lp(y,b)*env(x,min(.8,d*.3),d,min(.9,d*.3))
@memo
def stac(n): x=X(.22);f=hz(n);return lp(sum(saw(f*(1+k*.004),x,k*.3%1) for k in(-1,0,1))/3,2600)*env(x,.008,.22,.09)
@memo
def lead(n,d): x=X(d);f=hz(n)*(1+.004*np.sin(2*np.pi*5.5*x)*np.minimum(1,x*3));p=np.cumsum(f)/SR;return lp((np.sign(np.sin(2*np.pi*p))*.35+np.sin(2*np.pi*p)*.6).astype(np.float32),3400)*env(x,.008,d,.06)
def brass(n,d): x=X(d);f=hz(n);return np.tanh(2*lp(sum(saw(f*(1+k*.005),x,k*.23%1) for k in(-2,-1,0,1,2))/4,1100))*env(x,.05,d,.25)
# ---- music: section = (start,end,bpm,progression,layers dict)
def ch(r,q):return [r]+[r+k for k in{'m':(3,7,12),'M':(4,7,12),'s':(5,7,12),'d':(3,6,12),'7':(4,7,10)}[q]]
def sec(t0,t1,bpm,prog,lay,mel=None):
    b=60/bpm;bar=4*b;k=0;t=t0
    while t<t1-.05:
        c=prog[k%len(prog)];s=k//len(prog)
        def m(buf,tt,a,g,pan=0,rv=0):
            if tt<t1-.02:
                n=int((t1+.25-tt)*SR)
                if len(a)>n:a=a[:n].copy();f=min(len(a),int(.2*SR));a[-f:]*=np.linspace(1,0,f)
                put(mus,tt,a,g,pan)
                if rv:put(send,tt,a,g*rv,pan)
        for name,g in lay.items():
            if name=='pad':
                for i,n in enumerate(c[1:]+[c[0]]):m(mus,t,pad(n,bar*1.06,1300),g*.3,(-.5,.5,0,0)[i],.5)
            if name=='dark':
                for i,n in enumerate((c[0]-12,c[0],c[1])):m(mus,t,pad(n,bar*1.06,480),g*.6,(0,-.4,.4)[i],.4)
            if name=='bass':
                for p,d in((0,.9),(1.5,.4),(2,.9),(3.5,.4)):m(mus,t+p*b,bass(c[0]-12,d*b),g*.8)
            if name=='bass8':
                for i in range(8):m(mus,t+i*b/2,bass(c[0]-12+(12 if i%4==3 else 0),b*.42),g*.75)
            if name=='tuba':
                for i in range(4):m(mus,t+i*b,bass((c[0] if i%2==0 else c[2]-12)-12,b*.45),g*.9)
            if name=='mar':
                for i,q in enumerate((1,3,2,3,1,2,3,2)):m(mus,t+i*b/2,mar(c[q]+12),g*.42,.35*(-1)**i,.25)
            if name=='mar16':
                for i in range(16):
                    if (i*7+k)%16 not in(5,11,14):m(mus,t+i*b/4,mar(c[(1,2,3,2)[i%4]]+12+(12 if i%8==6 else 0)),g*.34,.4*(-1)**i,.25)
            if name=='pizz':
                for p in(.5,1.5,2.5,3.5):
                    for q in(1,2):m(mus,t+p*b,pizz(c[q]),g*.35,.3*(-1)**q,.2)
            if name=='stac':
                for i in range(16):m(mus,t+i*b/4,stac(c[(0,2,3,2)[i%4]] if i%8 else c[0]),g*(.42 if i%4==0 else .28),.3*(-1)**(i//2),.2)
            if name=='stac8':
                for i in range(8):m(mus,t+i*b/2,stac(c[(0,1,2,1)[i%4]]),g*.34,.3*(-1)**i,.25)
            if name=='piano':
                for i,q in enumerate((0,2,3,1,3,2,3,2)):m(mus,t+i*b/2,piano(c[q]+(0 if q==0 else 0),b*(3 if i==0 else 1.2)),g*(.5 if i==0 else .3),.25*(-1)**i,.5)
            if name=='bells' :
                for i,q in enumerate((3,2,1,2)):m(mus,t+i*b,bell(c[q]+12),g*.2,.45*(-1)**i,.6)
            if name=='four':
                for i in range(4):m(mus,t+i*b,kick(),g*.8)
            if name=='beat':
                for p in(0,1.75,2.5):m(mus,t+p*b,kick(),g*.8)
                for p in(1,3):m(mus,t+p*b,clap(),g*.4,0,.15)
            if name=='half':
                m(mus,t,kick(),g*.8);m(mus,t+2.5*b,kick(),g*.6);m(mus,t+2*b,snare(),g*.4,0,.3)
            if name=='hat':
                for i in range(8):m(mus,t+i*b/2,hat(),g*(.22 if i%2 else .1),.25)
            if name=='epic':
                for p,n,v in((0,33,1),(.75,33,.6),(1.5,36,.7),(2,31,1),(2.75,33,.6),(3,36,.7),(3.5,38,.8)):m(mus,t+p*b,tom(n),g*.75*v,0,.35)
            if name=='brass':
                for q in(0,2):m(mus,t,brass(c[q]-12,b*3),g*.2,0,.4)
        if mel:
            for p,n,d in mel[k%len(mel)]:
                a,g,rv=(piano(n,d*b),.55,.6) if lay.get('piano') else (bell(n),.3,.5) if lay.get('bells') else (lead(n,d*b),.2,.3)
                m(mus,t+p*b,a,g,0,rv)
        t+=bar;k+=1
a=lambda i:L[i]['a']
Am,F_,C_,G_,Dm,Em,E7=ch(45,'m'),ch(41,'M'),ch(48,'M'),ch(43,'M'),ch(50,'m'),ch(52,'m'),ch(40,'7')
# hero theme (Seven's melody): simple, comes back in every mood
M=[[(0,76,1),(1,79,1),(2,84,1.5),(3.5,83,.5)],[(0,81,1.5),(1.5,79,.5),(2,76,2)],[(0,77,1),(1,81,1),(2,79,1.5),(3.5,76,.5)],[(0,74,3)]]
prog=[C_,Am,F_,G_]
sec(0,a('c5'),132,[Am,F_,Dm,E7],dict(stac=.9,epic=.8,dark=.7,brass=.8))
sec(a('j1'),sh('j4',2),84,[Am,F_,C_,G_],dict(piano=.75,pad=.45,half=.35,hat=.5))
sec(a('j5')+.55,a('j8'),112,prog,dict(mar=.9,bass=.6,pad=.5,beat=.55,hat=.6))
sec(a('j8'),a('g1'),90,[Am,ch(44,'d')],dict(dark=1.1,stac8=.35))
sec(L['g1']['b']+.1,sh('g2',1),108,prog,dict(tuba=.7,pizz=.9,hat=.4))
sec(a('g3')-.2,a('g6'),92,[F_,G_,Em,Am],dict(pad=1.1,bells=1,mar=.4,bass=.4))
sec(a('g7'),sh('g9',2,.42),150,[Am,Am,F_,E7],dict(stac=.9,four=.7,bass8=.6,hat=.6))
sec(a('n1'),a('w1'),116,prog,dict(tuba=.8,pizz=1,mar=.45,hat=.5,half=.3),M)
sec(L['w1']['b'],a('w4'),80,[Am,ch(44,'d'),F_,E7],dict(pad=.8,bells=.8))
sec(a('w6'),a('w8'),100,[Am,ch(44,'d')],dict(dark=1.2,stac8=.7,epic=.4))
sec(a('w8'),a('w12'),156,[Am,F_,C_,G_],dict(stac=.8,four=.75,bass8=.75,hat=.8,mar16=.5,brass=.5))
sec(a('w13')+.3,a('s1'),84,[F_,G_,C_,Am],dict(piano=.9,pad=.8),[M[2],M[3],M[0],M[1]])
sec(a('l1'),a('l4'),126,[Am,Am,ch(44,'d'),E7],dict(bass8=.9,beat=.7,stac8=.6,dark=.6))
sec(L['l4']['b'],a('l8'),100,[Am,E7],dict(tuba=.8,pizz=.9,hat=.5))
sec(a('l8'),a('l10'),126,[Am,F_,Dm,E7],dict(bass8=.8,beat=.7,stac=.6,hat=.6,brass=.5))
sec(sh('l10',1,.25),a('z1'),132,prog,dict(mar16=.9,bass8=.7,beat=.8,pad=.7,hat=.7),M)
sec(L['z1']['b'],a('z4'),104,[C_,ch(44,'d')],dict(pizz=.9,bells=.8,tuba=.4))
sec(a('z4')+.3,a('z8'),100,prog,dict(pad=1,mar=.8,bass=.8,half=.7,brass=.5),M)
sec(a('z8'),a('z10'),76,[F_,G_,C_,Am],dict(piano=.9,pad=.9,bells=.4),[M[2],M[3],M[0],M[1]])
sec(a('z11'),a('z12'),152,[Am,E7],dict(stac=.8,four=.6,bass8=.6))
sec(a('z12')+.5,sh('a1',1),90,prog,dict(mar=.7,pad=.8,bass=.5))
sec(sh('a1',1),a('a5'),84,[Am,F_,Dm,E7],dict(dark=1.2,brass=1,epic=.55))
sec(a('a5'),a('a9'),148,[Am,F_,Dm,E7],dict(stac=.8,four=.65,bass8=.7,brass=.7,hat=.5))
sec(a('a10')+.75,a('f1'),118,prog,dict(bass8=.6,beat=.8,brass=.9,mar16=.5))
sec(L['f1']['b'],a('f4'),96,[Am,F_,Dm,E7],dict(dark=1,stac=.6,epic=.6,brass=.6))
sec(a('f4'),sh('f7',1,.45),150,[Am,F_,C_,G_],dict(stac=.9,four=.7,epic=.8,bass8=.7,brass=.9,hat=.6),M)
sec(a('f8'),a('f10'),88,[Am,F_],dict(dark=1.1,stac8=.5))
sec(a('f10'),a('f14'),66,[F_,G_,C_,Am],dict(piano=1.25,pad=.9),[M[2],M[3],M[0],M[1]])
sec(a('f15')+.35,sh('f16',2,0,.75),76,[F_,G_],dict(pad=1.4,epic=.7,brass=1.1,piano=.8,stac=.5),[M[0],M[2]])
sec(a('h1')+.8,a('h4'),76,[Am,F_,C_,E7],dict(piano=.6,pad=.4))
sec(a('h4'),a('h6'),84,[Am,ch(44,'d')],dict(pad=.7,bells=.9))
sec(a('h9')+.35,sh('h9',2),116,prog,dict(tuba=.8,pizz=1,mar=.6,beat=.5),M)
sec(sh('h9',2),a('h11'),84,[Am,F_],dict(dark=1.3,brass=1,epic=.5))
sec(a('h11'),D-.15,116,prog,dict(bass8=.6,beat=.7,mar16=.6,pad=.7,hat=.6),M)
# ---- effects
def whoosh(d=.45,f0=300,f1=3500,pk=.6):
    x=X(d);n=noise(d);y=np.zeros_like(n);B=8;ed=np.linspace(0,len(n),B+1).astype(int)
    for i in range(B):
        f=f0*(f1/f0)**((i+.5)/B);w=np.interp(np.arange(len(n)),[ed[max(0,i-1)],(ed[i]+ed[i+1])/2,ed[min(B,i+2)]],[0,1,0]);y+=bp(n,f*.6,min(f*1.8,20000))*w.astype(np.float32)
    return y*np.interp(x/d,[0,pk,1],[0,1,0]).astype(np.float32)*1.6
def boom(d=1.6,f=42):
    x=X(d);n=noise(d);return np.tanh(1.7*(np.sin(2*np.pi*(f*x+70*(1-np.exp(-x*14))/14))*np.exp(-x*3.2)+lp(n,900)*1.6*np.exp(-x*6)+hp(n,1500)*.25*np.exp(-x*30)))
def pop(f=600):x=X(.09);return np.sin(2*np.pi*(f*x+f*1.2*x*x*8))*np.exp(-x*38)
def click():x=X(.03);return (np.sin(2*np.pi*2300*x)*.6+noise(.03)*.4)*np.exp(-x*220)
def shatter(d=1.1):
    y=hp(noise(d),2500)*np.exp(-X(d)*7)*.35
    for i in range(34):
        t=rs.rand()**1.6*d*.8;x=X(.14);q=mar(rs.randint(72,100))[:len(x)]*rs.uniform(.1,.4);k=int(t*SR);q=q[:len(y)-k];y[k:k+len(q)]+=q
    return y
def glitchs():
    y=np.zeros(int(.38*SR),np.float32)
    for i in range(9):k=int(i*.038*SR);x=X(.036);y[k:k+len(x)]+=np.sign(np.sin(2*np.pi*rs.choice([90,180,440,1200,2600])*x))*rs.uniform(.2,.6)
    return lp(y,6000)
def riser(d):x=X(d);return (whoosh(d,200,7000,.95)*.8+np.sin(2*np.pi*np.cumsum(120*(7**(x/d)))/SR)*.25*(x/d)**2).astype(np.float32)
def slap():x=X(.22);return np.tanh(3*(bp(noise(.22),700,6000)*np.exp(-x*40)+np.sin(2*np.pi*150*x)*np.exp(-x*32)*.8))
def fall(d,f0=900,f1=140):x=X(d);f=f0*(f1/f0)**(x/d);return (np.sin(2*np.pi*np.cumsum(f*(1+.02*np.sin(2*np.pi*7*x)))/SR)*env(x,.03,d,.08)).astype(np.float32)
def up(d=.25,f0=280,f1=900):return fall(d,f0,f1)
def step(): x=X(.09);return lp(noise(.09),1400)*np.exp(-x*55)*1.4+np.sin(2*np.pi*110*x)*np.exp(-x*50)*.5
def knock(): x=X(.18);return np.tanh(2.2*(np.sin(2*np.pi*185*x)*np.exp(-x*42)+.5*np.sin(2*np.pi*410*x)*np.exp(-x*60)+lp(noise(.18),1800)*np.exp(-x*90)))
def wind(d,g=1):x=X(d);return bp(noise(d),180,900)*(.7+.3*np.sin(2*np.pi*.4*x))*env(x,min(.4,d*.3),d,min(.5,d*.3))*g
def rumble(d):x=X(d);return lp(noise(d),130)*7*env(x,min(.5,d*.3),d,min(.6,d*.3))
def lavas(d):
    y=rumble(d)*.7
    for i in range(int(d*7)):k=int(rs.rand()*(d-.1)*SR);q=pop(rs.uniform(90,260))*rs.uniform(.15,.5);q=q[:len(y)-k];y[k:k+len(q)]+=q
    return y
def ding(ns,s=.08,g=.3):
    y=np.zeros(int((len(ns)*s+1.8)*SR),np.float32)
    for i,n in enumerate(ns):k=int(i*s*SR);q=bell(n)*g;q=q[:len(y)-k];y[k:k+len(q)]+=q
    return y
def e(t,s,g=1,pan=0,rv=.2):put(fx,t,s.astype(np.float32),g,pan);put(fxs,t,s.astype(np.float32),g*rv,pan)
# server announcements: alarm chirp + glitch; "deleted" slam
for i in L:
    if L[i]['sp']=='S':e(a(i)-.1,glitchs(),.22);e(a(i)-.02,lead(81,.09),.3);e(a(i)+.1,lead(76,.11),.3)
    if L[i]['sp']=='N':e(a(i)-.05,pop(700),.4);e(a(i)+.01,pop(950),.25)
for i in('g1','w1','w4','l4','z1','f1'):e(L[i]['b'],boom(1.3),.75,0,.35);e(L[i]['b'],shatter(.8),.35)
# hook + rewind
e(0,boom(2),.8);e(0,lavas(L['c5']['a']),.35)
for k in range(12):e(k+.9,click(),.3)
x=X(1.7);rw=(np.sin(2*np.pi*np.cumsum(400+1500*x+300*np.sign(np.sin(2*np.pi*17*x)))/SR)*.3+bp(noise(1.7),1500,6000)*.4*(np.sin(2*np.pi*17*x)>0))*env(x,.05,1.7,.1);e(L['c5']['b']-.12,rw.astype(np.float32),.45)
# joining
e(a('j3')+.9,pop(500),.5);e(sh('j4',1,.12),click(),1.2);e(sh('j4',1,.2),ding([72,79]),.5)
e(sh('j4',2)-.1,riser(T[('j4',2)][1]+.1),.75);e(sh('j4',2),shatter(1.6),.4);e(sh('j4',2,1.4),shatter(1.6),.4);e(a('j5'),boom(),.6)
e(a('j5')+.55,boom(1.1,55),.7);e(a('j5')+.55,ding([72,76,79,84]),.5)
e(a('j6')+.2,wind(3),.25)
for k in range(5):e(sh('j6',1,k*.24),step(),.35)
e(a('j7')+.35,whoosh(.3),.4);e(a('j7')+(L['j7']['b']-a('j7'))*.62,fall(.3,500,160),.5);e(sh('j7',1,.3),click(),.6);e(sh('j7',1,.6),click(),.6);e(sh('j7',1,.9),click(),.6)
e(a('j8'),boom(1.6,36),.6)
# gravity
e(a('g2')+.2,step(),.8);e(a('g2')+.7,step(),.8);e(sh('g2',1),up(1.1,180,1400),.35);e(sh('g2',1,.1),whoosh(1.1),.8);e(a('g3'),whoosh(1),.7);e(a('g3'),wind(a('g6')-a('g3')),.22)
e(a('g6')+(a('g7')-a('g6'))*.74,fall(1.6,1100,240),.4);e(a('g7'),wind(sh('g9',2,.42)-a('g7'),1),.6)
e(sh('g9',0,.3),pop(420),.8);e(sh('g9',0,.35),ding([84,88]),.35);e(sh('g9',2)-1.6,riser(2.02),.5);e(sh('g9',2,.42),boom(2.2),1.15,0,.5);e(sh('g9',2,.42),shatter(1.3),.4)
e(a('g10')+.1,ding([88,86,88,86,88],.12),.25);e(sh('g10',1,.5),up(.3),.3)
# seven
e(a('n1')+.25,pop(300),.4)
for k in range(8):e(sh('n9',0,.1+k*.17),step(),.35,-.2)
for k in range(9):e(sh('n9',1,k*.2),step(),.35,.2)
# colours, glue
e(a('w2'),fall(2.4,700,90),.22);e(a('w2')+.4,whoosh(2,3000,300,.3),.4)
e(sh('w6',0,.1),rumble(3.6),.8);e(sh('w6',0,.3),fall(1.2,160,60),.4)
w0=a('w7')
for k,tt in enumerate((1.2,1.9,2.5,3.1,3.8,4.4,5.1)):e(w0+tt,boom(1.4,38+k),.62+.04*k,(-.3,.3)[k%2],.4)
e(w0,rumble(8),.7);e(a('w8'),whoosh(.6),.7)
e(a('w8'),rumble(a('w12')-a('w8')),.5)
for k in range(11):e(a('w8')+.15+k*.62,up(.16,300,620),.26);e(a('w8')+.5+k*.62,tom(40),.35)
e(a('w11'),wind(3.5),.6);e(a('w12')+.35,fall(1.1,900,150),.45);e(a('w12')+.3,whoosh(.8),.6);e(a('w13')+.12,slap(),.7);e(a('w13')+.1,wind(3.5),.25);e(sh('w15',1,.6),slap(),.45);e(sh('w15',1,.62),ding([84,91]),.35)
# sound deleted: hard cut, only a far heartbeat
for k in range(9):
    for o,g in((0,.5),(.22,.34)):x=X(.3);put(fx,a('q1')+.5+k*1.12+o,(np.sin(2*np.pi*46*x)*np.exp(-x*13)).astype(np.float32),g*(.7+k*.06))
e(a('s2')-.02,boom(1.2),.7);
# cleaning crew
march=lambda t0,t1,g:[e(t0+k*.38,lp(tom(29)+step()[:1]*0,600),g,0,.35) for k in range(int((t1-t0)/.38))]
march(L['s2']['b'],a('l4'),.6);march(a('l8'),sh('l10',1),.6);e(sh('l2',0),lead(57,1.2),.14)
for k in range(3):e(a('l6')+(L['l6']['b']-a('l6'))*(.52+.13*k),click(),.8)
q=sh('l6',0);d=T[('l6',0)][1];e(q+.35,click(),1);e(q+d*.8,up(.3),.6);e(sh('l7',1,.9),slap(),1.1,0,.3);e(sh('l7',1,.95),fall(.5,700,300),.35)
e(sh('l9',1,-.03,.6),whoosh(.35),.9);k=sh('l10',1,.25);e(k-1.3,riser(1.3),.6);e(k,slap(),1.2);e(k,boom(2.2),1.1,0,.5);e(k+.05,whoosh(1.2,2500,300,.2),.7);e(k+.1,shatter(1.5),.35)
e(a('l11')+.2,ding([72,76,79,84,88]),.45)
# size
e(sh('z2',0,.35),fall(.45,1200,2600),.3);e(sh('z2',0,.32),pop(1100),.5);e(sh('z4',1),up(1.2,70,300),.6);e(sh('z4',1),rumble(1.6),1);e(a('z5'),boom(1.5,34),.6)
for k in range(6):e(sh('z7',1,.31+k*.628),boom(.9,36),.55)
e(a('z7')+.1,whoosh(1.1),.4);e(a('z8'),wind(10),.2);e(L['z10']['b'],fall(.4,300,1200),.3);e(sh('z11',1),fall(T[('z11',1)][1],1000,200),.4);e(sh('z11',1),wind(T[('z11',1)][1]+.4),.7);e(a('z12')+.45,tom(36),1);e(a('z12')+.45,ding([79,84]),.4)
# cursor
e(sh('a1',1),rumble(4),.8);e(sh('a1',1),riser(1.7),.3);e(a('a2'),boom(2.4,34),.9,0,.5);e(a('a2'),whoosh(1),.7)
for k in range(5):e(sh('a3',1,.15+k*.18),pop(300+40*k),.6);e(sh('a3',1,.15+k*.18),tom(38),.5)
for j in(0,1):h=T[('a4',j)][1]*.62;e(sh('a4',j,h-.03),click(),1.8,0,.5);e(sh('a4',j,h),boom(1.2),.75,0,.4);e(sh('a4',j,h),shatter(1.2),.4)
e(a('a5')+.6,click(),1.6,0,.5);e(a('a5')+.62,lead(69,.18),.35);e(a('a7'),whoosh(.8),.6)
for k in range(14):e(a('a7')+k*.13,step(),.4)
for k in range(17):e(sh('a8',0,k*.14),step(),.35)
e(sh('a8',0,.2),whoosh(.7),.4);e(sh('a8',1,.3),ding([67,72,76,79]),.5);e(sh('a8',2),riser(T[('a8',2)][1]),.35)
h=T[('a9',0)][1]*.5;e(sh('a9',0,h-.03),click(),1.8,0,.5);e(sh('a9',0,h),brass(33,.7),.45);e(sh('a9',0,h+.02),tom(45),.9)
h=T[('a9',1)][1]*.5;e(sh('a9',1,h-.03),click(),1.8,0,.5);e(sh('a9',1,h),shatter(1.4),.5);e(sh('a9',1,h),boom(1),.6)
e(a('a10')+.1,fall(.65,1400,500),.25);e(a('a10')+.75,boom(1.4,50),.9);e(a('a10')+.76,bell(57),.7);e(a('a11')+.2,ding([72,76,79,84,88,91]),.45)
# lava climb
e(L['f1']['b'],lavas(a('f10')-L['f1']['b']),.42);e(a('f10'),lavas(a('h1')-a('f10')-1),.2);e(sh('f3',1),ding([79,83,86,91]),.4)
G=lambda i,f:a(i)+(L[i]['b']-a(i))*f
hits=[sh('f4',1,.55),G('f5',.18),G('f5',.36),G('f6',.05),G('f6',.2),G('f6',.36),G('f7',.05),G('f7',.22),G('f7',.42)]
for k,tt in enumerate(hits):e(tt,bell(60+k),.4);e(tt,tom(40),.7);e(tt+.12,up(.18,320,700),.25)
e(sh('f6',1),rumble(1.4),.8);e(sh('f7',1,.45),shatter(1),.6);e(sh('f7',1,.45),tom(34),.9)
for k in range(9):e(a('f8')+k,click(),.5)
e(sh('f9',1),up(.4),.4);e(sh('f9',1,1),fall(.5,500,200),.4);e(a('f10')+.55,pop(300),.3)
for k in range(5):e(a('f14')+k*.33,click(),.8)
e(a('f15')+.3,whoosh(1.1),1);e(a('f15')+.35,boom(1.8),.8,0,.5);e(sh('f16',2),riser(T[('f16',2)][1]),.8);e(sh('f16',2,0,.6),ding([72,79,84,88,91,96],.1),.4)
# home
e(a('h1')-.02,boom(1.4),.5);e(a('h1')+.35,whoosh(.3),.4);e(a('h4')+.55,ding([76,83]),.5);e(a('h5')+1.15,click(),1);e(a('h5')+1.2,pop(600),.4)
for t0 in(sh('h6',0,.62),sh('h6',1,.1)):
    for k in range(3):e(t0+k*.23,knock(),1.1,0,.45)
for k in range(3):e(a('h7')+.2+k*.45,step(),.4,0,.4)
x=X(1);cr=(saw(70+60*x+12*np.sin(2*np.pi*9*x),x)*bp(noise(1),300,2500)*env(x,.1,1,.3)).astype(np.float32);e(a('h8')+.3,cr,.8,0,.4)
e(sh('h9',1),ding([72,76,79,84]),.45);e(sh('h9',1,.5),up(.3),.3);e(sh('h9',2),rumble(3.6),1);e(sh('h9',2,.4),riser(1.8),.4);e(sh('h9',2,2.2),boom(2.2,34),.9,0,.5)
e(D-3.2,ding([84,79]),.4);
for k in range(3):e(D-3.1+k,click(),.7)
# light whoosh on every third cut that has no other loud effect
for n,((i,j),(t0,d)) in enumerate(T.items()):
    if j>0 and n%2==0 and i[0]!='q':e(t0-.12,whoosh(.28),.16,(-.3,.3)[n%4//2])
# ---- reverb + mix
r=lambda b:20*np.log10(np.sqrt((b**2).mean())+1e-9)
def verb(b,d=1.7,seed=1):
    r=np.random.RandomState(seed);x=X(d);o=[]
    for c in(0,1):ir=lp(r.randn(len(x)).astype(np.float32),5200)*np.exp(-x*3.6);ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum());o.append(fftconvolve(b[c],ir)[:N].astype(np.float32))
    return np.stack(o)
mus+=verb(send)*.75;fx+=verb(fxs,1.3,2)*.9
v,sr=sf.read('out/voice.wav');v=resample_poly(v,2,1).astype(np.float32)[:N];v=np.pad(v,(0,N-len(v)))
v=hp(v,70);v=v+.25*hp(v,3500)
# loudness-match voice lines, then duck the music under speech
en=np.sqrt(fftconvolve(v**2,np.ones(int(.12*SR))/(.12*SR),'same').clip(0));sp=np.clip(en/.03,0,1);k=int(.3*SR);sp=np.convolve(sp[::48],np.hanning(k//48)/np.hanning(k//48).sum()*1.0,'same');sp=np.interp(np.arange(N),np.arange(len(sp))*48,np.clip(sp*1.3,0,1)).astype(np.float32)
mus*=.5*(1-.62*sp);fx=np.tanh(fx*.6)
fl=np.stack([lp(c,220) for c in fx]);fx=fl*(1-.45*sp)+(fx-fl)*(1-.66*sp)
# deleted sound: true silence for the overlay lines except the heartbeat
q0,q1=int(L['s1']['b']*SR+.25*SR),int(a('s2')*SR)
mus[:,q0:q1]=0
# per-line duck: speech band of voice stays 10 dB above everything else
B=lambda b:bp(b,300,5000)
bv,bo=B(v),B((mus+fx).mean(0));dg=np.ones(N//480+2,np.float32)
for i in L:
    s,t=int(a(i)*SR),int(L[i]['b']*SR)
    if L[i]['sp']!='Q':dg[max(0,s//480-8):t//480+4]=min(1,10**((r(bv[s:t])-r(bo[s:t])-10)/20))
w=np.hanning(25);dg=np.convolve(np.pad(dg,12,'edge'),w/w.sum(),'valid');dg=np.interp(np.arange(N)/480,np.arange(len(dg)),dg).astype(np.float32);mus*=dg;fx*=dg
mix=mus+fx+v*1.05
lim=np.abs(mix).max(0);w=int(.004*SR);from scipy.ndimage import maximum_filter1d,uniform_filter1d
g=np.minimum(1,.87/np.maximum(maximum_filter1d(lim,w*2),1e-6));g=uniform_filter1d(g,w);mix*=g
f=int(.5*SR);mix[:,-f:]*=np.linspace(1,0,f)
sf.write('out/mix.wav',mix.T,SR)
print('rms voice %.1f music %.1f fx %.1f mix %.1f'%(r(v),r(mus),r(fx),r(mix)),'limited',float((g<.8).mean()))
B=lambda b:bp(b,300,5000)
bv,bo=B(v),B((mus+fx).mean(0))
for i in L:
    s,t=int(a(i)*SR),int(L[i]['b']*SR)
    if L[i]['sp']!='Q' and r(bv[s:t])-r(bo[s:t])<9:print('masked?',i,round(r(bv[s:t])-r(bo[s:t]),1),end=' | ')
