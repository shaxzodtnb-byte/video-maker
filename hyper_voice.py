"""Narration and music for a HyperFrames project.

voice.json: voice, speed, beats [{id, say, gap}], music [[time or beat id, mood]].
Writes assets/mix.wav and fills {{total}}, {{id.at}}, {{id.end}}, {{id.dur}} and {{id.0}} (start of a sentence) in index.html.
"""
import json,os,re,subprocess,sys
import numpy as np
from scipy.io import wavfile
import score,voice_track
p=sys.argv[1];job=json.load(open(p+'/voice.json'));os.makedirs(p+'/assets',exist_ok=True);os.makedirs('tmp',exist_ok=True)
V,T,total=voice_track.track(job['beats'],job.get('voice','af_heart'),job.get('speed',.92));total=round(total*30)/30
wavfile.write('tmp/voice.wav',voice_track.SR,V.astype(np.float32))
plan=[[T[a]['at'] if isinstance(a,str) else a,m] for a,m in job.get('music',[[0,'none']])]
if all(m=='none' for _,m in plan):M=np.zeros((int(total*score.sr),2))
else:M=score.music(plan,total)
wavfile.write('tmp/music.wav',score.sr,M.astype(np.float32))
# same voice level and ducking as story.py
subprocess.run(['ffmpeg','-v','error','-y','-i','tmp/music.wav','-i','tmp/voice.wav','-filter_complex',
 '[1:a]aresample=48000,highpass=f=70,equalizer=f=3500:t=q:w=1:g=1.5,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,aformat=channel_layouts=stereo,apad,asplit[v][k];'
 '[0:a]volume=-3.5dB,aresample=48000[m];[m][k]sidechaincompress=threshold=0.03:ratio=3:attack=80:release=700[d];'
 '[v][d]amix=inputs=2:normalize=0:duration=longest,volume=1.6dB,alimiter=limit=0.84:level=false,aresample=48000[a]',
 '-map','[a]','-t',str(total),p+'/assets/mix.wav'],check=True)
def fill(m):
    if m[1]=='total':return f'{total:.3f}'
    b,k=m[1].split('.');t=T[b]
    return f"{t['s'][int(k)][0] if k.isdigit() else t['end']-t['at'] if k=='dur' else t[k]:.3f}"
f=p+'/index.html';h=open(f,encoding='utf-8').read();open(f,'w',encoding='utf-8').write(re.sub(r'\{\{([\w.]+)\}\}',fill,h))
print('voice',round(total,2),'s',json.dumps(T))
