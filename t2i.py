import json,os,sys,shutil,time,urllib.request,urllib.parse
J=json.load(open(sys.argv[1]));os.makedirs('out',exist_ok=True);tok=os.environ.get('HF_TOKEN')
W=J.get('width',768);H=J.get('height',1344);start=J.get('start',0);seed=J.get('seed',42);use_hf=J.get('hf',True)
def poll(pr,s):
    u='https://image.pollinations.ai/prompt/'+urllib.parse.quote(pr)+f'?width={W}&height={H}&seed={s}&nologo=true&model=flux'
    for a in range(3):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=180).read()
            if len(d)>20000:return d
            print('small',len(d))
        except Exception as e:print("poll err",e);time.sleep(J.get("pause",3))
c=None
if use_hf:
    try:
        from gradio_client import Client
        c=Client('black-forest-labs/FLUX.1-schnell',token=tok)
    except Exception as e:print('hf off',e)
ok=0
for i,pr in enumerate(J['prompts']):
    k=J['idx'][i] if 'idx' in J else start+i;name=f'out/img{k}'
    if c:
        try:
            r=c.predict(api_name='/infer',prompt=pr,seed=seed,randomize_seed=False,width=W,height=H);v=r[0] if isinstance(r,(list,tuple)) else r
            if isinstance(v,dict):v=v.get('path')
            shutil.copy(v,name+'.webp');print('OK hf',k);ok+=1;continue
        except Exception as e:print('hf fail',k,repr(e)[:150]);c=None
    d=poll(pr,seed+k)
    if d:open(name+'.jpg','wb').write(d);print('OK poll',k);ok+=1
    else:print('FAILED',k)
    time.sleep(J.get("pause",3))
sys.exit(0 if ok else 1)
