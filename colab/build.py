"""Builds starik_multik.ipynb from the cells below. Run: python3 colab/build.py"""
import json, os

MD1 = """# 🎬 Starik: 30 soniyalik multik
**"Bobo va kichkina odamchalar"**: 9 kadr, har biri 3,3 soniya, 9:16, Pixar uslubidagi 3D.

**Ishlatish:** yuqoridan `Runtime → Change runtime type → T4 GPU` ni tanlang, keyin `Runtime → Run all`.
Oxirida `multik.mp4` ochiladi. Sahifani yopmang. Boshqa multik uchun faqat 1-katakdagi matnlarni almashtiring.

Modellar bepul va ochiq (Apache-2.0): FLUX.2 klein 4B (rasm), Wan 2.2 5B Turbo (harakat). Ovoz: Microsoft Edge TTS."""

STORY = r'''#@title 1. Ssenariy va sozlamalar
SHOT_SEC = 10 / 3          # bitta kadr uzunligi (9 kadr = 30 soniya)
W, H = 704, 1280           # sekin bo'lsa: 576, 1024
CAPTIONS = True            # ekrandagi yozuv
SEED = 1222

STYLE = ("Polished 3D animated family film still, soft rounded shapes, expressive big eyes, detailed fabric and skin shading, "
         "warm golden afternoon sunlight, shallow depth of field, vibrant colors, vertical composition, no text.")

BOBO = ("Bobojon, a kind chubby grandfather with a round white beard, round glasses, a black and white embroidered "
        "Uzbek doppi skullcap and a blue striped robe")
TRIO = ("three tiny palm-sized little people with round child-like faces: Tik in a red pointed hat and red vest, "
        "Tak in a yellow pointed hat and yellow vest, Tuk in a blue pointed hat and blue vest")

# Qahramonlarning namuna rasmlari: hamma kadr shulardan olinadi, shunda yuzlar bir xil chiqadi
CAST = {
    "bobo": f"Full body character portrait of {BOBO}, standing and smiling, plain light background.",
    "trio": f"Full body group character portrait of {TRIO}, standing side by side and smiling, plain light background.",
}

NARR, OLD, TINY = "narr", "old", "tiny"
# refs: kadrdagi qahramonlar | img: rasm | move: harakat | say: kim nima deydi
SHOTS = [
    dict(refs=["bobo"],
         img="The grandfather from the reference stands under an apple tree in a sunny village garden holding a full wicker basket of red apples, looking surprised as one red apple falls out of the basket.",
         move="A red apple drops from the basket and rolls away on the grass, the grandfather raises his eyebrows and follows it with his eyes, leaves sway.",
         who=NARR, say="Voy! Bobojonning olmasi yumalab ketdi!"),
    dict(refs=["trio"],
         img="Low close-up at grass level: a huge red apple, taller than the people, rests against giant daisies, and the three tiny people from the reference peek out from behind it, startled.",
         move="The three tiny people pop up from behind the big apple one after another and look around with wide eyes, the daisies wobble.",
         who=NARR, say="Gullar ortidan kichkina odamchalar chiqdi!"),
    dict(refs=["bobo", "trio"],
         img="The giant grandfather from the first reference kneels on the grass and leans down with a warm smile, the three tiny people from the second reference, only as tall as his hand, stand in the grass before him looking up.",
         move="The grandfather leans closer, smiles and gently waves his hand, the tiny people look up at him and relax.",
         who=OLD, say="Qo'rqmanglar, kichkintoylar!"),
    dict(refs=["trio"],
         img="The tiny person with the blue hat from the reference sits sadly with a tear on the cheek beside a tiny broken walnut shell house with a collapsed leaf roof, the other two tiny people comfort him.",
         move="The tiny person in the blue hat sniffles and wipes a tear, a friend pats his shoulder, a loose leaf flutters in the breeze.",
         who=TINY, say="Uyimizni shamol buzib ketdi!"),
    dict(refs=["bobo", "trio"],
         img="The kneeling giant grandfather from the first reference holds out small twigs and a big green leaf on his open palm to the three happy tiny people from the second reference standing in the grass.",
         move="The grandfather lowers his open palm with the twigs, the tiny people cheer and reach out to take them.",
         who=OLD, say="Qani, birga yangi uy quramiz!"),
    dict(refs=["trio"],
         img="Close-up: the tiny person with the red hat from the reference happily hammers a wooden peg into the twig wall of a half-built walnut shell house.",
         move="The tiny person in the red hat swings a small wooden hammer up and down and hits the peg several times, cheerful and energetic.",
         who=NARR, say="Tik mix qoqadi: taq, taq, taq!", sfx="knock"),
    dict(refs=["trio"],
         img="The tiny person with the yellow hat from the reference paints the door of a walnut shell house bright yellow with a brush, while the tiny person with the blue hat places a pink flower beside the window.",
         move="The tiny person in the yellow hat moves the paint brush up and down, the one in the blue hat fixes a pink flower to the wall and smiles.",
         who=NARR, say="Tak bo'yaydi, Tuk gul taqadi."),
    dict(refs=["trio"],
         img="The three tiny people from the reference jump and dance with arms raised in front of a finished beautiful walnut shell house with a green leaf roof, yellow door and pink flowers.",
         move="The three tiny people bounce and dance joyfully with raised arms, flower petals float down around them.",
         who=TINY, say="Uyimiz tayyor! Uraaa!", sfx="sparkle"),
    dict(refs=["bobo", "trio"],
         img="The giant grandfather from the first reference laughs happily, lying on the grass beside the little walnut shell house, as the three tiny people from the second reference carry one red strawberry together to him.",
         move="The tiny people lift the strawberry up toward the grandfather, he laughs warmly and winks at the camera.",
         who=NARR, say="Birga ishlasak, hamma narsa oson!"),
]
print(len(SHOTS), "kadr,", round(len(SHOTS) * SHOT_SEC, 1), "soniya")'''

