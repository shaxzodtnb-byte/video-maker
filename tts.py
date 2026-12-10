"""English narration with the Kokoro voice model (Apache-2.0)."""
import json,re,os,numpy as np,onnxruntime as ort
D=os.environ.get('VOICE_DIR','voice')+'/'
G=json.load(open(D+'misaki/misaki/data/us_gold.json'));Sv=json.load(open(D+'misaki/misaki/data/us_silver.json'));VC=json.load(open(D+'ko/src/kokoro_onnx/config.json'))['vocab']
# context-dependent small words, as misaki says them
FW={'a':'ɐ','the':'ðə','to':'tə','and':'ænd','in':'ɪn','at':'æt','for':'fɔɹ','of':'ʌv','on':'ˌɔn','or':'ɔɹ','it':'ɪt','was':'wʌz','were':'wɜɹ','we':'wi','our':'ˌWəɹ','you':'ju','your':'jʊɹ','from':'fɹʌm','but':'bˌʌt','by':'bI','then':'ðˈɛn','when':'wˌɛn','not':'nˌɑt','just':'ʤˈʌst','this':'ðɪs',"you're":'jʊɹ','gps':'ʤˌipˌiˈɛs','dna':'dˌiˌɛnˈA','ac':'ˌAsˈi','us':'ˌʌs','spacex':'spˌAsˈɛks','starlink':'stˈɑɹlˌɪŋk','carrington':'kˈɛɹɪŋtən','ai':'ˌAˈI','pdf':'pˌidˌiˈɛf','html':'ˌAʧtˌiˌɛmˈɛl'}
def look(w):
    for d in(G,Sv):
        for k in(w,w.capitalize()):
            if k in d:
                v=d[k];return v if isinstance(v,str) else v['DEFAULT']
def g2p(w):
    l=w.lower()
    if l in FW:return FW[l]
    p=look(l)
    if p:return p
    if l.endswith('ies') and look(l[:-3]+'y'):return look(l[:-3]+'y')+'z'
    vd=lambda s:s[-1] in 'ptkfθ'
    if l.endswith("'s") and (b:=look(l[:-2])):return b+('ᵻz' if b[-1] in 'szʃʒʧʤ' else 's' if vd(b) else 'z')
    for suf in('es','s'):
        if l.endswith(suf) and look(l[:-len(suf)]):
            b=look(l[:-len(suf)]);return b+('ᵻz' if b[-1] in 'szʃʒʧʤ' else 's' if vd(b) else 'z')
    if l.endswith('ed'):
        for b in(l[:-2],l[:-1]):
            if look(b):q=look(b);return q+('ᵻd' if q[-1] in 'td' else 't' if q[-1] in 'pkfθʃsʧ' else 'd')
    if l.endswith('ing'):
        for b in(l[:-3],l[:-3]+'e',l[:-4]):
            if look(b):
                q=look(b);return (q[:-1]+'ɾ' if q[-1]=='t' and q[-2] in 'AIWOYaeiouɑæɛɪʊʌəɜ' else q)+'ɪŋ'
    # a word the dictionary does not know: ask espeak
    from kokoro_onnx.tokenizer import Tokenizer
    q=Tokenizer().phonemize(w,'en-us').strip();print('espeak:',w,q)
    for a,b in(('eɪ','A'),('aɪ','I'),('aʊ','W'),('oʊ','O'),('ɔɪ','Y'),('tʃ','ʧ'),('dʒ','ʤ'),('ː',''),('ɚ','əɹ'),('ɝ','ɜɹ'),('r','ɹ')):q=q.replace(a,b)
    return ''.join(c for c in q if c in VC and c not in ' .,')
def phon(t):
    ws=re.findall(r"[A-Za-z']+|[.,:;!?—]",t);o=''
    for i,w in enumerate(ws):
        if re.match(r'\W',w) :o+=w;continue
        p=g2p(w);nx=ws[i+1] if i+1<len(ws) else ''
        if w.lower()=='the' and nx and g2p(nx).lstrip('ˈˌ')[0] in 'AIWOYaeiouɑæɛɪʊʌəɜɔ':p='ði'
        o+=(' ' if o else '')+p
    return o
S=ort.InferenceSession(D+'kokoro-v1.0.onnx');V=np.load(D+'voices-v1.0.bin')
def say(p,voice='af_heart',speed=1.):
    bad=[c for c in p if c not in VC];assert not bad,bad
    k=[VC[c] for c in p];a=S.run(None,{'tokens':np.array([[0,*k,0]],np.int64),'style':V[voice][len(k)].astype(np.float32).reshape(1,256),'speed':np.array([speed],np.float32)})[0].ravel()
    e=np.abs(a)>.01;i=np.where(e)[0];return a[max(0,i[0]-600):i[-1]+2400]
