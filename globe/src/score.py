"""Original score for a story: a list of [time, mood]. One key (A minor / C major), one pulse, so moods join without a seam. Also the small sounds."""
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
sr=48000;rs=np.random.RandomState(7);hz=lambda m:440*2**((m-69)/12)
def flt(x,f,k='low',o=2):return sosfilt(butter(o,f,k,fs=sr,output='sos'),x)
def keys(m,d=3.2,br=1.):
    t=np.arange(int(d*sr))/sr;f=hz(m);x=0
    for n,g in enumerate((1,.42,.22,.1,.06,.03),1):
        if f*n<9000:x=x+g*br**(n-1)*np.sin(2*np.pi*f*n*(1+.00022*n*n)*t+n)*np.exp(-t*(.9+.55*n)*(1+(m-60)/60))
    x+=.035*flt(rs.randn(len(t)),1800)*np.exp(-t*70);return x*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.3)
def pad(ms,d,f=700):
    n=int(d*sr);t=np.arange(n)/sr;x=0
    for m in ms:
        for de in(-.08,.0,.07):
            p=(hz(m+de)*t+rs.rand())%1;x=x+(2*p-1)
    x=flt(flt(x,f),f*1.6)/len(ms);a=min(1.4,d/2.5);return x*np.minimum(1,t/a)*np.minimum(1,(d-t)/a)
def bass(m,d):
    t=np.arange(int(d*sr))/sr;return (np.sin(2*np.pi*hz(m)*t)+.25*np.sin(4*np.pi*hz(m)*t))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.25)*np.exp(-t*.5)
def thud(f0=52,d=.4):
    t=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(f0*t+1.6*(1-np.exp(-t*30))))*np.exp(-t*10)*np.minimum(1,t/.003)
def tick(f=2400,d=.05):
    n=int(d*sr);t=np.arange(n)/sr;return (flt(rs.randn(n),[f*.75,f*1.3],'band')*2+.4*np.sin(2*np.pi*f*t))*np.exp(-t*110)
def shk():
    n=int(.08*sr);t=np.arange(n)/sr;return flt(rs.randn(n),6500,'high')*np.minimum(1,t/.02)*np.exp(-t*45)
# chords: bass note, then notes for the hands
MOOD=dict(night=dict(ch=[(45,[57,60,64,71]),(41,[57,60,65,69]),(45,[57,60,64,71]),(40,[55,59,64,67])],arp=[0,None,None,3,None,2,None,None],pad=.07,f=520),
 tick=dict(ch=[(45,[57,60,64,69]),(45,[57,60,65,69]),(44,[56,59,64,68]),(40,[56,59,62,68])],arp=[0,None,1,None,2,None,1,None],pad=.06,f=620,tick=1,pulse=1),
 warm=dict(ch=[(48,[60,64,67,72]),(43,[59,62,67,74]),(45,[60,64,69,72]),(41,[57,60,65,72])],arp=[0,1,2,3,2,1,2,1],pad=.05,f=800),
 curious=dict(ch=[(50,[62,65,69,72]),(46,[58,62,65,74]),(41,[57,60,65,72]),(43,[59,62,67,71])],arp=[0,None,2,1,None,3,None,2],pad=.05,f=760,shk=.5),
 deep=dict(ch=[(45,[57,60,64,69]),(45,[57,62,65,69]),(41,[53,60,65,69]),(40,[52,59,62,68])],arp=[0,None,None,None,None,None,2,None],pad=.1,f=360,pulse=.5),
 none=dict(ch=[(45,[])],arp=[],pad=0,f=400,mute=1),
 low=dict(ch=[(45,[57,60,64,69]),(41,[57,60,65,69])],arp=[0,None,None,None,2,None,None,None],pad=.08,f=420),
 hope=dict(ch=[(41,[57,60,65,72]),(48,[60,64,67,76]),(43,[59,62,67,74]),(45,[60,64,69,72])],arp=[0,1,2,3,1,2,3,2],pad=.07,f=1000,shk=1,kick=1))
