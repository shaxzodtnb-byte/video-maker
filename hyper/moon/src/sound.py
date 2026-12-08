"""Voices, music and effects for "Who Ate the Moon?". Run from the repo root; writes assets/mix.m4a and assets/data.js.
Each character has a voice of its own: a blend of Kokoro voices, then a new pitch and size."""
import json,os,subprocess,sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
from fractions import Fraction
sys.path.insert(0,'.')
import tts
tts.FW.update({'pip':'pˈɪp','zizi':'zˈizi','boomer':'bˈumɚ'.replace('ɚ','əɹ'),'ahh':'ˈɑːɑː','aah':'ˈæːæː','hee':'hˈi','hmm':'hˈʌm','psst':'psˈɪst','uh':'ˈʌ','oh':'ˈO','whoa':'wˈO'})
SR=24000;P='hyper/moon/';rs=np.random.RandomState(4)
def blend(**k):
    s=sum(k.values());return sum(tts.V[a]*(w/s) for a,w in k.items())
# size>1: smaller throat and higher voice. speed is what the listener hears.
WHO=dict(
 pip=dict(v=blend(af_bella=5,jf_nezumi=3,am_puck=2),size=1.27,speed=1.0),
 boomer=dict(v=blend(am_fenrir=4,am_santa=3,am_onyx=3),size=.76,speed=.93),
 zizi=dict(v=blend(af_jessica=4,zf_xiaoyi=3,af_nova=3),size=1.52,speed=1.2,buzz=1),
 granny=dict(v=blend(bf_emma=4,bf_alice=3,am_santa=3),size=.96,speed=.86,shake=1))
L=[ # id, who, words, pause after, speed factor
 ('stop','pip','Stop! Somebody ate the moon!',.45,1),
 ('look','pip','Last week it was big and round. Now it is just a slice!',.45,1.02),
 ('case','pip','Detective Pip is on the case.',.75,.97),
 ('open','pip','Boomer! Did you eat the moon?',.45,1),
 ('pies','boomer','Me? No. I ate seven pies. And a hat.',.4,1),
 ('hat','pip','A hat?',.35,.9),
 ('looked','boomer','It looked like a pie.',1.0,.95),
 ('guilty','pip','Hmm. Not guilty.',.8,.97),
 ('notme','zizi','Not me! Not me! I am too small! I ate one crumb, and I needed a nap!',.5,1),
 ('who','pip','Then who ate it?',1.1,.9),
 ('nobody','granny','Nobody ate the moon, little one.',.3,1),
 ('rock','pip','Aah! The rock is talking!',.35,1.08),
 ('dear','granny','I am a turtle, dear.',.8,.95),
 ('ball','granny','The moon is a big ball. It has no light of its own. The sun shines on it.',.45,1),
 ('roles','granny','Zizi, you be the sun. Boomer, you hold the moon.',.4,1),
 ('sun','zizi','I am the sun! Look at me shine!',.45,1),
 ('me','pip','And me?',.35,1),
 ('earth','granny','You are the Earth. Stand still, and look.',.8,1),
 ('around','granny','The sun always lights one half. But the moon travels around you.',.5,1),
 ('slice','pip','I see a slice!',1.3,1),
 ('half','pip','Now a half!',1.3,1),
 ('whole','pip','Now the whole moon!',1.0,.97),
 ('there','pip','It was there the whole time!',.6,1),
 ('pie','boomer','So, it is not a pie?',.3,.95),
 ('no','granny','No, dear.',.6,.95),
 ('wait','granny','Now wait, and watch. Night after night, it grows again.',2.3,.97),
 ('back','pip','The moon is back! Case closed!',1.0,1),
 ('like','boomer','It looks like a cookie.',.5,.95),
 ('cookie','pip','Wait. Where is my cookie?',.8,.93),
 ('what','boomer','What cookie?',.8,.9),
 ('giggle','zizi','Hee hee hee hee!',.4,1),
 ('ask','pip','Hmm. Who do you think ate it?',1.3,.95)]
def voice(who,text,f):
    w=WHO[who];tts_V={**{'x':w['v']}}
    old=tts.V;tts.V=tts_V
    out=[];words=[];t=0
    import re
    for k,s in enumerate(re.findall(r'[^.?!]+[.?!]',text)):
        s=s.strip();a=tts.say(tts.phon(s),'x',w['speed']*f/w['size'])
        fr=Fraction(1/w['size']).limit_denominator(60);a=resample_poly(a,fr.numerator,fr.denominator)
        a=a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.12
        nz=np.where(np.abs(a)>.01)[0];a=a[max(0,nz[0]-300):nz[-1]+900].copy();a[:100]*=np.linspace(0,1,100);a[-500:]*=np.linspace(1,0,500)
        if k:gap=np.zeros(int(.2*SR));out.append(gap);t+=.2
        ws=s.split();c=np.array([len(x.strip('.,?!'))+1.6+(1.5 if x[-1]==',' else 0) for x in ws],float);c=np.r_[0,np.cumsum(c)/c.sum()]*(len(a)/SR-.06)
        words+=[[x,round(t+c[i],3),k] for i,x in enumerate(ws)];out.append(a);t+=len(a)/SR
    tts.V=old;a=np.concatenate(out);tt=np.arange(len(a))/SR
    if w.get('buzz'):a=a*(1+.22*np.sin(2*np.pi*31*tt))
    if w.get('shake'):
        a=np.interp(tt+.0011*np.sin(2*np.pi*5.6*tt),tt,a);a=a*(1+.14*np.sin(2*np.pi*5.6*tt+1))
    return a,words
