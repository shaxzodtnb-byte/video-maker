import json,os,sys,base64,urllib.request,urllib.error
J=json.load(open(sys.argv[1]));K=os.environ.get('GEMINI_API_KEY','')
os.makedirs('out',exist_ok=True)
# OpenRouter: {"provider":"openrouter"} or a "model" with a slash (e.g. "nvidia/nemotron-3-ultra-550b-a55b")
_m=J.get('model') or ''
if J.get('provider')=='openrouter' or ('/' in _m and not _m.startswith(('models/','tunedModels/'))):
    import ask_openrouter;ask_openrouter.run(J);sys.exit(0)
if not K:print('NO KEY');sys.exit(1)
def call(url,body=None):
    r=urllib.request.Request(url,data=json.dumps(body).encode() if body else None,headers={'Content-Type':'application/json','x-goog-api-key':K})
    return json.load(urllib.request.urlopen(r,timeout=420))
# optional "images": [{"label": "...", "url": "..."}] -> sent to Gemini and saved to out/img-N.jpg
parts=[]
for i,im in enumerate(J.get('images',[])):
    try:
        b=urllib.request.urlopen(urllib.request.Request(im['url'],headers={'User-Agent':'video-maker/1.0'}),timeout=60).read()
    except Exception as e:
        print('IMG FAIL',im['url'],e);continue
    open(f'out/img-{i}.jpg','wb').write(b)
    parts.append({'text':f'Image {i}: {im.get("label","")}'})
    parts.append({'inline_data':{'mime_type':'image/jpeg','data':base64.b64encode(b).decode()}})
parts.append({'text':J['prompt']})
B='https://generativelanguage.googleapis.com/v1beta/'
ms=[m['name'] for m in call(B+'models?pageSize=200')['models'] if 'generateContent' in m.get('supportedGenerationMethods',[])]
print('MODELS',[m for m in ms if 'flash' in m][:12])
want=J.get('model')
pick=[m for m in ms if want and want in m] or [m for m in ms if 'flash' in m and not any(x in m for x in('lite','image','tts','live','thinking','preview','exp'))] or [m for m in ms if 'flash' in m]
m=pick[0];print('USING',m)
last=None
for m in pick[:4]:
    try:
        r=call(B+m+':generateContent',{'contents':[{'parts':parts}]})
        t=r['candidates'][0]['content']['parts'][0]['text'];open('out/answer.txt','w').write(m+'\n\n'+t);print('OK',m,len(t));break
    except urllib.error.HTTPError as e:
        last=e.read().decode()[:300];print('ERR',m,e.code,last)
else:sys.exit(1)
