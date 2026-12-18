"""Better CPU pictures: SDXL base + SDXL-Lightning 8-step UNet (openrail++), no GPU service, no quota.
Memory-safe: prompts are encoded first, the text encoders are freed, then the UNet is loaded.
sdgen/<name>.json with "model": "lightning": {"width","height","seed","prompts", "negative"?} -> out/img<k>.jpg"""
import json, os, sys, time, gc, torch
from diffusers import StableDiffusionXLPipeline, UNet2DConditionModel, EulerDiscreteScheduler
from huggingface_hub import hf_hub_download
from safetensors.torch import load_file
J = json.load(open(sys.argv[1])); os.makedirs('out', exist_ok=True); torch.set_num_threads(os.cpu_count() or 4)
BASE = 'stabilityai/stable-diffusion-xl-base-1.0'; only = os.environ.get('ONLY')
idx = [k for k in range(len(J['prompts'])) if not only or str(k) in only.split(',')]
pipe = StableDiffusionXLPipeline.from_pretrained(BASE, unet=None, torch_dtype=torch.float32, variant='fp16', use_safetensors=True)
emb = {}
with torch.no_grad():
    for k in idx:
        pe, ne, pp, np_ = pipe.encode_prompt(J['prompts'][k], do_classifier_free_guidance=False)
        emb[k] = (pe, pp)
pipe.text_encoder = None; pipe.text_encoder_2 = None; gc.collect()
unet = UNet2DConditionModel.from_config(UNet2DConditionModel.load_config(BASE, subfolder='unet'))
unet.load_state_dict(load_file(hf_hub_download('ByteDance/SDXL-Lightning', 'sdxl_lightning_8step_unet.safetensors'))); unet.eval()
pipe.unet = unet; gc.collect()
pipe.scheduler = EulerDiscreteScheduler.from_config(pipe.scheduler.config, timestep_spacing='trailing'); pipe.set_progress_bar_config(disable=True)
W, H = J.get('width', 768), J.get('height', 1344)
for k in idx:
    t = time.time(); g = torch.Generator().manual_seed(J.get('seed', 11) + k); pe, pp = emb[k]
    with torch.no_grad():
        im = pipe(prompt_embeds=pe, pooled_prompt_embeds=pp, num_inference_steps=8, guidance_scale=0, width=W, height=H, generator=g).images[0]
    im.save(f'out/img{k}.jpg', quality=93); print('OK', k, round(time.time() - t), 's', flush=True)
