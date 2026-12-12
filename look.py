"""Draw five frames of every clip in a list, to choose shots and start times by eye."""
import json,sys,os,io,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
J=json.load(open(sys.argv[1]));name=os.path.splitext(os.path.basename(sys.argv[1]))[0];os.makedirs('out',exist_ok=True)
if J.get('thumb'):
    exec(open(J['thumb']).read());print('READY thumb');sys.exit()
if J.get('grab'):
    for i,g in enumerate(J['grab']):
        for k,t in enumerate(g['times']):
            subprocess.run(['ffmpeg','-v','error','-y','-user_agent','Mozilla/5.0','-ss',str(t),'-i',g['url'],'-frames:v','1','-q:v','2',f'out/grab_{g["id"]}_{k}.jpg'],timeout=120)
    print('READY grab');sys.exit()
F=ImageFont.truetype('voice/Poppins-Bold.ttf',15);w,h,n=256,144,5
def one(u):
    try:
        L=float(subprocess.run(['ffprobe','-v','error','-user_agent','Mozilla/5.0','-show_entries','format=duration','-of','csv=p=0',u],capture_output=True,text=True,timeout=90).stdout)
        r=[]
        for k in range(n):
            t=L*(k+.3)/n
            b=subprocess.run(['ffmpeg','-v','error','-user_agent','Mozilla/5.0','-ss',f'{t:.2f}','-i',u,'-frames:v','1','-vf',f'scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}','-f','image2pipe','-c:v','png','-'],capture_output=True,timeout=120).stdout
            r.append((t,Image.open(io.BytesIO(b)).convert('RGB')))
        return L,r
    except Exception as e:print('failed',u,type(e).__name__);return 0,[]
C=J['clips'];R=list(ThreadPoolExecutor(6).map(one,C));per=30
for p in range(0,len(C),per):
    S=Image.new('RGB',(2*(n*w+12),((min(per,len(C)-p)+1)//2)*(h+22)),'#111');d=ImageDraw.Draw(S)
    for i,(u,(L,r)) in enumerate(zip(C[p:p+per],R[p:p+per])):
        x,y=i%2*(n*w+12),i//2*(h+22);d.text((x+3,y),f"{p+i}  {u.split('/')[-1].split('-')[0][:24]}  {L:.0f}s",font=F,fill='#ffe08a')
        for k,(t,im) in enumerate(r):S.paste(im,(x+k*w,y+20));d.text((x+k*w+4,y+22),f'{t:.0f}',font=F,fill='#fff',stroke_width=2,stroke_fill='#000')
    S.save(f'out/{name}_{p//per}.jpg',quality=82)
print('READY',len(C))