SETUP = r'''#@title 2. Tayyorlash (modellarni yuklab olish)
import os, subprocess, sys, time, json, urllib.request, shutil
def sh(c):
    r = subprocess.run(c, shell=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if r.returncode: raise RuntimeError(c + "\n" + r.stdout[-3000:])
    return r.stdout
try: print(sh("nvidia-smi --query-gpu=name,memory.total --format=csv,noheader").strip())
except RuntimeError: raise SystemExit("GPU yoqilmagan: Runtime → Change runtime type → T4 GPU ni tanlang, keyin qayta ishga tushiring.")

C = "/content/ComfyUI"
if not os.path.exists(C): sh(f"git clone -q --depth 1 https://github.com/comfyanonymous/ComfyUI {C}")
if not os.path.exists(C + "/custom_nodes/ComfyUI-GGUF"): sh(f"git clone -q --depth 1 https://github.com/city96/ComfyUI-GGUF {C}/custom_nodes/ComfyUI-GGUF")
sh(f"{sys.executable} -m pip install -q -r {C}/requirements.txt gguf sentencepiece protobuf edge-tts")
HF = "https://huggingface.co/"
FILES = {
    "diffusion_models/flux-2-klein-4b-fp8.safetensors": "black-forest-labs/FLUX.2-klein-4b-fp8/resolve/main/flux-2-klein-4b-fp8.safetensors",
    "text_encoders/qwen_3_4b.safetensors": "Comfy-Org/flux2-klein-4B/resolve/main/split_files/text_encoders/qwen_3_4b.safetensors",
    "vae/flux2-vae.safetensors": "Comfy-Org/flux2-dev/resolve/main/split_files/vae/flux2-vae.safetensors",
    "diffusion_models/Wan2_2-TI2V-5B-Turbo-Q8_0.gguf": "hum-ma/Wan2.2-TI2V-5B-Turbo-GGUF/resolve/main/Wan2_2-TI2V-5B-Turbo-Q8_0.gguf",
    "text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors": "Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors",
    "vae/wan2.2_vae.safetensors": "Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files/vae/wan2.2_vae.safetensors",
}
for dst, src in FILES.items():
    p = f"{C}/models/{dst}"
    if not os.path.exists(p):
        t = time.time(); sh(f"curl -fL --retry 3 -sS -o '{p}.part' '{HF}{src}' && mv '{p}.part' '{p}'")
        print(f"{os.path.basename(p)}: {os.path.getsize(p)/1e9:.1f} GB, {time.time()-t:.0f} s", flush=True)

API = "http://127.0.0.1:8188"
server = None
def get(path): return json.load(urllib.request.urlopen(API + path, timeout=30))
def start_server():
    """Fresh server for each stage, so the previous stage's models leave the memory."""
    global server
    if server and server.poll() is None: server.terminate(); server.wait()
    server = subprocess.Popen([sys.executable, "main.py", "--listen", "127.0.0.1", "--port", "8188"], cwd=C,
                              stdout=open("/content/comfy.log", "a"), stderr=subprocess.STDOUT)
    for _ in range(180):
        try: get("/system_stats"); return
        except Exception:
            if server.poll() is not None: break
            time.sleep(1)
    raise RuntimeError(open("/content/comfy.log").read()[-3000:])
def run(graph, dst):
    """Runs one graph and copies its output file to dst."""
    req = urllib.request.Request(API + "/prompt", json.dumps({"prompt": graph}).encode(), {"Content-Type": "application/json"})
    try: pid = json.load(urllib.request.urlopen(req))["prompt_id"]
    except urllib.error.HTTPError as e: raise RuntimeError(e.read().decode()[:3000])
    while True:
        if server.poll() is not None: raise RuntimeError("Server to'xtadi (xotira yetmagan bo'lishi mumkin):\n" + open("/content/comfy.log").read()[-2000:])
        try: h = get("/history/" + pid).get(pid)
        except OSError: h = None
        if h: break
        time.sleep(2)
    if h["status"]["status_str"] != "success": raise RuntimeError(json.dumps(h["status"])[-3000:])
    f = [x for o in h["outputs"].values() for k in ("images", "video", "videos") for x in o.get(k, [])][0]
    shutil.copy(os.path.join(C, "output", f["subfolder"], f["filename"]), dst)
OUT = "/content/multik"; os.makedirs(OUT, exist_ok=True)
print("Tayyor")'''

