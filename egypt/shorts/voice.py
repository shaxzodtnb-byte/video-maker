import re,json,numpy as np,soundfile as sf,sys
from kokoro_onnx import Kokoro
SR=24000;K=Kokoro('voice/kokoro-v1.0.onnx','voice/voices-v1.0.bin')
FIX={'Merer':'mɛɹˈɛɹ','Philae':'fˈaɪli','Tutankhamun':'tˌuːtɑːŋkˈɑːmuːn','Hatshepsut':'hætʃˈɛpsuːt','Khufu':'kˈuːfuː','Tura':'tˈʊɹə','al-Jarf':'æl dʒˈɑːɹf','Wadi':'wˈɑːdi','Giza':'ɡˈiːzə'}
def ph(s):
    out=''
    for p in re.split('('+'|'.join(map(re.escape,sorted(FIX,key=len,reverse=True)))+')',s):
        if p in FIX:out=out.rstrip()+(' ' if out else '')+FIX[p]
        elif p.strip():
            q=K.tokenizer.phonemize(p.strip(),'en-us') if re.search('[A-Za-z0-9]',p) else p.strip()
            out+=('' if re.match(r"\s*[.,:;?!']",p) or not out else ' ')+q
    return out
D={}
for b in open('code/s.txt').read().strip().split('#')[1:]:
    n,*L=[x for x in b.strip().split('\n') if x];t=.12;S=[];A=[]
    for x in L:
        a,_=K.create(ph(x),voice='am_michael',speed=1.03,is_phonemes=True);e=np.abs(a);q=np.where(e>.008)[0];a=a[max(0,q[0]-300):q[-1]+1200]
        S.append(dict(text=x,a=round(t,3),b=round(t+len(a)/SR,3)));A.append((t,a));t+=len(a)/SR+(.16 if x.endswith('?') else .2)
    tot=t+.35;v=np.zeros(int(tot*SR)+10,np.float32)
    for o,a in A:i=int(o*SR);v[i:i+len(a)]+=a[:len(v)-i]
    sf.write(f'tmp/{n}.wav',v,SR);D[n]=dict(total=tot,s=S);print(n,round(tot,1),[round(s['b']-s['a'],1) for s in S])
json.dump(D,open('code/timing.json','w'),ensure_ascii=False,indent=0)
