import json,os,sys,base64,urllib.request,urllib.error
J=json.load(open(sys.argv[1]));K=os.environ.get('GEMINI_API_KEY','')
os.makedirs('out',exist_ok=True)
if not K:print('NO KEY');sys.exit(1)
import time
def call(url,body=None,tries=J.get('tries',4)):
    for k in range(tries):
        try:return _call(url,body)
        except urllib.error.HTTPError as e:
            if e.code not in(429,500,503) or k==tries-1:raise
            print('retry',e.code,url[-40:]);time.sleep(30*(k+1))
def _call(url,body=None):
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
# optional "audio": [{"label": "...", "path": "file in this repo.mp3"}] -> Gemini listens to it
for i,a in enumerate(J.get('audio',[])):
    b=open(a['path'],'rb').read()
    parts.append({'text':f'Audio {i}: {a.get("label","")}'});parts.append({'inline_data':{'mime_type':'audio/mp3','data':base64.b64encode(b).decode()}})
# optional "clips": [{"label": "...", "path": "small.mp4 in this repo", "fps": 1}] -> Gemini watches the file (whole request must stay under 20 MB)
for i,c in enumerate(J.get('clips',[])):
    b=open(c['path'],'rb').read();p={'inline_data':{'mime_type':'video/mp4','data':base64.b64encode(b).decode()}}
    if c.get('fps'):p['video_metadata']={'fps':c['fps']}
    parts.append({'text':f'Video {i}: {c.get("label","")}'});parts.append(p)
# optional "videos": [{"label": "...", "url": "https://www.youtube.com/watch?v=...", "start": 0, "end": 180, "fps": 0.5}] -> Gemini watches the public YouTube video (sound and picture)
for i,v in enumerate(J.get('videos',[])):
    parts.append({'text':f'Video {i}: {v.get("label","")}'})
    p={'file_data':{'file_uri':v['url']}};m={}
    if 'start' in v:m['start_offset']=f"{v['start']}s"
    if 'end' in v:m['end_offset']=f"{v['end']}s"
    if 'fps' in v:m['fps']=v['fps']
    if m:p['video_metadata']=m
    parts.append(p)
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
        body={'contents':[{'parts':parts}]}
        if J.get('search'):body['tools']=[{'google_search':{}}]
        body['generationConfig']={'maxOutputTokens':J.get('max_tokens',32000)}
        if J.get('image_out'):body['generationConfig']={'responseModalities':['TEXT','IMAGE'],'imageConfig':{'aspectRatio':J['image_out']}}
        r=call(B+m+':generateContent',body)
        json.dump(r,open('out/raw.json','w'),indent=1)
        for n,p in enumerate(r['candidates'][0]['content']['parts']):
            d=p.get('inlineData')
            if d:open(f'out/gen-{n}.png','wb').write(base64.b64decode(d['data']))
        t=''.join(p.get('text','') for p in r['candidates'][0]['content']['parts'])
        g=r['candidates'][0].get('groundingMetadata',{})
        if g:t+='\n\nSOURCES:\n'+'\n'.join(c.get('web',{}).get('title','')+' '+c.get('web',{}).get('uri','') for c in g.get('groundingChunks',[]))+'\nQUERIES: '+'; '.join(g.get('webSearchQueries',[]))
        open('out/answer.txt','w').write(m+'\n\n'+t);print('OK',m,len(t))
        if t.strip():break
    except urllib.error.HTTPError as e:
        last=e.read().decode()[:300];print('ERR',m,e.code,last)
else:sys.exit(1)