IMAGES = r'''#@title 3. Kadr rasmlari
from PIL import Image
from IPython.display import display
def image_graph(prompt, refs, seed):
    g = {
        "unet": {"class_type": "UNETLoader", "inputs": {"unet_name": "flux-2-klein-4b-fp8.safetensors", "weight_dtype": "default"}},
        "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen_3_4b.safetensors", "type": "flux2", "device": "default"}},
        "vae": {"class_type": "VAELoader", "inputs": {"vae_name": "flux2-vae.safetensors"}},
        "pos": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": prompt}},
        "neg": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["pos", 0]}},
        "lat": {"class_type": "EmptyFlux2LatentImage", "inputs": {"width": W, "height": H, "batch_size": 1}},
        "noise": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
        "sampler": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "euler"}},
        "sigmas": {"class_type": "Flux2Scheduler", "inputs": {"steps": 4, "width": W, "height": H}},
    }
    pos, neg = ["pos", 0], ["neg", 0]
    for r in refs:
        shutil.copy(f"{OUT}/{r}.png", f"{C}/input/{r}.png")
        g["load_" + r] = {"class_type": "LoadImage", "inputs": {"image": r + ".png"}}
        g["enc_" + r] = {"class_type": "VAEEncode", "inputs": {"pixels": ["load_" + r, 0], "vae": ["vae", 0]}}
        for side, c in (("p_", pos), ("n_", neg)):
            g[side + r] = {"class_type": "ReferenceLatent", "inputs": {"conditioning": c, "latent": ["enc_" + r, 0]}}
        pos, neg = ["p_" + r, 0], ["n_" + r, 0]
    g["guide"] = {"class_type": "CFGGuider", "inputs": {"model": ["unet", 0], "positive": pos, "negative": neg, "cfg": 1}}
    g["sample"] = {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["noise", 0], "guider": ["guide", 0], "sampler": ["sampler", 0], "sigmas": ["sigmas", 0], "latent_image": ["lat", 0]}}
    g["dec"] = {"class_type": "VAEDecode", "inputs": {"samples": ["sample", 0], "vae": ["vae", 0]}}
    g["save"] = {"class_type": "SaveImage", "inputs": {"images": ["dec", 0], "filename_prefix": "img"}}
    return g
todo = [(k, p, []) for k, p in CAST.items()] + [(f"shot{i}", s["img"], s["refs"]) for i, s in enumerate(SHOTS, 1)]
if any(not os.path.exists(f"{OUT}/{n}.png") for n, _, _ in todo): start_server()
for n, p, refs in todo:          # tayyor rasm qayta chizilmaydi; qayta chizish uchun faylni o'chiring
    if not os.path.exists(f"{OUT}/{n}.png"):
        t = time.time(); run(image_graph(p + " " + STYLE, refs, SEED), f"{OUT}/{n}.png"); print(n, f"{time.time()-t:.0f} s", flush=True)
def sheet(paths, cols=6, w=240):
    h = w * H // W; rows = -(-len(paths) // cols); s = Image.new("RGB", (cols * w, rows * h))
    for i, p in enumerate(paths): s.paste(Image.open(p).convert("RGB").resize((w, h)), (i % cols * w, i // cols * h))
    return s
display(sheet([f"{OUT}/{n}.png" for n, _, _ in todo]))'''

