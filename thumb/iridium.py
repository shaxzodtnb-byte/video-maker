import random, subprocess
from PIL import Image, ImageDraw, ImageFont
V="https://github.com/shaxzodtnb-byte/video-maker/releases/download/iridium/iridium.mp4"
subprocess.run(["ffmpeg","-v","error","-y","-ss","161","-i",V,"-frames:v","1","-vf","scale=1280:720","src.png"],check=True,timeout=300)
W,H=1280,720
top=(8,14,34); bot=(22,30,60)
bg=Image.new("RGB",(1,H))
for y in range(H):
    t=y/(H-1); bg.putpixel((0,y),tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3)))
bg=bg.resize((W,H))
random.seed(7); d=ImageDraw.Draw(bg)
for _ in range(160):
    x=random.randint(0,W); y=random.randint(0,H); r=random.choice([1,1,1,2]); c=random.randint(140,255)
    d.ellipse((x,y,x+r,y+r),fill=(c,c,c+10))
ph=Image.open("src.png").convert("RGB").crop((230,20,1000,452)).resize((540,302),Image.LANCZOS)
m=Image.new("L",ph.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,ph.size[0]-1,ph.size[1]-1),radius=18,fill=255)
bg.paste(ph,(W-ph.size[0]-48,(H-ph.size[1])//2),m)
d=ImageDraw.Draw(bg)
d.rectangle((0,0,W,14),fill=(255,204,0))
fb=ImageFont.truetype("voice/Poppins-Bold.ttf",100); fs=ImageFont.truetype("voice/Poppins-Bold.ttf",36)
d.text((56,200),"$5 BILLION",font=fb,fill=(255,204,0))
d.text((56,320),"MISTAKE",font=fb,fill=(255,255,255))
d.rectangle((60,460,480,468),fill=(255,204,0))
d.text((60,490),"IRIDIUM SATELLITE PHONES",font=fs,fill=(200,210,230))
bg.save("out/thumb.jpg",quality=92)
