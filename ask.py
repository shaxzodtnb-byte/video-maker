import json,os,sys,urllib.request,urllib.error
J=json.load(open(sys.argv[1]));K=os.environ.get('GEMINI_API_KEY','')
os.makedirs('out',exist_ok=True)
if not K:print('NO KEY');sys.exit(1)
def call(url,body=None):
    r=urllib.request.Request(url,data=json.dumps(body).encode() if body else None,headers={'Content-Type':'application/json','x-goog-api-key':K})
    return json.load(urllib.request.urlopen(r,timeout=120))
B='https://generativelanguage.googleapis.com/v1beta/'
ms=[m['name'] for m in call(B+'models?pageSize=200')['models'] if 'generateContent' in m.get('supportedGenerationMethods',[])]
print('MODELS',[m for m in ms if 'flash' in m][:12])
want=J.get('model')
pick=[m for m in ms if want and want in m] or [m for m in ms if 'flash' in m and not any(x in m for x in('lite','image','tts','live','thinking','preview','exp'))] or [m for m in ms if 'flash' in m]
m=pick[0];print('USING',m)
last=None
for m in pick[:4]:
    try:
        r=call(B+m+':generateContent',{'contents':[{'parts':[{'text':J['prompt']}]}]})
        t=r['candidates'][0]['content']['parts'][0]['text'];open('out/answer.txt','w').write(m+'\n\n'+t);print('OK',m,len(t));break
    except urllib.error.HTTPError as e:
        last=e.read().decode()[:300];print('ERR',m,e.code,last)
else:sys.exit(1)
