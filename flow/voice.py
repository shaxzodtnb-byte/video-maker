import json,sys,os;sys.path.insert(0,'.')
import voice_track,numpy as np
from scipy.io import wavfile
S=json.load(open('flow/ussr_script.json'));V,T,tot=voice_track.track(S['beats'],S['voice'],S['speed'],lead=.15,inner=.15)
os.makedirs('tmp',exist_ok=True);wavfile.write('tmp/voice.wav',voice_track.SR,V.astype(np.float32));json.dump(dict(T,_total=tot),open('flow/timing.json','w'),indent=1);print(tot,{k:(round(v['at'],1),round(v['end']-v['at'],1)) for k,v in T.items()})