t=.12;pl=[];lines=[]
for i,who,s,gap,f in L:
    a,ws=voice(who,s,f);pl.append((t,a));lines.append(dict(id=i,who=who,at=round(t,3),end=round(t+len(a)/SR,3),words=[[w,round(t+x,3),k] for w,x,k in ws]));t+=len(a)/SR+gap
total=round(np.ceil(t*30)/30,4);N=int(total*SR)
V=np.zeros(N)
for a0,a in pl:i=int(a0*SR);V[i:i+len(a)]+=a[:N-i]
T={l['id']:l for l in lines}
# mouth: one value a frame
mouth={k:[0]*int(total*30+2) for k in WHO}
for l,(a0,a) in zip(lines,pl):
    for fr in range(int(a0*30),int((a0+len(a)/SR)*30)+1):
        j=int((fr/30-a0)*SR);x=a[max(0,j-400):j+500]
        if len(x):mouth[l['who']][fr]=round(float(min(1,np.sqrt((x**2).mean())/.17)),2)
for k in mouth:
    m=np.array(mouth[k]);mouth[k]=[round(float(x),2) for x in np.maximum(m,np.r_[0,m[:-1]]*.55)]
# music: plucked strings, marimba, a soft bass. 104 bpm, sneaky minor, then warm major.
def flt(x,f,k='low'):return sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d=.5):
    n=int(d*SR);q=np.arange(n)/SR;f=hz(m);return sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*(7+4*h))/h**1.1 for h in range(1,7))*np.minimum(1,q/.002)
def mar(m,d=.9):
    n=int(d*SR);q=np.arange(n)/SR;f=hz(m);return (np.sin(2*np.pi*f*q)*np.exp(-q*6)+.35*np.sin(2*np.pi*f*3.93*q)*np.exp(-q*20))*np.minimum(1,q/.002)
def bell(m,d=2.2):
    n=int(d*SR);q=np.arange(n)/SR;f=hz(m);return (np.sin(2*np.pi*f*q)*np.exp(-q*2.4)+.4*np.sin(2*np.pi*f*2.76*q)*np.exp(-q*5)+.2*np.sin(2*np.pi*f*5.4*q)*np.exp(-q*9))*np.minimum(1,q/.003)
def pad(ms,d):
    n=int(d*SR);q=np.arange(n)/SR;x=sum(np.sin(2*np.pi*hz(m)*q+rs.rand()*6)+.4*np.sin(4*np.pi*hz(m)*1.002*q) for m in ms);return flt(x,1400)*np.minimum(1,q/.5)*np.minimum(1,(d-q)/.6)
M=np.zeros(N+SR*3)
def put(x,at,g):
    i=int(at*SR)
    if 0<=i<len(M):M[i:i+len(x)]+=x[:len(M)-i]*g
b=60/104/2;bar=8*b
SN=[(45,[57,60,64]),(45,[57,60,64]),(50,[57,62,65]),(40,[56,59,64])];WA=[(48,[60,64,67]),(45,[60,64,69]),(41,[60,65,69]),(43,[59,62,67])]
mel=[[69,None,72,None,71,69,None,64],[None,64,69,None,68,None,64,None],[74,None,72,69,None,None,65,None],[68,None,71,None,64,None,None,None]]
wm=[[72,None,76,None,79,None,76,None],[76,None,72,None,69,None,72,None],[77,None,76,None,72,None,69,None],[74,None,71,None,67,None,71,None]]
g0,g1=T['nobody']['at']-.2,T['back']['end'];n=0
while n*bar<total-.4:
    at=n*bar;warm=g0<=at+bar/2<g1+.4;r,ch=(WA if warm else SN)[n%4]
    for i in range(8):
        x=at+i*b+(b*.16 if i%2 else 0)
        if x>total-1.2:break
        if i in(0,4):put(pluck(r-12+(7 if i else 0),.7),x,.5)
        if i%2:put(sum(pluck(m,.28) for m in ch),x,.075 if not warm else .05)
        m=(wm if warm else mel)[n%4][i]
        if m and n:put(mar(m),x,.17 if not warm else .15)
        if not warm and i in(2,6):q=flt(rs.randn(int(.05*SR))*np.exp(-np.arange(int(.05*SR))/SR*90),4000,'high');put(q,x,.1)
    if warm:put(pad(ch,bar+.6),at,.035)
    n+=1
