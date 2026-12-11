import json,os,sys,shutil
from gradio_client import Client
J=json.load(open(sys.argv[1]));os.makedirs('out',exist_ok=True);tok=os.environ.get('HF_TOKEN')
for sp in J.get('spaces',['black-forest-labs/FLUX.1-schnell','black-forest-labs/FLUX.1-dev']):
  try:
    c=Client(sp,token=tok);eps=c.view_api(return_format='dict',print_info=False)['named_endpoints'];print('SPACE',sp,{k:[p['parameter_name'] for p in v['parameters']] for k,v in eps.items()})
    name=[k for k in eps if 'infer' in k or 'generate' in k][0]
    ok=0
    for i,pr in enumerate(J['prompts']):
      a={}
      for p in eps[name]['parameters']:
        n=p['parameter_name']
        if n=='prompt':a[n]=pr
        elif n=='width':a[n]=768
        elif n=='height':a[n]=1344
        elif n=='seed':a[n]=J.get('seed',42)
        elif n=='randomize_seed':a[n]=False
      r=c.predict(api_name=name,**a);v=r[0] if isinstance(r,(list,tuple)) else r
      if isinstance(v,dict):v=v.get('path')
      shutil.copy(v,f'out/img{i}.webp');print('OK',i);ok+=1
    if ok:sys.exit(0)
  except SystemExit:raise
  except Exception as e:print('FAIL',sp,repr(e)[:400])
sys.exit(1)
