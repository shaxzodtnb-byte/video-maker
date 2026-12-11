# runs on Kaggle GPU: Wan2.2 TI2V-5B image-to-video for a list of jobs
import subprocess,sys,time,json,os,urllib.request
subprocess.run([sys.executable,'-m','pip','install','-q','-U','diffusers','transformers','accelerate','ftfy','imageio','imageio-ffmpeg'],check=False)
import torch
from diffusers import WanImageToVideoPipeline,AutoencoderKLWan
from diffusers.utils import export_to_video,load_image
JOBS=json.loads(open('jobs.json').read()) if os.path.exists('jobs.json') else JOBS_INLINE
print('GPU',torch.cuda.get_device_name(0),torch.cuda.device_count(),flush=True)
t0=time.time();mid='Wan-AI/Wan2.2-TI2V-5B-Diffusers'
dt=torch.float16
vae=AutoencoderKLWan.from_pretrained(mid,subfolder='vae',torch_dtype=torch.float32)
pipe=WanImageToVideoPipeline.from_pretrained(mid,vae=vae,torch_dtype=dt)
pipe.enable_model_cpu_offload()
try:pipe.vae.enable_tiling()
except Exception as e:print('no tiling',e)
print('loaded',round(time.time()-t0),'s',flush=True)
os.makedirs('/kaggle/working/out',exist_ok=True)
for j in JOBS['jobs']:
    t1=time.time()
    try:
        urllib.request.urlretrieve(j['image'],'in.img');img=load_image('in.img').convert('RGB')
        H,W=JOBS.get('h',832),JOBS.get('w',480);img=img.resize((W,H))
        fr=pipe(image=img,prompt=j['prompt'],negative_prompt=JOBS.get('negative',''),height=H,width=W,num_frames=JOBS.get('frames',81),num_inference_steps=JOBS.get('steps',30),guidance_scale=JOBS.get('cfg',5.0),generator=torch.Generator('cpu').manual_seed(j.get('seed',7))).frames[0]
        export_to_video(fr,f"/kaggle/working/out/{j['name']}.mp4",fps=JOBS.get('fps',24))
        print('OK',j['name'],round(time.time()-t1),'s',flush=True)
    except Exception as e:
        import traceback;traceback.print_exc();print('FAIL',j['name'],flush=True)
    torch.cuda.empty_cache()
print('DONE',round(time.time()-t0),'s')
