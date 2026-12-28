"""voice + score + effects -> tmp/mix.wav (48 kHz stereo, -14 LUFS target set by ffmpeg)"""
import json,numpy as np,soundfile as sf,sys
from scipy.signal import resample_poly
import score
sr=48000;J=json.load(open('timing.json'));S=J['s'];tot=J['total'];A=lambda i:S[i]['a']
ch=[s['a'] for s in S if s['first']];print(ch)
plan=[[0,'curious'],[ch[1]-1.2,'warm'],[ch[2]-1.2,'curious'],[ch[3]-1.2,'hope'],[ch[4]-1.2,'deep'],[ch[5]-1.2,'hope'],[ch[6]-1.2,'curious'],[ch[7]-1.2,'tick'],[ch[8]-1.2,'warm'],[ch[9]-1.2,'night']]
f=[i for i,s in enumerate(S) if s['text'].startswith('After that, silence')][0];g=[i for i,s in enumerate(S) if s['text'].startswith('Then, in 1799')][0];plan+=[[A(f)-.3,'none'],[A(g)-.4,'curious'],[A(g+5)-.3,'hope']]
m=score.music(plan,tot);np.save('tmp/music.npy',m.astype(np.float32));print(m.shape)
