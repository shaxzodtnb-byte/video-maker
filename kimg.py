# runs on Kaggle GPU: SDXL text-to-image for a list of prompts (one fixed seed for a consistent look)
import subprocess,sys,time,json,os
subprocess.run([sys.executable,'-m','pip','install','-q','-U','diffusers','transformers','accelerate'],check=False)
import torch
from diffusers import StableDiffusionXLPipeline
J=json.loads(open('jobs.json').read()) if os.path.exists('jobs.json') else JOBS_INLINE
print('GPU',torch.cuda.get_device_name(0),flush=True)
t0=time.time()
pipe=StableDiffusionXLPipeline.from_pretrained(J.get('model','stabilityai/stable-diffusion-xl-base-1.0'),torch_dtype=torch.float16,variant='fp16',use_safetensors=True).to('cuda')
try:pipe.enable_vae_tiling()
except Exception:pass
print('loaded',round(time.time()-t0),'s',flush=True)
os.makedirs('/kaggle/working/out',exist_ok=True)
for j in J['jobs']:
    for v in range(J.get('variants',2)):
        t1=time.time()
        try:
            im=pipe(prompt=j['prompt'],negative_prompt=J.get('negative',''),width=J.get('w',768),height=J.get('h',1344),num_inference_steps=J.get('steps',30),guidance_scale=J.get('cfg',6.0),generator=torch.Generator('cuda').manual_seed(j.get('seed',J.get('seed',1213))+v*101)).images[0]
            im.save(f"/kaggle/working/out/{j['name']}_{v}.png");print('OK',j['name'],v,round(time.time()-t1),'s',flush=True)
        except Exception as e:
            import traceback;traceback.print_exc();print('FAIL',j['name'],flush=True)
print('DONE',round(time.time()-t0),'s')
