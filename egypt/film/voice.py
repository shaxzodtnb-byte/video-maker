"""s.md -> tmp/voice.wav + timing.json (one entry per sentence)"""
import re,json,sys,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from concurrent.futures import ThreadPoolExecutor
SR=24000;K=Kokoro('voice/kokoro-v1.0.onnx','voice/voices-v1.0.bin');os.makedirs('tmp/v',exist_ok=True)
FIX={'Merer':'mɛɹˈɛɹ','Imhotep':'ɪmhˈoʊtɛp','Akhenaten':'ˌɑːkənˈɑːtən','Nesmeterakhem':'nɛsmˌɛtɚɹˈɑːkɛm','Ankhtifi':'ˌɑːŋktˈiːfi','Mentuhotep':'mˌɛntuːhˈoʊtɛp','Champollion':'ʃˌɑːmpoʊljˈoʊn','Philae':'fˈaɪli','Tutankhamun':'tˌuːtɑːŋkˈɑːmuːn','Hatshepsut':'hætʃˈɛpsuːt','Aten':'ˈɑːtən','Jean-François':'ʒˌɑːnfɹɑːnswˈɑː','Punt':'pˈʊnt','Djoser':'dʒˈoʊsɚ'}
YEAR={'BC':'B C','146':'146'}
def ph(s):
    out='';parts=re.split('('+'|'.join(re.escape(k) for k in sorted(FIX,key=len,reverse=True))+')',s)
    for p in parts:
        if p in FIX:out=out.rstrip()+(' ' if out else '')+FIX[p]
        elif p.strip():
            q=K.tokenizer.phonemize(p.strip(),'en-us') if re.search('[A-Za-z0-9]',p) else p.strip()
            out+=('' if re.match(r"[\s]*[.,:;?!']",p) or not out else ' ')+q
    return out
T=open('s.md').read();S=[];ch=0
for blk in re.split(r'\n\s*\n',T.strip()):
    blk=blk.strip()
    if blk.startswith('##'):ch+=1;title=re.sub(r'^##\s*[\d:]+\s*','',blk);new=1;continue
    ss=[x.strip() for x in re.findall(r"(?:[^.?!]|(?<=\d)\.(?=\d))+[.?!]+",blk)]
    for i,x in enumerate(ss):S.append(dict(ch=ch,title=title,first=new,para=i==0,text=x));new=0
gap=[];aud=[]
for i,s in enumerate(S):
    f=f'tmp/v/{i:03d}.wav';p=ph(s['text']);s['ph']=p
    if os.path.exists(f) and os.path.exists(f+'.t') and open(f+'.t').read()==p:a=sf.read(f)[0]
    else:
        a,_=K.create(p,voice=sys.argv[1] if len(sys.argv)>1 else 'am_michael',speed=.93,is_phonemes=True)
        e=np.abs(a);q=np.where(e>.008)[0];a=a[max(0,q[0]-400):q[-1]+1600];sf.write(f,a,SR);open(f+'.t','w').write(p)
    aud.append(a)
t=.35;V=[]
for i,s in enumerate(S):
    if i:t+=1.9 if s["first"] else .62 if s["para"] else .3
    s['a']=round(t,3);t+=len(aud[i])/SR;s['b']=round(t,3)
tot=t+12
v=np.zeros(int(tot*SR),np.float32)
for s,a in zip(S,aud):i=int(s['a']*SR);v[i:i+len(a)]+=a
sf.write('tmp/voice.wav',v,SR);json.dump(dict(total=tot,s=S),open('timing.json','w'),indent=0,ensure_ascii=False)
for i,s in enumerate(S):print(i,s['a'],round(s['b']-s['a'],1),s['text'])
print(tot)
