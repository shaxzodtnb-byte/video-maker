import json,sys,numpy as np,soundfile as sf,subprocess
from scipy.signal import resample_poly
import score as Z
sr=48000;T=json.load(open('timing.json'));n=sys.argv[1];S=T[n]['s'];tot=T[n]['total'];a=[s['a']-.1 for s in S]
v,_=sf.read(f'tmp/{n}.wav');v=resample_poly(v,2,1)
if n=='drain':
    plan=[(0,'deep'),(a[1],'curious'),(a[4],'warm'),(a[5],'deep'),(a[7],'tick'),(a[9],'hope')]
    ev=[(0,'whoosh',.8),(.2,'rumble',.5)]+[(x,'whoosh',.55) for x in a[1:]]+[(a[1]+2.2,'pop',.5),(a[4]+2.55,'whoosh',.4),(a[5]+1.75,'boom',.5),(a[5]+.5,'ding',.4),(a[6]+.1,'thud',.6),(a[7],'rumble',.5),(a[8]+1.2,'ding',.5),(a[9]+1.0,'boom',.8),(a[9]+2.1,'ding',.45),(a[10],'rumble',.6)]
elif n=='planets':
    plan=[(0,'deep'),(a[1],'curious'),(a[4],'deep'),(a[5],'hope'),(a[7],'deep'),(a[8],'tick'),(a[9],'deep'),(a[10],'hope')]
    ev=[(0,'boom',.9),(0,'rumble',.5),(1.35,'boom',.8),(1.25,'whoosh',.6)]+[(x-.08,'whoosh',.6) for x in a[1:10]]+[(a[1]+.05,'pop',.5),(a[2],'thud',.7),(a[3],'thud',.8),(a[3]+2.,'ding',.6),(a[4],'boom',.7),(a[5],'boom',.8),(a[6],'boom',1.),(a[6],'rumble',.6),(a[7]+.2,'rumble',.5),(a[7]+1.1,'ding',.5),(a[8]+1.95,'whoosh',.6),(a[9],'boom',1.),(a[9],'rumble',.9),(a[9]+1.2,'boom',.5),(a[10],'thud',.6),(a[10]+.35,'thud',.7),(a[10]+.7,'thud',.8),(a[10]+1.05,'boom',.9)]
elif n=='fall':
    plan=[(0,'deep'),(a[1],'tick'),(a[3],'deep'),(a[5],'deep'),(a[6],'hope'),(a[7],'tick'),(a[9],'hope'),(a[10],'deep')]
    ev=[(0,'whoosh',.9),(.1,'rumble',.6)]+[(x-.08,'whoosh',.6) for x in a[1:]]+[(a[1],'boom',.6),(a[1]+2.2,'whoosh',.8),(a[2]+1.1,'boom',.6),(a[3],'rumble',.8),(a[3]+.2,'boom',.7),(a[4],'boom',.8),(a[4]+.2,'rumble',.8),(a[5],'boom',1.),(a[5]+.3,'rumble',.7),(a[6]+.1,'ding',.5),(a[7],'rumble',.8),(a[7]+.1,'boom',.6),(a[9]+1.5,'pop',.7),(a[9]+1.6,'ding',.6),(a[10],'thud',.8),(a[10]+1.6,'whoosh',1.),(a[10]+1.6,'rumble',.6)]
else:
    plan=[(0,'curious'),(a[3],'tick'),(a[6],'deep'),(a[7],'curious'),(a[10],'hope'),(a[12],'deep'),(a[13],'hope')]
    w=S[8];ev=[(x,'whoosh',.5) for x in [0]+a[1:]]+[(a[1]+1.5,'whoosh',.4)]+[(a[2]+x,'pop',.5) for x in(0,.4,.8,1.2,1.6,2.)]+[(a[2]+x+.7,'thud',.35) for x in(0,.4,.8,1.2,1.6,2.)]+[(a[3]+.1,'thud',.8),(a[4]+.1,'thud',.8),(a[5]+.1,'thud',.8),(a[6],'boom',.6),(a[11]+1.55,'boom',.6),(a[11]+1.7,'ding',.5),(a[12],'boom',.5)]+[(a[8]+x,'pop',.5) for x in(.1,.75,1.35)]+[(a[9]+.1+i*.1,'tick',.5) for i in range(15)]+[(a[10]+i*.11,'thud',.3) for i in range(14)]+[(a[13]+.15+i*.22,'pop',.7) for i in range(4)]
N=int(tot*sr);v=np.pad(v,(0,max(0,N-len(v))))[:N]*.9;m=Z.music(plan,tot)[:N];e=Z.effects(ev,tot)[:N]
env=np.convolve(np.abs(v),np.ones(4800)/4800,'same');duck=1-.5*np.clip(env/.05,0,1);f=min(len(m),N);o=np.zeros((N,2));o[:f]+=m[:f]*.55*duck[:f,None];o[:len(e)]+=e[:,None]*.5;o+=v[:,None];o=np.tanh(o*1.05);o[-2400:]*=np.linspace(1,0,2400)[:,None]
sf.write(f'tmp/{n}_mix0.wav',o,sr);subprocess.run(['ffmpeg','-v','error','-y','-i',f'tmp/{n}_mix0.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000',f'tmp/{n}_mix.wav'],check=True);print(n,'ok',tot)
