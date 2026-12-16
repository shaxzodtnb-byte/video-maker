"""Piper neural voice (free, open model). Same interface as tts.py: phon() returns the text, say() returns float audio at SR."""
import os,numpy as np
from piper import PiperVoice,SynthesisConfig
SR=24000
_V={}
def _load(name):
    if name not in _V:
        d=os.environ.get('PIPER_DIR','voice/piper')+'/'
        _V[name]=PiperVoice.load(d+name+'.onnx',config_path=d+name+'.onnx.json')
    return _V[name]
def phon(t):return t
def say(text,voice,speed=1.):
    v=_load(voice)
    chunks=[np.asarray(c.audio_float_array,dtype=np.float32) for c in v.synthesize(text,syn_config=SynthesisConfig(length_scale=1./speed))]
    a=np.concatenate(chunks) if chunks else np.zeros(1,np.float32)
    n=int(len(a)*SR/v.config.sample_rate)
    return np.interp(np.linspace(0,len(a)-1,n),np.arange(len(a)),a).astype(np.float32)
