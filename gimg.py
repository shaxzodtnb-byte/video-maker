import json,os,sys,base64,time,urllib.request,urllib.error,urllib.parse
J=json.load(open(sys.argv[1]));K=os.environ.get('GEMINI_API_KEY','')
os.makedirs('out',exist_ok=True)
B='https://generativelanguage.googleapis.com/v1beta/'
def call(url,body=None):
    r=urllib.request.Request(url,data=json.dumps(body).encode() if body else None,headers={'Content-Type':'application/json','x-goog-api-key':K})
    return json.load(urllib.request.urlopen(r,timeout=90))
models=[]
if K:
    try:
        ms=[m['name'] for m in call(B+'models?pageSize=200')['models']]
        print('IMAGE MODELS',[m for m in ms if 'image' in m])
        pref=['gemini-3.1-flash-lite-image','gemini-3.1-flash-image','gemini-2.5-flash-image','gemini-3-pro-image','gemini-2.0-flash-preview-image-generation','gemini-2.0-flash-exp-image-generation','gemini-2.0-flash-exp']
        for p in pref:
            models+= [m for m in ms if m.endswith(p) or p in m and 'image' in m and m not in models]
        models=list(dict.fromkeys(models))
    except Exception as e: print('LIST ERR',e)
print('TRY',models)
style=J['style']; ar=J.get('aspect','9:16')
ref=None; used={}
bad=set()
def gem(prompt,refimg):
    last=None
    for m in [x for x in models if x not in bad]:
        parts=[{'text':prompt}]
        if refimg: parts.append({'inline_data':{'mime_type':'image/png','data':refimg}})
        body={'contents':[{'parts':parts}],'generationConfig':{'responseModalities':['TEXT','IMAGE']}}
        if '2.5' in m or '3' in m: body['generationConfig']['imageConfig']={'aspectRatio':ar}
        for attempt in range(2):
            try:
                r=call(B+m+':generateContent',body)
                for p in r['candidates'][0]['content']['parts']:
                    d=p.get('inlineData') or p.get('inline_data')
                    if d: return m,d['data']
                last='no image in reply'; break
            except urllib.error.HTTPError as e:
                last=f'{e.code} {e.read().decode()[:200]}'
                if e.code==429: time.sleep(10); continue
                break
            except Exception as e:
                last=str(e); break
        print('  ',m,'->',last,flush=True)
        if last and (last.startswith('429') or last.startswith('400') or last.startswith('404') or last.startswith('403')): bad.add(m)
    return None,None
def poll(prompt,seed):
    w,h=(768,1344) if ar=='9:16' else (1344,768)
    u='https://image.pollinations.ai/prompt/'+urllib.parse.quote(prompt)+f'?width={w}&height={h}&seed={seed}&nologo=true&model=flux'
    for attempt in range(2):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=100).read()
            if len(d)>20000: return d
        except Exception as e: print('   pollinations',e); time.sleep(5)
    return None
for i,s in enumerate(J['scenes'],1):
    prompt=s+' '+style
    name=f'out/{i:02d}.png'
    m,data=gem(prompt+(' Keep the same characters, faces, clothes and art style as in the reference image.' if ref else ''),ref) if models else (None,None)
    if data:
        open(name,'wb').write(base64.b64decode(data)); used[name]=m
        if i==1 or J.get('ref_from')==i: pass
        if ref is None and J.get('ref_scene',2)==i: ref=data
    else:
        d=poll(prompt,1000+i)
        if d: open(name,'wb').write(d); used[name]='pollinations-flux'
        else: used[name]='FAILED'
    print(i,used[name],flush=True)
    time.sleep(J.get('pause',7))
json.dump(used,open('out/used.json','w'),indent=1)