def music(plan,total):
    N=int((total+1)*sr);out=np.zeros((N,2));wet=np.zeros((N,2));b=.4;bar=8*b
    def put(x,t,g,pan=0,rv=.3):
        i=int(t*sr)
        if i>=N or i<0:return
        x=x[:N-i]*g;s=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1);out[i:i+len(x)]+=s;wet[i:i+len(x)]+=s*rv
    cache={};K=lambda m,br:cache.setdefault((m,br),keys(m,3.4,br));n=0;cnt={}
    while n*bar<total-.5:
        t=n*bar;mo=[m for s,m in plan if s<=t+bar/2][-1];M=MOOD[mo];c=cnt.get(mo,0);cnt[mo]=c+1;r,ch=M['ch'][c%len(M['ch'])];last=t+bar>=total-bar
        if M.get('mute'):n+=1;continue
        if last and mo=='hope':r,ch=48,[60,64,67,76]
        put(pad([r+12]+ch[:3],bar+1.6,M['f']),max(0,t-.5),M['pad'],0,.5);put(bass(r-12 if r>43 else r,bar),t,.16,0,.1)
        for i,a in enumerate(M['arp']):
            if a is None or (last and i>3):continue
            put(K(ch[a]+(12 if (mo in('night','low') and i%3==2) else 0),.75 if mo!='hope' else 1.),t+i*b+rs.uniform(0,.012),(.115 if i else .15)*rs.uniform(.85,1.1),.35*(-1)**i,.45)
        if mo=='hope' and c>=4 and not last:
            for i,m in((0,ch[3]+0),(3,ch[2]+12),(5,ch[1]+12)):put(K(m,1.),t+i*b,.09,-.2,.7)
        for i in range(8):
            if M.get('tick'):put(tick(2500 if i%2 else 1900),t+i*b,.11,.35 if i%2 else -.35,.5)
            if M.get('pulse') and i%(2 if M['pulse']==1 else 4)==0:put(thud(46),t+i*b,.2*M['pulse'],0,.1)
            if M.get('shk') and not last:put(shk(),t+i*b,.05*M['shk']*(1 if i%2 else .5),.25,.2)
            if M.get('kick') and c>=2 and i in(0,5) and not last:put(thud(50),t+i*b,.26,0,.1)
        n+=1
    L=int(2.6*sr);ir=rs.randn(L,2)*np.exp(-np.arange(L)/sr*2.6)[:,None];ir[:,0]=flt(ir[:,0],4200);ir[:,1]=flt(ir[:,1],4200);ir/=np.sqrt((ir**2).sum(0))
    for k in(0,1):out[:,k]+=.55*fftconvolve(wet[:,k],ir[:,k])[:N]
    q=[x for x,_ in plan]+[total]
    for i,(x,m) in enumerate(plan):
        if MOOD[m].get('mute'):
            tt=np.arange(N)/sr;out*=(1-np.clip((tt-x)/.5,0,1)*np.clip((q[i+1]-.05-tt)/.05,0,1))[:,None]
    out=out[:int(total*sr)];f=int(3.2*sr);out[-f:]*=np.linspace(1,0,f)[:,None]**1.4;return out/np.abs(out).max()*.6
def fx(kind):
    X=dict(scrape=scrape,scream=scream,radio=radio,click=click,rain=rain,off=off,boom=boom,morse=morse,sparks=sparks,rumble=rumble,wind=wind,glitch=glitch,fire=fire)
    if kind in X:return X[kind]()
    if kind=='tick':return tick(2100,.06)*.5
    if kind=='thud':return np.concatenate([thud(60,.45)*.75])+np.pad(tick(1200,.05)*.25,(0,int(.45*sr)-int(.05*sr)))
    if kind=='pop':
        t=np.arange(int(.14*sr))/sr;return np.sin(2*np.pi*(420*t+900*t*t))*np.exp(-t*34)*.45
    if kind=='ding':
        t=np.arange(int(1.3*sr))/sr;return sum(g*np.sin(2*np.pi*f*np.maximum(0,t-s))*np.exp(-np.maximum(0,t-s)*5)*(t>=s) for f,g,s in((1318.5,.28,0),(1975.5,.22,.11)))
    if kind=='whoosh':
        n=int(.9*sr);t=np.arange(n)/sr;return flt(rs.randn(n),[300,2600],'band')*np.sin(np.pi*t/.9)**2.2*.55
def scrape(d=.75,f=2300,rough=1.):
    n=int(d*sr);t=np.arange(n)/sr;am=.55+.45*np.sin(2*np.pi*(23*t+3*t*t))*rough;x=flt(rs.randn(n),[f*.55,f*1.5],'band')*1.3+sum(g*np.sin(2*np.pi*f*r*t+3*np.sin(2*np.pi*31*t)) for r,g in((1,.16),(1.52,.11),(2.17,.06)))
    return x*am*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.18)*.42
def scream():
    d=1.9;n=int(d*sr);t=np.arange(n)/sr;f=2050+380*np.exp(-t*2)+60*np.sin(2*np.pi*7*t);p=2*np.pi*np.cumsum(f)/sr;x=np.sin(p)+.6*np.sin(2.01*p)+.35*np.sin(3.02*p)+.8*flt(rs.randn(n),[1500,5200],'band');return x*np.minimum(1,t/.08)*np.minimum(1,(d-t)/.35)*.2
