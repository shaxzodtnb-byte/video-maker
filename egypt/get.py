"""egypt/pick*.txt lines "candN key_i" -> out/key_i.jpg, at most 3000 px wide. Sequential, honours retry-after."""
import json,sys,time,io,os,urllib.request,urllib.error
from PIL import Image,ImageOps
Image.MAX_IMAGE_PIXELS=None;os.makedirs('out',exist_ok=True);UA={'User-Agent':'video-maker/1.0 (https://github.com/shaxzodtnb-byte/video-maker)'}
for l in open(sys.argv[1]).read().split('\n'):
    if not l.strip():continue
    c,a=l.split();k,i=a.rsplit('_',1);x=json.load(open(f'egypt/{c}.json'))[k][int(i)];us=[x['u']]
    if x['w']>3900 and x['th']:us=[x['th'].replace('/500px','/3840px'),x['u']]
    for u in us:
        b=None
        for j in range(4):
            try:b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90).read();break
            except urllib.error.HTTPError as e:
                w=int(e.headers.get('retry-after') or 10);print(a,e.code,w,flush=True)
                if e.code!=429:break
                time.sleep(min(w,120))
            except Exception as e:print(a,e,flush=True);time.sleep(3)
        if b:
            im=ImageOps.exif_transpose(Image.open(io.BytesIO(b))).convert('RGB');im.thumbnail((3000,3000),Image.LANCZOS);im.save(f'out/{a}.jpg',quality=93);print('ok',a,im.size,flush=True);break
    time.sleep(1.5)
