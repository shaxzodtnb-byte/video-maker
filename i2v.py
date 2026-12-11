import json,os,sys,shutil,traceback
from gradio_client import Client,handle_file
J=json.load(open(sys.argv[1]));os.makedirs('out',exist_ok=True)
tok=os.environ.get('HF_TOKEN')
spaces=J.get('spaces',['r3gm/wan2-2-fp8da-aoti-preview','multimodalart/wan2-1-fast'])
img=handle_file(J['image'])
def pick(params):
    a={}
    for p in params:
        n=p['parameter_name'].lower()
        if 'image' in n and 'end' not in n and 'last' not in n: a[p['parameter_name']]=img
        elif n in('prompt','input_prompt','text','prompt_text'): a[p['parameter_name']]=J['prompt']
        elif 'negative' in n and J.get('negative'): a[p['parameter_name']]=J['negative']
        elif 'duration' in n or n=='seconds': a[p['parameter_name']]=J.get('seconds',5)
        elif n in('height','h'): a[p['parameter_name']]=J.get('height',832)
        elif n in('width','w'): a[p['parameter_name']]=J.get('width',480)
        elif ('last' in n or 'end' in n) and 'image' in n: a[p['parameter_name']]=None
    return a
for sp in spaces:
    try:
        c=Client(sp,token=tok);api=c.view_api(return_format='dict',print_info=False)
        eps=api['named_endpoints']
        print('SPACE',sp,list(eps))
        for name,ep in eps.items():
            ps=ep['parameters']
            if name!='/generate_video':continue
            print(' EP',name,[(p['parameter_name'],p.get('parameter_default')) for p in ps])
            args=pick(ps);print(' CALL',list(args))
            r=c.predict(api_name=name,**args)
            print(' RES',str(r)[:400])
            vals=r if isinstance(r,(list,tuple)) else [r]
            for v in vals:
                if isinstance(v,dict):v=v.get('video') or v.get('path') or v.get('value')
                if isinstance(v,dict):v=v.get('path')
                if isinstance(v,str) and os.path.exists(v) and v.endswith(('.mp4','.webm')):
                    shutil.copy(v,'out/'+J.get('name','clip')+'.mp4');print('OK',sp);sys.exit(0)
    except SystemExit:raise
    except Exception as e:print('FAIL',sp,repr(e)[:500])
sys.exit(1)