def radio(d=3.4):
    n=int(d*sr);o=np.zeros(n+sr*3);q=[57,64,60,64,55,62,59,62]
    for i in range(int(d/.22)):
        x=keys(q[i%8]+12,.6,1.);j=int(i*.22*sr);o[j:j+len(x)]+=x*.5
        if i%2==0:x=thud(70,.25);o[j:j+len(x)]+=x*.9
        x=shk();o[j:j+len(x)]+=x*.5
    x=flt(o[:n],[420,3000],'band');x=np.tanh(x*2.4);t=np.arange(n)/sr;return x*(.12+.88*np.clip((t-.1)/.9,0,1)**1.5)*np.clip((d-t)/1.5,0,1)*.42
def click():
    t=np.arange(int(.05*sr))/sr;return (flt(rs.randn(len(t)),[900,4000],'band')*np.exp(-t*160))*1.2
def rain(d=12.):
    n=int(d*sr);t=np.arange(n)/sr;return flt(rs.randn(n),[700,7000],'band')*(.8+.2*np.sin(2*np.pi*.4*t))*np.minimum(1,t/1.5)*np.minimum(1,(d-t)/1.2)*.085
def off(d=1.7):
    # mains hum that runs down, with the click of a relay
    n=int(d*sr);t=np.arange(n)/sr;f=118*np.exp(-np.maximum(0,t-.36)*1.5);p=2*np.pi*np.cumsum(f)/sr;x=sum(g*np.sin(h*p) for h,g in((.5,.5),(1,1),(2,.5),(3,.3),(5,.12)))
    g=np.where(t<.07,.3,np.where(t<.2,1,np.where(t<.27,.2,np.where(t<.36,.8,np.exp(-(t-.36)*2.6)))));x=x*flt(g,60)*.2;k=click();i=int(.36*sr);x[i:i+len(k)]+=k*.8;return x*np.minimum(1,(d-t)/.2)
def boom(d=3.4):
    n=int(d*sr);t=np.arange(n)/sr;return (np.sin(2*np.pi*(34*t+2.2*(1-np.exp(-t*9))))*np.exp(-t*1.5)+.5*flt(rs.randn(n),160)*np.exp(-t*2.2)*3)*np.minimum(1,t/.008)*np.minimum(1,(d-t)/.5)*.75
def rumble(d=6.):
    n=int(d*sr);t=np.arange(n)/sr;return flt(rs.randn(n),90,o=3)*4.5*np.sin(np.pi*t/d)**1.2*.5
def wind(d=9.):
    n=int(d*sr);t=np.arange(n)/sr;x=flt(rs.randn(n),[180,900],'band');return x*(.55+.45*np.sin(2*np.pi*.23*t+1))*np.minimum(1,t/1.5)*np.minimum(1,(d-t)/2)*.16
def morse(s='-.-. --.- -..',u=.062):
    o=np.zeros(int(4.2*sr));t=.02
    for ch in s:
        if ch==' ':t+=2*u;continue
        for q,g in((t,1.),(t+(u if ch=='.' else 3*u),.55)):
            n=int(.03*sr);y=np.arange(n)/sr;x=(flt(rs.randn(n),[1400,5200],'band')+.5*np.sin(2*np.pi*2900*y))*np.exp(-y*170)*g;i=int(q*sr);o[i:i+n]+=x
        t+=(2 if ch=='.' else 4)*u
    return o*.8
def sparks(d=1.5):
    n=int(d*sr);o=np.zeros(n)
    for q in np.sort(rs.rand(46)**1.6)*(d-.06):
        m=int(rs.uniform(.003,.03)*sr);y=np.arange(m)/sr;i=int(q*sr);o[i:i+m]+=(flt(rs.randn(m),[1800,9000],'band')*np.exp(-y*140)*rs.uniform(.3,1.1))[:n-i]
    return o*.6
def fire(d=2.6):
    n=int(d*sr);t=np.arange(n)/sr;o=flt(rs.randn(n),[120,700],'band')*.2
    for q in rs.rand(26)*(d-.05):m=int(.012*sr);y=np.arange(m)/sr;i=int(q*sr);o[i:i+m]+=flt(rs.randn(m),[900,5000],'band')*np.exp(-y*300)*rs.uniform(.2,.9)
    return o*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.8)*.5
def glitch(d=.34):
    n=int(d*sr);t=np.arange(n)/sr;return np.sign(np.sin(2*np.pi*(610*t)))*(np.floor(t*38)%2)*np.exp(-t*7)*.1+flt(rs.randn(n),3000,'high')*np.exp(-t*16)*.1
def effects(ev,total):
    o=np.zeros(int(total*sr))
    for e in ev:
        t,k=e[:2];x=fx(k)*(e[2] if len(e)>2 else 1);i=int(t*sr);o[i:i+len(x)]+=x[:max(0,len(o)-i)]
    return o
