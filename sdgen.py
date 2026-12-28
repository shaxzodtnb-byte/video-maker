"""Pictures on a CPU runner with open models (no GPU service, no quota): Segmind SSD-1B (Apache 2.0) + LCM-LoRA, few steps.
sdgen/<name>.json: {"width": 768, "height": 1344, "steps": 6, "seed": 11, "prompts": [...]} -> out/img<k>.jpg"""
import json, os, sys, time, torch
from diffusers import StableDiffusionXLPipeline, LCMScheduler
J = json.load(open(sys.argv[1])); os.makedirs('out', exist_ok=True); torch.set_num_threads(os.cpu_count() or 4)
pipe = StableDiffusionXLPipeline.from_pretrained('segmind/SSD-1B', torch_dtype=torch.float32, use_safetensors=True)
pipe.load_lora_weights('latent-consistency/lcm-lora-ssd-1b'); pipe.fuse_lora()
pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config); pipe.set_progress_bar_config(disable=True)
W, H = J.get('width', 768), J.get('height', 1344); only = os.environ.get('ONLY')
for k, pr in enumerate(J['prompts']):
    if only and str(k) not in only.split(','): continue
    t = time.time(); g = torch.Generator().manual_seed(J.get('seed', 11) + k)
    im = pipe(prompt=pr, num_inference_steps=J.get('steps', 6), guidance_scale=J.get('cfg', 1.5), width=W, height=H, generator=g).images[0]
    im.save(f'out/img{k}.jpg', quality=93); print('OK', k, round(time.time() - t), 's', flush=True)
