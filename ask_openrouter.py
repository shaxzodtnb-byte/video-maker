# OpenRouter backend for ask.py. Key: OPENROUTER_API_KEY. Default model: NVIDIA Nemotron 3 Ultra.
import json,os,sys,base64,urllib.request,urllib.error
DEFAULT='nvidia/nemotron-3-ultra-550b-a55b'
URL='https://openrouter.ai/api/v1/chat/completions'
def run(J):
    K=os.environ.get('OPENROUTER_API_KEY','')
    if not K:print('NO OPENROUTER_API_KEY');sys.exit(1)
    content=[]
    for i,im in enumerate(J.get('images',[])):
        try:
            b=urllib.request.urlopen(urllib.request.Request(im['url'],headers={'User-Agent':'video-maker/1.0'}),timeout=60).read()
        except Exception as e:
            print('IMG FAIL',im['url'],e);continue
        mt='image/png' if b[:8]==b'\x89PNG\r\n\x1a\n' else 'image/gif' if b[:4]==b'GIF8' else 'image/webp' if b[8:12]==b'WEBP' else 'image/jpeg' if b[:3]==b'\xff\xd8\xff' else None
        if not mt:
            print('IMG FAIL',im['url'],'not an image');continue
        open(f'out/img-{i}.'+mt.split('/')[1].replace('jpeg','jpg'),'wb').write(b)
        content.append({'type':'text','text':f'Image {i}: {im.get("label","")}'})
        content.append({'type':'image_url','image_url':{'url':'data:'+mt+';base64,'+base64.b64encode(b).decode()}})
    content.append({'type':'text','text':J['prompt']})
    msg=content[0]['text'] if len(content)==1 else content
    m=J.get('model') or DEFAULT
    # paid id first, then the :free variant (works without credits, rate-limited)
    pick=[m]+([m+':free'] if not m.endswith(':free') else [])
    for m in pick:
        body={'model':m,'messages':[{'role':'user','content':msg}]}
        body['max_tokens']=J.get('max_tokens',8000)  # default keeps paid requests within small credit balances
        r=urllib.request.Request(URL,data=json.dumps(body).encode(),headers={'Content-Type':'application/json','Authorization':'Bearer '+K,'X-Title':'video-maker'})
        try:
            d=json.load(urllib.request.urlopen(r,timeout=600))
        except urllib.error.HTTPError as e:
            print('ERR',m,e.code,e.read().decode('utf-8','replace')[:300]);continue
        except Exception as e:
            print('ERR',m,repr(e)[:300]);continue
        if 'error' in d or not d.get('choices'):
            print('ERR',m,str(d)[:300]);continue
        t=(d['choices'][0].get('message') or {}).get('content') or ''
        if isinstance(t,list):t=''.join(p.get('text','') for p in t if isinstance(p,dict))
        if not isinstance(t,str):t=''
        if not t.strip():
            print('ERR',m,'empty answer',str(d)[:300]);continue
        open('out/answer.txt','w',encoding='utf-8').write(d.get('model',m)+'\n\n'+t);print('OK',m,len(t),d.get('usage'));return
    sys.exit(1)