VIDEOS = r'''#@title 4. Rasmlarni harakatlantirish (eng uzoq qism)
FPS = 24
FRAMES = int(-(-(SHOT_SEC * FPS) // 4)) * 4 + 1
NEG = "static, still image, blurry, low quality, text, subtitles, watermark, extra limbs, deformed, morphing, flicker"
def video_graph(name, prompt, seed):
    shutil.copy(f"{OUT}/{name}.png", f"{C}/input/{name}.png")
    return {
        "unet": {"class_type": "UnetLoaderGGUF", "inputs": {"unet_name": "Wan2_2-TI2V-5B-Turbo-Q8_0.gguf"}},
        "shift": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["unet", 0], "shift": 5}},
        "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": "umt5_xxl_fp8_e4m3fn_scaled.safetensors", "type": "wan", "device": "default"}},
        "vae": {"class_type": "VAELoader", "inputs": {"vae_name": "wan2.2_vae.safetensors"}},
        "img": {"class_type": "LoadImage", "inputs": {"image": name + ".png"}},
        "pos": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": prompt}},
        "neg": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": NEG}},
        "lat": {"class_type": "Wan22ImageToVideoLatent", "inputs": {"vae": ["vae", 0], "width": W, "height": H, "length": FRAMES, "batch_size": 1, "start_image": ["img", 0]}},
        "sample": {"class_type": "KSampler", "inputs": {"model": ["shift", 0], "positive": ["pos", 0], "negative": ["neg", 0], "latent_image": ["lat", 0],
                   "seed": seed, "steps": 4, "cfg": 1, "sampler_name": "euler", "scheduler": "simple", "denoise": 1}},
        "dec": {"class_type": "VAEDecodeTiled", "inputs": {"samples": ["sample", 0], "vae": ["vae", 0], "tile_size": 512, "overlap": 64, "temporal_size": 64, "temporal_overlap": 8}},
        "vid": {"class_type": "CreateVideo", "inputs": {"images": ["dec", 0], "fps": FPS}},
        "save": {"class_type": "SaveVideo", "inputs": {"video": ["vid", 0], "filename_prefix": "vid", "format": "mp4", "codec": "h264"}},
    }
names = [f"shot{i}" for i in range(1, len(SHOTS) + 1)]
if any(not os.path.exists(f"{OUT}/{n}.mp4") for n in names): start_server()
for n, s in zip(names, SHOTS):   # uzilib qolsa, shu katakni qayta bosing: tayyor kadrlar saqlanadi
    if not os.path.exists(f"{OUT}/{n}.mp4"):
        t = time.time(); run(video_graph(n, s["move"] + " Smooth 3D animated family film, gentle camera movement.", SEED), f"{OUT}/{n}.mp4")
        print(n, f"{time.time()-t:.0f} s", flush=True)
for n in names: sh(f"ffmpeg -v error -y -sseof -0.3 -i {OUT}/{n}.mp4 -frames:v 1 {OUT}/{n}_end.png")
display(sheet([f"{OUT}/{n}_end.png" for n in names], cols=9, w=170))'''

