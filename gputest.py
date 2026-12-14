import subprocess, os
from PIL import Image, ImageDraw
smi = subprocess.run(["nvidia-smi"], capture_output=True, text=True).stdout
try:
    import torch
    t = f"torch {torch.__version__} cuda={torch.cuda.is_available()} " + (torch.cuda.get_device_name(0) if torch.cuda.is_available() else "")
except Exception as e:
    t = f"torch not available: {type(e).__name__}"
lines = (smi.splitlines()[:12] if smi else ["nvidia-smi: no output"]) + [t]
print("\n".join(lines))
img = Image.new("RGB", (900, 360), (10, 14, 30))
d = ImageDraw.Draw(img)
for i, l in enumerate(lines):
    d.text((20, 15 + i * 26), l[:110], fill=(255, 255, 255))
os.makedirs("/kaggle/working", exist_ok=True)
img.save("/kaggle/working/gpu.png")
