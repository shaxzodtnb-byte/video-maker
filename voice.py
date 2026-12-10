"""Narration only: narration/<name>.json -> out/<name>.wav and out/<name>.timing.json (start and end of every beat and sentence)."""
import json,os,sys,wave,numpy as np
from voice_track import track,SR
job=json.load(open(sys.argv[1]));name=os.path.splitext(os.path.basename(sys.argv[1]))[0]
V,T,t=track(job['beats'],job.get('voice','af_heart'),job.get('speed',1.0))
V=np.clip(V/max(1e-6,np.abs(V).max())*.89,-1,1)
os.makedirs('out',exist_ok=True)
with wave.open(f'out/{name}.wav','wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((V*32767).astype(np.int16).tobytes())
json.dump(dict(total=round(t,2),beats=T),open(f'out/{name}.timing.json','w'),indent=1)
print('total seconds',round(t,1))