# effects
F=np.zeros(N+SR*3)
def fx(x,at,g=1):
    i=max(0,int(at*SR));F[i:i+len(x)]+=x[:len(F)-i]*g
def sweep(a,c,d,g=lambda q,d:np.sin(np.pi*q/d)):
    q=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*np.cumsum(a*(c/a)**(q/d))/SR)*g(q,d)
def whoosh(d=.45):
    q=np.arange(int(d*SR))/SR;return flt(rs.randn(len(q)),[500,3500],'band')*np.sin(np.pi*q/d)**2
def thud(f0=70,d=.35):
    q=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*np.cumsum(f0*(1+1.5*np.exp(-q*30)))/SR)*np.exp(-q*11)
pop=lambda:sweep(300,900,.09)
def crunch():
    x=np.zeros(int(.4*SR))
    for k in range(9):j=int(rs.rand()*.32*SR);c=flt(rs.randn(700),[1500,6000],'band')*np.exp(-np.arange(700)/140);x[j:j+700]+=c*rs.uniform(.5,1)
    return x
def buzz(d):
    q=np.arange(int(d*SR))/SR;f=210+50*np.sin(2*np.pi*3*q);return flt(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),1500)*np.sin(np.pi*q/d)
E=lambda i:T[i]['at'];Z=lambda i:T[i]['end']
fx(sweep(500,1500,.22),E('look')-.1,.08);fx(whoosh(),E('case')-.25,.4);fx(pop(),Z('case')+.05,.3);fx(bell(88,1.2),Z('case')+.1,.12)
fx(thud(),E('open')-.1,.7);fx(thud(),E('pies')-.2,.8);fx(thud(60),Z('looked')-.02,.4);fx(sweep(220,110,.5),Z('looked')+.1,.14)
fx(buzz(1.),E('notme')-.6,.10);fx(whoosh(.3),E('notme')-.25,.3)
fx(flt(rs.randn(int(.8*SR)),300)*np.sin(np.pi*np.linspace(0,1,int(.8*SR))),E('nobody')-.6,1.2);fx(sweep(350,1300,.25),E('rock')-.1,.16);fx(thud(90),E('rock')+.3,.4)
fx(sweep(400,1600,.6),E('sun')-.1,.1)
for i,m in(('ball',79),('roles',84)):fx(bell(m),E(i)-.15,.09)
for i,m in(('slice',76),('half',79),('whole',84)):fx(bell(m),E(i)-.2,.2);fx(bell(m+7),E(i)-.12,.1)
for k in range(8):fx(bell(72+[0,2,4,5,7,9,11,12][k],1.6),Z('wait')-.9+k*.28,.07+.012*k)
for m in(72,76,79,84):fx(bell(m,2.6),E('back')-.1,.11)
fx(thud(80),Z('back')+.1,.5);fx(sweep(900,300,.3),E('cookie')-.05,.10);fx(crunch(),Z('cookie')+.15,.8);fx(crunch(),Z('cookie')+.48,.7);fx(crunch(),E('giggle')-.45,.5);fx(buzz(.8),E('giggle'),.04);fx(pop(),Z('ask')+.15,.3)
# a small night: crickets
q=np.arange(N)/SR;cr=np.sin(2*np.pi*4300*q)*(np.sin(2*np.pi*27*q)>0)*((q%1.7)<.45)*.006
ir=rs.randn(int(1.3*SR))*np.exp(-np.arange(int(1.3*SR))/SR*5);ir/=np.sqrt((ir**2).sum())
wet=lambda x,g:(x[:N]+g*fftconvolve(x,ir)[:N])
mu=wet(M,.35);mu/=np.abs(mu).max();mu[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
os.makedirs('tmp',exist_ok=True)
for n_,x in(('v',wet(V,.05)),('m',mu*.5),('f',wet(F,.2)*.5+cr)):wavfile.write(f'tmp/{n_}.wav',SR,x.astype(np.float32))
subprocess.run(['ffmpeg','-v','error','-y','-i','tmp/m.wav','-i','tmp/v.wav','-i','tmp/f.wav','-filter_complex','[1:a]aresample=48000,highpass=f=70,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,apad,asplit[v][k];[0:a]volume=-5dB,aresample=48000[m];[m][k]sidechaincompress=threshold=0.03:ratio=3.5:attack=40:release=350[d];[2:a]aresample=48000,volume=-2dB[f];[v][d][f]amix=inputs=3:normalize=0:duration=longest,volume=2dB,alimiter=limit=0.84:level=false,aresample=48000,aformat=channel_layouts=stereo[a]','-map','[a]','-t',str(total),'-c:a','aac','-b:a','192k',P+'assets/mix.m4a'],check=True)
open(P+'assets/data.js','w').write('window.SHOW='+json.dumps(dict(total=total,lines=lines,mouth=mouth),ensure_ascii=False,separators=(',',':'))+';\n')
print('total',total);[print(l['id'],l['who'],l['at'],l['end']) for l in lines]