FINAL = r'''#@title 5. Ovoz, musiqa va yig'ish
import numpy as np, textwrap
from scipy.io import wavfile
from scipy.signal import lfilter
from PIL import Image, ImageDraw, ImageFont
SR = 48000; N = len(SHOTS); TOTAL = N * SHOT_SEC
VOICES = {NARR: ("uz-UZ-MadinaNeural", "+0Hz"), OLD: ("uz-UZ-SardorNeural", "-12Hz"), TINY: ("uz-UZ-MadinaNeural", "+70Hz")}
voice = np.zeros(int(TOTAL * SR)); music = np.zeros_like(voice)
def put(buf, x, t, g=1.):
    i = int(t * SR); x = x[:max(0, len(buf) - i)]; buf[i:i + len(x)] += x * g
def load(p):
    sh(f"ffmpeg -v error -y -i {p} -ac 1 -ar {SR} {OUT}/t.wav"); x = wavfile.read(f"{OUT}/t.wav")[1] / 32768
    on = np.where(np.abs(x) > .01)[0]; return x[on[0]:on[-1] + SR // 20]          # chetlaridagi jimlik kesiladi
for i, s in enumerate(SHOTS):
    v, pitch = VOICES[s["who"]]; p = f"{OUT}/say{i+1}"
    subprocess.run([sys.executable, "-m", "edge_tts", "--voice", v, f"--pitch={pitch}", "--text", s["say"], "--write-media", p + ".mp3"], check=True)
    x = load(p + ".mp3"); room = SHOT_SEC - .3; k = len(x) / SR / room
    if k > 1: sh(f"ffmpeg -v error -y -i {p}.mp3 -af atempo={min(k, 1.5):.3f} {p}f.mp3"); x = load(p + "f.mp3")
    print(i + 1, f"{len(x)/SR:.1f} s", f"(tezlik x{k:.2f})" if k > 1 else ""); put(voice, x / np.abs(x).max() * .8, i * SHOT_SEC + .15)

# Musiqa shu yerda noldan yasaladi, mualliflik huquqi muammosi yo'q
rs = np.random.RandomState(3); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def pluck(m, d=1.1):
    n = int(SR / hz(m)); e = np.zeros(int(d * SR)); e[:n] = np.convolve(rs.uniform(-1, 1, n), np.ones(6) / 6, "same")
    a = np.zeros(n + 2); a[0] = 1; a[n] = a[n + 1] = -.496; y = lfilter([1], a, e); y *= np.minimum(1, np.linspace(1, 0, len(y)) * 5); return y / np.abs(y).max()
def bell(m, d=1.): t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * hz(m) * t) * np.exp(-t * 5)
def knock(): t = np.arange(int(.12 * SR)) / SR; return (np.sin(2 * np.pi * 420 * t) + .4 * rs.randn(len(t))) * np.exp(-t * 55)
beat = TOTAL / 64; CH = [(48, 60, 64, 67), (43, 59, 62, 67), (45, 60, 64, 69), (41, 60, 65, 69)]; TUNE = [76, 79, 81, 79, 74, 76, 79, 74, 72, 76, 81, 76, 77, 81, 79, 77]
for b in range(62):
    c = CH[b // 4 % 4]; put(music, pluck(c[0]), b * beat, .5 if b % 2 == 0 else 0)
    for j, m in enumerate(c[1:]): put(music, pluck(m), b * beat + beat / 2 + j * .012, .28)
    if b % 2 == 0 or b % 8 == 5: put(music, bell(TUNE[b // 2 % 16] if b % 2 == 0 else 79), b * beat, .22)
for m in (60, 64, 67, 72): put(music, pluck(m, 1.6), 62 * beat, .4)
music *= .5 / np.abs(music).max()
env = np.convolve(np.abs(voice[::480]), np.ones(30) / 30, "same"); duck = 1 - .6 * np.clip(np.interp(np.arange(len(voice)) / 480, np.arange(len(env)), env) / .06, 0, 1)
mix = voice + music * .55 * duck
for i, s in enumerate(SHOTS):
    t0 = i * SHOT_SEC
    if s.get("sfx") == "knock":
        for q in range(4): put(mix, knock(), t0 + 1.6 + q * .4, .35)
    if s.get("sfx") == "sparkle":
        for q, m in enumerate((84, 88, 91, 96, 100)): put(mix, bell(m), t0 + .1 + q * .07, .12)
wavfile.write(f"{OUT}/mix.wav", SR, (mix / max(1, np.abs(mix).max()) * 32000).astype(np.int16))

FONT = f"{OUT}/font.ttf"
if not os.path.exists(FONT): sh(f"curl -fsSL -o {FONT} https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/Poppins-Bold.ttf")
def caption(text, p):
    im = Image.new("RGBA", (1080, 1920)); f = ImageFont.truetype(FONT, 68)
    ImageDraw.Draw(im).multiline_text((540, 1390), "\n".join(textwrap.wrap(text, 21)), font=f, fill="white", anchor="mm", align="center", spacing=14, stroke_width=8, stroke_fill="#20304a"); im.save(p)
parts = []
for i, s in enumerate(SHOTS, 1):
    o = f"{OUT}/part{i}.mp4"; caption(s["say"] if CAPTIONS else "", f"{OUT}/cap{i}.png")
    # aniq kadr soni: butun video roppa-rosa TOTAL soniya bo'ladi
    fr = round(i * SHOT_SEC * 30) - round((i - 1) * SHOT_SEC * 30)
    sh(f"ffmpeg -v error -y -i {OUT}/shot{i}.mp4 -i {OUT}/cap{i}.png -filter_complex \"[0:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,unsharp=5:5:0.4,tpad=stop=-1:stop_mode=clone[v];[v][1:v]overlay,format=yuv420p\" -frames:v {fr} -c:v libx264 -crf 17 -preset fast {o}")
    parts.append(f"file '{o}'")
open(f"{OUT}/list.txt", "w").write("\n".join(parts))
sh(f"ffmpeg -v error -y -f concat -safe 0 -i {OUT}/list.txt -i {OUT}/mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5,aresample={SR} -c:a aac -b:a 192k -t {TOTAL} -movflags +faststart {OUT}/multik.mp4")
print(sh(f"ffprobe -v error -show_entries stream=codec_name,width,height:format=duration,size -of csv=p=0 {OUT}/multik.mp4"))
sh(f"ffmpeg -v error -y -i {OUT}/multik.mp4 -vf scale=360:-2 -crf 28 -c:a copy {OUT}/preview.mp4")
from IPython.display import Video
display(Video(f"{OUT}/preview.mp4", embed=True, width=300))'''

SAVE = r'''#@title 6. Kompyuterga yuklab olish
from google.colab import files
files.download(f"{OUT}/multik.mp4")'''

def cell(kind, src):
    c = {"cell_type": kind, "metadata": {}, "source": src.splitlines(True)}
    if kind == "code": c.update(execution_count=None, outputs=[], metadata={"cellView": "form"} if src is not STORY else {})
    return c
nb = {"nbformat": 4, "nbformat_minor": 0,
      "metadata": {"accelerator": "GPU", "colab": {"provenance": [], "gpuType": "T4"}, "kernelspec": {"name": "python3", "display_name": "Python 3"}},
      "cells": [cell("markdown", MD1)] + [cell("code", s) for s in (STORY, SETUP, IMAGES, VIDEOS, FINAL, SAVE)]}
json.dump(nb, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "starik_multik.ipynb"), "w"), ensure_ascii=False, indent=1)
