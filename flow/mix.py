import sys,json,subprocess,numpy as np;sys.path.insert(0,'.')
from scipy.io import wavfile
import score
T=json.load(open('flow/timing.json'));tot=T['_total'];a=lambda k:T[k]['at']
ev=[[.05,'thud',.8],[a('flag1')+2.9,'whoosh',.9],[a('flag1')+3.5,'thud',.9],[a('size')-.1,'whoosh',.8],[a('size')+.5,'pop',.8],[a('size')+1.95,'whoosh',.7],[a('zones')-.1,'whoosh',.7]]+[[a('zones')+.1+.12*i,'pop',.35] for i in range(11)]
ev+=[[a('ltu')-.1,'whoosh',.8],[a('ltu')+1.8,'whoosh',.6],[a('ltu')+3.35,'whoosh',.5],[a('ltu')+3.6,'thud',.8],[a('coup'),'thud',1.],[a('coup')+1.55,'whoosh',.6],[a('coup')+2.85,'thud',1.],[a('ukr')-.1,'whoosh',.8],[a('ukr')+.4,'thud',.6],[a('ukr')+1.25,'whoosh',.5],[a('ukr')+2.4,'thud',.8],[a('ukr')+3.7,'whoosh',.7]]
ev+=[[a('forest')-.1,'whoosh',.8],[a('forest')+.8,'pop',.7],[a('forest')+1.85,'whoosh',.7],[a('split')+.05,'thud',1.],[a('split')+.2,'whoosh',1.],[a('split')+.3,'thud',1.],[a('flag2')-.15,'whoosh',.8],[a('flag2')+2.7,'whoosh',.5],[a('end')-.2,'whoosh',.8]]+[[a('end')+.2+.05*i,'pop',.25] for i in range(15)]
M=score.music([(0,sys.argv[1] if len(sys.argv)>1 else 'curious')],tot);E=score.effects(ev,tot)
wavfile.write('tmp/music.wav',score.sr,M.astype(np.float32));wavfile.write('tmp/fx.wav',score.sr,E.astype(np.float32))
subprocess.run(['ffmpeg','-v','error','-y','-i','tmp/music.wav','-i','tmp/voice.wav','-i','tmp/fx.wav','-filter_complex',
'[1:a]aresample=48000,highpass=f=70,equalizer=f=3500:t=q:w=1:g=1.5,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000,aformat=channel_layouts=stereo,asplit[v][k];[0:a]volume=-4dB,aresample=48000[m];[m][k]sidechaincompress=threshold=0.03:ratio=3:attack=80:release=700[d];[2:a]volume=-5dB,aformat=channel_layouts=stereo[f];[v][d][f]amix=inputs=3:normalize=0:duration=longest,volume=1.6dB,alimiter=limit=0.84:level=false,aresample=48000[a]','-map','[a]','-t',str(tot),'out/mix.wav'],check=True)
